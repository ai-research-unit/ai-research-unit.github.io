# __The Gauge Self-Couplings Above $M_{\mathrm{VR}}$: $AAA$, $AAAA$ and the Eighty Brackets (simplified)__

----> <a href="../articles_physics/the-gauge-self-couplings-above-m-c-aaa-aaaa-and-the-eighty-brackets.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One number, $-\tfrac14\sum_aF_{a,\imath\jmath}F_{a,\imath\jmath}$, contains two interaction types and five structures — $AAA$ and $AAAA$ — whose strengths are the structure constants and whose group content is eighty nonzero brackets out of one hundred and five pairs, with no free parameter anywhere in the expansion.

## The Load-Bearing Ideas

### 1. Squaring the field strength gives three terms with powers $g_4^0$, $g_4^1$, $g_4^2$

$$
\tfrac14\operatorname{tr}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath,\jmath}F_{\imath,\jmath}=\underbrace{\tfrac14\operatorname{tr}(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath})^2}_{\text{kinetic}}+\underbrace{\tfrac12g_4\operatorname{tr}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\bigl(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}\bigr)[A_{\imath},A_{\jmath}]}_{AAA}+\underbrace{\tfrac14g_4^2\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\operatorname{tr}[A_{\imath},A_{\jmath}][A_{\imath},A_{\jmath}]}_{AAAA},
$$

with the field strength $F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-ig_4[A_{\imath},A_{\jmath}]$. The first term is the propagator and carries no coupling; the second and third carry $g_4$ and $g_4^2$, their ratio fixed by the same number, which is what "one coupling" means at the level of Feynman rules.

The $\tfrac14$ is the canonical normalisation and needs its basis printed beside it: in the basis $\operatorname{tr}(t_at_b)=\delta_{ab}$ — the census's $t_a$ scaled by $\sqrt2$ — the row is $\tfrac14\operatorname{tr}F^2=\tfrac14\sum_aF_aF_a$, while in the census's own basis $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ the same row is $\tfrac12\operatorname{tr}F^2$, so a display writing $\tfrac14$ against a trace there is half the canonical value. No vertex below depends on which is used, because every strength is read as a ratio: $1$, $g_4$ and $g_4^2$.

### 2. The triple vertex: eighty brackets of one hundred and five

$$
\mathcal{L}_{AAA}=\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\,g_4f_{abc}\bigl(\partial_{\imath}A_{a,\jmath}\bigr)A_{b,\imath}A_{c,\jmath},
$$

one Lorentz structure and fifteen generators, antisymmetric in all three legs because $f_{abc}$ is totally antisymmetric and the derivative sits on one leg only. The count is the count of nonzero structure constants: $\mathrm{SU}(4)$ has fifteen generators and $\binom{15}{2}=105$ pairs, eighty of which have a nonzero commutator and twenty-five commute — the eighty being the triple vertices' content and the twenty-five the Cartan directions plus the pairs whose commutator vanishes. Eighty is a realisation count and not an operator count: one Lorentz structure with eighty group components, and a reader who read it as eighty independent couplings would be counting the group's dimension as the theory's freedom.

### 3. The quartic vertex: one hundred and twenty symmetric pairs, and the square of the triple

$$
\mathcal{L}_{AAAA}=\tfrac14g_4^2f_{abe}f_{cde}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}A_{a,\imath}A_{b,\jmath}A_{c,\imath}A_{d,\jmath},\qquad \frac{15\cdot16}{2}=120,
$$

with $f_{abe}f_{cde}$ symmetric under exchange of the two pairs; the hundred and twenty is again a realisation count and not a hundred and twenty quartic couplings, the coupling being $g_4^2$ and there being one of it. The quartic is the triple vertex squared, and that is the group's statement: in a non-abelian theory the four-point vertex exists because the three-point one does, $[A,A]^2$ being the square of $[A,A]$, and its strength is fixed once the triple's is — an abelian theory has neither, which is why QED's photon has no self-coupling and this connection does.

### 4. What is not there

No $d_{abc}$ term at dimension four: a symmetric structure constant could in principle appear, but in $\mathrm{SU}(4)$ the totally symmetric invariant at dimension four is not available for the cubic, and the trace $\operatorname{tr}\{t_a,t_b\}t_c$ vanishes for $\mathrm{SU}(N)$ with $N\ge3$ in the fundamental. No $F^3$ and no Pauli term: both are dimension five or six and the census stops at four. No photon and no gluon: above $M_{\mathrm{VR}}$ there is one connection and no residual subgroup, and the eight gluons and the photon are what the restructuring leaves behind.

### 5. The vertex count in one place

| structure | type | count | coupling |
|---|---|---|---|
| $\operatorname{tr}(\partial A)^2$ | propagator | $1$ | none |
| $f_{abc}\,\partial A\,A\,A$ | $AAA$ | $80$ components | $g_4$ |
| $f_{abe}f_{cde}\,A^4$ | $AAAA$ | $120$ pairs | $g_4^2$ |

Three structures, two vertices, one coupling: row $1$ carries the largest downstream vertex content in the whole census, five of the seven vertex types tracing to $g_4$.

### 6. Why this is one force

The triple and quartic vertices are not two interactions but the two orders at which one field strength's square is nonlinear, and their strengths are related by the same $g_4$: the quartic is $g_4^2$ because the cubic is $g_4$ and the square of a bracket carries the square of the coupling. The relation is testable and is the theory's signature: a model with independent triple and quartic couplings would have two numbers where this has one, and measuring their ratio tests whether the connection is a connection — that is, whether it is a gauge field at all. And the eighty is a property of $\mathrm{SU}(4)$: a different group would give a different bracket count with the same structure, so the eighty is the group's fingerprint at the triple vertex.

## Five-Sentence Summary

1. Squaring the field strength gives a propagator, an $AAA$ vertex with one power of $g_4$, and an $AAAA$ vertex with two, the ratio between them fixed.
2. The $\tfrac14$ is canonical only in one basis, the census's basis writing the same row as $\tfrac12\operatorname{tr}F^2$, and no vertex strength depends on the choice.
3. The triple vertex is antisymmetric in all three legs and counts eighty nonzero brackets out of $\binom{15}{2}=105$ pairs.
4. The quartic vertex counts $15\cdot16/2=120$ symmetric pairs and exists because the triple does, $[A,A]^2$ being the square of $[A,A]$.
5. No $d_{abc}$ cubic, no $F^3$, no Pauli term, no photon and no gluon appear, and the ratio of quartic to cubic squared is the test of whether this is a gauge field at all.

## One-Sentence Version

One number and its square give eighty triple-vertex components and one hundred and twenty quartic pairs with strengths in the fixed ratio $g_4:g_4^2$, which is what being one gauge field means.

## What This Simplification Omits

- The checks list of seven items, the summary, and the notation table and further reading.

Kept: the full expansion with the field strength; the coupling powers and the ratio remark; the basis warning with both forms; the $AAA$ display with the $105$, $80$ and $25$ breakdown and the realisation remark; the $AAAA$ display with $120$, the square-of-the-triple argument and the abelian contrast; all three absences with reasons; the vertex-count table; and the testability and fingerprint remarks.
