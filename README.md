# Erdős #552 — even-order polarity graphs cannot supply the missing Parsons case

**Outcome class: partial result (structural obstruction). This does not solve
Erdős Problem #552, does not determine any new value of
`f(n) = R(C4, K_{1,n})`, and is not eligible for the $100 prize**, which
concerns whether `f(n) ≤ n + √n − c` infinitely often for every `c > 0`.
That asymptotic question is untouched.

## Statement of #552

Determine `R(C4, S_n)`, `S_n = K_{1,n}`; in particular decide whether for
every `c > 0` there are infinitely many `n` with
`R(C4, S_n) ≤ n + √n − c` ($100 prize). Parsons proved
`f(n) ≤ n + ⌈√n⌉ + 1`, with equality classes at `n = q²` and `n = q² + 1`
for prime powers `q`, and further exact classes near `q²` are known
(Parsons; Zhang–Chen–Cheng; see NOVELTY.md). One class left out of the
classical even-`q` list is the "missing" case

```
n = q² − q,   candidate f(n) = q² + 1   (Parsons bound),
```

e.g. `q = 8`: `f(56) ∈ {64, 65}` (Boza's table records only `f(56) ≤ 65`);
`q = 16`: `f(240) ∈ {256, 257}`. A witness for the candidate value would
be a `C4`-free graph on `q²` vertices with minimum degree at least `q`
(equivalently complement maximum degree at most `n − 1 = q² − q − 1`).
The standard source of such witnesses near `q²` is the orthogonal
polarity graph `ER(q)`. This note proves that route cannot work for even
`q`, and identifies the unique extremal induced subgraph.

## Theorem

Let `Π` be a finite projective plane of even order `q ≥ 2` with an
orthogonal polarity (exactly `q + 1` absolute points), and let `G` be its
polarity graph: vertices are the points of `Π`, distinct `x, y` adjacent
iff `x` lies on the polar line `y^⊥`. Write `L` for the set of absolute
points and `o` for the nucleus (below). If `D` is a set of vertices such
that `G − D` has minimum degree at least `q`, then either `|D| ≤ q` or
`D ⊇ L ∪ {o}`. In particular:

1. No deletion of exactly `q + 1` vertices keeps `δ ≥ q`; i.e. `G` has
   no induced subgraph on `q²` vertices with minimum degree at least `q`.
2. The unique deletion of `q + 2` vertices keeping `δ ≥ q` is
   `D = L ∪ {o}`, leaving a `q`-regular `C4`-free graph on `q² − 1`
   vertices.

In particular no induced subgraph of `ER(q)` (`q` an even prime power)
is a witness for `f(q² − q) = q² + 1`: such a witness would be a
`C4`-free graph on exactly `q²` vertices with `δ ≥ q` (complement
maximum degree at most `q² − q − 1 = n − 1`), i.e. a deletion of exactly
`q + 1` vertices from `ER(q)`. If `f(56) = 65`, a 64-vertex `C4`-free
graph with `δ ≥ 8` exists but is not an induced subgraph of `ER(8)`;
likewise for `f(240) = 257` and `ER(16)`. The extremal example in (2)
is the classical witness behind Parsons' value `f(q² − q − 1) = q²`
(e.g. `f(55) = 64`); what is claimed here is the obstruction in (1) and
the uniqueness in (2), not that value. (Deleting fewer than `q + 1`
vertices can keep `δ ≥ q` — `G` itself has `δ = q` — but gives graphs
on more than `q²` vertices, hence lower bounds for other, classical
values of `n`, not the missing case.)

## Proof

Standard facts for an orthogonal polarity in even order (Baer): the
`q + 1` absolute points lie on a line, call it `L`; the polar lines of
points of `L` are the tangents to `L` and concur in a point `o ∉ L`, the
nucleus, with `o^⊥ = L`. Degrees in `G`: a point `v ∈ L` is adjacent to
the other `q` points of `v^⊥`, so `deg(v) = q` and `o ∈ N(v)`; a
non-absolute point `x` is adjacent to all `q + 1` points of `x^⊥`, so
`deg(x) = q + 1`; and `N(o) = L`. `G` is `C4`-free (a common neighbour
of distinct `x, y` lies on `x^⊥ ∩ y^⊥`, a single point).

Let `S = V(G) \ D` with `δ(G[S]) ≥ q`. A surviving absolute point loses
no neighbour to `D` (its degree in `G` is already `q`); a surviving
non-absolute point loses at most one.

*Case `o ∈ D`.* If some `v ∈ L ∩ S`, then `o ∈ N(v) ∩ D`, contradicting
that `v` loses no neighbour. Hence `L ⊆ D` and `D ⊇ L ∪ {o}`, so
`|D| ≥ q + 2`, with equality iff `D = L ∪ {o}`.

*Case `o ∈ S`.* Since `N(o) = L` and `o` loses at most one neighbour,
`|L ∩ D| ≤ 1`. For each `x ∈ D \ L` (necessarily `x ≠ o`), the polar
line `x^⊥` meets the line `L` in exactly one point `v_x`, and `x` is
adjacent to `v_x`. If `v_x ∈ S` then the absolute survivor `v_x` loses
the neighbour `x`, impossible; so `v_x ∈ L ∩ D`. If `L ∩ D = ∅` this
forces `D \ L = ∅`, i.e. `|D| ≤ 1`. Otherwise `L ∩ D = {v}` and every
`x ∈ D \ L` lies on `v^⊥`; but `v^⊥` has `q + 1` points, namely `v`,
`o`, and `q − 1` others, and `x ≠ o`, so `|D \ L| ≤ q − 1` and
`|D| ≤ q`.

Thus `|D| = q + 1` is impossible, and `|D| = q + 2` forces
`D = L ∪ {o}`. Finally `G − (L ∪ {o})` is `q`-regular: a survivor `x`
is non-absolute, `x ≠ o`, and loses exactly the one neighbour
`x^⊥ ∩ L` (`o` is not adjacent to `x` since `N(o) = L`), so its degree
drops from `q + 1` to `q`; it is `C4`-free as an induced subgraph of
`G`, and has `q² + q + 1 − (q + 2) = q² − 1` vertices. ∎

## Computational corroboration

`verify.py` (Python 3, standard library only) builds `ER(q)` for
`q = 2, 4, 8, 16` from `GF(q)` and checks, directly from the definitions:
absolute points form a line of `q + 1` points; nucleus and degrees as
above; `C4`-freeness (at most one common neighbour per pair); the
equality graph is `q`-regular on `q² − 1` vertices. For `q = 2, 4` it
exhaustively checks every deletion set of size `q + 1` (none keeps
`δ ≥ q`) and every deletion set of size `q + 2` (exactly one keeps
`δ ≥ q`, namely `L ∪ {o}`). Negative controls: deleting `L` alone
leaves the nucleus isolated (`δ = 0`); deleting `(L ∪ {o}) \ {v}` for
`v ∈ L` leaves `δ < q`; deleting `q + 1` random vertices (seeded) never
keeps `δ ≥ q` for `q = 8, 16` in the sampled trials (illustrative only;
the proof is the hand argument above).

`verify.c` is an independent second implementation (C99) repeating the
exhaustive `q = 4` check and the structural checks for `q = 8` with a
different field representation.

`ilp_check.py` (optional, needs scipy/HiGHS) corroborates `q = 8, 16`
by integer programming: deletion of `q + 1` vertices keeping `δ ≥ q`
is infeasible; deletion of `q + 2` is feasible and the solution is
unique (re-solving with the found solution forbidden is infeasible).
Solver output is corroboration only, not part of the proof.

## How to check

```
python3 verify.py
cc -O2 -std=c99 -o verify_c verify.c && ./verify_c
python3 ilp_check.py        # optional
sha256sum -c SHA256SUMS
```

## Disclosure

Author: David Balsa <davidbp87@gmail.com>. David authorised this work
and its publication; he did not personally check the mathematics.
The argument, code and text were produced by Muse (Meta), model
Muse Spark 1.3, under David's standing Erdős commission. No peer
review. Consent to publish: yes (David's standing instruction).
