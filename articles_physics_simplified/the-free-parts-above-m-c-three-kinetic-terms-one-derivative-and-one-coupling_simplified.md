# __The Free Parts Above $M_{\mathrm{VR}}$: Three Kinetic Terms, One Derivative and One Coupling (simplified)__

----> <a href="../articles_physics/the-free-parts-above-m-c-three-kinetic-terms-one-derivative-and-one-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Rows $1$, $2$ and $3$ are the only rows of the eleven that carry no parameter, and their coefficients $\tfrac14$, $1$ and $1$ are not choices: each is fixed by the demand that one real component of one field propagate canonically, and the three differ because the three fields carry different multiplicities of the trace — the curvature two generators, the fermion none, the scalar one index of each kind.

## The Load-Bearing Ideas

### 1. Three rows, three coefficients, one coupling

| row | piece | coefficient | propagates | real components |
|---|---|---|---|---|
| $1$ | $-\tfrac14\sum_aF_aF_a$ | $\tfrac14$ | fifteen vectors | $30$ |
| $2$ | $+\sum_f\bar\xi\,(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath})\xi$ | $1$ | eight Weyl fields | $32$ |
| $3$ | $+\operatorname{tr}(D\Xi)^{\dagger}(D\Xi)$ | $1$ | one Hermitian matrix | $16$ |

One coupling sits in all three, because the covariant derivative sits in rows $2$ and $3$ and the curvature is the derivative of the connection in row $1$ — so the free parts already contain every interaction of the category that carries a derivative. And "free" here means the quadratic piece of a row, the part that produces a propagator and no vertex: rows $1$ and $3$ also make the $AAA$, $AAAA$, $A\Xi\Xi$ and $AA\Xi\Xi$ vertices, which this article does not read. Above $M_{\mathrm{VR}}$ there is no vacuum, so no field has a mass and "free" means kinetic — a free part with a mass term in it is a broken-phase object.

### 2. Row 1: the fourth, and the factor of two between two bases

$$
\operatorname{tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr)=\tfrac12\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath},\qquad F_{\imath\jmath}=\sum_aF_{a,\imath\jmath}t_a,\qquad \operatorname{tr}(t_at_b)=\tfrac12\delta_{ab},
$$

so $-\tfrac14\sum FF=-\tfrac12\operatorname{tr}FF$, and a display written $-\tfrac14\operatorname{tr}FF$ is half the canonical value: the factor of two is the trace norm and not a convention of sign or metric — an article writing $\tfrac14$ in front of a trace has either halved its fields or doubled its coupling, and the only defence is to print the normalisation beside the coefficient. Why $\tfrac14$ is canonical: the quadratic part is

$$
-\tfrac14\sum_{a,\imath,\jmath}\bigl(\partial_{\imath} A_{a,\jmath}-\partial_{\jmath} A_{a,\imath}\bigr)^2=-\tfrac12\sum_{a,\imath,\jmath}\bigl(\partial_{\imath} A_{a,\jmath}\bigr)^2+\tfrac12\sum_a\bigl(\partial\cdot A_a\bigr)^2+\text{total derivative},
$$

which is $\tfrac12$ of $(\partial A)^2$ per real component and per Lorentz index, fifteen times over — the $30$ components are $15\times4$ and each is canonical once the coefficient is $\tfrac14$, so the number is fixed by one requirement and not fifteen. Written with the printed arrays $G_a$ instead of $t_a$ the trace norms are $2$ on the fifteen and $12$ on the vacuum direction, so no uniform coefficient works: the printed frame is not orthonormal, and a coefficient that works on the fifteen fails on the corner — which is why every vertex is read from $t_a$.

What the row does not carry: no mass, since $\operatorname{tr}\sum_{\imath}\varepsilon_{\imath} A_{\imath} A_{\imath}$ is invariant globally and not locally; no cubic $F^3$, the curvature carrying dimension two so the cube carries six; no derivative of the curvature, dimension five; and no $\theta_4$, the topological density being a total derivative.

### 3. Row 2: the fermion, and why there is no half

A fermion has no $\tfrac12$ because it has no real component to halve: a real scalar needs $\tfrac12(\partial\xi)^2$ so that its conjugate momentum is $\dot\xi$, while a Grassmann field's kinetic term already carries the right coefficient at $1$.

$$
-\sum_{f=1}^{8}\xi_f^{\dagger}\,i\sum_{\imath}\varepsilon_{\imath}\sigma_{\imath}D_{\imath}\,\xi_f,\qquad D_{\imath}\xi_f=\partial_{\imath}\xi_f-ig_4A_{a,\imath}\bigl(t_a\otimes\mathbb{1}_2\bigr)\xi_f,
$$

the coefficient one and the field complex belonging together: a complex field has two real components and a first-order equation, so the $\tfrac12$ a real second-order field needs has nowhere to go. The $-i$ and the weight are the Dirac operator written with its sum out, and the overall sign is a convention and not a second theory — the other sign is reached by $\xi\mapsto\mathsf{V}_{\mathrm{vol}}\xi$ together with $g_4\mapsto-g_4$, and the free spectrum is $\pm\sqrt{k^2}$ under both — but it fixes the printed sign of the $\bar\xi A\xi$ vertex and of the fermion's term in $j_a$, so no reader should flip it alone. The sixteen are $2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}$ and the covariant derivative is block-diagonal: the quartet half carries $t_a\otimes\mathbb{1}_2$ and the conjugate half $-t_a^{T}\otimes\mathbb{1}_2$, the minus not a convention — a $\bar{\mathbf4}$ transforms with the transpose-inverse, and a vertex that forgot it would give the $\mathrm{SU}(4)^3$ index $+4$ instead of $0$. The copy index is untouched by every generator: the algebra acts on the quartet index alone, and the commutant of that action is where the family lives. The row carries no mass, no value projection, no second structure: a mass is $m\bar\xi\xi$, invariant because the content is vector-like, and it is row $12$ with a zero coefficient.

### 4. Row 3: the scalar, and the half the trace supplies

The coefficient is $1$ and the fifteen components are canonical because the trace supplies the $\tfrac12$. With $\Xi=\chi_at_a+\tfrac14s\,\mathbb{1}$ and $s\equiv\operatorname{tr}\Xi$,

$$
\operatorname{tr}\bigl(\partial_{\imath}\Xi\bigr)^2=\tfrac12\sum_a\bigl(\partial_{\imath}\chi_a\bigr)^2+\tfrac14\bigl(\partial_{\imath}s\bigr)^2,
$$

the cross term absent because $\operatorname{tr}t_a=0$ — the traceless part and the trace orthogonal under the trace form, the same statement as the decomposition being canonical. The fifteen are canonical at coefficient $1$ and the trace is not: $\tfrac14(\partial s)^2$ is $\tfrac12(\partial\tau)^2$ for $\tau\equiv s/\sqrt2$,

$$
\tfrac14\bigl(\partial\operatorname{tr}\Xi\bigr)^2=\tfrac12\Bigl(\partial\tfrac{\operatorname{tr}\Xi}{\sqrt2}\Bigr)^2,
$$

so the canonical trace field is $\operatorname{tr}\Xi/\sqrt2$ and not $\operatorname{tr}\Xi$, and "the scalar carries no $\tfrac12$" is true about the fifteen and incomplete about the trace. In the $s$ coordinate the trace mass reads $2(\mu_{\Xi}/4+\mu_s)$, differing from $\mu_{\Xi}+4\mu_s$ by exactly that $\sqrt2$. A second kinetic term $c\,(\partial\operatorname{tr}\Xi)^2$ exists, is invariant, dimension four and admissible, and is not written: it is counted at the rung below and removed by one rescaling, so the coefficient $1$ is a choice of basis and not a group-theoretic fact — the price being that four potential coefficients and one Yukawa matrix move when the basis changes. The row carries no mass, no quartic, and no potential: rows $4$–$9$ are affine in $V(\Xi)$ and carry no derivative, so they make masses and vertices and never a propagator's momentum dependence.

### 5. What the free parts do not carry, and the four propagators

No mass for any field: the fifteen vectors cannot have one and the sixteen fermions decline one, and the scalar's two masses are rows $4$ and $5$. No ghost kinetic term among the eleven: $-\partial\bar cDc$ exists and belongs to the gauge-fixing row. And no $\tfrac12$ that is not a trace and no $2$ that is not a $\mathrm{U}(1)$: a display with $\tfrac12$ on the fermion or on the scalar's trace mode has moved a normalisation into a coefficient, and the count of parameters will not show it.

The propagators are four from three rows: $-i\delta_{\imath\jmath}/k^2$ for $A_{a,\imath}$ at $\zeta=1$, $i\bar\sigma\cdot k/k^2$ for $\xi_f$, $i/k^2$ for each of the fifteen $\chi_a$, and $i/k^2$ for $\tau=\operatorname{tr}\Xi/\sqrt2$ — the fourth being the trace mode that row $3$ contains without naming it, which is why the scalar counts as sixteen real fields and not fifteen.

## Five-Sentence Summary

1. Three rows with coefficients $\tfrac14$, $1$ and $1$ carry no parameter, and each coefficient is fixed by one real component propagating canonically.
2. The curvature's $\tfrac14$ on the component sum is $\tfrac12$ on the trace, the factor of two being the trace norm, and it makes fifteen real vectors canonical.
3. The fermion's coefficient is one because a Grassmann field is complex and first-order, with the minus sign on the conjugate block forced by the transpose-inverse.
4. The scalar's coefficient is one because $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ supplies the $\tfrac12$, leaving the trace mode a $\sqrt2$ short of canonical at $\operatorname{tr}\Xi/\sqrt2$.
5. No free part carries a mass, no ghost sits among the eleven, and the three rows buy four propagators — three of them $i/k^2$ or $-i\delta_{\imath\jmath}/k^2$ and one $i\bar\sigma\cdot k/k^2$ — with every derivative interaction already inside them through the one coupling.

## One-Sentence Version

Three kinetic rows with coefficients $\tfrac14$, $1$ and $1$ are fixed by canonical normalisation alone, carry no parameter, no mass and no ghost, and already contain every derivative interaction of the phase through one coupling.

## What This Simplification Omits

- The introduction's scope paragraphs on interactions and the broken phase, the summary, and the notation table and further reading.

Kept: the three-row table with components; the single-coupling remark; the free-means-quadratic caveat; both trace-normalisation displays with the $\tfrac14$-on-a-trace warning; the canonical quadratic form and the $15\times4$ count; the non-uniform printed frame with norms $2$ and $12$; all four absences in row $1$; the Grassmann argument with both displays, the sign convention, the transpose-inverse and the $\mathrm{SU}(4)^3$ index; the scalar's split, the $\sqrt2$, the $s$-coordinate mass and the basis remark; the three "does not carry" statements; and all four propagators.
