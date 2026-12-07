# __The Unruh Effect in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-unruh-effect-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** A uniformly accelerated observer in the Minkowski vacuum registers a thermal bath at $T=a/(4\pi^{2}ck_B)$, and the thermality is *derived* rather than asserted: the boost that generates the right Rindler wedge is the modular Hamiltonian by Bisognano–Wichmann, the massless two-point function is analytic in a strip of width $\beta=2\pi c/a$, and its KMS boundary relation gives the Planck spectrum — with the surface gravity of the boost's horizon, $\kappa=a$, providing an independent second route to the same temperature.

**Symbols:** $a$ the proper acceleration, $\rho=1/a$ the orbit's radius, $R=\{x>|r'_t|\}$ the right Rindler wedge, $\zeta=r_x\partial/\partial r'_t+r'_t\partial/\partial r_x$ the boost Killing field, $\theta_{\mathrm{rpd}}$ rapidity, $\upsilon_{\mathrm{rnd}}$ Rindler time; $\mathcal M_{\mathrm{mod}}$ the modular operator, $H_{\mathrm{modular,boost}}$ the boost Hamiltonian, $H_{\mathrm{modular}}=-\log\mathcal M_{\mathrm{mod}}$, $\alpha_s$ the modular flow, $s$ the modular parameter, $G_1=i\vec e_x$ its representative; $\xi_{\mathrm{scl}}$ the massless real scalar, $W$ its Wightman function, $\mathcal W(z)$ the same with $i\epsilon$ removed and $z=\delta\tau$, $W^{\wedge}(\omega)$ its Rindler-frequency transform, $\omega$ the frequency conjugate to $\upsilon_{\mathrm{rnd}}$; $\beta$ the inverse temperature, $T$ temperature, $k_B$ Boltzmann's constant, $c$ the light speed, $g=4.42\times10^{-51}$; $\kappa$ the surface gravity of the boost horizon, $\varepsilon_\jmath$ metric signs, $\tilde U_{\Psi,\mathrm b}$ the boost rotor, $\varrho$ its scale, $\theta_{\mathrm{pha}}$ its phase; $\mathbb B_\Phi$ the material sector, $\mathbb B_\Psi$ the informational sector, $\langle\cdot\rangle_{\natural}$ the scalar product.

## The Load-Bearing Ideas

### 1. The wedge and the boost

In the material sector, restricted to the $x$–$r'_t$ plane, a point is $\tilde R_\Phi=ir'_te_t+r_x\vec e_x$ with $\langle\tilde R_\Phi\rangle_{\natural}=-{r'_t}^{2}+r_x^{2}$, and the right Rindler wedge is $R=\{x>|r'_t|\}$, whose boundary is the light cone — which in $\mathbb B_\Phi$ is exactly the zero-divisor cone. The boost $\zeta=r_x\partial/\partial r'_t+r'_t\partial/\partial r_x$ is future-directed in the wedge, and a boost by rapidity $\theta_{\mathrm{rpd}}$ shifts Rindler time by a constant, so the accelerated trajectory is an orbit of $\zeta$ and its proper acceleration is $a=1/\rho$ for the orbit of radius $\rho$.

### 2. The boost is the modular Hamiltonian

The parent article defines $H_{\mathrm{modular}}=-\log\mathcal M_{\mathrm{mod}}$ in a finite-dimensional setting, so that it is Hermitian and lies in $\mathbb B_\Psi$, states that KMS correlation functions are analytic in $0<\mathrm{Im}\,t'<\beta$ with $F_{\tilde Q_2\tilde Q_1}(t'+i\beta)=F_{\tilde Q_1\tilde Q_2}(-t')$, and records the imaginary time of $\mathbb B_\Phi$ as intrinsic; its gap is that in a quantum field theory the vacuum restricted to a wedge is not given by a density matrix, the local algebra being of type III. Bisognano–Wichmann closes that gap as imported physics: the modular operator is $\mathcal M_{\mathrm{mod}}=\exp(-2\pi H_{\mathrm{modular,boost}})$, with $H_{\mathrm{modular,boost}}$ the generator of boosts preserving $R$ normalised so that $\zeta=\partial/\partial\upsilon_{\mathrm{rnd}}$, and the modular flow $\alpha_s(\tilde Q_2)=\mathcal M_{\mathrm{mod}}^{is}\tilde Q_2\mathcal M_{\mathrm{mod}}^{-is}$ is the boost by rapidity $2\pi s$. In biquaternion form the representative is the Hermitian $G_1=i\vec e_x\in\mathbb B_\Psi$ up to normalisation, and the flow acts as $\alpha_s:\tilde R_\Phi\mapsto\tilde U_{\Psi,\mathrm b}(-2\pi s)\tilde R_\Phi\tilde U_{\Psi,\mathrm b}(-2\pi s)$, the argument $-2\pi s$ being the orientation that advances $\upsilon_{\mathrm{rnd}}$. Three consequences: the generator is informational; the flow is an inner automorphism by a one-parameter family of unit-norm Hermitian rotors; and the flow acts on the field algebra, not on spacetime points, the rotor conjugation being the Lorentz action on the four-vector representative.

### 3. The analyticity strip derives the thermality

This is the section in which thermality is derived rather than asserted: the double poles of $\sinh^{-2}$ in the massless Wightman function sit at $z=2\pi in/a$ for integer $n$, so $\mathcal W(z)$ is analytic in $-2\pi/a<\mathrm{Im}\,z<2\pi/a$ — in particular in the KMS strip $0<\mathrm{Im}\,z<\beta$ with $\beta=2\pi/a$ — and continuous on its closure. Since $\sinh^{2}$ is invariant under an imaginary shift by $i\pi$ and is even, the shift $z\mapsto z+2\pi i/a$ adds $i\pi$ to the argument $(a/2)z$ and $z\mapsto-z$ changes the sign, so $\mathcal W(z+2\pi i/a)=\mathcal W(z)$ and $\mathcal W(-z)=\mathcal W(z)$, and hence on the boundary $W(\delta\tau+i\beta)=W(-\delta\tau)$ with $\beta=2\pi/a$. Two remarks keep this honest: the relation is a periodicity, not a decay, since the two-point function is periodic in imaginary proper time; and the operator exchange is automatic for a single Hermitian field, whose $W$ is even. In frequency space the boundary relation becomes detailed balance, $W^{\wedge}(-\omega)=\exp(-2\pi\omega)W^{\wedge}(\omega)$ for $\omega>0$, with $W^{\wedge}(\omega)=(1/16\pi^{2}\rho^{2})\cdot8\pi\omega/(1-\exp(-2\pi\omega))$, whose ratio at $\pm\omega$ is $\exp(-2\pi\omega)$; the transform was checked numerically at $\omega=0.5$ and $\omega=1$, where the measured ratios $4.3\times10^{-2}$ and $1.87\times10^{-3}$ agree with the formula.

### 4. Two independent routes to the temperature

From the strip's width in proper time, $\beta=2\pi c/a$, and $\beta=1/(2\pi k_BT)$, the temperature is $T=1/(2\pi\beta k_B)=a/(4\pi^{2}ck_B)$ — the Unruh temperature, with $a=1/\rho$ making the near-horizon orbits $\rho\to0$ the hot ones.

| Route | Input | Result |
| --- | --- | --- |
| analyticity strip | pole structure of $W$ | $\beta=2\pi c/a$, $T=a/(4\pi^{2}ck_B)$ |
| surface gravity | normalisation of $\zeta$ on its horizon | $\kappa=a$, same $T$ |

The second route uses the geometry of the boost directly: the surface gravity is defined on the horizon by $\sum_\jmath\varepsilon_\jmath\xi_\jmath\partial\xi_\imath/\partial r_\jmath=\kappa\xi_\imath$, and for the boost, whose horizon is $x=|r'_t|$, one finds $\kappa=a$ — checked directly with $\xi=a(r_x\partial/\partial r'_t+r'_t\partial/\partial r_x)$ — so $T=\kappa/(4\pi^{2}ck_B)=a/(4\pi^{2}ck_B)$. The two computations are independent in that one uses the pole structure of the two-point function and the other the normalisation of the boost on its horizon. For an acceleration equal to terrestrial gravity, $a=g=4.42\times10^{-51}$, $T=g/(4\pi^{2}ck_B)=1.12\times10^{-52}$ — unobservably small, which is why the effect is a theoretical structure rather than a laboratory signal; and although the formulas were extracted from the massless scalar, the numerical value of the temperature is independent of that choice.

### 5. The polar word, and what the framework adds

The boost is invertible for every finite rapidity, so its polar word has scale one and no phase; at the horizon the rapidity diverges and the limit of the renormalised rotor is a null idempotent, which is the geometric reading of the Rindler horizon as the zero-divisor cone. What the framework adds is structural: the KMS strip's imaginary direction is the material sector's intrinsic $ir'_t$ direction, so the continuation is not an analytic trick on a real time, and the modular generator is an informational-sector Hermitian element — the algebra is consistent with the standard construction and supplies its home. What it does not add: the general modular operator of a field algebra is not constructed in the framework, the algebra of observables of a quantum field theory is infinite-dimensional so the finite-dimensional model is an interpretation, and the Unruh effect, Bisognano–Wichmann, the KMS characterisation and the Wightman function are all imported.

## What the Article Does Not Claim

It does not assert thermality: it derives it from analyticity. It does not derive Bisognano–Wichmann, the KMS characterisation or the Wightman function: all are imported. It does not construct the general modular operator of a field algebra. It does not claim the finite-dimensional model is the field algebra: the latter is infinite-dimensional. It does not claim the effect is observable at terrestrial acceleration: $1.12\times10^{-52}$. It does not claim the result depends on the scalar's masslessness. It does not claim the boost flow *is* the spacetime boost: one acts on the field algebra, the other on points.

## Five-Sentence Summary

1. An accelerated observer in the Minkowski vacuum sees a thermal bath at $T=a/(4\pi^{2}ck_B)$, a property of the state rather than of the detector.
2. The right Rindler wedge's boost is the modular Hamiltonian by Bisognano–Wichmann, with modular flow the boost by rapidity $2\pi s$ and generator in the informational sector.
3. The massless two-point function is analytic in the strip $0<\mathrm{Im}\,z<\beta$ with $\beta=2\pi/a$, and its KMS boundary relation yields detailed balance and the Planck factor.
4. The width $\beta=2\pi c/a$ gives the temperature, and the surface gravity $\kappa=a$ gives the same temperature by an independent route, with terrestrial gravity giving $1.12\times10^{-52}$.
5. The framework supplies the intrinsic imaginary time and the informational home, imports the rest, and leaves the general modular operator unconstructed.

## One-Sentence Version

The Unruh temperature follows from the analyticity of the wedge's two-point function and independently from the boost's surface gravity, and the biquaternion framework supplies the intrinsic imaginary time and the informational generator without deriving the standard theorems it uses.

## What This Simplification Omits

- The explicit Wightman function and pole computation; the polar-word algebra at the horizon; open questions, notation and further reading.

Kept: the claim; the symbol list; the wedge and boost; the modular identification and its three consequences; the strip, the boundary relation, the numerical ratios; both temperature routes with the table and $1.12\times10^{-52}$; the polar word and the added/imported split; every non-claim.
