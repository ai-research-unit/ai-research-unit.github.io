# __The Covariant Derivative Pieces Above $M_{\mathrm{VR}}$: Fifteen $A\Xi\Xi$ and One Hundred and Twenty $AA\Xi\Xi$ (simplified)__

----> <a href="../articles_physics/the-covariant-derivative-pieces-above-m-c-fifteen-a-xi-xi-and-one-hundred-and-twenty-aa-xi-xi.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Row $3$, the only row in which the scalar and the connection meet, produces exactly two mixed vertices — fifteen $A\Xi\Xi$ and one hundred and twenty symmetric-pair $AA\Xi\Xi$ — and the difference between the numbers is the difference between one generator and a symmetric pair of them.

## The Load-Bearing Ideas

### 1. The expansion: three terms, one coupling

$$
\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)=\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}(\partial_{\imath}\Xi)^{\dagger}(\partial_{\imath}\Xi)+2g_4\operatorname{Re}\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}\bigl(\partial_{\imath}\Xi\bigr)^{\dagger}\bigl[-iA_{\imath},\Xi\bigr]+g_4^2\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}\bigl[A_{\imath},\Xi\bigr]^{\dagger}\bigl[A_{\imath},\Xi\bigr],
$$

three terms — the scalar's own kinetic term, the one-connection vertex and the two-connection vertex — with the coupling appearing as $g_4$ and $g_4^2$, both of them row $1$'s number. The commutator is the structure and not a choice: the group acts as $\Xi\to U\Xi U^{\dagger}$, so the covariant derivative must be $D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4[A_{\imath},\Xi]$, and there is no other invariant way to couple a connection to a matrix in the adjoint-plus-singlet.

### 2. The one-connection vertex: fifteen

$$
\mathcal{L}_{A\Xi\Xi}=-2ig_4\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}\bigl(\partial_{\imath}\Xi\bigr)^{\dagger}\bigl[A_{\imath},\Xi\bigr].
$$

One generator at a time, so the count is the count of generators: fifteen. The vertex has one Lorentz structure and no derivative ambiguity — the derivative sits on one scalar leg and the connection carries the vector index, so it is a two-scalar-one-vector object with a momentum on one scalar leg — and fifteen is a realisation count, the number of distinct arrays the vertex can carry, while the coupling is $g_4$, which is one number.

### 3. The two-connection vertex: one hundred and twenty, not two hundred and twenty-five

$$
\mathcal{L}_{AA\Xi\Xi}=g_4^2\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}\bigl[A_{\imath},\Xi\bigr]^{\dagger}\bigl[A_{\imath},\Xi\bigr],\qquad \bigl[A_at_a,\Xi\bigr]=\bigl[X_a\otimes t_a\bigr]\Xi,\qquad \text{pairs }(a,b)\text{ counted symmetrically: }\frac{15\cdot16}{2}=120.
$$

The commutator's square is symmetric under $a\leftrightarrow b$ because $\operatorname{tr}[A_a,\Xi]^{\dagger}[A_b,\Xi]$ is symmetric, so the antisymmetric part is not there and the count is the symmetric pairs. This is the article's one arithmetic point and the one most often got wrong: ordered pairs give $15^2=225$, the correct count is $120$, and the difference is the antisymmetric hundred and five, which would be the contraction with $f_{abc}$ and does not appear because the scalar's coupling is a commutator squared and not a commutator.

### 4. Why the scalar couples by a commutator: four statements of one reason

Invariance: with $\Xi\to U\Xi U^{\dagger}$ and $A_{\imath}\to UA_{\imath}U^{\dagger}+(i/g_4)U\partial_{\imath}U^{\dagger}$, the combination $\partial_{\imath}\Xi-ig_4[A_{\imath},\Xi]$ transforms as $\Xi$ does and no other combination does. Hermiticity: $\Xi$ is Hermitian, so $[A_{\imath},\Xi]$ is anti-Hermitian for Hermitian $A$, and $\operatorname{tr}[A,\Xi]^{\dagger}[A,\Xi]$ is positive — which is what makes the kinetic term a kinetic term. The trace: the singlet in $\mathbf{15}\otimes\mathbf{15}$ is the trace, so the only invariant contraction of two adjoint objects is $\operatorname{tr}(\cdot\,\cdot)$, and the commutator's square is that contraction. And the absence of a second coupling: a term $\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}A_{\imath}\Xi A_{\imath}\Xi$ would be a different contraction of the same objects, but it reduces to the commutator's square plus a total derivative, so it is not independent.

### 5. What is not produced

No $A\Xi$ vertex: an invariant linear in $\Xi$ and in $A$ would be needed, and $\operatorname{tr}A_{\imath}\Xi$ vanishes because $\Xi$ contains a singlet and $A$ is traceless — the linear-in-$\Xi$ term is row $13$, declared zero and not produced by the covariant derivative. No $\Xi\Xi\Xi$ from this row: three scalars and no connection come from the potential and not from the derivative, and the cubic is row $14$ with a zero coefficient. No derivative on the connection: the $A\Xi\partial\Xi$ and $\partial A\Xi\Xi$ forms are the same vertex up to integration by parts, and the census counts it once.

### 6. The vertex count in one place

| structure | type | count | coupling |
|---|---|---|---|
| $\operatorname{tr}(\partial\Xi)^{\dagger}(\partial\Xi)$ | propagator | $1$ | none |
| $\operatorname{tr}(\partial\Xi)^{\dagger}[A,\Xi]$ | $A\Xi\Xi$ | $15$ | $g_4$ |
| $\operatorname{tr}[A,\Xi]^{\dagger}[A,\Xi]$ | $AA\Xi\Xi$ | $120$ | $g_4^2$ |

Two vertices from one row, both carrying row $1$'s coupling; with the gauge self-couplings, $g_4$ now reaches five vertex types — one number, five doors.

## Five-Sentence Summary

1. Row $3$ expands into a kinetic term, a one-connection vertex and a two-connection vertex, with $g_4$ and $g_4^2$ both being row $1$'s single coupling.
2. The covariant derivative is forced to be a commutator by invariance, and that choice is confirmed by hermiticity, by the trace being the only adjoint-singlet contraction, and by the absence of an independent second contraction.
3. The $A\Xi\Xi$ vertex counts fifteen because one generator enters at a time, with one Lorentz structure and the momentum on a scalar leg.
4. The $AA\Xi\Xi$ vertex counts $15\cdot16/2=120$ symmetric pairs rather than $225$, the missing hundred and five being the antisymmetric contraction with $f_{abc}$.
5. No $A\Xi$, no cubic and no separately counted derivative-on-connection vertex is produced, so one row gives two vertices and one coupling reaches five vertex types.

## One-Sentence Version

Row $3$ yields fifteen $A\Xi\Xi$ and one hundred and twenty $AA\Xi\Xi$ vertices, the second being symmetric pairs because the commutator's square is symmetric, with both couplings being the single $g_4$.

## What This Simplification Omits

- The checks list of seven items, the summary, and the notation table and further reading.

Kept: the full expansion; the forced commutator; the fifteen count with its Lorentz structure and realisation remark; the $120$ versus $225$ arithmetic with the hundred and five; all four reasons for the commutator; all three absent structures; and the vertex-count table with the five-door remark.
