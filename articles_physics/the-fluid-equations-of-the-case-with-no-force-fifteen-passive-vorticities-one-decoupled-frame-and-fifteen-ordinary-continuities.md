# __The Fluid Equations of the Case With No Force: Fifteen Passive Vorticities, One Decoupled Frame and Fifteen Ordinary Continuities__

----> <a href="../articles_physics_simplified/the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The $\mathrm{SU}(4)$ fluid article](su4-fluid-equations-from-the-primordial-action.html) reads the action above VR as one fluid: fifteen vorticity potentials, a four-component condensate whose frame is the velocity, and one covariant continuity whose ordinary version fails. **What happens to that fluid when the coupling is set to zero?**

**Two notations, fixed once.** $\vec E_{a}$ is the electric field of the fifteen connections, $E_{a,\imath}=F_{a,\imath t}$, and $\partial\!\cdot\!X_{a}\equiv\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}X_{a,\imath}$ is the weighted divergence of the parent's conventions — the same contraction with $D_{\imath}$ in place of $\partial_{\imath}$ when it carries a $D$. **Nothing else is notation that the parent does not already fix.**

**The answer, in one table.** The sections below unpack these seven rows; each carries its own two-column table, so the substitution can be read down one side of the page.

**Two rows carry a caveat that is stated in full later and should not be lost here.** *Continuity* and *charges* are exact for the **condensate**; for the **source** they hold only as far as the Yukawa is flavour-blind (§*The Charge That Returns*). **The table states the condensate's case, which is unconditional.**

| | parent, $g_{4}\ne0$ | this case, $g_{4}=0$ |
|---|---|---|
| **vorticity** | self-transporting, sourced, nonlinear | **passive**: linear, sourceless |
| **continuity** | covariant only; the ordinary version fails | **ordinary**, for the condensate's fifteen |
| **conserved charges** | none — no combination of currents closes | **fifteen** — the condensate's, and nothing gauges them |
| **frame velocity** | frame part $+$ connection part | **pure Maurer–Cartan** |
| **Gauss law** | **sourced, covariant**: $\sum_{\imath}\varepsilon_{\imath}D_{\imath}E_{a,\imath}=g_{4}j_{a,t}$ | **source-free, ordinary**: $\partial\!\cdot\!\vec E_{a}=0$ |
| **vector mass** | $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ | **zero, identically** |
| **sectors** | one fluid with two objects | **two** off the vacuum, **three** in it |

**Two rows of that table look contradictory and are not, so read them together.** *Conserved charges: none* sits one line above *Gauss law: sourced, covariant*, and the pairing is the parent's whole dilemma rather than an inconsistency: **the current exists and sources the field, and no combination of the currents closes** — which is precisely *a current and no charge*. **The two rows are the two halves of that sentence**: the Gauss law row says the source is there, and the conserved-charges row says the charge is not. **In the case both reverse together** — the source is gone from the Gauss law, and fifteen conservations appear — **so the pair becomes *charges and no gauge field*.** Neither row uses *charge* in the sense of the slogan.

**The thesis, in one sentence.** In the fluid chart the case with no force is the case with **no charge** — and *charge* there means one specific thing, the **connection's charge under itself**: the single object that made continuity covariant, Helmholtz fail, the vorticity transport non-trivial and the Gauss law sourced. Setting $g_{4}=0$ deletes it by a factor, **so four ordinary statements recover at once, and they recover because the thing they were about has gone.**

**That is a distinction between *source* and *charge*, and it is not the last one needed.** There is a second, between two senses of *charge* itself, and the slogan uses only the first of those. Separating them here is not pedantry: the headline result is about the second, and without the distinction the slogan reads as a contradiction of it.

| sense of *charge* | what it is | at $g_{4}=0$ |
|---|---|---|
| **the connection's charge under itself** | the gauge field carrying the gauge charge — the non-abelian self-coupling | **deleted**; this is what the slogan denies |
| **the matter's conserved charges** | quantities conserving *ordinarily*, integrable over a slice | **fifteen appear**, where the parent had none |

**The slogan is about the first row; the article's main result is about the second.** They do not contradict, and the relation between them is the argument: **the self-charge is precisely what made the matter's charges impossible, so deleting the one is what lets the other exist.**

**Why it is a reversal and not a degeneration.** A stronger coupling gives a richer fluid; a vanishing coupling should give a poorer one. **It gives a different one.** The vorticity stops stirring itself, four statements that failed come true, and fifteen conservations appear where the parent proved none could exist. **Nothing got weaker; the fluid stopped interacting with itself.**

**Scope, because every sentence below depends on it.** This article is **above VR only**. $M_{\mathrm{VR}}$ is the energy of *Biquaternion Universe Vacuum Restructuring (VR)*; above it the group is $\mathrm{SU}(4)$ and the vacuum is $\Xi=0$. **Nothing here is evaluated at a condensate**, and the below-VR illustrations the parent article borrows — the four densities, the six heavy vectors, the six eaten directions — have no counterpart here, because at $g_{4}=0$ the stratification they describe costs nothing at all (§*The Constraint, and the Mass That Was Never There*).

**Position.** Third and last article of *Biquaternion Universe Primordial Model Force-Free*: [the action](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html) sets the constant, [the field equations](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html) solves it, and this article reads the solutions as a fluid. **Its parent is the $\mathrm{SU}(4)$ fluid article, and most of what follows is that article with $g_{4}=0$ substituted** — the vorticity equation, the constraint, the frame, the label chart. **Two results are not substitutions and could not have been guessed from the parent: the count of charges goes from none to fifteen, and the count of topological invariants from one to fifteen.** Both are consequences of the same vanished term, and both are stated as results rather than as rewritings.

**What is not claimed.** That this is a hydrodynamic limit, or that "Euler equation" names anything but the Yang–Mills equation. **The parent's scare quotes are inherited unchanged**: the velocity is an internal frame derivative on the fibre, the fluid lives *on* the base and not in it, and there is no material derivative $d/ds$ to write.

## The Two Substitutions, and the One Term They Delete

**Setting $g_{4}=0$ does exactly two things.** Everything else in the article follows from these two lines.

1. **Covariant derivative $\to$ ordinary derivative**, $D_{\imath}\to\partial_{\imath}$ — and the curvature with it, $F=\mathrm{d}A-ig_{4}[A,A]\to\mathrm{d}A$, **since $F$ is built from $D$ and nothing else.**
2. **The coupling in front of the source is set to zero.** The current $j$ is untouched — indeed the article's main result is that it survives — and what vanishes is $g_{4}j$.

**What survives untouched** — and this list is why the case is a case rather than a truncation:

| piece | changes? | why |
|---|---|---|
| the potential $V$ | **no** | built from invariants, never contained $g_{4}$ |
| the Yukawa block | **no** | carries $y,y'$ and not $g_{4}$ |
| the frame $U_{\mathrm{frm}}$ | **no** | a decomposition of $\Xi$, not a coupling |
| the label chart | **no** | four eigenvalues, four pressures, three sound speeds |
| the fifteen curvatures | **yes** | $F=\mathrm{d}A$ instead of $\mathrm{d}A-ig_{4}[A,A]$ |
| the source **term** in the field equations | **yes** | its coefficient $g_{4}$ vanishes; **the current $j$ is untouched** |

**The one term that dies, and it dies everywhere at once.** Wherever the parent writes a failure of an ordinary statement, the failure has the same shape:

$$
-g_{4}\,f_{abc}\sum_{\imath}\varepsilon_{\imath}\,A_{b,\imath}\,X_{c,\imath\jmath},
\qquad X\in\{F,\,j\},
$$

**the connection contracted with the object it transports, in the adjoint representation, with one real coefficient.** At $g_{4}=0$ it is zero for every $X$ and every field configuration — **not small, not approximately zero, and not removable by a gauge choice: absent, because a factor is absent.**

**Four statements, one term.** The table is the article's spine; every later section is one row of it.

| statement | parent's ordinary version | at $g_{4}=0$ |
|---|---|---|
| continuity | $\partial\!\cdot\!j_{a}=-g_{4}f_{abc}A_{b}j_{c}\ne0$ | $\partial\!\cdot\!j_{a}\propto\bar\xi[\mathbb M,t_{a}]\xi$ |
| Helmholtz (Bianchi) | the $\partial$-cyclic sum is $-g_{4}f_{abc}A_{b}F_{c}$, cyclically | $\mathrm{d}F_{a}=0$ exactly |
| vorticity transport | $\partial\!\cdot\!F_{a}=-g_{4}f_{abc}A_{b}F_{c}+g_{4}j_{a}$ | $\partial\!\cdot\!F_{a}=0$ |
| Gauss law | $\partial\!\cdot\!\vec E_{a}=-g_{4}f_{abc}A_{b,\imath}E_{c,\imath}+g_{4}j_{a,t}$ | $\partial\!\cdot\!\vec E_{a}=0$ |

**Every entry in the middle column carries the same object**, $-g_{4}f_{abc}A_{b}X_{c}$ with $X\in\{j,\,F,\,\vec E\}$, contracted divergently in the first, third and fourth rows and cyclically in the second — **which is why the table is written in structure-constant form: the identity is a statement about the coefficient, and here the coefficient is visibly the same real number in all four rows.** Read in commutator form the same term is $+i g_{4}[\cdot,\cdot]$, the $i$ belonging to the bracket and to nothing else (parent's Appendix A).

**The continuity row is the only one carrying the fermion caveat**: the residual shown is the source's, and it vanishes when $\mathbb M$ is flavour-blind. **So that row recovers unconditionally for the condensate and conditionally for the source; the other three carry no caveat at all.**

**Read the four rows as one equation at four index ranges.** Continuity is the divergence of the current; transport is the divergence of the curvature; the Gauss law is transport's temporal component; Helmholtz is the same term contracted cyclically instead of divergently. **So the rows are not four coincidences — they are one object counted four ways**, which is why they fail together and recover together.

**The fourth row is the third at $\jmath=t$, and that is where its self-interaction term comes from.** Setting $\jmath=t$ in the third row gives the fourth verbatim — the commutator is present in the Gauss law because it is present in the transport, and **a Gauss law written $\partial\!\cdot\!\vec E_{a}=g_{4}j_{a,t}$ alone would be a row of this table that is not the temporal component of the row above it.** The parent's constraint is the covariant one, $\sum_{\imath}\varepsilon_{\imath}D_{\imath}E_{a,\imath}=g_{4}j_{a,t}$, and the case's is doubly simplified: **the source goes and the covariant divergence becomes an ordinary one** — one half from each of the two substitutions, which is why this row is the clearest place to see that there are only two.

**The row's right-hand side is the source, so what the constraint loses is not a term but its source.** What survives is the statement that the electric field is transverse — **which is what a Gauss law becomes when there is nothing left to source it.** The number of constraints does not change; only their content does (§*The Constraint*).

**What this means in fluid language, stated before it is used.** The parent's single failure is *exchange*: the fluid carries the charge it responds to, so it transports its own vorticity and its own current. **At $g_{4}=0$ there is no charge to carry, and the exchange stops being approximately zero and becomes structurally zero.**

## What the Vanishing Means: Four Readings of One Factor

**The sentence to be unpacked.** *One factor deletes one object and repairs four statements.* That is compact enough to be read as bookkeeping, and it is not: it says what a charge is in this corpus, what kind of zero $g_{4}=0$ is, and how a conservation law can survive the removal of the thing that made it fail.

**The four readings, and what each establishes:**

| reading | the question it answers | the answer |
|---|---|---|
| **1. a charge is a closed combination** | what *is* a charge, operationally? | an ordinarily conserved combination — which is a condition on a divergence |
| **2. the zero is structural** | is this a cancellation or a deletion? | a deletion: a factor, not a balance |
| **3. the mechanism inverts** | did the failure shrink? | no — it lost its subject |
| **4. conservation leaves the dynamics** | what does the fluid lose? | the loop between what is conserved and what moves |

### Reading one: a charge is a closed combination

**The definition, and it is operational rather than verbal.** A charge is a density that can be integrated over a spacelike slice and returns a constant, so a charge is an *ordinarily* conserved combination of the fifteen currents:

$$
Q[c]=\int_{\Sigma}\sum_{a}c_{a}\,j_{a}^{t}\,d^{3}r,
\qquad
\frac{dQ[c]}{dt}=0
\iff
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\Bigl(\sum_{a}c_{a}\,j_{a,\imath}\Bigr)=0 .
$$

**The word *ordinarily* is the whole content.** Covariant conservation is automatic and is not by itself a charge: the covariant statement is precisely what makes the ordinary one fail, because $\sum_{\imath}\varepsilon_{\imath}D_{\imath} j_{\imath}=0$ reads $\partial\!\cdot\!j=i g_{4}[A,j]$, and the right-hand side is not zero — in components $-g_{4}f_{abc}A_{b}j_{c}$ — the one term of §*The Two Substitutions* with $X=j$.

**So the two slogans are one integral at two values.** *A current and no charge* and *fifteen charges and no gauge field* are not two moods of one fact; **they are the two values of the display above.**

### Reading two: the zero is structural, not tuned

**A term can be absent in two ways, and they are different physics.**

| kind of zero | survives what? | can it be deleted? |
|---|---|---|
| a coefficient set to zero | every field, every background, every gauge | **yes** — it is absent |
| two finite pieces cancelling | only the configuration it was arranged for | no — it must be re-tuned |

**$g_{4}=0$ is the first kind**, which is why the term may be *deleted* in the parent's displays rather than *neglected* in them, with no residual and no error estimate.

**And the simultaneity is itself the evidence.** A tuned cancellation would repair the one statement it was arranged for and leave the others failing. **Four statements cannot be repaired by one cancellation unless the four failures are one term** — and §*The Two Substitutions* shows that they are.

**The corollary is a negative statement about experiment.** Inside the case no measurement reveals the missing term, **because there is no small parameter to expand in**: the coupling is not small, it is zero, so **the effect is not small — it is absent.**

### Reading three: the mechanism of conservation inverts

$$
\underbrace{\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} j_{a,\imath}=-g_{4}\,f_{abc}\,\sum_{\imath}\varepsilon_{\imath}A_{b,\imath}\,j_{c,\imath}}_{\text{covariant only: a current and no charge}}
\qquad\longrightarrow\qquad
\underbrace{\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} j_{a,\imath}=0}_{\text{ordinary: fifteen charges}}
$$

**Read the arrow as a change of subject, not a change of size.**

| | parent | case |
|---|---|---|
| what the divergence equals | a transport term | zero |
| what the fluid does with its charge | carries it and cannot hold it | holds it and cannot spend it |
| what changed | — | a gauge field no longer stands between the current and its divergence |

**A coefficient count would say the failure got smaller. The failure did not get smaller — it lost its subject.** That is why the result is sharper than a count of terms.

### Reading four: what the fluid loses, and what it cannot lose

**A fluid's conservation laws normally feed its own dynamics.** Mass conservation is the continuity equation; continuity constrains the velocity; the velocity carries the vorticity; and the loop closes.

**Here the loop is cut in two places at once:**

- the fifteen conservation laws are about the **matter** and constrain nothing that moves;
- the vorticity is **sourceless**, so nothing that is conserved stirs it.

**So the sharp statement is not *the fluid conserves more* but *the fluid's conservation laws have left its dynamics*.** That is what *no force* means at the level of the equations: **not that the forces became weak, but that the bookkeeping of what is conserved has been separated from the bookkeeping of what moves.**

**And the fifteen charges are not free parameters — each rests on a structural fact that could fail.**

| charge | rests on | fails if |
|---|---|---|
| scalar, fifteen | $\nabla_{\Xi}V$ is a polynomial in $\Xi$, hence commutes with it | $V$ contains a term like $\operatorname{tr}(M\Xi)$ for fixed $M$ |
| fermionic, fifteen | $\mathbb M$ commutes with the generators | the Yukawa is not flavour-blind |

**Two constraints on the matter sector, each falsifiable inside the case, and neither a consequence of the gauge sector's absence.**

**The whole of the four readings, in one line.** $g_{4}=0$ does not weaken the fluid's forces; **it removes the field that could be acted on**, and with it the transport that made four ordinary statements fail, the mass that made splitting heavy, and the distinction between a current and a charge.

## The Vorticity Equation: Fifteen Free Fields

**The equation, and the whole of it.**

$$
\sum_{\imath}\varepsilon_{\imath}\,\partial_{\imath}F_{a,\imath\jmath}=0,
\qquad a=1,\dots,15,
\qquad F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}.
$$

**Five properties, and each is the negation of a property the parent had.**

| property | at $g_{4}\ne0$ | at $g_{4}=0$ |
|---|---|---|
| linearity | nonlinear, through $[A,F]$ | **linear** |
| self-transport | vorticity advected by the flow | **none** — it does not stir itself |
| sourcing | $+g_{4}j_{a}$ | **sourceless** |
| superposition | fails at order $g_{4}$ | **exact at any amplitude** |
| label degeneracy | the free operator is blind to $a$; the **interaction and the source** distinguish the labels | **exact** — the whole equation is label-blind |

**One row needs care, and it is the last.** At either value of $g_{4}$ the free kinetic operator is the same for all fifteen labels — $\varepsilon\partial\partial$ carries no $a$ — so what the structure constants break at $g_{4}\ne0$ is the *interaction*, helped by a source that is label-dependent too. **At $g_{4}=0$ neither survives, and the equation is label-blind in every one of its terms.** That is the sense in which the degeneracy is exact, and it is stronger than "the same kinetic term".

**The word for the resulting object is *passive*, and it is meant precisely.** A passive field is one that neither stirs nor is stirred:

- it obeys a **linear** equation;
- it appears on the right-hand side of **no other equation**;
- and **no other field** appears on the right-hand side of its own.

**In the parent article nothing was passive** — the vorticity transported itself, the source stirred it, and the flow felt it through $\Omega$. **Here all three couplings go at once**, and the reason is the same factor in each.

**Vortex lines, and how far *rigid* goes.** $\mathrm{d}F_{a}=0$ holds exactly, so the vortex lines of each label cannot end; and the equation being linear, **no term amplifies the vorticity** — the stretching that in an ordinary fluid concentrates it is present in the parent as the $[A,F]$ transport, and it is absent here. **What that says and does not say**: a single plane-wave mode carries a pattern that translates at the wave speed, but a general solution is a superposition, **so the lines of a general field are not rigid — they are superposable**, which is both the stronger statement and the correct one. **Nothing stirs the vorticity on its own behalf, and nothing else stirs it either.**

**The fifteen are one field read fifteen times.** Nothing in the equation refers to $a$; the labels differ by no coefficient, no mass and no coupling. **So a solution of the prototype is a solution fifteen times over** — the same statement [the action article](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html) makes for the equations, restated as a statement about the fluid: **fifteen vorticities that are one vorticity counted fifteen times.**

**The mode count, which does not move.**

| | parent | case |
|---|---|---|
| transverse fields | $15$ | $15$ |
| polarisations each | $2$ | $2$ |
| **total** | **$30$** | **$30$** |

**The agreement is the check that nothing was eaten**: at $g_{4}=0$ no direction acquires a mass, so no scalar is consumed and no third polarisation appears. **The count is invariant under the substitution; the reason for it is not.**

## The Charge That Returns, and the Source That Decides

**The parent's negative result, in one line.** Above VR there is a current and no charge: if a combination $\sum_{a}c_{a}j_{a,\imath}$ were ordinarily conserved, its failure term $-g_{4}\sum c_{a}f_{abc}A_{b}j_{c}$ would have to vanish for every field, so $\sum_{a}c_{a}f_{abc}=0$ for every pair, so $\sum_{a}c_{a}t_{a}$ would be central — **and $\mathfrak{su}(4)$ is simple, so no such combination exists.**

**At $g_{4}=0$ the answer reverses, and the reason is *not* that the algebra changed.** $\mathfrak{su}(4)$ is still simple, the generators still do not commute, and the currents still transform in its adjoint; **what vanished is the field that carried them.** The parent's failure term is proportional to $A$, so with no $A$ in the equation the structure constants have nothing left to multiply:

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} j_{a,\imath}=-g_{4}f_{abc}\sum_{\imath}\varepsilon_{\imath}A_{b,\imath}j_{c,\imath}
\qquad\longrightarrow\qquad
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} j_{a,\imath}=0 .
$$

**So the condition the parent needed — $\sum_{a}c_{a}f_{abc}=0$ for every pair — is never imposed**, because the term it constrained is gone rather than satisfied. Fifteen currents close separately, and every linear combination closes with them: **fifteen conserved charges where there were none, and no privileged basis among them.**

**The count is fifteen, not sixteen.** $U(4)$ has sixteen generators, so the number needs a reason:

| step | fact |
|---|---|
| the symmetry of the scalar sector | $\Xi\mapsto U\Xi U^{\dagger}$, $U\in\mathrm{U}(4)$ |
| the centre's action | $e^{i\alpha}\Xi e^{-i\alpha}=\Xi$ — **trivial** |
| the faithful group | $\mathrm{PU}(4)=\mathrm{U}(4)/\mathrm{U}(1)$ |
| the sixteenth current | $[\mathbb 1,\Xi]=0$, so it vanishes identically |

**Fifteen is the count of what a Hermitian matrix can be charged under, not the dimension of $U(4)$.**

**The proof, and it has to come from the matter sector.** At $g_{4}=0$ the covariant-divergence argument is degenerate — contracting $\partial\!\cdot\!F_{a}=0$ with $\partial$ returns $0=0$ and says nothing about $j$. **So the conservation is computed from the currents themselves:**

| current | expression | divergence | closes? |
|---|---|---|---|
| **scalar** | $j_{\mathrm{sc},a}=2i\operatorname{tr}\bigl((\partial_{\imath}\Xi)[t_{a},\Xi]\bigr)$ | $2i\operatorname{tr}\bigl((\Box\Xi)[t_{a},\Xi]\bigr)+$ cyclic | **yes**, on shell, for any invariant $V$ |
| **fermion** | $\bar\xi\gamma_{\imath}t_{a}\xi$ | $\propto\bar\xi\,[\mathbb M(\Xi),t_{a}]\,\xi$ | **only if** $[\mathbb M,t_{a}]=0$ |

**The scalar row, in full.** The cyclic term vanishes by cyclicity of the trace; the first term vanishes **on shell**, because $\Box\Xi=-\tfrac12\nabla_{\Xi}V$ and $\nabla_{\Xi}V$ is a polynomial in $\Xi$ — the potential is built from the invariants $\operatorname{tr}\Xi^{n}$ — **so it commutes with $\Xi$ and the trace of its commutator is zero.** The fifteen scalar charges close exactly, for any potential the census admits, **and the invariance of the potential under $\Xi\mapsto U\Xi U^{\dagger}$ is the whole of the reason.**

**The fermion row, and it is a real constraint.** The commutator is the whole of the structure and the sign a convention, so the divergence vanishes only for generators commuting with the mass matrix. **With a flavour-blind Yukawa, $\mathbb M\propto\mathbb 1$ and all fifteen survive; with a general Yukawa matrix none does beyond the stabiliser of $y$ and $y'$.** **The fifteen charges return for the condensate, and the source decides whether they survive it.**

**Three consequences, in order of how easy they are to overread.**

1. **The charge is real and the gauge field is not.** Fifteen currents are ordinarily conserved, **and nothing is charged under them**, because the field that would respond carries the coupling that has been set to zero. **A conservation law with no gauge field on the other side of it** — the reverse of the parent's *a current and no charge*.
2. **Conservation is not conservation of anything the fluid transports.** The parent's charge failed because the fluid carried it; here it is conserved because the fluid does not touch it. **The mechanism inverted along with the result**, which is why the count alone would mislead.
3. **And it is on shell.** Both halves close only after the matter equations are used, exactly as the parent's covariant continuity did. **Nothing here is an off-shell identity.**

## Helmholtz, Restored in the Ordinary Sense

**The identity that failed is now an identity.** The parent's ordinary Bianchi statement carries $-g_{4}f_{abc}$ times the cyclic sum of $A_{b}F_{c}$; **at $g_{4}=0$ the right-hand side is zero and the cyclic sum of ordinary derivatives vanishes identically**, for each of the fifteen.

**Two of Helmholtz's statements follow, and the third does not.**

| statement | status at $g_{4}=0$ | why |
|---|---|---|
| vortex lines do not end | **holds** (away from sources) | $F_{a}$ is a curl of a potential |
| circulation is conserved | **holds** | the transport that changed it is deleted |
| the loop is the fluid's own | **fails** — and fails worse | $\Omega$ has no connection part left to relate them |

**The first row comes with a topological caveat.** A field that is globally an exact two-form is the curl of a potential, and its lines are closed or run to infinity; but on a region with nontrivial second cohomology a closed $F_{a}$ need not be exact, and a monopole configuration — admitted here, since each field is free — has field-strength lines that terminate on the singularity. **The identity is local and holds away from sources; the case forbids no source, because no field is charged.**

**The third row is the one $g_{4}=0$ makes worse rather than better.** The parent's circulation changed by the connection's transport; that transport is gone, so circulation is conserved — **but the vorticity is now built from a field that has nothing whatever to do with the flow.** **The vorticity's lines are conserved and they are not the fluid's lines** — and at $g_{4}=0$ they are not even coupled to them.

**The helicity, and the one count that goes up.** $\theta_{4}\operatorname{tr}(\mathbb{F}\wedge\mathbb{F})$ becomes, at $g_{4}=0$, the sum of fifteen abelian Chern–Simons total derivatives, $\sum_{a}\theta_{4}\,\mathrm{d}(A_{a}\wedge\mathrm{d}A_{a})$.

| | parent | case |
|---|---|---|
| topological invariants | $1$ (non-abelian instanton number) | $15$ (abelian linkings) |
| coefficients | $1$ ($\theta_{4}$) | $1$ ($\theta_{4}$) |
| enters an equation? | no | no |

**The identification is an identification, not a derivation.** That $\theta_{4}\operatorname{tr}(\mathbb{F}\wedge\mathbb{F})$ *is* the fluid's helicity is carried over from the parent, which labels it the same way; no derivation of that reading is offered here or there. **What is derived, and all this article uses, is narrower**: the term is a total derivative, it therefore enters no equation, and at $g_{4}=0$ it splits into fifteen abelian Chern–Simons terms.

**Fifteen invariants, one parameter.** The fifteen are independent *as functionals* — each is the integral of its own $A_{a}\wedge\mathrm{d}A_{a}$ — but they share the one coefficient, so what the action fixes is their sum and not fifteen separate couplings.

## The Frame Leaves the Connection

**The velocity, before and after.**

$$
\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}\partial_{\imath}U_{\mathrm{frm}}-i\,g_{4}\,U_{\mathrm{frm}}^{\dagger}A_{\imath}U_{\mathrm{frm}}
\qquad\longrightarrow\qquad
\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}\partial_{\imath}U_{\mathrm{frm}} .
$$

**Two statements follow, and the second is the article's sharpest.**

**One: the flow is now pure Maurer–Cartan.**

| property | at $g_{4}=0$ |
|---|---|
| expression | the frame's own logarithmic derivative |
| Hermiticity | anti-Hermitian, $\mathfrak{u}(4)$-valued |
| depends on $A$? | **no** |
| physical parameters | still $12$, a section of $\mathrm{U}(4)/\mathrm{U}(1)^{4}$ |

**The frame has simply stopped being coupled to anything** — it keeps its velocity and loses its connection.

**Two: the parent's two objects become two non-interacting fluids.** The parent's mark was that velocity and vorticity come from different fields and the *coupling* relates them. At $g_{4}=0$:

| equation | contains |
|---|---|
| the vorticity equation | no $\Xi$ |
| the condensate equation | no $A$ |
| the frame's equation | no $A$ |

**So the fluid of this case is two fluids — a fifteen-fold free vorticity field and a self-interacting condensate — that happen to be written in one action.**

**The centrifugal term survives, and it is now the frame's alone.** In the eigenvalue chart the label equation carries

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}\rho_{k}
=-\tfrac12\frac{\partial V}{\partial\rho_{k}}
+2\sum_{l\ne k}\bigl(\rho_{k}-\rho_{l}\bigr)\sum_{\imath}\varepsilon_{\imath}\bigl|\Omega_{\imath,kl}\bigr|^{2},
$$

**unchanged in form**, but with $\Omega$ evaluated at $g_{4}=0$: **the labels are still pushed apart where the frame twists and the splitting is largest, and they no longer feel the connection at all.** The identity direction is still invisible, still because the weight vanishes at $k=l$ — and now there is no second reason to check, because the connection's diagonal contribution no longer exists.

**The frame's own equation is the off-diagonal projection of the matrix equation** of [the field equations article](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html), **and at $g_{4}=0$ that projection is free of $A$ by inspection.** The frame remains dynamical — it is not an algebraic constraint and never was — and it is now dynamical with no connection to respond to.

**"One force" becomes "no force", and the phrase's content has to be restated rather than repeated.** The parent says $g_{4}$ appears twice in the fluid — in the commutator inside $\mathbb{F}$ and in the $\Omega$ of the frame — and that the identity of the two appearances is the whole content of *one force*.

| | parent | case |
|---|---|---|
| the two appearances | $g_{4}$ and $g_{4}$ | $0$ and $0$ |
| the identity of the two | a constraint on the theory | **vacuous** |
| what it rules out | an abelian limit at finite $g_{4}$ | nothing |

**This is weaker than the parent's statement and should be reported as weaker** — the phrase survives as an identity of values, not as a constraint on the theory.

## The Constraint, and the Mass That Was Never There

**The Gauss law is now source-free.**

$$
\sum_{\imath}\varepsilon_{\imath}\,\partial_{\imath}F_{a,\imath t}=0
\qquad\Longleftrightarrow\qquad
\partial\!\cdot\!\vec E_{a}=0,
\qquad a=1,\dots,15 .
$$

| | parent | case |
|---|---|---|
| number of constraints | $15$ | $15$ |
| first class? | yes | yes |
| canonical pairs removed | $15$ | $15$ |
| transverse modes | $30$ | $30$ |
| **what it sets** | the **covariant** divergence of $\vec E$ **to the charge** | the **ordinary** divergence of $\vec E$ **to zero** |

**The count of constraints is unchanged, and that is why the mode count is unchanged.** What changed is what the constraint *says*, and it changed twice: **the right-hand side goes to zero, and the covariant divergence becomes an ordinary one.** So the field's longitudinal part is set to zero rather than to the charge, and it is set there by the unadorned divergence — both halves are consequences of the same vanishing factor.

**And this is where the fluid statement must be made carefully, because the obvious reading is wrong.** It is tempting to say the fluid has become incompressible. **It has not.**

| claim | true? | why |
|---|---|---|
| the fluid is incompressible | **no** | the divergence set to zero is $\vec E$'s, not the velocity's |
| $\vec E$ is the velocity | **no** | it is the momentum conjugate to $A$ |
| the Gauss law constrains $\partial\!\cdot\!\Omega$ | **no** | the frame's second-order equation may, but that is dynamics |
| $\partial\!\cdot\!\vec A=0$ is a consequence | **no** | it remains a gauge choice |

**The parent's distinction survives the case**: a fluid can be *charge-constrained* without being *incompressible*, and what disappears here is the charge — so **the constraint loses its source and the compressibility of the flow is exactly as unconstrained as it was.** That is the parent's point that no mass term sets a divergence to zero.

**The mass-like coefficient is the sharpest statement of the case, and it is identically zero.**

$$
m^{2}_{(k,l)}=g_{4}^{2}\bigl(\rho_{k}-\rho_{l}\bigr)^{2}.
$$

| | value |
|---|---|
| at $g_{4}=0$, symmetric background | $0$ |
| at $g_{4}=0$, **any** background | $0$ |
| at $g_{4}=0$, **any** splitting | $0$ |
| what carried the mass | $g_{4}^{2}$, not the splitting |

**No amount of stratification can make a vector heavy when the charge is zero.** That is the fluid statement of the sibling article's *no Proca equation*, and the two are the same computation read at two levels: **the mass was never in the splitting; it was in $g_{4}^{2}$ times the splitting.**

**The baroclinic torque still vanishes, and for the parent's reason.** The potential carries no derivative and $p_{k}=\partial V/\partial\rho_{k}$ depends on the labels alone, **so the pressure gradient and the label gradient are parallel in each label's own pair — and their cross product, which is the torque, is zero.** **At $g_{4}=0$ the question is doubly moot**: the vorticity is not generated by the condensate, and now it is not generated by anything else either.

## What the Fluid Is Not

**Five readings that the article refuses, each with its reason.**

| tempting reading | verdict | reason |
|---|---|---|
| a weak-coupling limit | **no** | the local gauge group is $[U(1)]^{15}$ at the value, and no power series reproduces that |
| an incompressible fluid | **no** | the constrained divergence is the field's, not the velocity's |
| a fluid with a charge it can use | **no** | the charges are conserved and inert — nothing is gauged |
| three decoupled fluids | **no, two** — or three in the vacuum | the condensate and the source keep their Yukawa |
| a fluid with an Euler equation | **no** — still shorthand | the velocity is internal and there is no material derivative |

**The first row, in one line.** A limit takes $g_{4}\to0$ along a trajectory and keeps a leading term; **this is the value**, and the difference is *not* in the structure constants — **those are unchanged, and that is the point** — but in what they multiply: at $g_{4}=0$ the gauge transformations commute and the local group is $[U(1)]^{15}$. **No power series in $g_{4}$ reproduces that**, because every finite order still acts non-abelianly. **So nothing here is a leading-order approximation to the parent's fluid** — it is a different fluid, reached by a substitution and not by a truncation.

**The fourth row needs the caveat stated.** The connections decouple from everything, but the condensate and the source do not decouple from each other: **the Yukawa survives** (§*The Condensate and the Source Keep Their Coupling*), so the split is two off the vacuum. **In the vacuum the fermions go free as well, and the count becomes three.**

**And the names still do not apply.** "Euler equation" remains shorthand for the Yang–Mills equation and keeps its scare quotes; **Helmholtz's theorems are statements about a vorticity that is not the velocity's curl**, as the parent says and as $g_{4}=0$ makes more acute rather than less.

## The Condensate and the Source Keep Their Coupling

**One sector is untouched, and saying which one is the article's scope check.** $V$ is the same six-term truncation with the same six constants; the invariants are the same. **So the following survive entire, with no substitution made:**

| quantity | value | changed by $g_{4}=0$? |
|---|---|---|
| the potential | the six-term truncation | no |
| the equation of state | $V(\rho_{1},\dots,\rho_{4})$ | no |
| the pressures | four, $\partial V/\partial\rho_{k}$ | no |
| the sound speeds | three, one doubly degenerate | no |
| the mixing angle | one | no |

**The label chart is the one place in the case where the fluid keeps its full content**, and it keeps it because the potential never contained $g_{4}$.

**The source stays attached to the condensate through the Yukawa block, and detached from the vorticity.**

| sector | couples to | at $g_{4}=0$ |
|---|---|---|
| fifteen vorticities | nothing | free, linear, passive |
| condensate, sixteen real scalars | itself (quartic) and the source (Yukawa) | unchanged |
| sixteen Weyl fields | the condensate (Yukawa) | free in the vacuum, coupled off it |

**The middle row is why this is a case and not a truncation.** Setting $g_{4}=0$ would be a much poorer theory if it also removed the potential; **it removes exactly one thing — the coupling — and the fluid keeps its equation of state, its stratification and its source.**

**And the source is massless in the vacuum**, as the sibling article shows: $\mathbb M(0)=0$, so above VR the fermions are free even though the Yukawa is not zero.

| where | sectors |
|---|---|
| off the vacuum | **two** — {connections} and {condensate $+$ source} |
| in the vacuum | **three** — connections, condensate, source |

**The primary split is always two, {the fifteen connections} against {everything else}; in the vacuum that second block splits again.** The count of sectors is two off the vacuum and three in it, and what makes the difference is the mass matrix alone.

## Objections

**The five strongest objections, with their short answers; the arguments follow.**

| objection | short answer |
|---|---|
| "this is the free theory, so of course everything is conserved" | the **gauge** sector is free; the matter sector is not |
| "the charges are unobservable, so the result is empty" | unobservable, yes; empty, no — that **is** the content |
| "$U(4)$ has sixteen generators" | the centre acts trivially; **fifteen** act |
| "a zero coupling is a degenerate point" | answered in [the action article](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html) |
| "with the frame decoupled there is nothing flowing" | the frame keeps twelve parameters and a second-order equation |

**"This is the free theory, so of course everything is conserved."** The gauge sector is free; the matter sector is not. The quartic is present, the Yukawa is present, and the scalar equation is nonlinear. **The fifteen scalar charges are conserved because the potential is a function of invariants — a constraint on a nonzero potential, not the absence of one.** Setting the quartics to zero would weaken the statement rather than strengthen it, since the charge would then rest on the free Lagrangian's symmetry alone.

**"If nothing is charged under the fifteen, the charges are unobservable and the result is empty."** Correct on the first half, and it is the content rather than an objection to it. **The parent's claim is that above VR there is a current and no charge; this article supplies the complementary half — charges exist, and nothing gauges them.** Observability is a below-VR question, and everything here is above VR only.

**"$U(4)$ has sixteen generators, so the count should be sixteen."** The centre acts trivially on $\Xi$, since $e^{i\alpha}\Xi e^{-i\alpha}=\Xi$, so the faithful group is $\mathrm{PU}(4)$; and the sixteenth current vanishes identically for any Hermitian $\Xi$. **Fifteen is the count of what a Hermitian matrix can be charged under, not the dimension of $U(4)$** — §*The Charge That Returns* computes the vanishing.

**"A zero coupling is a degenerate point, so this is the theory's limit and not a theory."** [The action article](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html) answers this and the answer is not repeated here: **at the value the gauge transformations commute and no power series in $g_{4}$ reproduces that**, since every finite order still carries the non-abelian structure. **That argument is what files this as a case; this article only adds that the fluid's exhibits — passive vorticity, fifteen inert charges — are the same fact seen from the chart.**

**"With the frame decoupled, the fluid language is empty — there is nothing flowing."** The frame keeps twelve parameters and a second-order equation, the centrifugal drive survives in the label equation, and the label chart with its equation of state survives entire. **What is gone is the coupling, not the flow.**

## The Counts

**The whole article, as a table.**

| quantity | parent, $g_{4}\ne0$ | this case, $g_{4}=0$ |
|---|---|---|
| vorticity equations | $15$, nonlinear, self-transporting | $15$, linear, passive |
| constraints | $15$ Gauss laws, **sourced** | $15$ Gauss laws, **source-free** |
| physical gauge modes | $30$ | $30$ |
| ordinarily conserved currents | **none** (simple algebra) | $15$ for the condensate; the source's depend on $y,y'$ |
| topological invariants | $1$ (non-abelian instanton number) | $15$ (abelian linkings) |
| coupling constants | $15$ | $14$ |
| condensate | $16$ real, coupled to $A$ through $\Omega$ | $16$ real, $A$-free |
| source | rides the flow | free in the vacuum, Yukawa to $\Xi$ |
| mass of a split pair | $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ | $0$, identically |

**Which rows move, and why.**

| quantity | direction | the reason |
|---|---|---|
| self-transport | $1\to0$ | the term carries $A$ |
| charge count | $0\to15$ | the same term carries $A$ |
| vector mass | $\to0$ | it carries $g_{4}^{2}$ |
| coupling constants | $15\to14$ | one constant set to zero |
| modes | $30\to30$ | the constraint count is unchanged |
| invariants | $1\to15$ | non-abelian Chern–Simons becomes abelian |

**Everything that measured *exchange* collapses** — self-transport, the transport of the current, the constant that did the transporting, the mass that measured its strength. **Everything that measured *inventory* stays put or rises** — the modes stay at $30$, and the topological invariants go from one to fifteen.

**The case does not simplify what the fluid is made of; it simplifies what the fluid does to itself.**

## Checks

**Fourteen statements, each checkable from the displays above.**

| # | what is checked | result |
|---|---|---|
| 1 | only two substitutions | $D\to\partial$; the coefficient in front of the source; potential, Yukawa and label chart untouched, and the current itself survives |
| 2 | one term dies everywhere | $-g_{4}f_{abc}A_{b}X_{c}$ gives continuity, Helmholtz, transport and Gauss their ordinary form at once |
| 3 | the vorticity | linear, sourceless, superposable at any amplitude, fifteen-fold degenerate; $30$ modes |
| 4 | fifteen currents close | the parent's obstruction carried $A$; $\mathfrak{su}(4)$ is still simple and non-abelian |
| 5 | the scalar current | divergence $0$ on shell, for any potential built from invariants |
| 6 | the fermion current | divergence $\propto\bar\xi[\mathbb M,t_{a}]\xi$; zero only for a flavour-blind Yukawa |
| 7 | $\mathrm{d}F_{a}=0$ | lines do not end, circulation conserved; the loops are still not the flow's own |
| 8 | the helicity | fifteen abelian Chern–Simons total derivatives, one $\theta_{4}$, no equation affected |
| 9 | the frame | keeps its $12$ parameters, loses its coupling, keeps the centrifugal term |
| 10 | the constraint | fifteen first-class; no divergence condition on $\Omega$ is supplied in its place |
| 11 | the mass | $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}\equiv0$ — no Proca mass at any splitting |
| 12 | the sectors | two off the vacuum, three in it |
| 13 | fifteen and not sixteen | $\mathrm{PU}(4)$; $e^{i\alpha}\Xi e^{-i\alpha}=\Xi$ **identically**, so the centre's current vanishes identically and fifteen generators act |
| 14 | the charge is not a tautology | $[\nabla_{\Xi}V,\Xi]=0$ **identically**, because $\nabla_{\Xi}V$ is a polynomial in $\Xi$ whenever $V$ is built from its traces; a term that is *not* an invariant has no such reason and its commutator does not vanish |

## Summary

**One sentence.** The case with no force is, in the fluid chart, **the case with no charge** — the connection's charge under itself, which is what the four failures were about — and the identification is exact rather than rhetorical.

| | parent | case |
|---|---|---|
| what failed | four ordinary statements | **none of the four** |
| why it failed | the connection's charge under itself | — |
| the vorticity | self-transporting, sourced, nonlinear | **passive** |
| the charges | none | **fifteen** for the condensate, inert |
| the frame | frame $+$ connection | **pure Maurer–Cartan** |
| the vector mass | $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ | **zero, identically** |
| the equation of state | four pressures, three speeds | **unchanged** |

**What remains is a passive fifteen-fold vorticity.** Linear, sourceless, superposable at any amplitude, exactly degenerate across its labels, with vortex lines that superpose rather than stretch and fifteen topological invariants where the parent had one. **It is the only fluid object in the collection that neither stirs nor is stirred**, and that is a property of the value and not of an approximation to it.

**The charge returns, and it is inert.** Fifteen currents close where the parent proved none could, **because the premise that proof rested on — a gauge field standing between a current and its divergence — is what the substitution removes.** The algebra is unchanged: $\mathfrak{su}(4)$ is still simple, and the currents still form its adjoint. **They close for the condensate exactly, and for the source only as far as the Yukawa is flavour-blind**; and nothing is charged under them, so they constrain matter and feed no dynamics.

**The frame leaves the connection and keeps everything else.** $\Omega$ becomes the pure Maurer–Cartan form, the labels keep their centrifugal drive and lose the force that drove it, and **the mass that stratification would supply is identically zero — so no splitting can make a vector heavy.** The equation of state survives entire, which is why this is a case and not a truncation.

**The honest summary.** The fluid is not a weaker fluid, but its forces are not weak — they are **gone**, and the conservation laws it keeps are conserved because **nothing is charged under them**.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Omega_{\imath}$ | frame velocity; at $g_{4}=0$ the pure Maurer–Cartan form $U^{\dagger}_{\mathrm{frm}}\partial_{\imath}U_{\mathrm{frm}}$, anti-Hermitian, $16$ real components per $\imath$ |
| $j_{\mathrm{sc},a}$, $j_{a}$ | scalar current $2i\operatorname{tr}((\partial_{\imath}\Xi)[t_{a},\Xi])$, and the full current including the fermion bilinear |
| $-g_{4}f_{abc}A_{b}X_{c}$ | the exchange term; zero at $g_{4}=0$, and the single source of all four ordinary-statement failures |
| $m^{2}_{(k,l)}$ | $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$, the stratification stiffness; identically zero here |
| $\rho_{k}$ | the four eigenvalue labels of $\Xi$, $\rho_{1}\ge\dots\ge\rho_{4}$ |
| $\theta_{4}$ | coefficient of the helicity term; one constant, fifteen abelian invariants at $g_{4}=0$ |
| $Q[c]$ | $\int_{\Sigma}\sum_{a}c_{a}j_{a}^{t}$; a charge, and conserved exactly when $\partial\!\cdot\!(\sum_{a}c_{a}j_{a})=0$ ordinarily |
| $\mathrm{PU}(4)$ | the faithful symmetry of the scalar sector; $U(4)$ modulo its centre, which acts trivially on Hermitian $\Xi$ |
| $F_{a,\imath\jmath}$ | $\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}$; at $g_{4}=0$ the whole curvature |

## Further Reading

- [The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action](su4-fluid-equations-from-the-primordial-action.html)
- [The Particular Case With No Force](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html)
- [The Field Equations of the Case With No Force](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html)
- [Particular Cases and Approximations Above $M_{\mathrm{VR}}$](particular-cases-and-approximations-above-m-c-one-constant-inside-a-row-fourteen-rows-and-the-difference-from-a-regime.html)
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html)
