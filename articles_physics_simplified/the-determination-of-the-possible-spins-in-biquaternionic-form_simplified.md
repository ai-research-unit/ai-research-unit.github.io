# __The Determination of the Possible Spins in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-determination-of-the-possible-spins-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The regular module of $\mathbb{B}$ contains exactly three irreducible subcarrier spins — $0$, $\frac12$ and $1$ — distributed over two different module structures, left multiplication giving the spinor twice and conjugation giving the scalar and the vector, and there is no fourth because the only four-dimensional invariant subspace is the whole algebra, which is reducible.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the biquaternion algebra; $e_t$ the unit, $i$ the scalar imaginary, $\vec e_x,\vec e_y,\vec e_z$ the quaternion units; $\tilde S_\Psi^2$ the Casimir with $\tilde S_\Psi^2=\frac{h^2}{4\pi^2}s(s+1)e_t$, $s$ the spin (highest weight), $2s+1$ the number of states; $\tilde S_{\Psi,k}=\frac{h}{4\pi}i\vec e_k$ the spin operators, $\tilde S_{\Psi,3}$ the component along an axis; $\tilde\Pi_{\mathrm{id},\pm}(\vec u)=\frac12(e_t\pm i\vec u)$ idempotents along the unit vector $\vec u$; $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ the Peirce planes; $\vec\Pi_{\mathrm{nil},\pm\mp}=\frac12(i\vec e_x\mp\vec e_y)$ the nilpotent mixed units; $Z=\mathbb C e_t$ the centre; $V=\ker\operatorname{tr}$ the traceless part with weight basis $\varepsilon_\pm,\varepsilon_0$; $\tilde S_{\Psi,\mathrm{adj},k}=\frac{h}{4\pi}\mathrm{ad}_{i\vec e_k}$ the adjoint-action generators; $\tilde P_\Phi$ the four-momentum with norm $N=\langle\tilde P_\Phi\rangle_\natural=-m^2c^2$; $SL(2,\mathbb{C})$ the Lorentz double cover, $E(2)$ the Euclidean group; $W_\imath$ the Pauli–Lubanski vector; $\theta_{\mathrm{sol}}$ the oriented solid angle; $h$ the action quantum, $c$ the speed of light, $m$ the mass.

## The Load-Bearing Ideas

### 1. Spin is a Casimir label, not a direction

Spin is the highest weight $s$ of the rotation action on a carrier, defined by the Casimir $\tilde S_\Psi^2=\frac{h^2}{4\pi^2}s(s+1)e_t$, which is a scalar on an irreducible carrier so that $s$ is one number for the whole carrier, with $2s+1$ states and $s\in\frac12\mathbb Z_{\ge0}$ — a scalar label, neither a vector nor a complex number. A direction needs an axis, so $\tilde S_{\Psi,3}=\frac{h}{2\pi}s_z$ on the state $|s,s_z\rangle$ labels states, and at $s=0$ the axis labels nothing; the classical spin vector $\langle\vec S\rangle=\frac{h}{2\pi}s\vec u$ is an expectation value, not the definition.

### 2. Two structures, two lists, one union

The product induces two actions of different kinds: left multiplication, an algebra homomorphism making $\mathbb B$ a left module over itself, which is the structure of a matter field; and conjugation, a group action whose differential is the Lie bracket, which is the structure of a vector field. The two actions give one list between them:

| structure | carrier | dimension | spin |
| --- | --- | --- | --- |
| left multiplication | $S_\pm=\mathbb B\tilde\Pi_{\mathrm{id},\pm}$ | $2$ | $\frac12$ |
| conjugation | $Z=\mathbb C e_t$ | $1$ | $0$ |
| conjugation | $V=\ker\operatorname{tr}$ | $3$ | $1$ |

The spin-half carrier occurs twice, as the two Peirce planes, and is one isomorphism class; the three spin values are the union of the two lists. The union is forced because distinct irreducible submodules intersect trivially, so their dimensions add; a carrier of spin $s$ has $2s+1$ states, and a single structure on $\mathbb B$ would have to contain $1+2+3=6$ of the algebra's four dimensions. And these two actions are the ones the product supplies without a choice: the right action is the mirror of the left and gives the same list.

### 3. The three carriers, concretely

Scalar. The centre $Z=\mathbb C e_t$ is fixed by conjugation, $u(ze_t)u^{-1}=ze_t$; the Casimir vanishes, the spin is $0$, there is one state, $\tilde S_{\Psi,k}e_t=0$ for all $k$, and there is no axis, no ladder, no polarisation and no double-cover sign, since a $2\pi$ rotation acts as the identity on $Z$. Its complex line is two real dimensions, with real form $\mathbb R e_t$ the real scalar of one degree of freedom; the Higgs is the observed spin-$0$ particle.

Spinor. The Peirce plane $S_+=\mathbb B\tilde\Pi_{\mathrm{id},+}$ has complex dimension two with basis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-+})$, $S_-$ is a module-isomorphic second copy, and with $\tilde S_{\Psi,k}=\frac{h}{4\pi}i\vec e_k$ one has $\tilde S_\Psi^2=\frac34\frac{h^2}{4\pi^2}e_t$, with $\tilde S_{\Psi,3}\tilde\Pi_{\mathrm{id},+}=+\frac{h}{4\pi}\tilde\Pi_{\mathrm{id},+}$ and $\tilde S_{\Psi,3}\vec\Pi_{\mathrm{nil},-+}=-\frac{h}{4\pi}\vec\Pi_{\mathrm{nil},-+}$. The ladders are $\tilde S_{\Psi,\pm}=\frac{h}{2\pi}\vec\Pi_{\mathrm{nil},\pm\mp}$ with $\tilde S_{\Psi,\pm}^2=0$; at an axis $\vec u$ the idempotents $\tilde\Pi_{\mathrm{id},\pm}(\vec u)$ generate copies $S_\pm(\vec u)$ and are the two outcomes of a measurement along $\vec u$ — pure states of the algebra, not two vectors of one module. The double cover is the algebra's own: a $2\pi$ rotation is multiplication by $-e_t$, which acts as $-\mathrm{id}$ on every copy, so a state returns to itself only up to sign. This is the electron, the quarks and the leptons.

Vector. The traceless part $V=\ker\operatorname{tr}$ has complex dimension three with weight basis $\varepsilon_\pm=\mp\frac{1}{\sqrt2}(\vec e_x\pm i\vec e_y)$, $\varepsilon_0=\vec e_z$, the signs being the Condon–Shortley phase chosen so that ladder coefficients are positive; with $\tilde S_{\Psi,\mathrm{adj},k}=\frac{h}{4\pi}\mathrm{ad}_{i\vec e_k}$ one has $\tilde S_{\Psi,\mathrm{adj}}^2=2\frac{h^2}{4\pi^2}\mathrm{id}_V$ and $\tilde S_{\Psi,\mathrm{adj},3}\varepsilon_\pm=\pm\frac{h}{2\pi}\varepsilon_\pm$, $\tilde S_{\Psi,\mathrm{adj},3}\varepsilon_0=0$, the ladders moving by $\sqrt2\frac{h}{2\pi}$, giving $C=2\frac{h^2}{4\pi^2}$ on all three states — the value $\frac{h^2}{4\pi^2}s(s+1)$ at $s=1$. A vector field: in the rest frame of a massive vector the three weights are the three polarizations, and for a massless one the longitudinal state is removed and two helicities remain — the self-dual and anti-self-dual halves of the field strength, $\vec E+ic\vec B$ and $\vec E-ic\vec B$. The removal is a property of the momentum, not of the carrier: the mass shell is the level set $N=-m^2c^2$ of the four-momentum norm, and on the massless cone $N=0$ the longitudinal direction is lost.

### 4. Why there is no fourth

An irreducible carrier of spin $s$ has $2s+1$ states, and the irreducible subcarriers of $\mathbb B$ have dimensions $1$, $2$ and $3$; a fourth value would need a subcarrier of dimension $4$ or more. Under the left action the invariant subspaces have dimensions $0$, $2$ and $4$; under conjugation $0$, $1$, $3$ and $4$; the only four-dimensional one is $\mathbb B$ itself, which is reducible, so no such carrier exists. Spin $\frac32$ would need dimension $4$ and spin $2$ dimension $5$; neither is a subcarrier, and the graviton, being spin $2$, lives in the traceless symmetric square of $V$ instead. The match with the observed spins is a match of labels: the algebra does not say which particle carries which, and does not derive the particle content.

### 5. Mass, statistics, and the classical limit

The little group is the stabiliser $G_{\tilde P,\Phi}=\{\tilde U\in SL(2,\mathbb{C}):\tilde U\tilde P_\Phi\tilde U^{*}=\tilde P_\Phi\}$; for a timelike momentum it is $SU(2)$, whose irreducible representations are the spin representations with $2s+1$ rest-frame states, and for a null momentum it is the double cover of $E(2)$ — the passage that makes the massless count two rather than three. The covariant label is the Pauli–Lubanski vector $W_\imath=\frac12\sum\epsilon_{\imath\jmath\rho\sigma}M_{\jmath\rho}P_\sigma$, with $W_0=0$ and $\vec W=mc\vec S$ in the rest frame, so $\vec W^2=\frac{h^2}{4\pi^2}m^2c^2s(s+1)$; under left multiplication the algebra carries the chiral spinor $(\frac12,0)$ with multiplicity two, under conjugation the four-vector $(\frac12,\frac12)$. The exchange sign of a spin-$s$ state is $(-1)^{2s}$: integer spin gives $+1$, half-integer $-1$; the algebraic split matches the two classes, since the half-integer carrier is the left module on which $-e_t$ acts as $-1$ and the integer carriers are $Z$ and $V$ on which $-e_t$ acts trivially — but this does not prove the spin–statistics theorem, which is imported from quantum field theory. In the coherent-state path integral the kinetic term is the Wess–Zumino term $S_{WZ}=i\frac{h}{2\pi}\oint\langle z|\partial/\partial r_t^{\prime}|z\rangle dr_t^{\prime}=-\frac{h}{2\pi}s\,\theta_{\mathrm{sol}}$, so the direction is the loop on the sphere and the spin is the coefficient; the Berry phase carries the factor $s$ and the classical Hannay angle does not, and the vector picture is the classical limit.

## Five-Sentence Summary

1. Spin is the Casimir label $s$ in $\tilde S_\Psi^2=\frac{h^2}{4\pi^2}s(s+1)e_t$, with $2s+1$ states, and a direction is only a state label.
2. Two actions of the product give the lists: left multiplication the spinor twice, conjugation the scalar and the vector, and their union is forced by $1+2+3=6>4$.
3. The carriers are the complex line $Z$, the Peirce planes $S_\pm$ with nilpotent ladders and the $-e_t$ double-cover sign, and $V$ with three polarizations reducing to two helicities on the massless cone.
4. There is no fourth spin, because dimensions $1$, $2$, $3$ exhaust the irreducible subcarriers and the only four-dimensional invariant subspace is the reducible whole algebra.
5. The little group, the Pauli–Lubanski vector and the $(-1)^{2s}$ exchange sign place the labels relativistically and statistically, with the theorem itself imported, and the Wess–Zumino term marks the classical limit.

## One-Sentence Version

The biquaternion algebra's regular module yields exactly the spins $0$, $\frac12$ and $1$ — as the scalar, the twice-occurring spinor and the vector — and no fourth, because the irreducible subcarrier dimensions are $1$, $2$ and $3$ and the three values are a union of two module structures rather than the constituents of one.

## What This Simplification Omits

- The coherent-state construction and the full path-integral discussion, the detailed Lorentz-label analysis, the proof details for the adjoint Casimir, the notation table, and the further-reading references.

Kept: the claim; the symbol list; the Casimir definition with the 2s+1 count and the axis caveat; the two-structures table, the dimension arithmetic and the no-choice argument; all three carriers with their operators, ladders, signs, polarizations and the massless removal; the no-fourth proof with all the invariant-subspace dimensions; the little group, Pauli–Lubanski and Lorentz labels; the exchange sign with the imported-theorem boundary; the Wess–Zumino coefficient and the Berry-versus-Hannay distinction.
