# __The Reverse Madelung Map: Fluid to Nonlinear Wave (simplified)__

----> <a href="../articles_physics/the-reverse-madelung-map-fluid-to-nonlinear-wave.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On the barotropic irrotational inviscid second-gradient class the reverse map returns a wave equation whose nonlinear term is the fluid's own pressure law, $V$ with $\mathrm{d}V=\mathrm{d}p_{\mathrm{th}}/\rho_{\mathrm{mass}}$ — so the output is linear exactly when the fluid is pressureless, and an ordinary first-order fluid is not in the image at all, the missing term being the second-gradient stress $Q_{\mathrm{kor}}$.

**Symbols:** $Ξ_{\mathrm{wfn}}$ the complex amplitude, $n_{\mathrm{num}}$ its modulus with $n_{\mathrm{num}}^{2}=\rho_{\mathrm{num}}$ (number density), $\digamma_{\mathrm{vel}}$ the velocity potential, $\sigma_{\mathrm{dsp}}$ the wave equation's dispersion constant; $\vec v$ velocity, $\vec\nabla_\Phi$ the material gradient, $\Delta_\Phi$ the Laplacian, $t'$ time; $V_{\mathrm{ext}}$ an external potential, $V$ the map's potential, $Q_{\mathrm{kor}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\frac{\Delta_\Phi n_{\mathrm{num}}}{n_{\mathrm{num}}}$ the second-gradient (Korteweg) term; $\rho_{\mathrm{mass}}$ mass density, $p_{\mathrm{th}}$ pressure, $h$ specific enthalpy; $\kappa$ a constant, $\gamma$ the polytropic exponent, $g$ a coupling; $Q_{\mathrm{src}}$ a source strength, $r$ radius, $\vec e_r$ the radial unit vector, $\alpha_{\mathrm{src}}=Q_{\mathrm{src}}/(4\pi\sigma_{\mathrm{dsp}})$, $\ell$ a length, $n_0,\rho_0$ reference values.

## The Load-Bearing Ideas

### 1. The forward map: continuity plus Hamilton–Jacobi with a second-gradient term

Writing $Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}e^{i\digamma_{\mathrm{vel}}/\sigma_{\mathrm{dsp}}}$ with $\vec v=\vec\nabla_\Phi\digamma_{\mathrm{vel}}$ and $n_{\mathrm{num}}^{2}=\rho_{\mathrm{num}}$, the linear equation $i\sigma_{\mathrm{dsp}}\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\PhiΞ_{\mathrm{wfn}}+V_{\mathrm{ext}}Ξ_{\mathrm{wfn}}$ splits exactly into two real equations: the imaginary part is continuity, $\partial_{t'}\rho_{\mathrm{num}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)=0$, and the real part is the Hamilton–Jacobi equation with a second-gradient term, $\partial_{t'}\digamma_{\mathrm{vel}}+\frac{\lvert\nabla\digamma_{\mathrm{vel}}\rvert^{2}}{2}+V_{\mathrm{ext}}+Q_{\mathrm{kor}}=0$ with $Q_{\mathrm{kor}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\frac{\Delta_\Phi n_{\mathrm{num}}}{n_{\mathrm{num}}}$. The gradient of the second gives the acceleration law of a pressureless fluid with $-\vec\nabla_\Phi Q_{\mathrm{kor}}$ as its only acceleration, and the term is not optional: it carries two derivatives of the density's square root. For the Gaussian $\rho_{\mathrm{num}}=\exp(-x^{2}/\ell^{2})$ in one dimension, $Q_{\mathrm{kor}}=\frac{\sigma_{\mathrm{dsp}}^{2}}{2\ell^{2}}(1-\frac{x^{2}}{\ell^{2}})$; two profiles agreeing at a point but differing in curvature differ in $Q_{\mathrm{kor}}$ there, so no function of the density's value reproduces it. The phase is not an action, and the map is written on the velocity potential, not on an action.

### 2. The reverse map: the pressure law is the nonlinear term

Given a barotropic irrotational inviscid flow, define $Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}\exp(i\digamma_{\mathrm{vel}}/\sigma_{\mathrm{dsp}})$ and $V$ by $\frac{\mathrm{d}V}{\mathrm{d}\rho_{\mathrm{num}}}=\frac{1}{\rho_{\mathrm{mass}}}\frac{\mathrm{d}p_{\mathrm{th}}}{\mathrm{d}\rho_{\mathrm{num}}}$, i.e. $\mathrm{d}p_{\mathrm{th}}=\rho_{\mathrm{mass}}\,\mathrm{d}V$; then $Ξ_{\mathrm{wfn}}$ solves $i\sigma_{\mathrm{dsp}}\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\PhiΞ_{\mathrm{wfn}}+V(\rho_{\mathrm{num}})Ξ_{\mathrm{wfn}}$ with $\rho_{\mathrm{num}}=\lvertΞ_{\mathrm{wfn}}\rvert^{2}$. The relation $\mathrm{d}p_{\mathrm{th}}=\rho_{\mathrm{mass}}\mathrm{d}V$ is Gibbs–Duhem in the map's variables, stating that $V$ is the specific enthalpy, $V=h$ up to a constant. So the pressure law and the nonlinear term are the same function written twice: the output cannot be linear while the fluid has a pressure. The formula is defined on every barotropic irrotational inviscid flow, but the equivalence holds only on the image.

### 3. What class the map is defined on, and the worked failure

A fluid is in the image when its Euler equation reads $\partial_{t'}\vec v+(\vec v\cdot\nabla)\vec v=-\frac{1}{\rho_{\mathrm{mass}}}\vec\nabla_\Phi p_{\mathrm{th}}-\vec\nabla_\Phi Q_{\mathrm{kor}}$ for some constant $\sigma_{\mathrm{dsp}}$ and some $Q_{\mathrm{kor}}$ of that form; an ordinary first-order fluid lacks the third term, and the $\Xi_{\mathrm{wfn}}$ built from it obeys the wave equation with $-Q_{\mathrm{kor}}\Xi_{\mathrm{wfn}}$ removed by hand — a term nonlocal in $\Xi_{\mathrm{wfn}}$, so no local operation restores it. The exact statement is a recognition: the wave equation is recognised in a fluid that has the term. A worked failure shows the three conditions are insufficient: the incompressible point source $\vec v=\frac{Q_{\mathrm{src}}}{4\pi r^{2}}\vec e_r$ with $\rho_{\mathrm{num}}=\rho_0$ constant is irrotational (curl vanishing by symmetry, $\digamma_{\mathrm{vel}}=-Q_{\mathrm{src}}/(4\pi r)$), inviscid and gradient-forced, yet not barotropic in the constitutive sense, since the density does not vary while the pressure does. Its inversion gives $Ξ_{\mathrm{wfn}}=n_0e^{-i\alpha_{\mathrm{src}}/r}$ with $\alpha_{\mathrm{src}}=Q_{\mathrm{src}}/(4\pi\sigma_{\mathrm{dsp}})$ and $\Delta_\PhiΞ_{\mathrm{wfn}}=-\frac{\alpha_{\mathrm{src}}^{2}}{r^{4}}Ξ_{\mathrm{wfn}}$, so $(i\sigma_{\mathrm{dsp}}\partial_{t'}+\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\Phi)Ξ_{\mathrm{wfn}}=-\frac{\sigma_{\mathrm{dsp}}^{2}\alpha_{\mathrm{src}}^{2}}{2r^{4}}Ξ_{\mathrm{wfn}}$: it solves the free equation only with the potential $-\sigma_{\mathrm{dsp}}^{2}\alpha_{\mathrm{src}}^{2}/(2r^{4})$. That one number exhibits the insufficiency.

### 4. Linearity, the nonlinear family, and the one constant

The output is linear exactly when the pressure's derivative vanishes: $V$ constant if and only if $p_{\mathrm{th}}$ constant if and only if $\vec\nabla_\Phi p_{\mathrm{th}}=0$ — pressureless dust; the free linear equation is the pressureless second-gradient fluid. An external potential does not break linearity, because it does not depend on the unknown. There is no expansion in the pressure that reaches the linear equation: a small-pressure fluid has a small nonlinearity and is not linear. The nonlinear family is indexed by the polytropic exponent: $V(\rho_{\mathrm{num}})=\frac{\kappa\gamma}{\gamma-1}\rho_{\mathrm{num}}^{\gamma-1}$, logarithmic at $\gamma=1$.

| Exponent | $p_{\mathrm{th}}$ | $V$ | Equation |
| --- | --- | --- | --- |
| $\gamma=1$ | $\kappa\rho_{\mathrm{num}}$ | $\kappa\ln\rho_{\mathrm{num}}$ | logarithmic nonlinear wave |
| $\gamma=4/3$ | $\kappa\rho_{\mathrm{num}}^{4/3}$ | $4\kappa\rho_{\mathrm{num}}^{1/3}$ | power-law nonlinear wave |
| $\gamma=5/3$ | $\kappa\rho_{\mathrm{num}}^{5/3}$ | $\frac52\kappa\rho_{\mathrm{num}}^{2/3}$ | power-law nonlinear wave |
| $\gamma=2$ | $\kappa\rho_{\mathrm{num}}^{2}$ | $2\kappa\rho_{\mathrm{num}}$ | cubic nonlinear wave |

With $\kappa=g/2$ the cubic row gives $V=g\rho_{\mathrm{num}}=g\lvertΞ_{\mathrm{wfn}}\rvert^{2}$ and the equation $i\sigma_{\mathrm{dsp}}\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\PhiΞ_{\mathrm{wfn}}+g\lvertΞ_{\mathrm{wfn}}\rvert^{2}Ξ_{\mathrm{wfn}}$: nonlinear Schrödinger, whose instances are the envelope of weakly nonlinear dispersive wave trains. $\sigma_{\mathrm{dsp}}$ is supplied by the map and not found in the fluid: the fluid's data are density, velocity and pressure, and no combination has the dimension of a dispersion constant — so the reverse map is a one-parameter family of reconstructions.

### 5. Superposition fails, and the count

The map is a bijection of states, not a linear map of solutions: two fluid solutions do not add, because the pressure force is not additive. A fluid's equations being nonlinear does not mean the wave equation behind it is: the free equation's fluid is nonlinear through $Q_{\mathrm{kor}}$ alone, the cubic's through $Q_{\mathrm{kor}}$ and $V$, and the fluid's nonlinearity does not distinguish them — which is why the thesis cannot be read off the fluid. The image's term is a stress, not a pressure: a pressure is a function of the density's value, $Q_{\mathrm{kor}}$ a function of its second derivatives, so it cannot be an equation of state and a first-order fluid is not in the image. The count: an irrotational barotropic inviscid second-gradient fluid carries two data (density and potential), matching the amplitude's two (modulus and phase); an ordinary fluid carries four or five and is not mapped.

## What the Article Does Not Claim

It does not claim no other map exists between a fluid and a wave equation: the heat equation is a linear equation reached from a fluid, and it is not a wave equation. It does not claim the constant is arbitrary: it is fixed by the medium whose wave equation is being read, and the map is silent on which medium that is. It does not claim the three conditions suffice: the point source shows they do not. It does not claim the second-gradient term is a pressure: it is the divergence of a stress. It does not claim a small-pressure fluid is nearly linear: no expansion in the pressure reaches the linear equation. It does not claim the fluid's nonlinearity reveals the wave equation's: it does not distinguish the free from the cubic case. It does not claim the equivalence holds on all fluids: only on the image, though the formula is written on every barotropic irrotational inviscid flow.

## Five-Sentence Summary

1. The forward map splits the linear wave equation into continuity and a Hamilton–Jacobi equation carrying the second-gradient term $Q_{\mathrm{kor}}$.
2. The reverse map turns the fluid's pressure law into the wave equation's nonlinear term through $\mathrm{d}V=\mathrm{d}p_{\mathrm{th}}/\rho_{\mathrm{mass}}$.
3. Only fluids carrying $Q_{\mathrm{kor}}$ are in the image: an ordinary fluid, and even the irrotational inviscid point source, fails.
4. The output is linear exactly when the fluid is pressureless, and the polytropic exponents give the logarithmic, power-law and cubic families, the cubic being nonlinear Schrödinger.
5. Superposition fails because the map is a change of variables, and the dispersion constant comes from the wave equation, not the fluid.

## One-Sentence Version

The reverse Madelung map recognises a nonlinear wave equation in a barotropic irrotational inviscid second-gradient fluid, with the pressure law as the nonlinear term, so its output is linear only for pressureless dust and an ordinary fluid is excluded by the missing Korteweg stress.

## What This Simplification Omits

- The full split identity check; the Gaussian $Q_{\mathrm{kor}}$ differentiation; the point-source inversion detail beyond the residual; the Gross–Pitaevskii and condensate discussion; the notation table and further reading.

Kept: the claim; the symbol list; both maps with all formulae; the image condition and the worked failure with $\alpha_{\mathrm{src}}$; the linearity condition; the four-row family table and the cubic nonlinear Schrödinger equation; superposition and the count; every non-claim.
