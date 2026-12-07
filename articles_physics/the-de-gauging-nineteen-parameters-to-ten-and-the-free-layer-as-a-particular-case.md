# __De-Gauging: Nineteen Parameters to Ten, and the Free Layer as a Particular Case__

----> <a href="../articles_physics_simplified/the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html) is the general case: forty-nine rows, fifty-three vertices, twenty folded row groups, five spin blocks, nineteen parameters. [The Approximation Lattice](../articles_internal/archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html) reaches its eight corners by moving six expansion coordinates, and every one of those moves preserves the parameter count. *Biquaternion Universe Standard Model Force-Free* is reached by a move of a different kind — de-gauging, every coupling set to zero along the one ray that holds the masses — and that move does not preserve the count. It takes nineteen parameters to ten. The free layer is therefore a particular case of the general display, and not a corner of the lattice beside it.

The general case has a name, and the name carries an order. The display is the dimension-four term of the SMEFT Lagrangian, so the sentence above is exact only once its order is printed: the free layer is a particular case of **SMEFT at its leading order**, reached by the ray from $\mathcal L^{(4)}$ and not from the tower. [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html) states why the order is load-bearing — the tower above dimension four is blind to the couplings, so the truncation has to be taken first — and this article uses that result without restating it. "Particular case of the general display" and "particular case of SMEFT" are the same claim at two levels of naming, and the second is the one a reader arriving from the SMEFT category needs.

**The answer.**

$$
\boxed{\;\kappa\to0\ \text{along}\ v\to\infty:\qquad 49\to29\ \text{rows},\quad 53\to0\ \text{vertices},\quad 20\to10\ \text{folded rows},\quad 5\to4\ \text{spin blocks},\quad 19\to10\ \text{parameters}\;}
$$

**The one-line statement.** Four of the eight lines survive, and they are the four free Lagrangian *types*. The display that the ray leaves is not yet the category — it keeps the Standard Model's field multiplicities — so the article closes the gap with two further steps that change no parameter.

**Why this article exists.** The lattice's six coordinates are *expansions*: a ratio is small, a series is truncated, an error is a power of the ratio. De-gauging is not an expansion. Nothing is small, no series is truncated, and the error is not a power — it is the size of the interaction one has chosen to call zero. A reader who has been told that every particular case is a corner of the lattice will therefore look for the free layer in the lattice and not find it, and the two ways out of that are the two errors this article exists to prevent: calling the free layer a ninth corner, which it is not, or calling it a different theory, which it is not either.

**What the article does.** It separates the two kinds of move (§*Two Kinds of Move*). It states the limit and shows that it is a ray and not a projection (§*The Move, and Why It Is a Ray*). It runs the ray over all forty-nine rows and prints what survives and at what rate (§*The Four Counts*). It writes the layer's Lagrangian, states what the ray leaves in it, and closes the remaining distance to the category by a field-content truncation and the dictionary (§*The Lagrangian of the Layer*). It identifies the survivors as the four free Lagrangian types line by line, and states the one line on which the correspondence is inclusion rather than identity (§*Four of the Eight Lines*). It reconciles the parameter count against the corpus's own trichotomy (§*Nineteen to Ten*). It composes the move with each of the eight corners (§*Composition With Each Corner*). And it states what the layer cannot do, and what its radius is (§*What the Layer Cannot Do*).

## Two Kinds of Move

The lattice's own invariant is the number nineteen. [The Approximation Lattice](../articles_internal/archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html) states the reason in one sentence: every corner is reached by *discarding* — a loop, a component, a derivative, a non-perturbative sector — and discarding is the only operation that keeps the parameter count at nineteen. Discarding removes *terms from a computation*, never *constants from the theory*. Case 2 drops the loop and keeps all nineteen. Case 4 drops the positron and keeps all nineteen. Case 6 drops the tower above dimension four and keeps all nineteen. That invariance is what makes the eight corners one theory studied eight ways.

A move that changes nineteen cannot be a corner of the structure nineteen defines. De-gauging sets couplings to zero, and a coupling is one of the nineteen. The move is therefore not a discard inside the theory but a change of the theory's parameter space, and the two kinds must be kept apart on the page and not only in the reader's head.

The two kinds, side by side.

| | Expansion coordinate | Specialisation |
|---|---|---|
| What it moves | a dimensionless ratio | a parameter's value |
| What it discards | terms of a series | a term of the Lagrangian |
| Its error | the first neglected term, a power of the ratio | the size of the coefficient set to zero |
| Its parameter count | nineteen, unchanged | changed |
| Its name in the lattice | a corner | not a corner |
| The corpus's instances | the six coordinates | de-gauging |

The six are not diminished by de-gauging. The lattice's arithmetic — six coordinates, eight corners, two pairs of limits that do not commute — is correct as it stands, and this article adds no coordinate to *it*. What it adds is the other axis, the one along which the general display is *specialised* rather than *expanded*, and the free layer is the point of that axis at the far end.

Why the free layer is the far end and not a middle value. A specialisation can be partial: one may set $\alpha_s$ to zero and keep $e$, and obtain a theory with electromagnetism and no strong force, which belongs to neither end. The free layer is the point at which *every* internal coupling is zero, and its own article states that as the definition: the category is the free layer of the series, "with every internal coupling set to zero." There is no further specialisation available along this axis, which is why the free layer is a face of the parameter space and not a point inside it.

## The Move, and Why It Is a Ray

The naive form, and why it fails. The broken phase's internal couplings are $g_s$, $e$ and $\theta_W$ — or, in the symmetric parametrisation, $g_s$, $g$ and $g_{\mathrm Y}$. Set them to zero and read the display: rows $1$–$4$ keep their quadratic curvatures, rows $13$–$24$ keep their kinetics, and every coupling-proportional row dies. That much is right.

What fails is the masses, and it fails because in this phase they are not independent. The corpus prints the four relations:

$$
M_W=\frac{gv}{2},\qquad M_Z=\frac{M_W}{\cos\theta_W},\qquad m_h=\sqrt{2\varpi_{\mathrm{cpl}}}\,v,\qquad m_f=\frac{y_f v}{\sqrt2}.
$$

At fixed $v$ and fixed $\varpi_{\mathrm{cpl}}$, sending the couplings to zero sends the masses to zero. The result is a *massless* free theory: free Maxwell, free Yang–Mills, free massless Dirac, free massless Klein–Gordon. That is not the free layer. The free layer has a free **Proca** equation and a free **massive** Dirac equation, and its own articles are built on $\nu_m=\frac{mc}{h}\neq0$ throughout.

So the limit is not a point but a ray. Send the couplings to zero *and* the vacuum value to infinity, at fixed masses:

$$
g,\;g_{\mathrm Y},\;y_f,\;\varpi_{\mathrm{cpl}}\longrightarrow0,
\qquad
v\longrightarrow\infty,
\qquad
\text{with}\quad gv,\quad y_fv,\quad \sqrt{\varpi_{\mathrm{cpl}}}\,v\ \ \text{held fixed}.
$$

Every coefficient of every interaction is then a ratio of a held mass to a runaway $v$, and every one of them vanishes. The two-vector rows $48$ and $49$ hold because their coefficients are $M_W^2$ and $M_Z^2$, not $g^2$. The fermion masses hold because $m_f=y_fv/\sqrt2$ is the held combination. The Higgs mass holds because $m_h=\sqrt2\varpi_{\mathrm{cpl}}^{1/2}v$ is held.

The order of $g$ and $v$ is the whole difference, and this is the article's exact statement. Take $g\to0$ first at fixed $v$ and the Proca mass goes with it. Take $v\to\infty$ first at fixed $g$ and the theory does not exist, since $v$ is the scale of the condensate and the couplings have not been sent anywhere. Only the correlated path reaches the free layer, and the path is part of the result — the same lesson [the lattice](../articles_internal/archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html) draws for its own two pairs of limits, arrived at a third way.

What the ray does to the condensate. In the limit the condensate's expectation value is infinite and its couplings are zero, so no condensate survives as a physical object: the layer has a mass parameter per field and no vacuum that produced it. That is why [the unitary-gauge image](the-unitary-gauge-image-the-lineage-of-every-piece-and-where-the-three-goldstones-went.html) assigns rows $48$ and $49$ no ancestor term, and the free layer is the corner in which that assignment is visible as a statement about parameters rather than as a remark about lineage.

## The Four Counts

Run the ray over all forty-nine rows, group by group. Each dying row is printed with its coefficient and the rate at which it goes.

| Rows | Piece | Coefficient | Under the ray |
|---|---|---|---|
| $1$–$4$ | four curvatures | $1$ | survives, quadratically |
| $5$, $6$ | $h$ kinetic, $h$ mass | $1$, $m_h^2$ | survives |
| $7$, $8$ | $hWW$, $hZZ$ | $2M_W^2/v$, $M_Z^2/v$ | dies, $\mathcal{O}(1/v)$ |
| $9$, $10$ | $hhWW$, $hhZZ$ | $M_W^2/v^2$, $M_Z^2/2v^2$ | dies, $\mathcal{O}(1/v^2)$ |
| $11$, $12$ | $h^3$, $h^4$ | $m_h^2/2v$, $m_h^2/8v^2$ | dies, $\mathcal{O}(1/v)$ |
| $13$–$24$ | twelve fermion kinetics | $1$ | survives |
| $25$ | QCD | $g_s$ | dies, $\mathcal{O}(g_s)$ |
| $26$ | QED | $e$ | dies, $\mathcal{O}(e)$ |
| $27$, $28$ | charged currents | $g/\sqrt2$ | dies, $\mathcal{O}(g)$ |
| $29$ | neutral current | $g/\cos\theta_W$ | dies, $\mathcal{O}(g)$ |
| $30$–$38$ | nine fermion masses | $m_f$ | survives |
| $39$–$47$ | nine $h\bar ff$ | $m_f/v$ | dies, $\mathcal{O}(1/v)$ |
| $48$, $49$ | $W$ and $Z$ masses | $M_W^2$, $M_Z^2$ | survives |

The survivors are $4+2+12+9+2=29$ and the casualties are $6+5+9=20$. The two add to $49$, which is the check that no row was counted twice and none was missed.

The vertices do not merely shrink; they are the rows. The six gauge structures counted inside the curvatures are the $AAA$ and $AAAA$ terms, whose coefficients are $g_s$, $g$ and $g^2$, and the ray sends all six to zero. Every other vertex of the list was already a row — $hVV$ and $hhVV$ at rows $7$–$10$, $h^3$ and $h^4$ at $11$–$12$, $fAf$ at $25$–$29$, $h\bar ff$ at $39$–$47$ — and every one of those dies with its row. So the fifty-three is zero in the layer, and what remains is two-point only. A list with no three-point and no four-point structure is precisely a free list, and that is the structural content of the word *free*.

**The folded rows follow.** Twenty folded row groups are $47-27$, the three folded sums costing $11+8+8$. The ray deletes the nine $h\bar ff$ rows outright, so the nine groups they carried go with them, and the survivors fold as $29-11-8=10$. **Twenty becomes ten**, and the ten are the four curvatures, the two scalar rows, the two Proca rows, one folded fermion kinetic and one folded fermion mass — which is to say, the free list written as compactly as the general one.

**The five spin blocks follow.** $\mathcal L_1$ survives as four free curvatures, $\mathcal L_{1/2}$ as twelve free fermion kinetics, $\mathcal L_0$ as the $h$ kinetic and mass terms plus the two Proca masses (the $hVV$, $hhVV$, $h^3$ and $h^4$ rows are gone), and $\mathcal L_{1/2\otimes0}$ as the nine masses (the nine $h\bar ff$ rows are gone). $\mathcal L_{1,\mathrm{top}}$ goes with $g_s$. Five blocks become four.

**One count, five movements.** Rows, vertices, folded row groups, spin blocks and parameters all change, and they change together. That is the signature of a specialisation and the reason no expansion coordinate can mimic it: an expansion leaves all five fixed.

## The Lagrangian of the Layer

Deleting the twenty interacting rows from the general display leaves one expression, and it is the layer's whole Lagrangian.

$$
\mathcal L_{\mathrm{free}}=
-\tfrac14\sum_{a}\varepsilon_{a}\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}F_{a,\mu\nu}F_{a,\mu\nu}
+\tfrac12\partial_\mu h\,\partial_\mu h-\tfrac12m_h^2h^2
+\sum_f\bar{\tilde\Xi}_f\bigl(i\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}\partial_{\mu}-m_f\bigr)\tilde\Xi_f
+M_W^2W_{+,\mu} W^{-\mu}+\tfrac12M_Z^2Z_\mu Z_\mu
$$

Four kinds of term and no vertex. The first is the four curvatures of rows $1$–$4$, each now a free Maxwell term because the $AAA$ and $AAAA$ pieces inside them carried $g_s$ or $g$ and are gone. The second is rows $5$ and $6$. The third is rows $13$–$24$ with the covariant derivative replaced by the plain one, together with the nine mass rows $30$–$38$, which carry no derivative and pass through unchanged. The fourth is rows $48$ and $49$ at their held masses.

The equations are four in kind, and the gauge sector splits into two classes rather than one.

$$
\sum_{\mu}\varepsilon_{\mu}\partial_{\mu}F_{a,\mu\nu}=0\ \ (a=1,\dots,9),
\qquad
\partial_\mu W_{\mu\nu}+M_W^2W_\nu=0\ \ (W_{\pm},\,Z),
\qquad
(\Box+m_h^2)h=0,
\qquad
(i\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}\partial_{\mu}-m_f)\tilde\Xi_f=0 .
$$

The nine massless generators are the eight gluons and the photon; the three massive ones are $W_{\pm}$ and $Z$. Writing a single $\sum_{\mu}\varepsilon_{\mu}\partial_{\mu}F_{a,\mu\nu}=0$ over all twelve would hide that split, and the split is the whole content of rows $48$ and $49$: what the Proca mass does to a free equation is the one thing in this sector that the massless formula does not say.

What the display still carries is not the category, and the difference is a field count. The layer has twelve vector fields — eight gluons, $W_{\pm}$, $Z$, and the photon — twelve Dirac fields, nine of them massive, and one real scalar. The category has one massless vector, one Proca field, one Dirac field, one scalar. So

$$
\mathcal L_{\mathrm{free}}\;\supsetneq\;\mathcal L_{\text{Force-Free}},
$$

and de-gauging alone does not close the gap. It removes every vertex and leaves the multiplicities where the Standard Model put them. Reaching the category needs two steps after the ray, neither of which is de-gauging:

| Step | What it does |
|---|---|
| the ray | $g,g_{\mathrm Y},y_f,\varpi_{\mathrm{cpl}}\to0$ at $v\to\infty$, masses held: every vertex to zero |
| the field-content truncation | the gluon octet and the surplus copies set to zero, leaving one field per spin: twelve vectors to two, twelve fermions to one |
| the dictionary | the surviving real $h$ and complex $W$ read as biquaternion elements: the transcription into $\mathbb B$ |

The category is therefore a sub-case of the layer, and the layer a sub-case of the display. The chain is

$$
\mathcal L_{\mathrm{SMEFT}}\xrightarrow{\ p/\Lambda\to0\ }\mathcal L^{(4)}\;\xrightarrow{\ \text{ray}\ }\;\mathcal L_{\mathrm{free}}\;\xrightarrow{\ \text{truncation}\ +\ \text{dictionary}\ }\;\mathcal L_{\text{Force-Free}},
$$

and the middle arrow is this article's subject because it is the one that changes the count. The leading arrow removes the tower's parameters and belongs to [Case 6](../articles_internal/archives/Approximations/local-and-low-energy-the-derivative-cut.html); the middle arrow changes the surviving ones from nineteen to ten; the trailing arrow changes no parameter's kind — reducing twelve vectors to two and twelve fermions to one removes copies, not couplings — which is why the ten is fixed by the ray and the truncation only reduces the number of species the ten is spread over.

The leading arrow cannot be moved to the right of the middle one, and that is not a detail of exposition. De-gauging acts on four couplings, so a tower written by hand is blind to it: the contact operators keep their vertices and the Higgs-multiplicity operators diverge as $v\to\infty$. [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html) proves the point and shows the one reading in which the two operations do commute, namely a tower generated by the display's own fields, whose coefficients carry $g^2$. The order of the arrows is therefore part of the claim, and the display above prints it.

**The consequence, stated once.** *Every equation of the force-free category is an Euler–Lagrange equation of the dimension-four SMEFT Lagrangian after de-gauging, restricted to the fields the category keeps.* The restriction is a selection of terms from a sum, not a change of any coefficient, so no equation acquires or loses a parameter on the way. The force-free layer is therefore a consequence of that Lagrangian and not an independent construction, and the derivation runs one way: from $\mathcal L^{(4)}$, through the ray, to $\mathcal L_{\mathrm{free}}$, to the four free equations, with each step leaving either the count fixed or the parameters untouched.

What the consequence does not cover, stated in the same breath. It does not give the category's *content* beyond its equations: the polar forms, the momentum-space forms, the free fluid of each spin and the $\mathrm{SU}(1)$ reading are rewritings and readings of those equations, and they are the category's own work rather than consequences of the display. The display yields the equations; the category supplies their vocabulary.

Nothing in the display is small. There is no coefficient left whose size could serve as an error, which is why the layer has no radius (§*What the Layer Cannot Do*), and it is why the layer cannot be a corner of an *expansion* lattice however the corner is chosen.

## Four of the Eight Lines

The display is written in eight lines, and the ray deletes four of them entire. What it keeps is the article's one-line statement, and it is worth printing as a table because the correspondence is exact.

| Line | Rows in it | What survives | The free Lagrangian it becomes |
|---|---|---|---|
| $1$ | $1$–$4$ | the four quadratic curvatures | the free electromagnetic action, $-\tfrac14\sum FF$ |
| $2$ | $5,6,11,12$ | $5$ and $6$ only | the free Klein–Gordon action, on a real scalar |
| $3$ | $48,49$ | both | the free Proca action |
| $4$ | $7$–$10$ | nothing | — |
| $5$ | $13$–$24$, $30$–$47$ | $13$–$24$ and $30$–$38$ | the free Dirac action |
| $6$ | $25,26$ | nothing | — |
| $7$ | $27,28$ | nothing | — |
| $8$ | $29$ | nothing | — |

Four lines survive and they are the four free Lagrangian *types*. The category's own definition names exactly four, and the table identifies each one with a line of the general display: curvatures to electromagnetism, the scalar's first two rows to Klein–Gordon, the two Proca rows to spin one, the surviving part of line five to spin half. No free Lagrangian type in the category is missing from the display, and no surviving line lacks one.

The one mismatch is the scalar, and it is a mismatch of the field and not of the term. Rows $5$ and $6$ give a real $h$; the category's Klein–Gordon field is $\mathbb B$-valued, with a complex coefficient and four real components. The real field is a **particular case** of the category's, not the same object — the category's field has polar and momentum-space forms, a phase, and a free fluid that the real scalar cannot carry, and none of those is a row. So on this line the correspondence is inclusion and not identity, and the inclusion runs from the display to the category and not the other way.

The correspondence answers a question the category raises by keeping silent. Its four Lagrangians are usually presented as a list — electromagnetic, Proca, Dirac, Klein–Gordon — with no statement of why four and not five. The table gives the answer: four is the number of lines whose coefficients are masses or ones. A fifth free Lagrangian would need a fifth line of that kind, and the census says there is none.

What the free layer adds to the four, and what it does not add to the display. The category carries polar and momentum-space forms, propagators, the free fluid of each spin, and the trivial force group — none of which is a row. Each is a rewriting of a surviving line, and the corpus says so in each case: the Proca action's polar form is the same functional in other variables, and the free fluids are the fluids the surviving lines support. So the layer adds no term to the general display, which is the test [the discipline](../articles_internal/archives/Approximations/the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html) imposes on any corner: an approximation that needs a term the eight lines do not contain is not a case of the lattice.

## Nineteen to Ten

The corpus already partitions the nineteen, and the partition is the one the ray needs.

| Column | Entries | Count | Under the ray |
|---|---|---|---|
| masses | nine fermion masses and $m_h$ | $10$ | survives |
| one scale | $v$ | $1$ | goes to infinity; not a parameter of the layer |
| dimensionless | $g_s$, $e$, $\theta_W$, four mixing, $\theta_{\mathrm{QCD}}$ | $8$ | $g_s,e$ go to zero; $\theta_W$ survives determined; the mixing is removed; $\theta_{\mathrm{QCD}}$ multiplies nothing |

Ten survive and nine do not, and the ten are the masses. A free theory's parameters are masses: a mass fixes a dispersion law, a propagator's pole, and a rest frame, and the layer's articles use exactly those. A coupling fixes a vertex, and the layer has none.

Two of the nine are worth naming individually, because they are not simply zeroed.

- $\theta_W$ does not become zero; it stops being free. The angle is fixed by the two held masses through $M_Z=M_W/\cos\theta_W$, so in the layer $\cos\theta_W=M_W/M_Z$ is a *determined* ratio, not an adjustable one. The field redefinition that would rotate $(W^3,B)$ into $(Z,A)$ is still available and still needed to write the display in mass eigenstates; what is gone is an independent number to choose. The layer has a $\theta_W$ and has no freedom in it, which is a sharper statement than either "$\theta_W=0$" or "no $\theta_W$" and the correct one.
- $\theta_{\mathrm{QCD}}$ does not become zero either. Its row is absent in unitary gauge, and its coefficient multiplies $g_s^2G\tilde G$. With $g_s\to0$ the parameter remains in the display and multiplies nothing — which is the same status it holds in the general display, arrived at twice.

The four mixing parameters are removed rather than set to zero, and the mechanism is the absence of the vertex they rotate. In the layer no charged current remains, so the flavour basis is defined only up to a rephasing of each of the twelve Dirac fields; the four parameters are the coordinates of a rotation that no surviving term sees. They are therefore a redundancy of the description and not a parameter of the theory. $\theta_W$ differs: it survives as a determined ratio. $\theta_{\mathrm{QCD}}$ differs again: it survives as a coefficient on nothing. The three cases are distinct and the count is of parameters the theory *has*, not of parameters a measurement can reach.

Twelve mass numbers from ten parameters. The layer carries $M_W$ and $M_Z$ as independent Proca masses, and in the general display they are images of $g$, $g_{\mathrm Y}$ and $v$. So the layer prints twelve masses and counts ten independent ones, and the two extra are the ones the relations $M_W=gv/2$ and $M_Z=M_W/\cos\theta_W$ used to tie. The relations do not disappear; they lose their content, becoming the statement that the two vector masses are what they are.

This is the reason the move is not a corner, stated as arithmetic. A corner keeps nineteen and an expansion's error is a power. This move keeps ten, and its "error" is the coefficient one has declared zero. Both are legitimate, and neither is the other.

## Composition With Each Corner

De-gauging does not replace the six coordinates; it composes with them. Each corner is a place to stand, and de-gauging is the arrow from the general display to the free layer drawn at that place. The composition gives one particular case per corner, and they are not the same case.

| Case | The corner | Composed with $\kappa\to0$ | Is it Force-Free? |
|---|---|---|---|
| $1$ | none, the general display | the free list itself | yes, and it is the layer's own definition |
| $2$ | $\varepsilon_{\mathrm{cls}}\to0$ | free Maxwell, Proca, Dirac, Klein–Gordon | yes, the canonical case |
| $3$ | $\varepsilon_{\mathrm{cls}}\to0$, then $v/c\to0$ | a free Newtonian particle with a spin that does not precess | yes, at $v/c\to0$ |
| $4$ | $v/c\to0$ | free Pauli, then free Schrödinger | yes, at $v/c\to0$ |
| $5$ | $\varepsilon_{\mathrm{cls}}\to0$, $\partial S$ large | a straight-line phase with no potential | yes, kinematic face only |
| $6$ | $p/\Lambda\to0$ | the free $d\le4$ theory, with no contact term | yes, but the corner's own content dies |
| $7$ | $1/N\to0$, gradients | the free-streaming relativistic spin fluid, $p=\varepsilon/3$ | yes, the fluid face |
| $8$ | $\alpha_s$ large | — | no, there is no expansion to compose with |

A "yes" in the last column means the layer, and the category is one step further in every row. The composition draws the arrow of §*The Lagrangian of the Layer* from that corner rather than from the general display; the field-content truncation and the dictionary are then applied exactly as they are at Case 1, and they are the same in all eight rows because they touch no coupling and no coordinate. So the column records which corners have a free limit at all, not which corners land on the category unaided.

Case 2 is the canonical one, and the reason is structural. It is the only corner whose own move already reaches the free *field equations*, so composing it with de-gauging yields the four free Lagrangians as equations rather than as a list of rows. Case 2 alone gives classical Yang–Mills, a nonlinear Klein–Gordon and a Dirac field coupled to a connection, all of which are interacting; de-gauging is what removes the interaction, and the composition is the layer proper.

Cases 3 and 4 land on the layer's non-relativistic faces, and that is a statement about the layer, not a failure of the composition. The free layer is relativistic; its $v/c\to0$ is free Newtonian mechanics and free Schrödinger, and those are particular cases *of the layer* rather than substitutes for it. The corpus keeps them in their own corners — *the Standard Model's composite corner* and *the non-relativistic limit* — and files the relativistic free equations here, which is the same partition seen from the menu.

Case 6 is the composition that is well defined and empty. The Fermi theory's entire content is $G_F$, and $G_F/\sqrt2=g^2/8M_W^2$ goes to zero under the ray at fixed $M_W$. So the composition is the free $d\le4$ theory, which is Force-Free, and it is empty of the corner's characteristic result: the muon lifetime is not merely inaccurately predicted, it is not predicted. A composition can be correct and useless, and saying so is cheaper than hiding it.

Case 7 is the composition that keeps something. A free relativistic gas has $p=\varepsilon/3$ from its stress tensor alone, so the free-streaming fluid is not pressureless and the layer's own fluid articles are its description. This is the one composition in which the corner's characteristic structure survives the ray.

Case 8 is the exception, and the exception is not a gap. The non-perturbative corner removes the expansion rather than a term, so there is no place in it to draw the arrow from: no order of its own machinery produces a zero coupling, and its objects — instantons of weight $e^{-2\pi/\alpha_s}$, confinement, the chiral condensate — are defined by the coupling being *large*. Composing it with de-gauging does not give the free layer; it gives nothing, because the composite requires simultaneously $\alpha_s\to0$ and $\alpha_s$ large.

## What the Layer Cannot Do

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

No binding, and the failure is total rather than gradual. The hydrogen spectrum is $E_n=-\tfrac12\alpha^2m_e/n^2$; the number $4.44\times10^{-28}$ is proportional to $\alpha^2$, and the layer sets $\alpha=0$. So the layer does not predict the spectrum with an error — it predicts a continuum. A free theory has no bound states, and every number in chemistry is a bound-state number.

No width and no decay. A decay is a three-point process, and the layer's vertex count is zero (§*The Four Counts*). The $W$, the $Z$, the Higgs and the top all have tree-level widths in [Case 2](../articles_internal/archives/Approximations/classical-relativity-the-corner-with-no-quanta.html); in the layer they have none, and the loss is structural rather than numeric.

No running, no anomaly, no vacuum polarisation. A coupling that is zero at one scale is zero at every scale, and its beta function is identically zero. The layer cannot exhibit asymptotic freedom, the $\mathrm{U}(1)$ anomaly, or the screening of charge, and none of these is recoverable at any order.

No condensate, and this is the one that is easy to miss. The layer has a mass per field and no vacuum that produced it: the ray sends $v\to\infty$ at fixed masses, so the object that broke the symmetry is not a finite object in the limit. A reader who asks the layer why a fermion has the mass it has will be told that the mass is a parameter, and that the question belongs to the display.

**No force group.** The layer's gauged group is $\mathrm{SU}(1)=\{e\}$, zero generators, and its own article proves why the triviality is a position on the ladder and not an absence from it. The norm's unit group $\mathrm{U}(1)\cdot SL(2,\mathbb{C})$ acts on the layer at every rung and is the *arena*, not the rung — a distinction [that article](the-symmetry-group-su1-of-the-force-free-case.html) makes and this one uses.

The radius, and why there is no error bar in the lattice's sense. Every corner of the lattice has a radius: the coordinate value beyond which the truncation error exceeds the effect being discussed. The layer has no such radius, because it has no expansion parameter — the quantity that would set the radius is the interaction's own strength, and it has been declared zero. The honest statement is therefore a comparison and not an error: the layer is exact where the interaction is exactly zero, and it is unusable where the interaction *is* the effect. For free propagation of a photon across a galaxy, the discarded term is negligible and the layer is exact. For the photon's own self-energy, the discarded term is the observable, and the layer has nothing to say.

This places the layer beside [Case 8](../articles_internal/archives/Approximations/the-large-coupling-corner-the-non-perturbative-limit-and-what-it-refuses.html) and not beside the other corners. Both have no error bar, for opposite reasons: Case 8 because there is no small parameter, the layer because there is no term left. The lattice's discipline, which requires a truncation with a size, is met by neither — and the honest move in both cases is to name the boundary rather than to invent a number.

## Checks

1. The count of kinds. Two: expansion and specialisation, separated by whether the parameter count moves.
2. The invariant. The six coordinates keep nineteen; every corner discards terms and keeps constants.
3. The naive form. $g\to0$ at fixed $v$ gives a massless free theory, which is not the layer.
4. The ray. $g,g_{\mathrm Y},y_f,\varpi_{\mathrm{cpl}}\to0$ with $v\to\infty$ at fixed $M_W$, $m_f$, $m_h$.
5. The order. $g$ before $v$ loses the Proca mass; $v$ before $g$ is not a theory; only the correlated path lands on the layer.
6. The rows. $29$ survive, $20$ die, and the sum is $49$.
7. The rates. $\mathcal{O}(1/v)$ for $hVV$, $h^3$ and $h\bar ff$; $\mathcal{O}(1/v^2)$ for $hhVV$ and $h^4$; $\mathcal{O}(g)$ for the five gauge-fermion rows.
8. The vertices. $53\to0$, and what remains is two-point only.
9. The folded rows. $20\to10$, as $29-11-8$. The spin blocks go $5\to4$, as $\mathcal L_{1,\mathrm{top}}$ goes with $g_s$.
10. The lines. Four of eight survive and they are the four free Lagrangian types; the scalar line is inclusion, the display's real $h$ being a particular case of the category's $\mathbb B$-valued field.
11. The parameters. $19\to10$, and the ten are the masses; $v$ and the eight dimensionless entries do not survive as free parameters.
12. The three dimensionless cases, kept apart. $\theta_W$ survives determined by $\cos\theta_W=M_W/M_Z$; the four mixing parameters are removed by rephasing, the vertex they rotate being gone; $\theta_{\mathrm{QCD}}$ survives multiplying nothing.
13. The field content. The layer carries twelve vectors, twelve fermions and one real scalar; the category carries one of each spin. So $\mathcal L_{\mathrm{free}}\supsetneq\mathcal L_{\text{Force-Free}}$, and the gap is closed by a truncation and the dictionary, which change no parameter.
14. The equations. Four in kind, with the gauge sector split nine massless against three Proca.
15. The compositions. Cases $1$–$7$ give Force-Free particulars; case $6$ is well defined and empty; case $8$ has no expansion to compose with.
16. The failures. No binding, no width, no running, no anomaly, no condensate, no force group.
17. The radius. None in the lattice's sense, and the reason is the absence of a parameter to set one.

## Summary

The general display has forty-nine rows, fifty-three vertices, twenty folded row groups, five spin blocks and nineteen parameters. Six expansion coordinates reach the eight corners of the lattice, and every one of them keeps nineteen. The force-free layer is reached by a move of another kind — de-gauging, the couplings to zero along the ray that holds the masses by sending the vacuum value to infinity — and the move changes the count on purpose: $49\to29$ rows, $53\to0$ vertices, $20\to10$ folded rows, $5\to4$ spin blocks, $19\to10$ parameters.

The survivors are the four of the eight lines whose coefficients are ones and masses, and they are exactly the four free Lagrangian types the category is built on: curvatures to electromagnetism, the scalar's first two rows to Klein–Gordon, the two Proca rows to spin one, the surviving part of line five to spin half. No free Lagrangian type is missing and no surviving line is unaccounted for, with one qualification: the display's scalar is real and the category's is $\mathbb B$-valued, so on that line the correspondence is inclusion and runs from the display into the category.

The chain has three links and only the first changes the count. $\mathcal L^{(4)}\to\mathcal L_{\mathrm{free}}$ by the ray; $\mathcal L_{\mathrm{free}}\to\mathcal L_{\text{Force-Free}}$ by the field-content truncation and the dictionary. The second step removes copies of fields, not couplings, which is why the count is already final at ten when the ray is done.

The layer is a particular case of the general display and not a corner beside it. It composes with every corner that has an expansion, gives the four free equations as equations at Case 2, the non-relativistic faces at Cases 3 and 4, the free fluid at Case 7, and nothing at Case 8. It cannot bind, cannot decay, cannot run and cannot remember the condensate that gave its masses — and it has no error bar, because the quantity that would set one is the one it set to zero.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| expansion coordinate | one of the six; keeps the parameter count |
| specialisation | a parameter set to a value; changes the count |
| de-gauging | the specialisation $\kappa\to0$, taken along the mass-holding ray |
| $\mathcal L_{\mathrm{SMEFT}}$ | the general case's full name: $\mathcal L^{(4)}$ plus the tower above dimension four |
| $\mathcal L^{(4)}$ | SMEFT at its leading order, and the display this article specialises |
| the ray | $g,g_{\mathrm Y},y_f,\varpi_{\mathrm{cpl}}\to0$, $v\to\infty$, $M_W,m_f,m_h$ fixed |
| $\mathcal L_{\mathrm{free}}$ | the display after the ray: twenty-nine rows, no vertex, Standard Model multiplicities |
| field-content truncation | the step from $\mathcal L_{\mathrm{free}}$ to the category: one field per spin |
| the dictionary | the reading of the surviving real $h$ and complex $W$ as elements of $\mathbb B$ |
| $29$ | the surviving rows: $4+2+12+9+2$ |
| $20$ | the dying rows: $6+5+9$ |
| the four lines | the surviving lines of the eight, and the four free Lagrangian types |
| $\mathrm{SU}(1)$ | the layer's force group, one element, no generator |

## Further Reading

- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html). The general case this article specialises.
- [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html). The general case's name and order, and why the truncation is taken before the ray.
- [The Approximation Lattice](../articles_internal/archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html). The six expansions, and why they leave the count at nineteen.
- [The Coefficients the List Carries](the-coefficients-the-list-carries-eighteen-constants-and-the-one-that-multiplies-no-piece.html). The trichotomy $10+1+8$ that the ray acts on.
- [The Symmetry Group $\mathrm{SU}(1)$ of the Force-Free Case](the-symmetry-group-su1-of-the-force-free-case.html). The rung the layer occupies, and why the triviality is a position.
- [The Discipline of a Limit](../articles_internal/archives/Approximations/the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html). The four requirements, and what a case does when it cannot meet the first.
- [The Large-Coupling Corner](../articles_internal/archives/Approximations/the-large-coupling-corner-the-non-perturbative-limit-and-what-it-refuses.html). The other case with no error bar, and the opposite reason.
