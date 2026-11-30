# __The Lagrangian and the Charged Schrödinger Fluid (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-charged-schrodinger-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Charging the Schrödinger fluid is one substitution inside the brackets — $\partial_{t^{\prime}}S\mapsto\partial_{t^{\prime}}S-ϙ\omicron_{\mathrm{pot}}$ and $\vec\nabla_\Phi S\mapsto\vec\nabla_\Phi S-q\vec A$ — giving $\mathcal L_{\mathrm{fl}}=-\rho_{\mathrm{num}}(\partial_{t^{\prime}}S-ϙ\omicron_{\mathrm{pot}}+\frac{\vec\pi^{2}}{2m})-\frac{hc}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}$ with $\vec\pi=\vec\nabla_\Phi S-q\vec A$; the density is invariant term by term with no boundary term, the equation's gradient is the Lorentz force, and the connection itself supplies the Clebsch structure a rotational fluid would otherwise need as two extra fields.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\varrho$ the amplitude, $\rho_{\mathrm{num}}=\varrho^{2}$ the density, $S$ the phase's action variable with $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $m$ the mass, $h$ the action quantum, $c$ the speed of light, $\nu_m=\frac{mc}{h}$ the mass wave number; $ϙ$ the coupling, equal to minus the electric charge, $q$ the charge; $\omicron_{\mathrm{pot}}$ the scalar potential, $\vec A$ the vector potential, with $A_t=i\omicron_{\mathrm{pot}}$ the temporal component; $\vec\pi=\vec\nabla_\Phi S-q\vec A$ the mechanical momentum, $\vec v=\frac{\vec\pi}{m}$ the mechanical velocity; $\mathcal E=\frac{\vec\pi^{2}}{2m}+Q$ the fluid's energy, $Q$ the quantum potential; $\vec E,\vec B$ the electric and magnetic fields; $\Gamma$ the gauge function; $\xi_{\mathrm{pot},\mathrm{clb}},\alpha_{\mathrm{clb}},\beta_{\mathrm{clb}}$ the Clebsch potential and pair; $\frac{\mathrm D}{\mathrm Dt}$ the material derivative; $q\rho_{\mathrm{num}}$ and $q\rho_{\mathrm{num}}\vec v$ the charge density and current.

## The Load-Bearing Ideas

### 1. The substitution and the one term it cannot reach

The connection can go to two places, the time slot and the space slot, and it goes to both: the first bracket is one object, $\partial_{t^{\prime}}S-ϙ\omicron_{\mathrm{pot}}$ being the time slot of the phase's covariant derivative (the corpus names it $\mathcal E=-\frac{h}{2\pi}\partial_{t^{\prime}}\theta_{\mathrm{pha}}+ϙ\omicron_{\mathrm{pot}}$, the kinetic energy), and the second is $\frac{\vec\pi^{2}}{2m}$. The gradient energy $-\frac{hc}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}$ is unchanged, and the reason is algebraic: it carries the amplitude and its derivatives and no phase, so no substitution can reach it. The action has no external potential and needs none, the potentials being the coupling's own.

### 2. Three variations, of which two exist

The phase gives continuity $\partial_{t^{\prime}}\rho_{\mathrm{num}}+\sum_j\partial_j(\rho_{\mathrm{num}}v_j)=0$ with $\vec v=\frac{\vec\pi}{m}$: the free equation with $\vec v$ replaced, and not a new equation; the charge current is $ϙ\vec j$ and its conservation is that equation multiplied by $ϙ$. The amplitude gives the energy equation $\partial_{t^{\prime}}S-ϙ\omicron_{\mathrm{pot}}+\frac{\vec\pi^{2}}{2m}+Q=0$, i.e. $\mathcal E=\frac{\vec\pi^{2}}{2m}+Q$. Its gradient is the acceleration law, computed in three lines: $\partial_{t^{\prime}}\vec\pi+ϙ\vec E+\frac{1}{m}\sum_j\pi_j\nabla\pi_j+\vec\nabla_\Phi Q=0$ using $\vec\nabla_\Phi(\partial_{t^{\prime}}S)=\partial_{t^{\prime}}\vec\pi-ϙ\partial_{t^{\prime}}\vec A$ and $ϙ\vec\nabla_\Phi\omicron_{\mathrm{pot}}+ϙ\partial_{t^{\prime}}\vec A=-ϙ\vec E$, hence $\frac{\mathrm D\vec\pi}{\mathrm Dt}=-ϙ(\vec E+\vec v\times\vec B)-\vec\nabla_\Phi Q$ — the block's display and, with $q=-ϙ$, the standard force on a charge $q$; the action fixes the sign in one place. The third variation is absent because there is no third field: the velocity is $\vec\pi/m$, a function of the phase and the potential, and promoting it to a field would add a multiplier equal to its conjugate momentum, which vanishes.

### 3. Local invariance is exact term by term

Under $S\mapsto S+ϙ\Gamma$ and $\omicron_{\mathrm{pot}}\mapsto\omicron_{\mathrm{pot}}+\partial_{t^{\prime}}\Gamma$ the combination $\partial_{t^{\prime}}S-ϙ\omicron_{\mathrm{pot}}$ is fixed by cancellation, and under $\vec A\mapsto\vec A-\vec\nabla_\Phi\Gamma$ the combination $\vec\nabla_\Phi S-q\vec A$ is fixed by the same cancellation; the amplitude and the gradient energy do not move. The invariance is stronger than the free article's and of a different kind: the free action is invariant under a constant shift of the phase, a global symmetry with a Noether current, while here the density is invariant and not merely invariant up to a divergence, so no boundary term appears. The canonical energy is representative-dependent, while the fluid's energy $\mathcal E$ is not.

### 4. The coupling supplies the Clebsch structure

A rotational fluid of rank-two vorticity needs a second representation of its velocity, the Clebsch form $\vec v=\vec\nabla_\Phi\xi_{\mathrm{pot},\mathrm{clb}}+\alpha_{\mathrm{clb}}\vec\nabla_\Phi\beta_{\mathrm{clb}}$ with the pair carrying the curl; here $\vec v=\frac{\vec\nabla_\Phi S}{m}+\frac{ϙ}{m}\vec A$ is of that shape after a transcription, with $\xi_{\mathrm{pot},\mathrm{clb}}=S/m$ and the whole second term the pair's, because $\vec A$ is one vector where the Clebsch pair has two fields. The rank follows and it is the block's: $\vec\nabla_\Phi\times\vec v=ϙ\vec B/m$, so the vorticity two-form has no time-space part and its rank is two. What the action adds to the block's statement is the reason the pair costs nothing: in a classical rotational fluid the Clebsch pair are two extra fields with their own equations, whereas here the connection is given.

### 5. The charge the coupling creates

The free Schrödinger fluid is neutral; with the connection present the phase rotation is local and compensated, so the current the connection couples to is the charge current $\rho_{\mathrm{chg}}=q\rho_{\mathrm{num}}$, $\vec j_{\mathrm{chg}}=q\rho_{\mathrm{num}}\vec v$ with $\vec v=\frac{\vec\nabla_\Phi S-q\vec A}{m}$ — the mechanical velocity, and that is the whole of the coupling's effect on the current. The stress is the free one, because the quantum potential depends on $\varrho$ alone and the coupling does not touch $\varrho$. The sign of the charge is the sign of $q$ and the density remains positive; the two are independent, so a negative charge with a positive density is a negative temporal component. Not claimed: no new equation, the two Euler–Lagrange equations being the block's and the acceleration law the second's gradient; and no new current, the charge current being the phase current multiplied by $q$. Left open: the pair's rank in the operator setting, where the amplitude's and the potential's gradients both carry spatial dependence, and whether the gradient energy's variation produces a boundary term at a nodal surface that requires a condition there.

## Five-Sentence Summary

1. The charged fluid Lagrangian is the free one with the phase's time and space derivatives replaced by their covariant combinations, the gradient energy untouched.
2. The phase's variation gives continuity with the mechanical velocity and the amplitude's gives $\mathcal E=\frac{\vec\pi^{2}}{2m}+Q$, whose gradient is the Lorentz force plus the quantum force.
3. Local invariance is exact term by term, with no boundary term, and the fluid's energy, unlike the canonical one, is representative-independent.
4. The connection is the second Clebsch potential, so the vorticity's rank is two and the structure a rotational fluid needs costs no extra fields.
5. The charge current is $q\rho_{\mathrm{num}}$ and $q\rho_{\mathrm{num}}\vec v$, and the quantum potential, depending only on $\varrho$, is untouched by the coupling.

## One-Sentence Version

The charged Schrödinger fluid is the free fluid with its phase's four-derivative made covariant, which fixes the Lorentz force's sign, leaves the quantum potential alone, and supplies the Clebsch potential a rotational fluid would otherwise have to postulate.

## What This Simplification Omits

- The fluid-reading comparisons (two velocities and their slip, the density fluctuation as pressure), the open questions, the notation table and the further-reading list.

Kept: the claim; the symbol list; the substitution with the untouched gradient energy; the three variations with the force law and its sign; the term-by-term invariance; the Clebsch structure and vorticity rank; and the charge current with the not-claimed list.
