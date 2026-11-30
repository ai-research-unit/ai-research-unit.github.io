# __The Particular Case With No Force: $g_{4}\to0$ Above VR, Fifteen Constants to Fourteen and No Proca Equation__

----> <a href="../articles_physics_simplified/the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html) writes one expression: eleven rows, seven interaction types, fifteen constants. **What is that expression's particular case with no force, $g_{4}=0$?**

**The answer.**

$$
\boxed{\;g_{4}\to0:\qquad 11\ \text{rows}\to4\ \text{terms},\qquad 7\ \text{types}\to2,\qquad 15\to14,\qquad \text{one free connection}\times15\ \text{and one free Weyl field}\times16.\;}
$$

**One constant is set to zero and the display collapses from eleven rows to four terms**: fifteen copies of one free abelian connection, sixteen copies of one free Weyl field, the scalar matrix with its six constants, and one Yukawa coupling with eight. **Five of the seven interaction types vanish**, and the two that remain are the quartic and the Yukawa — **the only two the covariant derivative never fed.**

**The scope, because every number below depends on it.** This article is **above VR only**. $M_{\mathrm{VR}}$ is the energy of *Biquaternion Universe Vacuum Restructuring (VR)*; above it the group is $\mathrm{SU}(4)$ and the vacuum is $\Xi=0$, below it the group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$. **The case is taken inside the above-VR expression and read there.** What the corresponding move does below VR is a different calculation with a different answer, made in VR, and nothing in this article uses it.

## The Lagrangian of the Case

**The case is one substitution.** The curvature loses its commutator and the two covariant derivatives become ordinary derivatives:

$$
F_{a,\imath\jmath}\;\longrightarrow\;\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath},
\qquad
D_{\imath}\;\longrightarrow\;\partial_{\imath}.
$$

**And the expression collapses.** With the commutators gone, **nothing distinguishes the fifteen connections from one another and nothing distinguishes the sixteen Weyl fields.** Fifteen copies of one free abelian action is fifteen times that action. So the eleven-row core becomes four terms, with the auxiliary rows carried separately:

$$
\boxed{\;\mathcal{L}_{g_{4}=0}\;=\;\underbrace{15\,\mathcal{L}_{\mathrm{conn}}\;+\;16\,\mathcal{L}_{\mathrm{Weyl}}\;+\;\mathcal{L}_{\Xi}\;+\;\mathcal{L}_{Y}}_{\text{the eleven rows, as four terms}}\;+\;\underbrace{15\,\mathcal{L}_{\mathrm{gf}}\;+\;\mathcal{L}_{\theta_{4}}}_{\text{auxiliary, outside the eleven}}\;}
$$

**The split in the box is the census's own and not a convenience.** The eleven are the structures the census admitted and wrote; the gauge-fixing row and the ghost pair are **outside the census**, and $\theta_{4}$ multiplies no row at all — **so the eleven-row account and the auxiliary account are kept apart everywhere below**, and the word *row* means a member of the eleven unless it is called auxiliary.

**Two definitions make the auxiliary terms in the box unambiguous.** $\mathcal{L}_{\mathrm{gf}}$ is the *one-prototype* fixing density $-\frac{1}{2\zeta}(\partial\!\cdot\!A)^{2}$, so the box's $15\,\mathcal{L}_{\mathrm{gf}}$ is the whole abelian fixing. $\mathcal{L}_{\theta_{4}}$ is the **sum over the fifteen**, $\mathcal{L}_{\theta_{4}}=\sum_{a=1}^{15}\theta_{4}\,\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}F_{a,\imath\jmath}F_{a,\kappa\lambda}$ — equal to $15\times$ the prototype since at $g_{4}=0$ the fifteen differ only by label. **The ghost pair is not in the box at all**: it is auxiliary, it is set aside, and the argument for leaving it out is given below, where it will be shown that its determinant stops depending on the fields.

$$
\begin{aligned}
\mathcal{L}_{\mathrm{conn}}&={}-\tfrac14\,\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath,\jmath} F_{\imath,\jmath},
\qquad F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}
&&\text{one prototype connection}\\[2pt]
\mathcal{L}_{\mathrm{Weyl}}&={}\bar\xi\,\Bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\partial_{\imath}\Bigr)\xi
&&\text{one prototype Weyl field}\\[2pt]
\mathcal{L}_{\Xi}&={}\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}\bigl(\partial_{\imath}\Xi\bigr)^{\dagger}\bigl(\partial_{\imath}\Xi\bigr)
-\mu_{\Xi}\operatorname{tr}\Xi^{2}-\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}
-\sum_{k=1}^{4}\lambda_{k}\,\mathcal{O}_{k}(\Xi)
&&6\ \text{constants}\\[2pt]
\mathcal{L}_{Y}&={}\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}\Xi_{0}\,\xi_{\beta}+y'_{\alpha\beta}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.}
&&8\ \text{constants}\\[2pt]
\mathcal{L}_{\mathrm{gf}}&={}-\frac{1}{2\zeta}\bigl(\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} A_{\imath}\bigr)^{2}
&&\text{auxiliary}\\[2pt]
\mathcal{L}_{\theta_{4}}&={}\theta_{4}\,\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}F_{\imath\jmath}F_{\kappa\lambda}
&&\text{auxiliary, a total derivative}
\end{aligned}
$$

**Two inherited conventions, and the second one decides the trace mass, so it is computed here rather than asserted.** $\Xi_{0}$ in $\mathcal{L}_{Y}$ is the traceless part, $\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$, and $\mathcal{L}_{\Xi}$ carries $\mu_{s}(\operatorname{tr}\Xi)^{2}$ with **unit coefficient** — [the potential article](the-primordial-potential-one-symmetric-minimum-above-m-c.html)'s normalisation.

**The trace mass, in four lines.** Along $\Xi=c\,\mathbb 1$ the two monomials and the kinetic term are

$$
\operatorname{tr}\Xi^{2}=4c^{2},
\qquad
\bigl(\operatorname{tr}\Xi\bigr)^{2}=16c^{2},
\qquad
\operatorname{tr}\bigl(\partial\Xi\bigr)^{2}=4\,(\partial c)^{2}=\tfrac12\bigl(\partial\tau\bigr)^{2},
\qquad
\tau=\frac{\operatorname{tr}\Xi}{\sqrt2}=2\sqrt2\,c ,
$$

so the quadratic potential, written in the canonical field, is

$$
\mu_{\Xi}\,4c^{2}+\mu_{s}\,16c^{2}
=4c^{2}\bigl(\mu_{\Xi}+4\mu_{s}\bigr)
=\tfrac12\bigl(\mu_{\Xi}+4\mu_{s}\bigr)\tau^{2}.
$$

**The eigenvalue is $\mu_{\Xi}+4\mu_{s}$ and the four is $\operatorname{tr}\mathbb 1$** — the ratio $(\operatorname{tr}\Xi)^{2}/\operatorname{tr}\Xi^{2}=4$ on $\Xi\propto\mathbb 1$, which is the only place the number can come from. **A reader who divides by four twice, or who inserts a $\tfrac12$ the expression does not have, will find $\mu_{\Xi}+2\mu_{s}$ and be describing a different normalisation**; the check above is the whole of the argument, and $\tau$ is where the factor of two lives.

**This is the simplification, and it is a collapse rather than a deletion.** The eleven rows are still eleven structures, and the expression that carries them is now **two multiplicities, one matrix and one coupling**.

| as written above VR | at $g_{4}=0$ |
|---|---|
| $-\tfrac14\sum_{a=1}^{15}F_{a}^{2}$ with $F=\mathrm{d}A+g_{4}[A,A]$ | $15\times\bigl(-\tfrac14F^{2}\bigr)$, one prototype |
| $\sum_{f=1}^{16}\bar\xi_{f}\,i\partial\!\!\!/\xi_{f}$ with $D=\partial-ig_{4}A$ | $16\times\bigl(\bar\xi\,i\partial\!\!\!/\xi\bigr)$, one prototype |
| rows $4$–$9$, the masses and quartics | $\mathcal{L}_{\Xi}$, unchanged, six constants |
| rows $10$, $11$, the two Yukawa structures | $\mathcal{L}_{Y}$, unchanged, eight constants |
| *aux:* $-\tfrac{1}{2\zeta}\sum_{a}(\partial\!\cdot\!A_{a})^{2}$ | $15\,\mathcal{L}_{\mathrm{gf}}$, one fixing |
| *aux:* $-\sum_{a}\partial\bar c_{a}\partial c_{a}$ with $gf_{abc}k$ | **drops out of the path integral**: free ghosts have a field-independent determinant |
| *aux:* $\theta_{4}$ | $15\times\theta_{4}F\tilde F$; a total derivative either way |

**So the eleven-row core is written as four terms, and no row of the eleven is deleted.** The count that falls is the count of *written terms*, not of rows: $15+15$ connection and fixing structures and $16$ Weyl structures are each one prototype with a multiplicity, and four rows are unchanged.

**The ghost pair is auxiliary and is outside the eleven, so it cannot appear in a statement about the eleven — and it is not in $\mathcal{L}_{g_{4}=0}$ either.** The ghost term is *omitted from the collapsed Lagrangian*, and the justification is the determinant argument rather than a cancellation: with the structure constants gone the ghost–connection vertex vanishes, the two ghost fields propagate freely at $k^{2}=0$, and **their determinant does not depend on the fields** — so they multiply the integral by a constant and contribute no diagram. **That is a fact about a determinant, and it is not a row being deleted**; a reader who counted the eleven would find eleven either way, which is exactly the point. **Only a coefficient that owns a row can delete one, and $g_{4}$ owns none.**

**What the collapse means in words.** Above VR the theory has one force because fifteen connections talk to each other through $g_{4}$. **At $g_{4}=0$ the fifteen are fifteen separate universes**, each with the same free action, and a multiplicity is the honest way to say it: **the gauge sector is one object counted fifteen times.**

## What Simplifies, Precisely

**Four statements, and the fourth is the one that changes what the theory is.**

**First, every commutator is gone.** Not one bracket survives: the curvature has none, the scalar derivative has none, the Yukawa rows never had one. **The action is written with ordinary derivatives throughout**, which is the largest algebraic simplification available without changing the field list.

**Second, no *elementary* vertex carries momentum.** The only interactions left are the scalar quartic and the Yukawa coupling, and both are written without a derivative. **The qualification matters and is the one place where integrating out changes the answer**: the determinant $\det M(\Xi)$ obtained below generates momentum-dependent effective vertices for $\Xi$, so the statement is about the vertices of the Lagrangian and not about the vertices of the effective action. **So momentum enters the theory only through propagators**: every vertex is a constant in momentum space, and the momentum dependence of every amplitude is carried by the free propagators alone. A theory with momentum-independent vertices is the closest a four-dimensional field theory comes to a matrix model.

**Third, the parameter content concentrates.** Six constants in $\mathcal{L}_{\Xi}$ and eight in $\mathcal{L}_{Y}$; **none in $\mathcal{L}_{\mathrm{conn}}$ and none in $\mathcal{L}_{\mathrm{Weyl}}$.** The gauge block and the fermion block hold no parameter at all, so **thirty-one of the thirty-two fields are copies of two free prototypes** and the scalar matrix is the only object in the case that is not a copy and the only one carrying a number.

**Fourth, the connection sector factorises, and this is the real simplification.** Because $\mathcal{L}_{\mathrm{conn}}$ is free and nothing else mentions $A$, **the fifteen connections leave the path integral as a constant**; and because $\mathcal{L}_{\mathrm{Weyl}}$ is free too, the fermions can be integrated out exactly, leaving a field-dependent determinant:

$$
Z=\Bigl[Z_{\mathrm{conn}}\Bigr]^{15}\int\!\mathcal{D}\Xi\;e^{\,i\!\int\mathcal{L}_{\Xi}}\;\det M(\Xi),
\qquad
M(\Xi)=\Bigl[i\partial\!\!\!/+y\,\Xi_{0}+y'(\operatorname{tr}\Xi)\Bigr].
$$

**What factorises is the connection sector and the free part of the fermion sector. What does not factorise is the Yukawa coupling**, and this is the one place where the case resists the collapse: $\mathcal{L}_{Y}$ still couples the Weyl fields bilinearly to $\Xi$, **so the determinant $M(\Xi)$ is field-dependent and the scalar integral is not the scalar sector's own.** What the collapse buys is narrower and exact:

| quantity | at $g_{4}=0$ |
|---|---|
| ghost loops | none: the ghosts are free and their determinant is a constant |
| gauge-fixing dependence | none: no amplitude depends on $\zeta$ |
| running of a gauge coupling | none: there is no gauge coupling to run |
| Ward identities | only the **trivial abelian ones on the free connections**; **no non-trivial matter-current identity**, since the redundancy acts on $A$ alone and nothing sources it |
| Yukawa vertices | **present**, and they are the whole of the remaining dynamics |

**So the honest statement is a factorisation of the gauge sector and an exactness of the fermion determinant, not a reduction of the S-matrix to the scalar sector's.** A reader who wants the full amplitude still has to compute the scalar integral with a determinant insertion, and that is a one-loop object in $\Xi$ rather than a free one.

**What does not simplify, and the honest reason.** The row count of the ledger does not fall, because **$g_{4}$ is the only one of the fifteen constants that multiplies a piece inside a row instead of being a row's coefficient.** Rows $1$, $2$ and $3$ have coefficient $1$ each. **So the case cannot delete them — but it can and does collapse them**, from three written rows to two multiplicities.


## Why It Is a Point and Not a Ray

**A ray is needed when two constants are tied**, so that moving one drags another. **Above VR nothing is tied to $g_{4}$.**

**The two masses $\mu_{\Xi}$ and $\mu_{s}$ are independent parameters of dimension two**, the four quartics and the eight Yukawa numbers are dimensionless and independent, and **no mass in the expression is built from the coupling**. There is no $v$ above VR: the vacuum is $\Xi=0$, and $v$ is a property of the condensate VR forms. **So one sets $g_{4}=0$ and stops**, and every mass and every potential coefficient is where it was, because none of them was $g_{4}$'s to give.

**Where a mass is built from a coupling the same move is a ray.** If $m=g\,v$ holds, then $g\to0$ at fixed $v$ sends the mass to zero, and holding the mass requires moving $v$ in step. **Above VR the identity $m=gv$ has no instance**, so the move is a point, and the case is reached in one step rather than along a path.

## What the Value Does to the Algebra

**Setting $g_{4}=0$ does not gauge the group away; it changes the algebra the connections obey.**

**The structure constants leave the curvature**, so the fifteen connections obey fifteen independent abelian algebras: their gauge transformations commute, and the commutator $[A_{a,\imath},A_{b,\jmath}]$ no longer appears in any row.

**Which symmetry acts on what must be said separately, because the two halves of the case answer differently.**

| sector | symmetry at $g_{4}=0$ | why |
|---|---|---|
| the fifteen connections | **local $[\mathrm{U}(1)]^{15}$**, one abelian redundancy per generator | the curvature is $\mathrm{d}A$ and each $A_{a}\to A_{a}+\partial\alpha_{a}$ leaves it fixed |
| the sixteen Weyl fields | **global $\mathrm{SU}(4)$ only** | $D_{\imath}=\partial_{\imath}$, so a local rotation is not compensated and the kinetic term is not invariant |
| the scalar matrix | **global $\mathrm{SU}(4)$ only**, by conjugation | same reason, in row $3$ |

**So the local symmetry of the case lives entirely in the connection sector, and it acts on the connections and on nothing else.** The matter fields are inert under it. **What matter retains is the global $\mathrm{SU}(4)$**, and that is what keeps the case a case of the same expression: **the fields still carry the quartet index** — the sixteen Weyl fields are still $2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}$, the scalar is still Hermitian $4\times4$ — **the Yukawa rows still contract the quartet index and therefore still relate one line to another**, and rows $4$–$9$ are still the four invariants of a $4\times4$ matrix. **A global $\mathrm{SU}(4)$ rotation moves these rows into themselves**, which is the check that the case has lost the coupling and not the content.

**One consequence is worth stating because it is easy to overread.** The case has *more* gauge redundancy in one sense and *less* in another: **fifteen commuting local phase rotations instead of one non-abelian local group, and no local action on matter at all.** A reader who expects the local symmetry to have got smaller should notice that it got wider and weaker at once.

**The two surviving types are the two the derivative does not feed.** The scalar quartic is written with no derivative and the Yukawa coupling with no derivative; **both remain invariant at $g_{4}=0$ because neither ever carried $g_{4}$**.

## The Five Types That Die and the Two That Survive

**Seven interaction types, and the coupling reaches five of them** — the parent article's table, and the reason is that the covariant derivative sits in all three kinetic rows.

| type | row | constant | at $g_{4}=0$ |
|---|---|---|---|
| $AAA$ | $1$ | $g_{4}$ | dies |
| $AAAA$ | $1$ | $g_{4}^{2}$ | dies |
| $\bar\xi A\xi$ | $2$ | $g_{4}$ | dies |
| $A\Xi\Xi$ | $3$ | $g_{4}$ | dies |
| $AA\Xi\Xi$ | $3$ | $g_{4}^{2}$ | dies |
| $\Xi\Xi\Xi\Xi$ | $6$–$9$ | $\lambda_{1}$–$\lambda_{4}$ | **survives** |
| $\bar\xi\xi\Xi$ | $10$, $11$ | $y$, $y'$ | **survives** |

**So the case is force-free and not free.** The force in this corpus is the connection acting on a current, and the connection is what $g_{4}$ multiplies. **Removing $g_{4}$ removes the force and leaves the scalar self-coupling and the Yukawa coupling**: the scalar matrix still interacts with itself, and it still masses the fermions once it has a background value.

**The connection does not merely decouple from matter; it loses its own self-interaction.** $AAA$ and $AAAA$ are the connection's self-coupling and both carry $g_{4}$ explicitly. **At $g_{4}=0$ the fifteen connections are fifteen independent abelian fields with no vertex at all: nothing charges them and they charge nothing.**

## The Equations, and the Names That Do Not Apply

**Four kinds of two-point structure are all that remains, and each is read off one row.**

| row | equation | count | masses |
|---|---|---|---|
| $1$ | $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0$ for each $a$ | $15$ | $0$ |
| $2$ | $i\bar\sum_{\imath}\varepsilon_{\imath}\sigma_{\imath} \partial_{\imath}\xi_{f}=0$ | $16$ | $0$ |
| $3$–$5$ | $\bigl(\square+\mu_{\Xi}\bigr)$ on the traceless part | $15$ | $\mu_{\Xi}$ |
| $3$–$5$ | $\bigl(\square+\mu_{\Xi}+4\mu_{s}\bigr)$ on the trace | $1$ | $\mu_{\Xi}+4\mu_{s}$ |

**The scalar split is the parent articles' and is unchanged by the value.** With $\mu_{\Xi}>0$ and $\mu_{s}>0$ the minimum is at $\Xi=0$, the quadratic form is already diagonal in the trace and traceless parts, and the two eigenvalues are $\mu_{\Xi}$ fifteen times and $\mu_{\Xi}+4\mu_{s}$ once — [the two-masses article](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html).

**No vector mass appears, and the reason is invariance rather than choice.** A term $M^{2}\operatorname{tr}\sum_{\imath}\varepsilon_{\imath}A_{\imath} A_{\imath}$ is not invariant under a local $\mathrm{SU}(4)$: the transformation $A_{\imath}\mapsto UA_{\imath}U^{\dagger}+\tfrac{i}{g_{4}}U\partial_{\imath}U^{\dagger}$ turns the quadratic form into something else. **That is why the parent expression prints no such row, and why the census refuses one before this article's move is made.** The fifteen connections are massless above VR at every value of $g_{4}$.

**The obvious objection is that abelian invariance might admit a mass, and it does not.** The temptation runs: *after $g_{4}=0$ the local symmetry is abelian, so $\sum_{\imath}\varepsilon_{\imath}A_{a,\imath}A_{a,\imath}$ is invariant.* **It is not, and this is worth the computation because the answer is the article's title.**

$$
A_{\imath}\ \mapsto\ A_{\imath}+\partial_{\imath}\alpha
\quad\Longrightarrow\quad
\sum_{\imath}\varepsilon_{\imath}A_{\imath} A_{\imath}\ \mapsto\ \sum_{\imath}\varepsilon_{\imath}A_{\imath} A_{\imath}+2\sum_{\imath}\varepsilon_{\imath}A_{\imath} \partial_{\imath}\alpha+\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\alpha\,\partial_{\imath}\alpha ,
$$

**which is not $\sum_{\imath}\varepsilon_{\imath}A_{\imath} A_{\imath}$.** The change is a total derivative only for the cross term, and the $\partial\alpha\,\partial\alpha$ piece is not a total derivative at all. **So a mass term breaks the abelian redundancy exactly as it breaks the non-abelian one**, and the Proca term is the *unitary-gauge form* of a mass — the gauge has been fixed by hand and the redundancy is gone, not respected.

**So the correct chain of reasoning is shorter than the tempting one and stronger.** No gauge-invariant vector mass exists in the expression at any value of $g_{4}$; the census refused the row above VR because the invariant is not available, **and the refusal is a statement about index structure rather than about the value of a coupling.** At $g_{4}=0$ the refusal stands for the same reason, one group smaller. **Adding a Proca mass by hand would not be this particular case; it would be a different theory with a longer row list and a broken redundancy**, and it would also be a *below-VR* theory in disguise, since the Proca form is what a condensate produces when it is eaten. **A particular case selects among terms that are present; it cannot create one, and it cannot break a symmetry the expression respects.**

**And there is no Maxwell equation here, no Dirac equation and no Klein–Gordon equation.** Those three names denote the equations of the photon, the electron and the Higgs field, and above VR none of those three particles exists: the photon is not among the fifteen, the fermions are a massless quartet content with no distinguished line, and the scalar is a $4\times4$ matrix with no doublet structure. **The structures in the table are the free equation of an abelian connection, the free equation of a massless Weyl field, and the free equation of a real scalar.** **$\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{\imath\jmath}=0$ is Maxwell-shaped and that is not concealed: it *is* the free Maxwell equation written on a connection that is not the photon's** — the shape is a property of the two-form, and the corpus's point is that the object carrying it is one of fifteen above VR rather than one below it. **The names are refused for the objects and not for the shapes.**

## The Counts

**Four counts move together, and the two parameters outside the eleven stay put.**

| count | before | at $g_{4}=0$ | why |
|---|---|---|---|
| admitted structures | $19$ | $19$ | the census is unchanged by a value |
| written structures (**the eleven rows**) | $11$ | $11$ | no coefficient is $g_{4}$ or $1/v$ |
| written terms | $11$ rows | **$4$ terms $+2$ auxiliary** | a multiplicity replaces an enumeration; the free ghosts leave as a constant |
| interaction types | $7$ | $2$ | $g_{4}$ reaches five |
| constants | $15=1+2+4+8$ | $14=2+4+8$ | only $g_{4}$ dies |
| constant blocks | $4$ | $3$ | the gauge block is empty |
| beyond the eleven | $\zeta$, $\theta_{4}$ | $\zeta$, $\theta_{4}$ | neither is $g_{4}$'s |

**The union check is the parent article's and it closes the same way.**

$$
\{\mu_{\Xi},\mu_{s}\}\cup\{\lambda_{1},\dots,\lambda_{4}\}\cup\{y,y'\}=2+4+8=14 .
$$

**The two constants outside the eleven are the check that the move is a value and not a truncation.** A truncation would take the fixing with the curvatures and leave $\zeta$ with nothing to fix. **The fixing survives because there are still fifteen connections to fix**, and $\theta_{4}$ survives because an abelian $F\tilde F$ is still a parameter — though still a total derivative, and still multiplying no row.

**Three words are used on this page in three fixed senses, and the counts above depend on keeping them apart.** A **row** is a member of the eleven the census wrote. A **term** is what a row is written as once its multiplicity is factored out. An **auxiliary row** is the fixing or the ghost pair — outside the census, outside the eleven, and never counted in a statement about the eleven. **A structure** is what the census admitted but did not write: nineteen admitted, eleven written.

## What the Case Is Not

**It is not the force switched off in a physical process.** No process changes $g_{4}$; the case is a value inside the expression, used to separate what the coupling does from what it does not.

**It is not a weak-coupling limit.** A limit takes $g_{4}\to0$ along a trajectory and keeps a leading term; **this is the value itself**, and the difference is visible in the algebra: at the value the local algebra is abelian, and no power series in $g_{4}$ reproduces that, because every finite order still has the non-abelian structure.

**It is not the model with fewer fields.** The field list is untouched: fifteen connections, sixteen Weyl fields, one Hermitian scalar with sixteen real components. **A case changes a constant; a model changes a list.**

## Checks

1. $g_{4}$ appears in rows $1$, $2$, $3$ and in five of the seven types; rows $4$–$11$ never mention it.
2. $15=1+2+4+8$ becomes $14=2+4+8$; the four blocks become three.
3. $7=5+2$: five types carry $g_{4}$, two carry $\lambda$ and $y$.
4. Eleven rows in, eleven rows out, because no coefficient is $g_{4}$ or $1/v$; the fixing and the ghost pair are auxiliary and lie outside the eleven either way.
5. No vector mass at any $g_{4}$: $\sum_{\imath}\varepsilon_{\imath}A_{\imath} A_{\imath}\to A^{2}+2A\!\cdot\!\partial\alpha+(\partial\alpha)^{2}$ under an abelian transformation, so the term is not invariant and the census refuses the row.
6. Sixteen scalars, two masses: $15+1=16$, at $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$ — the four being $(\operatorname{tr}\Xi)^{2}/\operatorname{tr}\Xi^{2}=4$ on $\Xi\propto\mathbb 1$, with no $\tfrac12$ on $\mu_{s}$.
7. $\zeta$ and $\theta_{4}$ unchanged: a value moves no parameter that is not the value.
8. The local symmetry acts on the connections only, as $[\mathrm{U}(1)]^{15}$; matter retains global $\mathrm{SU}(4)$ and no local action.
9. The Yukawa determinant survives: $Z=[Z_{\mathrm{conn}}]^{15}\int\mathcal{D}\Xi\,e^{iS_{\Xi}}\det M(\Xi)$, so what factorises is the gauge sector and not the whole S-matrix.

## Summary

**One constant to zero, and the display collapses from eleven rows to four terms.** Above VR the coupling lives inside the three kinetic rows, so setting it to zero makes the fifteen connections fifteen identical free abelian fields and the sixteen Weyl fields sixteen identical free fields:

$$
\mathcal{L}_{g_{4}=0}=\underbrace{15\,\mathcal{L}_{\mathrm{conn}}+16\,\mathcal{L}_{\mathrm{Weyl}}+\mathcal{L}_{\Xi}+\mathcal{L}_{Y}}_{\text{eleven rows, four terms}}+\underbrace{15\,\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\theta_{4}}}_{\text{auxiliary}},
$$

**with the first two terms carrying no parameter and the last two carrying six and eight.** Seven interaction types become two, fifteen constants become fourteen, four blocks become three.

**The simplification is a collapse and a factorisation.** A multiplicity is the honest way to write fifteen identical copies, so the gauge sector becomes one object counted fifteen times and the fermion sector one object counted sixteen times. **Thirty-one of the thirty-two fields are copies of two free prototypes**; the scalar matrix is the only object that is not a copy and the only one carrying a number.

**The gauge sector then factorises and the fermion sector does not.** The fifteen connections leave the path integral as a constant, and the Weyl fields can be integrated out exactly in the presence of $\Xi$, **leaving a field-dependent Yukawa determinant**:

$$
Z=\Bigl[Z_{\mathrm{conn}}\Bigr]^{15}\int\!\mathcal{D}\Xi\;e^{\,i\!\int\mathcal{L}_{\Xi}}\;\det\bigl[i\partial\!\!\!/+y\Xi_{0}+y'(\operatorname{tr}\Xi)\bigr].
$$

**So there are no ghost loops, no gauge-fixing dependence and no running of a gauge coupling — because there is no gauge coupling** — **but the Yukawa coupling remains and the scalar integral is not the scalar sector's own.** The only interactions left are the quartic and the Yukawa, **both written without a derivative, so every vertex is momentum-independent and momentum lives only in the propagators.**

**No row of the ledger is deleted, and the reason is structural.** $g_{4}$ is the only one of the fifteen constants that multiplies a piece inside a row instead of being a row's coefficient, so it empties three rows' interiors without removing the rows. **The ghost pair is auxiliary and lies outside the eleven, so it is not an exception to that:** what happens to it is that its determinant becomes field-independent and the pair drops out of the path integral.

**The five dying types are $AAA$, $AAAA$, $\bar\xi A\xi$, $A\Xi\Xi$ and $AA\Xi\Xi$; the two survivors are the scalar quartic and the Yukawa coupling.** So the case is force-free and not free: the scalar matrix still interacts with itself and still masses the fermions, while the fifteen connections lose every vertex, every source and every mass.

**No vector mass appears at any value of $g_{4}$**, because $\sum_{\imath}\varepsilon_{\imath}A_{\imath} A_{\imath}$ is not invariant under an abelian transformation either, so the census's refusal is a statement about index structure and not about a coupling; **and no Maxwell, Dirac or Klein–Gordon equation appears as a physical one either**, the shapes being the two-form's and the names being below-VR particles'.

## Summary of Notation

| symbol | meaning |
|---|---|
| $g_{4}$ | the one gauge coupling; inside rows $1$, $2$, $3$; the only constant this case removes |
| $F_{a,\imath\jmath}$ | the curvature; at $g_{4}=0$ its abelian part $\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}$ |
| $D_{\imath}$ | the covariant derivative; at $g_{4}=0$ the ordinary derivative $\partial_{\imath}$ |
| $\mu_{\Xi}$, $\mu_{s}$ | the two scalar masses; unchanged; fifteen at $\mu_{\Xi}$, the trace at $\mu_{\Xi}+4\mu_{s}$ |
| $\lambda_{1}$–$\lambda_{4}$ | the four quartics; unchanged; the type $\Xi\Xi\Xi\Xi$ survives |
| $y$, $y'$ | the two Yukawa matrices; unchanged; the type $\bar\xi\xi\Xi$ survives |
| $\mathcal{L}_{\mathrm{gf}}$, $\mathcal{L}_{\theta_{4}}$ | auxiliary: the fixing and the angle, outside the eleven |
| $\det M(\Xi)$ | the Yukawa determinant left after integrating out the Weyl fields |
| row / term / auxiliary | a member of the eleven / a row with its multiplicity factored out / the fixing and ghosts, outside the eleven |
| $\theta_{4}$ | the vacuum angle; multiplies no row before or after; abelian and total-derivative after |

## Further Reading

- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html)
- [The Audit Above $M_{\mathrm{VR}}$](the-audit-above-m-c-every-constant-against-every-piece.html)
- [The Coefficients Above $M_{\mathrm{VR}}$](the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row.html)
- [The Free Parts Above $M_{\mathrm{VR}}$](the-free-parts-above-m-c-three-kinetic-terms-one-derivative-and-one-coupling.html)
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html)
- [The Field Equations of the Case With No Force](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html)
- [The Fluid Equations of the Case With No Force](the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities.html)
