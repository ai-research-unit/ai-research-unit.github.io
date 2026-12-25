# Internal Note: Why the Lagrangian Articles Sit at Different Spins in Different Sectors

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


## The Answer

**The band records the spin of the field whose action the article writes, not the spin content of the force.** That single sentence settles most of the puzzle. An article is filed where it is because of the object it puts a functional on, and the object is fixed by what the algebra can carry. The electroweak part writes vector actions because its business is the mass of a vector; the strong part writes scalar actions because the one object the algebra owns in that sector is a unit quaternion.

**The filing, counted.** Electroweak: four spin-$1$ Lagrangian articles, all on carriers the algebra supplies; one spin-$0$, written on an imported column; none at spin-$\tfrac12$. Strong: three spin-$0$ in the family and a fourth just outside it, all on the algebra's own chiral field; one spin-$1$, transcribed; none at spin-$\tfrac12$. The connection structure section has no bands and holds one Lagrangian article.

**The two sectors are mirror images, and that is the reason.** Electroweak writes its *carriers* and not its *matter*: the $\mathrm{U}(1)$ connection is exact in the algebra and the vector action is native, while the chiral fermion cannot be given an action. Strong writes its *matter* and not its *carriers*: the colour octet is outside the algebra, while the chiral field of the pion is the algebra's own group element. The spin bands record which half each sector owns.

**The empty cell is the same cell in both sectors.** Spin $\tfrac12$ has twelve electroweak articles and six strong ones, and no action in either. The reason is the same in kind: a fermion action needs the sector's connection acting on the fermion's carrier, and those are exactly the two objects the framework does not have — a chiral $\mathrm{SU}(2)_L$ and a colour $\mathrm{SU}(3)_c$.

## The Filing, as Measured

**Three sections, six bands, ten articles.** The particle-physics part of the menu holds the family's sector members. Counted from `physics.md`, they are these.

| Section | Band | Lagrangian articles | Articles in the band |
|---|---|---|---|
| The Connection Structure | no bands | 1 — *Non-Abelian Connections* | 18 |
| The Electroweak Interaction | spin $0$ | 1 — *The Higgs Field* | 6 |
| The Electroweak Interaction | spin $\tfrac12$ | **0** | 12 |
| The Electroweak Interaction | spin $1$ | 4 — *W and Z*, *Weak Interaction*, *Stueckelberg*, *Electroweak Theory* | 9 |
| The Strong Interaction | spin $0$ | 3 — *Nonlinear Sigma Model*, *Skyrme Model*, *Axion* (plus *The Chiral Theory and the Lagrangian*, one step outside the family) | 7 |
| The Strong Interaction | spin $\tfrac12$ | **0** | 6 |
| The Strong Interaction | spin $1$ | 1 — *Quantum Chromodynamics* | 5 |

**What the two empty cells have in common.** Nothing about spin as such. Both sectors discuss fermions at length — twelve articles on the electroweak side, six on the strong side — and neither writes a fermion action. The bands are full; the functional is missing.

**What the two full cells do not have in common.** Electroweak's weight is in spin $1$, strong's in spin $0$, and the two weights have different causes: one is an ownership, the other an exclusion. The next two sections take them in turn.

## Why the Electroweak Part Sits at Spin 1

**The sector's content is mass for a carrier, and a mass term is written on the carrier.** Strip the electroweak sector of its fermions and what remains is this: four connection fields in two factors, one scalar, and the statement that three of the four resulting vectors are heavy. The mass term $M_W^2\sum_{\imath} W_{+,\imath} W_{-,\imath}$ is quadratic in the vector and cannot be written anywhere else. So the four vector articles are not a preference; they are where the sector's own content physically sits.

**The four articles are the four readings of one massive vector.** They are not four applications; they are one object seen four ways.

- *The W and Z Bosons* — the mass produced by the scalar's vacuum, $M_W=\hat g\,v/2$, and the ratio that follows from the doublet's generators.
- *The Stueckelberg Mechanism* — the same mass for an abelian vector without any breaking, the scalar entering as a shift.
- *The Weak Interaction* — the same vector at low energy, eliminated in favour of a contact term, with $G_F=\hat g^2/(8M_W^2)$ as the residue of the mass.
- *The Electroweak Theory* — the assembly: both phases, the four Gauss constraints, and the two masses as outputs.

**Why the assembly has no charts.** A chart — polar, momentum, non-quantum limit — re-reads a single field equation. The electroweak action has three connections and a doublet; a chart of one of them would break the assembly. That is why the sector's four articles are four readings of the *physics* and not four readings of the *variables*, and why the electroweak part carries no polar or momentum companion.

**The scalar is in the part because it supplies the vacuum value, and it is in spin $0$ because its subject is a scalar.** The Higgs article's content is the potential and the doublet; the potential is the one term in the Standard Model with a negative mass squared, and the sign decides the phase. But the doublet is a two-component complex column, and the algebra's natural home for a column is the closure of the spin-half plane, the minimal left ideal that carries spin one-half. So the scalar action is written on a carrier the framework does not supply as a scalar. That is why there is exactly one such article and no chart companion for it: the physics of the vacuum value has to be written somewhere, and it is written on an imported column.

**The boundary is visible inside one display.** The weak article's action is the $W$'s kinetic and mass terms plus $-\tfrac{g}{2\sqrt2}\sum_{\imath}(W_{+,\imath} J_{+,\imath}+W_{-,\imath} J_{-,\imath})$. The fermion appears as a current $J$, bilinear in fields whose own action is not written. That is the ownership line drawn in the algebra: the vector is a field of the theory, the fermion is an external current.

**Why the fermion action is absent, stated precisely.** A fermion kinetic term needs a covariant derivative built from the sector's connection acting on the fermion's representation. For the electroweak sector that representation is chiral: left doublet, right singlet, different quantum numbers. The algebra's non-abelian factor is the rotation group of space, which acts vector-like on the field, and the mass bilinear is odd under the exchange of the two values. The corpus states this in *Electroweak Theory in the Biquaternion Framework: The U(2) Reach and the Chiral Wall* as a closed item: no chiral non-abelian matter representation is built. No representation, no covariant derivative, no action.

## Why the Strong Part Sits at Spin 0

**The carrier is outside the algebra, by two independent proofs.** Dimension: the compact group available is $\mathrm{U}(2)$, and colour needs $\mathrm{SU}(3)$. Module parity: every $\mathbb{B}$-module has even complex dimension, and the triplet is three-dimensional and complex. The second proof is the stronger one, because it is not about a group at all: no change of basis produces an odd-dimensional complex carrier. A colour action would need both the group and the triplet, and neither exists.

**What the algebra does own in this sector is the chiral field.** The nonlinear sigma model's field is

$$
\tilde U=\exp\!\left(\frac{\vec\pi}{f}\right),\qquad \vec\pi=\sum_{k\in\{x,y,z\}}\pi_k\vec e_k ,\qquad \vec\pi^{\natural}=-\vec\pi ,
$$

which is a unit real quaternion, because the exponential of an anti-Hermitian quaternion has unit norm. This is the algebra's own group element, not a transcription of one. The pion's field is a rotor; the algebra is made of rotors. That is why the strong part's actions are the ones it has.

**The four scalar actions are four objects built on that field.**

- *The Nonlinear Sigma Model* — the field $\tilde U$ itself, its Maurer–Cartan form, and the two-derivative action.
- *The Chiral Theory and the Lagrangian* — the same field at low energy, with $f_\pi$ and the decay constant as the measured input.
- *The Skyrme Model* — the soliton of that field, with the baryon number as the winding of $\vec\pi$.
- *The Axion* — a phase, so a scalar again, and the periodic central field that the corpus already carries.

**The one vector article is a transcription, and it says so.** *The Lagrangian and Quantum Chromodynamics* writes the standard action with its fixing and ghost terms, and flags colour as input in every section: the triplet, the octet, $N_c=3$, $b_0$. It is the sector's only vector action, and it is the literature's rather than the framework's. That asymmetry — four native scalars, one imported vector — is the whole story of the band.

**Why no fermion action: the same two reasons, one per rung.** A quark's action needs the covariant derivative in the triplet, which does not exist. A baryon's action needs the baryon to be a field, and in this framework the baryon is a composite — a soliton or a bound state — not a field with a functional of its own. The six spin-$\tfrac12$ articles are about the proton, the neutron, hadron structure, the condensate, the multiplets and the spin–charge Hilbert space: all statements about composite objects, none of them an action.

## The Mirror

**Each sector's actions sit where its ownership lies, and the two ownerships are complementary.**

| | Electroweak | Strong |
|---|---|---|
| The connection side | $\mathrm{U}(1)$ exact; $\mathrm{SU}(2)$ present but geometric, not internal | Absent: no $\mathrm{SU}(3)$, no triplet, no octet |
| The matter side | Absent: no chiral representation, so no fermion action | Present at low energy: the chiral field is a unit quaternion; the soliton is its winding |
| The scalar carrier | Absent as a scalar: the closure of the spin-half plane carries spin one-half, so the doublet is an imported column | Present: the pion's field is the algebra's own group element |
| Where the actions land | The carriers: four vector articles | The order parameter: four scalar articles |
| What is imported | The hypercharge values, the group, the chiral assignment | The colour group, the triplet, $N_c=3$, the running |

**The one-line form.** Electroweak can write $\tfrac14F^2$ and cannot write $\bar\digamma_{\mathrm{fer}} \mathbf{D}\digamma_{\mathrm{fer}}$; strong can write $\mathrm{tr}\,\partial_{\imath} U\partial_{\imath} U^{\dagger}$ and cannot write $\tfrac14G^2$. Each part's band follows from that sentence, and nothing else is needed.

**Why this is not a filing accident.** A filing accident would be reversible by moving an article. This is not: moving the Higgs article to spin $1$ would make it false, and moving QCD to spin $0$ would make it false. The band is a claim about the object, and the object's carrier is a fact about the algebra.

## Why Some Spins Have an Action and Others Do Not

**The family, counted by parent.** Sixty articles, and the bulk is four parents read in charts.

| Parent | Articles | Why it carries a grid |
|---|---|---|
| Klein–Gordon | 10 | the scalar is one element; every chart of the element is available |
| Dirac | 10 | the spinor is one element; polar, momentum, non-quantum limit, and the abelian coupling all exist |
| Vector (Maxwell, Proca, topological mass) | 10 | the vector is the material sector; the abelian coupling is exact |
| Schrödinger | 8 | first order in time, so the non-quantum limit is a chart of the same functional |
| the eight fluids | 8 | one action, two sets of variables, density and phase kept |
| sector actions, plus the non-abelian connection article | 10 | one article per parent: an assembly has no charts |
| second quantisation, the Goldstone action, Rarita–Schwinger, linearised gravity | 4 | four singletons, each for its own reason |

Thirty-eight of the sixty are the four parents' charts. That number is the answer to *why some spins have many articles*: a chart is cheap when the carrier is one element and the parent equation is single.

**Three conditions, and a cell is empty when any one fails.**

1. **The carrier exists in the algebra.** A field equation carried by one element of $\mathbb{B}$, or by the material sector, can be given a functional. Spin $\tfrac32$ cannot: the Rarita–Schwinger action needs a contraction of the vector index with the spinor structure, and no element of the algebra has been shown to do that job. That article therefore *names* the action and states its three debts, and it is the only article of its kind — no polar, no momentum, no coupled companion, because a grid is built on a functional the family does not have.
2. **The connection the action needs exists.** The centre's $\mathrm{U}(1)$ is exact, which is why the coupled scalar, the coupled spinor, the coupled vector and the coupled Schrödinger actions all exist, and why quantum electrodynamics closes at the classical level. The algebra's $\mathrm{SU}(2)$ exists as geometry and not as an internal isospin, which is why no weak coupling is written. Colour does not exist at all.
3. **The band's subject is a field with a functional.** Where the band's articles are about states, measurements or operations, no action is owed. The non-relativistic spin-$\tfrac12$ band holds the Stern–Gerlach, precession, Berry-phase, qubit and channel articles; the spin-$1$ band holds the Bloch ball, the qutrit and the spin-1 condensates. A measurement is not a functional, and the absence of an action there is not a gap.

**A fourth case, which looks like a gap and is not.** The quantum-fields part has bands at spin $\tfrac12$ and spin $1$ and no Lagrangian article in either. The actions are the Dirac and Proca ones, filed in the quantum-theory part where the equations live; the quantum-fields part quantises them. The family files by chart, and quantisation is a chart of an action that already exists elsewhere. One parent, one action, one place.

**The failure modes, tabulated.**

| Missing | What is absent | Evidence |
|---|---|---|
| the carrier | vector-spinor contraction at spin $\tfrac32$; the colour triplet; the chiral doublet | Rarita–Schwinger: one article, action named not derived |
| the connection | chiral $\mathrm{SU}(2)_L$ as an internal group; $\mathrm{SU}(3)_c$ | no electroweak fermion action; no derived gluon action |
| the field | the band's subject is a state or a measurement | twelve spin-$\tfrac12$ electroweak articles, six strong, none an action |
| nothing — the action is elsewhere | the same parent, filed by chart | quantum-fields bands at $\tfrac12$ and $1$ |

## The Count Follows the Parents, Not the Ownership

**A band's size is the number of distinct parents in it, not the strength of the framework's grip.** Electroweak spin $0$ holds one parent — the doublet — and gets one article; strong spin $0$ holds four — the chiral field, its low-energy reading, its soliton, and the axion phase — and gets four. One band is thin because the physics there is a single object, and the other is thick because the physics there is a programme. The strength of the grip explains the *presence* of an action, not the *count*: on that measure the two scalar bands are not equal, since the strong field is native and the doublet is not.

**So the two questions have different answers, and they must not be confused.** *Why spin $1$ for electroweak and spin $0$ for strong* is answered by ownership and exclusion. *Why one article here and four there* is answered by counting parents. A reader who takes the band's population as a measure of the framework's strength will get both answers wrong in the same direction.

**The eight fluids are the third case, and they belong to neither.** They write one action and then keep only density and phase, so the spin label records the parent's spin and not the fluid's degrees of freedom. The spin-one fluid is a vector parent in a scalar chart; its own article states that the massless limit's fluid reading fails, because the field becomes pure representative and the split $A=ru$ stops meaning anything.

## What Would Falsify This

**A derived colour triplet would empty the strong part's scalar weight of its meaning.** If a triplet representation appeared, the gluon's action would move from transcription to derivation, a quark action would become writable, and the strong band would shift its weight to spin $1$ and $\tfrac12$. Nothing in the corpus suggests it will: the two proofs of the ceiling are independent, and the module-parity one is a theorem about modules, not about groups.

**A chiral fermion action inside the algebra's own $\mathrm{SU}(2)$ would fill the missing cell.** It would need the internal reading of that factor, which the corpus explicitly rejects — the factor is the rotation group of space, and reading it as weak isospin fails. An article that produced a chiral action on a geometric group would have to explain why the mass bilinear is no longer odd.

**An electroweak action in polar or momentum variables would show that an assembly has charts.** None exists. If one were written without breaking the assembly, the claim that sector parents carry one article each would need restating.

## How to Read the Menu

**The bands are a thermometer of ownership, not a taxonomy of the forces.** "Electroweak sits at spin $1$" does not say the electroweak theory is a spin-$1$ theory. It says the actions the framework can write for that sector are vector actions, plus one scalar for the vacuum. The sector itself uses three spins: $1$ for the carriers, $\tfrac12$ for the chiral matter, $0$ for the field that gives the carriers their mass.

**A reader who wants a sector's spin content reads the note, not the band.** The internal note on the strong interaction puts the three spins in one table — carriers, matter, Goldstones — and the note on the electroweak interaction does the same. The menu's bands then split those three spins across articles, and the split is uneven in the two sectors for the reason this note has given.

**The imports are exactly one article each, and that is the signature of an import.** The electroweak part borrows its scalar: one article, on a column. The strong part borrows its vector: one article, transcribed. Everything else in the two parts sits on a carrier the algebra supplies. A reader can therefore read the number of articles in a band as a two-way test — four means owned, one means borrowed — and the test has no exception in the two sectors.

**One sentence to remember, if only one is kept.** Each sector's actions cluster where its ownership lies, and the ownerships are opposite: the vectors of the electroweak sector, the scalars of the strong one, with one borrowed article standing in for the half that is missing on each side.

## Where the Evidence Sits

- `physics.md`, *Biquaternion Universe Particle Physics* — the three sections, their bands, and every article's place.
- *The Lagrangian and the Electroweak Theory* — the assembly, four Gauss constraints, both phases.
- *The Lagrangian and the W and Z Bosons* — the mass as a coupling times a vacuum value.
- *The Lagrangian and the Weak Force* — the vector eliminated, the fermion as a current only.
- *The Lagrangian and the Stueckelberg Mechanism* — mass without breaking.
- *The Lagrangian and the Higgs Field* — the scalar's own action and the potential's sign.
- *The Lagrangian and the Nonlinear Sigma Model* — the chiral field as a unit real quaternion.
- *The Lagrangian and the Skyrme Model*, *The Lagrangian and the Axion*, *The Chiral Theory and the Lagrangian* — the other three scalars.
- *The Lagrangian and Quantum Chromodynamics* — the transcription, with colour flagged as input.
- *The Lagrangian and the Rarita–Schwinger Equation* — the action named and not derived, and the only article of its kind.
- *What a Group Can Accept* — the same boundary stated stratum by stratum; its "no action" for the strong sector is about the gluon, and the chiral scalars are the other half of the picture.
- *Electroweak Theory in the Biquaternion Framework: The U(2) Reach and the Chiral Wall*, and *Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The Colour Wall, Restated* — the two exclusions in their own words.
- `articles_internal/internal-note-on-the-electroweak-interaction-in-the-corpus.md`, §*Three Spins in One Force* — the three-spin reading of one sector.
- `articles_internal/internal-note-on-the-strong-interaction-in-the-corpus.md`, §*Three Spins in One Part* — the same for the other.
