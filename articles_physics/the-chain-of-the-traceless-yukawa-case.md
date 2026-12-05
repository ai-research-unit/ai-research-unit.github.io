# __The Chain of the Traceless-Yukawa Case__

----> <a href="../articles_physics_simplified/the-chain-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The chain goes from the action to the generating functional to the connected functional to the cross section. The fermion integral produces a determinant. What does that determinant depend on in the case, and what does the dependence cost?

**The answer.**

$$
\boxed{\;\det\bigl(iD\!\!\!/\,+y\,\Xi_{0}\bigr)\text{ depends on }\Xi_{0}\text{ only, hence on fifteen components and not on the trace: the trace direction carries no fermion and the fermionic part of the functional is trace-blind.}\;}
$$

**The two statements.** First, the determinant is a function of $\Xi_{0}$ alone. It is not approximately trace-independent and it is not trace-independent after a truncation: $\Xi_{0}$ is the only place $y$ enters the quadratic form, and $\Xi_{0}$ is annihilated by the trace shift. Second, this does not factorise the whole functional. The scalar potential does depend on $t$, so the trace direction contributes a weight to every $\Xi_{0}$-configuration and not a separate integral.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$. The generating functional, the measures, the sources and the connected functional are the parent's. None is re-derived.

**Position.** The chain stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*. A carry: its statement is a decoupling of the trace direction from the fermions.

## The Functional

**The integral.** With one source per carrier,

$$
Z[J]=\int\mathcal D\Xi\,\mathcal D\xi\,\mathcal D\bar\xi\,\mathcal DA\,\mathcal Dc\,\mathcal D\bar c\;
\exp\Bigl(\frac{2\pi i}{h}\bigl(S_{y'=0}+\text{source pairings}\bigr)\Bigr).
$$

The six measures, the source roster and the Faddeev–Popov insertion are the parent's. The action is the case's ten rows.

**The fermion integral.** The eight Weyl fields enter quadratically, so the integral is a determinant:

$$
\int\mathcal D\xi\,\mathcal D\bar\xi\;\exp\Bigl(\frac{2\pi i}{h}\int\bar\xi\bigl(iD\!\!\!/\,+y\Xi_{0}\bigr)\xi\Bigr)
=\det\bigl(iD\!\!\!/\,+y\Xi_{0}\bigr).
$$

**The determinant's argument.** The operator is the parent's with the mass insertion $y\Xi_{0}$. The parent's is $iD\!\!\!/\,+y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$; the two differ by the trace term, which the case does not have.

## Why the Determinant Is Trace-Blind

**The shift.** Replace $\Xi$ by $\Xi+c\,\mathbb 1$. Then $\operatorname{tr}(\Xi+c\mathbb 1)=4c+\operatorname{tr}\Xi$, so

$$
\Xi_{0}\mapsto\bigl(\Xi+c\mathbb 1\bigr)-\tfrac14\bigl(4c+\operatorname{tr}\Xi\bigr)\mathbb 1=\Xi_{0},
$$

and the determinant is unchanged. The invariance holds for every $c$, every $y$, and every configuration of the other fields.

**The same fact in the action.** The fermion bilinear $\bar\xi\Xi_{0}\xi$ is invariant under the shift, and the fermion kinetic row contains no $\Xi$ at all. So the entire fermion sector of the action is $c$-independent, and the determinant inherits the invariance.

**The direct count.** $\Xi$ has sixteen real components; $\Xi_{0}$ has fifteen; the determinant depends on the fifteen. The one it does not see is the direction $\mathbb 1$.

**What the invariance is not.** It is not a symmetry of the theory. The scalar's kinetic term and potential are not invariant under $\Xi\to\Xi+c\mathbb 1$ — the shift is not a field redefinition, since it changes the trace and the trace is a dynamical coordinate. It is an invariance of the *fermion sector* under a shift of a coordinate the fermion sector does not use.

## What the Determinant Does Depend On

**The invariants.** For a constant insertion $M=y\Xi_{0}$, the determinant is a function of the eigenvalues, hence of the three invariants $\operatorname{tr}M^{2}$, $\operatorname{tr}M^{3}$ and $\operatorname{tr}M^{4}$ — equivalently $\operatorname{tr}\Xi_{0}^{2}$, $\operatorname{tr}\Xi_{0}^{3}$ and $\operatorname{tr}\Xi_{0}^{4}$, each multiplied by the appropriate power of $y$.

**On the reference direction.** $M=yvD$, so

$$
\operatorname{tr}M^{2}=12y^{2}v^{2},
\qquad
\operatorname{tr}M^{3}=yv^{3}\bigl(-27+3\bigr)=-24y^{3}v^{3},
\qquad
\operatorname{tr}M^{4}=84y^{4}v^{4},
\qquad
\det M=-3y^{4}v^{4}.
$$

**The determinant's factorisation.** Because $M$ is diagonal on $D$ with one entry $-3yv$ and three $+yv$, the one-loop determinant is a product:

$$
\det\bigl(i\partial\!\!\!/\,+yvD\bigr)
=\prod_{p}\bigl(p^{2}+9y^{2}v^{2}\bigr)\bigl(p^{2}+y^{2}v^{2}\bigr)^{3},
$$

one heavy factor and three light ones. The product is not one factor repeated four times, and it is not a constant: it depends on $v$ through both masses.

**A warning.** $\operatorname{tr}M=0$ does not make the determinant one, and it does not make the four masses equal. The trace is the sum of the eigenvalues; the determinant is their product; the trace's vanishing says nothing about the product.

## What Does Depend on the Trace

**The scalar potential.** With $\Xi=\Xi_{0}+t\mathbb 1$ and $\operatorname{tr}\Xi=4t$,

$$
V=\mu_{\Xi}\operatorname{tr}\Xi_{0}^{2}+16\mu_{s}t^{2}+4\mu_{\Xi}t^{2}
+\lambda_{1}\bigl(\operatorname{tr}\Xi_{0}^{4}+4t\operatorname{tr}\Xi_{0}^{3}+6t^{2}\operatorname{tr}\Xi_{0}^{2}+4t^{4}\bigr)
+\dots
$$

so the trace coordinate enters through $t^{2}$, through $t^{4}$, and — the term worth noticing — through the *linear* term $4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}$. The trace direction is therefore not a spectator: the traceless background tilts it, and the tilt vanishes only where $\operatorname{tr}\Xi_{0}^{3}=0$.

**The gauge sector does not.** The covariant derivative couples to $\Xi$ through $[t_{a},\Xi]$, and $[t_{a},\mathbb 1]=0$. So every $A\Xi\Xi$ and $AA\Xi\Xi$ vertex is trace-blind as well, for the same reason the Yukawa vertex is.

**The upshot.** Every carrier of the functional except the scalar potential is $t$-independent. The $t$-dependence is the potential's, and only the potential's.

## The Split, Stated Precisely

**The measure.** $\mathcal D\Xi=\mathcal Dt\,\mathcal D\Xi_{0}$ up to a constant Jacobian, because the change of variables is linear.

**The functional.** Therefore

$$
Z=\int\mathcal D\Xi_{0}\,\mathcal D\xi\,\mathcal D\bar\xi\,\mathcal DA\,\mathcal Dc\,\mathcal D\bar c\;
e^{\frac{2\pi i}{h}S_{\text{rest}}(\Xi_{0},\dots)}
\int\mathcal Dt\;e^{-\frac{2\pi i}{h}\int V(t,\Xi_{0})},
$$

where $S_{\text{rest}}$ contains every row but the potential's $t$-dependence. The inner integral is a weight, and it is a function of $\Xi_{0}$ through the potential's coefficients.

**What the split does and does not give.** It gives: no fermion and no gauge line carries $t$, so no diagram needs a trace-direction propagator attached to a fermion. It does not give: a product of a $t$-only factor and a $\Xi_{0}$-only factor. The potential's cross terms forbid that, and the cross terms are $\lambda_{1}$'s and $\lambda_{3}$'s.

**The honest name.** The menu calls the split one of carriers, and that is the correct name. The trace direction's factor is free of fermions; it is not free of $\Xi_{0}$.

## The Connected Functional

**The definition.** $W=-i\frac{h}{2\pi}\ln Z$, and the classical limit is the action at its stationary point. Nothing in the definition changes.

**What the case adds.** The fermion determinant's contribution to $W$ is $\operatorname{tr}\ln(iD\!\!\!/\,+y\Xi_{0})$, which is $t$-independent. So the trace direction's contribution to $W$ is the potential's alone, and the fermionic contribution is a function of $\Xi_{0}$.

**The cross section's route.** The chain ends at the cross section through the amputated Green functions. Since every fermion line carries $\Xi_{0}$, the case's amplitudes are the parent's with $\Xi_{0}$ for $\Xi$ — the statement [the applications article](the-applications-of-the-traceless-yukawa-case.html) makes at the level of processes.

## The Determinant, Evaluated

**The Gaussian is done; what is left is the logarithm.** Writing the determinant's contribution to the connected functional,

$$
\Gamma_{\mathrm{f}}=-\,i\frac{h}{2\pi}\,\operatorname{tr}\ln\bigl(iD\!\!\!/\,+y\Xi_{0}\bigr)
=-\frac{i h}{4\pi}\operatorname{tr}\ln\Bigl(\Box+\mathbb M^{2}+\tfrac{i}{2}\sigma_{\mu\nu}F_{\mu\nu}\Bigr),
$$

the squaring is exact for a constant background and the last term is the spin's coupling to the curvature. The case's insertion enters only through $\mathbb M^{2}=y^{2}\Xi_{0}^{2}$, and $\Xi_{0}^{2}$ is trace-blind for the trivial reason that $\Xi_{0}$ is.

**The divergent part.** In four dimensions the logarithm's pole is fixed by the second Seeley–DeWitt coefficient,

$$
\Gamma_{\mathrm{f}}^{\mathrm{div}}=-\frac{1}{16\pi^{2}\epsilon}\int d^{4}x\;\operatorname{tr}\Bigl(\tfrac{1}{2}\mathbb M^{4}+\tfrac{1}{12}\mathbb M^{2}F_{\mu\nu}F_{\mu\nu}+\dots\Bigr),
$$

so the fermion's contribution to the counterterms is a function of $\operatorname{tr}\mathbb M^{4}=y^{4}\operatorname{tr}\Xi_{0}^{4}$ and of $\operatorname{tr}\mathbb M^{2}=y^{2}\operatorname{tr}\Xi_{0}^{2}$ — two invariants, both traceless, and no third.

**The finite part.** On a constant background the trace is a momentum integral, $\Gamma_{\mathrm{f}}=-\frac{1}{16\pi^{2}}\sum_{i}m_{i}^{4}\bigl(\ln(m_{i}^{2}/\mu^{2})-\tfrac32\bigr)$ with $m_{i}$ the four eigenvalues, and on $D$ the sum is $81y^{4}v^{4}(\ln(9y^{2}v^{2}/\mu^{2})-\tfrac32)+3y^{4}v^{4}(\ln(y^{2}v^{2}/\mu^{2})-\tfrac32)$. The two masses appear with different logarithms and different weights, and their sum is not the logarithm of a single mass.

**What the evaluation shows.** The determinant is a function of $v$ and not of $t$, and its dependence is the four eigenvalues' — one heavy, three light, weights $1$ and $3$. A reader who wants the effective-potential coefficient reads the $84$ off the $\ln$'s $\tfrac32$: $81+3=84$, and $84\times\tfrac32=126$.

## The Variational Derivative

**The cleanest statement of trace-blindness is a derivative.** Since $\Gamma_{\mathrm{f}}$ depends on $\Xi$ only through $\Xi_{0}$,

$$
\frac{\delta\Gamma_{\mathrm{f}}}{\delta t}=0
\qquad\text{at fixed }\Xi_{0},
$$

for every background and every $y$. The trace direction's source from fermions is zero identically — not cancelling, not small.

**Where this appears in the equations.** It is the statement of the field-equation article read backwards: the scalar equation's Yukawa source is the traceless part of $\xi\bar\xi$, and the trace component of that source is zero. The functional and the equation of motion agree, as they must, and the agreement is a check on the projector's placement.

**What it does not say.** It does not say the trace direction is sourceless. The potential sources it, and the potential's source is nonzero whenever $\operatorname{tr}\Xi_{0}^{3}\neq0$ or $t\neq0$. The derivative above is the *fermionic* part of the source, and only that part vanishes.

**The second derivative.** $\delta^{2}\Gamma_{\mathrm{f}}/\delta t^{2}=0$ as well, so the fermions contribute nothing to the trace direction's mass at one loop. That is the statement the effective-theory article makes about $\mu_{s}$: no fermionic correction to the trace mass, at this order, for this reason.

## Where the Fermion Enters the Trace Sector at All

**Through the scalar, and only through the scalar.** The fermion's one-loop contribution is a function of $\Xi_{0}$, so it shifts the coefficients of the traceless invariants. A trace-direction observable can see it only if the trace direction's dynamics depends on those coefficients — and it does, through the cross terms.

**The mechanism, written.** The one-loop correction $\delta V_{\mathrm{f}}\propto\operatorname{tr}\Xi_{0}^{4}$ is a polynomial in $\Xi$ and $t$ once $\Xi_{0}=\Xi-t\mathbb1$ is substituted. Expanding,

$$
\operatorname{tr}\Xi_{0}^{4}=\operatorname{tr}\Xi^{4}-4t\operatorname{tr}\Xi^{3}+6t^{2}\operatorname{tr}\Xi^{2}-4t^{3}\operatorname{tr}\Xi+4t^{4},
$$

so the fermion loop does generate $t$-dependent terms — $t^{2}$, $t^{3}$ and $t^{4}$ — with coefficients fixed by the traceless invariants. The trace direction therefore feels the fermions *indirectly*, through the traceless background it is coupled to.

**The two statements, side by side.** $\partial\Gamma_{\mathrm{f}}/\partial t=0$ at fixed $\Xi_{0}$; but $\Gamma_{\mathrm{f}}$ written in the variables $(\Xi,t)$ has $t$-dependence. Both are true, and the difference is which variables are held fixed. A reader who reports "the fermions do not see the trace" and a reader who reports "the fermion loop shifts the trace potential" are both right about different derivatives.

**Which is the physical one.** The physical one is the derivative at fixed $\Xi_{0}$, because $\Xi_{0}$ is what the fermion couples to. The other is a rewriting of the same function in coordinates that mix the two.

## What the Article Does Not Do

**It does not re-derive the generating functional.** The six measures, the source roster and the Faddeev–Popov insertion are the parent's.

**It does not claim a symmetry.** The trace shift is an invariance of the fermion sector, not of the theory.

**It does not compute the determinant.** The invariant list and the product on $D$ are stated; the momentum integral is the parent's one-loop computation.

## Checks

1. The fermion integral is a determinant because the eight Weyl fields enter quadratically.
2. The determinant's argument is $iD\!\!\!/\,+y\Xi_{0}$; the parent's is $iD\!\!\!/\,+y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$.
3. $\Xi_{0}$ is invariant under $\Xi\to\Xi+c\mathbb 1$ for every $c$, so the determinant is trace-blind.
4. $\Xi$ has sixteen real components and $\Xi_{0}$ fifteen; the determinant sees fifteen.
5. On $D$, $\operatorname{tr}M^{2}=12y^{2}v^{2}$, $\operatorname{tr}M^{4}=84y^{4}v^{4}$ and $\det M=-3y^{4}v^{4}$.
6. The determinant on $D$ is one factor at $9y^{2}v^{2}$ and three at $y^{2}v^{2}$.
7. The scalar potential depends on $t$ through $t^{2}$, $t^{4}$ and the linear term $4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}$.
8. The gauge vertices are trace-blind because $[t_{a},\mathbb 1]=0$.
9. The measure splits as $\mathcal D\Xi=\mathcal Dt\,\mathcal D\Xi_{0}$ up to a constant.
10. The trace direction's factor is free of fermions but not of $\Xi_{0}$.

## Summary

The case's fermion determinant is $\det(iD\!\!\!/\,+y\Xi_{0})$. It depends on $\Xi_{0}$ only, so it is independent of the trace: fifteen components and not sixteen, and the trace shift leaves it unchanged. On the reference direction it is one heavy factor and three light ones, with $\operatorname{tr}M^{2}=12y^{2}v^{2}$, $\operatorname{tr}M^{4}=84y^{4}v^{4}$ and $\det M=-3y^{4}v^{4}$. The gauge sector is trace-blind for the same reason. The scalar potential is not: it depends on $t$ through $t^{2}$, $t^{4}$ and a linear term in $t$ proportional to $\operatorname{tr}\Xi_{0}^{3}$, so the split the case has is a split of carriers — fermions and gauge free of the trace, the potential not — and not a factorisation of the integral.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Z$, $W$ | the generating and connected functionals |
| $\det(iD\!\!\!/\,+y\Xi_{0})$ | the fermion determinant after the Gaussian |
| $\operatorname{tr}\Xi_{0}^{2},\operatorname{tr}\Xi_{0}^{3},\operatorname{tr}\Xi_{0}^{4}$ | the invariants the determinant depends on |
| $t$ | the trace coordinate, $\operatorname{tr}\Xi=4t$ |
| $\lambda_{1},\lambda_{3}$ | the coefficients whose cross terms tilt the trace direction |

## Further Reading

- [The One-Loop Coefficient of the Traceless-Yukawa Case](the-one-loop-coefficient-of-the-traceless-yukawa-case.html). What the determinant does to the running.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.
