/* Independent second implementation: exhaustive q=4, structural q=8.
   Uses GF(8) with polynomial x^3+x^2+1 (different from verify.py). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int mulq(int q, int a, int b) {
    int poly = (q == 4) ? 0b111 : 0b1101;
    int k = (q == 4) ? 2 : 3;
    int r = 0;
    while (b) {
        if (b & 1) r ^= a;
        a <<= 1;
        if (a & (1 << k)) a ^= poly;
        b >>= 1;
    }
    return r & (q - 1);
}

#define MAXN 73
static int pts[MAXN][3], adj[MAXN][MAXN], absol[MAXN], npts, nabs, nucleus;

static void build(int q) {
    npts = 0;
    for (int x = 0; x < q; x++)
        for (int y = 0; y < q; y++) {
            pts[npts][0] = 1; pts[npts][1] = x; pts[npts][2] = y; npts++;
        }
    for (int y = 0; y < q; y++) {
        pts[npts][0] = 0; pts[npts][1] = 1; pts[npts][2] = y; npts++;
    }
    pts[npts][0] = 0; pts[npts][1] = 0; pts[npts][2] = 1; npts++;
    memset(adj, 0, sizeof adj);
    for (int i = 0; i < npts; i++)
        for (int j = i + 1; j < npts; j++) {
            int s = 0;
            for (int t = 0; t < 3; t++)
                s ^= mulq(q, pts[i][t], pts[j][t]);
            if (s == 0) adj[i][j] = adj[j][i] = 1;
        }
    nabs = 0;
    for (int i = 0; i < npts; i++) {
        int s = 0;
        for (int t = 0; t < 3; t++)
            s ^= mulq(q, pts[i][t], pts[i][t]);
        if (s == 0) absol[nabs++] = i;
        if (pts[i][0] == 1 && pts[i][1] == 1 && pts[i][2] == 1) nucleus = i;
    }
}

static int is_abs(int v) {
    for (int i = 0; i < nabs; i++) if (absol[i] == v) return 1;
    return 0;
}

static int min_deg_after(const int *del) {
    int best = 1 << 30;
    for (int v = 0; v < npts; v++) {
        if (del[v]) continue;
        int d = 0;
        for (int u = 0; u < npts; u++)
            if (adj[v][u] && !del[u]) d++;
        if (d < best) best = d;
    }
    return best;
}

static void structural(int q) {
    build(q);
    if (npts != q * q + q + 1 || nabs != q + 1) { printf("FAIL count q=%d\n", q); exit(1); }
    for (int i = 0; i < npts; i++) {
        int d = 0;
        for (int j = 0; j < npts; j++) d += adj[i][j];
        int expect = is_abs(i) ? q : q + 1;
        if (d != expect) { printf("FAIL degree q=%d v=%d\n", q, i); exit(1); }
        for (int j = i + 1; j < npts; j++) {
            int c = 0;
            for (int u = 0; u < npts; u++) c += adj[i][u] && adj[j][u];
            if (c > 1) { printf("FAIL C4 q=%d\n", q); exit(1); }
        }
    }
    for (int j = 0; j < npts; j++)
        if (adj[nucleus][j] != is_abs(j)) { printf("FAIL nucleus q=%d\n", q); exit(1); }
    int del[MAXN] = {0};
    for (int i = 0; i < nabs; i++) del[absol[i]] = 1;
    del[nucleus] = 1;
    if (min_deg_after(del) != q) { printf("FAIL equality q=%d\n", q); exit(1); }
    printf("q=%d: structure OK (C implementation)\n", q);
}

/* exhaustive deletion sets of given size, q=4 */
static int qglob, kglob, goodcount, goodmask;
static void rec(int start, int chosen, int *del) {
    if (chosen == kglob) {
        if (min_deg_after(del) >= qglob) {
            goodcount++;
            goodmask = 0;
            for (int i = 0; i < npts; i++) if (del[i]) goodmask |= 1 << i;
        }
        return;
    }
    for (int i = start; i < npts; i++) {
        del[i] = 1;
        rec(i + 1, chosen + 1, del);
        del[i] = 0;
    }
}

int main(void) {
    structural(4);
    structural(8);
    build(4);
    qglob = 4;
    int del[MAXN] = {0};
    kglob = 5; goodcount = 0; rec(0, 0, del);
    if (goodcount != 0) { printf("FAIL: %d deletions of 5 keep delta>=4\n", goodcount); return 1; }
    kglob = 6; goodcount = 0; rec(0, 0, del);
    int target = 1 << nucleus;
    for (int i = 0; i < nabs; i++) target |= 1 << absol[i];
    if (goodcount != 1 || goodmask != target) {
        printf("FAIL: deletions of 6 keeping delta>=4: %d\n", goodcount);
        return 1;
    }
    printf("q=4: exhaustive OK (C implementation)\nPASS\n");
    return 0;
}
