# __The Fluid–Wave Correspondence: Which Constant Each Field Carries (simplified)__

----> <a href="../articles_physics/the-fluid-wave-correspondence-which-constant-each-field-carries.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The forward map, wave to fluid, is exact and general, but the reverse, fluid to wave, is conditional and returns a nonlinear equation — so in none of the ten fluid fields surveyed is a free linear wave equation hidden, while in the three fields where the wave equation is fundamental the fluid is what it produces, and the constant $\frac{h}{2\pi}$ (or $\sigma_{\mathrm{dsp}}$) is carried by the wave equation and never by the fluid.

**Symbols:** $Ξ_{\mathrm{wfn}}$ the complex amplitude, $n_{\mathrm{num}}$ its modulus with $n_{\mathrm{num}}^{2}=\rho_{\mathrm{num}}$ (number density), $S$ the action, $h$ the action quantum, $\sigma_{\mathrm{dsp}}$ the classical dispersion constant; $m$ marker mass, $\vec v$ velocity, $\vec\nabla_\Phi$ the material gradient, $\mathrm D_{\mathrm{mat}}$ the material derivative, $t'$ time; $\digamma_{\mathrm{acc}}$ an acceleration potential, $V$ the map's potential, $Q_{\mathrm{qnt}}$ the quantum term; $p_{\mathrm{th}}$ pressure, $\rho_{\mathrm{mass}}$ mass density; $\xi_{\mathrm{pot},\mathrm{clb}},\alpha_{\mathrm{clb}},\beta_{\mathrm{clb}}$ Clebsch potentials; $\digamma_{\mathrm{kin}}$ kinematic viscosity, $u$ a one-dimensional velocity, $x$ coordinate, $\digamma_{\mathrm{spc}}$ a spectral parameter, $\omicron_{\mathrm{aux}}$ an auxiliary wave function, $\nu_m$ a mass parameter.

## The Load-Bearing Ideas

### 1. Two directions, not two inverses

The forward direction is exact and general: every solution of a linear wave equation gives a fluid by $Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}e^{2\pi iS/h}$, away from the nodes. The reverse direction is conditional and nonlinear: on barotropic irrotational inviscid flows carrying the quantum term, $i\frac{h}{2\pi}\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{hc}{8\pi^{2}\nu_m}\Delta_\PhiΞ_{\mathrm{wfn}}+V(\rho_{\mathrm{num}})Ξ_{\mathrm{wfn}}$ with $\frac{\mathrm{d}V}{\mathrm{d}\rho_{\mathrm{num}}}=\frac{1}{\rho_{\mathrm{num}}}\frac{\mathrm{d}p_{\mathrm{th}}}{\mathrm{d}\rho_{\mathrm{num}}}$, which is linear exactly when the pressure is constant. So the two directions are not inverses in the sense of a change of variables: the forward map is defined everywhere, the reverse only on a subclass, and on that subclass its output is nonlinear.

### 2. The three conditions are one criterion cut in three

"Irrotational, inviscid, barotropic" is one criterion cut into three pieces by the usual statement: the reverse map needs $\vec v=\frac1m\vec\nabla_\Phi S$ and $\mathrm D_{\mathrm{mat}}\vec v=-\vec\nabla_\Phi\digamma_{\mathrm{acc}}$ with $\digamma_{\mathrm{acc}}$ an acceleration potential, and given the two the Hamilton–Jacobi equation is a definition, not an assumption. A gradient has no curl, so $\vec\nabla_\Phi\times\vec v=\vec 0$ is necessary and, on a simply connected domain, sufficient — up to the winding period on a domain with a hole; a rotational velocity has the Clebsch form $\vec v=\vec\nabla_\Phi\xi_{\mathrm{pot},\mathrm{clb}}/m+\alpha_{\mathrm{clb}}\vec\nabla_\Phi\beta_{\mathrm{clb}}/m$ with two potentials for the two data. The force has three parts, each able to fail separately: the pressure part is a gradient exactly when the flow is isentropic, by Gibbs–Duhem, barotropicity being sufficient and not necessary; the viscous part fails by having no action; the medium's part (a second-gradient stress) fails by being nonlocal in the amplitude. So the folk statement is one condition on the velocity and two on the force, all necessary, none sufficient. For the fluid to be the reading of a wave equation of the theory's form, $\digamma_{\mathrm{acc}}=\frac{V(\rho_{\mathrm{num}})}{m}+\frac{Q_{\mathrm{qnt}}}{m}$ — a function of the density plus the quantum term; miss the first and the equation has an external potential, miss the second and it is nonlocal.

### 3. The table: ten fluid fields and three reversed ones

| Field | Wave equivalent | Reason |
| --- | --- | --- |
| Irrotational inviscid barotropic fluid physics | yes, nonlinear | the reverse map; $V$ from $p_{\mathrm{th}}$ |
| The same, pressureless | yes, linear | the free wave equation; no pressure to hold |
| Irrotational inviscid, pressure not a function of the density | a linear equation with an external potential | the potential is of position, not of the density |
| Rotational fluid physics | no | vorticity, two data with no target |
| Viscous flow, Navier–Stokes | no wave; a diffusion equation in $1$D | dissipation has no action |
| Baroclinic flow | no | the state needs two variables |
| Geophysical flows, shallow water | no; KdV in a limit | rotational, baroclinic, weakly nonlinear |
| Plasma and magnetohydrodynamics | no; nonlinear analogues | structured, rotational, non-barotropic |
| Engineering computational fluid dynamics | no | viscous, rotational, often turbulent |
| Classical astrophysics | no | viscous or rotational, general state law |
| Wave dark matter | reversed | the Klein–Gordon equation is fundamental |
| Superfluids and condensates | reversed | the Gross–Pitaevskii equation is fundamental |
| Relativistic quantum plasmas | reversed | the Dirac equation is fundamental |

The first ten rows have a fluid equation as their fundamental law, and in none is a free linear wave equation hidden — the linear cases carry an external potential instead. The reasons: rotational flows have vorticity with no target, the wave function spending its two data on modulus and phase while the Clebsch pair supplies the two missing functions; viscous flows are odd under time reversal with a fixed sign, so no functional varies to them; baroclinic flows need two variables, so the nonlinear term has no function to be; an incompressible irrotational flow is gradient-forced even with a non-barotropic pressure, so the phase exists but the potential is not a law of the fluid; geophysical flows are rotational and baroclinic at once with KdV as a weakly nonlinear long-wave limit that discards the rotation; and a stellar interior is barotropic to excellent accuracy but neither irrotational nor inviscid. In the three reversed rows the wave equation is written first because it is the law, and the fluid — density, velocity and the field's own data — is read from it.

### 4. The one liquid case that is linear, and why it is not a wave

The Hopf–Cole transformation is the section's only exact linearisation, and read as a map it is the reverse map with an imaginary action quantum: put $h=-12.57im\digamma_{\mathrm{kin}}$ and $V=0$, then $ih=12.57m\digamma_{\mathrm{kin}}$ and $-\frac{h^{2}}{4\pi^{2}}/2m=2m\digamma_{\mathrm{kin}}^{2}$, so $2m\digamma_{\mathrm{kin}}\partial_{t'}Ξ_{\mathrm{wfn}}=2m\digamma_{\mathrm{kin}}^{2}\partial_{xx}Ξ_{\mathrm{wfn}}$, i.e. $\partial_{t'}Ξ_{\mathrm{wfn}}=\digamma_{\mathrm{kin}}\partial_{xx}Ξ_{\mathrm{wfn}}$ — the heat equation, exactly and with no remainder. So the viscous failure is not a failure of the gradient test: in one dimension the viscous force is a gradient, $\digamma_{\mathrm{kin}}\partial_{xx}u=\partial_x(\digamma_{\mathrm{kin}}\partial_xu)$, and the map runs; what fails is that the potential is a rate and not an energy, the Hopf–Cole $Ξ_{\mathrm{wfn}}=\exp(-\int u\,\mathrm{d}x/(2\digamma_{\mathrm{kin}}))$ having a real logarithm, so the map's $S$ is imaginary. A conservative force gives a real action and an oscillating equation, a dissipative force a rate and a decaying one: the output is linear but does not oscillate, its content being the smoothing of a shock into a layer of width $\digamma_{\mathrm{kin}}/u$. The KdV equation is integrable by inverse scattering whose auxiliary problem is $-\omicron_{\mathrm{aux},xx}+u\omicron_{\mathrm{aux}}=\digamma_{\mathrm{spc}}\omicron_{\mathrm{aux}}$ — there the fluid $u$ is the potential and the unknown is an auxiliary wave function, so integrability is not linearity. A fluid equation can be linearised, and the linear equation is either parabolic or a scattering problem; neither is the free linear wave equation of the trilogy.

### 5. What this means for the block

The fluid layer is a reading of the field, not a model of a fluid: its vocabulary reaches exactly as far as the field's data reach, and stops where pressure, vorticity and viscosity begin. The reading is not a superfluid, because a superfluid's fluid is derived from an order parameter, and it is not a wave equivalent, because the wave equation comes first — the reading's order is the reverse of the order that would make either denial a problem. Circulation, vorticity and spin can be borrowed from fluid physics, because the algebra supplies them; pressure, temperature and dissipation cannot, because it does not.

## What the Article Does Not Claim

It does not claim a fluid can never be fundamental: it claims that no field in the table has a fluid as fundamental law with a free linear wave equation as a consequence. It does not claim the table is exhaustive: it lists the fields whose equations this section has analysed. It does not claim the applied fields' nonlinearities are of Gross–Pitaevskii form: their nonlinearities are their own, and the reason column says only that they are not linear. It does not claim barotropicity is necessary for the pressure force to be a gradient: it is sufficient, isentropy being the exact condition. It does not claim the linear output is an ordinary fluid: it requires a pressureless fluid. It does not claim integrability is linearity. It does not claim the heat equation counts as a wave equation.

## Five-Sentence Summary

1. The forward map is exact and general, while the reverse is defined only on a subclass and returns a nonlinear equation there.
2. The three folk conditions are one integrability criterion cut in three: a gradient velocity and a gradient force, with the Hamilton–Jacobi equation following by definition.
3. In the ten fluid fields no free linear wave equation is hidden, the linear cases carrying an external potential instead, while three fields reverse the order because their wave equation is fundamental.
4. The one exact fluid linearisation is Hopf–Cole, which is the reverse map with an imaginary action quantum and yields the heat equation, parabolic and not oscillatory.
5. The fluid layer is therefore a reading of the field, borrowing circulation and spin but not pressure, temperature or dissipation.

## One-Sentence Version

The wave-to-fluid map is exact and general but the fluid-to-wave map is conditional and nonlinear, so no fluid field in the survey hides a free linear wave equation, the one exact linearisation being a diffusion, and the constant that fixes the correspondence belongs to the wave equation and not the fluid.

## What This Simplification Omits

- The full Hamilton–Jacobi derivation; the Clebsch discussion in detail; the per-row reasons beyond a summary; the three reversed cases in full; the notation table and further reading.

Kept: the claim; the symbol list; both directions; the one-criterion argument with the acceleration condition; the complete thirteen-row table; the Hopf–Cole identification with $h=-12.57im\digamma_{\mathrm{kin}}$ and the KdV remark; the block's meaning; every non-claim.
