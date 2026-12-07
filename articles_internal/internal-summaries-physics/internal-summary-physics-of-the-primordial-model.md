# __Internal Summary of the Biquaternion Universe Primordial Model__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this file is.** A compressed map of the menu section *Biquaternion Universe Primordial Model*, thirty-seven articles counted from the anchors of `physics.md` at the time of writing, in the menu's four subsections: generalities (eighteen), particles of spin $1$ (twelve), particles of spin $1/2$ (three), particles of spin $0$ (four). It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the article named in the section.

**What the part does.** It is the corpus's **constructive** part and its only complete model above the transition: one compact group is declared on the quartet of lines, and everything else in the section is built from that declaration rather than imported — the connection, the coupling, the fifteen generators and their arrays, the rotors, the sixteen Weyl fields, the scalar matrix, the Yukawa matrix, the potential, the one-loop machinery. Beside the strong and electroweak sections, which are negative or transcribed throughout, this is where the framework spends its one constructive licence.

**The single structural fact.**

$$
\boxed{\;
G=\mathrm{SU}(4),\qquad
\dim_{\mathbb R}\mathfrak g=15,\qquad
\operatorname{rank}\mathfrak g=3,\qquad
\underbrace{15}_{16-1}=\underbrace{12}_{\text{six pairs}\times2}+\underbrace{3}_{\text{diagonals}}
\;}
$$

**The non-trivial claim.** The fifteen is a **dimension minus a trace**, not a coincidence: a generator is a traceless $4\times4$, so the count is $16-1$, and the same subtraction fixes the corner. The corner is the direction $iD=\operatorname{diag}(-3i,i,i,i)$ up to scale, and its $-3$ is the number of spatial lines; tracelessness *alone* fixes it, which is charge quantisation in one line. So the arithmetic $15=12+3$, the grid $1+6+9$ of cells and the $B-L$ normalisation are one statement, and a reader who changes the declaration changes the words attached to the entries while no number moves.

**The one-sentence version.** One group, one coupling, one declaration: $\mathrm{SU}(4)$ over the quartet $(\ell,r,g,b)$, fifteen generators, sixteen vector-like Weyl fields, one Hermitian scalar and one $2\times2$ Yukawa matrix, every direction massless until the vacuum forms.

**The partition of the thirty-seven articles.**

| Subsection | Articles | What it settles |
|---|---|---|
| Generalities | 18 | the action and its density, Noether, the connection and the non-abelian import, the renormalisation group, the three carriers of spin, the four lines and fifteen generators, the coupling, the instanton refusal, the sixteen, the one-loop machinery, flavour |
| Spin 1 | 12 | the counts, the arrays, the commutation table, the rotors, the classification, the two detail articles, the Lagrangian, the Feynman rules, the fermion–connection vertex, no confinement |
| Spin 1/2 | 3 | the classification of the sixteen, the Yukawa matrix, the fermion Lagrangian |
| Spin 0 | 4 | the two indices and the count sixteen, the symmetric minimum, the scalar Lagrangian, the one-loop effective potential |

The four sum to thirty-seven.

**Three traps fixed at the top.** *Massless above $M_{\mathrm{VR}}$ is a statement about a phase*, not about a spectrum: it is the unbroken phase's content, and the six get $32v^{2}$ only when the vacuum forms. *The words gluon and leptoquark are held on deposit*: no $\mathrm{SU}(3)$ is made local above $M_{\mathrm{VR}}$, so the names describe the branching below the transition and not a group acting above it. *The masslessness is two tunings, not one*, and the same masslessness removes the $\theta_4$ term, so the phase has no $CP$ violation at all rather than a suppressed one.

## 1. The Action, the Particle and the Density

**The particle and the field, one principle.** The relativistic particle, the relativistic field and the symmetries of the action are one construction, and the invariance is under the rotor, so the biquaternion structure of the action is not an add-on: the group acting on the element is the group that acts on the action.

**The density is where the invariance lives.** An action can be integrated only against a pairing, and three requirements fix which: cyclicity is the whole of the invariance, reality and the sign are one statement with the Hermiticity type, and positivity is a Euclidean statement.

$$
\text{the obstruction on }\mathbb{C}^{4}\text{ is dimension and not symmetry:}\qquad
2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)\ \text{is not cyclic, and the matrix trace is.}
$$

**The non-trivial claim.** The algebra's own $2\,\mathrm{Sc}$ is the trace on $\mathbb{C}^{2}$ and has no $\mathbb{C}^{4}$ argument. That is why every non-abelian action in this section must carry the matrix trace, and why the informational reduction cannot be substituted for it: the substitution does not lose a factor, it loses local invariance. The factors $\tfrac12$, $\tfrac14$ and the six are then forced, not chosen.

**Source.** `articles_physics/the-lagrangian-of-a-model-four-declarations-fix-one-density.md`, `articles_physics/the-invariant-density-which-pairing-the-action-can-integrate.md`.

## 2. Noether

**What the theorem gives, in the algebra.** The current of the central phase, the four-momentum from translation invariance, the energy–momentum of the field and the angular-momentum bivector from Lorentz invariance — four currents from one mechanism, each classified as inherited, added or interpretation.

**The non-trivial claim.** The bivector is the algebra's native shape for a Lorentz current: the algebra carries bivectors, so the angular momentum of a field is not assembled from a tensor but read off the same product that gives the field strength.

**Source.** `articles_physics/noethers-theorem-in-biquaternionic-form.md`.

## 3. The Connection: the Abelian Import and the Non-Abelian Import

**The one local symmetry that costs nothing.** The centre is a phase group, so making it local needs no enlargement of the carrier: the connection is a connection on a bundle the algebra already carries, and the field strength is its curvature. This is the abelian minimal-coupling principle, and it is **intrinsic**.

**The machinery, in four steps.** The covariant derivative as a derivation; local covariance and what it forces; the connection as an orbit; the curvature as the commutator of covariant derivatives, with the covariant square producing the curvature term.

$$
[D_{\imath},D_{\jmath}]=-ig\,F_{\imath\jmath},
\qquad
\sum_{\text{cyclic}}[D_{\imath},[D_{\jmath},D_{k}]]=0\ \text{(Bianchi, from Jacobi)}.
$$

**The non-trivial claim.** The Bianchi identity in the algebra **is** the Jacobi identity, and the covariant derivative on the curvature is **two-sided, not one-sided** — a one-sided derivative reproduces the abelian statement and fails the non-abelian one. The identities are not transcribed; only the topological integrality is.

**The non-abelian import, and where the gap is.** Above the representative algebra the connection is non-abelian, the field strength is **not** locally invariant, the adjoint law holds on all six components, and the Yang–Mills action is invariant for exactly one reason: the cyclicity of the matrix trace. The reality condition and the $ict$ direction are what make the imported object sit in the material sector.

$$
S_{\mathrm{YM}}=-\tfrac12\int d^{4}r\ \mathrm{Tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr),
\qquad
\delta S=2\int d^{4}r\ \mathrm{Tr}\Bigl(\sum_{\jmath}\delta\mathcal A_{\jmath}\,D_{\imath}F_{\imath\jmath}\Bigr).
$$

**The non-trivial claim.** The square is the only dimension-four invariant available, and the variation must use the **adjoint** covariant derivative — the integration by parts is where covariance is won or lost. The Noether current is bilinear in the connection because the connection carries the charge it couples to; the energy–momentum is symmetric and traceless, and its trace anomaly is the beta function of §4.

**Source.** `articles_physics/the-minimal-coupling-in-biquaternionic-form.md`, `articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.md`, `articles_physics/connection-curvature-and-the-bianchi-identity-in-biquaternionic-form.md`, `articles_physics/non-abelian-connections-in-biquaternionic-form.md`, `articles_physics/the-yang-mills-equation-in-biquaternionic-form.md`.

## 4. The Renormalisation Group

**What runs, and what the regulator must respect.** The scale dependence of the effective action; the regulator and the shell; integrating out a shell for the scalar quartic and for the non-abelian coupling; fixed points and the flow equation; and the one question the algebra adds — whether the regulator respects the two sectors.

**The non-trivial claim.** A regulator that treats the material and informational sectors differently would generate a flow between them, which no symmetry of the algebra forbids and no result of the corpus exhibits. The flow equation is therefore stated with the sector split as a constraint on the regulator, not as a property of it.

**Source.** `articles_physics/the-renormalization-group-in-biquaternionic-form.md`.

## 5. Three Carriers of Spin

**The carriers and the criterion of cost.** The real vector part is the seat of the algebra's non-commutativity — the commutator closes on it and the product fails there — and its adjoint rotation has weights $+1$, $0$, $-1$. The ideal is a frame, irreducible, four real dimensions, and conjugation moves it to a distinct ideal. The centre is the commutant, fixed pointwise.

**The non-trivial claim.** The order is forced, not chosen: **bosons on the vector part, fermions on the ideal, scalars as an invariant or a rotor**. The count $4=4$ matches the two carriers, the third polarization of a massive vector has nowhere to sit in the vector part, and the graviton's symmetric square is the only place the fourth rank goes. The limits are stated against the menu's own $67$, $115$, $110$ and $15$ entries.

**Source.** `articles_physics/particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.md`.

## 6. Four Lines, Fifteen Generators, One Declaration

**The declaration.** One compact group and nothing beside it: the quartet $(t,x,y,z)$ as four lines of one multiplet, the lepton line a declaration, no strong group made local above $M_{\mathrm{VR}}$, one generator or none per cell, fifteen generators with no weak pair, and one covariant derivative with one coupling.

$$
2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}=16\ \text{Weyl},
\qquad
2(+1)+2(-1)=0\ \text{(the anomaly, cancelled by counting)} .
$$

**The non-trivial claim.** The model is **vector-like by theorem and massless by assumption**: chirality sits entirely in the copy index, which is a commutant, so nothing in the algebra distinguishes left from right above $M_{\mathrm{VR}}$. The transition exists because of that failure, and the cancellation that costs no computation is the same fact read backwards — it yields no condition on the content.

**A line letter is a coordinate label, not a charge.** Twelve ordered pairs $E_{ij}=i\bar j$ because columns are sources and rows are targets, and three diagonal directions because $\sum_{i}i\bar i=\mathbb 1$ is not a generator — so the diagonal is $4-1$, and $4^{2}-1=15$ against $3^{2}-1=8$ one size down. Above $M_{\mathrm{VR}}$ the adjoint mass matrix vanishes identically, so all fifteen are degenerate and no rate distinguishes one label from another.

**What is real against what is chosen.** Real: the group, $15$, rank $3$, $m^{2}=0$ for all fifteen, the invariant $12+3$. Chosen: the letters, the declared lepton line, the frame that partitions the nine, and the words *gluon* and *leptoquark*. The words change with the declaration; no number moves.

**Source.** `articles_physics/the-primordial-model-four-lines-fifteen-generators-one-declaration.md`, `articles_physics/the-three-lines-in-su4-a-coordinate-label-on-the-fifteen-not-a-charge.md`.

## 7. The Primordial Coupling

**One coupling, fixed from below and never from above.** $g_4^{2}=4\pi\alpha_s(M_X)$ at the matching scale, then integrated upward — the step the corpus had not taken.

$$
b_0=\tfrac{26}{3}=8.67,\qquad
\alpha_4(M_X)=0.058,\qquad
\alpha_4(M_P)=0.0165,\qquad
\Delta\Bigl(\tfrac{1}{\alpha}\Bigr)=\frac{\tfrac{26}{3}-7}{2\pi}\ln\frac{M_X}{M_{\mathrm{VR}}}=0.265\,\ln\frac{M_X}{M_{\mathrm{VR}}}.
$$

**The non-trivial claim.** $b_0$ is a **diagnostic of the scalar content**, not a number: the Hermitian matrix gives $\tfrac{26}{3}$, a complex one $8$, a matrix with a two-valued label $\tfrac{20}{3}$, and each doubling of the real components doubles the term. The phase is asymptotically free and weakly coupled everywhere it exists; the two-loop term is about two per cent of the change; the pole at $2.89\times10^{-20}$ is arithmetic below the transition and not a prediction. A boundary condition is a value taken from experiment; a running is a computation, and the section keeps them apart.

**Source.** `articles_physics/the-primordial-coupling.md`.

## 8. The Instanton, and the Two Things the Algebra Cannot Supply

**What the transcription needs.** The BPST solution carried from $\mathrm{SU}(2)$ to the fifteen by matrix transcription, with its moduli and the $\theta_4$ that weights the winding sectors.

**The non-trivial claim.** Two objects are missing and both are structural. The topological density $\mathrm{Tr}(F\wedge F)$ needs a **second algebra slot**, which the rank-two biquaternion norm does not have. And the norm of the biquaternion representative is **not locally invariant** under $F_{\imath\jmath}\mapsto\tilde UF_{\imath\jmath}\tilde U^{-1}$. Above $M_{\mathrm{VR}}$ the sixteen are massless, so $\theta_4$ is redundant and the phase has no $\theta_4$ dependence to suppress. The article's own sentence is that this is transcription and not derivation.

**Source.** `articles_physics/the-su4-instanton-a-matrix-transcription-outside-the-algebra.md`.

## 9. The Sixteen, and the Price of the Economy

**The content of the unbroken phase.** $2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}$, massless because no vacuum has formed, anomaly-free by pairing rather than by three traces.

**The non-trivial claim.** The economy has a price, and it is the reason the transition exists: the model **is not chiral where the symmetry acts**. Masslessness is two tunings and not one, the same masslessness removes the $\theta_4$ term so there is no $CP$ violation at all, the chirality is the transition's postulate, and $g_*=58$ is the one place where the state count is a physical number.

**Source.** `articles_physics/the-sixteen-weyl-fields-above-m-c.md`.

## 10. The Machinery Under the Primordial Action

**Four steps derived instead of cited.** The cyclic trace on $\mathbb{C}^{4}$ with its two printed norms; the normalisation $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$; the curvature's covariance and the Bianchi identity from Jacobi; the Faddeev–Popov insert with one $\zeta$, fifteen adjoint ghosts, and the count they and the fifteen Gauss laws produce together.

$$
\operatorname{tr}(G_{a}^{\dagger}G_{a})=2\ \text{(all fifteen)},\qquad
\operatorname{tr}(D^{2})=12\ \text{(the vacuum direction)},\qquad
15\ \text{ghosts}+15\ \text{Gauss laws}\Rightarrow 78 .
$$

**The non-trivial claim.** The representative and ghost determinants **drop out** of the one-loop master formula because the identity commutes with every generator; the fermion determinant does not, because the Yukawa matrix does not. That asymmetry is the whole one-loop content of the model, and it is a statement about the commutant of the content rather than about the group.

**Source.** `articles_physics/the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.md`.

## 11. The Grid: Counts and Arrays

**One vocabulary, four words.** A *cell* is a position in the $4\times4$ grid, sixteen of them; a *plane* is an unordered pair of indices, six of them, three spatial and three mixed, carrying twelve arrays because each pair has a real and an imaginary one; an *array* is a printed $4\times4$ matrix; a *generator* is one of the fifteen.

$$
16=1+12+3,\qquad 12+3=15,\qquad
\text{trace norms }2\ \text{and}\ 12,\qquad
\text{the two blocks }9+6 .
$$

**The non-trivial claim.** The printed fifteen is **not an orthogonal basis**: the whole $15\times15$ Gram matrix carries exactly one nonzero off-diagonal entry, $\langle d_{2},d_{3}\rangle=-1$, so the $\mathfrak{su}(3)$ Cartan needs one rotation before canonical normalisation, $c_{2}=d_{2}+d_{3}$ and $c_{3}=d_{2}-d_{3}$ of norms squared $2$ and $6$. Every normalisation downstream inherits that rotation, and a reader who skips it gets a factor wrong in the corner.

**Source.** `articles_physics/the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators.md`, `articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.md`.

## 12. The Commutation Table

**Every bracket, counted.** $15\times15=225$ ordered, $105$ independent, $80$ nonzero, $25$ zero off the diagonal, printed block by block: the six real planes closed as $\mathfrak{so}(4)$, the nine imaginary arrays not closed, the six equal-plane brackets generating the Cartan, and the corner meeting twelve brackets at spacing $4$.

**The non-trivial claim.** **Five rules reproduce all $120$ entries with no disagreement.** The table is therefore not a computation to be trusted but a structure to be regenerated: a reader who knows the five rules never needs the printed table, and a reader who has only the table cannot tell a typo from a feature.

**Source.** `articles_physics/the-commutation-table-of-the-fifteen-generators-225-entries-105-independent-80-nonzero-and-five-rules.md`.

## 13. The Rotors

**Every generator, its exponential, and the space that exponential turns.** Three real spatial planes turn the carrier's triple, three mixed planes carry the lepton line into the spatial lines, nine complex arrays turn planes of the six.

$$
\mathrm{SU}(4)\cap\mathrm{SO}(4,\mathbb{C})=\mathrm{SO}(4),\qquad
\text{no exponential of the fifteen is a boost.}
$$

**The non-trivial claim.** The absence of a boost is proved **three ways**, and any one of them is a check on the other two: unit-modulus eigenvalues; $\operatorname{tr}X^{2}\le0$ against $\operatorname{tr}K^{2}=+2$; compactness. Twelve roots lie outside the algebra. The six real planes are left and right rotors at once — a subalgebra, and not a factor.

**Source.** `articles_physics/the-rotors-of-the-fifteen-generators.md`, `articles_physics/construction-of-the-axf-matrices-of-the-rotors.md`.

## 14. The Classification of the Bosons

**One name in every cell.** The grid over $t,x,y,z$ with $B'$ in the corner, $X^{\alpha}$ and $\bar X^{\alpha}$ in the mixed band, and $g_1\dots g_8$ in the spatial block.

$$
\boxed{\;
\underbrace{6}_{\text{leptoquark sextet}}+\underbrace{8}_{\text{gluons}}+\underbrace{1}_{B-L}=15,
\qquad
16\ \text{cells}-1\ \text{trace}=15\ \text{bosons};
\;}
$$

$$
\boxed{\;
15=9+6,\qquad
9=\underbrace{8}_{\text{gluons}}+\underbrace{1}_{B'},\qquad
6=\underbrace{6}_{\text{leptoquarks}} .
\;}
$$

**The non-trivial claim.** The corner is **forced by tracelessness**, so charge quantisation is not imposed on the model — it is the trace condition read on the grid. The spectrum is stated for both phases: all fifteen massless above $M_{\mathrm{VR}}$, the sextet's zero exact and not approximate; below it the nine massless fall into two different reasons and the six sit at $32v^{2}$. The branching $15=\mathbf 8_0\oplus\mathbf 3_{+4/3}\oplus\bar{\mathbf3}_{-4/3}\oplus\mathbf1_0$ is the partition of a fixed frame, not a dynamical result.

**Source.** `articles_physics/classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy.md`.

## 15. The Detail Articles

**Every matrix, every boson, twice.** The fifteen arrays one at a time, fifteen subsections, each title naming the boson before the array: display, cells, spectrum, fate — the twelve plane arrays and the two spatial diagonals at norm $2$ and spectrum $0,0,\pm i$, the corner $iD=\operatorname{diag}(-3i,i,i,i)$ at norm $12$.

$$
m^{2}(X)=v^{2}\operatorname{tr}\bigl(X^{\dagger}[D,[D,X]]\bigr)\in\{0,\ 32v^{2}\}.
$$

**The non-trivial claim.** The companion volume prints the array and its rotor side by side, and the juxtaposition carries the physics: a rotor can carry a cosine that stays, a sine that moves or a phase that multiplies, **a massless boson is a rotor that leaves the vacuum exactly where it was**, and the corner is the only rotor that reaches the centre — four times a turn. The $8+7$ split by the lepton line and the $9+6$ split by the vacuum are two different cuts of the same fifteen, and neither refines the other.

**Source.** `articles_physics/the-15-axf-matrices-of-the-bosons-in-detail.md`, `articles_physics/the-15-axf-matrices-of-the-boson-rotors-in-detail-every-matrix-every-boson-its-entries-its-role.md`.

## 16. The Lagrangian and the Force

**The action the block exists for.**

$$
\mathcal{L}
=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}
+\sum_{f}\bar\xi_{f}\Bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\Bigr)\xi_{f}
+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)-V(\Xi)
+\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\mathrm{gh}}+\mathcal{L}_{\mathrm{Yuk}} .
$$

**The non-trivial claim.** The variation gives $D_{\imath}F_{\imath\jmath}=J_{\jmath}$ with a Gauss law **per generator** and $3\times15$ first-class constraints — so the force content of the model is one connection with fifteen constraints, not a family of forces. Every direction is massless in the phase where the display is written.

**The Feynman rules.** Which of the fifteen couples to which pair of the sixteen, with what group factor, at what normalisation and with which sign; one covariant derivative with one symbolic coupling and four pieces; a vertex budget of seven types; propagators nine massless and six at $32v^{2}$; the family rescaling $\tfrac12$ and $1/\sqrt{24}$, the corner weaker than a plane by $\sqrt{2/24}=0.2887$.

$$
t_{a}=\frac{iG_{a}}{\sqrt{2\,n_{a}}},\qquad
n_{a}=2\ \text{(the fourteen)},\qquad
n_{15}=12\ \text{(the corner)} .
$$

**The non-trivial claim.** The normalisation must be settled **before** any rule, and the trace-norm table hides the oblique Gram entry of §11. The same rotation $c_{2},c_{3}$ appears again here, which is the check that the two articles are one construction.

**Source.** `articles_physics/the-lagrangian-and-the-primordial-model.md`, `articles_physics/the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.md`.

## 17. The Fermion–Connection Vertex

**The sixteen printed entry by entry.** $\xi^{\alpha}_{i}$ with the quartet index slow and the copy index fast, so every array is $X\otimes\mathbb 1_{2}$: a reader reads the top-left block and stops.

**The non-trivial claim.** $B-L$ is carried by the *boson*: $\mp\tfrac43$ for the six that join the lepton line to a spatial line, so that $-1=\tfrac13-\tfrac43$ conserves it exactly. The selection rule is a **count** — eight of the fifteen annihilating $e_{t}$, one multiplying it, six taking it into the triple, $48+8+8=64$ entries per half and $128$ in all.

**Source.** `articles_physics/the-fermion-connection-vertex-in-the-quartet-basis-the-fifteen-read-on-the-sixteen.md`.

## 18. No Confinement Above $M_{\mathrm{VR}}$

**The negative statement the block owes.** Nothing confines above $M_{\mathrm{VR}}$: the coupling there is $\alpha_s\approx0.08$ at $8.17\times10^{-15}$, so the phase is perturbative, and the group is broken at $M_{\mathrm{VR}}$ by $\Xi$, so no confining $\mathrm{SU}(4)$ phase occurs anywhere in the model's history.

**The non-trivial claim.** Two mechanisms are kept apart: **a phase that never exists** and **a phase that confines** are different absences. Eleven e-folds of perturbative coupling separate the transition from any strong dynamics. What the absence forbids: a deconfinement transition, a primordial plasma of free preons, a cosmological relic of the unbroken phase.

**Source.** `articles_physics/no-confinement-above-m-c.md`.

## 19. The Fermion Side: Classification and Yukawa

**Thirty-two states, sixteen fields.** $2\cdot4+2\cdot\bar4=16$ Weyl fields as a product over the quartet index and a copy index, the sum of $B-L$ zero, the $\mathrm{SU}(4)^{3}$ anomaly cancelled by counting $2(+1)+2(-1)$; charge conjugation a permutation of the sixteen with $C^{2}=1$.

**The non-trivial claim.** The model is **closed under $C$ and under $CP$**, where the old chiral pair was closed under $CP$ only. $B-L$ is fixed and $Q$ is not, because the copy index carries no $T_3$ — so the charge table of the sixteen is one row, not two.

**One operator, one matrix, two masses, no phase.**

$$
\mathcal{L}_{Y}=y_{\alpha\beta}\,\bar\xi^{\alpha\dagger}_{\,i}\,\Xi_{ij}\,\xi^{\beta}_{j}+\text{h.c.},
\qquad
M_{\alpha\beta}^{\ \ \ \imath\jmath}=y_{\alpha\beta}\,v\,D_{\imath}\,\delta_{\imath\jmath},
\qquad D=\operatorname{diag}(-3,1,1,1).
$$

**The non-trivial claim.** The parameter count is $8-2-2-2=2$: rephasing and one $\mathrm{U}(2)$ rotation remove six of the eight and leave two eigenvalues. The mass matrix is diagonal in the quartet index and proportional to $y$ in the copy index, hence **the factor three**, $m_{\ell}=3m_{q}$, and the exact block degeneracy because the three spatial lines share the entry $+v$. Four distinct masses come from two numbers: $3v|y_{1}|$, $v|y_{1}|$, $3v|y_{2}|$, $v|y_{2}|$. The factor three is also the model's sharpest wrong number, and the article says so.

**Source.** `articles_physics/classification-of-the-fermions-in-the-primordial-model-sixteen-weyl-fields-closed-under-c-and-cp.md`, `articles_physics/the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.md`, `articles_physics/the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling.md`.

## 20. The Scalar Matrix

**One field, two indices, sixteen real.** A Hermitian $4\times4$ with a lower and an upper index: $15+1=16$ real components, fifteen from the traceless part (which is $\dim\mathrm{SU}(4)$) and one from the trace.

**The non-trivial claim.** The pair of indices is **forced and not chosen**: $\bar\xi\Xi\xi$ needs $\Xi\in\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$, while $\mathbf4\otimes\mathbf4=\mathbf{10}\oplus\mathbf6$ has no $\bar{\mathbf4}$. Thirty-two is the count for a general complex matrix and sixty-four for one carrying the copy index — both wrong here, because in this model the copy index sits on the fermion and on the Yukawa matrix and not on the scalar.

**The potential, and why there is no breaking here.** The minimum sits at $\Xi=0$ above $M_{\mathrm{VR}}$, so the group is exact, every direction is massless, and there is **no breaking, no Goldstone and no mass** in this phase. The vacuum $iD=\operatorname{diag}(-3,1,1,1)$ belongs to the transition, together with the nine eaten directions, and it **cannot be read backwards** into this phase.

**One commutator, four quartics.**

$$
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4A_{a,\imath}[t_{a},\Xi],
\qquad
\operatorname{tr}\Xi^{4},\ \ (\operatorname{tr}\Xi^{2})^{2}\ \text{and the two that carry the trace.}
$$

**The non-trivial claim.** A matrix has two quartics where a vector has one, and **no condition removes the trace**, so two more arrive with it. Sixteen real components against sixteen real equations; the kinetic normalisation is fixed by the trace norm $12$ of the corner direction.

**The one-loop number.**

$$
\text{coefficient of }\rho^{2}\ln\rho\ \text{at sixteen real components: }0.0570\,\lambda_1^{2}.
$$

**The non-trivial claim.** The functional determinant runs over the sixteen entries and the fifteen generators — multiplicity sixteen, trace over the adjoint — and the sign decides whether the symmetric minimum survives the correction. It is a one-loop number for a phase the corpus otherwise describes at tree level: no two-loop, no resummation, and the stability bound is read as a statement about $M_{\mathrm{VR}}$ and not about $\lambda$.

**Source.** `articles_physics/the-scalars-two-indices-and-the-count-sixteen.md`, `articles_physics/the-primordial-potential-one-symmetric-minimum-above-m-c.md`, `articles_physics/the-lagrangian-and-the-scalar-matrix-one-field-one-commutator-four-quartics.md`, `articles_physics/the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.md`.

## 21. Flavour: Two Articles, One Verdict

**The phenomena first, with no theory of them.** Generation, flavour and family kept apart; the index as a column and the flavour as a basis that can be misaligned; the sixteen rows and the twelve measured masses; the three handles — mass independent, lifetime and decay pattern derived from it.

**The inertness lemma.** A copy index of dimension $n$ multiplies the module as $S\to S\otimes\mathbb C^{n}$ with every generator $O\otimes\mathbb 1_{n}$, so the index space is a **commutant** and nothing in the algebra picks a direction inside it: at $n=2$, $[X\otimes\mathbb 1_{2},\mathbb 1_{4}\otimes M]=0$ for every $M$. Three consequences follow — no symmetry measurement distinguishes the copies, no boson changes the index because no generator carries $\alpha$, and the whole difference sits in the Yukawa matrix.

**The non-trivial claim.** The model has **no mechanism of flavour at all**; the measured three-column table is data, and its only mass statement, $m_{\ell}=3m_{q}$, is wrong by $27$. The second article tries the ladder and reports its failure in the corpus's own algebra: the ratio steps $206.77$ and $16.82$ shrink by $12.3$, and integer quanta miss by two and three orders of magnitude. Counted instead in the square root of the ratio, the steps $13.379$ and $58.968$ grow by $3.3326$, and what closes is Koide's relation,

$$
Q=\frac{1+\rho_2+\rho_3}{\left(1+\sqrt{\rho_2}+\sqrt{\rho_3}\right)^{2}}=\frac{2}{3},
\qquad
\rho_2=\frac{m_\mu}{m_e},\quad \rho_3=\frac{m_\tau}{m_e},
$$

with no mass unit in the display — a statement about two ratios and nothing else. **The closure is not derived**, and the section files it as a numerical fact the model cannot explain.

**Source.** `articles_physics/an-introduction-to-flavour.md`, `articles_physics/the-excitation-ladder-theory-of-flavour.md`.

## Summary

**What the part refuses.** A derivation of the group's rank or of the number four; chirality above $M_{\mathrm{VR}}$; a second Yukawa; a seesaw or a neutrino mass; confinement in its own phase; an algebra invariant for the topological density. Each refusal is a stated boundary, and the boundaries are what make the one constructive licence usable.

**Five formulas to keep.**

$$
G=\mathrm{SU}(4),\ \dim15,\ \operatorname{rank}3,\ 15=12+3;\qquad
15=9+6,\quad \dim\mathfrak u(3)=9,\quad 6=6;\qquad
m^{2}=32v^{2}\ (\text{six}),\ 0\ (\text{nine});
$$

$$
b_0=\tfrac{26}{3},\quad \alpha_4(M_P)=0.0165;\qquad
m_{\ell}=3m_{q};\qquad
Q=\tfrac{2}{3}\ \text{(Koide, not derived)}.
$$

**Five results to keep.** The fifteen is $16-1$, and tracelessness forces the corner, which is charge quantisation. One coupling, one connection, fifteen first-class constraints. The printed fifteen is not orthogonal: one Gram entry, $\langle d_{2},d_{3}\rangle=-1$, forces the rotation $c_{2},c_{3}$. No exponential of the fifteen is a boost, proved three ways. The model is vector-like by theorem, so the transition is the only place chirality can enter.

**The ledger.** The group, the count, the arrays, the rotors, the commutation rules, the classification and the action are built. The coupling's value is imported at $M_X$ and run upward. Flavour, the number of generations, the scalar's quartic values and the chirality are not derived. Every number that comes from experiment is marked as such, and the $2.89\times10^{-20}$ pole is arithmetic outside the theory's claim.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $G$ | $\mathrm{SU}(4)$ above $M_{\mathrm{VR}}$, one compact group |
| $15$ | the generators, $16-1$, twelve arrays plus three diagonals |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, the lepton-line direction |
| $X^{\alpha}$, $\bar X^{\alpha}$ | the mixed-band bosons, six, $B-L=\pm\tfrac43$ |
| $B'$ | the corner boson, the fifteenth direction, $\mathrm{U}(1)_{B-L}$ |
| $g_4$, $\alpha_4$ | the one coupling; $\alpha_4=g_4^{2}/4\pi$ |
| $b_0$ | one-loop coefficient, $\tfrac{26}{3}$ for this content |
| $\xi^{\alpha}_{i}$ | the sixteen Weyl fields, quartet index slow, copy index fast |
| $\Xi$ | the Hermitian scalar, $\mathbf{15}\oplus\mathbf1$, sixteen real components |
| $y_{\alpha\beta}$ | the $2\times2$ Yukawa matrix on the copy index |
| $M_{\mathrm{VR}}$ | the transition scale |
| $v$ | the condensate scale, $v\operatorname{diag}(-3,1,1,1)$ |

## Further Reading

Core: `the-primordial-model-four-lines-fifteen-generators-one-declaration`, `the-lagrangian-and-the-primordial-model`, `classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy`, `the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks` (the first article of the companion section). Apparatus: `the-invariant-density-which-pairing-the-action-can-integrate`, `the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop`, `the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen`. Refusals: `the-su4-instanton-a-matrix-transcription-outside-the-algebra`, `an-introduction-to-flavour`, `the-excitation-ladder-theory-of-flavour`.

