# __The Fluid Equations of the Traceless-Yukawa Case__

----> <a href="../articles_physics_simplified/the-fluid-equations-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The parent's fluid equations are fifteen vorticity equations and four density equations, with continuity an identity because the phase is quotiented. Which of them does the Yukawa deletion touch?

**The answer.**

$$
\boxed{\;\text{none of them: the fluid equations are the parent's, and the trace direction is fermion-blind, so no fluid variable built from the fermion bilinear sees it.}\;}
$$

**The two halves.** The scalar's fluid equations are the eigenvalue chart's: four densities $\rho_{k}$ and twelve frame parameters, with the fifteen vorticities $\Omega_{\imath,kl}$ given by the off-diagonal guidance equation. They contain no Yukawa coefficient at all — the chart is a decomposition of $\Xi$, and $y$ is not in $\Xi$. The fermionic moments are the Dirac bilinears: density, current and spin. Those contain $y$, through the mass matrix, and there the case's substitution lives.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$. The fluid equations and the guidance equation are the parent's.

**Position.** The fluid stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*. A connector: it states which moments the deletion leaves untouched.

## The Scalar's Fluid

**The chart.** $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ with $P=\operatorname{diag}(\rho_{1},\dots,\rho_{4})$ and a frame of twelve physical parameters. The chart is the polar decomposition of a Hermitian matrix, and it is the parent's.

**The four densities.** The eigenvalues $\rho_{k}$ obey the gradient equations that the diagonal part of the matrix identity supplies. They depend on the potential's derivatives, hence on $\mu_{\Xi}$, $\mu_{s}$ and the four quartics, and not on $y$.

**The fifteen vorticities.** The off-diagonal part of the chart's identity is the guidance equation,

$$
\Omega_{\imath,kl}=\frac{\bigl[U_{\mathrm{frm}}^{\dagger}D_{\imath}\Xi\,U_{\mathrm{frm}}\bigr]_{kl}}{\rho_{l}-\rho_{k}},
\qquad k\neq l,
$$

and it is a decomposition of the covariant derivative. No Yukawa coefficient enters it, because $\Xi$ does not know about $y$.

**Continuity.** It is an identity at this rung, not an equation: the phase is quotiented by $\mathrm{U}(1)^{4}$, so there is no phase coordinate whose variation could give a continuity equation. The case inherits this. A reader looking for a continuity equation of the scalar's fluid will not find one, and the reason is the chart's, not the case's.

**The trace direction inside the chart.** The four densities include the trace combination; on the reference direction they are $\rho_{k}=t+vD_{k}$, so one of the four carries the trace. The chart does not separate the trace, and the case does not force it to: the scalar's fluid is the parent's, with all four densities.

## The Fermionic Moments

**The zeroth moment.** $\xi^{\dagger}\xi$ is the fermion density. It is built from the kinetic row's normalization and contains no $y$.

**The first moment.** $i\bar\xi\,\vec e_{\imath}\,\xi\,\vec e_{\mathrm{spt}(\imath)}$ is the current. The Dirac equation with the mass insertion $y\Xi_{0}$ gives it a mass correction, and the correction is the case's substitution: $\Xi_{0}$ where the parent has $\Xi$.

**The bilinear that sees the trace.** In the parent, $\bar\xi\xi$ pairs with $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$; the trace component of the scalar couples to the scalar density. In the case, $\bar\xi\xi$ pairs with $y\Xi_{0}$, and the trace component is absent. So the *only* fluid variable that ever saw the trace is the scalar density $\bar\xi\xi$, and the case removes its trace coupling.

**What "fermion-blind" means here.** It does not mean the trace direction has no fluid. It means no fermionic moment — density, current, spin — has a term in which the trace direction appears. The trace's own fluid is the scalar's, and it is present.

## Which Moments the Deletion Leaves Untouched

**The scalar's four density equations.** Untouched: they contain the potential's coefficients and no Yukawa coefficient.

**The fifteen vorticity equations.** Untouched: the guidance equation is a decomposition, and $y$ is not in it.

**The fermion's density.** Untouched: the zeroth moment has no mass term.

**The fermion's current.** Touched in one place: the mass correction carries $\Xi_{0}$ instead of $\Xi$ and $y'(\operatorname{tr}\Xi)\mathbb 1$.

**The energy-momentum.** Touched in the same place: the fermion's contribution to the stress contains the mass matrix's invariants, and the trace part of the mass matrix is absent.

**The trace direction's source.** Touched by absence: whatever fermionic source the parent wrote for the trace direction is gone.

## The Densities, Written

**The diagonal equation is the potential's gradient in the eigenvalue frame.** With $P=\operatorname{diag}(\rho_{1\text{--}4})$ and $\Omega$ the frame's connection,

$$
\partial_{\imath}\partial_{\imath}\rho_{k}+2\sum_{l\neq k}\bigl(\rho_{k}-\rho_{l}\bigr)\,\Omega_{\imath,kl}\Omega_{\imath,lk}
=\Bigl[U_{\mathrm{frm}}^{\dagger}\frac{\partial V}{\partial\Xi^{\dagger}}U_{\mathrm{frm}}\Bigr]_{kk},
$$

with the sum over the frame's rotations. The right-hand side is the potential's gradient rotated to the eigenvalue basis, and it is a function of the four $\rho$'s through the four quartic invariants.

**Where $t$ sits in it.** On the reference direction $\rho_{k}=t+vD_{k}$, so the four densities are shifted by the same $t$ and split by $vD_{k}$. The potential's gradient in the $t$ direction is the sum of the four diagonal entries, which is $\partial V/\partial t$ — the quantity the chain article computes, with the linear term $4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}$.

**Where $y$ does not sit.** Nowhere in this equation. A Yukawa coefficient multiplies a fermion bilinear; the densities are the scalar's eigenvalues, and no fermion bilinear appears in their equation.

**The check.** Set $y=0$: the densities' equation is unchanged, because it never contained $y$. That is the case's statement in one line, and it holds for the parent too — which is why this section is a non-change and not a result.

## The Frame's Transport

**The frame rotates, and its rotation is the vorticity.** The twelve frame parameters obey $\partial_{\imath}U_{\mathrm{frm}}=\bigl(\Omega_{\imath}+A_{a,\imath}t_{a}\bigr)U_{\mathrm{frm}}$, so the frame's transport is the sum of the vorticity and the connection. The first is the chart's, the second the gauge field's.

**Which part is the case's.** The vorticity is the scalar's, and $y$ is not in it. The connection's part is the gauge sector's, and $y$ is not in that either. So the frame's transport is untouched by the deletion, for two independent reasons — the same two that make the fermion's mass matrix traceless.

**Where the trace enters after all.** Through the denominators. $\Omega_{\imath,kl}$ is odd under $k\leftrightarrow l$, with its magnitude set by the off-diagonal entries of $D_{\imath}\Xi$ divided by $\rho_{l}-\rho_{k}$. Adding $c$ to $t$ shifts every $\rho_{k}$ equally, so it does not change the differences; adding to $v$ does. So the trace coordinate is invisible to the vorticities, and the traceless amplitude is not. That is the chart's version of the projector: the differences see only the traceless part, exactly as the mass matrix does.

**Why that is worth a paragraph.** It is the same structure in a different chart: three separate constructions — the Yukawa vertex, the mass matrix's eigenvalues, and the vorticity's denominators — all depend on $\Xi$ through differences that annihilate the identity. The corpus's claim that tracelessness is a property of the *representations* rather than of one formula is what this coincidence shows.

## The Stress-Energy, Written

**The fermion's contribution.** For a Dirac field with a matrix mass,

$$
T_{\xi,\imath\jmath}=-\tfrac{1}{4}\bigl(\bar\xi iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\overset{\leftrightarrow}{D}_{\jmath}\xi+\bar\xi iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\overset{\leftrightarrow}{D}_{\imath}\xi\bigr)
-\delta_{\imath\jmath}\bigl(\bar\xi\,\mathbf{D}\xi-\bar\xi\,\mathbb M\,\xi\bigr),
$$

and its trace is

$$
T_{\xi,\imath,\imath}=-\,\bar\xi\,\mathbb M\,\xi ,
$$

up to the kinetic term's vanishing on shell. So the fermion's stress trace is the mass bilinear, and the case's mass bilinear is traceless in flavour but not zero.

**What tracelessness does to the stress's trace.** Nothing directly: $T_{\xi,\imath,\imath}$ is a spacetime trace of a flavour-traceless matrix, and the two traces are different. A reader who confuses them will expect the fermion's stress to be traceless on $D$, and it is not: $\operatorname{tr}_{\mathrm{flavour}}\mathbb M=0$ while $\bar\xi\mathbb M\xi$ is a number that need not vanish.

**What does vanish.** The *trace-direction* contribution to the stress: since $\mathbb M$ does not depend on $t$, no $t$-derivative appears in $T_{\xi,\imath\jmath}$, and the trace direction exerts no fermionic stress. That is the fluid's version of the force article's statement.

## Why the Fluid Does Not Know the Trace

**Three mechanisms, one reason.** The chart sees $\Xi$ through eigenvalue differences; the Yukawa sees it through $\Xi_{0}$; the gauge sector sees it through commutators. Each annihilates $\mathbb 1$, and the reason is the same in all three: the identity commutes with everything and is annihilated by the traceless projector, so no structure built from a commutator or a difference can detect a shift along it.

**What does detect it.** The potential, which is not built from differences but from traces of powers; and the scalar's own mass, $\mu_{\Xi}+4\mu_{s}$, which is the one place the trace's scale appears. So the fluid knows the trace in exactly one way: through the pressure the potential exerts on the four densities.

**The consequence for a reader comparing with the sibling.** In the force-free case the fluid's vorticities become passive and the charge disappears. In this case nothing becomes passive: the vorticities still stir, the connection still transports, and only the fermionic moments lose a trace coupling. The two cases are neighbours in the case tree and their fluids are not similar — one is a decoupling of everything from the connection, the other a decoupling of one direction from the fermions.

## The Equation of State From the Chart

**The chart gives the fluid's equation of state as a relation among the four densities, and the relation is the potential's.** Writing $p_{k}$ for the pressure conjugate to $\rho_{k}$, the diagonal identity splits each label's stress into its kinetic share and the potential's share,

$$
p_{k}=\tfrac12\dot\rho_{k}^{2}-V_{k}(\rho),\qquad \varepsilon_{k}=\tfrac12\dot\rho_{k}^{2}+V_{k}(\rho),
$$

with $V_{k}$ the potential's diagonal entry in the eigenvalue frame and the frame's rotational terms carried by the off-diagonal identity. The equation of state is $p_{k}=p_{k}(\rho_{k},\dot\rho_{k})$, algebraic in the density and its first derivative.

**What the relation does not contain.** The fermions. The chart is the scalar's, so the equation of state it supplies is the scalar's, and the fermionic pressure is added by the bath's construction rather than by the chart. That separation is the parent's and the case's alike.

**The one place the case's Yukawa changes the fluid's equation of state.** Through the total stress: the fermion's contribution to $T_{\imath\jmath}$ carries $\mathbb M=y\Xi_{0}$, so the fluid's total equation of state has a fermionic term the parent's has with an extra trace piece. The scalar's relation is untouched and the total relation differs by one term.

**Why the article states it this way.** Because a reader comparing the case's fluid with the sibling's will find that the sibling's *vorticities* change and the case's *equation of state* changes, and neither changes the chart. The two cases' differences are in different objects, which is the reason the two articles are not parallel in structure.

## What the Article Does Not Do

**It does not re-derive the fluid equations.** The chart, the guidance equation and the continuity identity are the parent's.

**It does not compute a moment.** The moments are named and their dependence is stated; the integrals are the parent's.

**It does not claim the fermion fluid is a separate fluid.** The corpus's multi-fluid rule is the parent's; the case's fermion is one of the components and not a new one.

## Checks

1. The chart is a decomposition of $\Xi$ and contains no $y$.
2. The four densities depend on the potential's coefficients and not on $y$.
3. The fifteen vorticities are the guidance equation's and contain no $y$.
4. Continuity is an identity because the phase is quotiented by $\mathrm{U}(1)^{4}$.
5. The fermion density $\xi^{\dagger}\xi$ contains no mass term.
6. The fermion current's mass correction carries $\Xi_{0}$.
7. $\bar\xi\xi$ is the only bilinear that ever coupled to the trace, and the case removes that coupling.
8. The trace direction still has its scalar fluid; it has no fermionic moment.

## Summary

The case's fluid equations are the parent's. The scalar's four densities and fifteen vorticities come from the eigenvalue chart, which contains no Yukawa coefficient, and continuity is an identity because the phase is quotiented. The fermionic moments contain $y$, and their one change is the substitution of $\Xi_{0}$ for $\Xi$ and the trace term. The only bilinear that ever saw the trace direction is $\bar\xi\xi$, and the case removes its trace coupling — so the trace direction keeps its scalar fluid and loses its fermionic one.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\rho_{k}$ | the four densities, the eigenvalues of $\Xi$ |
| $U_{\mathrm{frm}}$ | the frame, twelve physical parameters |
| $\Omega_{\imath,kl}$ | the fifteen vorticities |
| $\bar\xi\xi$ | the scalar density, the only trace-coupled bilinear |

## Further Reading

- [The Force on a Trajectory in the Traceless-Yukawa Case](the-force-on-a-trajectory-in-the-traceless-yukawa-case.html). The guidance equation's trajectory.
- [The Thermodynamics of the Traceless-Yukawa Case](the-thermodynamics-of-the-traceless-yukawa-case.html). The bath built on these densities.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.
