# Internal Note: The Electroweak Interaction in the Biquaternion Corpus

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Answer

**The corpus transcribes the electroweak sector completely and constructs it partly.** The menu now draws the sector's boundary: *The Electroweak Interaction* is one of the six parts of the category and holds thirty-three articles. This note lists all thirty-three, records the ten changes the audit made inside the part and the two it made outside it, and carries two further articles from outside the part because the argument needs them. Five more entered the part after the audit, from the Lagrangian job, and they are listed at their place in the menu marked *(later)*: this note lists them and audits none of them. The articles on the process level, the neutrino mass and mixing, the electric dipole moment, the left–right extension and the Stueckelberg route are now in the list at their place in the menu. Every article carries the model item by item, and every one is explicit about which half of the work it does. The algebra supplies a four-dimensional compact algebra, the charged and neutral directions, the free massive-vector kinematics and the abelian Higgs mechanism. It does not supply hypercharge, the side, the doublet, the masses or the mixing angle. Those are imported.

**The decisive correction.** The non-abelian factor of the framework's representative algebra is the rotation group of space, not an internal isospin. *Non-Abelian Connections in Biquaternionic Form* says so itself: its group is "the group of rotors of pure spatial rotations ... the double cover of $\mathrm{SO}(3)$". So the four representative directions are three spacetime and one internal, where the Standard Model has four internal. The dimension match is a match of counts, not of kinds.

**One force, three spins.** Spin $1$ supplies the carriers, spin $\tfrac12$ the chiral matter, spin $0$ the field whose vacuum value gives the carriers mass. That is why the sector needs spin bands of its own inside its part: it is one of the two parts of the menu that use all four spins. *Three Spins in One Force* sets the count and draws the comparison with Maxwell, which is one spin only.

**The consequence, in one line.** A connection field in the adjoint of $\mathrm{Spin}(3)$ is the spatial part of a spin connection. Read as an internal symmetry it fails; read as geometry it is gravity, and the corpus already has that reading.

## What the Electroweak Interaction Is

**One interaction with two charges, one of them chiral.** Above the breaking scale the carriers are four massless vector fields, $W_{1},W_{2},W_{3}$ and $B$, with couplings $g$ and $g_{\mathrm Y}$. Below it, one neutral direction stays massless — the photon — and three acquire mass.

**The group is $SU(2)_L\times \mathrm{U}(1)_Y$.** The $L$ is the whole content of the word electroweak: the $SU(2)$ acts on left-handed fields only. That one letter is what the framework cannot reproduce, for a reason that is a theorem rather than a gap in the work.

**What unifies is the description, not the coupling.** $g$ and $g_{\mathrm Y}$ remain independent parameters. The unification is a statement about one group and one covariant derivative, and the mixing angle is measured.

## What the Standard Theory Says

| Element | Standard content |
|---|---|
| Group | $SU(2)_L\times\mathrm{U}(1)_Y$, couplings $g$ and $g_{\mathrm Y}$ |
| Charge | $Q=T_3+Y$ |
| Carriers | $W_{1},W_{2},W_{3},B$, massless before breaking |
| Breaking | a complex doublet of hypercharge $\tfrac12$, vacuum value $v=8.0455\times10^{-18}$ |
| Masses | $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, $M_\gamma=0$ |
| Mixing | $\tan\theta_W=g_{\mathrm Y}/g$, $\sin^2\theta_W=0.23122$ |
| Matter | three chiral generations, one doublet and two singlets per charge sector |
| Consistency | four anomaly conditions, solved by the observed hypercharges |

**The list is what the note measures the corpus against.** Every row is either constructed, transcribed, or absent, and the rest of the note says which.

## The Proca Claim, Examined

**The claim that prompted this note was that electromagnetism is a zero-mass limit of Proca, and that the corpus builds the electroweak sector on that.** It is right in structure and wrong in direction.

**Right, in three exact statements.** Maxwell is the massless limit of Proca, not a separate theory. The mass term occupies the slot where Maxwell puts a source, so the two differ by one term and a parameter. And only the complexified Proca field carries a current that can source Maxwell — the real field has none.

**Wrong, in one.** Electromagnetism is not derived from Proca. The photon is the direction that remains massless at $\nu_m=0$, and in the electroweak sector its masslessness is a property of the vacuum's alignment with $Q=T_3+Y$, not of the Proca equation.

## Two Layers

### What the algebra supplies

**A compact four-dimensional algebra.** $\mathbb{B}_{\Xi_{\mathrm{Hig}}}=\mathfrak{u}(2)=\mathfrak{su}(2)\oplus\mathfrak{u}(1)$: three antisymmetric spatial generators $\vec e_x,\vec e_y,\vec e_z$ and one central phase $ie_t$. Four directions, matching the four connection fields in count.

**The charged directions, with their charges computed rather than inserted.** The off-diagonal elements are $\vec e_x\pm i\vec e_y$, and the adjoint action of the Cartan generator is diagonal on them:

$$
[i\vec e_z,\ \vec e_x\pm i\vec e_y]=\pm 2(\vec e_x\pm i\vec e_y).
$$

The adjoint eigenvalues are $\pm2$; on the generator $\tfrac12\mathrm{ad}_{i\vec e_z}$, which is the corpus's normalisation, they are $\pm1$, the charges of $W_{\pm}$. This is the closest the framework comes to deriving an electroweak quantum number, and it derives a charge difference, not a charge scale.

**The neutral plane.** The two commuting generators span a two-dimensional neutral space, and the mixing is a rotation inside it:

$$
Z_{\imath}=\cos\theta_W\,W_{{\imath} 3}-\sin\theta_W\,B_{\imath},\qquad
A_{\imath}=\sin\theta_W\,W_{{\imath} 3}+\cos\theta_W\,B_{\imath} .
$$

The algebra supplies the plane and the rotation. The angle needs a metric, and the metric is the relative normalisation of two kinetic terms — two free coefficients. *The Weinberg Angle* states the gap in one sentence: "The algebra supplies the directions and not the metric."

**The self-couplings.** Writing the curvature with the commutator term, the cubic and quartic terms of the Yang–Mills density are powers of the commutator, with structure constants $f_{abc}=2\varepsilon_{abc}$ read from the quaternion table. The $WW\gamma$, $WWZ$ and four-point vertices follow. The central direction has vanishing structure constants, so the abelian factor does not self-couple — the algebra's own version of a correct physical statement.

**The kinematics of a massive vector, complete.** A free $W$ or $Z$ is a Proca field: the Lorenz condition follows rather than being imposed, there are three polarizations, and the transverse sum $\mathcal P_{{\imath}{\jmath}}=\delta_{{\imath}{\jmath}}+p_{\imath} p_{\jmath}/M^2$ is idempotent and annihilates $p_{\jmath}$ on shell.

**The abelian Higgs mechanism, whole.** One charged central scalar, one potential with a circle of minima at $|\xi|=v/\sqrt 2$, and a mass from the scalar kinetic term,

$$
M_A^2=\frac{(2\pi)^{2} \varkappa^2 v^2}{h^{2}}=\kappa^2v^2,
$$

writing $\varkappa$ for the framework's coupling and $\kappa=2\pi \varkappa$ for the combination the corpus uses elsewhere.

The count balances: $2+2=1+3$, two real scalars and two transverse polarizations before, one scalar and three vector polarizations after.

### What is imported

**Seven rows, and the corpus marks them so.** The group with its $L$; the hypercharge values; the chiral action on doublets and singlets; the scalar doublet with its representation; the mixing angle; the vector masses; the charged and neutral currents. The corpus's ledger words are *imported* and *no route yet*, and it uses them in print.

**The distinction matters because it is the note's whole subject.** A transcription is not a failure. It is the correct description of a framework that hosts the algebra and receives the model.

## The Three Obstructions

**First: the scalar is a singlet.** The corpus's scalar is the central field $\xi e_t$. Anything proportional to the identity is fixed by every inner automorphism, so it carries the trivial representation of $\mathrm{SU}(2)$ and cannot break it. The non-abelian factor acquires no mass from it. The abelian mechanism is unaffected, because a singlet can carry a $\mathrm{U}(1)$ charge.

**Second: the centre is vector-like.** The central element $ie_t$ commutes with everything, so a coupling to it gives the same charge to every field, left-handed and right-handed alike. Hypercharge gives six different charges. One uniform charge cannot be hypercharge, and no relabelling fixes it: any Lie-algebra isomorphism of $\mathfrak{u}(2)$ onto $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$ carries the centre onto the centre.

**Third: the framework cannot fix the representative.** Without a fixing principle the corpus computes curvature components and cannot say what the spectrum is. Every mass statement in the sector inherits the gap.

**One root under all three.** The symmetry group of the framework *is* the spin group, and representation is therefore a function of spin. A spin-zero field carries the trivial representation; a spin-half field carries the spinor on both letters. The Standard Model needs spin and symmetry label to be independent, and here they are not.

## The Non-Abelian Factor Is the Rotation Group

**The corpus states the action, and states it as left multiplication.** *Non-Abelian Connections in Biquaternionic Form* writes

$$
D_{\imath}\tilde\Xi=\frac{\partial}{\partial R_{\imath}}\tilde\Xi+i\kappa\,\mathcal A_{\imath}\tilde\Xi,
$$

"acting on a matter field by left multiplication", with $\tilde\Xi\mapsto\tilde Q\tilde\Xi$ and $\tilde Q$ a unit real quaternion. So the one-sided left action is the corpus's, in its own words.

**The left action is the spin representation, and this is not a conjecture.** *The One-Sided Action and the Spin Representation* states it: "the same left multiplication, restricted from the algebra to the spin group, is the representation that carries the spinors." The module is a minimal left ideal, two complex-dimensional. It is one-sided by necessity, because a right multiplication does not preserve a left ideal.

**And it is not the action that rotates.** *Polar Decomposition of Quaternions* states that "a rotor acts on the pure quaternions by the two-sided operator", with the Rodrigues form rotating by $2\theta$. So one rotor has two actions: conjugation rotates an element, left multiplication carries a spinor. They are different operations, kept in different articles.

**The two are exact opposites in what they preserve.**

| | Conjugation $\tilde QX\tilde Q^{-1}$ | Left product $\tilde QX$ |
|---|---|---|
| multiplicative in the pair | yes, inner automorphism | no, not an endomorphism |
| preserves the star, hence both sectors | yes | no |
| preserves the trace | yes, $0$ | no, $0.206$ |
| preserves Hermiticity | yes | no |

The residual of the automorphism law over forty random pairs is $2\times 10^{-15}$. The trace line is the discriminator: rotating an algebra element preserves the trace, carrying a spinor does not.

**A boost is excluded, and the exclusion is sharp.** Conjugation preserves the grading exactly when $A$ is unitary up to scale, $\tilde Q\tilde Q^{\ast}=\lambda I$ with $\lambda>0$; a boost is not unitary. And the rotor fails both halves of the definition of an internal symmetry: it does not commute with the boost generators, $[\vec e_x,i\vec e_y]=2i\vec e_z\neq 0$, and it rotates a spinor index by construction.

**So the field has a home, and it is not an internal one.** A connection field in the adjoint of $\mathrm{Spin}(3)$ is the spatial part of a tetrad spin connection. *Curved Spacetime and the Biquaternion Framework* says that "the spin connection of the tetrad formalism is therefore not foreign to the algebra; it sits inside it", while recording that the algebra determines nothing about it. The fork is explicit, and there is no third branch:

| Reading | What the field is | Where it belongs | What it costs |
|---|---|---|---|
| internal | weak isospin | the electroweak sector | an internal group commuting with the Lorentz action, which the algebra does not have |
| geometric | part of the spin connection | gravity, via the tetrad | nothing, and it is not electroweak |

## The Dimension Match, at Four Levels

**The match $4=4$ is true and is not an identification.**

**Level one: the group is not a product.** $\mathrm{U}(2)\cong(\mathrm{Spin}(3)\times \mathrm{U}(1))/\mathbb Z_2$, the quotient by the common central $\mathbb Z_2$ — the same element that makes $\mathrm{Spin}(3)$ a double cover of $\mathrm{SO}(3)$. The algebra $\mathfrak{u}(2)$ cannot tell $\mathrm{U}(2)$ from $SU(2)\times\mathrm{U}(1)$; the group can, and the corpus keeps the distinction in *The Electroweak Symmetry Group and the Hypercharge Assignment: The Group and the Derived $Y$*.

**Level two: the centre argument.** Any isomorphism carries the centre to the centre, so the match forces $B\propto ie_t$. One central charge for every field, where hypercharge gives six. This is the no-go that no relabelling escapes.

**Level three: the two factors live on opposite sides of the star.** The chiral charge element is star-even and the connection potentials are star-odd, so they occupy different eigenspaces of one involution. A chiral connection potential is not an object this algebra holds.

**Level four: the chiral one-sided actions are abelian.** Among one-sided multiplications, those that respect a value split commute with the chirality operator, and that centraliser is abelian. Chiral abelian is available — the centre is exactly that. Chiral non-abelian is not.

**What the four levels buy.** The framework's electroweak sector is a coherent connection theory with one massive vector, a complex singlet scalar and vector-like fermions. The bosonic count after breaking is ten where the model has twelve: six from the three massless directions, three from the massive one, one physical scalar. None of those numbers is an accident; each follows from the scalar being a singlet and the fermion being vector-like.

## Representation Is a Function of Spin

**The root, stated once.** Because the symmetry group is the spin group, the representation a field carries is fixed by its spin, and the two cannot be chosen independently.

| Spin | Carrier in the algebra | Representation of $\mathrm{Spin}(3)$ | Model needs |
|---|---|---|---|
| $0$ | the line $\mathbb R e_t$ | trivial | a doublet |
| $\tfrac12$ | the ideal $S_+$, module $\mathbb C^2$ | spinor, both letters alike | chiral: doublet on one letter only |
| $1$ | the vector part $\mathfrak k$ | adjoint | adjoint, and it matches |

**One row out of three matches, and it is the vector row.** That is why the self-couplings and the free kinematics come out right: for spin one the framework *is* Yang–Mills. The other two rows cannot match, and the reason is not an unfinished construction but the identity of the group with the rotation group.

## Three Spins in One Force

**The electroweak force is not a spin class, and the spin bands are a reading aid, not a definition.** Three spins appear, each with a different job.

| Spin | Role | Objects |
|---|---|---|
| $1$ | the carriers, so the force itself | $W_{+},W_{-},Z,\gamma$ |
| $\tfrac12$ | the matter acted on, and the only place value lives | quarks and leptons, doublets and singlets |
| $0$ | neither carrier nor matter: the field whose vacuum value breaks the symmetry and gives the carriers their mass | the Higgs doublet |

**This is why the sector needs four bands and not one.** The menu cuts the category by object first and by spin second. *The Electroweak Interaction* is one of six parts, and inside it the thirty-three articles fall six, six, twelve and nine across the four spin bands: *Generalities*, *spin 0*, *spin 1/2*, *spin 1*. The list below numbers all thirty-three of them, and two outside the part.

**The bands are pure now, and that is what the recut bought.** The pion, the Skyrme model and the axion sit in *The Strong Interaction*, with the proton, the neutron and hadron structure. Cut by spin alone, every band mixed the two forces; cut by object first, each part holds one force and its spin bands then say only what they were meant to say — which representation the field carries.

**Maxwell has none of this.** Electromagnetism is one spin and one role: the carrier. The corpus's layout records the difference. the electromagnetic section — *Electromagnetism in the Primordial Model*, inside *Biquaternion Universe Particle Physics* — has twenty-nine articles and not one on a spin-$\tfrac12$ or spin-$0$ field in an electromagnetic role; the single Dirac title there is the parabolic Dirac operator, which reformulates Maxwell and describes no fermion. Dirac minimal coupling, Bhabha, Møller, Thomson–Compton and the Dirac–Maxwell correspondence all sat in *Biquaternion Universe Relativistic Quantum Theory*, which was dissolved and archived on 2026-12-03; the claims remain in the live articles named in `migration-relativistic-quantum.md`.

**The structural reason is the breaking.** Electroweak needs a spin-$0$ field because its carriers are massive and something must break the symmetry. $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken, so the photon is massless with no scalar involved, and $M_\gamma=0$ follows from the group rather than from vacuum alignment. Electroweak also needs spin-$\tfrac12$ because its matter is chiral; QED's matter is vector-like, left and right coupled alike — the one thing the framework's one-sided action does supply, since its spinor carries both letters alike.

**What this costs the framework, in one line.** It reaches the vector row of electroweak for the same reason it reaches Maxwell, and it fails on the spin-$0$ and spin-$\tfrac12$ rows, which Maxwell does not have.

## The Photon, and the One Coincidence

**The framework reaches the free photon's polarization structure exactly.** The polarization space is the material sector, the indefinite form is the biquaternion norm, and the two circular polarizations are the eigenvectors of left multiplication by $\vec u_{\Xi_{\mathrm{Hig}}}$ with eigenvalues $\mp i$. The helicity operator $\tfrac{i}{2}\mathrm{ad}_{\vec u_{\Xi_{\mathrm{Hig}}}}$ has spectrum $\{+1,0,-1\}$ and its $\pm1$ eigenvectors are the two physical polarizations.

**And it reaches nothing further.** There is no bosonic ladder, so no photon-number operator. No fixing principle, so the reduction from four polarizations to two is imposed from outside. Masslessness is inserted: nothing in the algebra fixes $m=0$. Interactions are outside the free treatment.

**The one derivation of masslessness is elsewhere and is real.** It is in *Electroweak Symmetry Breaking*: the zero eigenvalue of the neutral mass matrix is structural, because $Q=T_3+Y$ annihilates the vacuum. It is a statement about the imported doublet, not about the algebra, and it is nonetheless a genuine result.

**The coincidence is the mass formula.** The abelian Higgs gives $M_A=2\pi \varkappa v=\kappa v$; the model gives $M_W=\hat g\,v/2$. The same structure with $\kappa=g/2$. The factor $\tfrac12$ is the isospin of the scalar, and the framework's scalar has isospin zero, so the identification is made from the standard side and after the fact. A match of structure, not a derivation.

## Numbers and Empirical Status

**Three independent routes to $M_W$, and they bracket the measurement.**

| Inputs | Output | Value |
|---|---|---|
| $g$, $g_{\mathrm Y}$, $v$ at $M_Z$ | $M_W$, $M_Z$ | $80.24$, $2.9902\times10^{-18}$ |
| $\alpha(M_Z)$, $G_F$, $M_Z$ | $M_W$ | $2.6085\times10^{-18}$ |
| $\alpha(0)$, $G_F$, $M_Z$ | $M_W$ | $2.6448\times10^{-18}$ |
| measurement | $M_W$ | $2.6264\times10^{-18}$ |

**The brackets straddle the measurement, and the corpus refuses to call the difference an error.** Its point is that a tree-level mass compared with a measured one is two different statements unless the $\alpha$ used is named: the couplings of the first row already carry radiative corrections, so those two numbers are not pure tree level. The bookkeeping is standard theory throughout, and the corpus quotes $\delta r=0.0355$ rather than a discrepancy.

**No measurement separates the framework from standard physics in this sector, and the reason is structural.** A test needs an input that is not algebra — a dynamics, a coupling, a scale, or a selection principle. Here the framework supplies the algebra and imports every input, so nothing is left over to test.

**The cheapest candidate for a test is named by the corpus itself.** A relation $g_{\mathrm Y}=f(g)$ would remove one free parameter and be visible at the per-mille level in the oblique parameters. It does not exist, and the corpus says so in print.

## Verdict

**What is in the corpus.** The group and the algebra; the four bosons; the breaking; the mixing; the four-part Lagrangian and the eight-part one after breaking; the currents; the self-couplings; the Yukawa sector; the mixing matrices; the fixing; the anomalies; the precision observables. Every element has a named article, and no article overclaims.

**What is not.** The derivation. The corpus says which parts the algebra produces and which it receives, article by article, and it lists seven items of work with the object each needs, the carrier of the matter field among them. That honesty is the corpus's strongest feature and the reason the boundary can be drawn this precisely.

**The one sentence.** The corpus reaches the sector's kinematics, its algebra, its self-couplings and its abelian scalar mechanism; it imports its group, its quantum numbers, its angle and its masses; and it records the difference rather than blurring it.

## What Would Count as a Derivation

**A derivation is a chain from the algebra to a number, and the chain is only as good as its weakest link.** The corpus never claims a derivation where a link is missing, and this note holds itself to the same standard. The standard sits here rather than in an article because it is a standard and not a result: it belongs where the audit is made.

**Seven links, in the order a derivation must supply them.**

1. **The group, and why this group.** That $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$ is available in four real dimensions is a count. A derivation must say what in the algebra selects it, and the corpus's own answer — that the compact factor is the rotation group — is a reason of a different kind, which is why entry 34 needs its change.
2. **The representation, and why this representation.** Which element is a doublet is not a fact about $\mathbb{B}$ until a carrier is declared. A declaration is not a derivation; the derivation is the argument that only one carrier is possible.
3. **The side, and why the $SU(2)$ sees one letter.** The letter law of entry 13 is the statement of the failure, and a derivation would need it to become a selection.
4. **The charges, and how many.** Six hypercharges, from a structure that gives a species more than one charge. This is the link the centre cannot supply.
5. **The scalar, with its representation and its potential.** A connection-charged scalar whose minimum breaks the group in the observed way, with the vacuum value derived rather than inserted.
6. **The parameters, with a count that closes.** $g$, $g_{\mathrm Y}$, the vacuum value, the quartic coupling and the Yukawa matrices, each either computed or declared, with the ledger showing which.
7. **The normalisation, with a value.** The relative weight of the two kinetic terms, and with it $\sin^2\theta_W$ as a number rather than a fit.

**What does not count.** A dimension match. An isomorphism of Lie algebras. A coincidence of counts. An identification made after the result is known. Each of the four appears somewhere in the corpus, each is labelled there as what it is, and none of them is a derivation.

**The corpus against the seven links.** The first is half supplied: the group is reached, its size is bounded by the centre, and the reason why is a dimension match. The second and third are not supplied, and the third is blocked by a theorem rather than by effort. The fourth is not supplied, and the framework's own abelian charge is vector-like, so no arrangement of one charge per state gives six values. The fifth has a known route and is blocked at the carrier. The sixth is not supplied. The seventh is untouched. Read that way the sector is transcribed rather than derived, which is the verdict above in one sentence.

## The One Problem That Would Change the Verdict

**The relative normalisation of the two connection kinetic terms.** It is the only open row of the ledger that would turn a measurement into a computation. The corpus writes one kinetic term per factor with an undetermined relative weight. If the algebra fixed that weight, $\sin^2\theta_W$ would follow from the traces, and the sector would have its first falsifiable number, against the measured $0.23122$.

**It is stated here and not proposed as an article.** An article whose content is a hope is worse than a note that says where the hope lies. What it would take is a principle selecting the relative trace of the two factors and a value that survives the electroweak fit. No such principle is visible in the corpus, and this note does not manufacture one.

**Why it is the only one.** Every other open row asks for an object the framework must be given: a carrier, a representation, a charge assignment. This one asks whether a number the framework already contains has been discarded by a convention.

## The List of Articles, in the Corpus's Order

**Thirty-five positions: thirty-three in the electroweak part and two outside it, and every one of them is a file.** The part now holds thirty-three articles, in three vintages: the twenty-six it held when the audit began, the two the audit proposed, and the five Lagrangian articles written afterwards by a separate job — *The Lagrangian and the Higgs Field* at position $9$, and *The Lagrangian and the W and Z Bosons*, *The Lagrangian and the Weak Force*, *The Lagrangian and the Stueckelberg Mechanism* and *The Lagrangian and the Electroweak Theory* at positions $27$, $30$, $32$ and $33$. The two outside are *Non-Abelian Connections*, which authors the note's central claim, and *Curved Spacetime*, which carries the geometric branch.

**Three statuses, and the list says which applies to each.** Unmarked means the article exists and needs nothing from this note. *(modified)* means it exists and the change this note asked for is now in the file. *(later)* means it entered the part after the audit, from the Lagrangian job, and this note never touched it. No entry is marked *to be written*, because none is missing. Of the thirty-three articles in the part, ten carry a change made by this note, five carry none because they arrived later, and eighteen need nothing from it; the four older changes are the machinery split, and the six newer ones are the corrections listed above. Two articles outside the part carry one: *Torsion, Contorsion and the Spin Connection*, recorded at the foot of this list, and the whole-model audit, which keeps the graded-ceiling section this note added and whose electroweak part is now entry 2. Nothing on the list is now outstanding.

**Four proposals were withdrawn when the audit was pressed, and each has a home elsewhere.** *Why the Centre Cannot Carry Hypercharge* was not an article's worth of content: the no-go is one paragraph, entry 4 now carries it and entry 1 computes it. *What Would Count as a Derivation* was not physics: it is the section above. *The Normalisation of the Two Kinetic Terms* was a target with no route: it is the note's open problem, not a file. *The Spin Connection in Biquaternionic Form* was half written already: *Torsion, Contorsion and the Spin Connection* names the three rotor generators as the rotation half of the connection, and the paragraph identifying that half with the representative factor is now in it.

**What was built, and what was corrected.** Two files were written inside the part — *Representation Is a Function of Spin* and *The Connection Carrier of the Material Sector* — and both are in the menu at the positions the list gives them. Eleven articles were corrected in place, and each correction is the sentence its entry records: a graded ceiling, a seventh ledger row, a no-go that closes an interpretation, a letter law stated as an obstruction, a rotation-group naming at the self-couplings, an open item closed at its carrier, and a connection accepted as the corpus's own.

**One generic section left the part, and this is the file it became.** The whole-model audit carried a long section on how an extra component is to be read — the Gürsey isospin default, the legitimacy test under the full Poincaré group and reversion, and the prior-art warning — and none of it is electroweak: it applies to every article in the corpus that replaces a multicomponent object by one element. It is now *Reading an Extra Component: The Gürsey Default, the Reversion Test, and the Prior-Art Warning*, filed under *Biquaternion Universe → Limits, Cost & Empirical Status*, which is where the corpus keeps its criteria. The audit keeps three paragraphs: the criteria in one line each, and the paper route to its scalar row, with the row still *no route yet*. The move changes no count in this part, because the file was never one of its twenty-eight.

**Seven articles that framed the sector are now elsewhere in the menu, and the note names them rather than numbering them.** The recut moved *Content, Quantum Numbers and the Nineteen Parameters*, *The Lagrangian Assembled*, *The Parameter Count* and *What the Standard Model Does Not Explain* into *The Standard Model as a Whole*, and *The Pion and the Chiral Lagrangian* and *The Chiral Condensate* into *The Strong Interaction*. The seventh is *The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$*, which was entry 2 of this list and is now the head of *The Standard Model as a Whole*: it audits three representative factors and the model's content, so it is about colour and the whole model as much as about this sector, and it was the wrong article to open the electroweak part with. Its electroweak part is entry 2 of this list. Their content is still used in this note; their place in the list is gone, because the list now says what the menu says.

**One part of `physics.md`, one of six inside the category, and one of the two that carry spin bands inside it.** All files in `articles_physics/`. The bands hold six, six, twelve and nine.

### The Electroweak Interaction

#### Generalities

1. The Electroweak Symmetry Group and the Hypercharge Assignment: The Group and the Derived $Y$
2. The Electroweak Pair in the Biquaternion Framework: The Quotient and the Parity Lock
3. Electroweak Theory in the Biquaternion Framework: The U(2) Reach and the Chiral Wall *(modified)*
4. The Extension of the Central Phase: The Centre Bounds the Symmetry Group *(modified)*
5. Representation Is a Function of Spin
6. The Connection Carrier of the Material Sector: Why the Action Is One-Sided

#### Spin 0

7. The Higgs Mechanism in Biquaternionic Form *(modified)*
8. Electroweak Symmetry Breaking: the Doublet, the Potential and the Connection Masses
9. The Lagrangian and the Higgs Field *(later)*
10. The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form *(modified)*
11. Custodial Symmetry and the Rho Parameter: From Accidental to Local
12. Electroweak Precision Observables: the Oblique Parameters $S$, $T$, $U$

#### Spin 1/2

13. Chiral Fermions in the Biquaternion Framework *(modified)*
14. Anomalies and Anomaly Cancellation: Four Conditions Become None
15. The Fujikawa Method and the Path-Integral Anomaly in Biquaternionic Form *(modified)*
16. The Neutrino and Majorana Fermions in Biquaternionic Form
17. The Majorana Equation in Biquaternionic Form
18. The Seesaw Mechanism and Majorana Mass in Biquaternionic Form
19. The Electric Dipole Moment and the Biquaternion Anti-Hermitian Structure
20. Left-Right Symmetric Fermions from Complex Split Biquaternions and Bioctonions
21. The Yukawa Sector of the Primordial Model: One Matrix and Its Diagonalisation
22. The CKM Matrix and CP Violation in Biquaternionic Form
23. The PMNS Matrix and Lepton Mixing
24. Meson Mixing, Rare Decays and the Unitarity Triangle as a Closure Test

#### Spin 1

25. Fixing the Representative in the Electroweak Theory: $R_\xi$ Conditions, Ghosts and the Goldstone Equivalence Theorem
26. The $W$, $Z$ and $W_R$ Bosons in Biquaternionic Form *(modified)*
27. The Lagrangian and the W and Z Bosons *(later)*
28. The Weinberg Angle and the Three Neutral States: $\tfrac38$ Conditional on $g_R=g_L$
29. The Weak Force in Biquaternionic Form
30. The Lagrangian and the Weak Force *(later)*
31. The Stueckelberg Mechanism in Biquaternionic Form *(modified)*
32. The Lagrangian and the Stueckelberg Mechanism *(later)*
33. The Lagrangian and the Electroweak Theory *(later)*


### The Structure

**The part that now owns the machinery the sector applies.** Seven articles were added to it when the generic derivations were separated from the force-specific ones. Three are the ones this sector leans on, and each is named at the entry that applies it: *The Effective Potential and the One-Loop Correction*, *The Path-Integral Anomaly and the Fujikawa Measure*, *The Stueckelberg Mechanism for a Massive Abelian Vector*.

**The one article of the part that authors this note's central claim.**

34. Non-Abelian Connections in Biquaternionic Form *(modified)*


### Biquaternion Universe Gravity and Cosmology

**One category, no subdivisions, ten existing articles.** One entry lands here, because the field it treats is geometric and not internal.

35. Curved Spacetime and the Biquaternion Framework *(modified)*

**One article outside this list carries a change, and it is the replacement for the withdrawn spin-connection proposal.** *Torsion, Contorsion and the Spin Connection in Biquaternionic Form* already writes the connection in the rotor algebra and names the three rotation generators $\vec e_k$ among the six. It now carries the paragraph saying that this compact half is the framework's non-abelian representative factor, which is what the sector's adjoint field actually is, and the paragraph saying what the identification does not buy. *(modified)*

**Three articles outside `articles_physics/` carry the structural result of this note**, and a physics reader will not find them by searching the physics menu: *Operators Acting on One Side*, *The One-Sided Action and the Spin Representation* and *Polar Decomposition of Quaternions*, all in `articles_maths/`. That is the argument for entry 6, and the reason it is filed as a physics article rather than a mathematics one.

## What Each Article Contains

**Same order, same numbers, and each entry carries its status.** Each entry is a short description, then the parenthesis that says what the article is for in the sector.

**1. The Electroweak Symmetry Group and the Hypercharge Assignment: The Group and the Derived $Y$..** The algebra $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$ and its difference from $\mathfrak{u}(2)$; the seven-row hypercharge table; the triangle coefficients and the lemmas that make three conditions vanish; the $3\times 5$ matrix of rank three and its two-dimensional solution space; the cubic and its three rays; and why the framework's central phase is vector-like and cannot be $Y$. (the group and the charges)

**2. The Electroweak Pair in the Biquaternion Framework: The Quotient and the Parity Lock..** *Written for this place: the electroweak part of the whole-model audit, cut out of it when the audit moved to *The Standard Model as a Whole*.* The algebra shared and the group not shared, $\mathfrak{u}(2)$ against $SU(2)\times\mathrm{U}(1)$; the quotient $\mathrm{U}(2)=(SU(2)\times\mathrm{U}(1))/\mathbb{Z}_2$ against the product, and the kernel lattice that encodes it; the parity lock $q\equiv 2j\pmod 2$ read on the representations, which the product does not impose; the observed hypercharge table checked against the lock at $q=6Y$, where the lock reduces to electric charge quantised in thirds, so that it is met and not derived; the two couplings free and unrelated, and the mixing angle therefore no framework number; the pair's ledger; and three refused inferences. (the pair itself, at the group level)

**3. Electroweak Theory in the Biquaternion Framework: The U(2) Reach and the Chiral Wall..** *Modified: the ledger gains a seventh row, the carrier, whose object is entry 6, and it records that the carrier is established as a module and not as a chiral carrier.* What the framework reaches; the chiral-fermion obstacle; hypercharge with nothing deriving it; the scalar sector; fixing and the content of an orbit; the ledger; and the object each row needs. (the boundary of this sector, and the source of the six-item project)

**4. The Extension of the Central Phase: The Centre Bounds the Symmetry Group..** *Modified: a section now carries the no-go in one paragraph, removes the hypercharge clause from the first reading and points at entry 1 for the computation.* The phase is central, compact and global, and it is the whole of the algebra's uniform symmetry. Its representative extension is blocked by centrality: a local phase needs a connection valued in a non-central generator, the only uniform generator is the central $ie_t$, and a central connection couples to nothing. The intrinsic group is the $*$-unitary slice $\mathrm{U}(2)=(SU(2)\times\mathrm{U}(1))/\mathbb{Z}_2$, whose size is fixed by the four-dimensional anti-Hermitian sector. The kernel of the exponential is the parity-matched lattice $L=\pi i m\,e_t+\pi n\,\vec U$ with $m\equiv n\pmod 2$, so the two factors are not independent at the level of the exponent. Two readings are stated and neither is chosen: that the central extension is the whole extension, in which case hypercharge is the central phase and weak isospin the module action; and that the central phase is the trace of a local structure the algebra does not contain. The first reading is the one the no-go defeats, and the no-go is one paragraph: an isomorphism of $\mathfrak{u}(2)$ onto $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$ carries the centre to the centre, the central element is $ie_t$, and one central charge gives every field one charge where hypercharge gives six. Entry 1 is where the refusal is computed. (the group, the size of its centre, and the refusal)

**5. Representation Is a Function of Spin..** The claim that the symmetry group is the spin group and the representation is therefore fixed by the spin; the three carriers, the line, the plane whose closure is the minimal left ideal, and the vector part; the correspondence table for spin zero, half and one; the three-way comparison — spin zero cannot be a doublet, spin half cannot be chiral, only spin one matches — with each row worked; what would break the theorem, a group commuting with the Lorentz action or a second module for one spin; and the record that neither is present. (the single sentence the three obstructions reduce to, at entries 7, 12 and 25)

**6. The Connection Carrier of the Material Sector: Why the Action Is One-Sided..** The carrier collected in the physics part, with the alternative filing in the *Spin 1/2* band noted. Why the module is a minimal left ideal and why the action is one-sided; the three results in one place: the left family is multiplicative in its parameter; the single operator is not an endomorphism; the left action on the spin group is the spin representation on a minimal left ideal. Plus the trace discriminator against conjugation. (the carrier, collected where a physics reader will look)

**7. The Higgs Mechanism in Biquaternionic Form..** *Modified: the article now records that the framework's scalar is central, hence a singlet of the non-abelian factor, and that this is why that factor acquires no mass from it.* *To be modified: it should record that the scalar is central, hence a singlet, and that this is why the non-abelian factor acquires no mass from it.* The scalar, the phase and the covariant derivative; the potential and the vacuum; the mass from the scalar kinetic term, $M_A=2\pi \kappa v$; the would-be Goldstone and the count $2+2=1+3$; and what the framework does not supply. (the mechanism in the only form the algebra gives it)

**8. Electroweak Symmetry Breaking: the Doublet, the Potential and the Connection Masses..** The three requirements on the scalar and why a doublet meets them; the three-sphere of minima; $Q\langle\Xi_{\mathrm{Hig}}\rangle=0$ as the reason the photon stays massless; the $4\times 4$ mass matrix and its eigenvalues; the trace sum rule; the mixing angle as the diagonalising angle; the count $12=12$; the unitary representative; and the numbers by three routes. (the mechanism in the form the model needs)

**9. The Lagrangian and the Higgs Field..** *Later: written by the Lagrangian job, after this note.* The scalar action alone — the Klein–Gordon action for a complex doublet, the potential as a function of $r^{2}=2\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}}$, the four real components split into one radial direction and three angular ones, and the masses read from the second variation. The connection fields are spectators here, which is what separates it from entry 33 and keeps it apart from entry 8. (the scalar's own action)

**10. The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form..** *Modified, by the machinery split: the general form — the constant-field reduction, the determinant, the coefficient of the logarithm — now lives in The Connection Structure, and this article carries the sector's field content and the coefficient $B$.* The invariant potential and its symmetry; the effective action and the constant field; the one-loop correction; radiative breaking; and the scale dependence. (the potential beyond the tree)

**11. Custodial Symmetry and the Rho Parameter: From Accidental to Local..** The custodial symmetry of a scalar sector; its action in the algebra; the mass matrices and $\rho=M_W^2/(M_Z^2\cos^2\theta_W)$; the relation to the chiral Lagrangian; and the empirical status. (one relation among the vector masses)

**12. Electroweak Precision Observables: the Oblique Parameters $S$, $T$, $U$..** The count $8-2-3=3$; transversality as a Ward identity; $\alpha T=\rho-1$, so that entry 11's $\rho$ is this article's numerator; $S$ as the $W_{3}$–$B$ mixing coefficient; the Veltman bracket and its two limits; and the measurements with their correlation. (the sector as measured)

**13. Chiral Fermions in the Biquaternion Framework..** *Modified: a section now states the letter law as the obstruction — left multiplication keeps the letter and applies one matrix to both values — and names the left action as the spin representation on a minimal left ideal.* The two values and the projectors; chiral local symmetry on the Dirac module; what the centre supplies, a vector-like abelian sector; the mass term and the real structure; and what the framework supplies, transcribes and does not supply. (matter, and the obstruction that stops the sector)

**14. Anomalies and Anomaly Cancellation: Four Conditions Become None..** The classical symmetry and its quantum failure; the axial anomaly; the triangle coefficient and the group factors; cancellation on the model spectrum; the anomaly as a topological density; the non-abelian anomaly and its consistency condition; and the 't Hooft vertex. (matter, consistency)

**15. The Fujikawa Method and the Path-Integral Anomaly in Biquaternionic Form..** *Modified, by the machinery split: the measure, the Jacobian and the regulated trace now live in The Connection Structure, and this article keeps the framework's operator, the side of the insertion and the vanishing-trace result.* The measure and the chiral rotation; the Jacobian and the heat-kernel regulator; the regulator and the symmetry it preserves; the comparison with the diagrammatic derivation; and the integrated form and the index. (the same anomaly, from the measure side)

**16. The Neutrino and Majorana Fermions in Biquaternionic Form..** The field and its two values; three conditions on one field — Dirac, Weyl and Majorana; charge conjugation as a conjugation of the algebra and the frame it needs; the Majorana condition and its mass; which conjugation is *the* charge conjugation; whether the material/informational split helps or obstructs; and what the framework derives against what it only transcribes. (matter, the neutral fermion)

**17. The Majorana Equation in Biquaternionic Form..** The equation and its three forms; why the mass sits on the right; the conjugation and the count of components; the fixed space and the neutrality it forces; the solutions and the counting of states. (matter, the neutral fermion's equation)

**18. The Seesaw Mechanism and Majorana Mass in Biquaternionic Form..** The two kinds of mass and why the seesaw needs both; the type-I mass matrix and its diagonalisation; the biquaternion form; the Majorana condition and the counting; why the light neutrino cannot be massive at the renormalisable level; the stability of the small ratio; the Weinberg operator and its scale; integrating out the heavy state; the observed masses; and the scope of types II and III. (matter, why the neutrino is light)

**19. The Electric Dipole Moment and the Biquaternion Anti-Hermitian Structure..** The EDM operator and its dimension; the anti-Hermitian structure of the insertion; the nonrelativistic reduction; the discrete symmetries of the insertions; the form factors and the two coefficients; CP violation and the origin of the phase; and the bounds with the scales they probe. (matter, and the sharpest null result)

**20. Left-Right Symmetric Fermions from Complex Split Biquaternions and Bioctonions..** The two algebraic facts; the left-right symmetric interpretation; the two Dirac equations; the two actions and the value; the Coxeter element of the right action; the volume element as a Higgs candidate; the sterile neutrino, its mass and the seesaw; and what the construction establishes, interprets and leaves open. (an external construction, filed as material)

**21. The Yukawa Sector of the Primordial Model: One Matrix and Its Diagonalisation..** The four forbidden mass terms and why each fails; the three matrices as $3\times 3$ complex and why three; $M_f=Y_{f} v/\sqrt 2$ and why it is not Hermitian; the singular-value theorem and why bi-unitary is forced; $V_{\mathrm{CKM}}=W_u^{\dagger}W_d$ with the neutral currents staying diagonal; the count $9-5=4$; and the Jarlskog invariant. (matter, masses and mixing)

**22. The CKM Matrix and CP Violation in Biquaternionic Form..** The matrix as a flavour-factor operator; the parameter count and the CP phase; why the phase is not central; the mass matrices as the origin of the mixing; the Jarlskog invariant; and the unitarity triangle against the data. (matter, quark mixing)

**23. The PMNS Matrix and Lepton Mixing..** The matrix as $U_e^{\dagger}U_{\jmath}$; the parameter count as a test of the neutrino's nature, four if Dirac against six if Majorana; the measured angles and phase; why neutrinos oscillate; and two Jarlskog values. (matter, lepton mixing)

**24. Meson Mixing, Rare Decays and the Unitarity Triangle as a Closure Test..** The neutral meson as a two-level system; the box diagram and the GIM mechanism; the charm prediction; the kaon system; the two $B$ systems; the rare decays; the unitarity triangle; and the closure test, with what it does and does not prove. (matter, the one consistency check the corpus exhibits)

**25. Fixing the Representative in the Electroweak Theory: $R_\xi$ Conditions, Ghosts and the Goldstone Equivalence Theorem..** The parameter named, with the corpus writing $\zeta$ and the title keeping $R_\xi$; the zero mode of the quadratic kernel as the orbit; one functional doing two jobs; the ghost determinant; the ghost masses as coordinates; and the equivalence theorem. (the vector sector, representative-fixed)

**26. The $W$, $Z$ and $W_R$ Bosons in Biquaternionic Form..** *Modified: the self-couplings section now names the non-abelian factor as the rotation group, so that its three- and four-point vertices are those of a frame connection, and states what that reading does not give.* The vector bosons; the charged and neutral directions inside the algebra, $\vec e_x\pm i\vec e_y$ with eigenvalues $\pm 1$; mass generation and what the framework reaches; the currents and the vector-like obstruction; and the self-couplings as powers of the commutator. (the vectors, and the one construction the algebra supports)

**27. The Lagrangian and the W and Z Bosons..** *Later: written by the Lagrangian job.* The representative and scalar part of the sector's functional read at the two curvatures, with the masses appearing as products of a coupling and a vacuum value and not as parameters of the action. Action-first companion of entry 26. (the vector bosons as an extremum)

**28. The Weinberg Angle and the Three Neutral States: $\tfrac38$ Conditional on $g_R=g_L$..** The two neutral currents before mixing; the single condition $g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$ that fixes the angle; the proof that the $Z$ bracket is $\sqrt{g^2+g_{\mathrm Y}^2}(J_{3}-\sin^2\theta_W J_{Q})$ and that the $\sin^2$ is a residue and not a convention; the chiral decomposition; and the Paschos–Wolfenstein ratio. (the vectors, after mixing)

**29. The Weak Force in Biquaternionic Form..** The process, the contact and the rates; the charged current as an operator; the neutral current, which is not null; parity, the mass and the fermion line; and what the framework supplies against what it imports. (the force itself, at the level of the amplitude)

**30. The Lagrangian and the Weak Force..** *Later: written by the Lagrangian job.* The charged-current term with the $W$ already massive: eliminating the $W$ from the action gives the four-fermion contact and fixes $G_F$. Action-first companion of entry 29. (the rate from an extremum)

**31. The Stueckelberg Mechanism in Biquaternionic Form..** *Modified, by the machinery split: the obstruction, the shift field and the counting now live in The Connection Structure, and this article keeps the framework's cancellation check, the $R_\zeta$ representatives and the no-ghost remark.* The Proca obstruction and the non-invariance of the mass term; the shift field and the invariant combination $\tilde A_{\Xi_{\mathrm{Hig}},\mathrm u}$; the equation of motion and the constraint tying the scalar to the vector; the unitary and $R_\zeta$ representatives with the count of three polarisations; the relation to the abelian Higgs; and what the algebra supplies against what it imports. (the abelian massive vector, and the template the sector's own mechanism is read against)*Modified, by the machinery split: the obstruction, the shift field and the counting now live in The Connection Structure, and this article keeps the framework's cancellation check, the $R_\zeta$ representatives and the no-ghost remark.*

**32. The Lagrangian and the Stueckelberg Mechanism..** *Later: written by the Lagrangian job.* The Stueckelberg action for a massive abelian vector, with the unitary representative and the covariant representatives as two readings of one functional. The vector is abelian, so this is not a term of entry 33. (the alternative mass route, action-first)

**33. The Lagrangian and the Electroweak Theory..** *Later: written by the Lagrangian job.* The sector's whole action in one display, in both phases: the representative action of $SU(2)\times\mathrm{U}(1)$ with one complex doublet, its variation, the minimum of the potential, and $m_W=\hat g\,v/2$ at the end of it. The parent of entries 27, 30 and 32. (the sector's functional)

**34. Non-Abelian Connections in Biquaternionic Form..** *Modified: open item 3 is now answered for the carrier and open only for the chiral case, both pointing at entry 6 and at entry 13, and the compact factor is named $\mathrm{Spin}(3)$ with the geometric reading attached.* The representative algebra inside the material sector; the connection and the covariant derivative acting by left multiplication; the field strength as the commutator of covariant derivatives; the Bianchi identity and where Jacobi enters; the Yang–Mills action; and the reality condition. (the article this note rests on)

**35. Curved Spacetime and the Biquaternion Framework..** *Modified: it now accepts the $\mathrm{Spin}(3)$ identification as the corpus's own spin connection, in a section placed after its own "it sits inside it" sentence, and states what the identification costs and does not buy.* What the flat machinery assumes; why curvature cannot be carried by the algebra; the three routes, the local scale factor, the field of frames with the Kerr–Schild sub-class, and the connection with the two-sided derivative; the Dirac equation on a curved background and its Lichnerowicz square; and the informational sector on a curved background. (the geometric branch of the fork)

**The change outside the list.** *Torsion, Contorsion and the Spin Connection* gains the paragraph identifying its compact half with the representative factor. It is a modification and not a creation, and it is the only change this note asks of an article it does not number.

## Verification

**Three commands, each under a minute.**

**One: the electroweak part is thirty-three of the ninety-three articles of the category.**

```bash
python3 - <<'PY'
import re
t=open('physics.md').read()
cat=re.search(r'(?ms)^## Biquaternion Universe Particle Physics\n(.*?)(?=^## |\Z)',t).group(1)
ew=re.search(r'(?ms)^### The Electroweak Interaction\n(.*?)(?=^### |\Z)',cat).group(1)
al=re.findall(r'href="articles_physics/[^"]+\.html"',cat)
print(len(al), len(re.findall(r'href="articles_physics/[^"]+\.html"',ew)))
PY
```

The output is `93 33`.

**Two: the list is the menu's, and every title on it is a file.**

```bash
python3 - <<'PY'
import re
t=open('physics.md').read()
n=open('articles_internal/internal-note-on-the-electroweak-interaction-in-the-corpus.md').read()
def band(cat,part=None):
    s=re.search(r'(?ms)^## '+cat+r'\n(.*?)(?=^## |\Z)',t).group(1)
    if part: s=re.search(r'(?ms)^### '+part+r'\n(.*?)(?=^### |\Z)',s).group(1)
    return re.findall(r'articles_physics/[^"]+\.html">([^<]+)<',s)
ew=band('Biquaternion Universe Particle Physics','The Electroweak Interaction')
out=band('Biquaternion Universe Particle Physics','The Connection Structure')+band('Biquaternion Universe Gravity and Cosmology')
b=n[n.index('## The List of Articles'):n.index('## What Each Article Contains')]
ti=re.findall(r'(?m)^\d+\. (.+?)(?: \*\(|$)',b)
inb=[x for x in ti if x in ew]
print('entries',len(ti),'existing in the part',len(inb),'existing outside',sum(x in out for x in ti))
print('proposed',len([x for x in ti if x not in ew and x not in out]))
print('menu order',[ew.index(x) for x in inb]==sorted(ew.index(x) for x in inb))
print('menu titles missing',[x for x in ew if x not in ti])
PY
```

The output is `entries 35`, `existing in the part 33`, `existing outside 2`, `proposed 0`, `menu order True`, `menu titles missing []`. Thirty-three plus two is thirty-five, and no entry is a title without a file, which is the state the audit was working towards.

**Three: no raised index, which is a corpus rule and not a style preference.** The rule is that the metric is the unit metric, which raises nothing, so a raised index would name the same index twice. Every derivative here is written $\partial/\partial R_{\imath}$.

```bash
grep -cE '\partial/\partial R\^|d/dR\^' \
  articles_internal/internal-note-on-the-electroweak-interaction-in-the-corpus.md
```

The output is `0`. The exit status is $1$, because `grep -c` returns $1$ when it counts nothing, and counting nothing is the expected result here.

**What the commands do not show.** They show that the file exists, that the part holds thirty-three articles, that the list is the menu's, that every entry on it is a file, and that no index is raised. They do not show that any statement in this note is right. The numerical claims it rests on — the automorphism residual, the non-endomorphism of left multiplication, the trace discriminator, the exclusion of the boost — were recomputed in Python before being written, and any reader can rerun the four checks in the two tables above from the formulas given.
