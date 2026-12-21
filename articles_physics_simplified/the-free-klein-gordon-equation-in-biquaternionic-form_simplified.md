# __The Free Klein–Gordon Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-free-klein-gordon-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion Klein–Gordon equation $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi=0$ has a central scalar operator with real coefficients, so it is exactly four decoupled scalar equations, its spin-zero field is one complex number and not four, its dispersion relation is the textbook one, and the framework's $\mathbb{B}_\Psi/\mathbb{B}_\Phi$ split does not organize it — the doubling it needs is the spinor one.

**Symbols:** $\tilde\Xi=\Xi_te_t+\Xi_x\vec e_x+\Xi_y\vec e_y+\Xi_z\vec e_z$; $e_t=1$, $\vec e_{\imath}^2=-e_t$; $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial^2/\partial r_t^{\prime 2}$; $\nu_m=m$; $c=1$; $\mathbb{B}_C=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$ the centre; $\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi$ the Hermitian $\pm1$ eigenspaces; $\tilde\Upsilon_\Phi=i\frac{\omega}{2\pi}e_t+\vec\nu_\Phi$ the wave biquaternion; $\rho$ the charge density; $\theta_{\mathrm{rst}}=2\pi\nu_mr_t^{\prime}$ the rest phase; $f=e^{-i\theta_{\mathrm{rst}}}$.

## The Load-Bearing Ideas

### 1. The equation is four scalar equations

$\Box_\Phi$ is central and scalar with real coefficients, so $\Box_\Phi\tilde\Xi=\sum_{\imath}(\Box_\Phi\Xi_{\imath})e_{\imath}$ with no term mixing the coefficients: the biquaternion equation is the four scalar equations $(\Box_\Phi-4\pi^2\nu_m^2)\Xi_{\imath}=0$, one per direction. The equivalence runs both ways: the four hold if and only if the biquaternion one holds, and any four complex scalar solutions assemble into a $\mathbb{B}$-valued one. The operator is still the natural object to name, being the composition of the gradient with its quaternion conjugate, $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Box_\Phi$, where the mixed products cancel in pairs: for two spatial directions the two orderings contribute $-\vec e_{\imath}\vec e_{\jmath}$ and $-\vec e_{\jmath}\vec e_{\imath}=+\vec e_{\imath}\vec e_{\jmath}$, which sum to zero.

But the spin-zero field is smaller than the operator: its value is one complex number, in the centre, carrying an amplitude and a phase — the four coefficients are the operator's freedom, not the field's. The spin fixes the subspace that holds the solution, and for spin zero that subspace is $\mathbb{B}_C$.

### 2. The Lanczos parent, and the scalar restriction

The free Klein–Gordon equation is the spin-0 member of Lanczos's first-order system $\tilde\nabla_\Phi\tilde Q_1=2\pi\nu_m\tilde Q_2$, $\tilde\nabla_\Phi\tilde Q_2=2\pi\nu_m\tilde Q_1$, which is the parent of the Dirac, Proca and Maxwell equations. With $\tilde Q_1=A_0e_t$ and $\tilde Q_2=be_t$ the first equation forces $A_0$ to have no vector gradient, so $A_0$ and with it $b$ depends on $ir_t^{\prime}$ alone and the pair collapses to the scalar case.

### 3. Second order in time, and the conjugate pair

An equation second order in $r_t^{\prime}$ does not determine the field from its value alone: two data, $\tilde\Xi$ and $\partial\tilde\Xi/\partial r_t^{\prime}$, are required. The algebraic cause: with the mass as a shift, $((\tilde\nabla_\Phi)^{\natural}+2\pi\nu_m)(\tilde\nabla_\Phi-2\pi\nu_m)=\Box_\Phi+4\pi\nu_m\vec\nabla_\Phi-4\pi^2\nu_m^2$, whose cross term $4\pi\nu_m\vec\nabla_\Phi$ is first order and does not cancel — and in general cancellation needs $B=-A$ with $A\vec e_{\imath}+\vec e_{\imath} A=0$ for all three spatial units, and an element that anticommutes with all three must vanish. The full proof, the symbol reading and the block determinant are §*The First-Order Root of the Biquaternion Klein–Gordon Operator* of the full article.

The physical counterpart is the conjugate pair: since $\Box_\Phi$ is real, $\tilde\Xi$ a solution implies $\tilde\Xi^{*}$ a solution, and for the complex scalar field $\Xi$ and $\Xi^{*}$ are independent data. Three operations must be kept apart: multiplication by the central $i$ is a real-linear isomorphism exchanging the sectors; complex conjugation $\bar{\cdot}$ acts on the coefficients, is an automorphism, and preserves each sector; Hermitian conjugation ${}^{*}$ is the map whose eigenspaces define the sectors. Concretely, for $\tilde\Xi=e_t+i\vec e_x\in\mathbb{B}_\Psi$: $\tilde\Xi^{*}=e_t-i\vec e_x\in\mathbb{B}_\Psi$ while $i\tilde\Xi=ie_t-\vec e_x\in\mathbb{B}_\Phi$ — so the pair $(\tilde\Xi,\tilde\Xi^{*})$ is not the sector pair.

### 4. A vector coefficient does factor

The obstruction is for a scalar coefficient; Alexeyeva's vector coefficient fares differently: with $\vec\nabla_+=\partial/\partial\tau+i\vec\nabla_\Phi$, $\vec\nabla_-=\partial/\partial\tau-i\vec\nabla_\Phi$ and $\vec F$ a constant complex vector, $(\vec\nabla_--\vec F)\circ(\vec\nabla_++\vec F)=\Box_A+(\vec F,\vec F)+2i(\vec F,\vec\nabla_\Phi)$, with $\Box_A=\partial_\tau^2-\Delta_\Phi$ — the Klein–Gordon–Fock operator with $m^2=(\vec F,\vec F)$ plus a first-order directional term. Its fundamental solution is elementary: a $\delta$-layer on the forward light cone and one on the backward, weighted by $\exp(i\theta_{\mathrm{spa}})$ and by an arbitrary $a\in\mathbb{C}$. The kernel is simpler than the standard one: the ordinary massive symbol $\omega^2-|\vec\zeta|^2-4\pi^2\nu_m^2$ has its zero set on a two-sheeted hyperboloid, while this one's is on the cone. Reading $\vec F=-E-iH$ with real $E$ and $H$, the real part is a constant shift of the wave vector — a drift of the pattern, not a change of the dispersion.

### 5. Plane waves and the dispersion relation

With $\tilde\Upsilon_\Phi=i\frac{\omega}{2\pi}e_t+\vec\nu_\Phi$ and $\tilde R_\Phi=ir_t^{\prime}e_t+\vec r$, the phase $2\pi\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural})=2\pi(-\nu_t^{\prime}r_t^{\prime}+\vec\nu_\Phi\cdot\vec r)$ is real for $\nu_t^{\prime}=\omega/(2\pi)$; on $\tilde\Xi=\tilde\Xi_0\exp(-i\theta_{\mathrm{pwp}})$ the exponent is central so the exponential is central, and $\Box_\Phi\tilde\Xi=4\pi^2(\nu_t^{\prime 2}-\nu_\Phi^2)\tilde\Xi$.

The mass shell is $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\nu_m^2$, that is $-\nu_t^{\prime 2}+\nu_\Phi^2=-\nu_m^2$, giving $\omega^2=4\pi^2(\nu_\Phi^2+\nu_m^2)$, the dispersion of *The Three Wavenumbers of a Particle*. The two branches $\omega=\pm2\pi\sqrt{\nu_\Phi^2+\nu_m^2}$ are one dispersion relation with opposite signs, not two equations, and no choice of $\vec\nu_\Phi$ or $m$ removes the negative root; a cosine of each sign was checked to solve the one equation, with a residual that falls as $h^2$.

### 6. The current and its two defects

For $\tilde\Xi=\Xi e_t\in\mathbb{B}_C$, $\tilde J_\Phi=i\rho e_t+\vec j\in\mathbb{B}_\Phi$ with $\rho=\frac{i}{4\pi\nu_m}(\tilde\Xi^{*}\partial_{r_t^{\prime}}\tilde\Xi-\tilde\Xi\partial_{r_t^{\prime}}\tilde\Xi^{*})$ and $\vec j=-\frac{i}{4\pi\nu_m}(\tilde\Xi^{*}\vec\nabla_\Phi\tilde\Xi-\tilde\Xi\vec\nabla_\Phi\tilde\Xi^{*})$ — one constant $1/(4\pi\nu_m)$ in both components; conservation is $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi)=0$, equivalently $\partial_{r_t^{\prime}}\rho+\vec\nabla_\Phi\cdot\vec j=0$, a one-line verification. The current lies in the material sector, as the four-current of relativistic mechanics does.

Two defects: $\rho$ is not positive definite — for the positive-frequency wave $\rho=\frac{\nu_t^{\prime}}{\nu_m}|N|^2>0$, while for the negative-frequency branch the same computation gives $\rho<0$ with the same magnitude, so the branches carry opposite charges; and the equation is not a single-particle equation, since a one-particle interpretation needs a positive conserved probability and a stable notion of "the" state.

### 7. The sector split does not fit

Write $\tilde\Xi=\tilde\Xi_++\tilde\Xi_-$ with each part in one sector: since $\Box_\Phi$ is central, real and scalar, $\Box_\Phi\tilde\Xi_\pm=(\Box_\Phi\tilde\Xi)_\pm$, so the field solves the equation if and only if each part does separately — there is no coupling equation and the decomposition is not one into independent physical fields. And $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi_+=0$ implies the same for $i\tilde\Xi_+\in\mathbb{B}_\Phi$, so the two sectors host two copies of the same real solution space, exchanged by multiplication by $i$. The doubling the second-order structure actually needs is not this: it is the Hamiltonian doubling (field and rate of change) or the spinor-module doubling, the square root acting on the carrier $\mathbb{B}\tilde Q_{\mathrm{id}}\cong\mathbb{C}^2$ and on its complex conjugate. The verdict: the second-order Klein–Gordon structure does not fit the $\mathbb{B}_\Phi/\mathbb{B}_\Psi$ split naturally.

### 8. The rest-mass phase, and the ledger

At $\vec\nu_\Phi=0$ the dispersion gives $\nu_t^{\prime}=\pm\nu_m$ and $|\nu_t^{\prime}|\ge\nu_m$ on every branch, so $f=e^{-i\theta_{\mathrm{rst}}}=e^{-i\theta_{\mathrm{pwt}}}$ is the zero-momentum solution, a central phase of unit modulus — the two angles being one angle in two variables, equal because $r_t^{\prime}$ and $t^{\prime}$ are the same length and $\omega_m=2\pi\nu_m$.

Dividing it out is exact: since $\partial f/\partial r_t^{\prime}=-2\pi i\nu_mf$, $(\Box_\Phi-4\pi^2\nu_m^2)(f\chi)=f(-\partial^2/\partial r_t^{\prime 2}+4\pi i\nu_m\partial/\partial r_t^{\prime}+\Delta_\Phi)\chi$, the cancellation identical and not asymptotic, with no solution lost because $f$ has unit modulus; what it costs is order, not accuracy — the second derivative stays and $\nu_m$ becomes a coefficient on the first. Two properties: $f$ is central, so it acts on the four coefficients alike and preserves each sector; and $f^{*}=f^{-1}$, so the Hermitian norm is unchanged. The one quantity that changes is the density, because the density is quadratic and carries a derivative: $\rho[f\chi]=\rho[\chi]+|\chi|^2$, the added term being the density the rest mode carries by itself, and the sign rule is untouched — $\rho$ follows the sign of $\nu_t^{\prime}$.

The ledger: the biquaternion form is a relabelling for the equation itself — central scalar operator, one complex scalar field, one complex equation, textbook dispersion, no prediction added. Three things are genuinely rearranged: the wave operator is a biquaternion norm and the mass shell the same norm on the four-wavevector, $\tilde P_\Phi\tilde P_\Phi^{\natural}=-\nu_m^2$; the current's home is explicit, in $\mathbb{B}_\Phi$ with conservation a scalar projection; and the two "imaginary" operations are separated — the central $i$ sector-exchanging and frequency-preserving, conjugation sector-preserving and frequency-reversing. The honest bottom line is a negative result about the framework's central structural claim: the second-order relativistic equation does not organize itself by $\mathbb{B}_\Phi/\mathbb{B}_\Psi$.

## Five-Sentence Summary

1. Because the operator is central and scalar with real coefficients, the biquaternion equation is exactly four decoupled scalar equations, while the spin-zero field itself is one complex number in the centre.
2. Second order in time means two data, an algebraic obstruction to a single square root, and a conjugate pair in which $\Xi$ and $\Xi^{*}$ are independent.
3. The plane waves give the standard dispersion relation with two frequency branches, the negative root being unavoidable.
4. The conserved current lies in the material sector, but its density is not positive definite and the equation is not a single-particle equation.
5. The sector split does not organize the equation — the two sectors are $i$-images of one solution space — and the rest-mass phase can be divided out exactly at the cost of order.

## One-Sentence Version

The biquaternion Klein–Gordon equation is a relabelling of the textbook scalar equation whose value is one complex number, and its second-order structure requires spinor doubling rather than the framework's sector split.

## What This Simplification Omits

- The non-relativistic limit, the open questions, the summary, the notation table, the further reading, and the derivation details of Alexeyeva's fundamental solution.

Kept: the claim; the symbol list; the four-equation equivalence with the mixed-product cancellation; the spin-zero-is-one-complex-number statement; the Lanczos system and its scalar restriction; the two-data and no-single-square argument with the general cross-term condition; the conjugate pair with the three operations and the explicit $\tilde\Xi^{*}$ versus $i\tilde\Xi$ example; Alexeyeva's factorisation, its mass from the coefficient's norm, the directional term, the cone kernel and the $E$/$H$ reading; the plane-wave phase and $\Box_\Phi$ action; the mass shell, the $\omega^2$ display and its $E,p$ translation; both branches with the irreducible negative root and the $h^2$ check; the current with both components, the conservation form and its one-line verification; both defects with $\rho>0$ and $\rho<0$; the sector analysis with the $i$-image and the verdict; both doubling candidates with the Peirce carrier; the rest phase, the exact division with its explicit display, the unit modulus, the central and sector properties, the $\rho[f\chi]=\rho[\chi]+|\chi|^2$ change and the sign rule; and the ledger's relabelling verdict with its three rearrangements.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the two values the real field carries, and the projection read is the sign of the frequency.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
