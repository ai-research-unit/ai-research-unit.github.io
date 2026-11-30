# __The Coupled Klein–Gordon Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-coupled-klein-gordon-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The connection enters the parent's factorisation as one additive term inside the phase's gradient, so it changes the mass shell, the transport current and the criterion but changes no order: order zero becomes a mass shell whose gradient is exactly the Lorentz force, order one the mechanical current, and order two the unchanged quantum potential.

**Symbols:** $\tilde\nabla_{\mathrm{gco},\Phi}$ the gauge-covariant material gradient with $\kappa_{\mathrm{kin},\imath}=\partial_\imath\theta_{\mathrm{pha}}+\frac{2\pi ϙ}{h}A_\imath$; $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $q$ the charge ($ϙ=-q$); $\omicron_{\mathrm{pot}}$ the scalar potential, $\vec A$ the vector potential, $\vec E=-\vec\nabla_\Phi\omicron_{\mathrm{pot}}-\partial_{t'}\vec A$, $\vec B=\vec\nabla_\Phi\times\vec A$; $\vec\pi=\vec\nabla_\Phi S-q\vec A$ the mechanical momentum, $\mathcal E=E-q\omicron_{\mathrm{pot}}$ the mechanical energy; $\rho_{\mathrm{num}}$ the proper density, $\rho_{\mathrm{chg}}=\rho_{\mathrm{num}}\mathcal E/(mc^{2})$, $\vec j_{\mathrm{mech}}=\rho_{\mathrm{num}}\vec\pi/m$; $\epsilon=1/(\pi_\Phi L)$ with $\pi_\Phi=2\pi\lvert\vec\pi\rvert/h$; $\delta$ the one-particle parameter; $Q_{\mathrm{qnt}}$ the quantum potential; $\digamma_{\mathrm{flx}}$ the magnetic flux.

## The Load-Bearing Ideas

### 1. One connection term, two substitutions

The parent's exact identity is $\tilde\nabla_{\mathrm{gco},\Phi,\imath}(\varrho e^{i\theta_{\mathrm{pha}}}e_t)=e^{i\theta_{\mathrm{pha}}}(\partial_\imath\varrho+i\varrho\kappa_{\mathrm{kin},\imath})e_t$ with $\kappa_{\mathrm{kin},\imath}=\partial_\imath\theta_{\mathrm{pha}}+\frac{2\pi ϙ}{h}A_\imath$; the parenthesis is central, so the derivation is a computation among scalars and the connection enters once, as an additive term in one scalar. The pair is the free pair with two substitutions: $(\frac{\partial S}{\partial r_t'}+\frac{q\omicron_{\mathrm{pot}}}{c})^{2}-\lvert\vec\nabla_\Phi S-q\vec A\rvert^{2}=m^{2}c^{2}-\frac{h^{2}}{4\pi^{2}}\frac{\Box_\Phi\varrho}{\varrho}$ and $\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec\pi)+\frac{\partial}{\partial r_t'}(\rho_{\mathrm{num}}(\partial_{r_t'}S+\frac{q\omicron_{\mathrm{pot}}}{c}))=0$; the second's temporal bracket is $-\mathcal E/c$. The mass shell in mechanical variables is $\frac{\mathcal E^{2}}{c^{2}}-\lvert\vec\pi\rvert^{2}=m^{2}c^{2}+2mQ_{\mathrm{qnt}}$ with $Q_{\mathrm{qnt}}=-\frac{hc}{8\pi^{2}\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$: the quantum potential is the free one, because it is built from the scale, the scale is inert under the symmetry group, and no derivative of the potential reaches it.

### 2. The criterion must be written on the mechanical momentum

$\epsilon=1/(\pi_\Phi L)$ with $\pi_\Phi=\frac{2\pi\lvert\vec\pi\rvert}{h}$ and $L^{-1}=\lvert\vec\nabla_\Phi\ln\varrho\rvert$, because the covariant derivative differentiates the phase's gradient minus the potential's contribution. The canonical gradient fails: under $\theta_{\mathrm{pha}}\to\theta_{\mathrm{pha}}+\frac{2\pi q\Gamma}{h}$ it shifts by $q\vec\nabla_\Phi\Gamma$ while $\vec A$ shifts by $\vec\nabla_\Phi\Gamma$, and the two cancel inside $\vec\pi$, which is invariant. The order table is the free table with one substitution.

| Object | Order in $\epsilon$ | Kept by the limit |
| --- | --- | --- |
| $\mathcal E$, $\vec\pi$ | $0$ | yes |
| $\frac{h}{2\pi}\vec\nabla_\Phi\ln\varrho$ | $1$ | no |
| $\frac{h^{2}}{4\pi^{2}}\Box_\Phi\varrho/\varrho$ | $2$ | no |

Nothing in the table mentions the potential's strength: a large potential shifts the leading terms and creates no parameter, so the coupling costs no accuracy. The second parameter $\delta=1/(2\pi\nu_mL)$ does not involve the connection, because the Compton wavelength is the field's and not the potential's; the coupling changes neither parameter.

### 3. Order zero: the mass shell and the Lorentz force

Deleting the quantum potential gives $\frac{\mathcal E^{2}}{c^{2}}-\lvert\vec\pi\rvert^{2}=m^{2}c^{2}$, the mass shell of a charge $q$ in the potentials, written in mechanical energy and momentum — the two invariant combinations, the free article's invariants being their limits; the eikonal is again a normalisation and not an energy balance. The flow is $\vec v=\frac{d\vec x}{dt'}=\frac{c^{2}\vec\pi}{\mathcal E}$ with $\lvert\vec v\rvert<c$ where $\mathcal E^{2}>0$, so velocity is mechanical momentum over mechanical energy and the bound is the shell's own content. The shell's gradient is the Lorentz force exactly: with $\vec E=-\vec\nabla_\Phi\omicron_{\mathrm{pot}}-\partial_{t'}\vec A$ and $\vec B=\vec\nabla_\Phi\times\vec A$, $-\frac{c^{2}}{2\mathcal E}\partial_i(\frac{\mathcal E^{2}}{c^{2}}-\lvert\vec\pi\rvert^{2})=\frac{d\pi_i}{dt'}-q(\vec E+\vec v\times\vec B)_i$, so on the shell $\frac{d\vec\pi}{dt'}=q(\vec E+\vec v\times\vec B)$ with $\vec v=\frac{c^{2}\vec\pi}{\mathcal E}$. Two identities carry it: the mixed derivatives of $S$ commute, producing $-\partial_{t'}\pi_i-q\partial_{t'}A_i$; and $\vec\pi$ is a gradient minus $q\vec A$, producing the curl of $\vec A$ with the right sign. The force bracket is the non-relativistic companion's but the kinematics is not: there $\vec\pi=m\vec v$ and here $\vec\pi=\gamma m\vec v$. The magneto-static check: for $\vec E=0$ and uniform $\vec B$, the characters are helices with $p_\parallel$ constant and $p_\perp$ turning at the relativistic Larmor rate $qB/\gamma m$, reducing to the classical one as $\beta\to0$.

### 4. Order one: the mechanical current and two vorticities

The transport is $\frac{\partial\rho_{\mathrm{chg}}}{\partial r_t'}+\vec\nabla_\Phi\cdot\vec j_{\mathrm{mech}}=0$ with $\vec j_{\mathrm{mech}}=\frac{\rho_{\mathrm{num}}}{m}\vec\pi$ and $\rho_{\mathrm{chg}}=\frac{\rho_{\mathrm{num}}\mathcal E}{mc^{2}}$, the mechanical energy in the charge density and the mechanical momentum in the current; both are invariant and the free pair's were not. It is exact and the limit does not touch it: no term is dropped at any order, and the current's carrier is the mechanical momentum. The current velocity's vorticity is the field's exactly: with $\vec V=\vec\pi/m$, $\vec\nabla_\Phi\times\vec V=\frac{1}{m}\vec\nabla_\Phi\times(\vec\nabla_\Phi S-q\vec A)=-\frac{q}{m}\vec B$, because the curl of a gradient vanishes — the canonical flow is irrotational and the current flow rotational exactly where the field is, both inherited. The kinematic velocity's vorticity is not: with $\vec v=c^{2}\vec\pi/\mathcal E$ and $\Gamma=\mathcal E/c^{2}$, $\vec\nabla_\Phi\times\vec v=-\frac{q}{\Gamma}\vec B+\vec\nabla_\Phi(\frac{1}{\Gamma})\times\vec\pi$, whose second term is absent non-relativistically because there $\Gamma=m$ is constant and the two velocities coincide — a relativistic flow in a static electric field is rotational even where $\vec B$ vanishes. The circulation inherits the quantisation with the flux: for a loop bounding a surface no node crosses, $\oint\vec\pi\cdot d\vec l=hn-q\digamma_{\mathrm{flx}}$, the relativistic circulation of the mechanical momentum, which the limit neither produces nor modifies.

### 5. Order two unchanged, and what the coupling costs

The discarded term is $Q_{\mathrm{qnt}}=-\frac{hc}{8\pi^{2}\nu_m}\frac{\Box_\Phi\varrho}{\varrho}=-\frac{hc}{8\pi^{2}\nu_m}[\frac12\Box_\Phi\ln\rho_{\mathrm{num}}+\frac14(\partial\ln\rho_{\mathrm{num}})^{2}]$, the free article's two forms, with nothing about the coupling in either. Its size is the free size in both denominators: against the rest energy $\delta^{2}=\frac{h^{2}}{4\pi^{2}}/(m^{2}c^{2}L^{2})$, against the kinetic energy $\epsilon^{2}$; neither involves $q$, so a strong potential does not make the approximation worse. The coupling costs nothing in accuracy — the three orders are the free three, the deleted term the free term, both parameters the free parameters: it is leading in the value of every term and absent from the count of all of them. It costs one hypothesis, stated and not met: $\vec\pi$ contains $\vec A$, so the criterion's meaning requires the potential to vary slowly on the length $L$. It gains three exact statements — the current is invariant, the current velocity's vorticity is the field's, the circulation is quantised with the flux — none semiclassical. It changes one thing qualitatively: the vorticities, since the kinematic and current velocities coincide non-relativistically and here differ by $\gamma$, so there are two statements and the second carries the energy's gradient.

## What the Article Does Not Claim

It does not claim the coupling costs accuracy: a large potential shifts the leading terms and creates no parameter. It does not claim the canonical gradient can carry the criterion, and it does not claim the slow-potential hypothesis is met — only stated. It does not claim the circulation quantisation or the vorticity results as semiclassical: they are the exact pair's, and the limit's role is to leave them. The covariant Madelung pair for a charged scalar, the mass shell in mechanical variables, the Lorentz force from a Hamilton–Jacobi equation and the vorticity of a charged flow are standard; the ordering of the parent's pair and the two vorticities are what is added. The restriction is the parent's central field.

## Five-Sentence Summary

1. The connection enters as one additive term inside the phase's gradient, giving the free pair with two substitutions and an unchanged quantum potential.
2. The criterion must be written on the invariant mechanical momentum, and the order table mentions no potential strength.
3. Order zero is the mass shell in mechanical variables, whose gradient is exactly the Lorentz force with relativistic kinematics.
4. Order one is the exact transport with an invariant current, whose vorticity is the field's while the kinematic velocity's vorticity is not.
5. The coupling costs no accuracy, one stated slow-potential hypothesis, and changes only the vorticities qualitatively.

## One-Sentence Version

Because the connection adds one term inside the phase gradient, the coupled non-quantum limit is the free one with two substitutions: the same three orders, an unchanged quantum potential, and at order zero a mass shell whose gradient is exactly the Lorentz force.

## What This Simplification Omits

- The conventions; the notation table, further reading and verification; the summary's restatement.

Kept: the claim; the symbol list; the factorisation and substitutions; the criterion argument and order table; the mass shell, flow, exact force derivation and magneto-static check; the mechanical current, both vorticities and the flux-quantised circulation; the quantum potential's forms and sizes; the costs, gains and qualitative change; every non-claim.
