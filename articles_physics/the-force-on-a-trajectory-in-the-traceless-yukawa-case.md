# __The Force on a Trajectory in the Traceless-Yukawa Case__

----> <a href="../articles_physics_simplified/the-force-on-a-trajectory-in-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The parent's force law is the pair of Wong-type equations that the guidance equation produces when it is differentiated. What happens to them when the Yukawa block loses a row?

**The answer.**

$$
\boxed{\;\text{both Wong terms survive unchanged, because the connection sector is unchanged; the one difference is the mass matrix the trajectory carries, }y\Xi_{0}\text{ instead of }y\Xi,\text{ and the trace direction exerts no Yukawa force.}\;}
$$

**Why so little moves.** The force has two sources: the connection's field strength and the transport of the pair's charge. Neither is built from a Yukawa coefficient. $g_{4}\neq0$, so the curvature is the parent's and the precession is the parent's. The Yukawa enters only through the inertia the trajectory carries — the mass matrix — and that is where the case's one difference lives.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$, on a trajectory of the guidance equation. The guidance equation itself is the parent's and is not re-derived here.

**Position.** The force stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*. A connector: it states the section's content in the case's terms and defers the derivation to the parent.

## The Parent's Two Terms

**The force.** For a trajectory with velocity $v_{\imath}$ and pair charge $q_{a}$,

$$
m\frac{dv_{\imath}}{d\tau}=g\sum_{a}\sum_{\jmath}\varepsilon_{\jmath}F_{a,\imath\jmath}q_{a}v_{\jmath},
$$

the Lorentz force with the pair label as the charge.

**The precession.**

$$
\frac{dq_{a}}{d\tau}=-g\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath}v_{\imath}A_{b,\imath}q_{c},
$$

the transport of the charge in the adjoint, with the eighty structure constants.

**What each is built from.** The first is the field strength and the velocity. The second is the connection and the structure constants. Neither contains $y$ or $y'$. The case keeps $g_{4}$, the curvature, the connection and the brackets, so both terms stand term for term.

**The inertia.** In the parent the trajectory's inertia is its mass matrix, which above $M_{\mathrm{VR}}$ is built from the Yukawa block. That is the only place a Yukawa coefficient can enter the force law, and it is the case's one change.

## The Case's Inertia

**The substitution.** The parent's inertia is $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$. The case's is

$$
\mathbb M(\Xi)=y\,\Xi_{0}=y\Bigl(\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1\Bigr).
$$

**On the reference direction.** $\mathbb M=yvD$, with eigenvalues $-3yv$ and $+yv$ three times, and $\operatorname{tr}\mathbb M=0$.

**What tracelessness does to the force.** The force term is linear in the inertia, so the case's force is the parent's force with the trace part of the inertia removed. On the trace direction the removed part is the whole of the Yukawa contribution, and on the traceless directions it is nothing.

**What it does not do.** It does not change the charge's transport. The precession equation contains no mass, so a traceless inertia does not touch it.

## The Trace Direction Exerts No Yukawa Force

**The statement.** A trajectory whose scalar background moves along $\mathbb 1$ feels no Yukawa force, at any value of $y$.

**The reason, in two steps.** First, the inertia is $\mathbb M=y\Xi_{0}$, and $\Xi_{0}$ is unchanged by $\Xi\to\Xi+c\mathbb 1$; so the inertia does not depend on the trace coordinate. Second, a force is the derivative of the inertia with respect to the coordinate; a quantity that does not depend on $c$ has zero derivative.

**What the trace direction still does.** It exerts a force through the potential and through the connection's coupling to the scalar. The scalar current $J_{\Xi}$ contains the trace direction's gradient, because the covariant derivative acts on the whole matrix. So the trace direction is not force-free in general; it is *Yukawa*-force-free. The distinction matters: the case is not the force-free case and does not become it on the trace line.

**The contrast with the parent.** In the parent the trace direction carries the coefficient $y'$, so a trajectory moving along $\mathbb 1$ feels a Yukawa force through $y'(\operatorname{tr}\Xi)$. The case deletes exactly that. The force law is therefore the cleanest place to see what the deletion means physically: one direction of the scalar's field space stops pulling on fermions.

## Where the Two Terms Come From

**The guidance equation is a decomposition, and differentiating it along the flow produces the pair.** The chart writes $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$, and the off-diagonal identity is $\Omega_{\imath,kl}=[U_{\mathrm{frm}}^{\dagger}D_{\imath}\Xi\,U_{\mathrm{frm}}]_{kl}/(\rho_{l}-\rho_{k})$. A trajectory is an integral curve of the eigenframe's velocity; differentiating the identity along it, and using the matrix identity's diagonal part, gives the two structures.

**The first structure is the field strength.** The commutator $[D_{\imath},D_{\jmath}]$ applied to the eigenframe produces $F_{a,\imath\jmath}$ contracted with the pair label, and multiplied by the velocity. This is the Lorentz term, and its coefficient is $g_{4}$ because the commutator is.

**The second structure is the transport of the label.** The eigenframe's parallel transport produces the term with $\partial_{\imath}A_{b,\imath}$ and $f_{abc}$, and it is the statement that the pair's label is carried along the trajectory rather than held fixed. This is the Wong term.

**What the derivation does not use.** Neither step uses a Yukawa coefficient. The first uses the curvature, the second the connection, and both are gauge-sector objects. That is why the deletion cannot move either: it removes a row from the matter sector and the force law's two structures are not in the matter sector.

## The Conserved Charges

**The Casimir is conserved; the label is not.** Contracting the precession equation with $q_{a}$,

$$
\frac{d}{d\tau}\bigl(q_{a}q_{a}\bigr)=2q_{a}\dot q_{a}=-2g\,f_{abc}\,v_{\imath}A_{b,\imath}\,q_{c}q_{a}=0,
$$

because $f_{abc}$ is antisymmetric in $a\leftrightarrow c$ while $q_{a}q_{c}$ is symmetric. So the pair's quadratic Casimir is a constant of the motion, and the label rotates on the sphere it defines.

**Why the rotation is not nothing.** In the force-free sibling the structure constants vanish, so the right-hand side is zero and the label is *frozen*: a trajectory there carries a fixed fifteen-vector. In the case the label precesses, and its precession is the case's sharpest dynamical difference from its sibling — more sharply than the force term, because the force term is zero only in one of the two cases.

**What is not conserved.** There is no conserved label vector, and no conserved projection onto a fixed generator, because the algebra is non-abelian. A reader who expects fifteen conserved charges should see that the parent conserves one Casimir and not fifteen components.

**The inertia's invariants.** $\mathbb M$ contributes $\operatorname{tr}\mathbb M^{2}=y^{2}\operatorname{tr}\Xi_{0}^{2}$, which is a function of the scalar's background and not of the trajectory. On $D$ it is $12y^{2}v^{2}$ — one heavy line's square plus three light ones' — and it is conserved along a trajectory only insofar as the background is.

## The Mass Shell

**The trajectory carries a matrix, not a number.** Its on-shell condition is $k^{2}+\mathbb M^{2}=0$ in the matrix sense, so it is four conditions, one per eigenvalue: $k^{2}+9y^{2}v^{2}=0$ for the heavy line and $k^{2}+y^{2}v^{2}=0$ for the light three on $D$.

**The velocity is flavour-blind.** The normalization $v_{\imath}v_{\imath}=-1$ is a statement about the trajectory's parameter and not about its flavour, because $\mathbb M$ acts on the quartet index and $v_{\imath}$ on spacetime. So the four lines share a velocity and differ in their dispersion — which is why one trajectory can be said to carry four masses.

**What the tracelessness does *not* do to the shell.** It does not make a flavour-identity state massless. The vanishing of $\operatorname{tr}\mathbb M$ is a statement about the four *masses*; the sum of their *squares* is $\operatorname{tr}\mathbb M^{2}=12y^{2}v^{2}$ on $D$ and is not zero. A state prepared in the identity flavour direction is a superposition of four mass eigenstates, not an eigenstate of the shell, and it disperses at a rate set by $\operatorname{tr}\mathbb M^{2}$. The temptation to read $\operatorname{tr}\mathbb M=0$ as lightlike propagation is the same temptation the solutions article warns against, one derivative further on.

## The Trace Line, Worked

**Take $\Xi(t)=t(x)\mathbb 1$ and a trajectory crossing it.** Then $\Xi_{0}=0$, so $\mathbb M=0$: the fermions are massless everywhere on the line and the Yukawa force is zero at every point of it. That is the extreme case of the invariance.

**The force that remains.** The scalar current $J_{\Xi,a,\imath}$ contains $\operatorname{tr}\bigl(\Xi[t_{b},\partial_{\imath}\Xi]\bigr)$, and on $\Xi=t\mathbb 1$ the commutator vanishes, so $J_{\Xi}=0$ on the line. The connection is therefore unsourced *by the scalar* there — but it is still sourced by the fermion current $J_{\xi}$, which does not vanish.

**The potential's force.** The trajectory still feels the potential, because the potential depends on $t$ through $\mu_{\Xi}+4\mu_{s}$ and the quartics. So the trace line is: no Yukawa force, no scalar current, and a nonzero potential gradient. Three statements that a careless reading would collapse into "nothing happens on the trace line".

**Why this matters.** It is the cleanest demonstration that the case is not the force-free case restricted to a line. The force-free case has no force term at all; the case has one, and it vanishes on the trace line for a matter-sector reason and not a gauge-sector one.

## The Spin, If It Is Carried

**The spin's transport is the curvature's.** A trajectory that carries spin obeys a BMT-type equation whose rotation is generated by $F_{a,\imath\jmath}$ contracted with the spin and the velocity, plus a term proportional to the mass matrix that multiplies the anomalous-moment combination. Neither term contains $y'$.

**What the case changes.** The mass-dependent term carries $\mathbb M=y\Xi_{0}$ instead of the parent's insertion, so the spin's mass-weighted precession loses its trace part. On the trace line the mass term vanishes entirely and the spin transports as a massless particle's.

**What it does not change.** The curvature term, which is the dominant one at high energy, is the parent's. A reader interested in the spin's behaviour in a gauge background reads the parent's equation with the substitution, exactly as for the amplitudes.

## What the Article Does Not Do

**It does not re-derive the guidance equation.** That is the parent's, and it is an identity of the eigenvalue chart, not an equation of motion for a test particle.

**It does not claim the fluid is a test particle.** The primordial fluid is the background; the trajectory is a trajectory of its guidance equation. The article states which of Wong's structures the case's balance contains and where it stops, and the parent's answer to that question is not changed by the deletion.

**It does not add a term.** There is no new force from the deletion, because a deletion removes a term and adds none.

## Checks

1. The force term is built from $F_{a,\imath\jmath}$ and $v_{\jmath}$, and neither depends on a Yukawa coefficient, so it is unchanged.
2. The precession term is built from $f_{abc}$, $A_{b,\imath}$ and $q_{c}$, and none of them depends on a Yukawa coefficient.
3. The inertia is $\mathbb M=y\Xi_{0}$, which differs from the parent's by the trace part alone.
4. $\operatorname{tr}\mathbb M=0$, so the four lines' inertias sum to zero at every trace.
5. $\mathbb M$ is invariant under $\Xi\to\Xi+c\mathbb 1$, so the trace coordinate exerts no Yukawa force.
6. The trace direction still exerts a force through the potential and through $J_{\Xi}$; it is Yukawa-force-free, not force-free.
7. The case is not the force-free case: $g_{4}\neq0$ keeps both Wong terms.
8. No term is added by the deletion.

## Summary

The case's force law is the parent's two Wong-type equations, unchanged, with the inertia $y\Xi_{0}$ in place of $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$. The force term and the precession term are built from the connection sector alone, which the deletion does not touch. The one consequence of the change is that the trace direction exerts no Yukawa force: the inertia does not depend on the trace coordinate, so its derivative along that coordinate is zero. The trace direction is still sourced by the potential and still couples to the connection, so the case is Yukawa-force-free on the trace line and not force-free.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $F_{a,\imath\jmath}$ | the field strength of the fifteen connections |
| $q_{a}$ | the pair charge in the adjoint |
| $f_{abc}$ | the eighty nonzero structure constants |
| $\mathbb M$ | $y\Xi_{0}$, the inertia the trajectory carries |
| $y'$ | the deleted coefficient of the trace-Yukawa row |

## Further Reading

- [The Traceless Yukawa: The Mass Matrix, the Factor Three and the Trace That Does Not Enter](the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter.html). The inertia's eigenvalues.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.
