# __Shock Electromagnetic Waves (simplified)__

----> <a href="../articles_physics/shock-electromagnetic-waves.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Linear vacuum Maxwell has no shock waves — its equation is linear with a bounded Fourier multiplier, so smooth data stays smooth — while genuine electromagnetic shocks require a nonlinear medium or a plasma, and the biquaternion algebra still fixes the geometry of any discontinuity surface by the jump condition $\tilde U_{\mathrm n}[\tilde F]_S=0$, which admits a non-zero transversality-carrying jump only on the light cone.

**Symbols:** $\tilde\nabla_\Phi$ the biquaternionic gradient, $\tilde F=i\vec E-c\vec B$ the field strength, $\tilde J_\Phi$ the four-current, $\Box_\Phi=(\tilde\nabla_\Phi)^\natural\tilde\nabla_\Phi=\Delta_\Phi-c_0^{-2}\partial^2/\partial{r_t^{\prime}}^2$; $S$ a discontinuity hypersurface with unit normal $\tilde U_{\mathrm n}=i\digamma_{\mathrm{wav},t}e_t+\vec u$ in the $ir_t^{\prime}$ convention; $[\,\cdot\,]_S$ the jump across $S$; $\vec u$ the spatial normal of a front $F_t$ moving at speed $c$; $I=|\vec E|^2$ the intensity, $n_0$ and $n_2$ the linear and nonlinear refractive indices; $\tilde\Sigma_\Psi$ the energy–momentum, $\tilde Q_{\mathrm{pwf}}$ the power–force density.

## The Load-Bearing Ideas

### 1. Three regimes, one answer each

| regime | mechanism | shocks? |
| --- | --- | --- |
| linear Maxwell in vacuum | linear, constant-coefficient, hyperbolic; non-dispersive | none: smooth data stays smooth for all time |
| nonlinear electromagnetic medium | $\epsilon$, $\mu$ depend on field intensity | yes: established physics, observed |
| plasma electrodynamics | field couples to charged matter through the Lorentz force | yes: shock-like structures observed |

The first regime is the one the linear biquaternion Maxwell equation describes; the other two need nonlinear or material extensions of it, and the article is explicit that those extensions lie outside the biquaternion framework as stated.

### 2. Why linear vacuum has none

The vacuum equation $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ becomes $\tilde\nabla_\Phi\tilde F=0$ without sources, and applying $(\tilde\nabla_\Phi)^\natural$ gives $\Box_\Phi\tilde F=0$. Two features follow. Feature 1, linearity: any combination $\alpha\tilde F_1+\beta\tilde F_2$ of solutions is a solution, so there is no mechanism to steepen a profile or to form a discontinuity. Feature 2, the characteristics are the light cone. The solution operator is a Fourier multiplier — in frequency space the data is multiplied by a bounded function — and a multiplier creates no new singularity, so smooth initial data remains smooth for all time. A discontinuity placed on the light cone is a discontinuity of the data, not a shock in the fluid-dynamic sense, which is a discontinuity arising from smooth data through nonlinear steepening. Terminology: the Russian-school literature on generalised solutions, Alexeyeva's work included, calls any surface of discontinuity of a generalised solution a "shock wave"; this article does not, and the distinction matters.

### 3. The jump condition and the light-cone condition

Distributional differentiation gives $\partial\tilde F/\partial R_{\imath}=\{\partial\tilde F/\partial R_{\imath}\}+[\tilde F]_S n_{\imath}\delta_S$, with the braces the classical derivative away from $S$; separating the surface terms in $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ gives the jump condition $\tilde U_{\mathrm n}[\tilde F]_S=0$. In a homogeneous medium, $\tilde U_{\mathrm n}$ is invertible for any non-characteristic surface, so $[\tilde F]_S=0$: the field must be continuous there and no discontinuity can propagate. A constant zeroth-order term does not change this — the programme's wave equations carry one, and the surface terms give the same condition $\{n_0+i\vec u\}\circ[B]_F=0$, the two normals differing only by the position of the $i$ — and if the scalar jump vanishes, as for a pure-vector biquaternion, then $(\vec u,[\vec B])=0$ and the front is transverse. On a characteristic surface, where $\tilde U_{\mathrm n}\tilde U_{\mathrm n}^\natural=0$ and the normal is a zero divisor, the jump condition has non-trivial solutions: the wave-front condition $[\tilde F]_S=-i[\tilde F]_S\times n$, the same as the geometric-optics boundary condition for a propagating front. Material interfaces are the exception: there the constitutive coefficients jump, so the field may jump even on a non-characteristic surface.

### 4. What the field jump says, field by field

With $\tilde F=i\vec E-c\vec B$, the wave-front condition is equivalent to the joint system $[\vec E]_{F_t}=c[\vec B]_{F_t}\times\vec u$ and $c[\vec B]_{F_t}=\vec u\times[\vec E]_{F_t}$, each following from the other together with transversality. Three corollaries: taking the inner product with $\vec u$ gives $([\tilde F]_{F_t},\vec u)=0$, hence $([\vec E]_{F_t},\vec u)=0$ and $([\vec H]_{F_t},\vec u)=0$ — the normal components are continuous, so there is no surface charge. Transversality: if the field ahead of the front vanishes, then $\vec E$, $\vec H$ and $\vec u$ are pairwise orthogonal, both jumps lying in the tangent plane, and the Poynting vector parallel to the wave vector. And $[\vec E]_{F_t}=0$ if and only if $[\vec H]_{F_t}=0$: an electric discontinuity cannot occur without a magnetic one. The energy carried across satisfies $[W]_{F_t}=c^{-1}(\vec u,[\vec P]_{F_t})$, the electric-energy part of the electromagnetic Rankine–Hugoniot condition, which is what makes energy conservation hold distributionally across the front. The charge–current field $\tilde J_{\Phi,\mathrm{eg}}=i\rho+\vec J$ behaves differently: its shocks satisfy $[\rho]_{F_\tau}=(\vec m,[\vec J]_{F_\tau})$ and $[\vec J]_{F_\tau}=\vec m[\rho]_{F_\tau}-i\vec m\times[\vec J]_{F_\tau}$ (the pair consistent, checked numerically), so they are generally not transverse — the longitudinal current jump equals the charge jump — and are transverse exactly when the charge is continuous.

### 5. Shock formation in nonlinear media and in plasma

In a Kerr medium with $\vec P=\xi^{(1)}\vec E+\xi^{(3)}|\vec E|^2\vec E$, the effective index is $n=n_0+n_2I$ and the local phase velocity $c(I)=c_0/n(I)$ depends on the intensity. The envelope then obeys the transport equation $\partial\tilde F/\partial r_t^{\prime}+c(I)\partial\tilde F/\partial R_x=0$, of nonlinear steepening type: for a scalar $\xi_{\mathrm{scl}}$ it is $\partial\xi_{\mathrm{scl}}/\partial r_t^{\prime}+\partial f(\xi_{\mathrm{scl}})/\partial R_x=0$ with $df/d\xi_{\mathrm{scl}}=c(\xi_{\mathrm{scl}})$. By the method of characteristics the profile steepens and forms a caustic where characteristics cross, in finite time; beyond it the field is multivalued and the weak solution is the physical one. This is observed: optical shocks in Kerr media (Wan, Jia, Fleischer, Nature Physics 2007), self-steepening of ultrashort laser pulses (Ranka et al., Optics Letters 1988), and shock waves in semiconductor plasmas. In a plasma the nonlinearity is the field's coupling to the current via the particle distribution — the Vlasov–Maxwell system, or magnetohydrodynamics in the fluid limit — producing collisionless shocks, relativistic shocks and electrostatic shocks; the biquaternion framework can describe the electromagnetic aspects of these, but the plasma dynamics must be added separately. Across a nonlinear shock the energy is not conserved: $[\tilde U_{\mathrm n}\tilde\Sigma_\Psi]_S=-[\tilde Q_{\mathrm{pwf}}]_S$, the biquaternionic Rankine–Hugoniot condition, with the flux jump balanced by the work done by the medium, and with dissipation by two-photon absorption in a Kerr medium, wave–particle interactions in a plasma, or the finite response time of a nonlinear dielectric.

## What the Article Does Not Claim

- It does not produce a shock in linear vacuum Maxwell.
- It does not describe the nonlinear media or plasma regimes directly.
- It does not describe the nonlinear dynamics that creates a shock.
- It does not extend the fluid correspondence to either theory as a whole.

## Five-Sentence Summary

1. Linear vacuum Maxwell has no shocks: it is linear, its solution operator is a bounded Fourier multiplier, and smooth data stays smooth, so a light-cone discontinuity is not a fluid-dynamic shock.
2. The biquaternion algebra gives the jump condition $\tilde U_{\mathrm n}[\tilde F]_S=0$, which forces $[\tilde F]_S=0$ on a non-characteristic surface and permits a non-zero jump only where the normal is a zero divisor, on the light cone.
3. On the light cone the jump obeys $[\tilde F]_S=-i[\tilde F]_S\times n$, whose field content is $[\vec E]=c[\vec B]\times\vec u$, $c[\vec B]=\vec u\times[\vec E]$, no normal component, full transversality and paired electric and magnetic jumps.
4. Real shocks need nonlinearity, as in a Kerr medium with $c(I)=c_0/n(I)$, where characteristics form a caustic, or in a plasma, where the Vlasov–Maxwell coupling acts.
5. Across a nonlinear shock the energy jump obeys the Rankine–Hugoniot relation $[\tilde U_{\mathrm n}\tilde\Sigma_\Psi]_S=-[\tilde Q_{\mathrm{pwf}}]_S$ with dissipation into the medium, and the biquaternion framework covers only the electromagnetic side.

## One-Sentence Version

Vacuum Maxwell cannot shock because it is linear, but the same algebra fixes the jump condition $\tilde U_{\mathrm n}[\tilde F]_S=0$ — trivial off the light cone, a transverse wave front on it — while real electromagnetic shocks come from nonlinear media or plasmas and obey a Rankine–Hugoniot energy jump.

## What This Simplification Omits

- The magnetohydrodynamic fluid correspondence, the derivation details of the distributional identity, the list of seven open questions, and the summary, notation table and further reading.

Kept: the claim; the symbol list; the three-regime table and its honesty about scope; linearity, the Fourier multiplier, the smoothness argument and the terminology note; the distributional derivative, the jump condition, the non-characteristic consequence, the zeroth-order remark, the light-cone zero-divisor condition, the wave-front condition and the interface exception; the joint system, all three corollaries, the energy jump and the non-transverse charge–current result with its consistency check; the Kerr relations, the transport equation, the caustic, the three observations with citations, the plasma systems and shock types, and the energy jump with dissipation.
