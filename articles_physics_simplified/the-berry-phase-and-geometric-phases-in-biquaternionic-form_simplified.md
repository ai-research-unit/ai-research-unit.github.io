# __The Berry Phase and Geometric Phases in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-berry-phase-and-geometric-phases-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Berry connection is carried by the spinor and not by the idempotent — $2\operatorname{Sc}(\tilde Q_{\mathrm{id}}\partial\tilde Q_{\mathrm{id}})=0$ identically — so in the algebra it is $\mathcal A_{\imath}=i\operatorname{Sc}(\tilde\Xi^{\dagger}\partial\tilde\Xi)/\operatorname{Sc}(\tilde\Xi^{\dagger}\tilde\Xi)$, an abelian $\mathrm U(1)$ connection on parameter space whose curvature $\mathcal F=d\mathcal A$ integrates to $-\frac{\theta_{\mathrm{sol}}}{2}$ on a cap loop and to the integer Chern number $C_+=-1$ over the closed Bloch sphere; it shares the structure group and transformation law of the framework's electromagnetic connection but is not that connection.

**Symbols:** $R$ the real parameters; $\tilde H_{\Psi,\mathrm{ham}}(R)$; $\tilde\Pi_{\mathrm{id},++}(\vec u_R),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_R)$ the instantaneous eigen-idempotents; $\tilde\Xi_+$ the spin-up spinor in the minimal left ideal $\mathbb B\tilde\Pi_{\mathrm{id},++}$; $\mathcal A$ the Berry connection; $\mathcal F_{\imath\jmath}=\partial_{\imath}\mathcal A_{\jmath}-\partial_{\jmath}\mathcal A_{\imath}$ the curvature; $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$ the cap solid angle; $C_\pm$ the Chern numbers; $\mathcal G_{\mathrm{gap}}$ the gap; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The idempotent is blind to the connection; the spinor carries it

For any smooth family of idempotents with $2\operatorname{Sc}\tilde Q_{\mathrm{id}}=1$, $2\operatorname{Sc}(\tilde Q_{\mathrm{id}}\partial/\partial R_{\imath}\tilde Q_{\mathrm{id}})=0$: differentiating $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ gives $\partial\tilde Q_{\mathrm{id}}=(\partial\tilde Q_{\mathrm{id}})\tilde Q_{\mathrm{id}}+\tilde Q_{\mathrm{id}}\partial\tilde Q_{\mathrm{id}}$, whose scalar part relates $2\operatorname{Sc}\partial\tilde Q_{\mathrm{id}}$ to $4\operatorname{Sc}(\tilde Q_{\mathrm{id}}\partial\tilde Q_{\mathrm{id}})$, and the former vanishes because the normalisation is constant. The lemma is the algebraic statement that a rank-one Hermitian idempotent carries no phase information; the carrier is the spinor $\tilde\Xi_+(\theta,\theta_{\mathrm{azm}})=\cos\frac{\theta}{2}E_{11}+\exp(i\theta_{\mathrm{azm}})\sin\frac{\theta}{2}E_{21}$ of the minimal left ideal, related to the state by $\tilde\Pi_{\mathrm{id},++}=\tilde\Xi_+\tilde\Xi_+^{\dagger}/(2\operatorname{Sc}(\tilde\Xi_+^{\dagger}\tilde\Xi_+))$. The density matrix forgets the spinor's phase, and that forgotten phase is exactly what the Berry connection measures.

### 2. The connection is an abelian $\mathrm U(1)$ connection

$\mathcal A_{\imath}=i\frac{\operatorname{Sc}(\tilde\Xi^{\dagger}\partial/\partial R_{\imath}\tilde\Xi)}{\operatorname{Sc}(\tilde\Xi^{\dagger}\tilde\Xi)}$ is the standard Berry connection written through the scalar part; it is real, since normalisation makes $\operatorname{Sc}(\tilde\Xi^{\dagger}\partial\tilde\Xi)$ purely imaginary, and under $\tilde\Xi\mapsto e^{i\theta_{\mathrm{cph}}}\tilde\Xi$ it transforms as $\mathcal A_{2,\imath}=\mathcal A_{\imath}-\partial\alpha/\partial R_{\imath}$. That is the law of an abelian connection, the same as the electromagnetic $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$; the structure group is the $*$-unitary part of the centre, $\mathrm U(1)=\mathrm U(\mathbb B_C)\subset\mathbb B_C\subset\mathbb B$. The curvature $\mathcal F_{\imath\jmath}=\partial_{\imath}\mathcal A_{\jmath}-\partial_{\jmath}\mathcal A_{\imath}$ is rephasing invariant and local, while the connection is not; like the connection, it cannot be written as $\operatorname{Sc}(\tilde Q_{\mathrm{id}}d\tilde Q_{\mathrm{id}})$. A single-valued rephasing shifts a closed-loop holonomy by $2\pi k$, the winding number — the integer ambiguity.

### 3. The two routes agree on the spinning field

For $\tilde H_{\Psi,\mathrm{ham}}=\frac12i\vec R(r'_t)$ with $\vec R=R(\sin\theta_0\cos(\omega r'_t/c),\sin\theta_0\sin(\omega r'_t/c),\cos\theta_0)$, the loop is the circle $\theta=\theta_0$ with gap $\mathcal G_{\mathrm{gap}}=R$ everywhere, so the adiabatic theorem applies. The connection is $\mathcal A_\theta=0$, $\mathcal A_{\theta_{\mathrm{azm}}}=-\sin^{2}\frac{\theta}{2}=-\frac{1-\cos\theta}{2}$, i.e. $\mathcal A=-\frac{1-\cos\theta}{2}d\theta_{\mathrm{azm}}$, regular at the north pole and singular at the south — a Dirac string requiring a second patch. The curvature is $\mathcal F=-\frac12\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$; the line integral gives $-\frac{1-\cos\theta_0}{2}\cdot2\pi=-\frac{\theta_{\mathrm{sol}}}{2}$ and the cap surface integral gives $-\frac12\cdot2\pi(1-\cos\theta_0)=-\frac{\theta_{\mathrm{sol}}}{2}$. The agreement, checked numerically for every loop in the family:

| $\theta_0$ | $30^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ | $150^\circ$ |
| --- | --- | --- | --- | --- | --- |
| $\gamma_+$ line | $-0.4209$ | $-1.5708$ | $-3.1416$ | $-4.7124$ | $-5.8623$ |
| $\gamma_+$ surface | $-0.4209$ | $-1.5708$ | $-3.1416$ | $-4.7124$ | $-5.8623$ |

The result is speed independent: a non-uniform $\theta_{\mathrm{azm}}(r'_t)=2\pi(r'_t/T)^{3}$ changes nothing, and the equator gives $\gamma_+=-\pi$. The $2\pi$ ambiguity is exhibited by the spin-down branch: $\mathcal A_{(-),\theta_{\mathrm{azm}}}=+\frac{1-\cos\theta}{2}$ in the north representative, giving $+\frac{\theta_{\mathrm{sol}}}{2}$, while the south representative $-\cos^{2}(\theta/2)$ differs from it by exactly $1$.

### 4. Only a closed surface quantises

The cap flux $-\pi(1-\cos\theta_0)$ is continuous in the loop, running from $0$ to $-2\pi$; the closed-sphere integral is $\int_{S^{2}}\mathcal F=-2\pi$, so the first Chern number of the spin-up eigenbundle is $C_+=\frac{1}{2\pi}\int_{S^{2}}\mathcal F=-1$, and the spin-down branch has $C_-=+1$ with equal and opposite curvature everywhere, the sum vanishing as required for complementary eigenlines of a trivial determinant line. The curvature is the field of a point degeneracy of charge $g=-\frac12$ at $\vec R=0$, since $\vec{\mathcal F}=-\frac12\frac{\vec u_R}{R^{2}}$, and $C_+=2g=-1$; but $\vec R=0$ is exactly where the gap closes, so the connection and the adiabatic theorem fail there. The integer is robust: distorting the direction field by a monotone $\Theta(\theta)$ leaves the integral $-2\pi$ independent of $\Theta$, verified at $s=0,\frac12,-\frac34,\frac{9}{10}$ in $\Theta(\theta)=\theta+s\sin\theta$.

### 5. When the eigenbundle exists: three cross-sections

The eigenvectors form a bundle only if three cross-sections exist: a continuous eigenvalue branch $s_1$, a continuous choice of eigenspace $s_2$ into the Grassmannian, and a nowhere-zero eigenvector field $s_3$; by the Gottlieb classification the $k$-spectral bundles correspond to cross-sections of the composite $\pi_x\circ\pi_y:L_2\to B$. For a two-band Hamiltonian over the Bloch sphere all three exist, because the eigenvalues $\eta_\pm=h_t\pm\lvert\vec h_\Psi\rvert$ are continuous and exchange only where $\lvert\vec h_\Psi\rvert=0$; the article records this classification without using it, taking from it the sharp form of the "gap does not close along the surface" assumption. The abelian case requires a non-degenerate level: for a single-qubit Hamiltonian the only degenerate case is $\vec h_\Psi=0$.

### 6. What it is not

The Berry connection is literally the standard one rewritten through the Hermitian form; it is not the framework's spacetime connection $\tilde A_\Phi$. They share the structure group $\mathrm U(1)$, the additive transformation law and the curvature definition, but they differ in everything else: the base space is the parameter sphere rather than spacetime, and the object is a real scalar one-form rather than a biquaternion in $\mathbb B_\Phi$. Not claimed: no deviation from standard physics is claimed, and the analogy is structural, not decorative.

## Five-Sentence Summary

1. The idempotent cannot carry the Berry connection, because its scalar part against its own derivative vanishes identically.
2. The spinor carries it, through $\mathcal A_{\imath}=i\operatorname{Sc}(\tilde\Xi^{\dagger}\partial_{\imath}\tilde\Xi)/\operatorname{Sc}(\tilde\Xi^{\dagger}\tilde\Xi)$, an abelian connection transforming by $-\partial_{\imath}\alpha$.
3. For a slowly rotating field the connection and the curvature give the same holonomy $-\theta_{\mathrm{sol}}/2$, verified at five polar angles and independent of speed.
4. The cap flux is continuous, but the closed Bloch sphere gives the quantised Chern numbers $C_+=-1$ and $C_-=+1$, robust under deformation.
5. The eigenbundle exists when three cross-sections exist, and the connection is not the framework's spacetime connection despite sharing its structure group and law.

## One-Sentence Version

The Berry phase lives on the spinor, not the state, and in the algebra it is an abelian connection on the parameter sphere whose cap integral is half the solid angle and whose closed-surface integral is a Chern number.

## What This Simplification Omits

- The introduction's advance list; the adiabatic-theorem statement in full; the minimal-coupling comparison table; the homotopy-theoretic classification details; the degenerate/abelian discussion; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the lemma with its proof sketch; the connection and its transformation law; the two-route example with the number table and the $2\pi$ ambiguity; the quantisation and robustness checks; the three cross-sections; and the not-the-spacetime-connection qualification.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
