# __The Reverse Madelung Map: Fluid to Nonlinear Wave__

----> <a href="../articles_physics_simplified/the-reverse-madelung-map-fluid-to-nonlinear-wave_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The reverse map exists exactly on the class the count fixes, and on that class it returns a nonlinear equation whenever the fluid has a pressure. That is the article's claim, and both halves of it are conditional. The class is the barotropic irrotational inviscid one, of [The Equation of State and the Barotropic Condition](the-equation-of-state-and-the-barotropic-condition.html) and [The Vorticity Form and the Irrotational Condition](the-vorticity-form-and-the-irrotational-condition.html). On that class the two fluid equations are equivalent to one complex equation for one complex unknown, and the pressure law becomes the equation's nonlinear term.

The objection is that this is Madelung's transformation run backwards, and that running a transformation backwards is a renaming. Madelung's map takes a linear wave equation to a fluid; if the map is invertible, the inverse is a definition of the complex amplitude, and calling a definition a result is the cheapest move in the subject.

The answer is that the inverse is not a definition, and the reason is a term with two derivatives of the density. The forward map is exact and general away from the surfaces on which the density vanishes: every solution of the linear equation gives a fluid. The inverse is defined only on the image of the forward map, and the image is not the class of ordinary fluids. An ordinary fluid's Euler equation has no second-gradient term, so the $Ξ_{\mathrm{wfn}}$ built from its density and potential obeys an equation that is neither linear nor local. What the inverse map does is *recognise* that term as the Laplacian of the complex amplitude. **A fluid that does not carry it is not in the image, and no amount of rewriting puts it there.**

The one constant makes the point in one line. The fluid's data are a density, a velocity and a pressure; none of them has the dimension of the wave equation's dispersion constant, and no combination of them does. That constant is supplied by the map and not found in the fluid. **An inverse that must invent a dimensionful constant is not an identity.**

What the article establishes is therefore a conditional. On the class, the fluid is the reading of a wave equation; the reading is exact; the equation's linearity is exactly the vanishing of the pressure; and the equation's *class* is fixed by a stress that a first-order fluid does not have. The pressureless member is the linear one, and **the pressureless member is not an ordinary fluid: it is a dust whose only force is the second-gradient term**.

The term has a classical name and the map has a classical range. The stress that carries the second derivatives is Korteweg's, introduced for capillarity and for the diffuse interface, and the equation the map produces is the nonlinear Schrödinger equation of a dispersive medium. The map is stated here for that range, so that the identification of the constant with a particular medium's reads as an application of it.

## The Forward Map in One Display

The forward map writes the complex amplitude as a modulus and a phase. With

$$
Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}\,e^{i\digamma_{\mathrm{vel}}/\sigma_{\mathrm{dsp}}},
\qquad
\vec v=\vec\nabla_\Phi\digamma_{\mathrm{vel}} ,
$$

**The density amplitude.** The modulus of the field is the amplitude $n_{\mathrm{num}}$, defined by its square, $n_{\mathrm{num}}^{2}=\rho_{\mathrm{num}}$, and $n_0$ likewise with $n_0^{2}=\rho_0$: a root of a density is a half power of the base units and is never printed.


where $\digamma_{\mathrm{vel}}$ is the velocity potential and $\sigma_{\mathrm{dsp}}$ the dispersion constant of the wave equation, the linear equation

$$
i\sigma_{\mathrm{dsp}}\,\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\PhiΞ_{\mathrm{wfn}}+V_{\mathrm{ext}}\,Ξ_{\mathrm{wfn}}
$$

splits into two real equations. The imaginary part is the continuity equation,

$$
\partial_{t'}\rho_{\mathrm{num}}+\vec\nabla_\Phi\cdot\bigl(\rho_{\mathrm{num}}\vec v\bigr)=0,
$$

and the real part is the Hamilton–Jacobi equation with a second-gradient term,

$$
\partial_{t'}\digamma_{\mathrm{vel}}+\frac{\lvert\nabla\digamma_{\mathrm{vel}}\rvert^{2}}{2}+V_{\mathrm{ext}}+Q_{\mathrm{kor}}=0,
\qquad
Q_{\mathrm{kor}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\frac{\Delta_\Phi n_{\mathrm{num}}}{n_{\mathrm{num}}} .
$$

Taking the gradient of the second gives the acceleration law of a pressureless fluid, with $-\vec\nabla_\Phi Q_{\mathrm{kor}}$ as its only acceleration.

The split is exact and the second-gradient term is not optional. It is the term that the Laplacian contributes, and it carries two derivatives of the density's square root. It is checked by expanding $-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\PhiΞ_{\mathrm{wfn}}/Ξ_{\mathrm{wfn}}$ into its real and imaginary parts: the two parts are the two equations above, term by term, with no remainder.

One example fixes what kind of object it is. For the Gaussian density $\rho_{\mathrm{num}}=\exp(-x^{2}/\ell^{2})$ in one dimension,

$$
Q_{\mathrm{kor}}=\frac{\sigma_{\mathrm{dsp}}^{2}}{2\ell^{2}}\left(1-\frac{x^{2}}{\ell^{2}}\right),
$$

which is checked by differentiating twice. Two density profiles that agree at a point and differ in curvature give different values of $Q_{\mathrm{kor}}$ at that point. **So no function of the density's *value* reproduces it**, and that is what the next section turns into the theorem that the pressure cannot stand in for it.

The phase is not an action, and the velocity potential is the right variable. A marker's action is its velocity potential times its mass, so writing the map on $\digamma_{\mathrm{vel}}$ rather than on an action keeps the article free of a mass. Every display below is in velocities, densities and specific energies, which are the fluid's own dimensions.

## The Reverse Map

The inverse is written on the same two variables, and its output is fixed by one derivative. Given a barotropic irrotational inviscid flow, define $Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}\exp(i\digamma_{\mathrm{vel}}/\sigma_{\mathrm{dsp}})$ with $\vec v=\vec\nabla_\Phi\digamma_{\mathrm{vel}}$. The continuity equation is already the imaginary part. The Euler equation becomes the real part if and only if the pressure force is the gradient of a function of the density, and the function is fixed by

$$
\frac{\mathrm{d}V}{\mathrm{d}\rho_{\mathrm{num}}}=\frac{1}{\rho_{\mathrm{mass}}}\frac{\mathrm{d}p_{\mathrm{th}}}{\mathrm{d}\rho_{\mathrm{num}}},
\qquad\text{that is}\qquad
\mathrm{d}p_{\mathrm{th}}=\rho_{\mathrm{mass}}\,\mathrm{d}V .
$$

Then $Ξ_{\mathrm{wfn}}$ solves

$$
i\sigma_{\mathrm{dsp}}\,\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\PhiΞ_{\mathrm{wfn}}+V(\rho_{\mathrm{num}})\,Ξ_{\mathrm{wfn}} ,
\qquad
\rho_{\mathrm{num}}=\lvertΞ_{\mathrm{wfn}}\rvert^{2} .
$$

The relation $\mathrm{d}p_{\mathrm{th}}=\rho_{\mathrm{mass}}\mathrm{d}V$ is the Gibbs–Duhem relation in the map's variables. It states that $V$ is the specific enthalpy, $\mathrm{d}h=\mathrm{d}p_{\mathrm{th}}/\rho_{\mathrm{mass}}$, and the identification is $V=h$. The check is one differentiation: the pressure force per unit mass is $-\vec\nabla_\Phi p_{\mathrm{th}}/\rho_{\mathrm{mass}}=-\vec\nabla_\Phi V$, and that is the acceleration the real part of the wave equation produces. $V$ is fixed up to an additive constant, and a constant shifts the frequency of the phase and nothing else.

So the pressure law and the nonlinear term are the same function, written twice. That is the article's content in one sentence, and it is the reason the output of the map cannot be linear while the fluid has a pressure: a non-constant $V$ is a non-constant coefficient multiplying $Ξ_{\mathrm{wfn}}$, and a coefficient that depends on $\lvertΞ_{\mathrm{wfn}}\rvert^{2}$ is a nonlinearity.

The formula and the equivalence are two different objects, and the distinction carries the article. The formula $Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}\,e^{i\digamma_{\mathrm{vel}}/\sigma_{\mathrm{dsp}}}$ is defined on every barotropic irrotational inviscid flow: it is three lines and no hypothesis beyond the existence of the two variables. What is *not* available on every such flow is the equivalence — the statement that $Ξ_{\mathrm{wfn}}$ obeys a local wave equation. That holds on the image of the forward map and nowhere else, and the next section characterises the image.

## What Class the Map Is Defined On

The equivalence holds on the image of the forward map, and the image is characterised by the second-gradient term. A fluid is in the image when its Euler equation reads

$$
\partial_{t'}\vec v+\bigl(\vec v\cdot\nabla\bigr)\vec v=-\frac{1}{\rho_{\mathrm{mass}}}\vec\nabla_\Phi p_{\mathrm{th}}-\vec\nabla_\Phi Q_{\mathrm{kor}}
$$

for some constant $\sigma_{\mathrm{dsp}}$ and some $Q_{\mathrm{kor}}$ of the form above. The first two terms are the ordinary fluid's; the third is the second-gradient term, and it is the term that the map reads as the Laplacian.

**An ordinary fluid is not in the image, and the failure is exact.** Set the second-gradient term to zero, as every first-order fluid does, and take an irrotational barotropic flow. The $Ξ_{\mathrm{wfn}}$ built from it obeys

$$
i\sigma_{\mathrm{dsp}}\,\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\PhiΞ_{\mathrm{wfn}}+V(\rho_{\mathrm{num}})\,Ξ_{\mathrm{wfn}}-Q_{\mathrm{kor}}\,Ξ_{\mathrm{wfn}} ,
$$

which is the wave equation with one term removed by hand. The removed term is nonlocal in $Ξ_{\mathrm{wfn}}$: it is a second derivative of $\lvertΞ_{\mathrm{wfn}}\rvert$ divided by $\lvertΞ_{\mathrm{wfn}}\rvert$, which no local operator on $Ξ_{\mathrm{wfn}}$ reproduces. So the equation is not a wave equation of the map's family, and no choice of its coefficients makes it one.

This is the honest form of the "one-way" thesis, and it is stronger than the slogan. The slogan says that a fluid generally has no wave equivalent. The exact statement is that the equivalence is a *recognition*: the wave equation is recovered when the fluid already carries the term the wave equation would put there, and the term is not a first-order fluid term. A fluid that carries it is a second-gradient fluid; a fluid that does not is outside the map, and stays outside however the variables are renamed.

The barotropic condition is what makes the recognition possible at all. A non-barotropic fluid's force is not the gradient of a function of the density, so even the first-order part of the force has no $V$ to be read as. Barotropicity is therefore necessary for the map and insufficient for it, and the sufficiency is supplied by the second-gradient term. The two conditions are of different kinds, and the count of the previous articles sees only the first.

## A Worked Failure

One exact flow shows that the three conditions are not the whole story, and the residual fits in one line. Take the incompressible point source in three dimensions,

$$
\vec v=\frac{Q_{\mathrm{src}}}{4\pi r^{2}}\,\vec e_r ,
\qquad
\rho_{\mathrm{num}}=\rho_0\ \text{constant} .
$$

It passes the velocity test, the inviscid test and the force test. Its curl vanishes by symmetry, so $\digamma_{\mathrm{vel}}=-Q_{\mathrm{src}}/(4\pi r)$ and $\vec v=\vec\nabla_\Phi\digamma_{\mathrm{vel}}$. It is inviscid. And because the density is uniform, $\rho_{\mathrm{mass}}$ is a constant and the pressure force is a gradient by inspection, $(1/\rho_{\mathrm{mass}})\vec\nabla_\Phi p_{\mathrm{th}}=\vec\nabla_\Phi(p_{\mathrm{th}}/\rho_{\mathrm{mass}})$. Euler's equation fixes the pressure field that drives the flow, $p_{\mathrm{th}}=p_\infty-\rho_{\mathrm{mass}}Q_{\mathrm{src}}^{2}/(32\pi^{2}r^{4})$, so the flow is a genuine solution and not a kinematic guess.

So the flow is irrotational, inviscid, and its pressure force is a gradient, and it is still not barotropic in the constitutive sense. The density does not vary and the pressure does, so no law $p_{\mathrm{th}}(\rho_{\mathrm{num}})$ reproduces that field, and the map's $V(\rho_{\mathrm{num}})$ does not exist for it.

The inversion can nevertheless be performed, and its output is one residual. With $\alpha_{\mathrm{src}}=Q_{\mathrm{src}}/(4\pi\sigma_{\mathrm{dsp}})$ the amplitude is $Ξ_{\mathrm{wfn}}=n_0\,e^{-i\alpha_{\mathrm{src}}/r}$. Since $-\alpha_{\mathrm{src}}/r$ is harmonic and $\lvert\nabla(-\alpha_{\mathrm{src}}/r)\rvert^{2}=\alpha_{\mathrm{src}}^{2}/r^{4}$,

$$
\Delta_\PhiΞ_{\mathrm{wfn}}=-\frac{\alpha_{\mathrm{src}}^{2}}{r^{4}}\,Ξ_{\mathrm{wfn}} ,
$$

and therefore

$$
\Bigl(i\sigma_{\mathrm{dsp}}\,\partial_{t'}+\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\Phi\Bigr)Ξ_{\mathrm{wfn}}
=-\frac{\sigma_{\mathrm{dsp}}^{2}\alpha_{\mathrm{src}}^{2}}{2\,r^{4}}\,Ξ_{\mathrm{wfn}} .
$$

The left side vanishes for a solution of the free equation and it does not vanish here. So $Ξ_{\mathrm{wfn}}$ solves the free equation with the potential $-\sigma_{\mathrm{dsp}}^{2}\alpha_{\mathrm{src}}^{2}/(2r^{4})$: an external potential, produced by the flow's own pressure field, and not a function of the density. The failure is not a loss of information and not a nonlocality; it is that the potential the flow supplies is a function of position and no law of state produces it.

That is the insufficiency of the three conditions, exhibited in one number. The flow is as favourable as a flow can be — steady, irrotational, inviscid, incompressible — and it is still not the reading of a wave equation of the map's form. What it is the reading of is a wave equation with a potential that the fluid does not contain, which is the first of the two failures the criterion admits.

## Linearity

The map's output is linear exactly when the pressure's derivative vanishes. Since $\mathrm{d}V=\mathrm{d}p_{\mathrm{th}}/\rho_{\mathrm{mass}}$, the function $V$ is constant exactly when $p_{\mathrm{th}}$ is constant. A constant $V$ is a global phase and can be removed by redefining $Ξ_{\mathrm{wfn}}$; a non-constant $V$ cannot. So

$$
V\ \text{constant}
\iff
p_{\mathrm{th}}\ \text{constant}
\iff
\vec\nabla_\Phi p_{\mathrm{th}}=0 ,
$$

and the last is the statement that the fluid is a pressureless dust.

So the free linear equation is the pressureless second-gradient fluid. Its fluid has one force, the gradient of $Q_{\mathrm{kor}}$, and no pressure. The linearity of the wave equation and the absence of a pressure are the same fact read in two languages.

An external potential does not break the linearity, and the reason is that it does not depend on the unknown. A potential $V_{\mathrm{ext}}(\vec r)$ adds a term to the wave equation that is a function of position alone, so the equation remains linear in $Ξ_{\mathrm{wfn}}$. In the fluid's language it adds a force that is not a function of the density, so it is not a pressure either: it is an external field. The distinction is the one the previous article drew between the two terms of the force.

So the linear case is not the small-pressure case. A fluid with a small pressure has a small nonlinearity and is not linear; a fluid with no pressure is linear. **There is no expansion in the pressure that reaches the linear equation**, because the linear equation is the zeroth-order term of a family whose first-order term is already the nonlinearity.

## The Nonlinear Family

One function indexes the family, and the polytropic exponent is its only parameter. The law is written here on the number density, in units where one marker has unit mass so that the number density and the mass density coincide; the general case is the same with $\kappa$ rescaled. With $p_{\mathrm{th}}=\kappa\rho_{\mathrm{num}}^{\gamma}$ and $\gamma\ne1$,

$$
V(\rho_{\mathrm{num}})=\frac{\kappa\gamma}{\gamma-1}\,\rho_{\mathrm{num}}^{\gamma-1},
$$

and for $\gamma=1$ the integral is logarithmic, $V=\kappa\ln\rho_{\mathrm{num}}$. The check is one differentiation: $\mathrm{d}V/\mathrm{d}\rho_{\mathrm{num}}=\kappa\gamma\rho_{\mathrm{num}}^{\gamma-2}$, and $\mathrm{d}p_{\mathrm{th}}/(\rho_{\mathrm{mass}}\mathrm{d}\rho_{\mathrm{num}})=\kappa\gamma\rho_{\mathrm{num}}^{\gamma-2}$ in those units.

| Exponent | $p_{\mathrm{th}}$ | $V$ | Equation |
|---|---|---|---|
| $\gamma=1$ | $\kappa\rho_{\mathrm{num}}$ | $\kappa\ln\rho_{\mathrm{num}}$ | logarithmic nonlinear wave |
| $\gamma=4/3$ | $\kappa\rho_{\mathrm{num}}^{4/3}$ | $4\kappa\rho_{\mathrm{num}}^{1/3}$ | power-law nonlinear wave |
| $\gamma=5/3$ | $\kappa\rho_{\mathrm{num}}^{5/3}$ | $\frac52\kappa\rho_{\mathrm{num}}^{2/3}$ | power-law nonlinear wave |
| $\gamma=2$ | $\kappa\rho_{\mathrm{num}}^{2}$ | $2\kappa\rho_{\mathrm{num}}$ | cubic nonlinear wave |

The last row is the one with a physical name and the one the next article takes up. With $\kappa=g/2$ the potential is $V=g\rho_{\mathrm{num}}=g\lvertΞ_{\mathrm{wfn}}\rvert^{2}$, and the equation is

$$
i\sigma_{\mathrm{dsp}}\,\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{\sigma_{\mathrm{dsp}}^{2}}{2}\Delta_\PhiΞ_{\mathrm{wfn}}+g\lvertΞ_{\mathrm{wfn}}\rvert^{2}Ξ_{\mathrm{wfn}} ,
$$

the nonlinear Schrödinger equation with a cubic nonlinearity. Its instances are the envelope of a weakly nonlinear dispersive wave train — deep-water waves, light in a nonlinear medium, Langmuir waves in a plasma — and the dilute condensate of [Superfluids and BECs: The Gross–Pitaevskii Equation as the Nonlinear Reverse Map](superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.html), which is the same equation under another name.

The first row is the one that is linear in appearance and not in fact. The logarithmic equation has a nonlinearity $\kappa\ln\lvertΞ_{\mathrm{wfn}}\rvert^{2}$, which is weak in the sense that it does not grow, and strong in the sense that it is not linear. It is the map of an isothermal fluid, and an isothermal fluid is as close to a pressureless one as a fluid with a temperature can be.

The two middle rows are the polytropic exponents of a stellar interior. The exponents $4/3$ and $5/3$ are the ones that give the Chandrasekhar mass, and their wave equations are power-law equations of a fractional degree, for which no closed-form solution is known in general.

## Superposition Fails, and That Is Not a Defect of the Map

The map is a bijection of states and not a linear map of solutions. Two fluid solutions do not add, because the pressure force is not additive: two flows with $p_{\mathrm{th}}=\kappa\rho_{\mathrm{num}}^{2}$ superposed have a density whose square is not the sum of the squares. The map is exact on each state and it is not linear on the set of states, and the two statements are consistent because a bijection of states need not be linear.

This is the difference between the map and a change of basis. A change of basis of a linear space is linear, so it carries superpositions to superpositions. The Madelung map is not a change of basis: it is a change of *variables* in a nonlinear system, and the nonlinearity is what the pressure contributes. So the failure of superposition is exactly the statement that the mapped fluid is not a first-order fluid.

The converse trap is worth naming, because it is where a careless reader falls. A fluid's equations being nonlinear does *not* mean the wave equation behind it is nonlinear. The free equation's fluid is nonlinear in its own variables too: the second-gradient term is a second derivative of the density, so the pair $(\rho_{\mathrm{num}},\vec v)$ obeys a nonlinear system even though $Ξ_{\mathrm{wfn}}$ obeys a linear one. So

| Wave equation | Fluid variables |
|---|---|
| linear, free | nonlinear, through $Q_{\mathrm{kor}}$ |
| nonlinear, cubic | nonlinear, through $Q_{\mathrm{kor}}$ and $V$ |

and the fluid's nonlinearity does not distinguish the two rows. That is the reason the section's thesis cannot be read off the fluid, and the reason the reverse map needs a constant the fluid does not supply.

## The One Constant

$\sigma_{\mathrm{dsp}}$ is supplied by the map and is not found in the fluid. The fluid's data are a density, a velocity and a pressure, with dimensions of inverse volume, velocity and force per area. **There is no combination of them with the dimension of the dispersion constant**, which is a length squared over a time. The wave equation has one, and the fluid has none.

So the reverse map is a one-parameter family of reconstructions, and the parameter is not in the fluid. Change $\sigma_{\mathrm{dsp}}$ and the same fluid is the reading of a different wave equation, with the same phase if the amplitude is held fixed. Nothing in the fluid selects the constant. The selection is made by identifying the medium whose wave equation it is, and that identification is the programme's step, not the fluid's content.

The same argument is what makes the section's claim about the fields of physics. In every field where a wave equation is fundamental, the constant comes from that equation's own Lagrangian and not from a fluid. In every field where a fluid equation is fundamental, no such constant exists, and the question of a wave equivalent has no content. The map is defined between them and it runs from the equation that has the constant to the equations that do not.

## The Second-Gradient Stress

The term the image carries is a stress and not a pressure, and the distinction is the reason it cannot be an equation of state. A pressure is a function of the density's value; $Q_{\mathrm{kor}}$ is a function of the density's second derivative. The force $-\vec\nabla_\Phi Q_{\mathrm{kor}}$ is therefore the divergence of a stress that depends on gradients of the density, and such a stress is Korteweg's: he introduced it for capillarity, and it is the classical description of a diffuse interface, where the surface tension is the integral of a gradient energy across the interface.

That is why a first-order fluid is not in the image, stated in the language of material properties. A first-order fluid's stress depends on the density and the strain rate; a second-gradient fluid's stress depends on the density's gradients as well. The map's image is the second class and not the first, and the second class is a genuine classical medium: it is the fluid of a van der Waals interface, of a capillary film, and of a dispersion-managed wave train.

Three names for one equation, and they are the same statement in three literatures. The map's output is the nonlinear Schrödinger equation in wave theory, the Gross–Pitaevskii equation in the theory of a dilute condensate, and the cubic nonlinear wave equation of a Korteweg fluid in continuum mechanics. The mathematics is one object; the constant $\sigma_{\mathrm{dsp}}$ and the sign of $g$ are what the three readings differ in.

The reading in which the constant is an action per unit mass is the spin-zero band's, and it is a case of this map and not a different one. [The Spin-Zero Fluid](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-spin-zero-fluid.html) carries it, with the constant identified there as $\frac{c}{2\pi\nu_m}$ and the second-gradient term named the quantum potential. Nothing in the present article depends on that identification, and the map is stated here for the classical case so that the identification reads as an application.

## The Count, Restated

The map has two cases and they are two counts. An irrotational barotropic inviscid second-gradient fluid carries two data, the density and the velocity potential; the complex amplitude carries two, the modulus and the phase. An ordinary fluid carries four or five and the amplitude has no room for the excess. The map is exact on the first and not defined on the second.

| Case | Fluid data | Amplitude data | Map |
|---|---|---|---|
| Irrotational barotropic inviscid, second-gradient | $2$ | $2$ | exact, nonlinear if pressured |
| Ordinary fluid | $4$ or $5$ | $2$ | not defined |

So the article's claim is a statement about the first row, and the second row is where the section's thesis lives. On the first row the map exists and its output is nonlinear whenever the pressure is non-constant. On the second row there is no map, and the reason is the two excess data of the previous articles. The count is the whole of the obstruction and the constant is the whole of the freedom.

## What Is Established and What Is Interpretation

Established. That the flow $\vec v=Q_{\mathrm{src}}\vec e_r/(4\pi r^{2})$ is irrotational, inviscid and gradient-forced, and that its inversion gives $\Delta_\PhiΞ_{\mathrm{wfn}}=-\alpha_{\mathrm{src}}^{2}Ξ_{\mathrm{wfn}}/r^{4}$, by differentiation, so that the three conditions are insufficient. That the formula of the map is defined on every barotropic irrotational inviscid flow while the equivalence holds only on the image. That $V=h$ is the specific enthalpy and is fixed up to a constant. That the forward map splits the linear equation into the continuity equation and a Hamilton–Jacobi equation with the term $Q_{\mathrm{kor}}=-\sigma_{\mathrm{dsp}}^{2}\Delta_\Phi n_{\mathrm{num}}/(2n_{\mathrm{num}})$, by expansion. That the reverse map's nonlinear term is fixed by $\mathrm{d}V/\mathrm{d}\rho_{\mathrm{num}}=\mathrm{d}p_{\mathrm{th}}/(\rho_{\mathrm{mass}}\mathrm{d}\rho_{\mathrm{num}})$, and that the polytropic families follow by integration. That $V$ is constant exactly when $p_{\mathrm{th}}$ is, so the linear case is the pressureless one. That no combination of the fluid's data has the dimension of the dispersion constant.

Interpretation. That the equivalence on the image rather than the formula on all fluids is the right reading of the one-way correspondence. That the second-gradient term is the term the wave equation contributes and the fluid does not is exact as an identity; that this identity *explains* the direction of the correspondence is the programme's step. That the free equation is the pressureless member is a theorem on the map's family, and calling its fluid "the pressureless second-gradient fluid" is a reading of that theorem.

Not claimed. It is not claimed that no other map exists between a fluid and a wave equation. The heat equation of [Viscosity and the Rayleigh Dissipation Function](viscosity-and-the-rayleigh-dissipation-function.html) is a linear equation reached from a fluid, and it is not a wave equation. It is not claimed that the constant is arbitrary: it is fixed by the medium whose wave equation is being read, and the map is silent on which medium that is.

## Summary

The forward map writes $Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}e^{i\digamma_{\mathrm{vel}}/\sigma_{\mathrm{dsp}}}$ and splits a linear wave equation into the continuity equation and a Hamilton–Jacobi equation carrying the second-gradient term $Q_{\mathrm{kor}}$. It is exact away from the surfaces on which the density vanishes.

The reverse map builds $Ξ_{\mathrm{wfn}}$ from a barotropic irrotational inviscid flow, and its nonlinear term is fixed by $\mathrm{d}p_{\mathrm{th}}=\rho_{\mathrm{mass}}\mathrm{d}V$. The pressure law and the nonlinearity are one function.

The formula of the map is defined on every barotropic irrotational inviscid flow; the equivalence holds on the image of the forward map, and the image carries the second-gradient term. So the correspondence is a recognition and not an inversion.

A flow can pass every one of the three tests and still fail. The incompressible point source is irrotational, inviscid and gradient-forced, and its inversion obeys the free equation plus the term $-\sigma_{\mathrm{dsp}}^{2}\alpha_{\mathrm{src}}^{2}Ξ_{\mathrm{wfn}}/(2r^{4})$: a wave equation with an external potential, which is not a law of state.

The output is linear exactly when the pressure is constant. The free linear equation is the pressureless second-gradient fluid, whose only force is $-\vec\nabla_\Phi Q_{\mathrm{kor}}$.

One exponent indexes the nonlinear family: $\gamma=1$ logarithmic, $\gamma=4/3$ and $5/3$ for the polytropic stars, $\gamma=2$ for the cubic equation of the next article.

Superposition fails on the map and that is not a defect: **the map is a bijection of states and not a linear map of solutions**. And a fluid's nonlinearity does not reveal the wave equation's linearity, because the free equation's fluid is nonlinear too.

$\sigma_{\mathrm{dsp}}$ is supplied by the map, not found in the fluid, so the reconstruction is a one-parameter family.

The term the image carries is a Korteweg stress and not a pressure, which is why a first-order fluid is outside the map. The same equation is the nonlinear Schrödinger equation, the Gross–Pitaevskii equation and the cubic equation of a Korteweg fluid; the three readings differ in the constant and the sign.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}e^{i\digamma_{\mathrm{vel}}/\sigma_{\mathrm{dsp}}}$ | Complex amplitude of the map |
| $\rho_{\mathrm{num}}=\lvertΞ_{\mathrm{wfn}}\rvert^{2}$ | Number density |
| $\digamma_{\mathrm{vel}}$ | Velocity potential; $\vec v=\vec\nabla_\Phi\digamma_{\mathrm{vel}}$ |
| $\sigma_{\mathrm{dsp}}$ | Dispersion constant of the wave equation; a length squared over a time |
| $Q_{\mathrm{kor}}=-\sigma_{\mathrm{dsp}}^{2}\Delta_\Phi n_{\mathrm{num}}/(2n_{\mathrm{num}})$ | Second-gradient term of the image |
| $V(\rho_{\mathrm{num}})$ | Nonlinear term of the reverse map |
| $\mathrm{d}p_{\mathrm{th}}=\rho_{\mathrm{mass}}\mathrm{d}V$ | The map's Gibbs–Duhem relation |
| $V=h$ | Specific enthalpy |
| $Q_{\mathrm{src}}$ | Volume flux of the point source |
| $\alpha_{\mathrm{src}}=Q_{\mathrm{src}}/(4\pi\sigma_{\mathrm{dsp}})$ | Winding parameter of the source's phase |
| $\rho_0$ | Uniform density of the source flow |
| $p_\infty$ | Pressure at infinity of the source flow |
| $p_{\mathrm{th}}=\kappa\rho_{\mathrm{num}}^{\gamma}$ | Polytropic law |
| $\gamma$ | Polytropic exponent |
| $\kappa$ | Polytropic constant; $\kappa=g/2$ for the cubic case |
| $g$ | Cubic coupling |
| $\ell$ | Width of the Gaussian example |
| $V_{\mathrm{ext}}$ | External potential |

## Further Reading

- Erwin Madelung, "Quantentheorie in hydrodynamischer Form," *Zeitschrift für Physik* 40 (1926) 322–326, for the forward map.
- Diederik J. Korteweg, "Sur la forme que prennent les équations du mouvement des fluides si l'on tient compte des forces capillaires causées par des variations de densité considérables mais continues," *Archives Néerlandaises des Sciences Exactes et Naturelles* 6 (1901) 1–24 — the second-gradient stress that the image carries.
- Clifford Truesdell and Richard Toupin, "The Classical Field Theories," in *Handbuch der Physik* III/1, Springer, 1960, ch. D — the Korteweg fluid and the diffuse interface.
- Vladimir E. Zakharov, "Stability of periodic waves of finite amplitude on the surface of a deep fluid," *Journal of Applied Mechanics and Technical Physics* 9 (1968) 190–194, for the nonlinear Schrödinger equation as the envelope equation of a water wave.
- G. B. Whitham, *Linear and Nonlinear Waves*, Wiley, 1974, ch. 16–17 — the averaged-Lagrangian route from a dispersive medium to the nonlinear Schrödinger equation, and the fluid reading of its modulus and phase.
- The companion articles: [The Euler and Continuity Equations in Biquaternionic Form](the-euler-and-continuity-equations-in-biquaternionic-form.html), [The Vorticity Form and the Irrotational Condition](the-vorticity-form-and-the-irrotational-condition.html), [Viscosity and the Rayleigh Dissipation Function](viscosity-and-the-rayleigh-dissipation-function.html), [The Equation of State and the Barotropic Condition](the-equation-of-state-and-the-barotropic-condition.html), [The Fluid–Wave Correspondence: Which Constant Each Field Carries](the-fluid-wave-correspondence-which-constant-each-field-carries.html), [Superfluids and BECs: The Gross–Pitaevskii Equation as the Nonlinear Reverse Map](superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.html).
