# __The Gauge Self-Interactions of QCD+QED: The Gluon Triple and Quartic Vertices and No Photon Self-Coupling (simplified)__

----> <a href="../articles_physics/the-gauge-self-interactions-of-qcd-plus-qed-the-gluon-triple-and-quartic-vertices-and-no-photon-self-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The gauge self-interactions of QCD+QED are exactly a three-gluon and a four-gluon vertex from the non-abelian curvature square; the photon has no self-coupling and there is no mixed photon–gluon self-coupling at dimension four.

## The Load-Bearing Ideas

### 1. The commutator is the whole source
$$
G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}.
$$
Split $G=G^{(1)}+G^{(2)}$ with $G^{(1)}$ the abelian curl and $G^{(2)}$ the commutator. Then
$$
-\frac14 GG=-\frac14G^{(1)}G^{(1)}-\frac12G^{(1)}G^{(2)}-\frac14G^{(2)}G^{(2)}.
$$
The three pieces are respectively the inverse gluon propagator, the three-gluon vertex and the four-gluon vertex.

### 2. The three-gluon vertex
With incoming momenta $p_1,p_2,p_3$ and legs $(a,\mu),(b,\nu),(c,\rho)$,
$$
g_s f_{abc}\Big[(p_1-p_2)_\rho\delta_{\imath\jmath}+(p_2-p_3)_{\imath}\delta_{\jmath\rho}+(p_3-p_1)_{\jmath}\delta_{\rho\imath}\Big].
$$
It is linear in $g_s$, antisymmetric in colour and satisfies Bose symmetry. Flipping $g_s\to-g_s$ flips it.

### 3. The four-gluon vertex
It is proportional to $-ig_s^2$ times three $f f$ pairings contracted with products of Kronecker deltas. It is even in $g_s$ and carries no derivatives.

### 4. Why the photon has no self-coupling
$F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$ is linear in $A$, so $F_{\imath\jmath}F_{\imath\jmath}$ is quadratic; there is no cubic or quartic photon term. A term $(A_{\imath} A_{\imath})^2$ is not gauge invariant. There is no mixed $A\,G\,G$ term because the colour factor would need a singlet in the adjoint, and none exists.

### 5. Loop-induced photon interactions
The photon does self-interact through a charged-fermion loop: the Euler–Heisenberg effective Lagrangian contains terms quartic in $F$ with coefficient proportional to $(2\pi\alpha_u)^{2}/m^4$. This is a higher-dimension effective operator, not a missing dimension-four term.

### 6. Gauge invariance and the coupling ratio
None of the three pieces of the gluon curvature square is separately gauge invariant; only their sum is. The three coefficients stand in the fixed ratio $1:g_s:g_s^2$ for quadratic, cubic and quartic vertices, the operational meaning of one coupling per factor. The abelian limit $f_{abc}=0$ leaves only the quadratic Maxwell term. Colour factors are $C_A=3$, $C_F=\tfrac43$, $T_R=\tfrac12$.


### 6. Additional review points
- Squaring the non-abelian curvature produces the three-gluon and four-gluon vertices.
- The triple-gluon vertex carries one power of $g_s$ and one structure constant $f_{abc}$; the quartic carries $g_s^2$.
- The photon curvature has no hidden $A^2$ term because the abelian structure constants vanish, so there are no photon self-vertices.
- No photon–gluon mixed self-vertex exists because the gauge group is a direct product with a colour-singlet photon.
- The theta term is a total derivative, so its contributions to local gauge amplitudes cancel perturbatively.

### Why this article is longer than a bare definition

The full article expands both curvature squares term by term, gives the colour trace and Jacobi-identity origin of the coefficients, and explains why direct-product symmetry forbids mixed gauge self-couplings.


### 7. Key checks and limits

**Derivation snapshot.** The non-abelian curvature $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$ contains one term linear in the coupling. Squaring it produces $\partial G\,\partial G$ (the inverse propagator), a cross term $2\partial G\,g_s f G G$ with one derivative and one gluon self-vertex, and a term $g_s^2 f f G G G G$ giving the four-gluon vertex.

**Counting check.** The gauge self-interaction list is: gluon triple vertex $\sim g_s f_{abc}$, gluon quartic vertex $\sim g_s^2$, and no photon triple or quartic vertex.

**Limit check.** Set $g_s=0$: all gluon self-vertices disappear and the free gauge sector is nine massless vectors. Set $e=0$: the photon disappears but the gluon self-vertices remain.


**Place in the category.** The vertices are used in The Feynman Rules of QCD+QED and The Chain of QCD+QED. The pure colour comparison is in the QCD parent articles. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The gauge self-interactions are obtained by expanding the square of the non-abelian colour curvature. That expansion produces an inverse propagator, a three-gluon vertex linear in $g_s$ with colour factor $f_{abc}$, and a four-gluon vertex quadratic in $g_s$. The photon curvature is abelian, so no three-photon, four-photon or mixed photon–gluon vertex exists at dimension four. Gauge invariance holds only for the sum of the three gluon pieces, with vertex coefficients fixed in the ratio $1:g_s:g_s^2$. Photon self-interactions appear only as loop-induced higher-dimension Euler–Heisenberg terms.

## The One-Sentence Version
The gluon has cubic and quartic self-vertices fixed in the ratio $1:g_s:g_s^2$ by the non-abelian curvature square, while the photon has no self-coupling at dimension four.

## What This Simplification Omits
The full colour-tensor symmetry discussion, the explicit four-gluon contraction, the ghost–gluon boundary, and the detailed note on gauge-invariance cancellation among the three curvature terms are compressed. The full article gives the complete vertex formulas and checks.
