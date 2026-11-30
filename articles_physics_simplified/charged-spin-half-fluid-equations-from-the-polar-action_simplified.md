# __The Charged Spin-Half Fluid from the Polar Action: Charge Reaches the Velocity and Not the Spin (simplified)__

----> <a href="../articles_physics/charged-spin-half-fluid-equations-from-the-polar-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Varying the charged spin-half fluid's polar action shows that the connection is central and therefore joins exactly two of the four brackets of the fluid's word — the phase's temporal slot and the boost's spatial slot — so charge reaches the velocity and the continuity current but cannot reach the spin, whose rotor bracket is a real vector that a central addition can never enter.

**Symbols:** $\mathbb B=\mathbb C\otimes_\mathbb R\mathbb H$ with $e_t=1$ and $\vec e_\imath^{2}=-e_t$, $i$ central with $i^{2}=-1$; the fluid word $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde u_{\mathrm r}\tilde U_{\Psi,\mathrm b}$ with $\varrho>0$ the scale, $\theta_{\mathrm{pha}}\in(-\pi/2,\pi/2]$ the phase, $\tilde u_{\mathrm r}$ the rotor (axis angle $\theta_{\mathrm{axr}}\in[0,2\pi]$ and axis $\vec u_{\mathrm r}$) and $\tilde U_{\Psi,\mathrm b}$ the boost (rapidity $\theta_{\mathrm{rpd}}\ge0$)); $\tilde A_\Phi=ia_t^{\prime}e_t+\vec A$ the connection with real components, $ϙ$ the coupling, $q=-ϙ$, $\mathcal A_{\mathrm{gco},\imath}=\mathcal A_\imath+\frac{2\pi iϙ}{h}A_\imath$; $S$ the action, $\rho_{\mathrm{num}}$ the frame density, $V$ the potential's scalar part, $h$ the action quantum, $c$ the speed of light; $\vec v$ the mechanical velocity, $\pi_\imath$ the momentum, $\varepsilon_\imath=(1,-1,-1,-1)$; $r_t^{\prime}$ the frame time.

## The Load-Bearing Ideas

### 1. The type table is the instrument

The word has four brackets — scale (real scalar), phase (central imaginary), boost (Hermitian), rotor (real vector) — and the connection, being central, can join only the phase's and the boost's; the table is the article's spine:

| bracket | type | connection | fluid equation |
| --- | --- | --- | --- |
| scale | real scalar | none | the density, and the guidance constraint |
| phase | central imaginary | temporal | continuity |
| boost | Hermitian | spatial | the velocity, and the Lorentz force |
| rotor | real vector | none | spin transport |

In one sentence: the connection reaches the two brackets the fluid reads its current and its velocity from, and reaches neither of the two it reads its density and its spin from.

### 2. The action, and where the connection goes

The coupled action is $S=\int\mathrm d^{4}\varrho[-\frac{h}{2\pi}c\rho_{\mathrm{num}}\partial_{r_t^{\prime}}\theta_{\mathrm{pha}}-\rho_{\mathrm{num}}V]$, with $\rho_{\mathrm{num}}$ the frame density and $V$ the potential's scalar part; the kinetic term is the phase's term and nothing else, the scale, boost and rotor contributing only through the density. The connection's temporal part is central imaginary and so joins the phase's bracket; its spatial part is Hermitian and so joins the boost's. This differs from the scalar rungs, where the temporal addition is real and joins the scale and the spatial one imaginary and joins the phase: the difference is the pairing's.

### 3. Continuity is covariant, and its coefficient is not

Varying $\theta_{\mathrm{pha}}$ gives $\partial_{r_t^{\prime}}\rho_{\mathrm{num}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)=0$ with $\vec v$ the mechanical velocity. Continuity's coefficient is the proper density and the connection does not change it — the table's first line, the scale's bracket being real and central so no central addition can join it. Continuity's current is the mechanical one because the connection sits in the phase's bracket and the phase's momentum is read from the covariant derivative; and continuity is the only evolution equation carrying a density, since the companion's count is two evolutions and six constraints, the scale's and the phase's being the two.

### 4. The boost's equation is the mechanical velocity; the rotor's is charge-blind

The connection's spatial part is Hermitian, so it joins the boost's bracket, and the boost's equation is the one that reads the velocity; the guidance constraint fixes the velocity's norm, $\sum_\imath\varepsilon_\imath\pi_\imath\pi_\imath$ being fixed, and the velocity it fixes is the mechanical one. The action is first order, so this is a constraint and not an evolution: the velocity is fixed algebraically and there is no independent acceleration law to display. The rotor's bracket is a real vector and the connection is central, so the two cannot meet: $\frac{\partial V}{\partial\theta_{\mathrm{axr}}}=0$ and $\frac{\partial V}{\partial\vec u_{\mathrm r}}=0$, and the connection cannot enter the rotor's equation by any route. In the coupled companion's ordering the rotor's kinetic term is absent, so its equation carries no time derivative and is one of the six constraints; the spin current's form is unchanged by the coupling, and the spin's transport has no coupling in it, though its solution does, since $V$ depends on the connection through the boost and the rapidity. A spin whose frame is moved by the coupling is not a spin that couples: that objection conflates the equation with its solution.

### 5. The constraints, the currents, and what the route adds

Eight equations, two carrying a time derivative, six not: the six are the parameters whose velocity the action does not contain — the four frame angles that are not the rotor's, together with the two whose equations the potential fixes — and the parameterisation is exact, so the unit conditions cost nothing and no multipliers are needed. The Noether currents: a phase shift gives the charge current, which is continuity's and is the source of the connection's equation; a rotor shift gives the spin current, carrying no $ϙ$ by the table's fourth line; translation gives the stress, with the coupling entering through the mechanical momentum and the quadratic term in $A$. Charge and spin are two shifts with two charges, neither a function of the other — at the scalar rungs there is one, here two. The route adds the type table as the reason for the division of labour and the statement that the connection reaches the velocity at this rung because the velocity is a frame element and not a gradient; it adds no new equation, and it relabels "charge couples to the Lorentz force and not to the spin" from a property of Dirac matrices and bilinears to a property of types. Open: whether the six constraints are first or second class, and whether the frame's gradient terms close into a spin-transport law in the operator setting with the connection in the boost's slot only.

## Five-Sentence Summary

1. The fluid's word has four brackets of four types, and the central connection can join only the central-imaginary phase and the Hermitian boost.
2. The action's kinetic term is the phase's alone, so the connection enters the phase's temporal slot and the boost's spatial slot and nothing else.
3. Continuity is covariant with the proper density as coefficient and the mechanical velocity as current, and the boost's equation fixes the mechanical velocity as a constraint rather than an evolution.
4. The rotor's equation is charge-blind by type, so the spin current carries no $ϙ$ and its transport has no coupling in it, though its solution does.
5. The accounting is two evolutions and six constraints, the currents are the phase's charge, the rotor's spin and the translation's stress, and the route's contribution is the type table as warrant rather than any new equation.

## One-Sentence Version

Because the connection is central, varying the charged spin-half fluid's polar action puts charge into the phase's bracket and the boost's bracket — reaching the continuity current and the mechanical velocity — and leaves the rotor's real-vector bracket untouched, so charge bends the flow and not the spin, exactly and by type.

## What This Simplification Omits

- The ordering discussion between the free and coupled companions, the pairing argument for the kinetic term, the detailed honesty caveats about the first-order action, the constraint-algebra discussion, the notation table and the further-reading list.

Kept: the claim; the symbol list; the type table and its one-sentence reading; the action and the two destinations of the connection with the contrast to the scalar rungs; continuity's three statements; the boost and rotor equations with the constraint and solution caveats; and the constraint count, the three currents and the open questions.
