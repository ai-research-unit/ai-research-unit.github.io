# __The Free Proca Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-free-proca-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Proca system is one biquaternion equation, $\tilde\nabla_\Phi\tilde F=4\pi^2\nu_m^2\tilde A_\Phi$ with $\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi-\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$, and the mass term alone does the structural work: it makes the Lorenz condition $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=0$ a consequence of the equation, breaks local invariance, and leaves three polarizations at each wavevector with $\omega^2=4\pi^2(\vec\nu_\Phi^2+\nu_m^2)$.

**Symbols:** $\tilde A_\Phi\in\mathbb{B}_\Phi$ the anti-Hermitian four-potential; $\tilde F\in\mathbb{B}_V$ the pure-vector field strength; $\tilde\nabla_\Phi$ the biquaternionic gradient; $\natural$ the quaternion conjugate; $\mathrm{Sc}$ the scalar part; $\Box_\Phi$ the d'Alembertian; $\nu_m=m$ the mass wave number; $S$ the Lorenz scalar; $\tilde\Upsilon_\Phi=i\frac{\omega}{2\pi}e_t+\vec\nu_\Phi$ the wave-number element; $\theta_{\mathrm{pwp}}$ the plane-wave phase; $A_t$ the temporal amplitude; $\vec a$ the spatial amplitude; $\kappa$ a coupling.

## The Load-Bearing Ideas

### 1. The equation, and why it is not a guess

The transcription replaces the four-vector by the material-sector biquaternion and the gradient by the biquaternionic gradient — a change of kind, not of notation, since $\tilde A_\Phi$ is an element of the algebra rather than a list of components. The equation is $\tilde\nabla_\Phi\tilde F=4\pi^2\nu_m^2\tilde A_\Phi$, the massive analogue of the companion Maxwell equation $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ with the source replaced by the mass term; with the mass carried by the mass length it reads $\tilde\nabla_\Phi\tilde F=m^2\tilde A_\Phi$.

It is fixed by two requirements and not by taste: the equation must reproduce the standard Proca system, and it must do so in the series' $i r_t^{\prime}$ convention without a change of metric.

The local transformation $\tilde A_\Phi\to\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$ leaves $\tilde\nabla_\Phi\tilde F$ unchanged but sends the mass term to $4\pi^2\nu_m^2(\tilde A_\Phi-\tilde\nabla_\Phi\Gamma)$, so the equation is preserved only if $\tilde\nabla_\Phi\Gamma=0$ — only for constant $\Gamma$. The transformation is therefore not a symmetry and there is no orbit to quotient by; the mass term is the only term in the density that is not invariant.

### 2. The Lorenz condition is implied, and the derivation uses three facts

Applying the conjugate gradient to both sides and using constant coefficients gives $\Box_\Phi\tilde F=4\pi^2\nu_m^2(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi$; taking the scalar part, and using that $\Box_\Phi$ is a central scalar operator preserving the scalar–vector split while $\tilde F$ is a pure vector, gives $0=4\pi^2\nu_m^2\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$, hence $S=0$ — the Lorenz condition, whose components are $\partial A_t/\partial R_t+\mathrm{div}\,\vec A=0$.

Three facts suffice: the field strength is a pure vector, the d'Alembertian is central and scalar, and the mass coefficient is finite. The biquaternion form is the cleanest place where the algebra does work the index notation leaves implicit.

### 3. The massless limit is continuous in three things and discontinuous in three

| continuous | discontinuous |
|---|---|
| the principal symbol (mass is a constant added to the d'Alembertian) | the constraint changes status |
| the left-hand side $\tilde\nabla_\Phi\tilde F$, written once in both equations | the count falls from three to two |
| the carrier: $\mathbb{B}_\Phi$ is closed under the Proca operator | local invariance emerges |

The carrier's continuity is the one that matters for the framework: the Proca and Maxwell potentials live in the same sector, so the difference between the theories is a constraint and not a change of kind.

Contracting the sourced equation with $\partial_{\jmath}$, the first term vanishes identically because $\partial_{\jmath}\partial_{\imath}$ is symmetric while $F_{\imath\jmath}$ is antisymmetric, giving $4\pi^2\nu_m^2\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath} A_{\jmath}=\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath} J_{\jmath}$ — the antisymmetry checked on one hundred random amplitudes and wavevectors to $2.9\times10^{-15}$. For $\nu_m\neq0$ and $J=0$ this forces the Lorenz condition as a consequence of the equation; for $\nu_m=0$ it reads $\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath} J_{\jmath}=0$, which is conservation of the source and the integrability condition of the Maxwell equation, and the Lorenz condition becomes a choice of representative. The mass is the coefficient that converts an identity into a constraint, and at $\nu_m=0$ the identity carries no information at all.

The count: with $\nu_m\neq0$ the four components minus the forced condition leave three — two transverse and one longitudinal; massless, the condition must be imposed rather than derived, and one more is lost because for a timelike wavevector $\nu_t^{\prime2}-\vec\nu_\Phi^2=\nu_m^2\neq0$, so the wavevector is not orthogonal to itself, does not lie in its own Lorenz hyperplane, and no shift along $\vec\nu_\Phi$ can remove the longitudinal direction. Checked: on the null shell $|\nu_t^{\prime2}-\nu_\Phi^2|=2.3\times10^{-16}$, the shift leaves the field strength invariant to $1.3\times10^{-15}$ and the Lorenz scalar to $1.4\times10^{-15}$.

The algebra's form of the drop is a rank: left multiplication by the on-shell symbol $2\pi i\tilde\Upsilon_\Phi$ is invertible at $\nu_m\neq0$ and singular of rank two on the null shell — rank four for the massive momentum. And local invariance is not retained but appears: the mass term's shift is $2\pi^2\nu_m^2(-2\sum_{\imath} A_{\imath}\partial_{\imath}\Gamma+\sum_{\imath}\partial_{\imath}\Gamma\partial_{\imath}\Gamma)$, which is $3.45$ at $\nu_m=4.0514\times10^{-20}$ for a random configuration of order one and exactly zero at $m=0$.

### 4. Plane waves: the dispersion relation and the counting

With $\tilde A_\Phi=\tilde A_{\Phi,0}\exp(-i\theta_{\mathrm{pwp}})$, $\tilde A_{\Phi,0}=A_te_t+\vec a$ (so $A_t$ is purely imaginary and $\vec a$ real), and $\theta_{\mathrm{pwp}}=\omega r_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec r$, the Klein–Gordon reduction requires

$$
\omega^2-4\pi^2\vec\nu_\Phi^2=4\pi^2\nu_m^2,\qquad\text{i.e.}\qquad \omega^2=4\pi^2(\vec\nu_\Phi^2+\nu_m^2),
$$

the physical relativistic dispersion relation; the angle is real, so the exponent is a phase and not a decay.

The Lorenz condition on a plane wave reads $\mathrm{Sc}(2\pi i\tilde\Upsilon_\Phi^{\natural}\tilde A_{\Phi,0})=-\omega A_t+2\pi i\vec\nu_\Phi\cdot\vec a$, fixing $A_t=\frac{2\pi i}{\omega}\vec\nu_\Phi\cdot\vec a$ — purely imaginary for real $\vec\nu_\Phi$ and $\vec a$, so the potential stays in $\mathbb{B}_\Phi$, and no condition is placed on the direction of $\vec a$.

The amplitude data are the three real components of $\vec a$: the time component is not independent, and the dispersion relation fixes $\omega$ without reducing the amplitudes. Hence two transverse directions in the plane orthogonal to $\vec\nu_\Phi$ and one longitudinal along it; the counting is linear in the field, so a superposition of two independent plane waves suffices to test it.

Massless, the same Lorenz condition still fixes $A_t$, but the system has the residual redundancy, which is why one further amplitude is lost. And the operator theorem reads on a plane wave as one sentence: an amplitude satisfying the Proca equation at $\nu_m$ satisfies the Maxwell equation at $\nu_m=0$ once the mass shell is set to the N-null cone.

### 5. Where the mass comes from: the Petiau wave and the quartic

The Lanczos $m$ is an input and the algebra supplies no value. The neighbouring system shows **what kind of structure would have to be added for a mass to be fixed**: Petiau's closure gives **double-periodic** (elliptic) solutions with **two periods and a fixed amplitude**, and the modulus $k$ **interpolates** a de Broglie plane wave ($k=0$) with a localised soliton ($k=1$). Its Hamiltonian is $H=C_0\mu^{4}k^{2}$ — quartic in the proper mass, and since a single particle's energy is its effective mass, the effective mass scales as $\mu^{4}$: **nonlinearity changes the functional form, not only the value**. The closure makes the **amplitude and the proper mass discrete**, by the periodic-orbit structure — **a property of a nonlinear system, not of $\mathbb{B}$**.

The quartic invites Barut's leptonic formula $M(N)=M_e(1+\tfrac32\alpha_u^{-1}\sum_{n=0}^{N}n^{4})$, which fits $e,\mu,\tau$ to a few parts in $10^{3}$, and the moduli ratio $M_e/M_u=[\sin(\pi/4)/\sin(\pi/12)]^{2}=7.464$. **The three statuses are kept apart**: the formula is an external empirical fit; the $\mu^{4}$–$n^{4}$ contact is a numerical resemblance the source proposes and does not prove; the ratio is exact arithmetic, but assigning harmonic to leptons and equianharmonic to quarks is a choice. **The algebra supplies the carrier; the quantisation of the mass is a property of a dynamics the carrier does not determine.**

### 6. What is standard and what the algebra adds

Standard: the Lagrangian, the equation, the constraint, the reduction, the dispersion relation, the three polarizations, the rest-frame count and the stress tensor — all the standard Proca theory, transcribed.

The algebra adds a compact statement of the pairing, a one-line derivation of the Lorenz condition from three structural facts, and the rank statement that makes the counting algebraic rather than combinatorial. It does not add a new prediction: the physics is the standard theory's.

## Five-Sentence Summary

1. The Proca system is one biquaternion equation for the material-sector potential, fixed by reproducing the standard system in the $i r_t^{\prime}$ convention.
2. Its mass term is the only non-invariant piece of the density, so local invariance fails and the Lorenz condition follows from the equation rather than being imposed.
3. The derivation uses three facts — pure-vector field strength, central scalar d'Alembertian, finite mass — and yields $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=0$.
4. At $m=0$ the constraint changes status, the count falls from three to two, and local invariance emerges, while the symbol, the left-hand side and the carrier stay continuous, the rank dropping from four to two.
5. On a plane wave the dispersion relation is $\omega^2=4\pi^2(\vec\nu_\Phi^2+\nu_m^2)$, the Lorenz condition fixes $A_t=2\pi i/\omega\vec\nu_\Phi\cdot\vec a$, and the three real components of $\vec a$ are the two transverse and one longitudinal polarizations.

## One-Sentence Version

The Proca equation is one biquaternion equation whose mass term simultaneously supplies the Lorenz condition, breaks local invariance and fixes the polarization count, with the massless limit continuous in symbol, left-hand side and carrier but discontinuous in constraint status, count and symmetry.

## What This Simplification Omits

- The standard Proca theory section in full with its Lagrangian, constraint and rest-frame analysis, the detailed Lagrangian reduction at $m=0$, the Stueckelberg parametrisation and its continuity theorem, the reduction to the Klein–Gordon equation in components, the massive field strength and self-dual split, the conserved current and stress tensor, the Lanczos parent and the two reversal combinations, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the equation with both mass normalisations; the two fixing requirements; the failed local transformation; the three-fact derivation of the Lorenz condition; the continuous/discontinuous table; the antisymmetry contraction with the $2.9\times10^{-15}$ check; both cases of the identity; the count with the timelike-wavevector reason; the null-shell, field-strength and Lorenz-scalar checks; the rank statement; the shift's $3.45$ at $\nu_m=4.0514\times10^{-20}$ and its exact vanishing; the plane-wave dispersion relation and the explicit $A_t$; the polarization counting; and the standard-versus-adds verdict.
