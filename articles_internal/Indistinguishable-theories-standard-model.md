# __Indistinguishable Theories and the Standard Model__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this file is.** A working note, not a site article. It fixes what "indistinguishable from the Standard Model" can mean, lists the theories that earn the word, and records for each one what it adds, what it predicts and what currently bounds it. The list is short in the strict sense and long in the loose one, and the whole point of the note is to keep the two apart.

**The answer in two lines.** In the strict sense, a theory is indistinguishable when it has the same S-matrix; that set is finite, and every member of it is the Standard Model rewritten. In the loose sense, a theory is indistinguishable when its new effects sit below the present experimental reach; that set is open, and every member of it carries a scale and a date.

**Why the note is needed.** The sentence "model X is indistinguishable from the Standard Model" is used for four different claims, and they have different warrants. One is a theorem, one is a statement about global structure, one is a numerical statement about a cutoff, and one is an excuse. A corpus that mixes them will state a failed prediction as a live hypothesis, or write a live hypothesis off as dead.

**The organising fact.** The Standard Model is the most general renormalisable Lagrangian built from its fields. Every candidate completion is therefore that Lagrangian plus higher-dimension operators.

$$
\boxed{\;\mathcal{L}\;=\;\mathcal{L}^{(4)}_{\mathrm{SM}}\;+\;\sum_{d\ge5}\frac{1}{\Lambda^{d-4}}\sum_i c_i\,\mathcal{O}_i^{(d)}\;}
$$

**Why the fact is not a restatement.** A candidate is not classified by its group, its name or its author. It is classified by the **smallest dimension $d$ at which some $c_i$ is non-zero**, and by the scale $\Lambda$ that suppresses it. Two candidates with the same $d$ have the same experimental footprint at leading order, whatever their internal structure. Two candidates with the same name can sit in different classes, because a model with two parameter choices is two models.

**The one-sentence version.** Indistinguishable means "same S-matrix" or "below reach", and nothing else; the first is decidable and the second is a measured bound that moves.

**How to use it.** §1 fixes the criterion, §2 to §4 give the four classes, §5 is the list with the characteristics of each entry, §6 records the candidates that were called indistinguishable and were then excluded, and §7 states what the corpus may and may not write about any of them.

## 1. The Criterion: the Same S-Matrix

**The criterion.** Two theories are indistinguishable in the strict sense when they assign the same value to every scattering amplitude, at every energy and every angle, including the masses and widths that enter as poles. That is the whole definition, and it is not a slogan: the S-matrix is what an experiment measures.

**Why it is sharp.** By the LSZ reduction the S-matrix is read from the residues of Green functions at the one-particle poles. A change of integration variable in the functional integral moves the Green functions and leaves the residues alone, provided the change is invertible and leaves the asymptotic states in place. That statement is a theorem of the 1961 papers of Kamefuchi, O'Raifeartaigh and Salam and, independently, of Chisholm. It is the reason the strict list is short.

**The theorem, stated once.** A local, invertible field redefinition $\Xi\mapsto\Xi+F(\Xi,\partial\Xi)$ that preserves the symmetries and the asymptotic spectrum leaves the S-matrix invariant. The renormalised Lagrangian changes; the physics does not.

**The three caveats, and each narrows the theorem.**

- The theorem assumes a **mass gap**, so that one-particle states are isolated and asymptotic fields exist. In a theory with only massless particles, Haag's theorem and the infraparticle structure of QED make the statement about "the same S-matrix" harder to even state. The Standard Model has both regimes, so the criterion is applied stratum by stratum.
- The theorem assumes the **same asymptotic spectrum**. A completion that adds an exactly stable particle with non-zero coupling changes the S-matrix at every order, and no rewriting removes it.
- The theorem is **perturbative**. It does not forbid a non-perturbative difference in the vacuum structure, in the spectrum of line operators, or in the $\theta$ periods. Those are the subject of §3.

**What the criterion forbids.** It forbids calling two theories indistinguishable when they differ in a coupling, a mass, a mixing angle, a representation or a particle content. Those are differences in the S-matrix, and they are measurable in principle even when they are not measurable yet.

## 2. Class 0: the Same Theory, Rewritten

**The class.** Every member of this class is the Standard Model written in different letters. No experiment can separate the members, at any energy, and no future experiment can.

| Rewriting | Why the S-matrix is untouched |
|---|---|
| Field redefinition | the Kamefuchi–O'Raifeartaigh–Salam theorem |
| Representative choice | Feynman, Landau and unitary representatives are one theory; the $\zeta$ of $R_\zeta$ is a coordinate |
| Operator basis | Fierz rearrangement, integration by parts, the equations of motion, auxiliary-field elimination |
| Hypercharge normalisation | the covariant derivative carries $g_{\mathrm Y}Y$, so $Y\mapsto\lambda Y$ with $g_{\mathrm Y}\mapsto g_{\mathrm Y}/\lambda$ moves a number between a coupling and a charge |
| Phase convention | the CKM and PMNS phases are basis choices up to the invariant $J$ |
| Higgs parametrisation | polar and linear forms are one field |
| $\theta_{\mathrm{QCD}}$ shift | $\theta\mapsto\theta+2\pi n$ is a relabelling; $\theta\ne0$ is not |
| Exactly decoupled sector | a sector with zero coupling appears in no amplitude |

**The one non-trivial member.** The truncation of the higher-dimension series to $c_i=0$ is a member of this class and is not a rewriting of the Standard Model: it is the Standard Model itself, taken as exact. That is a choice, not a discovery, and §4 shows what it costs.

**What the class is for.** It is the answer to a real confusion. Two papers that write different Lagrangians for the same physics are not two theories, and the corpus should not record them as two. The test is one line: does any amplitude differ, at any order, at any energy? If not, the two are one.

## 3. Class 1: the Same S-Matrix, a Different Global Structure

**The class.** Theories with the same local physics, the same Feynman rules and the same perturbative amplitudes, and a different global form of the symmetry group. No Feynman diagram separates them. Only non-local probes do.

**The group, correctly written.** The Standard Model's symmetry group is commonly written as a product. The true group is a quotient,

$$
G_{\mathrm{SM}}=\frac{SU(3)\times SU(2)\times \mathrm{U}(1)}{\mathbb{Z}_6}=S\bigl(\mathrm{U}(3)\times \mathrm{U}(2)\bigr),
$$

because the $\mathbb{Z}_6$ acts trivially on every field of one generation. The two writings differ in which line operators, monopoles and $\theta$ periods exist, and in nothing else.

**The corpus's own version of the same remark.** The biquaternion framework's compact group is $\mathrm{U}(2)=(SU(2)\times \mathrm{U}(1))/\mathbb{Z}_2$, a quotient of the electroweak pair. *The Electroweak Pair in the Biquaternion Framework* reads the quotient as the parity lock $q\equiv2j\pmod 2$ on the representation labels. That article and this section make the same structural point at two different groups, and neither is a statement about dynamics.

**What distinguishes the members.**

| Probe | What it sees |
|---|---|
| Perturbative amplitudes | nothing |
| Line operators, Wilson and 't Hooft loops | the centre, hence the quotient |
| Magnetic monopoles | which monopoles the group allows |
| $\theta$ angle periodicity | the quotient's instanton number |
| Charge quantisation of added states | the representation lattice |

**The sharp statement.** The product and the quotient are indistinguishable by any Feynman diagram and distinguishable by a monopole. That is a real, physical difference, and it is the class of difference that "indistinguishable" usually hides.

## 4. Class 2: Below a Stated Reach

**The class.** Theories whose new states are heavy, and whose effects at accessible energy are powers of $E/\Lambda$. The decoupling theorem of Appelquist and Carazzone makes this quantitative: a heavy field of mass $\Lambda$ leaves corrections of order $(E/\Lambda)^n$ in the light sector, fixed by the dimension of its lowest operator.

**The numbers.** With $E=M_Z=2.9797\times10^{-18}$,

| $\Lambda$ | $d=6$ | $d=8$ | $d=10$ |
|---|---|---|---|
| $3.2676\times10^{-17}$ | $8.3\times10^{-3}$ | $7\times10^{-5}$ | $6\times10^{-7}$ |
| $3.2676\times10^{-16}$ | $8.3\times10^{-5}$ | $7\times10^{-9}$ | $6\times10^{-13}$ |
| $3.2676\times10^{-15}$ | $8.3\times10^{-7}$ | $7\times10^{-13}$ | $6\times10^{-19}$ |

**Why the table is the whole argument.** "Indistinguishable" at $d=6$ and $\Lambda=3.2676\times10^{-15}$ means a correction of order $10^{-6}$ to an amplitude. The measurement precision of the electroweak sector is of order $10^{-3}$, so the statement is true today. At $\Lambda=3.2676\times10^{-16}$ the same correction is $10^{-4}$, which is at the edge of the precision programme, so the statement is true today and is expected to expire.

**The $d=5$ exception, and it is the one that matters.** Every dimension-five operator in the Standard Model field content is the Weinberg operator $LHLH/\Lambda$, which gives neutrino mass. It is the **only irrelevant operator known to be non-zero**, and its coefficient is fixed by the measured neutrino masses, not by a unification scale. That single fact is why the Standard Model is called an effective theory and not a theory.

**The rule of the class.** A class-2 claim is always of the form "below $\Lambda$". A claim without a $\Lambda$ is class 3 in disguise, and §6 shows what that costs.

## 5. The Candidates, with Their Characteristics

**How to read the entries.** Each entry gives the group or content, what it adds, what it predicts that the Standard Model does not, the smallest operator it generates, and the current bound. The status scale is the four classes of this note.

### Supersymmetry

**Content.** The Poincaré algebra is extended by fermionic generators, and every Standard Model field gets a partner of spin differing by $\tfrac12$.

**What it adds.** A cancellation of the quadratic divergence of the Higgs mass, a dark-matter candidate in $R$-parity conserving models, and a unification of the three couplings at about $3.2676\times10^{-4}$.

**What it predicts.** Fermionic partners and sfermions at a scale tied to naturalness, a light Higgs near $4.0876\times10^{-18}$ in the minimal version, and, in the constrained models, a specific pattern of mass hierarchies.

**Smallest operator.** $d=6$ and above: four-fermion contact terms, dipole moments, oblique corrections. No $d=5$ operator with $R$-parity, because lepton number is conserved.

**Bound.** Gluinos above about $7.5153\times10^{-17}$ and stops above about $4.2471\times10^{-17}$ in simplified models. Naturalness prefers them below $3.2682\times10^{-17}$. The two statements do not meet.

**Status.** Class 2 with a tension. The minimal version is under pressure; the split versions are safely class 2 and predict nothing accessible.

### Grand unification

**Content.** A simple group containing $SU(3)_c\times SU(2)_L\times \mathrm{U}(1)_Y$: $SU(5)$, $SO(10)$, $E_6$, with ranks $4,5,6$ and dimensions $24,45,78$.

**What it adds.** One coupling at one scale, charge quantisation from the weight lattice, and, in $SO(10)$, a right-handed neutrino inside the $\mathbf{16}$.

**What it predicts.** Proton decay, through the $X$ and $Y$ leptoquark bosons. $SU(5)$ gives $\sin^2\theta_W=\tfrac38$ at the unification scale, and the same for any embedding with the same normalisation.

**Smallest operator.** $d=6$, the baryon-number-violating four-fermion operators $qqql$ and $\bar u\bar u\bar d\bar e$.

**Bound.** $p\to e_{+}\pi_{0}$ is unobserved, with $\tau/B>2.4\times10^{34}$ years. Minimal $SU(5)$ predicts about $10^{31}$ years.

**Status.** Minimal $SU(5)$ **excluded**. $SO(10)$ and $E_6$ are class 2, with proton decay pushed to a scale the next generation of detectors may reach.

### Left–right symmetry and Pati–Salam

**Content.** $SU(3)_c\times SU(2)_L\times SU(2)_R\times \mathrm{U}(1)_{B-L}$, or the Pati–Salam group $SU(4)_c\times SU(2)_L\times SU(2)_R$ of rank $5$ and dimension $21$.

**What it adds.** Parity as a broken symmetry rather than a postulate, a local $B-L$, and a right-handed neutrino that is required rather than optional. In Pati–Salam, hypercharge is derived, $\tfrac{Y}{2}=T_{3R}+\tfrac{B-L}{2}$, and charge in thirds follows from tracelessness on the quartet, $3Q(q)+Q(\ell)=0$.

**What it predicts.** A $W_R$, leptoquark vector bosons, a seesaw neutrino mass, and $\sin^2\theta_W=\tfrac38$ at the unification scale.

**Smallest operator.** $d=6$: four-fermion operators with lepton-flavour violation, and the leptoquark contact terms.

**Bound.** $K_L\to\mu e$ and LHC leptoquark searches push the scale to a few TeV and beyond.

**Status.** Class 2, unconfirmed. The cleanest of the extensions, and the one whose gain is explanatory rather than numerical.

### Extra dimensions

**Content.** $n$ additional spatial dimensions of radius $R$, either flat (Arkani-Hamed–Dimopoulos–Dvali) or warped (Randall–Sundrum), or a large extra dimension felt only by gravity.

**What it adds.** A solution to the hierarchy problem without a light scalar partner, and a graviton that propagates in the bulk.

**What it predicts.** Kaluza–Klein towers with spacing $1/R$, and in the warped case TeV-scale resonances of the graviton and of the connection fields.

**Smallest operator.** $d=6$ and above, suppressed by $M_*$: contact interactions and graviton exchange.

**Bound.** $M_*$ above a few TeV from LHC contact interactions and from astrophysics.

**Status.** Class 2. The Kaluza–Klein modes are the signal, and none has been seen.

### Composite Higgs and technicolour

**Content.** The Higgs is not elementary but a pseudo-Goldstone boson of a new strong sector, with decay constant $f$.

**What it adds.** A reason for the Higgs mass to be small, in the same way the pion mass is small.

**What it predicts.** Higgs coupling deviations of order $v^2/f^2$, and resonances at $4\pi f$. Technicolour instead predicts no light Higgs at all.

**Smallest operator.** $d=6$: the $\mathcal{O}_{H}$ and $\mathcal{O}_{W}$ operators that shift the Higgs couplings and the oblique parameters.

**Bound.** $f$ above roughly $3.2676\times10^{-17}$ from Higgs coupling measurements.

**Status.** Class 2. Technicolour is **excluded** in its simplest form by the measured Higgs and by $S$.

### Hidden sectors, dark photons, axions

**Content.** A connection sector that couples to the Standard Model only through a kinetic mixing $\varepsilon$, through a higher-dimension operator, or gravitationally.

**What it adds.** A dark-matter candidate and, for the axion, a solution to the strong CP problem through a dynamical $\theta$.

**What it predicts.** A dark photon of mass $m$ and mixing $\varepsilon$, or an axion of decay constant $f_a$ and mass $m_a\propto1/f_a$.

**Smallest operator.** $d=6$ for kinetic mixing, $d=5$ for the axion coupling to $G\tilde G$.

**Bound.** $\varepsilon$ below about $10^{-3}$ across the $10^{-23}$-to-$10^{-20}$ range, and $f_a$ in a window from about $3.2676\times10^{-11}$ to $3.2676\times10^{-8}$. The axion window is open.

**Status.** Class 2, and the only entry on this list whose parameter space is being actively swept rather than bounded.

### Right-handed neutrinos and the seesaw

**Content.** A singlet fermion per generation, with a Majorana mass $M_R$.

**What it adds.** Neutrino mass, leptogenesis as a source of the baryon asymmetry, and the $d=5$ operator's microscopic origin.

**What it predicts.** $0\nu\beta\beta$ if the neutrino is Majorana, and lepton-flavour violation in the charged sector.

**Smallest operator.** $d=5$, the Weinberg operator, which is already known to be non-zero.

**Bound.** $M_R$ is unconstrained except by cosmology and by $0\nu\beta\beta$. The type-I seesaw works from the eV to the GUT scale.

**Status.** Class 2, and this is the one entry where the operator is **known** to exist. The seesaw is the default reading of the measured neutrino masses, and no competing reading is excluded.

### Vector-like fermions and $Z'$

**Content.** A fermion whose left and right parts carry the same representation, or an extra abelian representative factor.

**What it adds.** A solution to the little hierarchy, a dark-matter candidate, and a mixing with the $Z$.

**What it predicts.** A shift in the $S$ and $T$ parameters, and a resonance in the dilepton spectrum.

**Smallest operator.** $d=6$, through mixing with the Standard Model fermions.

**Bound.** Vector-like quarks above about $3.2682\times10^{-17}$ and $Z'$ above about $1.3071\times10^{-16}$ in the dilepton channel, model-dependent.

**Status.** Class 2.

## 6. The Candidates That Were Called Indistinguishable and Then Excluded

**Why this section exists.** The strongest argument in this note is not the theorem. It is the record. Every entry below was described, in its time, as an extension with no observable consequence at accessible energy. Each made a sharp prediction anyway, and the prediction failed.

| Candidate | The claim of the time | The prediction | The verdict |
|---|---|---|---|
| Minimal $SU(5)$ | one coupling, no accessible signal | $p\to e_{+}\pi_{0}$ at about $2.3344\times10^{81}$ | excluded by Super-Kamiokande |
| Minimal spectral-action Standard Model | the whole model from a spectral triple, no new particles | $m_H\simeq5.5558\times10^{-18}$ | excluded by the $4.0839\times10^{-18}$ Higgs |
| Technicolour | no elementary scalar, nothing to find | no light Higgs, large $S$ | excluded by the Higgs and the $S$ bound |
| Minimal $SO(10)$ with one Higgs | the $\mathbf{16}$ fixes everything | wrong mass relations, no connection coupling unification | excluded |

**The lesson, stated plainly.** A completion that is indistinguishable in practice is not a completion with no consequences. It is a completion whose consequences are at a scale, and every scale is eventually probed. The word "indistinguishable" describes the experiment, not the theory.

**The corollary for the corpus.** An extension cannot be protected from falsification by calling it unobservable. If it has a prediction, it has a date. If it has no prediction, it is class 3 and should be labelled so.

## 7. What "Indistinguishable" Does Not Mean

**It does not mean equivalent.** Pati–Salam implies the Standard Model below its breaking scale, and the Standard Model does not imply Pati–Salam. The implication runs one way. An embedding is a statement about a larger theory, and a larger theory with the same low-energy limit is not the same theory.

**It does not mean the same number of parameters.** The Standard Model has nineteen parameters without neutrino mass. Every extension adds its own. The exchange is always the same: fewer unexplained numbers, more measured ones. Pati–Salam computes $\sin^2\theta_W=\tfrac38$ at its scale and adds the scale that runs it to the measured value.

**It does not survive gravity.** Every massive state gravitates. Two theories with different particle content have different mass and different gravitational couplings, so they differ in principle at $m_P$. The only exception is a sector with exactly zero coupling to everything, including gravity, and that sector is not a theory but a fiction. Gravity is the reason class 0 and class 1 are the only classes that do not expire.

**It does not survive cosmology.** A new light species changes $N_{\mathrm{eff}}$. A new heavy species changes the expansion history. A new coupling changes Big Bang nucleosynthesis. The cosmological probes reach scales no collider reaches, and they are the reason "heavy and decoupled" is a weaker excuse than it sounds.

**It does not mean untested.** It means tested below the stated reach, with a null result. The two are different statements, and the corpus should write the second.

## 8. The Ledger for the Corpus

**Four labels, and no promotion between them.**

| Label | Content | Example |
|---|---|---|
| Rewritten | same S-matrix, different letters | the hypercharge normalisation |
| Same, different global form | same amplitudes, different line operators | the $\mathbb{Z}_6$ quotient |
| Imported completion | a specific model with a scale and a footprint | Pati–Salam, $SO(10)$ |
| Refused | no construction exists | the framework's chiral action |

**The rule for writing about an extension.** State the group, the added content, the predicted signal, the smallest operator, and the current bound. A paragraph that names a model and does not give the bound is a paragraph that will be read as a claim of viability.

**The corpus's own position, in one line.** The framework reaches the algebra $\mathfrak{u}(2)$ and not the group, reproduces no chiral action, no hypercharge value and no scalar, and therefore sits in none of the four classes above: it is a partial reformulation of the connection sector, not a candidate completion.

**What the note refuses.** It refuses the sentence "the framework is indistinguishable from the Standard Model, therefore it is confirmed". The premise is false in the strict sense and unsupported in the loose one. It also refuses the converse, "the framework predicts nothing, therefore it is empty": the parity lock $q\equiv2j\pmod2$ is a check a completion can fail, and it is the one item of the framework that has a falsifier.

## Summary

**The criterion, in one display.** Two theories are indistinguishable when their S-matrices agree. The Kamefuchi–O'Raifeartaigh–Salam theorem makes that set the field redefinitions of one Lagrangian.

**The classification, in one display.** Every candidate is $\mathcal{L}^{(4)}_{\mathrm{SM}}+\sum_{d\ge5}\Lambda^{4-d}c_i\mathcal{O}_i^{(d)}$, and it is classified by the smallest $d$ with $c_i\ne0$ and by $\Lambda$.

**The four classes.**

- Class 0: rewritten, indistinguishable at every energy.
- Class 1: same amplitudes, different global structure; separated by line operators and monopoles, never by a Feynman diagram.
- Class 2: below a stated reach; corrections of order $(E/\Lambda)^{d-4}$, with $8.3\times10^{-5}$ for $d=6$ at $\Lambda=3.2676\times10^{-16}$.
- Class 3: no computable prediction; unfalsifiable, and not the same thing as class 2.

**The single non-zero irrelevant operator.** The Weinberg operator, $d=5$, fixed by the measured neutrino masses. It is the reason the Standard Model is an effective theory.

**The refusals.**

- "Indistinguishable in practice" is not "no consequences"; minimal $SU(5)$ and the minimal spectral-action model are the record.
- "Same low-energy limit" is not "equivalent"; the implication runs one way.
- "Exactly decoupled" is not available once gravity is included.

**The one-sentence version.** The strict list is finite and consists of rewritings; the loose list is open and every entry carries a scale; and the word should never be used without saying which of the two is meant.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{L}^{(4)}_{\mathrm{SM}}$ | the renormalisable Standard Model Lagrangian |
| $\mathcal{O}_i^{(d)}$ | a locally invariant operator of dimension $d$ |
| $c_i$ | its Wilson coefficient |
| $\Lambda$ | the scale of new physics that suppresses it |
| $E$ | the energy at which the operator is probed |
| $G_{\mathrm{SM}}$ | $S(\mathrm{U}(3)\times\mathrm{U}(2))$, the quotient group |
| $\mathbb{Z}_6$ | the kernel of the covering of the product |
| $\varepsilon$ | kinetic mixing of a dark photon |
| $f_a$, $m_a$ | axion decay constant and mass |
| $M_R$ | right-handed neutrino Majorana mass |
| $f$ | composite-Higgs decay constant |
| $q$, $j$ | central charge and spin, in the parity lock $q\equiv2j\pmod2$ |
| $\theta_{\mathrm{QCD}}$ | the strong CP angle, periodic in $2\pi$ |

## Further Reading

**In this order.** Kamefuchi–O'Raifeartaigh–Salam (1961) for the criterion; Appelquist–Carazzone (1975) for the decoupling numbers; Weinberg (1979) for the effective-Lagrangian framing; Baez–Huerta (2010) for the global form of the group; Tong's line-operator lecture for what the quotient changes; then the review of each candidate for its bound.

- Kamefuchi, O'Raifeartaigh and Salam, "Change of variables and equivalence theorems in quantum field theories", *Nuclear Physics* **28** (1961) 529.
- J. S. R. Chisholm, "Change of variables in quantum field theories", *Nuclear Physics* **26** (1961) 469.
- T. Appelquist and J. Carazzone, "Infrared singularities and massive fields", *Physical Review D* **11** (1975) 2856.
- S. Weinberg, "Phenomenological Lagrangians", *Physica* **96A** (1979) 327.
- J. C. Baez and J. Huerta, "The algebra of grand unified theories", *Bulletin of the AMS* **47** (2010) 483, arXiv:0904.1556, for the quotient group and its representations.
- D. Tong, "Line operators in the Standard Model", arXiv:1707.00541, for what the quotient changes and what it does not.
- H. Georgi and S. L. Glashow, "Unity of all elementary-particle forces", *Physical Review Letters* **32** (1974) 438.
- J. C. Pati and A. Salam, "Lepton number as the fourth colour", *Physical Review D* **10** (1974) 275.
- A. H. Chamseddine and A. Connes, "Why the Standard Model", arXiv:0706.3688, for the $5.5558\times10^{-18}$ Higgs prediction and its status.
- A. H. Chamseddine, A. Connes and W. van Suijlekom, "Grand unification in the spectral Pati–Salam model", *JHEP* **11** (2015) 011, for the repair.

**The traps.** Do not quote "indistinguishable" without a scale, and do not quote a bound without a date. Do not treat the quotient $\mathbb{Z}_6$ as a dynamical statement. And do not read the absence of a signal as evidence for a model: every entry in §6 had the same absence.
