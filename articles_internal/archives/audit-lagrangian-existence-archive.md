# __Audit: Does Each Category Have Its Own Lagrangian?__

*Status of this file.* **A review, not an edit.** No article, menu, plan or build file was modified. Every count and line number below is checked against `physics.md` and the article named, as they stand on 2026-11-27. The existence section (§6.4) and the §10 correction were added on 2026-11-28; that update touches no article, menu, plan or build file either.

*The question.* The corpus files Lagrangian articles under spin headings. Does each category have a Lagrangian particular to its spin? Dirac, Proca and Klein–Gordon plainly do. The doubt is $\mathrm{SU}(4)$, $\mathrm{SU}(3)$ and the electroweak sector, where the organising object is a gauge group and not a spin.

*The answer in one paragraph.* **The free-field categories have a spin-specific family. The gauge sectors do not.** For spins $0$, $\tfrac12$ and $1$ the corpus writes a functional whose Euler–Lagrange equation is the parent equation, and the functional changes with the spin: second order for Klein–Gordon and Proca, first order for Dirac, first order in time for Schrödinger. The gauge sectors are the other way round: one model Lagrangian carries terms of several spins, and the spin headings file the terms by the carrier each article writes on. $\mathrm{SU}(4)$ has one transcribed action with a spin-$1$, a spin-$\tfrac12$ and a spin-$0$ piece. QCD has one transcribed action with a spin-$1$ gluon and a spin-$\tfrac12$ quark, plus native spin-$0$ chiral actions that are not QCD. The electroweak sector has one action with spin-$1$ and spin-$0$ terms; its spin-$\tfrac12$ term is named and not expanded. So the right question is not "is there a Lagrangian for this spin" but "is there a derived, transcribed or effective action for this carrier, and which spin does its term carry".

## 1. Two Senses of the Question

**Sense one: a functional for a carrier of spin $s$.** The object is a field of a definite spin, and the question is which action has that field's equation as its Euler–Lagrange equation. Klein–Gordon answers for spin $0$, Dirac for spin $\tfrac12$, Proca for spin $1$. The functional is genuinely spin-specific: the carrier, the derivative order and the bilinear form change with the spin.

**Sense two: a model Lagrangian for a sector.** The object is a gauge group, a representation content and a symmetry-breaking pattern. The question is which action describes the sector. The answer is one action with several terms, each term carrying a different spin. $\mathrm{SU}(4)$, QCD and the electroweak action are of this kind.

The corpus uses the same word for both. Most of the apparent inconsistency comes from that. A sector action is not indexed by spin; it is indexed by the group and the content, and the spin is a property of each term.

**A second distinction, needed before the tables.** Spin fixes the carrier and the derivative order. It does not fix the functional by itself. Spin $0$ has Klein–Gordon, second order and relativistic, and Schrödinger, first order in time. Spin $1$ has Maxwell, massless, and Proca, massive. Spin $\tfrac12$ has Dirac, relativistic, and Pauli, its non-relativistic limit. The functional is indexed by spin *and* stage *and* mass. The general Action section states the same rule: across the five rungs only the order of the kinetic term and the content of the algebraic term change, and nothing else does (`physics.md:524`, `physics.md:574`).

## 2. The Verdict Scale

Five statuses are used below. They are the vocabulary the corpus needs and does not yet use consistently.

| status | meaning |
|---|---|
| **Derived** | The functional is built from the algebra's own elements and operations. The parent equation is the algebra's. |
| **Transcribed** | The functional is standard theory written in the corpus's coordinates. No term follows from the algebra. |
| **Effective** | The functional is a low-energy expansion on an algebra-native carrier, with imported coefficients. |
| **Named** | The functional is written in the literature's notation and not in the algebra. |
| **Absent** | No functional is written. The slot may be empty because the action is elsewhere, because no action is owed, or because a representation is missing. |

The distinction between *derived* and *transcribed* is the one the Sector Hub's one-line answers compress. The distinction between *transcribed* and *effective* is the one the Strong Force's two layers make necessary. The distinction between *named* and *absent* is the one the Rarita–Schwinger article keeps.

Two qualifiers are used in the table. *Piece* means a term of a larger action; it is not a sixth status. *Mixed* means part derived and part transcribed; it is used for the electroweak vector sector, where the adjoint kinematics are the algebra's and the hypercharge assignment is imported.

## 3. The Categories at a Glance

There are thirteen top-level categories. Seven have spin bands and twenty-five action slots between them; six have no bands. The three gauge categories have three bands each, nine slots. The four approximation categories have four bands each, sixteen slots.

A $0/0$ row means the category has no `#### The action` heading. It does not mean the category has no action. Electromagnetism, Symmetry Breaking, Gravity and the Action category carry their actions outside the spin bands.

| category | spin bands | action slots filled / total | what the category actually has | verdict |
|---|---|---|---|---|
| Biquaternion Universe | no | 0 / 0 | the programme and its algebra; no field content | none |
| Relativity | no | 0 / 0 | kinematics; no action claimed | none |
| Action | no | 0 / 0 | the general theory of the Lagrangian; the non-abelian connection action; five rungs | general, carrier-independent |
| Primordial Model ($\mathrm{SU}(4)$) | 3 | 3 / 3 | one transcribed action; gauge, fermion and scalar pieces | one sector action, transcribed |
| Symmetry Breaking | no | 0 / 0 | one Standard Model Lagrangian, four sectors | one sector action, transcribed |
| Strong Force ($\mathrm{SU}(3)$) | 3 | 2 / 3 | transcribed QCD; native chiral actions, three plus the pion specialisation | mixed: transcribed and effective |
| Electroweak Force | 3 | 2 / 3 | one sector action; vector and scalar written; matter named | mixed: transcribed and named |
| Electromagnetism | no | 0 / 0 | one free action and sixteen coupled actions, filed in RQT | spin family, derived |
| Relativistic Quantum Theory | 4 | 3 / 4 | derived Klein–Gordon, Dirac, Proca and Maxwell | spin family, derived |
| Non-Relativistic Approximation of Quantum Theory | 4 | 1 / 4 | derived Schrödinger at spin $0$ | spin family, partial |
| Relativistic Non Quantum Approximation | 4 | 4 / 4 | limits of the RQT actions; Rarita–Schwinger named only | spin family, inherited |
| Non-Relativistic Non Quantum Approximation | 4 | 0 / 4 | classical effects; no action owed | none |
| Gravity and Cosmology | no | 0 / 0 | one quadratic action; exact action absent | one sector action, partial |

**The Action category is not empty of actions.** It holds the general Lagrangian subsection, the non-abelian connection article with the Yang–Mills action (`articles_physics/non-abelian-connections-in-biquaternionic-form.md`), and the second-quantisation article. None is spin-specific. They are the carrier-independent machinery that the sector actions use.

**The architecture is not uniform.** The four approximation categories use the spin band as a genuine classification of parent equations. The three gauge categories use it as a filing device for terms. The six categories without bands are of four kinds: the programme, the kinematics, the general theory of the action, and the model-level actions. A reader who treats all thirteen as the same architecture will read a filing decision as a physics claim.

## 4. The Twenty-Five Action Slots

The table below is the complete list of `#### The action` headings in `physics.md`, in menu order. "Links" is the number of visible article links inside the slot. The status is the one defined in §2.

| # | slot and line | links | status | what is there |
|---|---|---|---|---|
| 1 | Primordial Model > spin $1$ (`physics.md:1135`) | 1 | Transcribed | the full $\mathrm{SU}(4)$ action; gauge, fermion and scalar pieces in one display |
| 2 | Primordial Model > spin $\tfrac12$ (`physics.md:1178`) | 2 | Transcribed, piece | the fermion kinetic term and the Yukawa coupling; the Yukawa article is the diagonalisation, not a second action |
| 3 | Primordial Model > spin $0$ (`physics.md:1204`) | 1 | Transcribed, piece | the scalar matrix; one field, one commutator, four quartics |
| 4 | Strong Force > spin $1$ (`physics.md:1422`) | 1 | Transcribed | QCD: gluon, quark, gauge fixing and ghosts |
| 5 | Strong Force > spin $\tfrac12$ (`physics.md:1463`) | 0 | None: inside QCD | no standalone quark action; the quark term is in row 4 |
| 6 | Strong Force > spin $0$ (`physics.md:1489`) | 4 | Effective | nonlinear sigma model, chiral pion, Skyrme, axion; native carriers, imported coefficients |
| 7 | Electroweak > spin $1$ (`physics.md:1576`) | 4 | Transcribed and mixed | $W$ and $Z$, the weak force, Stueckelberg, the electroweak theory |
| 8 | Electroweak > spin $\tfrac12$ (`physics.md:1617`) | 0 | None: chiral wall | the matter term is named in row 7 and written in the Standard Model transcription |
| 9 | Electroweak > spin $0$ (`physics.md:1655`) | 1 | Transcribed, piece | the Higgs action; the scalar block of row 7 |
| 10 | RQT > spin $1$ (`physics.md:1853`) | 9 | Derived | Proca family, Maxwell, spin-one fluids |
| 11 | RQT > spin $\tfrac12$ (`physics.md:1991`) | 9 | Derived | Dirac family, QED, spin-half fluids |
| 12 | RQT > spin $0$ (`physics.md:2234`) | 12 | Derived; one effective | Klein–Gordon family, interacting scalar, spin-zero and Schrödinger fluids; the Goldstone entry is effective |
| 13 | RQT > other spins (`physics.md:2394`) | 0 | None: elsewhere | Rarita–Schwinger action is named only and filed in RNQ other spins |
| 14 | NRQM > spin $1$ (`physics.md:2480`) | 0 | None: elsewhere and not owed | Proca action is in RQT and RNQ; the spin-one condensate is an energy functional |
| 15 | NRQM > spin $\tfrac12$ (`physics.md:2500`) | 0 | None: elsewhere | Pauli action is in RNQ; the articles here are states and measurements |
| 16 | NRQM > spin $0$ (`physics.md:2565`) | 8 | Derived | Schrödinger family, including the non-quantum limit |
| 17 | NRQM > other spins (`physics.md:2697`) | 0 | None: not owed | anyons, two-spin-half, the qubit; no action claimed |
| 18 | RNQ > spin $1$ (`physics.md:2808`) | 2 | Limit | Proca non-quantum and its coupled form |
| 19 | RNQ > spin $\tfrac12$ (`physics.md:2834`) | 3 | Limit | Dirac non-quantum, Pauli, the coupled Dirac limit |
| 20 | RNQ > spin $0$ (`physics.md:2869`) | 3 | Limit | central scalar, Klein–Gordon non-quantum, the coupled limit |
| 21 | RNQ > other spins (`physics.md:2904`) | 1 | Named only | the Rarita–Schwinger action |
| 22 | NRNQ > vector (`physics.md:2961`) | 0 | None: not owed | elastic displacement and vector effects |
| 23 | NRNQ > intrinsic magnetism (`physics.md:2978`) | 0 | None: not owed | Larmor, Einstein–de Haas, $g-2$ |
| 24 | NRNQ > no intrinsic magnetism (`physics.md:3001`) | 0 | None: not owed | Euler, vorticity, viscosity; viscosity has no action |
| 25 | NRNQ > higher multipole (`physics.md:3069`) | 0 | None: not owed | multipole expansion and the vibrating ellipsoid |

**Counts.** Twenty-five slots; fifteen filled, ten empty. The fifteen filled slots hold sixty-one links. Sixty of those links are Lagrangian-titled articles; the sixty-first is *The Yukawa Sector of the Primordial Model* in row 2. Two more Lagrangian-titled articles sit outside the action slots, which is why the corpus has sixty-two files beginning `the-lagrangian`.

## 5. The Spin-Specific Family Is Real, and the Written Family Ends at Spin One

**The family is derived, and its order changes with the spin.** Klein–Gordon writes one action whose Euler–Lagrange equation is the parent (`articles_physics/the-lagrangian-and-the-klein-gordon-equation.md:5`). Dirac writes one action whose variation gives the parent pair (`articles_physics/the-lagrangian-and-the-dirac-equation.md:5`). Proca writes one action whose variation gives the Proca equation (`articles_physics/the-lagrangian-and-the-proca-equation.md:5`). Schrödinger writes one action whose variation gives the parent (`articles_physics/the-lagrangian-and-the-schrodinger-equation.md:5`). Pauli derives its action from the Dirac action by the non-relativistic limit (`articles_physics/the-lagrangian-and-the-pauli-equation.md:5`). Maxwell writes one free action, one term, and gets both halves of Maxwell from it (`articles_physics/the-lagrangian-and-the-electromagnetic-field.md:5`).

**The order is the spin's signature.** Klein–Gordon and Proca are second order. Dirac is first order. Schrödinger is first order in time. The general Action section states the rule once: across the five rungs only the order of the kinetic term and the content of the algebraic term change (`physics.md:524`, `physics.md:574`). This is the precise sense in which the Lagrangian "depends on the spin". The spin fixes the carrier and the derivative order. It does not fix the rest.

**The written family ends at spin $1$; the next case is named only.** The Rarita–Schwinger article opens with the plain statement: the family has the equation and does not have the action (`articles_physics/the-lagrangian-and-the-rarita-schwinger-equation.md:5`). Its ledger marks the standard action as "named and not written" (`articles_physics/the-lagrangian-and-the-rarita-schwinger-equation.md:113`). The reason is one missing object: an element or a pair of elements of $\mathbb{B}$ that contracts the vector index with the field's chiral structure and is not simply the frame. The article states what the action must contain, what the variation would have to reproduce, and why the absence is not an oversight. So the claim "every spin has its Lagrangian" is false at $\tfrac32$, and the corpus says so.

**The next written case is spin $2$, and it is quadratic only.** Linearised gravity has a quadratic action, the second variation of the Einstein–Hilbert action, written on the frame perturbation (`articles_physics/the-lagrangian-and-linearised-gravity.md:5`). The exact action is not written. The exact-gravity ledger says "gravitational, quadratic: yes" and "gravitational, exact: not yet" (`articles_physics/the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.md:13`). The article's own summary is that the gravitational sector has one action and needs its exact form, its boundary term and its coefficients (`articles_physics/the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.md:234`). So spin $2$ has a quadratic action, not an exact one.

**Spin does not uniquely fix the functional.** Spin $0$ has Klein–Gordon and Schrödinger. Spin $1$ has Maxwell and Proca. Spin $\tfrac12$ has Dirac and Pauli. The stage and the mass are independent inputs. A table of "one Lagrangian per spin" would therefore be wrong even inside the derived family. The correct statement is: each spin has a family of actions, and the family is indexed by spin, stage and mass.

## 6. The Gauge Sectors Are One Action, Not One per Spin

### 6.1 $\mathrm{SU}(4)$

**One action, three pieces.** *The Lagrangian and the Primordial Model* writes the action in one display: $-\tfrac14\sum F_{\imath\jmath}F_{\imath\jmath}$ traced over the fifteen with one coupling, then the boson, fermion and scalar pieces together (`articles_physics/the-lagrangian-and-the-primordial-model.md:5`). The spin-$1$ article is the whole display. The spin-$\tfrac12$ article writes the fermion kinetic term and the Yukawa coupling (`articles_physics/the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling.md:7`). The spin-$0$ article writes the scalar matrix (`articles_physics/the-lagrangian-and-the-scalar-matrix-one-field-one-commutator-four-quartics.md:5`). These are not three independent Lagrangians. They are one Lagrangian and two expansions of its pieces.

**The action is transcribed, not derived.** The article's third point is the status: $\mathrm{SU}(2)$ is written *in* the algebra; $\mathrm{SU}(4)$ is written *on* it. The compact group of $\mathbb{B}$ is $\mathrm{U}(2)$, of real dimension four, and fifteen generators do not fit inside four. "So the action below is a transcription and not a derivation" (`articles_physics/the-lagrangian-and-the-primordial-model.md:27`). The spin dependence is real, but it is the derivative order and the representation of each piece, not a property of the gauge group.

**The answer for $\mathrm{SU}(4)$.** Yes, there is a term for each of the three spins. No, there is not a separate Lagrangian per spin. The whole is one transcribed action, and the three menu articles are three views of it.

### 6.2 $\mathrm{SU}(3)$

**QCD is one transcribed action with two spin terms.** Everything below the QCD article's introduction is standard theory, written in the corpus's coordinates; it is standard input, not a framework result (`articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md:5`). The Lagrangian is $-\tfrac14\sum GG$ plus a quark term plus gauge fixing plus ghosts (`articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md:438`). The gluon term is spin $1$. The quark term is spin $\tfrac12$. They are in one article, and the article is filed at spin $1$ because the gauge field is its subject.

**The spin-$\tfrac12$ slot is empty because the quark is inside the spin-$1$ article.** There is no standalone colour-carrying spin-$\tfrac12$ action. This is not a gap in the way the Rarita–Schwinger absence is a gap: the term exists, in the transcribed QCD display. What does not exist is a separate article that puts a functional on the quark alone.

**The spin-$0$ actions are effective, not QCD.** Four articles sit in the strong spin-$0$ slot: the nonlinear sigma model, the chiral theory of the pion, the Skyrme model and the axion. The first, third and fourth are the three actions the strong internal note counts; the chiral theory is the pion specialisation, the fourth just outside the family. All four are written on the algebra's own chiral field, and their coefficients are imported. The strong internal note states the boundary exactly: three actions exist without a colour label, and "none is an action of QCD" (`articles_internal/internal-summaries-physics/internal-summary-physics-of-the-strong-interaction.md:481`). So the strong category has two layers: a transcribed fundamental QCD action and native low-energy effective actions. It has no native gluon action.

**The answer for $\mathrm{SU}(3)$.** Yes, there is a QCD Lagrangian, and it carries a spin-$1$ and a spin-$\tfrac12$ term. No, there is not a family of strong Lagrangians indexed by spin. The spin-$0$ articles are a different layer, not the spin-$0$ part of QCD.

### 6.3 Electroweak

**One sector action, written in two phases.** *The Lagrangian and the Electroweak Theory* writes the one Lagrangian in its unbroken and broken phases. The article is explicit about the limit: the corpus has the group, the hypercharge assignment, the doublet, the potential, the connection masses, the quotient and the parity lock, but "it does not have the electroweak Lagrangian in one display" before this article, and it has no quantised electroweak theory at all (`articles_physics/the-lagrangian-and-the-electroweak-theory.md:5`).

**The matter term is named and not expanded.** The display carries $\mathcal{L}_{\mathrm{matter}}$, "the fermion kinetic terms with their covariant derivatives and the Yukawa couplings, which this article names and does not expand" (`articles_physics/the-lagrangian-and-the-electroweak-theory.md:33`). That is the spin-$\tfrac12$ term. It is not absent from the action; it is absent from the display.

**Three of the four spin-$1$ articles are one action and its readings.** $W$ and $Z$ are the connection and scalar part of the sector's complete action (`articles_physics/the-lagrangian-and-the-w-and-z-bosons.md:5`). The weak-force article is the charged-current term of the same action, with the neutral sector dropped (`articles_physics/the-lagrangian-and-the-weak-force.md:5`). The electroweak-theory article is the sector action itself. The Stueckelberg article is a neighbouring abelian model, filed beside the sector because that is where a massive vector is discussed, not because the sector uses it (`articles_physics/the-lagrangian-and-the-stueckelberg-mechanism.md:5`). The Higgs article is the scalar block (`articles_physics/the-lagrangian-and-the-higgs-field.md:5`). So the slot does not hold five independent Lagrangians: it holds one sector action, three of its readings, one neighbouring model and one scalar block.

**The answer for the electroweak sector.** Yes, there is one Lagrangian, and it carries spin-$1$ and spin-$0$ terms. Yes, it has a spin-$\tfrac12$ term, but that term is named and not expanded. No, there is no standalone spin-$\tfrac12$ electroweak Lagrangian. The reason is the chiral wall, and §8 states it.

### 6.4 Existence: Which $\mathrm{SU}(4)$ and $\mathrm{SU}(3)$ Spins Can Have a Lagrangian

**"One action, several pieces" is a statement about counting; it does not answer whether a given spin can have an action at all.** That is decided by four filters, and a spin fails if it fails any one. The filters are the corpus's own: *The Carrier Roster* fixes what the algebra can carry (`articles_physics/the-carrier-roster-three-spins-and-no-fourth.md:5`); *What a Group Can Accept* fixes what a group can accept (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md:13`); invariance fixes which terms survive (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md:49`); and the corpus's reach fixes whether the survivor can be written natively or only transcribed (`articles_physics/the-lagrangian-and-the-primordial-model.md:27`). Filing is a fifth, editorial question and not a filter.

**Filter one, the roster.** The algebra carries three carriers and no fourth: the line $\mathbb{R}e_t$, dimension $1$, spin $0$; the plane $\Sigma(\vec u)$, dimension $2$, spin $\tfrac12$; and the vector part $\mathfrak{k}$, dimension $3$, spin $1$ (`articles_physics/the-carrier-roster-three-spins-and-no-fourth.md:5`, `articles_physics/the-carrier-roster-three-spins-and-no-fourth.md:49`). Any spin outside $\{0,\tfrac12,1\}$ has no carrier in any sector. Spin $\tfrac32$ is named and not written for that reason; spin $2$ exists only as the symmetric square of the vector carrier, which is a composite and not a carrier (`articles_physics/the-carrier-roster-three-spins-and-no-fourth.md:55`).

**Filter two, acceptance.** A carrier becomes a field only if the group has a representation of its dimension and reality type; if it does not, "there is no field, and the sector has no action at that spin — not a missing action, an absent object" (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md:13`). The table for the two sectors is (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md:26`):

| sector | spin $0$ (line, dim $1$) | spin $\tfrac12$ (plane, dim $2$) | spin $1$ (vector, dim $3$) |
|---|---|---|---|
| $\mathrm{SU}(4)$ | accepted, as the matrix $\mathbf{15}\oplus\mathbf{1}$ (a quartet is a different, cheaper choice) | accepted, fundamental $\mathbf4\oplus\bar{\mathbf4}$ | accepted, adjoint $\mathbf{15}$ |
| $\mathrm{SU}(3)$ | **declined** — no fundamental singlet; no scalar gluon | accepted, triplet $\mathbf3$ | accepted, octet $\mathbf8$ |

**Filter three, admission.** A field can exist and its term still be forbidden. The gauge mass is the case in both sectors: a mass term for the gluon or for the $\mathrm{SU}(4)$ vector is not invariant, so no massive-vector (Proca) action is admitted for a connection (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md:50`; the QCD article gives the contrast — the quark mass is allowed, `articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md:45`). The mass must come from a scalar vacuum, which is a different term and a different sector.

**Filter four, write-ability.** The field and the term can both exist and the algebra still not state the action natively. This is where the two sectors agree: both groups are *outside* the algebra. The compact group of $\mathbb{B}$ is $\mathrm{U}(2)$, of real dimension four, and neither fifteen $\mathrm{SU}(4)$ generators nor eight $\mathrm{SU}(3)$ generators fit inside four (`articles_physics/the-lagrangian-and-the-primordial-model.md:27`, `articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md:5`). So every $\mathrm{SU}(4)$ piece and every QCD term is transcribed, not derived. The strong spin-$\tfrac12$ term is not declined — the triplet accepts it — and it is written inside the QCD display, so it needs no separate article (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md:35`). What the algebra cannot write is a *derived* gluon or quark action, because it has no $\mathrm{SU}(3)_c$ connection and no triplet module.

**Two questions, answered separately.** *Is there an action at this spin, and does it do anything?* is a question about physics. *Can that action be derived from the algebra?* is a question about provenance. In both sectors the two answers come apart, so the table gives them separate columns, and the last column must not be read as the third.

| sector | spin | an action exists? | what it yields | provenance |
|---|---|---|---|---|
| $\mathrm{SU}(4)$ | $1$ | yes — the Yang–Mills term over the fifteen | one equation $\sum\varepsilon DF=+g_{4}j$ and fifteen Gauss laws; $15\times2$ connection degrees of freedom | transcribed |
| $\mathrm{SU}(4)$ | $\tfrac12$ | yes — the sixteen Weyl kinetic term and the Yukawa term | $32$ states; the mass relation $m_{\ell}=3m_{q}$ from two Yukawa eigenvalues | transcribed |
| $\mathrm{SU}(4)$ | $0$ | yes — the matrix $\mathbf{15}\oplus\mathbf{1}$ with $V(\Xi)$ | $16$ real components, four quartics, the one-loop effective potential | transcribed |
| $\mathrm{SU}(3)$ | $1$ | yes — the gluon term | the three- and four-gluon vertices, each read off the display | transcribed |
| $\mathrm{SU}(3)$ | $\tfrac12$ | yes — the quark term, inside the QCD display | the quark–gluon vertex; $R$, $\pi^{0}$, the $Z$ width | transcribed |
| $\mathrm{SU}(3)$ | $0$ | no coloured scalar; only colour-singlet *effective* actions | $\sigma$, Skyrme, axion, each with an imported coefficient | effective, not QCD |
| both | $\tfrac32$, $2$ | no | — | absent: no carrier |

**"Transcribed" is not "empty", and it is not "leads to nothing".** Every transcribed row above is a complete functional: it has a variation, equations of motion, a constraint count, vertices and observables. The $\mathrm{SU}(4)$ action is the corpus's most complete construction — one coupling, seven terms, one equation and fifteen Gauss laws, with the counts $15\times2$, $32$ and $16$, all reading off the same display (`articles_physics/the-lagrangian-and-the-primordial-model.md:25`). The QCD action likewise yields its four vertices, and "every number in the Feynman rules was derived from that Lagrangian rather than quoted" (`articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md:438`). **The transcription verdict states what the framework may claim as its own result, not whether the Lagrangian works.** It works; the algebra did not write it.

**What transcription costs, stated exactly.** Three things are the corpus's and one is not (`articles_physics/the-lagrangian-and-the-primordial-model.md:29`). The corpus supplies the identification of the fifteen printed arrays with a set $t_{a}$ satisfying $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ — one integer rotation and one rescaling — the distinction between the matrix trace and the informational pairing, and the ceiling statement itself. The Yang–Mills action with matter is not the corpus's: "its derivation is a page of any text". So $\mathrm{SU}(4)$ cannot be presented as a prediction of the algebra. **That, and only that, is what "derived impossible" means: the algebra does not generate the group, while the action generated from the group works normally.**

**Derivation is blocked in a second, sharper way, and the two sectors differ.** For $\mathrm{SU}(4)$ the carrier content is accepted and the action is written on a $4\times4$ representation of the algebra's own matrix algebra: it is written *on* the algebra (`articles_physics/the-lagrangian-and-the-primordial-model.md:27`). For $\mathrm{SU}(3)$ even that is unavailable — there is no triplet module, and the octet is reached only by enlarging to $M_{2}(\mathbb{B})\cong M_{4}(\mathbb{C})$ and writing a $3\times3$ block (`articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md:438`). Both are transcribed; $\mathrm{SU}(3)$ is the further of the two from the algebra.

**What genuinely cannot exist, in four separate senses:**

- **No carrier.** $\tfrac32$ and $2$, and every spin outside $\{0,\tfrac12,1\}$ (`articles_physics/the-carrier-roster-three-spins-and-no-fourth.md:49`). There is no field, so there is nothing for an action to be written on. This is the only case of a spin that simply has no Lagrangian.
- **The group declines the representation.** $\mathrm{SU}(3)$ spin $0$ as a coloured object: the singlet carries no colour, so there is no scalar gluon (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md:35`). The colour-singlet chiral actions are a different layer, not the spin-$0$ part of QCD.
- **Invariance forbids the term.** A gauge mass for the $\mathrm{SU}(4)$ or $\mathrm{SU}(3)$ vector (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md:50`); and a $\mathrm{SU}(4)$ scalar *quartet* carrying a fermion mass, since $\mathbf4\otimes\mathbf4=\mathbf6\oplus\mathbf{10}$ has no $\bar{\mathbf4}$ (`articles_physics/the-lagrangian-and-the-primordial-model.md:103`). The field exists; the term does not.
- **The native action cannot be written.** A *derived* $\mathrm{SU}(4)$, gluon or quark action (`articles_physics/the-lagrangian-and-the-primordial-model.md:27`, `articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md:5`). The transcribed action exists and is used; the derivation does not.

**The one-line form.** In $\mathrm{SU}(4)$ every carrier has a working transcribed action and none has a derived one; no spin is declined by the group, but the vector mass is forbidden. In $\mathrm{SU}(3)$ a working transcribed action exists for spins $\tfrac12$ and $1$, spin $0$ is declined as a coloured object, and the vector mass is forbidden. Outside the roster there is no action at all. **Only the last of these is "no Lagrangian". The transcribed rows are "a Lagrangian the algebra did not write", which is a different and much weaker complaint.**

**A correction to §10.** §10 lists "strong spin $\tfrac12$ as a colour triplet" under *Wall: the algebra cannot carry the representation*. The group does not decline it: the triplet accepts the spinor (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md:35`). Two different filters are being run as one. The *group* accepts the triplet; the *algebra* does not contain $\mathrm{SU}(3)_c$ or a triplet module, so the *derived* action is blocked; and the *term* is written inside QCD, so the slot is empty for filing, not for want of a field. The only group-declined case in the two sectors is $\mathrm{SU}(3)$ spin $0$. The corrected classification is: strong spin $\tfrac12$ = filing (term inside QCD), with a write-ability wall only against the derived action; $\mathrm{SU}(3)$ spin $0$ = group-declined; electroweak spin $\tfrac12$ = write-ability wall (group accepts, algebra cannot write).


## 7. The Strong "No Action" Sentence Is Scoped

**The sentence.** The Sector Hub says: "The strong sector has no action and cannot have one in this algebra" (`articles_physics/the-sector-hub-what-the-lagrangian-family-reaches-in-each-sector.md:7`). The exact-gravity ledger repeats it: "strong | none, and cannot be" (`articles_physics/the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.md:12`).

**The counter-evidence in the same corpus.** The strong menu has a QCD Lagrangian article (`physics.md:1422`) and four chiral Lagrangian articles (`physics.md:1489`). The QCD article says it is transcribed, not derived (`articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md:5`). The strong internal note counts "one spin-$1$, transcribed" and "three spin-$0$ in the family and a fourth just outside it" (`articles_internal/internal-note-on-the-spin-of-the-lagrangian-articles.md:7`). So the category does have actions.

**The reconciliation.** The hub's sentence is true only under an unstated scope: there is no *derived gluon action in the algebra's own variables*. It is false under the literal reading: there are Lagrangian articles in the strong category. The physics is not in dispute. The status language is.

**The fix is one sentence, not a rewrite.** In the hub and in the exact-gravity ledger, the strong row should read: "no derived gluon action; the category carries a transcribed QCD Lagrangian and native chiral effective actions". If the author prefers to keep the strong claim, it needs the clause "in the algebra's own variables" after the word *action*. The same clause resolves the apparent conflict with the QCD article without changing a single equation.

## 8. The Electroweak Spin-$\tfrac12$ Slot Is the Chiral Wall

**The slot is empty.** `physics.md:1617` has no links. The sector action names $\mathcal{L}_{\mathrm{matter}}$ and does not expand it (`articles_physics/the-lagrangian-and-the-electroweak-theory.md:33`).

**The reason is the letter law.** A left multiplication applies the same element to both chiral parts of the field. An action that applies the same element to both parts cannot give them separate charges, whatever the element is. Independent charges need the right slot and an element of two unequal values; a central multiplier gives the same factor on both sides. The electroweak internal note states the result: "The three obstructions of the part are one obstruction stated at three spins" (`articles_internal/internal-summaries-physics/internal-summary-physics-of-the-electroweak-interaction.md:95`). The scalar row is trivial, the vector row is the adjoint and works, and the fermion row fails. The spin-$\tfrac12$ slot is the fermion row.

**The Standard Model transcription writes the term.** *The Standard Model and the Lagrangian* writes the four sectors in one expression, including the fermion term and the Yukawa matrices (`articles_physics/the-standard-model-and-the-lagrangian-four-sectors-in-one-expression.md:5`). Its standing is explicit: the expression is standard theory, transcribed, not derived (`articles_physics/the-standard-model-and-the-lagrangian-four-sectors-in-one-expression.md:13`). So the spin-$\tfrac12$ term exists at the Standard Model level. It does not exist as a framework article, and the reason is structural.

**The answer for the electroweak spin-$\tfrac12$ slot.** It is not an oversight and it is not a filing accident. The corpus can write the term only by transcription, and it does so in the Standard Model article. A standalone electroweak spin-$\tfrac12$ Lagrangian would either be the transcription again or would require the right-slot construction the algebra does not have.

## 9. The Sixty-Two Titles Are Not Sixty-Two Lagrangians

**The count.** Sixty-two files begin `the-lagrangian`. Sixty of them are linked inside the twenty-five action slots. Two are outside: *The Lagrangian and the Second Quantisation* (`physics.md:894`) and *The Lagrangian and the Topologically Massive Connection* (`physics.md:1978`). Neither changes a category verdict. The first is the general action-to-quantum step in the Action category. The second is a neighbouring $2+1$-dimensional model in the RQT spin-$1$ band. A sixty-third action-bearing article is not titled `the-lagrangian`: *Non-Abelian Connections in Biquaternionic Form* contains the Yang–Mills action (`articles_physics/non-abelian-connections-in-biquaternionic-form.md`). The internal note counts it as the one Lagrangian article of the connection-structure section (`articles_internal/internal-note-on-the-spin-of-the-lagrangian-articles.md:7`). It is general, not spin-specific, and it is the machinery the $\mathrm{SU}(4)$ and QCD transcriptions use.

**The titles overcount the actions.** The twelve links in the RQT spin-$0$ slot are not twelve independent Lagrangians. They are the Klein–Gordon action in element, polar, momentum and coupled forms; the spin-zero and Schrödinger fluid readings; the interacting scalar; and the Goldstone effective action. The nine Proca links and the nine Dirac links are similar. The corpus says so at the top of the articles. The Klein–Gordon pair are "the same functional written in two coordinate systems" (`articles_physics/the-lagrangian-and-the-klein-gordon-equation.md:5`). The Dirac pair differ more, because the polar action carries constraints the element action does not, but they are the same theory (`articles_physics/the-lagrangian-and-the-dirac-equation.md:5`). The coupled and momentum articles add a source or change the chart; they do not add a new parent.

**The audit counts actions, not titles.** The number of distinct actions is the number of parent equations plus the number of sector actions, not sixty-two. A reader who counts titles will conclude that the corpus has a Lagrangian for every occasion. It does not. It has a small number of actions written many times.

## 10. The Empty Slots Are Four Kinds

**The grid.** The four approximation categories form a $2\times2$ grid: relativistic or non-relativistic, quantum or non-quantum. The action is written at the stage where the parent equation lives, and the other stages inherit it, omit it, or name it. The grid makes the empty slots readable.

| spin | relativistic quantum | relativistic non-quantum | non-relativistic quantum | non-relativistic non-quantum |
|---|---|---|---|---|
| $1$ | Proca, Maxwell (derived) | Proca limit | none: condensate energy functional | none: vector effects |
| $\tfrac12$ | Dirac, QED (derived) | Dirac limit, Pauli (derived limit) | none: states and measurements | none: magnetism |
| $0$ | Klein–Gordon, central scalar (derived) | central scalar, Klein–Gordon limit | Schrödinger (derived) | none: fluid and elastic effects |
| other | none: Rarita–Schwinger named in RNQ | Rarita–Schwinger named only | none: anyons | none: multipoles |

**Four kinds of empty slot.** *Elsewhere*: the action is in another section (Pauli in RNQ, Rarita–Schwinger in RNQ, Proca in RQT). *Not owed*: the band's subject is a state, a measurement or a classical effect, and no action is claimed (NRQM spin $\tfrac12$ and other spins; all four NRNQ bands). *Wall*: the carrier or its native action is blocked, in three different ways: $\mathrm{SU}(3)$ spin $0$ is declined by the group (no scalar gluon); electroweak spin $\tfrac12$ is accepted by the group but cannot be written natively (the chiral wall); strong spin $\tfrac12$ is accepted by the group as a triplet, has no derived action because the algebra lacks a colour connection, and its term is written inside QCD — so its slot is a filing decision, not a wall. *Named only*: the Rarita–Schwinger action. **Only the first of these three is a group-declined carrier; §6.4 sorts the rest.**

**Only two of the ten empty slots are framework gaps.** The electroweak spin-$\tfrac12$ slot is a gap, and it is written only by transcription in the Standard Model article. The RQT other-spins slot is a gap, and the Rarita–Schwinger article records it as an absence. The strong spin-$\tfrac12$ slot is not a gap: the quark term is in the QCD article. The three NRQM empty slots and the four NRNQ empty slots are filing decisions or principled absences. In particular, the NRNQ viscosity article is covered by the Helmholtz theorem: the viscous term has no action (`articles_physics/the-inverse-problem-of-the-calculus-of-variations-helmholtz-conditions.md:5`). Filling that slot would contradict a theorem.

## 11. The Rule

**The band records the spin of the field whose action the article writes, not the spin content of the force.** The internal spin note states the rule (`articles_internal/internal-note-on-the-spin-of-the-lagrangian-articles.md:5`). The electroweak part writes vector actions because its business is the mass of a vector. The strong part writes scalar actions because the one object the algebra owns in that sector is a unit quaternion. The rule is not a filing accident: moving the Higgs article to spin $1$ would make it false, and moving QCD to spin $0$ would make it false (`articles_internal/internal-note-on-the-spin-of-the-lagrangian-articles.md:87`).

**A sector Lagrangian is a sum over representations.** Each term carries the spin of the field in that representation. The gauge group fixes which representations exist. The spin fixes the derivative order and the bilinear structure of each term. The two questions are independent, and the corpus's tables should ask them separately.

**The precise answer to the author's examples.** Dirac, Proca and Klein–Gordon each have a derived action whose form depends on the spin. $\mathrm{SU}(4)$ has one transcribed action with three spin pieces. $\mathrm{SU}(3)$ has one transcribed QCD action with spin-$1$ and spin-$\tfrac12$ terms, plus native spin-$0$ effective actions that are not QCD. The electroweak sector has one action with spin-$1$ and spin-$0$ terms, and a spin-$\tfrac12$ term that is named and not expanded. There is no separate Lagrangian per spin in any of the three gauge sectors. There is one Lagrangian per sector, with a spin-dependent term structure.

## 12. What the Audit Recommends

**1. Adopt the five-status vocabulary.** Every action-bearing article and every sector ledger should say *derived*, *transcribed*, *effective*, *named* or *absent*. The words "has an action" and "has no action" are too coarse for a corpus that contains all five.

**2. Add a scope sentence to the strong row.** The Sector Hub and the exact-gravity ledger should say "no derived gluon action" rather than "no action", and should name the transcribed QCD action and the native chiral effective actions. This is a one-sentence change in two places.

**3. Add cross-references to the two empty spin-$\tfrac12$ slots.** The strong slot should point to the quark term in the QCD article. The electroweak slot should point to the named matter term in the electroweak action and to the Standard Model transcription. A reader who lands on the empty slot should not conclude that the term does not exist.

**4. Label the $\mathrm{SU}(4)$ spin-$\tfrac12$ and spin-$0$ articles as pieces.** They are expansions of the one action, not independent functionals. The label can be a sentence in the introduction, not a menu change.

**5. Decide the Rarita–Schwinger placement.** The action article sits in RNQ other spins, while the RQT other-spins slot is empty. Either move the action article to the RQT slot or add a cross-reference from it. The absence is real; the filing should not make it look like a different absence.

**6. Do not fill the NRNQ slots.** The absence is principled. The viscosity case is a theorem, and the other three bands are effects, not field theories.

**7. If a single answer table is wanted, put it in the Action category.** A "Lagrangian ledger" with columns sector, spin, term, status and article would answer the author's question once. It should not be repeated in each sector. The Action category is the carrier-independent home for it.

**8. No article edits without approval.** These are proposals. The audit does not change a menu, an article or a build file.

## 13. Verification

**Counts.**
- Thirteen top-level categories in `physics.md`.
- Seven categories with spin bands: Primordial Model, Strong Force, Electroweak Force, RQT, NRQM, RNQ, NRNQ.
- Twenty-five `#### The action` slots; fifteen filled, ten empty.
- Sixty-one links in the slots; sixty Lagrangian-titled, one not (*The Yukawa Sector*).
- Sixty-two files beginning `the-lagrangian`; two outside the slots (*Second Quantisation*, *Topologically Massive Connection*). A sixty-third action-bearing article, *Non-Abelian Connections*, is not titled `the-lagrangian` and sits in the Connection Structure.
- The internal spin note's sector counts match the menu: electroweak $4+1+0$; strong $1+0+3$ in the family plus the pion article just outside it. The menu counts for the four approximation categories are RQT $9+9+12+0$, RNQ $2+3+3+1$, NRQM $0+0+8+0$, NRNQ $0+0+0+0$.

**Citations.** Every status claim in §5–§8 has a line citation to the article's own introduction or ledger. The menu line numbers are from `physics.md` as it stands. The article line numbers are from the files as they stand.

**No edits.** Only this file was created. No article, menu, plan, build file or memory file was modified.

## 14. What This Audit Does Not Claim

**It does not claim the physics is wrong.** The QCD Lagrangian, the electroweak action, the chiral effective actions and the gravitational quadratic action are all correctly described in their own articles. The audit is about the status language, not the equations.

**It does not claim every empty slot should be filled.** Eight of the ten empty slots are elsewhere, not owed, or inside another article. Only the electroweak chiral fermion and the Rarita–Schwinger action are framework gaps, and the first is written by transcription in the Standard Model article.

**It does not claim spin uniquely fixes the Lagrangian.** Klein–Gordon and Schrödinger are both spin $0$. Maxwell and Proca are both spin $1$. Dirac and Pauli are both spin $\tfrac12$. Spin is one input among three: spin, stage and mass.

**It does not claim the strong sector has a native action.** It has a transcribed QCD action and native effective actions. The native gluon action is forbidden by the compact-sector theorem, and the audit does not dispute that.

**It does not propose article text.** It proposes a vocabulary and a set of scope sentences. Writing them is a separate pass, under the author's approval.

## Appendix A — The Genuine Actions, Enumerated by Category

### A.1 The rule, and why the polar forms are not separate

**A functional is genuine when it changes the fields, the terms, or the order of the equation.** It is not genuine when it changes only the chart, the variables, or the Fourier frame.

The corpus says this itself. Each polar Lagrangian is a substitution of the polar word into its element-form action:

- *Proca in Polar Variables*: "substitutes the polar word of the material sector into the Proca action … It is the polar **companion** of *The Lagrangian and the Proca Equation*" (`articles_physics/the-lagrangian-and-the-proca-equation-in-polar-variables.md:5`). Its own verdict: "the Euler–Lagrange equations in the chart vanish **if and only if** the element-form equation holds" (`:106`); "The polar variational principle is a **coordinate change** of a standard variational problem … **It is not a new principle**" (`:237`).
- *Dirac in Polar Variables*: "The action is the element-form companion's" (`...:5`).
- *Schrödinger in Polar Variables*: "substitutes the same word into the *action*" (`...:5`).
- *Klein–Gordon in Polar Variables*: "substitutes the complete polar decomposition into the Klein–Gordon action" (`...:5`).

The Action category states the general rule once. *Five Steps from a Lagrangian to Fluid Equations*: S2 is "the polar word as a **bijection on the invertibles**, $1+1+3+3=8$"; and "**The polar substitution gives the coordinates and not the slots**", "the fluid equations are the field equation rewritten — **same content, different warrant, and a smaller domain**" (`articles_physics/five-steps-from-a-lagrangian-to-fluid-equations.md:301`, `:265`).

The fluid articles are a third dress on the same functional. *Spin-Half Fluid*: "**The action is the element action of** *The Lagrangian and the Dirac Equation in Polar Variables*, and the spatial derivatives are set to zero" (`articles_physics/the-lagrangian-and-the-spin-half-fluid.md:25`). *Spin-One Fluid*: "the action written in it is **the Proca action and nothing else**" (`articles_physics/the-lagrangian-and-the-spin-one-fluid.md:5`).

**Two collapses found by checking, not assumed.** The Dirac article titled *in the non-quantum limit* reproduces the polar boxed functional verbatim — so for a first-order action the classical rung adds nothing. And the Schrödinger fluid articles are filed in the RQT spin-$0$ slot although they are readings of the non-relativistic action; they are counted under NRQM and cross-referenced from RQT.

### A.2 What counts, and what does not

| operation | genuine? | why |
|---|---|---|
| element $\to$ polar | **no** | a bijection on the invertibles; the same equations by change of variables |
| element $\to$ momentum space | **no** | a Fourier transform; the symbol is the same functional |
| element $\to$ frequency domain | **no** | a Fourier transform in time alone |
| polar $\to$ fluid variables $(\varrho,S,u)$ | **no** | the same coordinates renamed; the articles say so |
| homogeneous truncation (spin fluids) | **no** | the polar form with the spatial derivatives set to zero |
| add a connection | **yes** | a second field enters |
| add an interaction, a source or a mass | **yes** | the algebraic term changes, so the equation gains a power |
| take a rung limit | **yes**, when it drops a term | the density's second derivative or the gradient goes; the order changes |
| drop a sector (charged current, neutral sector) | **yes** | the field content shrinks |
| rename a phase or a radial chart | **no** | the same functional with the scalar shifted |

### A.3 The inventory

| category | articles in action slots | genuine actions |
|---|---|---|
| Primordial Model, $\mathrm{SU}(4)$ | 4 | **1** |
| Strong Force, $\mathrm{SU}(3)$ | 5 | **5** |
| Electroweak Force | 5 | **6** |
| Symmetry Breaking | one article outside the slots | **1** |
| Relativistic Quantum Theory | 30 | **12** |
| Non-Relativistic Approximation | 8 | **4** |
| Relativistic Non-Quantum | 8 | **8** |
| Non-Relativistic Non-Quantum | 0 | **0** |
| Action | three articles outside the slots | **3** |
| Gravity and Cosmology | 0 | **1** |
| **total** | **60 in slots, 64 with the four outside** | **41** |

**Sixty-four action-bearing articles reduce to forty-one actions.** Eighteen are readings of another article's action; four state no action at all (Rarita–Schwinger marks its display *named*, the Yukawa article is a diagonalisation, and the two $\mathrm{SU}(4)$ spin-$\tfrac12$ and spin-$0$ articles are pieces of the one sector action).

### A.4 Primordial Model, $\mathrm{SU}(4)$ — 1 action

| # | action | what it is | readings and pieces |
|---|---|---|---|
| 1 | The $\mathrm{SU}(4)$ action | $-\tfrac14\sum F_{\imath\jmath}F_{\imath\jmath}$ over the fifteen generators with one coupling, plus boson, fermion, scalar, Yukawa, gauge-fixing and ghost pieces in one display. **Transcribed**: "$\mathrm{SU}(2)$ is written *in* the algebra; $\mathrm{SU}(4)$ is written *on* it" (`articles_physics/the-lagrangian-and-the-primordial-model.md:27`) | the spin-$\tfrac12$ article expands the fermion kinetic term and the Yukawa coupling; the spin-$0$ article expands the scalar matrix; the Yukawa article diagonalises one matrix |

**One action, three spin bands.** The three menu articles are three views of one functional. The band records which piece each article writes, not which Lagrangian it owns.

### A.5 Strong Force, $\mathrm{SU}(3)$ — 5 actions

| # | action | what it is | status |
|---|---|---|---|
| 2 | QCD | $-\tfrac14\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}+\sum_f\bar\Xi_f(i\gamma D-m_f)\Xi_f+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}$; the gluon is spin $1$ and the quark spin $\tfrac12$ in one display | transcribed |
| 3 | Nonlinear sigma model | $-\tfrac{f^{2}}{2}\int\mathrm{Sc}(\bar j_{\imath} j_{\imath})$ on a unit element; the principal chiral model | native carrier, imported $f$ |
| 4 | Chiral pion | $\mathcal L_\pi^{(2)}=-\tfrac{f_\pi^{2}}{2}\sum\mathrm{Sc}(\partial U\,\partial U^{\natural})$ plus the mass term; the same model at the pion's normalisation | effective |
| 5 | Skyrme | adds $+\tfrac{1}{16e^{2}}\mathrm{Sc}([j_{\imath},j_{\jmath}][j_{\imath},j_{\jmath}])$: fourth order, so a different equation | effective |
| 6 | Axion | $\tfrac12(\partial a)^{2}-V(a)+\tfrac{a}{f_a}\tfrac{g_s^{2}}{32\pi^{2}}F\tilde F$ | effective |

**Two layers, and the spin bands do not separate them.** The transcribed QCD action is fundamental and carries two spins. The three chiral actions are native low-energy functionals on the algebra's own field, and "none is an action of QCD" (`articles_internal/internal-summaries-physics/internal-summary-physics-of-the-strong-interaction.md:481`). No native gluon action exists.

### A.6 Electroweak Force — 6 actions

| # | action | what it is | status |
|---|---|---|---|
| 7 | The electroweak action | $-\tfrac14W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14B_{\imath\jmath}B_{\imath\jmath}+(D_{\imath}\omicron)^{\dagger}D_{\imath}\omicron-V(\omicron)+\mathcal L_{\mathrm{matter}}$; **one action in both phases**, the vacuum inserted in the second | transcribed; matter named, not expanded |
| 8 | $W$ and $Z$ | the broken-phase vector and scalar blocks with $M_W=gv/2$ and the ratio explicit | transcribed |
| 9 | The weak force | $-\tfrac12W^{+}_{\imath\jmath}W^{-}_{\imath\jmath}+M_W^{2}W^{+}_{\imath} W^{-}_{\imath}-\tfrac{g}{2\sqrt2}(W^{+}_{\imath} J^{+}_{\imath}+W^{-}_{\imath} J^{-}_{\imath})$; the neutral sector dropped | transcribed |
| 10 | The Fermi effective action | $-\tfrac{G_F}{\sqrt2}\int\sum J^{+}_{\imath} J^{-}_{\imath}$; the vector eliminated in favour of a contact term, $G_F/\sqrt2=g^{2}/8M_W^{2}$ | effective, same article as 9 |
| 11 | Stueckelberg | $-\tfrac14\sum F_{\imath\jmath}F_{\imath\jmath}-\tfrac12\mu^{2}\sum(A_{\imath}-\tfrac{1}{i}\partial_{\imath}\xi)^{2}$; an abelian vector with a shift, filed beside the sector but not used by it | transcribed |
| 12 | Higgs | $\partial_{\imath}\omicron^{\dagger}\partial_{\imath}\omicron-V(\omicron)$; one action, read in the radial chart and in the physical chart $h$ | transcribed |

**Six actions, not one per spin.** Entry 7 carries spins $1$ and $0$. Entries 8–11 are vector. Entry 12 is scalar. The spin-$\tfrac12$ term is $\mathcal L_{\mathrm{matter}}$ inside 7, named and not expanded. Three of the four spin-$1$ articles (7, 8, 9) are readings of the sector action; 11 is a neighbouring model.

### A.7 Symmetry Breaking — 1 action

| # | action | what it is | status |
|---|---|---|---|
| 13 | The Standard Model Lagrangian | $\mathcal L_{\mathrm{QCD}}+\mathcal L_{\mathrm{EW}}+\mathcal L_{H}+\mathcal L_{\mathrm{Yuk}}$; four sectors in one expression, with the three Yukawa matrices written out | transcribed |

**This is the only place the fermion mass content is displayed.** The electroweak article names $\mathcal L_{\mathrm{matter}}$; this one writes the four sectors together. It is the corpus's ceiling for the matter sector.

### A.8 Relativistic Quantum Theory — 12 actions

The spin bands here file parent equations, not terms.

#### Spin $1$ — 3

| # | action | readings folded in |
|---|---|---|
| 14 | Free Proca: $\tfrac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)-\tfrac12 4\pi^{2}\nu_m^{2}\langle\tilde A_\Phi\rangle_\natural$; the mass term supplies the Lorenz condition | polar, momentum space, the spin-one fluid |
| 15 | Coupled Proca: the same display with $\tilde F$ from $\tilde\nabla_{\mathrm{gco}}$ | polar, momentum space, the charged spin-one fluid |
| 16 | Free Maxwell: $\tfrac{\epsilon}{2}\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)$; one term, no mass, the abelian limit | — |

**Electromagnetism has no bands of its own; its action is filed here.** The free action is 16; the coupled ones are 15 and the coupled scalars, spinors and fluids below.

#### Spin $\tfrac12$ — 3

| # | action | readings folded in |
|---|---|---|
| 17 | Free Dirac: $\int\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\nabla^{\natural}\tilde\Xi_L+\tilde\Xi_R^{*}\tilde\nabla\tilde\Xi_R-2\pi\nu_m(\tilde\Xi_L^{*}\tilde\Xi_R+\tilde\Xi_R^{*}\tilde\Xi_L)]$; first order, mass as a cross term | polar, momentum space, the spin-half fluid, the "non-quantum" display (verbatim) |
| 18 | Coupled Dirac: the same with covariant derivatives on both chiral parts | polar, momentum space, the charged spin-half fluid |
| 19 | Quantum electrodynamics: the Dirac pair and $\tfrac{\epsilon}{2}\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)$ in one functional | — |

**19 is a genuine third field content**, not a chart: the first functional in the corpus to carry a fermion and a connection together.

#### Spin $0$ — 6

| # | action | readings folded in |
|---|---|---|
| 20 | Free Klein–Gordon: second-order $\Box_\Phi$ on $\tilde\Xi$ | polar, momentum space |
| 21 | Interacting scalar: adds $-\tfrac{\varpi_{\mathrm{cpl}}}{4}N^{2}$, a quartic in the invariant, so the equation gains a cubic | — |
| 22 | Coupled Klein–Gordon: covariant derivatives plus the Maxwell term, two fields in one functional | polar, momentum space |
| 23 | Relativistic scalar fluid: $-\tfrac{m\varrho}{2}[\sum V_\Phi V_\Phi+c^{2}]-\tfrac{hc}{8\pi^{2}\nu_m}\sum(\partial\varrho)^{2}$; the gradient energy is the d'Alembertian, so it is **indefinite** | the charged spin-zero fluid is 24 |
| 24 | Coupled scalar fluid: density and phase, the connection inside the phase's derivative | — |
| 25 | Goldstone effective action: every term carries a derivative, so no term without one can appear; the soft limit is a property of the functional's structure and not of the dynamics that produced it | — |

**25 is the corpus's cleanest effective-action argument**: the reason a Goldstone boson has no potential is visible in the derivative counting, not in the dynamics.

### A.9 Non-Relativistic Approximation of Quantum Theory — 4 actions

| # | action | readings folded in |
|---|---|---|
| 26 | Free Schrödinger: $\int\mathrm{d}r'_t\,\mathrm{Sc}[\tfrac{ihc}{4\pi}(\tilde\Xi^{*}\partial\tilde\Xi-\partial\tilde\Xi^{*}\tilde\Xi)-\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi]$; first order in time | polar, momentum space, frequency domain, the Schrödinger fluid and the charged Schrödinger fluid (both filed in the RQT slot) |
| 27 | Coupled Schrödinger: covariant time and space derivatives | polar, momentum space |
| 28 | Schrödinger at the classical rung: the second-order-in-density term dropped | — |
| 29 | Coupled Schrödinger at the classical rung: $S_{\mathrm{cpl}}$ and $S_{\mathrm{cl}}$, the charge entering the phase's gradient alone | — |

### A.10 Relativistic Non-Quantum — 8 actions

The category that contributes most to the count, because a limit that drops a term is a new functional.

| # | action | what makes it new |
|---|---|---|
| 30 | Proca fluid: $\tfrac12\sum\varepsilon_{\imath}(\partial_{\imath}\varrho)^{2}-\tfrac12 4\pi^{2}\nu_m^{2}\varrho^{2}$ plus the frame's terms; the only layer with no $\tfrac{h}{2\pi}$ in its derivative | the mass-shell relation becomes an Euler–Lagrange equation of the density |
| 31 | Coupled Proca fluid: $\kappa^{\mathrm{kin}}$ in place of the derivative | the connection enters the frame's transport |
| 32 | Pauli: adds $\tfrac{q}{m}\vec S\cdot\vec B$ | the spin couples to the field and nothing else does |
| 33 | Coupled Dirac, $S_{\mathrm{op}}$: the phase's rate, the potential, $mc^{2}\varrho^{2}$ and the gradient terms | the first-order action read in differential forms |
| 34 | Coupled Dirac, $S_{\mathrm{box}}$: the same with the gradients dropped | a smaller domain, so a different variational problem |
| 35 | Central scalar with a source: $-\tfrac12\sum(\partial_{\imath}\xi)^{2}-\tfrac1{24}4\pi^{2}\nu_m^{2}\xi^{2}+g\rho\,\xi$ | a real central scalar, not the complex field; the source term is its own |
| 36 | Scalar fluid at the classical rung: the density gradient dropped, the shell alone | the gradient term disappears, so the equation changes order |
| 37 | Coupled scalar fluid at the classical rung: $S_{\mathrm{cl}}$, no density gradient, the phase's covariant derivative only | the same |

**35 was missed in the previous pass.** It is a separate article in the RNQ spin-$0$ slot and a separate functional: the real central scalar with a source, not the complex Klein–Gordon field. It sits beside $\tilde\Xi$ rather than beneath it, which is what "the centre is not a fourth spin" means in the menu.

### A.11 Non-Relativistic Non-Quantum — 0 actions

The four bands carry effects, not field theories: elastic displacement, Larmor precession and $g-2$, Euler and vorticity, the multipole expansion. The viscous term has no action at all — "it is covered by the Helmholtz theorem" (`articles_physics/the-inverse-problem-of-the-calculus-of-variations-helmholtz-conditions.md:5`). Filling any slot would contradict a theorem or invent a field.

### A.12 Action category — 3 actions

| # | action | what it is |
|---|---|---|
| 38 | Yang–Mills: $-\tfrac12\int\mathrm{d}^{4}r\,\mathrm{Tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})$ on a non-abelian connection | the general carrier-independent gauge action the $\mathrm{SU}(4)$ and QCD transcriptions rest on |
| 39 | Second quantisation: $\tfrac12\int\mathrm{d}^{4}r\,\xi\,\mathcal D\,\xi$ plus sources | the action-to-propagator step |
| 40 | Topologically massive connection | the $2+1$-dimensional Chern–Simons-like functional |

**38 is not titled `the-lagrangian`,** and the internal note counts it as the connection section's one Lagrangian article (`articles_internal/internal-note-on-the-spin-of-the-lagrangian-articles.md:7`). It is general, not spin-specific — which is why the gauge categories can each cite it and still write their own sectors.

### A.13 Gravity and Cosmology — 1 action

| # | action | what it is |
|---|---|---|
| 41 | Linearised gravity: $S^{(2)}=\tfrac{1}{2\kappa^{2}}\int\mathrm{d}^{4}x\{-\tfrac12\partial_{\imath} h_{\imath\jmath}\partial_{\imath} h_{\imath\jmath}+\partial_{\imath} h_{\imath\jmath}\partial_{\jmath} h-\partial_{\imath} h_{\imath\jmath}\partial_{\imath} h_{k\jmath}+\tfrac12\partial_{\imath} h\partial_{\imath} h\}$, and its de Donder form | the second variation of the Einstein–Hilbert action on the frame perturbation. The **exact** action is not written: "gravitational, quadratic: yes; gravitational, exact: not yet" |

### A.14 Named only

| action | why it is not counted |
|---|---|
| Rarita–Schwinger, spin $\tfrac32$ | the article displays the standard functional in the literature's notation and marks it **named and not written**; no term follows from the algebra |

### A.15 The totals

| count | number |
|---|---|
| files named `the-lagrangian*` | 62 |
| action-bearing articles | 64 |
| **genuine actions** | **41** |
| independent sources | 18 (12 parent equations + 6 model actions) |

**How 64 articles become 41 actions.** Eighteen are readings of another article's action — the polar, momentum-space, frequency-domain, fluid and homogeneous forms. Four state no action: Rarita–Schwinger (named), the Yukawa diagonalisation, and the two $\mathrm{SU}(4)$ pieces. One article states two distinct actions (the weak-force article carries 9 and 10), one states three (the coupled-Dirac non-quantum article's $S_{\mathrm{op}}$ and $S_{\mathrm{box}}$, plus the Pauli article's own), and one is a neighbouring model filed in a sector slot (11, Stueckelberg).

**By category.** $\mathrm{SU}(4)$ 1; strong 5; electroweak 6; symmetry breaking 1; RQT 12; NRQM 4; RNQ 8; NRNQ 0; action 3; gravity 1. Total 41.

**The eighteen sources.** Twelve parent equations — Klein–Gordon, Dirac, Proca, Maxwell, Schrödinger, Pauli, Rarita–Schwinger, linearised gravity, and the four fluid parents — and six model actions — $\mathrm{SU}(4)$, QCD, electroweak, Standard Model, Yang–Mills, and the Skyrme-type chiral family.

**What the rungs contribute.** Ten actions exist only at a non-quantum or classical rung: 28, 29, 30, 31, 33, 34, 36, 37, and the two classical scalar limits folded into 23 and 24. They are genuine because the limit drops a term — the density's second derivative, or the gradient altogether — which changes the equation's order, not its chart.

**What is genuinely absent.** Four: the exact gravitational action, the native $\mathrm{SU}(3)$ gluon action, the electroweak chiral-fermion action, and the Rarita–Schwinger action.

**The one-sentence answer.** The corpus holds forty-one genuine actions; every one is a coupling, a limit, a source or a reduction of eighteen sources; and the cases that look like separate Lagrangians per spin — $\mathrm{SU}(4)$, QCD, electroweak — are one sector action per force, written in pieces across the bands.

## Summary

**The corpus has two Lagrangian architectures, and the author's doubt is the seam between them.** The free-field categories are spin-specific: Klein–Gordon, Dirac, Proca, Schrödinger and Pauli each have a derived action, and the action's order changes with the spin. The gauge sectors are not: $\mathrm{SU}(4)$, QCD and the electroweak action are one model Lagrangian each, with terms of several spins. The spin bands in the gauge sectors file the terms by the carrier each article writes on. $\mathrm{SU}(4)$ has a transcribed action with three spin pieces. QCD has a transcribed action with a spin-$1$ gluon and a spin-$\tfrac12$ quark, plus native spin-$0$ chiral actions that are not QCD. The electroweak sector has a spin-$1$ and a spin-$0$ action, and a spin-$\tfrac12$ term named and not expanded. The strong sector's "no action" sentence is true only for the derived gluon action; read literally, it conflicts with the QCD and chiral articles. The fix is a five-status vocabulary and a scope sentence, not a rewrite. The written spin-specific family ends at spin $1$: at spin $\tfrac32$ the action is named and not written, and at spin $2$ only the quadratic action is written.

**The count, after the appendix's collapse.** Sixty-four action-bearing articles carry **41 genuine actions** — the polar, momentum-space, frequency-domain and fluid forms are readings of one functional, not separate ones — drawn from 18 sources. Ten of the 41 exist only at a non-quantum or classical rung, where the limit drops a term and so changes the equation's order, not its chart.

## Further Reading

- `articles_internal/internal-note-on-the-spin-of-the-lagrangian-articles.md` — the filing rule and the counts.
- `articles_internal/internal-summaries-physics/internal-summary-physics-of-the-strong-interaction.md` — the strong ceiling and the three chiral actions.
- `articles_internal/internal-summaries-physics/internal-summary-physics-of-the-electroweak-interaction.md` — the three obstructions at three spins.
- `articles_physics/the-sector-hub-what-the-lagrangian-family-reaches-in-each-sector.md` — the four sector answers.
- `articles_physics/the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.md` — the sector ledger and the exact-action gap.
- `articles_physics/the-lagrangian-and-the-primordial-model.md` — the $\mathrm{SU}(4)$ transcription.
- `articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md` — the QCD transcription.
- `articles_physics/the-lagrangian-and-the-electroweak-theory.md` — the electroweak action and the named matter term.
- `articles_physics/the-standard-model-and-the-lagrangian-four-sectors-in-one-expression.md` — the four-sector transcription.
- `articles_physics/the-lagrangian-and-the-rarita-schwinger-equation.md` — the named-only action.

---

## Appendix B — Proposed Section: What May Be an Integrand

### B.1 The placement

A new section, inserted at `physics.md:566`, **immediately before** `### The Lagrangian`. It becomes the Action category's first section.

`### What May Be an Integrand`

Nine articles: **seven new, two relocated**. The two relocated already exist — *The Invariant Density: Which Pairing the Action Can Integrate* (currently `physics.md:568`, the first entry inside *The Lagrangian*) and *The Inverse Problem of the Calculus of Variations: Helmholtz's Conditions* (currently `:609`).

### B.2 Why the section must precede *The Lagrangian*

1. **Every arrow below starts from an integrand and none derives one.** The category's own comment says as much of the Lagrangian; the question *what may be an integrand* is one step further back and is asked of a density that does not yet exist.
2. **The density is where a group first acts.** *From the Action to the Field Equation* treats local symmetry as arriving later — the connection is forced by it. But whether a term is admitted is already a group question, asked before any connection exists.
3. **Helmholtz asks the prior question and is filed after the object it interrogates.** *Does this equation come from any density at all* is logically earlier than *what is this density*; at `:609` it sits forty lines downstream.

### B.3 The funnel, restated as the section's spine

| # | filter | the question | who decides | served by |
|---|---|---|---|---|
| 1 | the algebra | which carriers exist at all | three carriers, dims $1$, $2$, $3$, no fourth | E2 |
| 2 | the group | which carrier this group can accept | it must transform in a representation | E3 |
| 3 | the pairing | can the density be integrated | real, scalar, cyclic | E1 |
| 4 | invariance | which terms survive | the group's invariants | E4, E5, E6 |
| 5 | the residue | what invariance leaves free | declared coefficients, signs, normalisations | E7 |
| 6 | Helmholtz | does an action exist at all | group-blind theorem | E8, E9 |

Filters 1–2 are the author's first clause; filters 4–5 its second; filter 6 is the second point entire.

### B.4 The nine articles

| # | title | status | filter | point |
|---|---|---|---|---|
| **E1** | The Invariant Density: Which Pairing the Action Can Integrate | **relocated** — becomes the hub | 3 | § |
| **E2** | The Carrier Roster: Three Spins and No Fourth, Fixed Before Any Group Acts | **NEW** | 1 | 1a |
| **E3** | What a Group Can Accept: A Carrier Must Transform in a Representation | **NEW** | 2 | 1a |
| **E4** | Which Terms Survive: Invariance as a Linear Condition on a Density | **NEW** | 4 | 1b |
| **E5** | One Obstruction, Four Groups: The Gauge Mass That Is Never Admitted | **NEW** | 4 | 1b |
| **E6** | Dimension Counting and the Closure of the Term List: Why the Square Is the Only Invariant | **NEW** | 4 | 1b |
| **E7** | What Invariance Cannot Decide: Declared Coefficients, Signs and Normalisations | **NEW** | 5 | 1b |
| **E8** | The Inverse Problem of the Calculus of Variations: Helmholtz's Conditions | **relocated** | 6 | 2 |
| **E9** | Two Filters That Never Meet: Invariance and Helmholtz | **NEW** | 6 | 2 |

### B.5 The articles in brief

**E1 — The Invariant Density: Which Pairing the Action Can Integrate** *(relocated, expanded into the hub)*
Today's article: the three requirements on a density; cyclicity as the whole of the invariance, with a failing pairing written out; reality and sign as one statement with the Hermiticity type; positivity as a Euclidean statement; the element pairing and the trace as one functional at $2\times2$; the $\tfrac12$, $\tfrac14$ and the factors. **Added:** the hub paragraph that places the six filters and cross-references E2–E9, plus the one sentence the section needs — *the pairing decides whether a density is a scalar, not whether a term is allowed; that is the next article's question.*

**E2 — The Carrier Roster: Three Spins and No Fourth, Fixed Before Any Group Acts** *(new)*
The claim: $\mathbb{B}$ carries exactly three carriers — centre (dim $1$), minimal left ideals (dim $2$), material sector (dim $3$) — and the roster is complete before any force is named. No group is consulted. Movements: the three carriers and their invariants $N$ and $B^2$; why no fourth (the tensor-product closure); the dimensions $1,2,3$; and the point the section needs: *the roster constrains every group, and no group adds a carrier.* Cross-references *Higher Spin from Tensor Products* and *The Determination of the Possible Spins*, which state the same roster inside RQT; this article states it at no rung, which is what a filter article must do.

**E3 — What a Group Can Accept: A Carrier Must Transform in a Representation** *(new)*
The claim: a carrier becomes a field only when the group has a representation of that carrier's dimension; a singlet cannot be gauged and a group with no spin-$0$ fundamental cannot carry a scalar. Movements: the representation condition; the three cases where it bites (SU(3) has no spin-$0$ fundamental, so no scalar gluon; U(1) carries one carrier, so EM's roster is spin $1$ alone; SU(2)$\times$U(1) carries all three but the fermion is a chiral doublet); the table of four forces against three spins with gravity set aside; and the boundary — *the group filters the roster, it does not extend it.* This is the article the gauge sectors currently each state in their own words.

**E4 — Which Terms Survive: Invariance as a Linear Condition on a Density** *(new)*
The claim: given a carrier and a pairing, the set of candidate terms is fixed by the carrier, and the admitted subset is fixed by invariance; admissibility is therefore a computation and not a preference. Movements: the candidate space and its grading by derivative order and dimension; the variation of a candidate term and the subspace it spans; the criterion — trivial span, term admitted; the three verdicts with instances (admitted: $-\tfrac14\sum FF$, the Dirac pair; **not** admitted: a gauge mass; admitted only after breaking: the Stueckelberg shift, the Higgs insertion); and the statement the corpus has never made in general — *this is what "the action permits" means, and it is why the gluon's masslessness is a consequence and not a measurement.*

**E5 — One Obstruction, Four Groups: The Gauge Mass That Is Never Admitted** *(new)*
The claim: the argument that forbids a mass term for the gluon forbids it identically for the photon, the $W$ and the SU(4) generators; four sectors state it four times and no article says it is one argument. Movements: the argument once, in the invariants; the four instantiations with their different indices; the contrast with Proca, where the mass term is admitted because the field is not a connection and the term does two jobs at once; and the sharp corollary — *the Proca action is the anti-gauge action: its mass is exactly what the filter rejects, which is why a massive vector needs a broken symmetry to exist.* This article is the one that makes the audit's "one action per force" result intelligible.

**E6 — Dimension Counting and the Closure of the Term List** *(new)*
The claim: the list of admitted terms closes because there is only one invariant of the required dimension, and the count is what closes it — not taste. Movements: the dimension of each carrier's field; the available invariants at each dimension; the Yang–Mills argument ("the square shown to be the only dimension-four invariant") stated at no particular group; what the count forbids that invariance alone would allow; and the honest boundary — where the count leaves more than one candidate, as with $\theta$, and what is then said about it.

**E7 — What Invariance Cannot Decide: Declared Coefficients, Signs and Normalisations** *(new)*
The claim: invariance is a filter, not a selector; it leaves a finite-dimensional space unfixed, and the corpus fills it by declaration, which must be labelled as such. Movements: the SU(4) case — four of five quartics written and one set to zero, of which the article says "**that is a declared choice of coefficients and not a symmetry the group supplies**"; the overall sign, which is a convention the corpus fixes rather than derives; the normalisations $\tfrac12$ and $\tfrac14$; and the rule the section establishes — *every unfixed coefficient must be flagged at the point of use, and the flag is part of the claim.* This article bounds the author's first clause: the group does **not** decide everything.

**E8 — The Inverse Problem of the Calculus of Variations: Helmholtz's Conditions** *(relocated)*
Unchanged in content: the inverse question stated before the test; self-adjointness of the linearisation as the whole of the criterion; the three conditions for a second-order system, each read in one line; the damped oscillator failing the damping condition for every nonzero damping; the Caldirola–Kanai multiplier, and why an algebraic damping is repairable where a viscous one is not; the three grades; the criterion graded against the theorem. Only its position changes.

**E9 — Two Filters That Never Meet: Invariance and Helmholtz** *(new)*
The claim: invariance asks whether a term is allowed **inside** a density; Helmholtz asks whether a density exists **at all**; the two do not communicate, and the corpus's cleanest case has no group at all. Movements: the two questions stated side by side and shown to be about different objects (a term, an equation); the group-blindness of the theorem, proved by the viscous term — "the term that makes the equation dissipative is precisely the term the condition excludes", and a viscous fluid has no gauge group; the converse demonstration, that a group cannot admit a term no density could carry; the non-interference statement in both directions; and the fourth grade the corpus needs — *a carrier can pass Helmholtz and still carry no admitted term (a massless abelian vector before gauge fixing), which is invertibility and not admissibility, and must not be confused with it.* This article is the author's second point, and it is the only place the independence is stated.

### B.6 The internal-summary companions

Seven new internal summaries in `articles_internal/internal-summaries-physics/`, one per new article, in the corpus's existing form: the claim, the movements, what is established, what the corpus adds, and the ceiling. `audit-lagrangian-existence.md` §A remains the source for the counts they will quote.

### B.7 Collateral edits required in `physics.md`

| # | line (pre-insert) | edit |
|---|---|---|
| 1 | `:566` | insert the new `###` heading, its category-style comment, and the nine entry blocks |
| 2 | `:568` | delete the invariant-density block from *The Lagrangian*; it becomes E1 |
| 3 | `:609` | delete the Helmholtz block from *The Lagrangian*; it becomes E8 |
| 4 | `:521` | the Action category comment: the opening sentence " *The Lagrangian* states the object itself — one real scalar density, the pairing that makes it real…" belongs to the new section; rewrite the reading order to name six sections, not five |
| 5 | `:568` | *The Lagrangian*'s comment loses the pairing and reality claims, gains a pointer back to E1 and a one-line statement of what remains its own subject |
| 6 | `:578` | "*The two that continue the chart the Hamiltonian closes are both written now*" — Helmholtz is one of the two and no longer sits here; rewrite to name E8 as relocated |
| 7 | `:663` | *Five Steps*' comment states the anti-duplication rule ("a second article on it would be a second article on it"); add the section's justification for E4–E7, which are general statements currently existing only as sector sentences |

**Line numbers below `:566` shift by the inserted length;** all cross-references to the Action category need re-checking after the insert.

### B.8 What is not touched

No article text is edited except E1, which gains its hub paragraph. No build file, no `PLAN.md` (it does not reference section structure — `grep` empty), no sector menu slot. The twenty-five `#### The action` slots and their sixty links are unchanged.

### B.9 Decisions still open

1. **Two titles.** *What May Be an Integrand* (recommended: it names the section's question, and lets E1 keep its own title) or the author's *The Invariant Density: Which Pairing the Action Can Integrate* (names one of six filters).
2. **E2 and E3 overlap existing articles** in RQT and Electroweak. Recommendation: state at no rung in the new section, cross-reference rather than move, because moving *Higher Spin from Tensor Products* would empty the `content` slot of RQT's *Particles of other spins* band (`:2389`). The new articles earn their place by being group-neutral; the existing ones are rung-specific.
3. **Does *The Dirac–Bergmann Algorithm* move too?** It asks whether the Hessian is regular — a property of a density that exists, not of whether one exists. Recommendation: stays in *The Lagrangian*.

### B.10 What was executed (final)

**All three open decisions are closed, and two differ from the recommendation.**

1. **Section name: *What May Be an Integrand*.** Placed at `physics.md`, first in the Action category, before *The Lagrangian*.
2. **Two articles moved, not one.** *The Invariant Density* and *The Inverse Problem of the Calculus of Variations* both left *The Lagrangian*. Helmholtz moved because its question — does an equation have a density behind it — is a filter on an integrand and not a property of one; leaving it below would have put the section's sixth filter inside the next subsection. *The Dirac–Bergmann Algorithm* stayed, as recommended, because a singular Hessian presupposes a density.
3. **E2 and E3 state at no rung**, and cross-reference *The Determination of the Possible Spins in Biquaternionic Form* (RQT) and *Representation Is a Function of Spin* (Electroweak) rather than moving either. The section's menu comment names the reason: a filter article must state its subject before any rung exists.

**The section as built: nine entries, seven new.**

| # | entry | status |
|---|---|---|
| 1 | The Invariant Density (hub, + a hub section listing the six filters) | moved, edited |
| 2 | The Carrier Roster | new |
| 3 | What a Group Can Accept | new |
| 4 | Which Terms Survive | new |
| 5 | One Obstruction, Four Groups | new |
| 6 | The Closure of the Term List | new |
| 7 | What Invariance Cannot Decide | new |
| 8 | The Inverse Problem of the Calculus of Variations | moved |
| 9 | Two Filters That Never Meet | new |

**Collateral edits (B.7), as executed.** The Action category's opening comment now reads *first what may be an integrand, then the object*; *The Lagrangian*'s comment no longer claims the pairing as its own and points up; the sentence "the two that continue the chart … are both written now" became "one article continues the chart …, and one has moved above", with Helmholtz named as moved.

**Internal companion: one file, not seven.** The corpus's convention is one internal summary **per category** (`internal-summary-*`), and no summary existed for *Biquaternion Universe Action*. Written: `articles_internal/internal-summaries-physics/internal-summary-physics-of-biquaternion-universe-action.md`, twelve sections, the six filters as §§1–7 and the chain's remainder compressed to §§8–11. **B.6's seven per-article summaries would have violated the family's shape**; the seven articles' irrecoverable content is carried in that one file instead.

**Not done.** `build.py` not run (planner constraint). `PLAN.md` untouched. No anchor verification of pre-existing `#fragment` links beyond the href check.

### B.11 Correction: the section's two claims, restated

**B.1 to B.10 wrote the section's thesis as one chain and, in two places, as a denial of the group's role.** That was wrong, and the correction is the section's charter.

**The section states two things, and they are independent.**

1. **Each symmetry group decides which spin carriers exist for it and which terms survive invariance.** The bound of three is the algebra's and is the same everywhere; the content inside the bound is the group's. $\mathrm{SU}(3)$ has a spinor and a vector and no scalar; $\mathrm{U}(1)$ has the vector only; $\mathrm{SU}(2)\times\mathrm{U}(1)$ has all three. On the density side the group enters twice: in the candidate space ($d_{abc}$ exists for $\mathrm{SU}(3)$/$\mathrm{SU}(4)$ and vanishes for $\mathrm{SU}(2)$) and in the condition (the transformation law tested is the group's).
2. **Whether a Lagrangian exists at all for a given carrier is decided by Helmholtz's conditions, which do not know about groups.** The viscous term has no group anywhere near it; a non-variational equation is non-variational in every sector.

**The error B.5 and B.9 contained.** The funnel was described as reaching *the same short list in four sectors*, and that was used as evidence that the group is not what decides. **The coincidence is real at dimension four only, and it is a fact about dimension**, not about groups: $\operatorname{tr}F^3$ ($d=6$) and the Pauli term ($d=5$) are outside the range where the four lists could differ. **At dimension six the lists differ by rank**, because the invariant ring is $\operatorname{tr}F^k$, $k=2,\dots,N$.

**Four edits made.**

| file | change |
|---|---|
| `physics.md`, section head | the two claims stated as the section's charter, verbatim, before the filter list |
| `what-a-group-can-accept-...` | opening recast: the group **selects the sector's spin content**; the roster is the bound, not the decision |
| `one-obstruction-four-groups-...` | new §*What the Groups Do Decide*: the exclusion is group-blind, the survivor set is group-specific, and $d_{abc}$ decides $\operatorname{tr}F^3$ at $d=6$ |
| `the-closure-of-the-term-list-...` | the $F^3$ row and three summary sentences now distinguish *out of range at $d=4$* from *group-decided at $d=6$* |

Plus the same correction in `which-terms-survive-...` (the group's two entries) and in the internal summary (§Introduction and §5).

### B.12 Correction: the carrier names, and the derivative that is not a carrier

**B.2's roster table was wrong, and the error is the one the corpus warns about.** It wrote three rows pairing a **closure** name with a **carrier** dimension:

| erroneous row | what it should be |
|---|---|
| "the centre $\mathbb{B}_C$, $\dim 1$, conjugation" | the centre is $\dim 2$; the $\dim 1$ carrier is the **line $\mathbb{R}e_t$**, with the **trivial** action |
| "the minimal left ideals, $\dim 2$, left multiplication" | $S_+$ is $\dim 4$; the $\dim 2$ carrier is the **plane $\Sigma(\vec u)=\mathbb{C}\tilde\Pi_{\mathrm{id},+}$**, left multiplication about its own axis |
| "the material sector, scalar-free part $\dim 3$" | $\mathbb{B}_\Phi$ is $\dim 4$ and entirely scalar-free; the $\dim 3$ carrier is the **vector part $\mathfrak{k}$** |

**Source of the correct rows.** `articles_maths/the-carriers-the-representation-the-spin-and-the-closure.md` §*The Carriers*, answer table: summand $V_0\mapsto s=0\mapsto\dim_\mathbb{R}=1\mapsto$ fixed line $\mathbb{R}e_t\mapsto$ centre; factor $V_{1/2}\mapsto s=\tfrac12\mapsto\dim 2\mapsto$ spinor plane $\mapsto$ spinor space then bispinor space; summand $V_1\mapsto s=1\mapsto\dim 3\mapsto$ vector part $\mathfrak{k}\mapsto$ anti-Hermitian space. And the article's own sentence: *"a statement about a carrier and a statement about its closure are different statements."*

**The derivative.** The user's correction is confirmed: $s=\tfrac12$ does **not** mean the derivative lives in the ideal. `grep -c 'nabla_Φ'` gives 39 (KG) and 58 (Proca); the Dirac article states the gradient "acts by left multiplication" and is "the Dirac operator of the algebra" — **the same $\tilde\nabla_\Phi$, in the material sector, in all three**. The carrier fixes the field's value space, not the operator. The article now has a section saying so (§*What the Roster Does Not Classify: The Derivative*).

**The plane's axis.** The plane is a carrier only for the circle about its own axis; no real $\dim 2$ subspace is invariant under the whole rotation group, and the smallest invariant superspace has $\dim 4$ — which is *why* the closure exists. Stated at the table and in the notation.

**Category alignment.** The Action section's first articles now cite the category that defines the carriers — *Rotor, Spin, Pair and Carrier* and the three introductions (spin-zero/half/one) in *Biquaternion Universe Relativity* — and state that the category defining an object is not the category putting it to work.

**Files changed in B.12**: `the-carrier-roster-three-spins-and-no-fourth.md` (table rebuilt on carrier/closure columns; new derivative section; notation rebuilt; Relativity further-reading block), `what-a-group-can-accept-...md` (reality type read per carrier's sector; naming caution; table headers), `physics.md` (section-head naming), internal summary (§2, §3, notation, ledger).

### B.13 The frontier: *Relativity* holds no fluid content

**The rule the user set.** *Biquaternion Universe Relativity* is about the Lorentz transformation and what the rotor fixes — spins, carriers, subgroups. **A fluid is a dynamical reading and belongs to the Action category.** The prior position (B.5-era: "the fluid reading is a statement about the element, at no particular spin, therefore Relativity") was judged insufficient by the user: a statement about the element that *uses* the polar chart is already a dynamical statement, because the chart is what S1–S5 differentiate.

**Executed.** The subsection `#### The fluid reading of the element` was promoted out of *The Biquaternion Universe and Its Objects* and into the Action category as `### The Fluid Reading of the Element`, placed **between `### From the Action to the Field Equation` and `### From the Field Equation to the Fluid`** — the chart must precede the skeleton that differentiates it.

**The eight articles moved** (menu entries only; the files did not move, since `articles_physics/` is flat and every link is `articles_physics/x.html`):

1. The Relativistic Quantum Space as a Fluid (opens the group)
2. The Current Algebra
3. The Non-Uniqueness of the Spin-Half Fluid
4. The Sign $\varepsilon$ and the Rigidity Constraint on $\Sigma_{10}$
5. Spin-Velocity Locking on the Degenerate Sector
6. The Domain of the Polar Decomposition
7. The Two Scales of the Field
8. The Massless Fluid

**Relativity now has seven subsections under *The Biquaternion Universe and Its Objects'***: element and displays, idempotents/modules/spectra, products and forms, two ledgers and partition, sectors and carriers, operators, analysis/transform/singular sets. The Lorentz chapters are untouched. **`fluid` no longer appears anywhere in the Relativity block.**

**Four sentences had to change, and one count.**

| file | change |
|---|---|
| `physics.md` block head | the forward pointer now names *From the Field Equation to the Fluid*, "the section immediately below", and adds why the seven entries come first: *a skeleton cannot be stated before its subject* |
| `physics.md` S2 pointer | "one of the seven that read the element under *The Biquaternion Universe and Its Objects*" → "one of the seven companions of *The Fluid Reading of the Element*, above" — **the pointer got shorter, since S2 no longer crosses a category boundary** |
| `the-relativistic-quantum-space-as-a-fluid.md` | the partition sentence's first-place name changed; **the count of places is still three** (Action, NRQA, RQT) |
| `the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.md` | "the reading of the element in *The Biquaternion Universe and Its Objects*" → the chart, in Action |
| `internal-note-on-...corpus.md` | family-table row relabelled to the new category |

**The count was wrong before the move, and the move exposed it.** The hub said *"thirty-five articles in three places. This one opens the seven…"*, but the menu block holds **eight** entries, and the corpus's own internal note gives the row as **8**. Arithmetic: $8+9+19=36$. **Corrected to thirty-six, with "the eight" and "the other seven"**, since this article is one of the eight and the seven are its companions.

**What this does to the earlier recommendation.** Option A (sharpen, move nothing) and option B (split the massless article) are both superseded: **the whole group moves, and the massless article needs no split**, because Action is where the mass shell and the on-shell Lagrangian already live. The overlap flagged in B.12 — `Base-Valued versus Internal Flow Velocity` claiming the massless limit while Relativity claimed the massless corner — is now **inside one category**, and the two statements are one section apart instead of one category apart.

### B.14 The reorganisation of the derivation chain

**Ordering was tested, not assumed.** All $8!=40320$ permutations of the chart's eight articles were enumerated against their own cross-links: the existing order's four backward references is the **global minimum**, so no reshuffle was available. The skeleton's four articles score **zero** backward references, and the criterion's position is forced because the other three all cite it.

**Nor was the chart misplaceable.** `### From the Action to the Field Equation` contains *"logarithmic"* zero times and *"chart"* zero times: the plain variation never touches the polar word. The chart is a reading of the solution, not an input to the variation — it belongs after, not before.

**So the defects were naming and declared structure, not sequence. Three changes, all applied.**

**(1) Three renames.**

| was | is |
|---|---|
| The Fluid Reading of the Element | **The Polar Chart: The Fluid Variables and Their Limits** |
| From the Field Equation to the Fluid | **The Skeleton: Five Steps from the Lagrangian to the Fluid Equations** |
| From the Fluid Equations to Thermodynamics Equations | From the Fluid Equations to the **Thermodynamic** Equations |

The middle rename fixes a second inaccuracy found while checking: the skeleton **begins at the action**, not at the field equation — S1 takes the Lagrangian as input and S3 produces the equations. The old title misdescribed its own first step.

**(2) The step asymmetry is now declared.** A parent head comment states that S1 and S3 are sections of *Five Steps*, that S4 and S5 have one article each, and that **S2 is the whole of the polar-chart half**, because a step whose content is a chart must be written as the chart.

**(3) The two sections are merged** as `### From the Element to the Fluid Equations`, with `#### The Polar Chart` (8 entries) and `#### The Skeleton` (4 entries) — 12 entries, below the 20 and 24 already in the category. Precedent for `####` inside a section of this category: *From the Field Equation to the Quantum Field*, five of them.

**The title chain now adds exactly one object per step**: equation → chart → equations of the chart → thermodynamic equations → force.

**Seventeen prose references updated across six living files.** One was deliberately **not**: the dated record in `internal-summary-guide.md` (§"The third re-cut, 2026-11-27") quotes the heading as it was at the time and is left verbatim, per the corpus rule that an archive records and does not repair. `audits/audit-action.md` likewise keeps the old name — those audits are history, and §B.13's own table is left as written.

**Verified:** 5,690 links, 0 broken. Merged section: 12 entries. No stale fluid titles in the menu. `build.py` not run.

### B.15 The split: a category for the optional reading

**The question.** Can *Biquaternion Universe Action* be purged of the fluid, the thermodynamics and everything depending on them? Measured, not assumed.

**The cut.** Three sections left — *From the Element to the Fluid Equations* (12), *From the Fluid Equations to the Thermodynamic Equations* (20), *From the Fluid to the Force* (2) — thirty-four entries, into the new category **Biquaternion Universe Fluid Physics and Thermodynamics**, placed immediately below Action. Action keeps fifty: the integrand (9), the Lagrangian (4), the action's arrow (9), the quantum field (24), other aspects (4).

**Why the force went with the fluid and not with the Lagrangian chain.** The section is *From the Fluid to the Force*: its first article differentiates a **first-order transport law**, which is the polar chart's density against its boost, and its head states that a sector's force article assumes the chart, the five steps and the closure. A force stated without the chart is not a retitling but a new derivation, and nobody has written it.

**The dependency test.** Of the fifty that stayed, **thirty-eight cite nothing that left**. The twelve that do divide cleanly:

| what they cite | count | reading |
|---|---|---|
| the partition function | 3 | thermal machinery |
| the criterion for a fluid equation | 2 | the chart's grading test |
| the chemical potential | 2 | thermal |
| Matsubara, closed time path, local thermal state, equation of state, thermal circle | 5 | thermal |
| the five steps, the polar domain, the matrix charge, spin-fluid, Frenkel | 5 | chart or force |

**The finding that decided the boundary: the quantum branch is thermal at its machinery and fluid at nothing.** The partition function, the Matsubara formalism, the chemical potential, the local thermal state and the closed-time-path action are cited by the quantum articles — GNS, the functional integral, the renormalisation group, Bogoliubov — because a trace at finite temperature is what those articles use. The fluid chart is cited by one quantum article, incidentally. So the thermal block is **not** a consequence of the fluid reading; it is the machinery the promotion runs on once a temperature is put in. It leaves Action with the fluid, and the twelve pointers run forward into the category below.

**Why forward pointers are not an objection.** Action's own outbound citations already point to later categories **319 times out of 940**. The corpus's dependency order governs the reading chain, not every reference; a pointer that runs forward is a pointer, and the category below is adjacent.

**Why this does not repeat the retirements.** The two dissolved categories failed because their articles duplicated the bands. The rule applied here is different and is stated in the category's own charter: **the integrand, the density, its variation and the promotion are forced; the chart, the closure and the balance are permitted.** A construction optional to its own chain is a category and not a section, because a section is what a reader must pass through and this block is what a reader may decline. The first fluid category died of duplication; this one is forbidden duplication by its charter — **no carrier appears in it**, and each band keeps its own fluid slot. Thirty such slots remain in the menu.

**What moved in prose.** Six files: the hub's three-places sentence (the eight now sit in a category, not a section), the thermodynamics article's chain sentence, *Five Steps*, *The Spin-Zero Fluid*, the Action summary's subsection table (eight rows → five, with a banner naming what left), and the internal note's table. The guide's category table gains a row and Action drops 60 → 50; the guide records the re-cut as *the fourth*, the first that adds rather than dissolves.

**Verified:** 5,690 links, 0 broken. Menu 755 entries, 14 categories, Action 50 / new category 34, no entry counted twice. Band-level fluid slots untouched (30). `build.py` not run.

**The summary file, written the same day.** `internal-summary-physics-of-biquaternion-universe-fluid-physics-and-thermodynamics.md`, written from the thirty-four anchors and not from the neighbouring Action file: the partition table matches the parse (three `###` sections, 12 / 20 / 2, with the eight `####` blocks named inside them), every article has a `Source.` line naming its slug, and the §13 pass returns **BOUNDARY 34, CITED 34, MISSING 0, OUTSIDE 0** — the only category in the family at zero on the first run after a re-cut.

### B.16 What the §13 pass found in the family

The new category passes. The rest of the family does not, and the guide's claim of a clean run is out of date. Measured on 2026-11-27, anchors against the `CITED` metric (a slug in `articles_physics/<slug>.md` or backticked):

| Category | Anchors | Cited | Missing |
|---|---|---|---|
| Biquaternion Universe | 27 | 27 | 0 |
| Relativity | 105 | 100 | 5 |
| Action | 50 | 4 | 46 — a digest, not a cache |
| **Fluid Physics and Thermodynamics** | **34** | **34** | **0** |
| Primordial Model | 29 | 27 | 2 |
| Symmetry Breaking | 31 | 30 | 1 |
| Strong Force | 32 | 27 | 5 |
| Electroweak Force | 34 | 33 | 1 |
| Electromagnetism | 31 | 28 | 3 |
| Relativistic Quantum Theory | 191 | 131 | 60 |
| Non-Relativistic Approximation of Quantum Theory | 85 | 79 | 6 |
| Relativistic Non Quantum Approximation | 28 | 28 | 0 |
| Non-Relativistic Non Quantum Approximation | 34 | 25 | 9 |
| Gravity and Cosmology | 44 | 41 | 3 |

755 anchors in 14 categories, and 135 missing in total.

**Three of these are understood and are not defects of the files.** Relativity's five are the `#### Thermality` block — the KMS condition, Tomita–Takesaki, the modular Hamiltonian, thermal time and the scale of imaginary time — which entered Relativity in the third re-cut of the same day, after the file was written. Action's forty-six are the digest form: that file is a thematic map with four slugs named, it never carried per-article sources, and the guide's table used to say *— no file* for the category, which hid it. The table now names the file and says what it is, so the number is visible instead of absent.

**The remaining shortfalls are article-by-article gaps of the same kind** — a section grew after its summary was written. They are listed here so the next pass has the backlog, and no attempt was made to close them in this one: a Source line per article is a read of each article, and a batch of 135 read-in-one-sitting would produce citations from titles.

**One correction made while measuring:** the guide's table said Relativity held 113 anchors; the menu holds 105, the difference being exactly the eight chart articles moved out of Relativity into Action in the first move of this session. The table now says 105. Counts are recomputed, as Step 2 requires, and not carried forward.

## Update — 2026-11-28: Existence by Spin

**What was added.** §6.4 answers the existence question the earlier sections left implicit: for $\mathrm{SU}(4)$ and $\mathrm{SU}(3)$, which spins can carry a Lagrangian and which cannot. The answer uses four filters in order — roster, acceptance, admission, write-ability — plus filing as an editorial fifth. The detailed source is *The Carrier Roster* (`articles_physics/the-carrier-roster-three-spins-and-no-fourth.md`) and *What a Group Can Accept* (`articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md`), whose four causes of an empty slot are reproduced in §6.4 with the sector rows filled in.

**What was corrected.** §10's *Wall* clause previously said "the algebra cannot carry the representation (strong spin $\tfrac12$ as a colour triplet; electroweak spin $\tfrac12$ as a chiral doublet)". That ran two filters together. The group $\mathrm{SU}(3)$ accepts the triplet; what the algebra lacks is the colour connection and a triplet module, so the *derived* quark action is blocked while the *transcribed* quark term sits inside QCD. The corrected classification is: $\mathrm{SU}(3)$ spin $0$ is group-declined (no scalar gluon); electroweak spin $\tfrac12$ is a write-ability wall (group accepts, algebra cannot write); strong spin $\tfrac12$ is filing (term inside QCD) with a write-ability wall only against the derived action.

**What did not change.** No count in §§3–5 or Appendix A moves. The number of genuine actions is still forty-one; the number of empty slots is still ten. The update separates *why* a slot is empty; it does not add an action.

**The direct answer, kept here for the reader who stops at the end.** $\mathrm{SU}(4)$: spins $0$, $\tfrac12$ and $1$ all exist as pieces of one transcribed action; none exists as a derived action, no spin is declined by the group, and the vector mass term is forbidden. Transcribed is a **provenance** verdict, not an empty slot: that action yields the equations of motion, the fifteen Gauss laws, the vertices and the masses. $\mathrm{SU}(3)$: spin $0$ is declined outright (no scalar gluon; only colour-singlet effective chiral actions exist); spins $\tfrac12$ and $1$ exist only inside the transcribed QCD action (quark and gluon terms); the vector mass term is forbidden. Any spin outside $\{0,\tfrac12,1\}$ has no carrier and therefore no Lagrangian in either sector. These are four different impossibilities — missing carrier, declined representation, forbidden term, unwritable native action — and the audit's vocabulary must keep them apart.

