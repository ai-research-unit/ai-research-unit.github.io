# __The Kinetic Momentum: A Bracket That Does Not Close (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-kinetic-momentum-a-bracket-that-does-not-close.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Minimal coupling replaces the canonical momentum $\vec p$ by the mechanical one $\vec\pi=\vec p-q\vec A$, and the two halves of the canonical relation treat that shift differently: $[r_j,\pi_{\imath}]=i\frac{1}{2\pi}\delta_{j\imath}$ is blind to any shift by a function of position, while $[\pi_j,\pi_{\imath}]=i\frac{1}{2\pi}q\,\varepsilon_{j\imath l}B_l$ sees only the non-gradient ones — so the field lives in the difference between the two invariance groups, and the kinetic angular momentum $\tilde L_{\mathrm{kin}}$ does not close on itself, its bracket being the rotation bracket plus a multiplication term $q\,r_{\imath}(\vec r\cdot\vec B)$.

**Symbols:** $\vec r=(r_x,r_y,r_z)$ position; $\vec p$ canonical momentum; $\vec\pi=\vec p-q\vec A$ mechanical momentum; $q$ the charge; $\vec A$ the vector potential, $\vec B$ the field strength, $B_l$ its components; $\varepsilon_{j\imath l}$ the Levi-Civita symbol; $\frac{1}{2\pi}$ the unit of action; $\digamma_{\mathrm{cph}}$ a scalar phase function; $\tilde L_{\mathrm{orb}}$ and $\tilde L_{\mathrm{kin}}$ the two angular momenta; $m$ the mass.

## The Load-Bearing Ideas

### 1. The first half of the relation fixes the momentum only up to a function of position

In the framework's units the canonical relation is $[r_j,p_{\imath}]=i\frac{1}{2\pi}\delta_{j\imath}$, and the mechanical momentum satisfies the same relation in one line, $[r_j,\pi_{\imath}]=[r_j,p_{\imath}]-q[r_j,A_{\imath}]=i\frac{1}{2\pi}\delta_{j\imath}$, because the vector potential is a function of position and commutes with it. Any shift by a function of position leaves it untouched, $[r_j,p_{\imath}+f_{\imath}(\vec r)]=i\frac{1}{2\pi}\delta_{j\imath}$; conversely, if two momenta give the same bracket with position their difference commutes with position, and on the Schrödinger carrier the commutant of the position operators is the algebra of functions of position. So the relation fixes the generator of translations and leaves free everything that multiplies; it cannot tell a relabelling from a physical field, accepting both without comment.

### 2. The second half is not blind

For the canonical momentum the components commute, $[p_j,p_{\imath}]=0$; for a shifted momentum $[p_j+f_j,p_{\imath}+f_{\imath}]=i\frac{1}{2\pi}(\partial_{\imath} f_j-\partial_j f_{\imath})$, which vanishes exactly when the shift is a gradient. Minimal coupling takes $f_{\imath}=-qA_{\imath}$ and gives the field strength, $[\pi_j,\pi_{\imath}]=i\frac{1}{2\pi}q\,\varepsilon_{j\imath l}B_l$ — the commutator the Landau-level article builds on, here read as the exact measure of how far minimal coupling is from a relabelling.

| Shift | $[r_j,P_{\imath}]$ | $[P_j,P_{\imath}]$ | Unitary implementation |
| --- | --- | --- | --- |
| $f_{\imath}=\partial_{\imath}\digamma_{\mathrm{cph}}$ | $i\frac{1}{2\pi}\delta_{j\imath}$ | $0$ | yes |
| $f_{\imath}=-qA_{\imath}$, $\vec B\ne0$ | $i\frac{1}{2\pi}\delta_{j\imath}$ | $i\frac{1}{2\pi}q\,\varepsilon_{j\imath l}B_l$ | no |

A gradient shift is implemented by the central phase, so it is a relabelling and no observable changes; on a simply-connected region where $\vec B\ne0$ no single-valued $\digamma_{\mathrm{cph}}$ exists, so the shift is physics.

### 3. Two angular momenta, differing by a term quadratic in position

$\tilde L_{\mathrm{orb},i}=\varepsilon_{\imath\jmath\ell}r_jp_{\imath} e_t$ generates rotations of the wavefunction; $\tilde L_{\mathrm{kin},i}=\varepsilon_{\imath\jmath\ell}r_j\pi_{\imath} e_t$ is the moment of the mechanical momentum, the quantity a torque acts on. They differ by the vector potential, $\vec L_{\mathrm{kin}}=\vec L_{\mathrm{orb}}-q\,\vec r\times\vec A$; in the symmetric fixing condition $\vec A=\frac12\vec B\times\vec r$ with $\vec B=B\vec u_z$ this reads $\tilde L_{\mathrm{kin},z}=\tilde L_{\mathrm{orb},z}-\frac{qB}{2}(r_x^{2}+r_y^{2})e_t$. The correction is quadratic in position and grows with the orbit, not removable by a choice of representative because $\vec B$ is invariant; verified on a spectral grid to a relative residual of $2.8\times10^{-16}$.

### 4. The bracket of the kinetic angular momentum does not close

With $\vec B$ uniform, $[\tilde L_{\mathrm{kin},i},\tilde L_{\mathrm{kin},j}]=i\frac{1}{2\pi}\varepsilon_{\imath\jmath\ell}(\tilde L_{\mathrm{kin},k}+q\,r_{\imath}(\vec r\cdot\vec B))$ — the rotation bracket plus one term that carries no derivative, is quadratic in position and vanishes with the field. The reduction uses only $[r_j,\pi_{\imath}]=i\frac{1}{2\pi}\delta_{j\imath}$ and $[\pi_j,\pi_{\imath}]=i\frac{1}{2\pi}q\varepsilon_{j\imath l}B_l$ with $\vec B$ commuting with $\vec r$; it was verified symbolically on the word algebra with $\frac{1}{2\pi}$, $q$ and $\vec B$ symbolic, returning the free bracket as $q\to0$. What fails is closure, not consistency: Jacobi holds because the bracket is a commutator, but the commutator of two generators leaves the span, since the anomaly is a multiplication operator while the generators contain a derivative. No repair works — rescaling rescales the anomaly, linear redefinition leaves it outside the span, and at $q=0$ the bracket closes exactly, so the failure is a property of the field.

### 5. What is conserved, and what the algebra holds

In the symmetric fixing condition with $H=\frac{1}{2m}(\pi_x^{2}+\pi_y^{2})$, the canonical angular momentum is conserved, $[\tilde L_{\mathrm{orb},z},H]=0$, while $[\tilde L_{\mathrm{kin},z},H]=-\frac{qB}{2}[(r_x^{2}+r_y^{2}),H]$ with $[(r_x^{2}+r_y^{2}),H]=\frac{i}{\pi m}\vec r_\perp\cdot\vec\pi_\perp+\frac{1}{2\pi^{2}m}$, which does not vanish. Checked on the same spectral grid: the canonical commutator returns $3.1\times10^{-42}$ relative to the energy scale, zero to machine precision, while the kinetic one matches the closed form. So the angular momentum conserved in the Landau problem is the canonical one; classically the particle feels a torque $\vec r\times(q\vec v\times\vec B)$ whose $z$ component is $-\frac{qB}{2}d(r_x^{2}+r_y^{2})/dt$. The anomaly sits where the field strength sits: real, position-dependent, times $e_t$, central in the quaternion factor and carrying no derivative or direction; inside $\mathbb B$ no commutator of two algebra elements can hold it, since every such commutator has zero scalar part. Not claimed: no bracket differing from the standard one, no prediction distinguishing the reformulation, and no repair of the non-closure — the anomaly is the magnetic torque, not a defect.

## Five-Sentence Summary

1. The first half of the canonical relation holds for both momenta and for any shift by a function of position.
2. The second half holds only for gradient shifts, so the field strength measures how far minimal coupling is from a relabelling.
3. The kinetic angular momentum differs from the orbital one by $-q\vec r\times\vec A$, a term quadratic in position.
4. Its bracket is the rotation bracket plus $q\,r_{\imath}(\vec r\cdot\vec B)$, a multiplication operator, so the algebra does not close.
5. Only the canonical angular momentum is conserved, matching the classical magnetic torque.

## One-Sentence Version

The field strength is exactly the failure of the mechanical momentum's bracket to be a relabelling, and the same failure appears one rank up as a non-closing kinetic angular momentum.

## What This Simplification Omits

- The introduction's cross-references; the textbook-objection section; the numerical grids in detail; the finite-shadow open question; the notation table and further reading.

Kept: the claim; the symbol list; both halves of the relation with the shift table; the two angular momenta with the $2.8\times10^{-16}$ check; the non-closure with its symbolic verification; and the conservation statement with the $3.1\times10^{-42}$ check.
