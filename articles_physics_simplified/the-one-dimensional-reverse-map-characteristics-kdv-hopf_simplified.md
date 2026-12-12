# __The One-Dimensional Reverse Map: Characteristics, KdV, Hopf (simplified)__

----> <a href="../articles_physics/the-one-dimensional-reverse-map-characteristics-kdv-hopf.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In one dimension the vorticity obstruction is vacuous and the count closes at two, so the reverse map is defined on the whole barotropic class — and its best case still gives no linear wave equation but three nonlinear ones: Hopf's $\partial_{t'}u+u\partial_xu=0$ with a finite-time gradient catastrophe, Burgers' with viscosity linearising exactly to the heat equation, and Korteweg–de Vries with dispersion, integrable but not linear.

**Symbols:** $\vec v=u(x)\vec e_x$ the one-dimensional velocity, $x$ the coordinate, $\vec\nabla_\Phi$ the material gradient, $t'$ time, $S$ the action, $m$ the marker mass; $\rho_{\mathrm{mass}}$ mass density, $p_{\mathrm{th}}$ pressure, $c_{\mathrm{s}}$ sound speed, $\rho_0$ a uniform reference density, $\digamma_{\mathrm{spd}}$ the linear wave speed; $\eta_\pm=u\pm c_{\mathrm{s}}$ the characteristic speeds; $f$ the initial profile, $t'_c$ the breaking time, $\xi_{\mathrm{pot}}$ a velocity potential, $\xi_{\mathrm{pot},0}$ its initial value, $y$ the Hopf–Lax variable; $\digamma_{\mathrm{kin}}$ kinematic viscosity, $Ξ_{\mathrm{wfn}}$ the Hopf–Cole potential; $\digamma_{\mathrm{elv}}$ surface elevation, $H_0$ layer depth, $g_{\mathrm{gr}}$ gravitational acceleration, $u_0$ soliton amplitude, $L,P$ the Lax operators, $\omicron_{\mathrm{aux}}$ an auxiliary wave function, $\digamma_{\mathrm{spc}}$ a spectral parameter.

## The Load-Bearing Ideas

### 1. Why one dimension is favourable, and what remains

A one-dimensional flow is irrotational for free: for $\vec v=u(x)\vec e_x$ the curl $\vec\nabla_\Phi\times\vec v=(\partial_yu_z-\partial_zu_y)\vec e_x+\dots=0$ because every transverse derivative of every component vanishes, so the potential exists and $u=(1/m)\partial_xS$ — the reverse map's first condition costs nothing. The count closes at two, density and potential, exactly a wave function's modulus and argument, so the reverse map is defined everywhere on the barotropic class. What remains is the pressure, and the pressure is the whole of the difficulty: a barotropic one-dimensional flow with non-constant pressure maps to a nonlinear wave equation by the previous article's formula, which is not optional.

### 2. The two families, the characteristics, and the catastrophe

The system is $\partial_{t'}\rho_{\mathrm{mass}}+\partial_x(\rho_{\mathrm{mass}}u)=0$ and $\partial_{t'}u+u\,\partial_xu=-\frac{1}{\rho_{\mathrm{mass}}}\partial_xp_{\mathrm{th}}$; for a barotropic fluid the second closes and the system is hyperbolic with two characteristic speeds. Those speeds are the sound speed carried by the flow: linearising about a uniform state with density $\rho_0$ and sound speed $c_{\mathrm{s}}$ gives $\eta_\pm=u\pm c_{\mathrm{s}}$, with Riemann invariants constant along the two families, and a simple wave is a solution with one invariant uniform and straight characteristics. The linear wave equation's characteristics are the same two speeds in one case only: $\mathrm{d}x/\mathrm{d}t'=\pm \digamma_{\mathrm{spd}}$ with $\digamma_{\mathrm{spd}}$ constant, its linearisation about a state at rest. That is the mechanism of breaking: if the speed of a point depends on the value carried there, a profile with decreasing speed steepens — the gradient catastrophe.

### 3. The inviscid case is not linear

With no pressure and no viscosity and a uniform density the system reduces to Hopf's equation $\partial_{t'}u+u\,\partial_xu=0$, whose solution is implicit, $u(x,t')=f(x-u(x,t')t')$, with $f$ the initial profile. It is exact and breaks in finite time: $\partial_xu=\frac{f'}{1+f't'}$ diverges at $t'_c=-1/\inf f'$ whenever the initial slope is negative somewhere; before $t'_c$ the solution is single-valued, after it the implicit equation has several branches, and the fluid's answer is a shock. The solution is a Legendre transform, not a superposition: with $u=\partial_x\xi_{\mathrm{pot}}$ Hopf's equation becomes $\partial_{t'}\xi_{\mathrm{pot}}+\frac12(\partial_x\xi_{\mathrm{pot}})^{2}=0$, whose viscosity solution is the Hopf–Lax formula $\xi_{\mathrm{pot}}(x,t')=\min_y[\xi_{\mathrm{pot},0}(y)+\frac{(x-y)^{2}}{2t'}]$ — exact, a minimum over initial data, the closest a fluid comes to superposition, where the minimum replaces the sum and the envelope the interference. So the inviscid favourable case gives a nonlinear equation, a finite-time catastrophe and a variational formula; the reason is that the characteristic speed is the unknown itself.

### 4. The viscous case linearises to a diffusion

Adding viscosity gives Burgers' equation $\partial_{t'}u+u\,\partial_xu=\digamma_{\mathrm{kin}}\partial_{xx}u$ with $\digamma_{\mathrm{kin}}>0$, and the Hopf–Cole transformation $u=-2\digamma_{\mathrm{kin}}\partial_x\lnΞ_{\mathrm{wfn}}$ carries it exactly into $\partial_{t'}Ξ_{\mathrm{wfn}}=\digamma_{\mathrm{kin}}\partial_{xx}Ξ_{\mathrm{wfn}}$. The linearisation smooths the catastrophe rather than removing the nonlinearity's origin: the inviscid shock becomes a layer of width of order $\digamma_{\mathrm{kin}}/u$ whose profile is the heat kernel's logarithm. Linearity and waving come apart: a reader equating "linearisable" with "has a wave equivalent" will take Burgers' equation as a counterexample, but it is the case that shows the distinction.

### 5. The dispersive case is nonlinear and integrable

Adding dispersion instead of viscosity gives Korteweg–de Vries: in the weakly nonlinear long-wave limit of a shallow layer of depth $H_0$, $\partial_{t'}\digamma_{\mathrm{elv}}+\digamma_{\mathrm{spd}}\partial_x\digamma_{\mathrm{elv}}+\frac32\frac{\digamma_{\mathrm{spd}}}{H_0}\digamma_{\mathrm{elv}}\partial_x\digamma_{\mathrm{elv}}+\frac16\digamma_{\mathrm{spd}}H_0^{2}\partial_{xxx}\digamma_{\mathrm{elv}}=0$ with $\digamma_{\mathrm{spd}}=\sqrt{g_{\mathrm{gr}}H_0}$; rescaling gives $\partial_{t'}u+6u\,\partial_xu+\partial_{xxx}u=0$. The balance of steepening against dispersion gives a travelling pulse $u=u_0\,\mathrm{sech}^{2}(\sqrt{u_0/2}(x-2u_0t'))$, checked by differentiation, whose speed is twice its amplitude — the opposite of a linear dispersive wave, whose speed is fixed by the medium. Integrability is not linearity: the equation has a Lax pair $L=-\partial_x^{2}+u$, $P=-4\partial_x^{3}+6u\partial_x+3\partial_xu$, $\partial_{t'}L=[P,L]$, and the first operator is a Schrödinger operator whose potential is the fluid; inverse scattering evolves the scattering data linearly and reconstructs the potential, so the *method* is linear. The auxiliary problem $-\omicron_{\mathrm{aux},xx}+u\omicron_{\mathrm{aux}}=\digamma_{\mathrm{spc}}\omicron_{\mathrm{aux}}$ is where a linear Schrödinger equation appears, and its unknown is not the fluid.

## What the Article Does Not Claim

It does not claim KdV is the only dispersive reduction of a shallow layer: it is the leading one in the long-wave limit. It does not claim Burgers' linearisation extends to three dimensions: it does so for potential flow only. It does not claim integrability is rare or common: it uses one integrable equation and says nothing about how many there are. It does not claim the three equations are the three regimes of one fluid as a theorem: that is a reading of their derivations, each with its own small parameter. It does not claim the Lax pair's linear problem means the equation is linear: reading it as "linearity in the wrong variable" is a reading of inverse scattering, which linearises the solution method by construction.

## Five-Sentence Summary

1. One-dimensional flow is irrotational identically and the count closes at two, so the reverse map is defined on the whole barotropic class.
2. The characteristic speeds are $u\pm c_{\mathrm{s}}$, and because speed depends on the unknown, smooth profiles steepen into a gradient catastrophe.
3. With no pressure the equation is Hopf's, with an implicit solution breaking at $t'_c=-1/\inf f'$ and a Hopf–Lax minimum as its viscosity solution.
4. Viscosity gives Burgers' equation, exactly linearised by Hopf–Cole into the heat equation, which smooths the shock rather than restoring a wave.
5. Dispersion gives Korteweg–de Vries, whose soliton speed is twice its amplitude and whose Lax pair puts the fluid as a Schrödinger potential, integrability without linearity.

## One-Sentence Version

Even in the most favourable case — one dimension, no vorticity obstruction, the count closed — the reverse map yields three nonlinear equations, a catastrophe, a diffusion and an integrable dispersive equation, and never a linear wave equation.

## What This Simplification Omits

- The characteristic and Riemann-invariant derivations; the Hopf–Lax variational calculation in detail; the inverse-scattering exposition; the notation table and further reading.

Kept: the claim; the symbol list; the one-dimensional simplification; the characteristics and catastrophe mechanism; Hopf with $t'_c$ and the Hopf–Lax formula; Burgers with Hopf–Cole; the KdV derivation, soliton and Lax pair; every non-claim.
