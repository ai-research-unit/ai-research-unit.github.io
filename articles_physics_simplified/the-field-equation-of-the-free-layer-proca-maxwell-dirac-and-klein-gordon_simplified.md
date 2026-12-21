# __The Field Equation of the Free Layer: Proca, Maxwell, Dirac and Klein–Gordon (simplified)__

----> <a href="../articles_physics/the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The speed of light is one.

**Claim.** The free layer's four equations are one operator on four carriers. Proca is
$\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\tilde A_\Phi$ with $\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi-\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$; Maxwell is the same equation at $\nu_m=0$; the Dirac pair is $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ with its conjugate; Klein–Gordon is $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$. All four have the one shell $k^{2}=4\pi^{2}\nu_m^{2}$, and their counts — three, two, four, one — are not one list but two kernel dimensions and two carrier dimensions.

**Symbols:** $\tilde\nabla_\Phi$ the biquaternionic gradient; $\natural$ the quaternion conjugate;
$\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ the d'Alembertian; $\mathrm{Sc}$ the scalar part;
$\nu_m=m$ the mass wave number, $\omega_m=2\pi\nu_m$ the rest frequency; $\tilde A_\Phi\in\mathbb{B}_\Phi$ the
four-potential; $\tilde F\in\mathbb{B}_V$ the pure-vector field strength; $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the Lorenz scalar; $\tilde\Upsilon_\Phi=i(\omega/2\pi)e_t+\vec\nu_\Phi$ the wave-number element; $k_\Phi=2\pi\nu_\Phi$ and $k^{2}=\omega^{2}-k_\Phi^{2}$; $\tilde\Xi_R,\tilde\Xi_L$ the Dirac components; $\tilde m_{\mathrm{fld}}$ the Einstein–Mayer mass field.

## The Load-Bearing Ideas

### 1. One operator, four carriers

The four equations share one grammar: the gradient applied to the field is the mass coefficient times a field of the
same kind. What differs is the carrier. Proca acts on a four-vector $\tilde A_\Phi\in\mathbb{B}_\Phi$ and states it
through the field strength; Maxwell acts on the field strength itself, a pure vector $\tilde F\in\mathbb{B}_V$; Dirac
acts on one general element $\tilde\Xi\in\mathbb{B}$ carrying two components; Klein–Gordon acts on the centre
$\mathbb{B}_C$, one complex number. The index notation writes four unrelated equations; the algebra writes one system
and four readings of it.

### 2. The two coefficients are one coefficient

The mass coefficient is $2\pi\nu_m$ where the gradient is applied once and $4\pi^{2}\nu_m^{2}$ where it is applied
twice, and the second is the square of the first:

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L
=\tilde\Xi_R(2\pi\nu_m)^{2}.
$$

Why the order decides the power: a left multiplication keeps the value of what it meets, and the gradient is a left
multiplication, so nothing in a **first-order** equation carries one value into another. A pair whose letters name
values must put the mass on the right, $\tilde\Xi_L\,i\vec v$; a pair with a central coefficient on the left is a
factorisation whose letters name components. Either way the fermion mass **pairs the two values** and is linear in $\nu_m$. In a **second-order** equation the operator is central and scalar and mixes no
two coefficients, so the mass can be a scalar multiple of the identity — diagonal in every basis — and carries $\nu_m^{2}$.

### 3. Proca: the condition is a consequence

Apply $(\tilde\nabla_\Phi)^{\natural}$ to $\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\tilde A_\Phi$ and take the
scalar part. The left side is $\Box_\Phi\mathrm{Sc}(\tilde F)=0$, because $\Box_\Phi$ is central and scalar and
$\tilde F$ has no scalar part; the right side is $4\pi^{2}\nu_m^{2}S$. Hence

$$
4\pi^{2}\nu_m^{2}S=0 .
$$

For $\nu_m\neq0$ the Lorenz condition $S=0$ follows from the equation of motion, and with it $\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi$ and $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde A_\Phi=0$. Proca is equivalent
to Klein–Gordon plus Lorenz, and neither half alone is. The local shift $\tilde A_\Phi\to\tilde A_\Phi-\tilde\nabla_\Phi \Gamma$ leaves $\tilde F$ unchanged but moves the mass term, so it is a symmetry only for constant $\Gamma$: there is
no gauge to fix, and nothing removes the third state.

### 4. Maxwell: the condition becomes a choice

At $\nu_m=0$ the same three lines read $0=0$. The divergence implies nothing, $S$ is free data, and the Lorenz
condition is a choice of representative rather than a consequence. The shift is now a symmetry for every $\Gamma$, and
it moves the scalar part by $S\to S-\Box_\Phi\Gamma$, so it reaches every value: any representative can be brought to
$S=0$. What the redundancy deletes is the longitudinal direction. This is the whole difference between a mass and a
redundancy, and it is one coefficient.

### 5. Dirac: the letters are components, not values

Read as values, the pair equates a value-$R$ element with a value-$L$ one and has only the zero solution, because a
left multiplication cannot cross a value. Read as components, it is exact, and in momentum space
$\tilde\Xi_L=(i/2\pi\nu_m)\tilde\Upsilon_\Phi\tilde\Xi_R$. The exchange of two values is a right multiplication by
$i\vec v$, and the boxed pair leaves that right factor implicit. At $\nu_m=0$ the pair decouples into two one-sided
equations, and the member written $R$ is identical in form to the source-free Maxwell equation: the operator is
shared, the object is not. In the frame aligned with the momentum the value is the helicity, and that is derived from
$\tilde\Upsilon_\Phi=2i\nu_t'\tilde\Pi_{\mathrm{id},--}$ and not assumed.

### 6. Klein–Gordon: the operator is a norm, the carrier is one number

$\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ is the biquaternion norm of the gradient, and the mass
shell is the same norm on the wave-number element, $\langle\tilde\Upsilon_\Phi\rangle_{\natural}=-\nu_m^{2}$: the
equation and its on-shell condition are two evaluations of one object. The carrier is one complex number, but the
operator is central and scalar, so on a general element it is four decoupled copies. Second order means two data, and
the doubling it needs is **not** the sector split: multiplication by $i$ exchanges the sectors, complex conjugation
preserves them, and the sector pair is two $i$-related copies of one real solution space. The density
$\rho=(\nu_t'/\nu_m)\lvert N\rvert^{2}$ changes sign with the branch, so the equation is a field equation and not a
wave function.

### 7. One shell, and two kinds of count

$$
k^{2}=4\pi^{2}\nu_m^{2}
\qquad\Longleftrightarrow\qquad
\omega^{2}=k_\Phi^{2}+\omega_m^{2},
$$

the light cone with a gap whose size is the rest frequency. The Proca symbol is $(k^{2}-4\pi^{2}\nu_m^{2})\delta-k\,k$;
its determinant is a simple factor $-4\pi^{2}\nu_m^{2}$ times the cube $(k^{2}-4\pi^{2}\nu_m^{2})^{3}$. On shell the cube
vanishes and the single factor does not, so the direction along the wavevector is excluded and three remain: that
exclusion is the Lorenz condition read on the symbol. At $\nu_m=0$ the single factor vanishes too and $a=\lambda k$
becomes a null direction for every wavevector — gauge invariance, read on the symbol. The kernel is three in both
cases; at zero mass one of the three is a redundancy, so two are physical. **Three and two are kernel dimensions; four
and one are carrier dimensions**: one general element (four complex coefficients) and one complex number. The four
numbers cannot be read as one list.

### 8. The limits: two exact, one truncation

The massless limits set a coefficient to zero and are exact, but they change a count: Proca to Maxwell sends three to
two, and a sequence of Proca solutions does not converge to a Maxwell solution — the Stueckelberg form carries the
longitudinal mode in a scalar that decouples, so the discontinuity is in the parametrisation. The static limits are
exact and change a range: $(\Delta_\Phi-4\pi^{2}\nu_m^{2})A_0=0$ gives $e^{-2\pi\nu_m r}/r$, a range equal to the mass
length $1/(2\pi\nu_m)$, against $1/r$ at $\nu_m=0$. The non-relativistic limit is a **truncation**: dividing out the
rest phase $\exp(-2\pi i\nu_m r_t')$ is exact, but the limit proper drops $\Omega^{2}$ from
$\Omega=\sqrt{\nu_\Phi^{2}+\nu_m^{2}}-\nu_m$, which is the same act as lowering the order, and it yields

$$
i\,\frac{\partial\chi}{\partial r_t'}=-\frac{1}{4\pi\nu_m}\Delta_\Phi\chi .
$$

### 9. A mass can be topological

A Proca mass is second order and scalar, needs a metric to contract the potential with itself, and puts one
Klein–Gordon factor in the propagator. A topological mass is first order, one derivative, one power of $\nu_m$, a
Levi-Civita symbol and no metric. Lanczos's first-order pair carries the second kind, and eliminating one field returns
the second kind's second-order form with $4\pi^{2}\nu_m^{2}$: the same modes, and the location of the mass in the
action is a choice of variable. In three dimensions the first-order mass is the Chern–Simons term and Maxwell plus
Chern–Simons is the topologically massive connection of Deser, Jackiw and Templeton, with one degree of freedom of
definite helicity, against two for Proca. The duality is classical and exact; the quantum theories are not the same,
because the measures differ.

### 10. Where the mass comes from: the Petiau closure

$\nu_m$ is an input of every equation, and the algebra is scale-free. Promoting it to a biquaternion
$\tilde m_{\mathrm{fld}}$ makes the two masses of a doublet the eigenvalues of $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$: a real scalar gives a degenerate pair, a Hermitian idempotent gives $1,0$, and a singular mass
field always leaves one massless mode. Petiau closes the system with a third equation, $\tilde\nabla_\Phi\tilde Q_3=\tilde Q_1\tilde Q_2$; the price is nonlinearity, and the output is elliptic double-periodic waves with a modulus
interpolating plane wave and soliton, the quartic Hamiltonian $H=C_0\mu^{4}k^{2}$, and a quantised amplitude and
proper mass. The reduction to Lanczos is algebra; the waves, the Hamiltonian and the quantisation are transcribed
from Petiau; Barut's formula and the moduli ratio $7.464$ are empirical; and no mass value is derived.

## Five-Sentence Summary

The four free equations are one gradient read on four carriers: a four-vector, a pure vector, a general element and the centre. The mass coefficient is $2\pi\nu_m$ at first order and its square $4\pi^{2}\nu_m^{2}$ at second order, because a left multiplication cannot cross a value and so the fermion mass must pair the two values while the boson mass may act on each carrier alone. Proca's divergence forces the Lorenz condition while Maxwell's is an identity, and that single coefficient is the whole difference between a constraint and a redundancy. There is one dispersion relation, $k^{2}=4\pi^{2}\nu_m^{2}$, and the four counts three, two, four, one are two kernel dimensions and two carrier dimensions, not one list. Where the mass itself comes from the layer does not say, and the Petiau closure turns that gap into an eigenvalue problem and a nonlinear dynamics rather than into a value.

## One-Sentence Version

The free layer's four equations are one operator on four carriers with one mass wave number, and the only things that actually distinguish them are what the operator acts on and whether the mass term pairs two values or acts within one carrier.

## What This Simplification Omits

The derivations of the four equations from the density, which are in the four spines and in [The Density and the Action of the Free Layer](../articles_physics/the-density-and-the-action-of-the-free-layer.html). The ledger of the four leaves — densities, propagators, row counts and parameter counts — which is [The Free Components](../articles_physics/the-free-components-maxwell-proca-dirac-and-klein-gordon.html). The self-dual split of the massive field strength, its weights $1\pm k_\Phi/\omega$ and the proof that the third state is not a two-form direction, which is [The Third Polarization and the Self-Dual Split](../articles_physics/the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.html). The rotation argument by which the non-relativistic limit is a truncation, and the tabulated error, which are in *The Three Wavenumbers of a Particle*. The proof that the closed Petiau system's reduction to Lanczos is exact, the elliptic functions and their exceptional moduli, and the status ledger of Barut's formula, which are in [The Petiau System and the Quantisation of Mass](../articles_physics/the-petiau-system-and-the-quantisation-of-mass-in-biquaternionic-form.html). And every quantum statement: the propagators, the constraint algebra and the second quantisation belong to [The Promotion of the Free Fields](../articles_physics/the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html).
