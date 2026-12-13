# __The Vorticity Form and the Irrotational Condition (simplified)__

----> <a href="../articles_physics/the-vorticity-form-and-the-irrotational-condition.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Irrotationality is not an assumption about fluid behaviour but the statement that the three velocity components are one datum — the vanishing of the curl is exactly the existence of a potential $\digamma_{\mathrm{vel}}$ with $\vec v=\vec\nabla_\Phi\digamma_{\mathrm{vel}}$ on a simply connected domain — and a rotational flow is the generic case whose two excess components are dynamically active, conserved and amplified, which a two-data description has nowhere to put.

**Symbols:** $\vec v$ three-velocity, $\vec\nabla_\Phi$ the material spatial gradient, $\vec\omega_{\mathrm{vrt}}=\vec\nabla_\Phi\times\vec v$ the Galilean vorticity (curl); $u_{\imath}$ the components of the normalised four-velocity, $\omega_{\imath\jmath}=\partial_{\imath} u_{\jmath}-\partial_{\jmath} u_{\imath}$ the relativistic vorticity two-form; $\gamma=\cosh\theta_{\mathrm{rap}}$ the Lorentz factor, $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $\digamma_{\mathrm{vel}}$ the velocity potential, $S$ a scalar potential; $\vec A$ a vector potential; $\Gamma_{\mathrm{cir}}$ the circulation, $\Delta_\Phi\digamma_{\mathrm{vel}}$ the potential's period; $\rho_{\mathrm{mass}}$ mass density, $U$ free-stream speed; $H$ half the plate separation, $\omega_{\mathrm{vrt},z}$ the vorticity component along $z$, $t'$ time; $\xi_{\mathrm{pot},\mathrm{clb}},\alpha_{\mathrm{clb}},\beta_{\mathrm{clb}}$ the Clebsch potentials.

## The Load-Bearing Ideas

### 1. Two forms of vorticity, and their curl difference

The relativistic vorticity is the two-form $\omega_{\imath\jmath}=\partial_{\imath} u_{\jmath}-\partial_{\jmath} u_{\imath}$, the exterior derivative of the four-velocity one-form; the Galilean vorticity is the three-vector $\vec\omega_{\mathrm{vrt}}=\vec\nabla_\Phi\times\vec v$. The two-form is the closure condition and the three-vector its three-dimensional shadow; the two-form is built on four components of the four-velocity, the three-vector on three. The two curls differ by the gradient of the Lorentz factor: $\vec\nabla_\Phi\times(\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})=\gamma\,\vec\nabla_\Phi\times\vec v+\vec\nabla_\Phi\gamma\times\vec v$, exact by the product rule for every differentiable pair $(\gamma,\vec v)$. So a flow irrotational in one reading need not be in the other: the two agree only where $\vec\nabla_\Phi\gamma$ is parallel to $\vec v$, and a flow accelerated from rest has it transverse in general. The classical fluid's vorticity is the Galilean one, at a cost: its Euler equation is written on $\vec v$, not $\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, so a reader taking the 2-form will call irrotational what the fluid calls rotational, and the difference is the real term $\vec\nabla_\Phi\gamma\times\vec v$, not a convention.

### 2. The gradient condition, and the count it encodes

Vanishing curl is exactly the existence of a potential on a simply connected domain: if $\vec\omega_{\mathrm{vrt}}=0$ on a domain contractible to a point, some scalar $\digamma_{\mathrm{vel}}$ has $\vec v=\vec\nabla_\Phi\digamma_{\mathrm{vel}}$, unique up to an additive constant and carrying the dimension of velocity times length. A curl-free velocity is fixed by one scalar; a rotational one needs the scalar and two more functions, exactly the Helmholtz split $\vec v=\vec\nabla_\Phi\digamma_{\mathrm{vel}}+\vec\nabla_\Phi\times\vec A$ with $\vec A$ a vector potential defined up to a gradient. In three dimensions the curl has three components but only two independent, since $\vec\nabla_\Phi\cdot(\vec\nabla_\Phi\times\vec A)=0$; those two are the data the potential cannot carry. So the obstruction is a count, not a dynamical statement: a rotational flow is not forbidden, unstable or unphysical, it carries two numbers per point that a two-data description has nowhere to put.

### 3. The domain and the winding

On a domain with a hole — an annulus around an obstacle — the curl vanishes and the potential exists locally but is not single-valued: a loop around the hole returns it to itself plus a constant, $\Gamma_{\mathrm{cir}}=\oint\vec v\cdot\mathrm{d}\vec r=\oint\nabla\digamma_{\mathrm{vel}}\cdot\mathrm{d}\vec r=\Delta_\Phi\digamma_{\mathrm{vel}}$. The circulation is the period of the potential and is not fixed by the local equations: in a classical fluid it is free — potential flow around a cylinder has arbitrary circulation and lift $\rho_{\mathrm{mass}}U\Gamma_{\mathrm{cir}}$ with $U$ the free-stream speed, and nothing in the fluid equations fixes $\Gamma_{\mathrm{cir}}$. A period fixed rather than free requires a potential that is an angle, defined modulo a full turn, so that a loop returning it plus a whole number of turns fixes the circulation at a discrete set — a different count.

### 4. What a rotational flow is

A rotational flow is the generic case with dynamically active vorticity: plane Poiseuille flow between plates at $y=\pm H$ has $\vec v=U(1-y^{2}/H^{2})\vec e_x$ and $\vec\omega_{\mathrm{vrt}}=\frac{2Uy}{H^{2}}\vec e_z$, vanishing only on the centreline; a vortex sheet concentrates vorticity on a surface, and the Kelvin–Helmholtz instability is the statement that the sheet rolls up. The two discarded components are not a bookkeeping excess: a fluid that has them evolves them — in two dimensions $\partial_{t'}\omega_{\mathrm{vrt},z}+\vec v\cdot\nabla\omega_{\mathrm{vrt},z}=0$ for an inviscid barotropic flow, so vorticity is carried by the flow, and in three dimensions the stretching term $\vec\omega_{\mathrm{vrt}}\cdot\nabla\vec v$ amplifies it. Neither term has a counterpart in a scalar field's equation. The sharp form: it is not that a rotational flow is complicated, but that it conserves and amplifies a quantity a two-data description does not contain, so a description that discarded it would have to explain where it went.

### 5. The count in two lines

Irrotationality removes two data and the barotropic condition removes one: a general fluid has five continuous data at a point, a barotropic one four, a barotropic irrotational one two — the density and the potential — and the two removed here are exactly the pair a two-data description cannot hold. The reduction is exact when the two excess components are gone and fails when they are present. A rotational velocity has the Clebsch representation $\vec\nabla_\Phi\xi_{\mathrm{pot},\mathrm{clb}}+\alpha_{\mathrm{clb}}\vec\nabla_\Phi\beta_{\mathrm{clb}}$, with vorticity the wedge of the two gradients — a representation, and a representation is not a target.

## What the Article Does Not Claim

It does not claim irrotational flows are the only flows a fluid can have: a rotational flow is the generic case, carries its own conserved quantity, and nothing here forbids it. It does not claim the two vorticity readings coincide: they differ by $\vec\nabla_\Phi\gamma\times\vec v$, a real term. It does not claim the circulation is fixed in a classical fluid: it is free, and lift depends on it. It does not claim the two excess components are an idle bookkeeping excess: they are conserved and amplified. It does not claim the two excess components are the only possible obstruction: the count says they are excess; that the excess is *the* obstruction is the programme's step, tested by later articles. It does not claim a curl-free flow needs more than one scalar.

## Five-Sentence Summary

1. Vorticity is a two-form on the four-velocity in the relativistic reading and a three-vector curl in the Galilean one, and the two differ by the gradient of the Lorentz factor.
2. Vanishing Galilean curl is exactly the existence of a potential on a simply connected domain, so irrotationality reduces three velocity components to one datum.
3. On a domain with a hole the potential is multivalued, its period is the circulation, and in a classical fluid that period is free.
4. A rotational flow is generic: its vorticity is carried by the flow in two dimensions and amplified by stretching in three.
5. Irrotationality removes two data and the barotropic condition one, leaving the density and the potential — the exact pair a two-data description can hold.

## One-Sentence Version

Irrotationality is the collapse of three velocity components into one potential, exact on a simply connected domain, while the two components a rotational flow carries are conserved and amplified data that a two-data description cannot hold — which is the obstruction, a count rather than a dynamical prohibition.

## What This Simplification Omits

- The component expansion of the curl identity; the annulus and cylinder discussion in full; the vortex-sheet and Kelvin–Helmholtz detail; the Clebsch discussion beyond one line; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the two vorticity forms and their difference; the gradient condition and Helmholtz count; the domain and circulation; Poiseuille vorticity and the vorticity equations; the count and the Clebsch representation; every non-claim.
