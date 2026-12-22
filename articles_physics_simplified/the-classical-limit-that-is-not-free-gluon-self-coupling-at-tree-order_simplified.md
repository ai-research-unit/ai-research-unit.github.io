# __The Classical Limit That Is Not Free: Gluon Self-Coupling at Tree Order__ (simplified)

----> <a href="../articles_physics/the-classical-limit-that-is-not-free-gluon-self-coupling-at-tree-order.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Corner 1 sends $\varepsilon_{\mathrm{cls}}$ to zero and deletes the loop corrections to the curvature square's coefficients, but it cannot delete the vertices inside $\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}$. Expanding the square gives a kinetic term, a three-gluon vertex of order $g_s$ and a four-gluon vertex of order $g_s^2$, none of them carrying $\frac{1}{2\pi}$. So the classical limit of this density is self-coupled Yang–Mills, not Maxwell, and the gluon's charge under its own group is $C_A/C_F=9/4$ times the quark's.

$$
\boxed{\;\mathcal L_{\text{tree}}
=-\tfrac14(\partial_{\imath} A_{a,\jmath}-\partial_{\jmath} A_{a,\imath})^2
-g_sf_{abc}(\partial_{\imath} A_{a,\jmath})A_{b,\imath}A_{c,\jmath}
-\tfrac14g_s^2f_{abc}f_{ade}A_{b,\imath} A_{c,\jmath} A_{d,\imath}A_{e,\jmath},
\qquad \frac{C_A}{C_F}=\frac94\;}
$$

## The Corner in Brief

| item | answer |
|---|---|
| corner | 1, the classical limit |
| coordinate | $\varepsilon_{\mathrm{cls}}\to0$ |
| term exploited | the $g_sf_{abc}$ and $g_s^2f_{abc}f_{ade}$ pieces of $\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}$ |
| number printed | $C_A/C_F=9/4=2.25$, and $\alpha_s=g_s^2/4\pi=0.1179$ |
| refused | Maxwell, superposition, a free Fock space, the chargeless field |

## The Load-Bearing Ideas

### 1. The expansion of the square
$G_{a,\imath\jmath}=\partial_{\imath} A_{a,\jmath}-\partial_{\jmath} A_{a,\imath}+g_sf_{abc}A_{b,\imath} A_{c,\jmath}$. Squaring it gives derivative squared, cross term and bilinear squared: $1+2+1=4$ structures, of which $2$ are interactions.

### 2. Why the abelian case has none of them
In $\mathrm{U}(1)$ the structure constants vanish, so both interaction terms carry $f_{abc}=0$. The whole difference between the two classical limits is one tensor, and the tensor is nonzero for the imported colour group.

### 3. The price appears as a coupling, not as a loop
The three-gluon vertex is $\mathcal O(g_s)$ and the four-gluon vertex $\mathcal O(g_s^2)$, so two three-gluon vertices against one four-gluon vertex differ by one power of $g_s$. A tree amplitude already carries the corner's weight $3.75\times10^{-2}$ in this way.

### 4. The charge ratio, and what it is
Contracting with external gluons gives $C_A=3$; contracting the quark vertex gives $C_F=\tfrac43$. The ratio is $3/(4/3)=9/4=2.25$: the gluon's charge under its own group is two and a quarter times the quark's, and the number is rational because it is a bookkeeping of the algebra.

### 5. The field sources itself
Moving the structure-constant term of $D_{\imath} G_{\imath\jmath,a}=g_s\bar q\mathbf{g}_{\jmath} T_aq$ to the right gives
$j_{\jmath,a}=\bar q\mathbf{g}_{\jmath} T_aq-f_{abc}G_{b,\jmath\imath}A_{c,\imath}$. The second term is the gluon's own contribution, so "the source is the matter current" is false at tree order here and true in the abelian case.

### 6. Superposition fails at first order
The sum of two solutions misses the equation by $g_sf_{abc}A_{b}A_{c}$, which is first order in $g_s$. At the $Z$ pole $g_s=\sqrt{4\pi\times0.1179}=1.218$, so the defect is not small at unit field strength. There is no exact Coulomb solution for a coloured source either, and plane waves solve only the free equation.

### 7. The solutions that do exist
The self-dual configurations, the Wu–Yang monopole, the null-field plane waves and the Euclidean instanton. Each exists because a cancellation makes the nonlinear terms vanish or become total derivatives. The smallness of the closed-form inventory is a consequence of the self-coupling the corner kept.

### 8. The cases that bracket it
Pure Yang–Mills at $N_f=0$ is the corner's clean statement: the curvature square alone, one parameter, self-coupled. De-gauging at $g_s\to0$ is its opposite, deleting both vertices and leaving $2\times8=16$ free polarisations.

### 9. Two tree vertices, no loop
The density's expansion carries a three-gluon vertex of weight $g_sf_{abc}$ and a four-gluon vertex of weight
$g_s^2f_{abe}f_{cde}$. Both are tree, neither is deleted by $\varepsilon_{\mathrm{cls}}\to0$, and the contact vertex's colour weight is
$C_A=3$, so the four-gluon interaction is not suppressed against exchange.

### 10. The tree amplitude that is not small
A tree amplitude with four external gluons carries $g_s^2C_A=1.48\times3=4.44$, larger than one. The expansion parameter
of the classical theory is $g_s$ itself, $1.22$ at the pole, and an expansion in $1.22$ is not an expansion: the
classical limit of QCD is interacting at leading order.

## What the Article Does Not Claim

- It does not claim the classical solutions are quantitatively close to quantum ones; they are the tree approximation's solutions.
- It does not claim the corner's theory is free of quantum effects; it is the tree theory, and every loop is deleted.
- It does not claim a mass term could be added; a gluon mass breaks the gauge invariance that makes the density.
- It does not claim the $9/4$ is a measured number; it is a ratio of Casimirs.

## Five-Sentence Summary

1. The curvature square's vertices carry no $\frac{1}{2\pi}$, so the classical limit keeps a three-gluon and a four-gluon vertex.
2. Those vertices make the classical theory nonlinear, so superposition, plane waves and the Coulomb solution all fail.
3. The gluon's charge under its own group exceeds the quark's by $C_A/C_F=9/4=2.25$.
4. The corner therefore refuses the word Maxwell, a free Fock space, and the statement that the field carries no charge.
5. Pure Yang–Mills is the corner's clean limit, and de-gauging is its opposite.

## One-Sentence Version

The classical limit of this density keeps the three- and four-gluon vertices because they carry no $\frac{1}{2\pi}$, so it is a self-coupled Yang–Mills theory whose gluon charge exceeds the quark's by $9/4$, and it refuses every linear-theory statement including superposition and the Coulomb solution.

## What This Simplification Omits

- The full variation of the action, the constraint discussion, the energy of a static colour field, the quenched case, the six-item checks, the notation table and the further reading.

Kept: the expansion of the square; the abelian comparison; the vertex orders and charge ratio; the self-sourcing current; the three failures of linearity; the exact solutions; and the two bracketing cases.
