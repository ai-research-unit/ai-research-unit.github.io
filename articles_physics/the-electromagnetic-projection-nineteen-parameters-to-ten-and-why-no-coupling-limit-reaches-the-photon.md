# __The Electromagnetic Projection: Nineteen Parameters to Ten, and Why No Coupling Limit Reaches the Photon__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** *Biquaternion Universe Quantum Electrodynamics* is a particular case of the display, and it is reached by a move that de-gauging cannot make. The move is a projection of the gauge group onto its unbroken abelian factor, followed by a **decoupling** of every carrier that is not the photon. Neither step is a limit taken in the couplings, and the reason is arithmetic: the electric charge is bounded above by the couplings it is made of, so any limit that sends those couplings to zero sends the charge to zero with them. A coupling limit can produce a free Maxwell field. It cannot produce a photon that anything couples to.

**The answer.**

$$
\boxed{\;
e=g\sin\theta_W=\frac{g\,g_{\mathrm Y}}{\sqrt{g^{2}+g_{\mathrm Y}^{2}}}\le\min(g,g_{\mathrm Y})
\qquad\Longrightarrow\qquad
\Bigl[g,g_{\mathrm Y}\to0\Bigr]\ \text{gives}\ e\to0
\;}
$$

**The one-line statement.** De-gauging reaches the free layer, where Maxwell's equations hold and nothing is charged; the electromagnetic sector is reached by keeping $e$ and projecting everything else away, and the difference between the two is precisely the source term.

**Why this article exists.** The category's general case was named in the previous two articles: the display is the dimension-four term of the SMEFT Lagrangian, and the free layer is that term de-gauged. A reader who has followed that chain will reasonably expect electromagnetism to be the next step along the same axis — the couplings sent to zero except one — and that expectation is wrong for a reason that is one line of algebra. The article exists to state the obstruction, to give the move that replaces it, and to say what the sector costs as a result.

**What the article does.** It proves that no coupling limit reaches the photon (§*Why De-Gauging Does Not Give Electromagnetism*). It states the projection and the decoupling that do reach it (§*The Move: A Projection and a Decoupling*). It runs the projection over the forty-nine rows and prints what survives (§*The Rows That Survive*). It derives Maxwell's linearity as a consequence of the projection rather than an assumption (§*Why Maxwell Is Linear Here*). It gives the parameter count and separates a coincidence from a relation (§*Nineteen to Ten, and a Coincidence*). It separates three different fates of one angle (§*Three Fates of $\theta_W$*). It composes the sector with each corner (§*Composition With Each Corner*). And it lists what the sector cannot do, including the reason the category's speculative articles cannot be cases of the display at all (§*What the Sector Cannot Do*).

## Why De-Gauging Does Not Give Electromagnetism

One line of algebra settles it, and the line is the definition of the charge.

$$
e=g\sin\theta_W,\qquad \sin\theta_W=\frac{g_{\mathrm Y}}{\sqrt{g^{2}+g_{\mathrm Y}^{2}}}
\qquad\Longrightarrow\qquad
e=\frac{g\,g_{\mathrm Y}}{\sqrt{g^{2}+g_{\mathrm Y}^{2}}} .
$$

The charge is a harmonic-mean-like combination of two couplings, and it is bounded by both.

$$
e^{2}=\frac{g^{2}g_{\mathrm Y}^{2}}{g^{2}+g_{\mathrm Y}^{2}}\le g^{2},
\qquad
e^{2}\le g_{\mathrm Y}^{2}
\qquad\Longrightarrow\qquad
e\le\min(g,g_{\mathrm Y}).
$$

So the de-gauging ray annihilates the photon's coupling, and that is not a defect of the ray. The ray of [De-Gauging](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html) sends $g,g_{\mathrm Y}\to0$ along $v\to\infty$; the inequality then forces $e\to0$. What the free layer contains is a **free** Maxwell field — a field with no source, which is exactly what $e=0$ means. The free layer's electromagnetism and this category's electromagnetism differ by one thing: whether anything is charged.

The consequence runs in the other direction too, and it is the sharper half. To keep $e\ne0$ one must keep at least one of $g$ and $g_{\mathrm Y}$ away from zero. A limit that holds $e$ fixed therefore holds at least part of the gauge structure fixed, and so **cannot** remove the other gauge fields by making their couplings small. No path in the coupling space leads from the display to this category. The move has to be made somewhere other than in the couplings.

That is why the two categories are not neighbours on one axis. The lattice's six coordinates are expansions and produce corners; de-gauging is a specialisation and produces the free layer; the projection of this article is a **second specialisation of a different kind**, and it is not obtained by continuing the first. The parameter count moving the same way — nineteen to ten in both cases — is the coincidence that makes the error easy to commit.

## The Move: A Projection and a Decoupling

Two steps, of two kinds, and the first is the one that changes the count.

| Step | What it does | Kind | What it changes |
|---|---|---|---|
| the projection | the gauge group is restricted to its unbroken abelian factor, $\mathrm{U}(1)_{\mathrm{em}}$ | specialisation | the parameter count, $19\to10$ |
| the decoupling | every carrier that is not the photon is given a mass above the scale and integrated out | expansion | nothing; its error is $(E/M)^{2}$ |

The projection is onto what the vacuum leaves unbroken, and the corpus says which direction that is. The residual group of the broken phase is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, so there are two unbroken factors and the projection has two parts: the colour factor is dropped because nothing in this category is coloured, and the abelian factor is kept. The charge is the generator of what is kept,

$$
Q=T_3+Y,
$$

and the photon is the connection of that generator. The display already writes it separately, which is a fact about the display and not about this article: row $2$ is the photon's kinetic term, row $3$ is the $Z$'s and row $4$ is the $W$'s, so the mass eigenstates are already in the expression and the projection is a selection of rows rather than a rotation of them.

The decoupling is what makes the sector renormalisable and predictive. The $W$, the $Z$ and the $h$ are heavy; below their masses their effects are not absent but are corrections of order $(E/M)^2$, and the leading term is the electromagnetic sector alone. The projection without the decoupling would be a theory with a photon and a heavy charged vector, which is not electromagnetism but electroweak theory with the photon singled out. The two steps are therefore both needed, and only the first is a specialisation.

One consequence is worth stating before the rows are counted. The photon's mass is not zero by assumption; it is zero because the census contains no row for it. The two vector-mass rows are $48$ and $49$, and they are $W$ and $Z$; there is no third. A mass term for the photon would need a row, a row would need a coefficient, a coefficient would be a twentieth parameter, and the unbroken $\mathrm{U}(1)$ is exactly the statement that no such row survives the residual invariance. Masslessness by absence of a row is the corpus's way of stating a symmetry, and the projection inherits it.

## The Rows That Survive

The projection keeps twenty of the forty-nine, and each survivor is a row this category's articles use.

$$
\mathcal L_{\mathrm{em}}
=\underbrace{-\tfrac14\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath} F_{\imath\jmath}}_{2}
+\underbrace{\sum_{f}\bar{\tilde\Xi}_f\Bigl(-\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}\Bigr)\tilde\Xi_f}_{13\text{–}21}
-\underbrace{i e\,\bar{\tilde\Xi}\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}A_{\imath}Q\tilde\Xi}_{26}
-\underbrace{\sum_{f}m_f\bar{\tilde\Xi}_f\tilde\Xi_f}_{30\text{–}38}
$$

Four groups, and the last of them is not decoration. The first is Maxwell's kinetic term; the second is nine charged fermions, the six quarks and the three charged leptons; the third is the single abelian vertex; the fourth is the nine masses. Rows $22$–$24$, the three neutrinos, are dropped with the weak sector, because a field with no charge and no mass has nothing to do with the electromagnetic sector. Keeping them would give twenty-three rows and change no count.

What is discarded, and what each discard buys.

| Rows | What they are | Why they go |
|---|---|---|
| $1$ | gluon kinetic | the colour factor is not kept |
| $3$, $4$ | $Z$ and $W$ kinetic | heavy, and their generators are not in $\mathrm{U}(1)_{\mathrm{em}}$ |
| $5$, $6$, $11$, $12$ | the scalar's kinetic, mass, cubic and quartic | no scalar survives the projection |
| $7$–$10$ | $hWW$, $hZZ$, $hhWW$, $hhZZ$ | two heavy vectors each |
| $22$–$24$ | neutrino kinetic | neutral and massless here |
| $25$ | gluon coupling | no colour |
| $27$–$29$ | the charged and neutral currents | the $W$ and $Z$ are gone |
| $39$–$47$ | the nine Higgs–fermion couplings | no scalar |
| $48$, $49$ | $W$ and $Z$ masses | the carriers are gone |

Twenty-nine go and twenty stay, and the arithmetic is $20=1+9+1+9$. The four numbers are the four groups of the display above: one curvature, nine kinetic terms, one vertex, nine masses.

The near-miss is worth naming so that it is not mistaken for a duality. Twenty-nine is the free layer's survivor count and twenty is the free layer's casualty count, so the two particular cases exchange the two numbers. **They exchange nothing else**: the free layer keeps four curvatures, two scalar rows, twelve kinetic terms, nine masses and two Proca rows, and this sector keeps one, none, nine, nine and none. The numbers coincide because forty-nine is the same total and the two selections happen to be complementary in size, and for no deeper reason.

The vertex count falls to the one structure that has three legs. The census's $53$ is $47$ rows plus the six gauge self-couplings; the projection removes all six structures and twenty-nine of the rows, so what remains is twenty rows and no structure at all. Whether that is written $20$ or $1$ is a convention and the two conventions differ: by the census's rule, which counts a two-point row as a vertex, it is $20$; in a diagrammatic calculation it is $1$, because rows $13$–$21$ and $30$–$38$ have two legs and only row $26$ has three. This is the one count in the series that does not fall to zero, and that is the whole difference from de-gauging: a sector with a source keeps one vertex, and the free layer has none because it has no source.

## Why Maxwell Is Linear Here

The six gauge self-interaction structures of the display are proportional to the structure constants, and the abelian factor has none. That single sentence is where electromagnetism's linearity comes from, and it is worth separating from the more familiar statement that Maxwell's equations are linear.

The non-abelian part of the curvatures is what makes the theory nonlinear. Rows $1$, $3$ and $4$ are the $G$, $W$ and $B$ curvatures, and each contains an $AAA$ piece and an $AAAA$ piece whose coefficients carry $g_s$ or $g$. Row $2$, the photon's, contains neither, because $\mathrm{U}(1)$ is abelian and its field strength is $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$ with nothing added. So the six extra structures that bring the vertex count to $53$ are exactly the structures the projection removes, and the photon's equation is linear for the same reason that the gluon's is not.

Two consequences follow and both are used by the category's articles.

*Superposition is exact, and every null-field result rests on it.* [Null Electromagnetic Fields](null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html) builds fields from two eikonal functions and relies on the sum of solutions being a solution; [the boost of a plane wave](the-boost-of-an-electromagnetic-plane-wave-as-a-rotation-and-a-dilation.html) applies a rotor to one null field and reads the result as one null field. Neither step survives in a non-abelian sector, where two solutions' sum is not a solution and the field strength's commutator term is not zero.

*Light does not scatter off light at this order.* With no $AA$ or $AAAA$ structure there is no photon-photon vertex, so the box diagram's low-energy image — the Euler–Heisenberg term — is a **loop-induced** operator and not a row. It is dimension eight, its coefficient is not one of the nineteen, and the census's own honesty article records that the loop-induced pieces are not in the tree-level list. The corpus's [Nonlinear Maxwell Equations](nonlinear-maxwell-equations-in-biquaternionic-form.html) is therefore not a case of the display, and that article says so itself by recording its programme as external.

## Nineteen to Ten, and a Coincidence

The count moves the same distance as de-gauging's, and not one entry of it is the same.

| Column | The nineteen | Under the projection | Count |
|---|---|---|---|
| masses | nine fermion masses and $m_h$ | the nine fermion masses survive; $m_h$ goes with the scalar | $10\to9$ |
| one scale | $v$ | no vacuum survives the projection | $1\to0$ |
| dimensionless | $g_s$, $e$, $\theta_W$, four mixing, $\theta_{\mathrm{QCD}}$ | only $e$ survives | $8\to1$ |

Ten survive, and the ten are nine masses and one coupling. The free layer's ten are ten masses and no coupling; this sector's ten are nine masses and the electric charge. Same cardinality, disjoint content, and the difference is the whole point of the two articles: one particular case keeps the masses because a free theory's parameters are masses, and the other keeps one coupling because a coupling is what makes a field have a source.

The mixing parameters go without argument. They are the mismatch of two diagonalisations of the Yukawa matrices, and the vertex they rotate is the charged current of rows $27$ and $28$, which is gone. A rotation that no surviving term sees is not a parameter, which is the same reasoning de-gauging gives and it applies here for a different reason: there the vertex was set to zero, here its carriers were removed.

$\theta_{\mathrm{QCD}}$ goes for the third time, and its three fates should be kept apart. In the display it multiplies $g_s^{2}G\tilde G$; de-gauged, $g_s\to0$ and it multiplies nothing; projected, the gluon is not in the group at all and there is no operator left to multiply. Three routes to the same disappearance, and only the middle one leaves the parameter standing.

## Three Fates of $\theta_W$

One angle, three statuses, and a table is the only way to keep them from merging.

| Where | The status of $\theta_W$ | Why |
|---|---|---|
| the display | a free parameter, one of the nineteen | it rotates $(W_{3},B)$ into $(Z,A)$ and both masses are free |
| the free layer | determined, not free: $\cos\theta_W=M_W/M_Z$ | both masses are held, so their ratio fixes it |
| the electromagnetic sector | absent | there is no $Z$ left to rotate against, so the angle indexes nothing |

The three are genuinely distinct and none is a refinement of another. The free layer's angle is a *function of two surviving parameters*; this sector's angle is *not a parameter and not a function of one*, because the pair that would determine it has been decoupled. A reader who carries "$\theta_W$ survives determined" from the de-gauging article into this one will be wrong, and the table is here so that the carry-over fails visibly rather than silently.

The same distinction applies to $e$ in the opposite direction, and it is the sharper one. In the display $e$ is *derived* — it is $g\sin\theta_W$, and the two numbers on the symmetric side are the primitive ones. In this stratum $e$ is *primitive*, because $g$ and $\theta_W$ are both gone and there is nothing to derive it from. The projection does not merely select parameters; it promotes one of them from derived to fundamental, and that is a change of the theory's structure rather than a change of its numbers.

## Composition With Each Corner

Each of the eight corners has an electromagnetic face, and the category's own sections are those faces.

| Case | The corner | Composed with the projection | Where the category carries it |
|---|---|---|---|
| $1$ | none | the sector itself, rows $2$, $13$–$21$, $26$, $30$–$38$ | *Generalities*, the field and its invariants |
| $2$ | $\varepsilon_{\mathrm{cls}}\to0$ | classical Maxwell, and the Lorentz force on a worldline | *The Lorentz Force*, *Radiation from Accelerated Charges* |
| $3$ | $\varepsilon_{\mathrm{cls}}\to0$, then $v\to0$ | electrostatics and magnetostatics, then their union | the static limits, Coulomb and Biot–Savart |
| $4$ | $v\to0$ | the non-relativistic field of a moving charge | *The Field of a Uniformly Moving Charge* |
| $5$ | $\varepsilon_{\mathrm{cls}}\to0$, $\partial S$ large | geometric optics: the eikonal, the ray, the optical metric | *The Effective Optical Metric* |
| $6$ | $p/\Lambda\to0$ | the sector as the leading term, with no Euler–Heisenberg correction | *Local and Low Energy*, and this article's decoupling |
| $7$ | $1/N\to0$, gradients | the fluid form of Maxwell, and the plasma | *Shock Electromagnetic Waves*, the fluid reading |
| $8$ | $\alpha_s$ large | hadronic electromagnetism: the photon coupling to composites, not to quarks | *The Field in Media* |

Two rows of that table are doing more work than the others and both should be flagged.

*Case 6 is not optional here.* The decoupling of the $W$ and the $Z$ is the corner's own mechanism applied inside the projection: the propagator $\frac{1}{p^{2}-M^{2}}$ is truncated at its leading term, so the sector's definition already contains a derivative cut. The electromagnetic sector is therefore an effective theory twice over — once at $p/\Lambda$ like every corner, and once at $E/M_W$ because the projection cannot remove the heavy carriers any other way.

*Case 8 is the reason the category has a section on media.* At low energy the charged fermions of rows $13$–$21$ are not the asymptotic states; the quarks are confined and the photon couples to hadrons. The projection is exact at the level of the Lagrangian and useless at the level of the spectrum unless the strong sector is accounted for, which is what a medium is in this category's language: a set of constitutive parameters standing in for a composite dynamics that the display does describe and this sector does not.

## What the Sector Cannot Do

No Higgs coupling, and the absence is structural. The display has four rows with two vectors and one scalar, $7$ to $10$, and every one of them carries a heavy vector. There is no $hAA$ row and no $hZ\!A$ row, because $A$ is massless and the two-vector-one-scalar terms all come from $(v+h)^{2}$ multiplying a mass term — and the photon has no mass term to multiply. So the sector has no scalar at all, and the one-loop $h\to\gamma\gamma$ of the full theory is not a row of it. *The $hVV$ Pieces* is titled "the photon that does not appear" for this reason.

No weak process, no parity violation, no flavour change. The three current rows are gone. The sector is parity-conserving, flavour-diagonal and $C$-conserving at the level of its Lagrangian, and every measurement that says otherwise is a measurement of a row this projection removed.

No charge quantisation, and the sector is silent about why. $Q=T_3+Y$ is an assignment; the hypercharge values of the five multiplets are inputs, and the anomaly conditions that constrain them are conditions on the *display's* content and not on this sector's. The sector inherits the charge assignments and cannot explain them, which is the same boundary the corpus's $\mathrm{U}(2)$ ceiling marks for the whole framework.

No magnetic monopole, and the reason is topological rather than parametric. The sector's field is a connection on a trivial bundle over the punctured space of its sources; a monopole needs a non-trivial bundle, and nothing in twenty rows supplies one. The absence is exact in the same sense that $\mathrm{d}F=0$ is exact, and no choice of the ten parameters changes it.

No running and no light-by-light, at this order. Both are loop effects. The sector's $\beta$ function is not zero, so $\alpha$ runs — but the running is a correction to a coefficient and not a row, which is the same distinction the lattice hub draws for the $\varepsilon_{\mathrm{cls}}\to0$ corner.

And no self-interaction, which is the sharpest of the absences. Because the projection removes the six gauge self-coupling structures, nothing cubic in $A$ survives, and the equation of motion cannot become nonlinear. The reasons are three and each is exact. $F^{3}$ has zero trace, being the trace of an odd power of an antisymmetric matrix. $F\tilde F$ is dimension four but a total derivative, and its coefficient is the $\theta$ angle the display omits on purpose. $F^{4}$ and $(F\tilde F)^{2}$ are dimension eight. So the first operator that could make the abelian equation nonlinear is of dimension eight, and the category's nonlinear-Maxwell, non-commutative and electro-gravimagnetic articles are therefore not particular cases of the display at all — they are programmes with their own postulates, and the menu records them as external. That is not a weakness of the category; it is the correct statement of where the display stops, and the category says it in the same breath as it states what the display gives.

## Checks

1. The inequality. $e^{2}=g^{2}g_{\mathrm Y}^{2}/(g^{2}+g_{\mathrm Y}^{2})\le g^{2}$ and $\le g_{\mathrm Y}^{2}$, so $e\le\min(g,g_{\mathrm Y})$ and the de-gauging ray gives $e=0$.
2. The converse. Holding $e\ne0$ holds at least one of $g$, $g_{\mathrm Y}$ away from zero, so no coupling limit removes the other carriers.
3. The projection. The residual group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; the colour factor is dropped and the abelian factor kept, with $Q=T_3+Y$.
4. The rows. Twenty survive and twenty-nine go, $20=1+9+1+9$: one curvature, nine kinetic terms, one vertex, nine masses. The vertex count is $20$ by the census's rule and $1$ diagrammatically, and it is the only count in the series that does not reach zero.
5. The photon's mass. No row in the display; the two vector-mass rows are $48$ and $49$ and both are heavy. Masslessness is the absence of a row.
6. Linearity. The six gauge self-interaction structures are proportional to structure constants; $\mathrm{U}(1)$ has none, so the $AAA$ and $AAAA$ pieces of row $2$ are absent.
7. The parameters. $19\to10$, as $9$ masses and $e$; the other $9$ entries go, and $\theta_W$ is one of them.
8. The three fates of $\theta_W$. Free in the display, determined in the free layer by $M_W/M_Z$, absent here because no $Z$ survives.
9. The promotion of $e$. Derived from $g$ and $\theta_W$ in the display, primitive here because both are gone.
10. The boundary. No $hAA$ row, no charged current, no $AA$ vertex; $F^{4}$ and $(F\tilde F)^2$ are dimension eight, so the nonlinear articles are outside the display.
11. The coincidence. Both particular cases give ten; the free layer's ten are masses, this sector's ten are nine masses and a coupling. The $20$/$29$ exchange is arithmetic and not a duality.

## Summary

The electromagnetic sector is a particular case of the display, and it is not reached the way the free layer is. The charge is bounded by the couplings it is made of, $e\le\min(g,g_{\mathrm Y})$, so every coupling limit that removes the other gauge fields removes the charge with them; de-gauging is such a limit, and its Maxwell field is free in the exact sense that nothing couples to it. The move that reaches this category is a projection of the group onto its unbroken abelian factor, followed by a decoupling of the heavy carriers, and only the first of the two changes the parameter count.

The projection keeps twenty of the forty-nine rows — one curvature, nine charged kinetic terms, the single abelian vertex and nine masses — and discards the rest, including the six gauge self-interaction structures whose absence is why the sector's field equation is linear. The count goes nineteen to ten, and the ten are nine masses and the electric charge, which is the same cardinality as the free layer's ten with none of its content. The angle $\theta_W$ has three distinct fates across the three cases, and $e$ moves the other way, from derived in the display to primitive here.

What the sector cannot do is as informative as what it can. It has no scalar, no weak current, no $AA$ vertex and no row for a photon mass; it cannot explain its own charge assignments; and its nonlinear and non-commutative deformations are not cases of the display at all but programmes with postulates of their own. The display gives the sector its twenty rows and its ten parameters, and the boundary of those twenty rows is where the category's external articles begin.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| the projection | restriction of the gauge group to $\mathrm{U}(1)_{\mathrm{em}}$, a specialisation |
| the decoupling | integration of the heavy carriers out, an expansion with error $(E/M)^2$ |
| $Q$ | the electric charge, $Q=T_3+Y$, the generator of what is kept |
| $e$ | $g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, bounded by $\min(g,g_{\mathrm Y})$ |
| row $2$ | the photon's kinetic term, $-\tfrac14\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath} F_{\imath\jmath}$ |
| row $26$ | the abelian vertex, $-i e\,\bar{\tilde\Xi}\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}A_{\imath}Q\tilde\Xi$ |
| the twenty | rows $2$, $13$–$21$, $26$, $30$–$38$ |
| $\mathcal L_{\mathrm{em}}$ | the sector's Lagrangian, twenty rows and no scalar |

## Further Reading

- [Electromagnetism as a Particular Case of the SMEFT Lagrangian](electromagnetism-as-a-particular-case-of-the-smeft-lagrangian-the-projection-the-decoupling-and-the-boundary-of-the-category.html). The category's own statement of the relation, its chain and its ledger.
- [De-Gauging: Nineteen Parameters to Ten](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html). The other specialisation, and the one this article shows cannot reach the photon.
- [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html). What the display is the leading term of, and why the truncation comes first.
- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html). The forty-nine rows, numbered, with row $2$ and row $26$ where this article needs them.
- [The Coefficients the List Carries](the-coefficients-the-list-carries-eighteen-constants-and-the-one-that-multiplies-no-piece.html). $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, and the trichotomy $10+1+8$.
- [The Photon as the Unbroken Mixture](the-photon-as-the-unbroken-mixture.html). The direction of the unbroken combination, in the frame where three neutral connections mix.
- [The $hVV$ Pieces: the Photon That Does Not Appear](the-hvv-pieces-two-mass-term-normalisations-two-couplings-and-the-photon-that-does-not-appear.html). The absence of $hAA$ at dimension four.
