# __The Field Equations of the Case With No Force: Fifteen Free Connection Equations, One Matrix Wave Equation and Sixteen Massless Weyl Systems__

----> <a href="../articles_physics_simplified/the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The action article](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html) writes the Lagrangian at $g_{4}=0$ and collapses it to four terms. **What equations follow from it, and which of them can actually be solved?**

**The answer.**

$$
\boxed{\;\underbrace{\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0}_{15\ \text{copies}}\qquad\big|\qquad \Box\Xi+\mu_{\Xi}\Xi+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1+(\text{quartic})=0\qquad\big|\qquad \bigl(i\partial\!\!\!/\,+y\,\Xi_{0}+y'(\operatorname{tr}\Xi)\bigr)\xi=0\;}
$$

**Three equations, and they are of three different kinds: one linear and decoupled, one nonlinear and matrix-valued, one first-order and linear in $\xi$ for a prescribed $\Xi$.** The first is the prototype's equation repeated fifteen times, so the *equations* collapse exactly as the Lagrangian did. **The second is one equation and not sixteen**, and its trace forces the four in $\mu_{\Xi}+4\mu_{s}$ — that is where the normalisation question is settled. **The third has a mass matrix that vanishes in the vacuum**, so above VR the fermions are massless even though the Yukawa coupling is not zero.

**The scope, because every statement below depends on it.** This article is **above VR only**. $M_{\mathrm{VR}}$ is the energy of *Biquaternion Universe Vacuum Restructuring (VR)*; above it the group is $\mathrm{SU}(4)$, the vacuum is $\Xi=0$, and the phase is unbroken. **Nothing here is a statement about the phase below VR**, and no equation below is named after a below-VR particle — **the three familiar names are refused, with reasons, in the section this article devotes to the refusal.**

**What this article adds and what it does not.** It does not re-derive the collapse of the Lagrangian and it does not fix a coefficient. **It takes the four-term expression as given and asks what it implies**, which is a different question: a Lagrangian can be written compactly and still generate equations that are opaque, and the honest test of a collapse is whether the equations collapse with it.

## The Three Variations, and Why the Gauge One Is Trivial

**Varying the collapsed expression is where the simplification pays.** Above VR the general case varies three things and each variation returns a sum of terms; at $g_{4}=0$ two of the three sums are single terms.

**The connection.** No term in the whole expression mentions $A$ except $-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath,\jmath} F_{\imath,\jmath}$ with $F=\mathrm{d}A$. **So the variation is the free one and it is the same for all fifteen labels**:

$$
\frac{\delta S}{\delta A_{a,\jmath}}=-\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath},
\qquad a=1,\dots,15 .
$$

**The scalar.** One Hermitian matrix, one variation, and the potential contributes its gradient: with $\Xi$ Hermitian and $\operatorname{tr}(\nabla_{\Xi}V\,\delta\Xi)\equiv\delta V$,

$$
\nabla_{\Xi}V=2\mu_{\Xi}\Xi+2\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1
+4\lambda_{1}\Xi^{3}+4\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)\Xi
+2\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)\bigl(\operatorname{tr}\Xi^{2}\bigr)\mathbb 1
+2\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\Xi
+4\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{3}\mathbb 1 .
$$

**The fermion.** $\bar\xi$ appears only in $\mathcal{L}_{\mathrm{Weyl}}$ and $\mathcal{L}_{Y}$, both bilinear, so the variation is first order and produces a matrix multiplying $\xi$.

| varied field | equation | order | linear? | coupled to |
|---|---|---|---|---|
| $A_{a,\imath}$ | $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0$ | $2$ | **yes** | nothing |
| $\Xi$ | $\Box\Xi+\tfrac12\nabla_{\Xi}V=0$ | $2$ | no (quartic) | $\xi\bar\xi$ through $\mathcal{L}_{Y}$ |
| $\bar\xi$ | $\bigl(i\partial\!\!\!/\,+\mathbb M(\Xi)\bigr)\xi=0$ | $1$ | in $\xi$, given $\Xi$ | $\Xi$ |

**The word that matters in the last column is *nothing*.** At $g_{4}=0$ no current multiplies the connection, so the connection equation is sourceless not by choice but because the term that would carry a current has the coupling as a factor. **That is the equation-level content of *force-free***, and it is the reason the first equation is solvable while the second is not.

## The Connection Equation: One Prototype, Fifteen Times

**Fifteen decoupled equations, and each is the prototype repeated.**

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0
\qquad\Longleftrightarrow\qquad
\Box A_{a,\jmath}-\partial_{\jmath}\bigl(\partial\!\cdot\!A_{a}\bigr)=0 ,
\qquad a=1,\dots,15 .
$$

**The general solution is a transverse wave plus a gradient.**

$$
A_{a,\imath}=A^{T}_{a,\imath}+\partial_{\imath}\alpha_{a},
\qquad
\partial\!\cdot\!A^{T}_{a}=0,
\qquad
\Box A^{T}_{a}=0,
\qquad
\alpha_{a}\ \text{arbitrary}.
$$

**The arbitrary $\alpha$ is the point, and an earlier habit gets it wrong.** The field equation constrains $A^{T}$ and constrains nothing about $\alpha$, because $\partial\alpha$ is annihilated by $F$ identically — **it is the orbit, not a solution the equation selects.** Only if one fixes Lorenz gauge $\partial\!\cdot\!A_{a}=0$ does $\alpha$ become constrained, and then only residually: $\Box\alpha_{a}=0$ is the condition for a gauge transformation to *stay inside* Lorenz gauge. **Writing $\Box\alpha=0$ as part of the general solution would impose a gauge the equation never asked for.**

**The two halves of that decomposition have different standing, and the difference is the whole of the no-Proca result.** $A^{T}$ carries two polarisations per label and satisfies a wave equation; $\partial\alpha$ carries none, because it is **the orbit of the redundancy and not a field**. At $g_{4}=0$ the redundancy is fifteen commuting shifts $A_{a}\to A_{a}+\partial\alpha_{a}$, one per label, and it survives the collapse untouched — **so the solution space is a quotient, and the quotient is the transverse part.**

| object | count | equation | physical? |
|---|---|---|---|
| transverse part $A^{T}_{a}$ | $2$ per label, $30$ total | $\Box A^{T}=0$ | **yes** |
| longitudinal part $\partial\alpha_{a}$ | pure orbit, $\alpha$ arbitrary | none needed | **no** — a gauge direction, not a mode |
| fifteen labels | $15$, degenerate | same equation | **yes**, exactly degenerate |

**Three consequences, and the third is the point of the case.**

**First, superposition is exact at any amplitude.** The equation is linear and decoupled, so any sum of solutions is a solution, with no small-amplitude restriction and no interaction between labels. **This is the only sector of the case where that is true.**

**Second, the fifteen are exactly degenerate.** Nothing in the equation refers to $a$, so a solution of the prototype is a solution fifteen times over; **the degeneracy is not approximate and it is not broken by any coefficient**, because the only coefficient that ever distinguished the labels is the one that has been set to zero.

**Third, there is no third polarisation, and therefore no Proca equation.** A massive vector equation would be $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{\imath\jmath}=M^{2}A_{\jmath}$, and its content is that the longitudinal part is *not* pure gauge: it becomes a mode. **At $g_{4}=0$ the longitudinal part is exactly a gauge direction, so the equation has two polarisations and no mass**, and that is a statement about the solution space rather than about a coefficient. **A mass term could only be added by breaking the very redundancy that makes the mode absent** — the invariance computation is done in [the action article](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html) and gives $\sum_{\imath}\varepsilon_{\imath}A_{\imath} A_{\imath}\mapsto A^{2}+2A\!\cdot\!\partial\alpha+(\partial\alpha)^{2}$, which is not invariant.

**Two auxiliary terms do not touch the equation.** $\zeta$ enters only through the fixing, which selects a representative of each orbit and no physical solution; **$\theta_{4}$ multiplies a total derivative and therefore contributes nothing to any variation.** Neither appears above, and neither can, **so the equation is the same for every $\zeta$ and every $\theta_{4}$** — a check that the auxiliary account of the action article really is auxiliary.

## The Scalar Equation: One Matrix Equation and the Trace That Forces the Four

**One equation, sixteen real components, and a definite split.**

> **Convention, stated once for this whole article.** $V$ carries $\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}$ with **unit** coefficient, as in [the potential article](the-primordial-potential-one-symmetric-minimum-above-m-c.html), so the quadratic Lagrangian term is $-\mu_{s}(\operatorname{tr}\Xi)^{2}$ and **not** $-\tfrac12\mu_{s}(\operatorname{tr}\Xi)^{2}$. **A reader who prefers the halved form must also replace $\mu_{s}\to\tfrac12\mu_{s}$ and $\mu_{\Xi}+4\mu_{s}\to\mu_{\Xi}+2\mu_{s}$**, and nothing else changes: the two conventions differ by the definition of one symbol, and every number below is in the unit one. The translation table is in [the two-masses article](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html).

**Dividing the variation by two,

$$
\Box\Xi+\mu_{\Xi}\Xi+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1
+2\lambda_{1}\Xi^{3}+2\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)\Xi
+\lambda_{3}\Bigl[\bigl(\operatorname{tr}\Xi\bigr)\bigl(\operatorname{tr}\Xi^{2}\bigr)\mathbb 1+\bigl(\operatorname{tr}\Xi\bigr)^{2}\Xi\Bigr]
+2\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{3}\mathbb 1=0 .
$$

**Linearising about the vacuum is the particle content, and it is two lines.** The phase's vacuum is $\Xi=0$, so the quadratic part is the whole spectrum:

$$
\Xi=\Xi_{0}+\frac{s}{4}\mathbb 1
\quad\Longrightarrow\quad
\Box\Xi_{0}+\mu_{\Xi}\Xi_{0}=0,
\qquad
\Box s+\bigl(\mu_{\Xi}+4\mu_{s}\bigr)s=0 .
$$

**The four is produced here by the equation and not by a convention, and this is the definitive check on the normalisation.** Taking the trace of the linearised matrix equation gives $\Box(\operatorname{tr}\Xi)+\mu_{\Xi}\operatorname{tr}\Xi+\mu_{s}(\operatorname{tr}\mathbb 1)\operatorname{tr}\Xi=0$, **and $\operatorname{tr}\mathbb 1=4$ because the matrix is $4\times4$.** There is no free choice about it: the factor multiplying $\mu_{s}$ is the dimension of the matrix, and any normalisation that reports $\mu_{\Xi}+2\mu_{s}$ has counted the four at half weight.

| projection | equation | modes | mass$^{2}$ |
|---|---|---|---|
| $\Xi_{0}$, traceless | $\Box\Xi_{0}+\mu_{\Xi}\Xi_{0}=0$ | $15$ | $\mu_{\Xi}$ |
| $s=\operatorname{tr}\Xi$, trace | $\Box s+\bigl(\mu_{\Xi}+4\mu_{s}\bigr)s=0$ | $1$ | $\mu_{\Xi}+4\mu_{s}$ |

**The trace of the equation and the trace direction are different objects, and the difference matters later.** The trace of the *equation* is not closed in $s$ alone once the quartics are present — it contains $\operatorname{tr}\Xi^{3}$ — **so one cannot solve for the trace component by itself.** What *is* closed is the **trace direction**, the subspace $\Xi\propto\mathbb 1$, because every quartic monomial evaluated on $\Xi=c\,\mathbb 1$ is a multiple of $\mathbb 1$: **that subspace is invariant under the equation, which is why a single-field reduction exists at all.**

**On that direction the equation is one scalar equation, and its quartic coefficient is a definition rather than an observation.** $\Lambda_{4}$ is *defined* as whatever multiplies $c^{3}$ divided by $c$ in that equation — that is, as the coefficient the trace-direction equation actually has — **and evaluating the six monomials on $\Xi=c\,\mathbb 1$ is how one computes it, not how one defines it.** **On that direction the equation is one scalar equation with an exact coefficient.**

$$
\Xi=c\,\mathbb 1:
\qquad
\Box c+c\Bigl[\bigl(\mu_{\Xi}+4\mu_{s}\bigr)+2\Lambda_{4}\,c^{2}\Bigr]=0,
\qquad
\Lambda_{4}\equiv\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4} .
$$

**The powers of four in $\Lambda_{4}$ are the same four, counted at each monomial's degree in the trace**, and the evaluation on $\Xi=c\,\mathbb 1$ shows it directly:

| monomial | value on $\Xi=c\mathbb 1$ | quotient by $4c^{4}$ | entry in $\Lambda_{4}$ |
|---|---|---|---|
| $\lambda_{1}\operatorname{tr}\Xi^{4}$ | $4c^{4}$ | $1$ | $\lambda_{1}$ |
| $\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}$ | $16c^{4}$ | $4$ | $4\lambda_{2}$ |
| $\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}$ | $64c^{4}$ | $16$ | $16\lambda_{3}$ |
| $\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}$ | $256c^{4}$ | $64$ | $64\lambda_{4}$ |

**Every monomial is divided by the same $4c^{4}$, which is the quartic $\operatorname{tr}\Xi^{4}$ itself** — so the entries $1,4,16,64$ are the ratios to $\operatorname{tr}\Xi^{4}$, and $\Lambda_{4}$ is what remains. **The $\lambda_{3}$ entry is $16$ and not $4$** because its monomial carries two powers of the trace and the quadratic carries one, so on $c\,\mathbb 1$ it is $(4c)^{2}(4c^{2})=64c^{4}$ — **a reader who splits the $\lambda_{3}$ gradient into its two terms and counts them separately will miscount this entry.**

**And the general scalar solution is not available in closed form, for a reason that is structural.** The equation is a nonlinear matrix wave equation; the quartic terms couple the trace to the traceless part; **there is no superposition principle and no Fourier decomposition that diagonalises it.** The only exact statements are the linearised spectrum above, the invariant trace direction, and the homogeneous reduction of the next-but-one section.

## The Fermion Equation, and the Mass That Is Not in the Vacuum

**Sixteen first-order systems, one mass matrix, and the matrix vanishes where the phase lives.**

$$
\mathbb M(\Xi)=y\,\Xi_{0}+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1,
\qquad
\Xi_{0}\equiv\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1,
\qquad
\bigl(i\partial\!\!\!/\,+\mathbb M(\Xi)\bigr)\xi=0 .
$$

**$\Xi_{0}$ is the traceless part**, so $\mathbb M$ splits exactly as the potential does: one term on the traceless block and one on the trace, **which is why the two Yukawa matrices $y$ and $y'$ are two constants and not one.**

**In the vacuum $\mathbb M(0)=0$**, because every term in it is linear in $\Xi$ and the vacuum is $\Xi=0$. **So the equation at the vacuum is the free prototype, sixteen times:**

$$
\bigl(i\partial\!\!\!/\,\bigr)\xi=0,
\qquad \xi\ \text{one Weyl field, one helicity, plus its antiparticle}.
$$

**This resolves what looks like a contradiction in the action article and is not one.** There, setting $y=y'=0$ was said to make a fermion mass *impossible* — the only structure that could carry a mass would be gone. **Here the structure is present and its value in the vacuum is zero**, because a Yukawa mass needs a nonzero $\Xi$ to multiply. **So $y\ne0$ does not mean the fermions are massive above VR; it means the phase has the apparatus for a mass and no expectation value to feed it.**

**The distinction is worth one line of algebra.** If $\Xi$ is displaced to a constant background $\bar\Xi$, the equation becomes free with a constant matrix and can be diagonalised: **each eigenvector of $\mathbb M(\bar\Xi)$ propagates with its eigenvalue as its mass.** The matrix has two ingredients and neither is a single number — $\Xi_{0}$ acts on the quartet index, so its four eigenvalues give four masses, and the Yukawa numbers $y_{\alpha\beta}$, $y'_{\alpha\beta}$ weight which flavour pairs sit at which of them. **At $\bar\Xi=0$ all four eigenvalues are zero and every one of the sixteen fields sits at zero mass**, which is the vacuum.**

**Squaring the equation is legitimate only for a constant background.** With $\Xi$ varying, $\mathbb M(\Xi)$ does not commute with $\partial\!\!\!/\,$, so $\bigl(i\partial\!\!\!/\,+\mathbb M\bigr)^{2}$ produces derivative-of-$\Xi$ terms that are not a mass term; **the second-order form closes only where the background is constant**, which is the same condition under which the eigenvalues above are masses.

## Which Solutions Are Exact

**Four kinds of solution, and only three of them are exact for the whole coupled system.** The distinction is not pedantry: the Yukawa coupling back-reacts, and pretending otherwise would make the fermion solutions wrong.

**The connections alone.** Take $\Xi=0$ and $\xi=0$ with $A^{T}$ any transverse wave of any amplitude. **This is an exact solution of the complete system**: the connection equation is sourceless and satisfied, the scalar equation is satisfied by $\Xi=0$ with no fermion bilinear to source it, and the fermion equation is satisfied by $\xi=0$. **The whole force-free content of the case lies in this family.**

**The scalar alone.** Take $\xi=0$ and solve the matrix wave equation for $\Xi$. **This is exact, and it is a genuinely nonlinear problem** with the invariant trace direction as its only closed reduction.

**The fermions in a prescribed $\Xi$.** Take $\Xi$ a fixed solution of the scalar equation and solve $\bigl(i\partial\!\!\!/\,+\mathbb M(\Xi)\bigr)\xi=0$. **Exact for that $\Xi$, but not a solution of the coupled system**, because $\xi\ne0$ puts a fermion bilinear into the scalar equation — the variation of $\mathcal{L}_{Y}$ with respect to $\Xi$ is that bilinear, $y_{\alpha\beta}\bar\xi_{\alpha}\xi_{\beta}$ on the traceless part and $y'_{\alpha\beta}\bar\xi_{\alpha}\xi_{\beta}$ on the trace, **which is a source and not a coefficient.**

**The coupled system.** No closed-form family is known and none is claimed. **What one can say exactly is that the back-reaction is bilinear**, so the coupled system is a scalar equation with a quadratic fermion source, and any perturbative treatment is an expansion in the Yukawa numbers rather than in the coupling — **the coupling is gone, and the small parameter has changed.**

| family | exact for the whole system? | what it costs |
|---|---|---|
| connections + vacuum elsewhere | **yes**, any amplitude | nothing is excited but the connections |
| scalar alone, $\xi=0$ | **yes** | no fermions |
| fermions in a fixed $\Xi$ | no — back-reaction omitted | the $\bar\xi\xi$ source in the scalar equation |
| coupled system | not in closed form | — |

## Plane Waves and Dispersions

**Every linear sector has a plane-wave basis, and the three dispersions are the three masses.** With $\Box=\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}^{2}$ in the frame's convention and $k^{2}\equiv\sum_{\imath}\varepsilon_{\imath}k_{\imath}^{2}$, a mode $e^{ik\cdot x}$ satisfies:

| sector | amplitude | on-shell condition | multiplicity |
|---|---|---|---|
| connections | transverse $\varepsilon_{\jmath}$ with $k\!\cdot\!\varepsilon=0$ | $k^{2}=0$ | $2\times15=30$ |
| traceless scalars | any traceless Hermitian wave | $k^{2}+\mu_{\Xi}=0$ | $15$ |
| trace scalar | $\propto\mathbb 1$ | $k^{2}+\mu_{\Xi}+4\mu_{s}=0$ | $1$ |
| Weyl fields, vacuum | one helicity each | $k^{2}=0$ | $16$ fields |

**The count of $30$ is the count of physical connection modes, and it is the number the no-Proca statement is about.** It is two per label, not three: **the missing one is the gauge direction, and calling it missing is the whole content of the case.**

**Superposition holds only where the equations are linear.** In the connection sector and in the linearised scalar sector it is exact; **in the full scalar sector it fails at order $\lambda$**, and the failure is the interaction that the case retains.

## The Homogeneous Trace Mode: the One Closed-Form Nonlinear Solution

**The invariant trace direction gives the case its only exact nonlinear solution, and it is an elliptic function.** For a spatially homogeneous $\Xi=c(t)\mathbb 1$, write $\tau=\operatorname{tr}\Xi/\sqrt2=2\sqrt2\,c$; the trace-direction equation becomes a single anharmonic oscillator,

$$
\ddot\tau+m_{t}^{2}\tau+\frac{\Lambda_{4}}{4}\tau^{3}=0,
\qquad m_{t}^{2}=\mu_{\Xi}+4\mu_{s},
$$

and it is solved exactly by a Jacobi cosine:

$$
\tau(t)=A\,\mathrm{cn}\bigl(\Omega t,\kappa\bigr),
\qquad
\Omega^{2}=m_{t}^{2}+\frac{\Lambda_{4}}{4}A^{2},
\qquad
\kappa^{2}=\frac{\Lambda_{4}A^{2}}{8\Omega^{2}} .
$$

**Three limits of that one formula are worth reading off.**

- **Small amplitude.** $\kappa\to0$ and $\mathrm{cn}\to\cos$, so $\tau\to A\cos(m_{t}t)$: **the linearised trace mode, recovered.**
- **Amplitude dependence of the frequency.** For $\Lambda_{4}>0$ the frequency *rises* with amplitude, $\Omega^{2}=m_{t}^{2}+\tfrac14\Lambda_{4}A^{2}$. **A nonlinear frequency shift is the signature of the quartic, and it is the only place in the case where an amplitude-dependent quantity appears at all.**
- **The modulus.** $\kappa\to1$ as the amplitude grows, and at $\kappa=1$ the cosine degenerates to a solitary profile — **the boundary of the bounded oscillating family, not a solution inside it.**

**What this solution does not give.** It is homogeneous; it is one direction of sixteen; and it exists as a real bounded oscillation only where the effective quartic coefficient has the sign that makes the potential grow. **It is an exact solution of the scalar sector with $\xi=0$, and it is the strongest closed-form statement available in the case.**

## What the Equations Are Not

**Three names are absent on purpose, and the reason is the same in each case: the shape is inherited and the object is not.** This article is **above VR only**; the equations above are the phase's, and the particles those names belong to do not exist in it.

**Not the Maxwell equation.** $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{\imath\jmath}=0$ *is* Maxwell-shaped, and the corpus does not conceal that. **But the object carrying it is one of fifteen connections with no source, no current and no distinguished label**, and the particle the name denotes appears only after VR. **The equation is right and the name belongs to a later phase.**

**Not the Proca equation.** There is no vector mass at any $g_{4}$, and at $g_{4}=0$ the longitudinal part is pure redundancy, so the equation has two polarisations. **A Proca equation is precisely the statement that the longitudinal part has become a mode** — which is what a condensate does to a connection, and therefore a below-VR phenomenon.

**Not the Dirac equation.** The fermion equation is first order, but its mass matrix is a $16$-component object built from $\Xi$, **it vanishes in the vacuum, and the sixteen fields are not a quartet of four-component objects with a distinguished line.** In vacuum the equation is the free Weyl prototype sixteen times; **the four-component name would describe a below-VR assembly of these fields.**

**Not the Klein–Gordon equation.** The scalar equation is a *matrix* equation for a Hermitian $4\times4$, and its trace projection looks like a scalar equation only after the quartic has been dropped. **The sixteen real scalars are not one field with sixteen copies; they are sixteen modes of one matrix**, and no doublet structure exists above VR to make the familiar name apt.

## Checks

1. Three equations: $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0$ fifteen times; one matrix equation for $\Xi$; one first-order system for $\xi$.
2. The connection equation is sourceless because no term carries a current at $g_{4}=0$, not because a current was dropped.
3. General connection solution $A^{T}+\partial\alpha$ with $\partial\!\cdot\!A^{T}=0$ and $\Box A^{T}=0$, $\alpha$ unconstrained; $\Box\alpha=0$ only as a Lorenz-gauge residual condition; $2$ polarisations per label, $30$ physical modes.
4. The longitudinal part is a gauge orbit, so no third polarisation and no Proca equation; the mass term is not invariant under $A\to A+\partial\alpha$.
5. Trace of the linearised matrix equation multiplies $\mu_{s}$ by $\operatorname{tr}\mathbb 1=4$, giving $\mu_{\Xi}+4\mu_{s}$; the traceless part gives $\mu_{\Xi}$ fifteen times.
6. The trace *direction* is invariant and gives $\Box c+c\bigl[(\mu_{\Xi}+4\mu_{s})+2\Lambda_{4}c^{2}\bigr]=0$; the trace *component* is not closed, because the trace of the equation contains $\operatorname{tr}\Xi^{3}$.
7. $\mathbb M(0)=0$, so the vacuum fermion equation is free and massless; a mass requires a displaced $\Xi$, and squaring closes only for constant $\Xi$.
8. $\zeta$ enters no equation; $\theta_{4}$ enters none, being a total derivative.
9. $\tau=A\,\mathrm{cn}(\Omega t,\kappa)$ solves the homogeneous trace equation with $\Omega^{2}=m_{t}^{2}+\tfrac14\Lambda_{4}A^{2}$ and $\kappa^{2}=\Lambda_{4}A^{2}/(8\Omega^{2})$, and reduces to $\cos(m_{t}t)$ as $A\to0$.
10. Only three of the four solution families are exact for the coupled system; the fermion family omits the $\bar\xi\xi$ source.

## Summary

**The collapse of the Lagrangian is matched by a collapse of the equations, and the match is exact in one sector and partial in another.** The connection equation is the prototype's, fifteen times, **linear, sourceless, decoupled, superposable at any amplitude, and with the fifteen labels exactly degenerate** — the only sector of the case with all four properties.

**The scalar sector is one matrix equation, and its trace settles the normalisation.** Linearising about the vacuum gives $\mu_{\Xi}$ on the fifteen traceless modes and $\mu_{\Xi}+4\mu_{s}$ on the trace; **the four is $\operatorname{tr}\mathbb 1$, produced by taking the trace of the equation itself** — the factor is a matrix dimension and is not a convention, though the *value* of $\mu_{s}$ that it multiplies is, as the convention block above states. The trace *component* is not a closed system once the quartic is present; the trace *direction* is, and it is the only closed reduction the case has.

**The fermion equation carries a mass matrix that vanishes in the vacuum.** Above VR the phase sits at $\Xi=0$, so $\mathbb M(0)=0$ and the sixteen Weyl fields are massless; **the Yukawa terms are the apparatus for a mass and not a mass**, and they matter only off-vacuum, where they also source the scalar equation through $\bar\xi\xi$.

**The one closed-form nonlinear solution is the homogeneous trace mode**, an elliptic cosine with an amplitude-dependent frequency — the signature of the quartic, and the strongest exact statement in the scalar sector.

**And the no-Proca result is a statement about the solution space rather than about a coefficient.** The longitudinal part of each connection is a gauge orbit, not a mode; **that is why the equation has two polarisations, why no mass can be added without breaking the redundancy, and why the three familiar names do not apply to the shapes they share.**

## Summary of Notation

| symbol | meaning |
|---|---|
| $F_{a,\imath\jmath}$ | $\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}$; the curvature with the commutator gone, one per label |
| $A^{T}$, $\partial\alpha$ | transverse part of a connection, and its gauge orbit; only the first is physical |
| $\Xi_{0}$, $s$ | traceless part of $\Xi$, and $s=\operatorname{tr}\Xi$; the two linearised blocks |
| $\mathbb M(\Xi)$ | $y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1$, linear in $\Xi$; vanishes in the vacuum |
| $\Lambda_{4}$ | $\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}$, the effective quartic on the trace direction |
| $m_{t}^{2}$ | $\mu_{\Xi}+4\mu_{s}$, the trace-mode mass squared |
| $\Omega$, $\kappa$ | frequency and modulus of the elliptic-cosine solution |
| $k^{2}$ | $\sum_{\imath}\varepsilon_{\imath}k_{\imath}^{2}$ in the frame's convention |

## Further Reading

- [The Particular Case With No Force](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html)
- [The Fluid Equations of the Case With No Force](the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities.html)
- [Particular Cases and Approximations Above $M_{\mathrm{VR}}$](particular-cases-and-approximations-above-m-c-one-constant-inside-a-row-fourteen-rows-and-the-difference-from-a-regime.html)
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html)
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html)
- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html)
