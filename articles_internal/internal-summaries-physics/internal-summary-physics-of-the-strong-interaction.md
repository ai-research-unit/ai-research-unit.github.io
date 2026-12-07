# __Internal Summary of the Strong Interaction__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this file is.** A compressed map of the menu section *Biquaternion Universe Strong Force*, twenty-seven articles counted from the anchors of `physics.md` at the time of writing. It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section.

**The five menu subsections, and where this file carries them.**

| Subsection | Articles | Sections of this file |
|---|---|---|
| Generalities | 7 | 1–6 |
| Spin 1 | 6 | 13–14 |
| Spin 1/2 | 6 | 10–12, 15 |
| Spin 0 | 7 | 7–9, 17 |
| Focus on informational aspects | 1 | 16 |

The five sum to twenty-seven. The sections are cut by claim, not by spin, and the table is the alignment: §§1–6 establish the ceiling, §§7–9 take the scalar side, §§10–12 the fermion side, §§13–14 the vector side, §16 the ledger, §17 the imported numbers.

**What the part does.** It is the corpus's **negative** part, and it is the sharpest one. Everywhere else the question is "how much does the framework reach?". Here the question has an answer that is a theorem: **the algebra reaches $\mathrm{SU}(2)$ and it does not reach $\mathrm{SU}(3)$.** Colour is not missing by oversight, not by lack of effort, and not because the construction was left unfinished. It is excluded by two independent counts, and the part spends twenty-four articles working out what that exclusion costs, what survives around it, and which actions can still be written without colour.

**The single structural fact.**

$$
\boxed{\;\dim_\mathbb{R}\mathrm{SU}(3)=8,\qquad \dim_\mathbb{R}\mathrm{U}(2)=4,\qquad \dim_\mathbb{R}\mathbb{B}=8,\qquad \dim_\mathbb{R}\mathbb{B}_{\Phi}=4\;}
$$

**The non-trivial claim.** The exclusion is a result, not a loss. A framework that knows exactly which symmetry groups it can carry and which it cannot is more informative than one that leaves the question open. The exclusion has a *shape*: it kills the triplet, keeps the doublet, keeps one abelian factor, and leaves a well-defined price for passing it — an enlarged carrier, or a non-associative algebra. All three prices are computed in the part.

**The letter, after the migration.** The compact factor keeps its name, $SU(2)$, and the biquaternion statement is that $SU(2)$ **is** the spin group of the spatial rotations, $\mathrm{SU}(2)=\mathrm{Spin}(3)=S^3$, the unit real quaternions. The identification changes no dimension: $\dim\mathrm{SU}(2)=3$, the ceiling argument is untouched, and $\mathrm{SU}(3)$ remains the group the algebra cannot carry. What the identification changes is the reading — the group the strong part builds on is the rotation group of space, so what it carries is what the *spatial* rotations can carry, and the colour wall is the statement that a spatial-rotation group cannot be promoted to an internal one. Articles name $SU(2)$ at the point where the group enters and then write the rotor; the block is in `articles_physics/representation-is-a-function-of-spin.md`, §*The Rotor Conventions*. The rotor block is in `articles_physics/representation-is-a-function-of-spin.md`, §*The Rotor Conventions*.

**The one-sentence version.** The strong part builds everything the algebra's own $\mathrm{SU}(2)$ can carry — instantons, the chiral field, the pion, the Skyrme soliton, the condensate, the multiplets, the running — and transcribes the rest of QCD as *standard input* with the boundary marked on every page.

**The partition of the twenty-seven articles, and why it matters.**

| Block | Articles | Standings |
|---|---|---|
| The ceiling | 2 | the wall restated, and the compact sector read as $\mathfrak{u}(2)$: no $\mathfrak{su}(3)$ among the operators |
| Solitons and topology | 3 | instantons, ADHM, the semiclassical gas |
| The CP-odd sector | 4 | the theta parameter; electric–magnetic duality and the modular group; the axion; the axion's action |
| The chiral sector | 6 | the sigma model and its action, the pion, Skyrme and its action, the condensate |
| Multiplets | 5 | the spin–charge Hilbert space; $\mathrm{SU}(3)$ bookkeeping and Gell-Mann–Okubo; the gluon octet and its eight arrays; the QCD Lagrangian |
| Transcribed numbers | 3 | asymptotic freedom, partons, jets |
| Hadrons | 3 | the proton, the neutron, hadron structure |
| Information | 1 | confinement as the loss of partonic information |

The eight blocks sum to twenty-seven. Two counts moved with the menu: the ceiling pair is now the wall restated plus the compact-sector article, and the $\mathrm{SU}(3)$-multiplet block gained the eight-array article and the duality article joined the CP-odd sector.

**The standing convention, which the part applies without exception.** Each article opens with a line that names its status: *established and recomputed*, *standard, transcribed*, or *gap, left visible*. A reader who needs only the verdict reads §1, §2, §3 and §16. A reader who needs a number reads the transcribed block, knowing the number is standard theory written in the corpus's coordinates.

**One trap fixed at the top.** That $\mathrm{SU}(3)\subset\mathrm{U}(3)\subset\mathrm{U}(4)$ embeds in an enlarged carrier does **not** refute the ceiling. The statement under test is about the group of the algebra $\mathbb{B}$, not about the group of a matrix algebra built over it. Conflating the two is the standard misreading, and §1 separates the three questions that the conflation mixes.

## 1. The Ceiling: Three Questions, Three Answers

**The separation.** Three questions must be separated because they have different answers, and conflating them produces a spurious "problem".

- *What is the symmetry group of the fields that live in the algebra itself?* The group that acts unitarily on $\mathbb{B}$ and on its defining module. Answer: $\mathrm{U}(2)$, that is $\mathrm{SU}(2)\times\mathrm{U}(1)$ up to finite identification.
- *What symmetry group can be embedded in a matrix algebra over $\mathbb{B}$?* For $M_n(\mathbb{B})\cong M_{2n}(\mathbb{C})$ the intrinsic group is $\mathrm{U}(2n)$, and any compact group of dimension at most $4n^2$ with a faithful $2n$-dimensional representation embeds. $\mathrm{SU}(3)$ embeds for $n\ge2$.
- *Can the colour triplet be a module of the algebra?* No. A module over $\mathbb{B}\cong M_2(\mathbb{C})$ has **even** complex dimension, and colour requires a complex three-dimensional space.

$$
[\mathbb B,\mathbb B]=\mathrm{SL}(2,\mathbb C),\qquad \dim_\mathbb R\mathrm{SL}(2,\mathbb C)=6,
\qquad
\mathbb B=\mathrm{SL}(2,\mathbb C)\oplus\mathbb C_{\mathbb B},
\qquad
\mathrm{SU}(2)=\mathrm{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_{\Phi},
$$

$$
\boxed{\;\mathrm{U}(2)=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2),\qquad \dim_\mathbb{R}\mathrm{U}(2)=4,\qquad \dim_\mathbb{R}\mathrm{SU}(3)=8\;}
$$

**The non-trivial claim.** The commutators of the quaternion units give the imaginary quaternions, and the commutators mixing one factor of $i$ with one quaternion unit give their Hermitian partners, so the derived algebra is $\mathrm{SL}(2,\mathbb{C})$ of real dimension six and the centre is one more. The **compact** part of that is four-dimensional, and the eight dimensions $\mathrm{SU}(3)$ needs are not there and cannot be got by any choice of basis, because every compact subalgebra of a real Lie algebra sits in a maximal compact subalgebra, and the maximal compact of $\mathrm{GL}(2,\mathbb{C})$ has dimension four. The module count is the second, independent wall: an even complex dimension can never be three.

**What the answer means, and what it does not.** The algebra's intrinsic group is the rotation group of space twice over — the double cover of $\mathrm{SO}(3)$ inside the material sector, plus one central phase. It is not an internal $\mathrm{SU}(3)$, and the number eight versus four is a count, not a coincidence to be worked around. What the theorem does **not** say is that no theory with colour can be written in biquaternion notation: a colour group can always be tensored on, and §3 states the price.

**One member without a block.** `the-compact-sector-of-the-biquaternions-is-u2` states the same ceiling as a statement about the operators: the compact sector is $\mathfrak{u}(2)$, and no $\mathfrak{su}(3)$ sits among them. It is the theorem in its shortest form, so the section's block stands and this article is named.

**Source.** `articles_physics/quantum-chromodynamics-as-the-residual-of-su4.md`, and *Why the Biquaternion Algebra Reaches SU(2) but Not SU(3)*, an older article that no live page carries. The ceiling is stated in the section above and in §1 of the electroweak summary; the two nearest candidates, `the-ceiling-that-coincides-with-the-lagrangian` and `the-symmetry-group-su3-of-the-strong-force`, make different claims and are not cited. Named as history; no pointer.

## 2. What the Ceiling Is Not: The Three False Routes

**The tempting identifications, all false.** The article names them so that they are not mistaken for a route.

- **"Three letters, so three colours."** The three letters are the adjoint of $\mathrm{SU}(2)$: $\dim\mathrm{SU}(2)=3$ is the *adjoint* dimension. Colour needs three *fundamental* complex dimensions, and the fundamental of $\mathbb{B}$ is $\mathbb{C}^2$.
- **"$\mathbb{B}$ has eight real dimensions, and $\mathrm{SU}(3)$ has eight."** A match of counts between an algebra and a group, where one is the carrier and the other the symmetry acting on it. Wrong slot, wrong object.
- **"The octonions contain $\mathrm{SU}(3)$."** True and irrelevant unless the carrier is non-associative: $\mathrm{Aut}(\mathbb{O})=G_2$, $\dim G_2=14$, $G_2\supset\mathrm{SU}(3)$, and the price is associativity, which every construction in the corpus uses.

**The genuine route, and its price.** Take the matter field to be $\tilde\Xi\otimes c$ with $c\in\mathbb{C}^3$, let $\mathrm{SU}(3)$ act on $c$ and $\mathbb{B}$ on $\tilde\Xi$, and build an $\mathfrak{su}(3)$-valued connection on the colour factor. That constructs *a* theory with colour, and it is exactly the move through which the corpus already passes once — the enlargement to $M_n(\mathbb{B})$, whose intrinsic group is $\mathrm{U}(4)$ for $n=2$ and which contains $\mathrm{SU}(3)$. The price is that the algebra then no longer supplies the symmetry group: the group is chosen, put in by hand, and the algebra acts only on the spectator factor. **The framework stops being a framework and becomes a notation for the Standard Model.** That is the honest statement of the boundary.

**What would settle it.** A theorem of one of two forms, and either outcome is a result: a no-go that forbids the colour group from any carrier the algebra can build, or a construction that produces it without an added factor.

**Source.** `articles_physics/quantum-chromodynamics-as-the-residual-of-su4.md`, and *Why the Biquaternion Algebra Reaches SU(2) but Not SU(3)*, an older article that no live page carries. The ceiling is stated in the section above and in §1 of the electroweak summary; the two nearest candidates, `the-ceiling-that-coincides-with-the-lagrangian` and `the-symmetry-group-su3-of-the-strong-force`, make different claims and are not cited. Named as history; no pointer.

## 3. Instantons: The Algebra's Own Sector, and Where It Stops

**The topological charge, which the algebra writes in the abelian case.**

$$
\boxed{\;Ϙ=\frac{1}{8\pi^2}\int_{\mathbb{R}^4}\mathrm{Tr}\!\left(F\wedge F\right)=\frac{1}{8\pi^2}\int_{\mathbb{R}^4}d^4r\;\frac{1}{4}\epsilon_{{\imath}{\jmath}\rho\sigma}\mathrm{Tr}\!\left(F_{{\imath}{\jmath}}F_{\rho\sigma}\right),\qquad Ϙ\in\mathbb{Z}\;}
$$

$$
\boxed{\;S\ge\frac{8\pi^2}{g^2}\,|Ϙ|\;},
\qquad
ϙ(x)=\frac{1}{4}\epsilon_{{\imath}{\jmath}\rho\sigma}\mathrm{Tr}\!\left(F_{{\imath}{\jmath}}F_{\rho\sigma}\right)=\frac12\mathrm{Tr}\!\left(\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}\star F_{{\imath}{\jmath}}\right).
$$

**The affirmative finding, and it is not small.** In the Maxwell sector the topological density is **not foreign** to the framework's invariant calculus: the imaginary part of the biquaternion norm *is* the Pontryagin density up to a constant,

$$
\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}\star F_{{\imath}{\jmath}}=4i\,I_2\ \ (\text{Lorentzian}),\qquad
\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}\star F_{{\imath}{\jmath}}=4\,I_2\ \ (\text{Euclidean}),\qquad I_2=\vec E\cdot\vec B .
$$

So the abelian instanton does not need a new object, and the BPST instanton itself is built inside the compact factor $\mathrm{SU}(2)=\mathrm{span}_\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_\Phi$, with the Bogomolny bound fixing its action.

**The negative finding, which is the article's real content.** The non-abelian density needs two things the abelian one does not: the wedge of two algebra-valued two-forms, and a **matrix trace** over the representative algebra. The wedge is available. The trace is not. The biquaternion norm is a **rank-two bilinear of a single algebra element**: it pairs $\tilde F$ with $\tilde F^{\natural}$ through the quaternion product and produces one scalar, using its one algebra slot. The non-abelian density pairs *two* representative-algebra-valued objects in a trace, and the norm has no second slot in which to do that.

**The evidence, stated as the article states it.** Under a local transformation with $\tilde U\in\mathrm{SU}(2)$ the components transform as $F_{{\imath}{\jmath}}\mapsto\tilde UF_{{\imath}{\jmath}}\tilde U^{-1}$, which does **not** extend to a conjugation of $\mathcal F$, because $\tilde U^{-1}$ does not commute with the basis elements $\bar e_{\imath} e_{\jmath}$:

$$
\mathcal{F}\;\longmapsto\;\mathcal{F}_2=\tfrac12\sum_{{\imath}{\jmath}}\left(\tilde UF_{{\imath}{\jmath}}\tilde U^{-1}\right)\bar{e}_{\imath} e_{\jmath}\;\neq\;\tilde U\,\mathcal{F}\,\tilde U^{-1}.
$$

The norm of the representative is therefore **not locally invariant**: $17.1838\to17.3970$ on a random $\mathrm{SU}(2)$-valued two-form, while the matrix-trace density was invariant to machine precision. The invariant content of the non-abelian representative is the matrix trace, and the biquaternion norm does not supply it. This is where the framework's **rank-two, single-slot** limitation meets the topological density — the same limitation recorded for the electromagnetic energy–momentum tensor — and it is left as a gap, not closed by forcing a construction.

**Source.** `articles_physics/instantons-and-solitons-in-biquaternionic-form.md`.

## 4. ADHM: The One Construction Whose Native Language Is This One

**The bijection.**

$$
\bigl\{\text{self-dual connections on }\mathbb{R}^4\text{ of charge }k\bigr\}\big/\text{connection}
\;\longleftrightarrow\;
\mu^{-1}(0)/\mathrm{U}(k),
$$

$$
F_{12}=F_{34},\qquad F_{13}=-F_{24},\qquad F_{14}=F_{23}.
$$

**The non-trivial claim.** The ADHM construction is unusual among the results of connection theory in that its natural language is already the language of the framework: the self-duality equation on $\mathbb{R}^4$ is a quaternionic equation, the data are quaternionic, and the moment map $\mu$ is the **quaternionic moment map** — three real components of $\mu_\mathbb{R}$ and the complex equation $\mu_\mathbb{C}$ together have $k^2+2k^2=3k^2$ real components, which is the real dimension of $\mathrm{U}(k)\otimes\mathrm{Im}\,\mathbb{H}$. The quotient by $\mathrm{U}(k)$ is a hyperkähler quotient, and the statement that four equations are the components of one quaternionic equation is what gives the construction its structure. The moduli dimension is $8k$ for $\mathrm{SU}(2)$, of which $8k-3$ is physical, and both figures come from the quotient rather than from counting by hand.

**The three real components of $\mu_\mathbb{R}$ and the complex $\mu_\mathbb{C}$ are one quaternionic equation.** That sentence is the whole reason the part can claim something here that other parts of the corpus import: the algebra is not decoration on ADHM, it is the type in which ADHM is written.

**Source.** `articles_physics/the-adhm-construction-and-biquaternion-instanton-data.md`.

## 5. The Gas: Three Items the Algebra Owns, One It Does Not

$$
Z=\int\mathcal{D}\mathcal{A}\;\exp\bigl(-S[\mathcal{A}]\bigr).
$$

**The non-trivial claim, in four items.** *The saddle is the framework's*: the self-dual connection is the BPST instanton built in $\mathrm{SU}(2)\subset\mathbb{B}_\Phi$, and its action is fixed by the Bogomolny bound. *The density is the framework's in the abelian case and the matrix trace otherwise*: in the abelian sector it is proportional to the invariant $I_2=\vec E\cdot\vec B$, in the non-abelian one it is the trace, as §3 states. *The moduli are the framework's*: the collective-coordinate measure integrates over the ADHM moduli space, whose dimension $8k$ and physical dimension $8k-3$ come from the quaternionic quotient of §4, so the integration measure factorises into the four collective coordinates of position and scale and the rest, and the quaternion structure is what makes the factorisation explicit. *The dynamics is imported*: the measure, the Faddeev–Popov procedure, the one-loop determinants, the beta function and the numerical prefactors are quantum field theory — the algebra is a complexified **classical** structure and has no path integral of its own.

**Why the boundary is drawn here and not elsewhere.** Because a reader can check it: the saddle, the density, the moduli and the measure are four separable items, and the first three are the algebra's while the fourth is not. A claim that the whole gas is "derived" would be false at exactly one of the four.

**Source.** `articles_physics/the-semiclassical-expansion-and-the-instanton-gas-in-biquaternionic-form.md`.

## 6. Theta, Strong CP, and What the Algebra Cannot Value

$$
\boxed{\;S_\theta=\frac{\theta_{\mathrm{vac}}}{32\pi^2}\int\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}F_{\mathrm{dual},{\imath}{\jmath}},\qquad F_{\mathrm{dual},{\imath}{\jmath}}=\tfrac12\sum_{\rho,\sigma}\epsilon_{{\imath}{\jmath}\rho\sigma}F_{\rho\sigma}\;}
$$

$$
\tfrac14\sum_{{\imath},{\jmath},\rho,\sigma}\epsilon_{{\imath}{\jmath}\rho\sigma}F_{{\imath}{\jmath}}F_{\rho\sigma}
=\tfrac12\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}F_{\mathrm{dual},{\imath}{\jmath}}=2i\,I_2\quad(\text{Lorentzian}),\qquad I_2=\vec E\cdot\vec B,
\qquad
Ϙ=\frac{1}{8\pi^2}\int\mathrm{Tr}\bigl(F\wedge F\bigr)\in\mathbb{Z}.
$$

**The non-trivial claim.** The framework supplies the theta term's **density**, its parity-odd character as the invariant $I_2$, its periodicity, and its role in the vacuum. It does **not** supply the value of $\theta_{\mathrm{vac}}$, and the reason is structural rather than technical: $\theta_{\mathrm{vac}}$ is not an element of the algebra, it is a **coefficient in the action**, and the algebra is a complexified classical structure with no action principle that would fix such a coefficient. A framework that could produce $\theta$ would have to be a framework with a dynamics.

**The one structural contribution, and it is exact.** The axial rotation is the pair of **opposite phases on the two values**, and the mass is the term that couples them. The algebra makes the structure visible at no cost — two values, one coupling, one phase difference; no grading, no second unit, no side. The contrast that matters is with the **central** phase: it multiplies the two values alike, so it cannot rotate the mass, and that is the same letter law as in the electroweak part seen from the other side. Note the sign convention: $\vec E\cdot\vec B$ is what the algebra's own invariant supplies, and in Lorentzian signature the pseudoscalar density is $2i$ times it.

**The measurement that stands over it.** $|\bar\theta|\lesssim10^{-10}$, and the neutron EDM is the observable that enforces it. The framework records the bound and has no mechanism that would explain the smallness — that is the strong CP problem in this part's terms: a coefficient the algebra cannot see, bounded by an experiment the algebra does not predict.

**One member without a block.** `electric-magnetic-duality-and-the-modular-group-in-biquaternionic-form` adds the duality of the free field, the complex coupling, the charge lattice and its modular action; the section owns the theta angle and the article owns its group, so it is listed here.

**Source.** `articles_physics/the-theta-parameter-and-strong-cp-in-biquaternionic-form.md`.

## 7. The Axion: The Central Phase Does the Job

$$
\tilde{\Xi}=\frac{\rho(\tilde{Q})}{\sqrt2}\,\exp\bigl(i\,a(\tilde{Q})/f_a\bigr)\,e_t\in\mathbb{B}_C,
\qquad a\longmapsto a+2\pi f_a,
\qquad
\mathrm{U}(1)_{\mathbb{B}}=\bigl\{\exp(i\theta_{\mathrm{cen}})e_t\bigr\},
$$

$$
\boxed{\;V\!\left(\bar\theta+\frac{a}{f_a}\right)=\Lambda^4\left[1-\cos\!\left(\bar\theta+\frac{a}{f_a}\right)\right],\qquad \frac{dV}{d(a/f_a)}=0\text{ at }\bar\theta+\frac{a}{f_a}=0,\qquad m_a=\frac{\Lambda^2}{f_a}\;}
$$

$$
m_a=1.8919\times10^{-34}\times\frac{3.2676\times10^{-8}}{f_a},\qquad
g_{a\gamma\gamma}=\frac{\alpha}{2\pi f_a}\left(\frac{E}{N}-1.92\right),\qquad
\Omega_a h^2\sim0.1\left(\frac{f_a}{3.2676\times10^{-8}}\right)^{7/6},
\qquad
\bar\theta_{\text{eff}}=\bar\theta+\frac{a}{f_a}.
$$

**The non-trivial claim.** The Peccei–Quinn symmetry **is** the central phase, and the algebra carries it without any enlargement: the shift $a\mapsto a+2\pi f_a$ is a rotation of $\mathrm{U}(1)_{\mathbb{B}}$, the potential depends only on $\bar\theta+a/f_a$, and the minimum sits at $\bar\theta_{\text{eff}}=0$ — which is the mechanism, and it is *dynamical relaxation*, not a cancellation by hand. That is the one place in the CP-odd block where the framework's own structure does the work rather than transcribing. The mass relation $m_a=\Lambda^2/f_a$ follows from the cosine by a second derivative, and the three phenomenological numbers follow from it.

**The gap, named.** The framework does not produce $\Lambda$ — the scale of the non-perturbative potential — because that is the QCD scale, and QCD is the wall. So the *form* of the potential and the way it relaxes $\bar\theta$ are the framework's; the numerical scale inside it is imported, exactly as the instanton gas imports its determinants.

**A trap in the shift symmetry.** The anomalous coupling $a\,F\tilde F/f_a$ respects the shift only up to the integer $\oint F\tilde F$: $\delta S=2\pi f_a\cdot Ϙ/f_a=2\pi Ϙ$, which is the statement that the shift is a symmetry of the exponent and not of the action. The article states it as the reason the axion can relax the vacuum angle without being a free parameter.

**Source.** `articles_physics/the-axion-and-the-peccei-quinn-mechanism-in-biquaternionic-form.md`.

## 8. The Chiral Field: Sigma Model and Pion

$$
\tilde U=\exp\!\left(\frac{\vec\pi}{f_\pi}\right),\qquad \langle\tilde U\rangle_\natural=\tilde U\tilde U^{\natural}=e_t,
\qquad \vec\pi=\sum_{k\in\{x,y,z\}}\pi_k\vec e_k\in\mathfrak{su}(2)\subset\mathbb{B}_\Phi,
$$

$$
\boxed{\;\mathcal{L}_\pi^{(2)}=-\frac{f_\pi^2}{2}\sum_{\imath}\mathrm{Sc}\!\left(\frac{\partial\tilde U}{\partial R_{\imath}}\frac{\partial\tilde U^{\natural}}{\partial R_{\imath}}\right)\;}
\qquad
\boxed{\;m_\pi^2f_\pi^2=-\left(m_u+m_d\right)\langle\bar qq\rangle\;}
$$

**The non-trivial claim, sigma-model side.** The framework's group-valued field — the unit real quaternions $\mathbb{H}^1_\mathbb{B}$, or the central phase — satisfies the **Maurer–Cartan equation**, and the biquaternion norm is the invariant metric on the group. So the target space of the nonlinear sigma model is the framework's own unit sphere, the flat connection is the Maurer–Cartan form, and the power counting is the derivative counting. What the framework does **not** supply is the axial–vector decomposition of the currents tied to chirality: the global $SU(2)_L\times SU(2)_R$ is there, the separation into the two chiral currents is not, and that is the letter law again.

**The non-trivial claim, pion side.** The pion is the **adjoint of the material sector**: $\vec\pi=\sum_{k\in\{x,y,z\}}\pi_k\vec e_k$ with $[\vec e_j,\vec e_k]=2\sum_l\epsilon_{jk l}\vec e_l$, and the normalisation is the plain weight of the units, $\mathrm{Sc}(\vec\pi^2)=-\sum_{k\in\{x,y,z\}}\pi_k\pi_k$ and $2\,\mathrm{Sc}(T_aT_b)=-\tfrac12\delta_{ab}$ with $T_k=\tfrac{i}{2}\vec e_k$. One normalisation, used by the pions, by the custodial triplet and by the weak vertex — that coincidence is a genuine framework statement, because it is the *same* group and the *same* adjoint appearing at two scales.

**The mass relation, which is the sector's one genuine bridge.** The mass term is

$$
\mathcal{L}_\pi^{\text{mass}}=f_\pi^2B_0\,\mathrm{Sc}\!\left(M\tilde U+M^{*}\tilde U^{*}\right),
\qquad M=\frac{m_u+m_d}{2}e_t+i\frac{m_u-m_d}{2}\vec e_z,\qquad M^{*}=M,
$$

and since $\tilde U+\tilde U^{*}=2\cos(|\pi|/f_\pi)e_t$, expanding gives $m_{\pi^\pm}^2=m_{\pi^0}^2=B_0(m_u+m_d)$ and then the Gell-Mann–Oakes–Renner relation above. **The algebra supplies the functional form — the cosine and hence the relation between $m_\pi$, $m_q$ and the condensate — and does not supply the value of $\langle\bar qq\rangle$**, which belongs to the strong sector and hence to the wall. The Goldberger–Treiman relation $g_A\,m_N=f_\pi\,g_{\pi NN}$ is carried by the same axial current.

**Source.** `articles_physics/the-nonlinear-sigma-model-in-biquaternionic-form.md`, `articles_physics/the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant.md`.

## 9. Skyrme: Winding Is Baryon Number

$$
\boxed{\;B_{\imath}=\frac{1}{24\pi^2}\sum_{{\jmath},\rho,\sigma}\varepsilon_{{\imath}{\jmath}\rho\sigma}\,\mathrm{Tr}\!\left(j_{\jmath} j_\rho j_\sigma\right),\qquad j_{\imath}=\tilde U^{-1}\partial/\partial R_{\imath}\,\tilde U,\qquad \sum_{\imath}\varepsilon_{\imath}\,\partial/\partial R_{\imath} B_{\imath}=0\text{ identically}\;}
$$

**The non-trivial claim.** The skyrmion field **is** the pion's chiral field — a map from spacetime to the group — so this article needs no new object: the field is §8's $\tilde U$, the current is its Maurer–Cartan form, and the topological current is the contraction of three of them. The winding number is conserved identically (the divergence vanishes as an algebraic identity, not by an equation of motion), it is an integer, and the article identifies it with baryon number, $B=N_{\text{baryon}}$. Derrick's theorem is why the fourth-order Skyrme term is needed: a scaling argument kills any static soliton of the second-order Lagrangian alone, so the term is forced rather than added.

**The boundary.** The framework supplies the field, the current, the conservation and the soliton's stability requirement. It does not derive the coefficient of the Skyrme term, does not derive that nature uses this mechanism, and does not connect the winding to colour — the connection between baryon number and three quarks is exactly the item the ceiling forbids.

**Source.** `articles_physics/the-skyrme-model-and-the-topological-baryon-in-biquaternionic-form.md`.

## 10. The Condensate: What Is Established and What Is Transcribed

**The chirality-odd bilinear.**

$$
\tilde{\Xi}^{*}\,iR_{\mathrm{axf},\vec e_x}\,\tilde{\Xi}
$$

$$
\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5k}\rangle_{\natural}=\frac{m_u+m_d}{2}\,\bar q\,(i\xi)\,T_k\,q,
\qquad
\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5k}\rangle_{\natural}=f_\pi m_\pi^2\,\pi_k+\cdots
$$

**The non-trivial claim, split in two and kept split.** *Established and recomputed*: the massless two-sided equation $\mathcal D\tilde\Xi=0$ carries the vector phase — left multiplication by a central element — and a second, axial-looking phase; the bilinear above is chirality-odd and Lorentz-invariant, changes sign under $\xi$, and **vanishes on an element of a single value**, so it pairs the two values and only them. That last property is the framework's own statement of why a condensate needs both letters, and it is what makes the order parameter possible. *Standard, transcribed*: the Nambu–Jona-Lasinio gap equation, the critical coupling $G_c$, the mean-field condensate and the Goldstone counting are textbook, stated in the corpus's notation.

**The identification that carries the physics.** The framework's mass coefficient and the condensate are the same object seen twice, $m\leftrightarrow-2G\langle\tilde\Xi^*iR_{\mathrm{axf},\vec e_x}\tilde\Xi\rangle$, so a mass is what a condensate looks like inside the equation. And the centrality of the order parameter's value is what makes the symmetry breaking pattern the right one: the central phase passes through the linear chiral pair and is conserved, the axial phase does not and is broken.

**The gap, left visible.** No colour group and no strong connection dynamics, so the framework cannot say *why* the condensate forms. It can say what the condensate is and what it breaks, given that it forms.

**Source.** `articles_physics/the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.md`.

## 11. The Multiplets Without Colour: Bookkeeping and Gell-Mann–Okubo

$$
N(n,n_{\mathrm{dyn}})=\tfrac12\,(n+1)(n_{\mathrm{dyn}}+1)(n+n_{\mathrm{dyn}}+2),
\qquad
n-m\equiv0\pmod 3,
$$

$$
\boxed{\;m=m_0+\alpha+\beta Y+\gamma\Bigl(I(I+1)-\tfrac14Y^2\Bigr)\;}
\qquad
\boxed{\;m_Ζ+m_N=\tfrac12\bigl(3m_\Lambda+m_\Sigma\bigr)\;}
$$

$$
m_N+m_Ζ=7.3746\times10^{-20},\qquad \tfrac12(3m_\Lambda+m_\Sigma)=7.4178\times10^{-20},
\qquad
m_0=\tfrac14\bigl(m_N+m_\Lambda+m_\Sigma+m_Ζ\bigr).
$$

**The non-trivial claim.** The $\mathrm{SU}(3)$ representation theory is **standard and complete**, and it can be written down without a colour group: the degree formula, the $N\leftrightarrow n$, $m\leftrightarrow n_{\mathrm{dyn}}$ symmetry, the mod $3$ rule for which representations are admissible as particle multiplets, and the reduction of the octet into isospin multiplets

$$
\mathrm{sym}_0^{(1,1)}=Ξ_3\oplusΞ_2\oplusΞ^{*}_2\oplusΞ_0,
\qquad
Ξ_3=\{\Sigma^+,\Sigma^0,\Sigma^-\},\ \ Ξ_2=\{p,n\},\ \ Ξ^{*}_2=\{Ζ^-,Ζ^0\},\ \ Ξ_0=\{\Lambda\}.
$$

The Gell-Mann–Okubo formula follows from the **Okubo ansatz** — a mass operator $D=\lambda\mathbf 1+\mu A+\nu A^2+\cdots$ in the algebra of the octet — and its first-order truncation is the boxed linear form. The two sum rules are the content: the equal-spacing rule, and the value $m_0=\tfrac14(m_N+m_\Lambda+m_\Sigma+m_Ξ)$.

**The two numbers, and why they are quoted as they are.** $2256.9$ against $7.4178\times10^{-20}$: a $0.6\%$ agreement, which is the accuracy of first-order breaking. It is a **check, not a derivation**: the framework does not produce $\alpha,\beta,\gamma$ and does not produce the multiplet assignment. What it supplies is that the formula's *form* is the most general first-order breaking on an octet, and that the three $\mathrm{SU}(2)$ subgroups of the Okubo basis are the ones the physical isospin, $U$-spin and $V$-spin use.

**The hard boundary of this article.** Everything here is group theory plus measured masses. Writing $\mathrm{SU}(3)$ multiplets does not put colour in the algebra; it records that the algebra's own $\mathrm{SU}(2)$ sits inside $\mathrm{SU}(3)$ as the isospin subgroup — a statement the ceiling permits and the ceiling's converse does not follow from.

**Source.** `articles_physics/su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form.md`.

## 12. The Spin–Charge Hilbert Space: The Programme's Bridge

$$
\mathcal{H}_S\otimes\mathcal{H}_Q\otimes\mathcal{H}_\infty,
\qquad
\dim\mathrm{sym}^{(k,r)}=(k+1)(r+1)=(2l+1)(2\bar l+1)\ \text{for}\ \tau^{l\bar l},\ k=2l,\ r=2\bar l .
$$

**The non-trivial claim, and what it is for.** The article records the construction by which the spinor-structure programme writes the particle content as vectors of **one** Hilbert space: Pauli's doubling gives the spin factor, Heisenberg's and Kemmer's doublings give the charge factor, and the state vector is a list of the representation labelling the particle in each factor, on which the internal groups act by a **central extension**. The supermultiplets of the eightfold way are then the orbits. This is worth a section because it is the only place in the part where the classification is built rather than quoted, and because it makes the boundary explicit at the level of the carrier: the **spin** factor is the framework's, the **charge** factor is an addition.

**The three standings, in the article's own words.** *Established and recomputed*: the spin multiplet $\mathcal{H}_S^{2s+1}\otimes\mathcal{H}_\infty$ and the charge multiplet $\mathcal{H}_Q^m\otimes\mathcal{H}_\infty$; the triplet's members $\tau^{1,0}$, $\tau^{1/2,1/2}$, $\tau^{0,1}$ with spins $+1,0,-1$, and the doublet's $\tau^{1/2,0}\oplus\tau^{0,1/2}$ with spins $\pm\tfrac12$; that a symmetry of rays is $*$-unitary or antiunitary, over $\mathbb{C}$ and only over $\mathbb{C}$. *Transcribed*: the von Neumann and convergence conditions, the superselection interpretation, the central-extension treatment of the internal symmetries, and the particle content. *Gap*: no derivation of the internal group, no derivation of $\mathcal{H}_\infty$, and no map between this Hilbert space and the corpus's field-in-a-module description.

**The one line that matters for the ceiling.** The charge factor carries $\mathrm{SU}(3)$ and the framework's algebra does not: the bridge is built *on top of* the wall, not through it.

**Source.** `articles_physics/the-spin-charge-hilbert-space-and-the-su3-supermultiplets-in-biquaternionic-form.md`.

## 13. The Gluon Octet: Three Obstructions and Two Prices

$$
\sum_{c,e}f_{ace}f_{bce}=C_2(G)\,\delta_{ab},\qquad C_2(G)=3,\qquad C_2(\text{fundamental})=\frac{N^2-1}{2N}=\frac43,\qquad T(\text{fundamental})=\frac12,
$$

$$
\beta_{g_s}=-\frac{g_s^3}{16\pi^2}b_0,\qquad b_0=\frac{11}{3}C_2(G)-\frac{2}{3}\sum_{\text{Weyl}}T(r)=11-\frac23N_f,
$$

$$
\mathrm{Aut}(\mathbb{O})=G_2,\quad \dim G_2=14,\quad G_2\supset\mathrm{SU}(3),\qquad
SU(3)\subset\mathrm{U}(3)\subset\mathrm{U}(4),\quad \dim_\mathbb{R}SU(4)=15 .
$$

**The non-trivial claim, as three named obstructions.** *The dimension of the compact algebra*: four, against the eight $\mathrm{SU}(3)$ needs. *The dimension of the modules*: every $\mathbb{B}$-module has even complex dimension, and both the triplet and the adjoint of $\mathrm{SU}(3)$ are odd-dimensional. *The symmetric invariant*: the octet's singlet contraction needs $d_{abc}$ and hence the cubic Casimir, which exist for $\mathrm{SU}(3)$ and for no $\mathrm{SU}(2)$; the algebra supplies $f_{abc}$ from the quaternion commutator and nothing of that kind. Three independent counts, one verdict.

**Two prices, both computed.** The **octonion route**: non-associativity, and the automorphism group is $G_2$ of dimension fourteen, inside which $\mathrm{SU}(3)$ sits as a subgroup — so the colour group is reachable and every product in the corpus that assumes associativity is lost. The **enlarged carrier**: $M_2(\mathbb{B})\cong M_4(\mathbb{C})$, intrinsic group $\mathrm{U}(4)$ of dimension fifteen, which contains $\mathrm{SU}(3)$ — and the algebra then acts on the spectator factor only.

**What the framework does reach.** The **free constituent**: a colour-fixed gluon is a massless material vector, its two helicities are the self-dual/anti-self-dual split of the field strength, and the form of the non-abelian self-couplings comes out of the expansion of the structure constants. So the kinematics is right and the multiplet is absent — the sharpest single statement in the part.

**One member without a block.** `the-eight-axf-matrices-of-the-gluons-in-detail-every-matrix-every-gluon-its-entries-its-spectrum-and-its-fate` is the octet at the level of the arrays: eight matrices, the spectrum $0,0,\pm i$ on all eight, the $28$ brackets with $27$ nonzero, and the ninth cell that is not a gluon. It is the section's obstruction article written out, so it is named rather than blocked.

**Source.** `articles_physics/the-gluon-an-octet-outside-the-biquaternion-algebra.md`.

## 14. The Transcribed Block: Four Articles That Import Their Numbers

**The standing, repeated in all four.** Everything quantitative is standard theory in the corpus's coordinates and notation; it is **standard input, not a framework result**. The block exists so that the ceiling has a *scale* — so that the reader can see what is on the other side of the wall, in the same letters, with the price marked.

**The Lagrangian and the rules.** One Lagrangian with four pieces and four vertices: the representative part, the quark part, the fixing part and the ghost part; the vertices are the three-gluon, the four-gluon, the quark–gluon and the ghost–gluon.

$$
\mathcal{A}_{2,{\imath}}=\tilde U\,\mathcal{A}_{\imath}\,\tilde U^{-1}+\frac{i}{\kappa}\,(\partial/\partial R_{\imath}\tilde U)\,\tilde U^{-1},
\qquad
[e_a,e_b]=2\,\varepsilon_{abc}\,e_c,\qquad T_a=\tfrac12e_a,\quad [T_a,T_b]=\varepsilon_{abc}T_c,\quad 2\,\mathrm{Sc}(T_aT_b)=-\tfrac12\delta_{ab}.
$$

The colour factors are $C_F=\tfrac43$, $C_A=3$ and $T_R=\tfrac12$ — and the article checks the $\mathrm{SU}(2)$ algebra of the corpus against the gluon vertices: on the compact factor the same vertices exist with the same shape, so the **form** of the non-abelian vertex is verified in the algebra while the **octet** is not. That check is the article's one original contribution.

**Asymptotic freedom.**

$$
\beta_{g_s}=\mu\frac{dg_s}{d\mu}=-\frac{g_s^3}{16\pi^2}b_0,\qquad b_0=\frac{11}{3}C_A-\frac43T_RN_f,
\qquad
\alpha_s(\mu)=\frac{2\pi}{b_0\ln(\mu/\Lambda)},
\qquad
\Lambda=\mu_0\exp\!\left(-\frac{2\pi}{b_0\alpha_s(\mu_0)}\right).
$$

**The non-trivial claim.** The sign is negative because the connection contribution dominates the fermion one, and $\Lambda$ follows by dimensional transmutation with $\partial\ln\Lambda/\partial\alpha_s=-59$. The conformal anomaly then gives the proton mass,

$$
\sum_{\imath}\varepsilon_{\imath} T_{{\imath}{\imath}}=\frac{\beta_{g_s}}{2g_s}\sum_{a,{\imath},{\jmath}}G^a_{{\imath}{\jmath}}G^a_{{\imath}{\jmath}}=-\frac{b_0\alpha_s}{8\pi}\sum_{a,{\imath},{\jmath}}G^a_{{\imath}{\jmath}}G^a_{{\imath}{\jmath}},
$$

which is §15's central number. Every symbol $C_A$, $T_R$, $N_f$ is imported; the framework supplies the beta function's *shape* from its renormalisation-group machinery and no coefficient.

**Partons.**

$$
F_2(x,Q^2)\to\sum_f e_f^2\,x\left[q_f(x)+\bar q_f(x)\right],
\qquad
F_2(x)=2xF_1(x),
\qquad
\int_0^1\frac{dx}{x}\left(F_2^{p}-F_2^{n}\right)=\frac13+\frac23\int_0^1\left(\bar u-\bar d\right)dx .
$$

**The non-trivial claim, and it is about what is imported.**  elsewhere the corpus imports *numbers* — a coupling at one scale, $N_c$, $m_t$. Here it imports *functions*: the densities $q(x,Q^2)$ and $g(x,Q^2)$ are not parameters of any Lagrangian and cannot be computed from one at any finite order. $F_2=2xF_1$ is Callan–Gross, derived in three lines from spin-$\tfrac12$ constituents; $R\neq0$ is what says the constituents have spin $\tfrac12$ and carry a gluon field; and the scaling violations are the running coupling written as a convolution.

**Jets.**

$$
R=\frac{\sigma(e^+e^-\to\text{hadrons})}{\sigma(e^+e^-\to\mu^+\mu^-)}=N_c\sum_fQ_f^2\left[1+\frac{\alpha_s}{\pi}+c_2\left(\frac{\alpha_s}{\pi}\right)^2+\dots\right],
\qquad
\frac{\sigma_{3}}{\sigma_0}=\frac{2\alpha_sC_F}{\pi}\ln^2\frac{1}{y}\left[1+O\!\left(\frac{1}{\ln(1/y)}\right)\right].
$$

**The non-trivial claim.** This is the one article in the block whose individual terms are **infinite** while the sum is finite. The soft and collinear divergences cancel between real and virtual emission — the KLN statement — and the cancellation is what makes a jet cross section a prediction rather than a regularised artefact. $R$ at leading order counts the colours; the $\alpha_s$ correction is the same coupling as in $\Lambda$; and infrared safety is the criterion that decides which observables survive the cancellation.

**Source.** `articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md`, `articles_physics/asymptotic-freedom-and-the-running-of-the-strong-coupling.md`, `articles_physics/the-parton-model-and-deep-inelastic-scattering.md`, `articles_physics/jets-the-qcd-cross-section-and-the-infrared-structure.md`.

## 15. The Hadrons: Representation, Not Derivation

**The framework contributes representation, and the boundary is stated before the list.** A proton is a structureless spin-$\tfrac12$ biquaternion Dirac field with a charge operator; a neutron is the same with zero charge; and the algebra is simple, with one class of simple carrier, so **every** structureless spin-$\tfrac12$ field is an element of the same algebra with the same two values. The algebra contains no discriminator between the two: what makes the proton a proton is its charge, and what makes both of them hadrons is outside.

**The four-part claim about the mass, which is the part's best single paragraph.**

$$
9.0\ \text{MeV (current quark masses)}\quad\text{against}\quad 938.3\ \text{MeV (the proton)} .
$$

- The mass is **not** a sum of masses: $9.0$ against $3.066\times10^{-20}$, and the difference is the whole phenomenon.
- The mass **is** the conformal anomaly: a classical theory with no dimensionful parameter has a traceless energy–momentum tensor, the quantum theory does not, and the trace is proportional to the beta function.
- The mass is therefore **non-perturbative in a precise sense**: $\Lambda_{\mathrm{QCD}}$ depends on the coupling as $e^{-2\pi/b_0\alpha_s}$, which has an essential singularity at $\alpha_s=0$, so no finite order and no sum of finite orders produces it.
- What "the spin of the proton" means is a **decomposition, not a fact**: $\tfrac12=\tfrac12\delta\Sigma+L_q+J_g$ with $\delta\Sigma\approx0.32$, so two thirds of the spin is not carried by quark spin.

**What the framework does not supply.** Compositeness and colour. The proton's spin-$\tfrac12$ in standard physics is the total angular momentum of three spin-$\tfrac12$ constituents in a colour-singlet state; in this framework it is represented, not built. The magnetic moment is a neutral field's nonzero moment, and the moment's *value* is imported. The gaps are named one by one rather than averaged: no colour, no confinement, no constituents, no binding.

**Source.** `articles_physics/the-proton-in-biquaternionic-form.md`, `articles_physics/the-neutron-in-biquaternionic-form.md`, `articles_physics/hadron-structure-from-qcd-the-bound-state-problem.md`.

## 16. The Ledger

**Established**: the compact-algebra ceiling and the module parity; the abelian Pontryagin density as the imaginary part of the biquaternion norm; the BPST instanton inside the compact factor and the Bogomolny bound; the ADHM data as quaternionic and the quotient dimension; the Maurer–Cartan equation for the group-valued field; the chirality-odd bilinear and its vanishing on a single value; the pion as the adjoint with one normalisation shared with the custodial triplet; the Skyrme winding as an identically conserved integer; the Peccei–Quinn symmetry as the central phase.

**Transcribed**: the theta term's coefficient and the strong-CP bound; the NJL gap equation; the $\mathrm{SU}(3)$ representation theory and the Okubo ansatz; the QCD Lagrangian, its four vertices and its colour factors; the beta function, $\Lambda$, the conformal anomaly; the parton densities; the jet cross sections.

**Carried, in the letters**: the three actions of §17 — the sigma model's single term, Skyrme's commutator, the axion's periodic potential — with their pairings forced by the carriers and their coefficients $f$, $e$, $f_a$ and $\Lambda^{4}$ imported.

**Imported**: $N_c=3$; the colour group; the numbers $C_A$, $C_F$, $T_R$; $\alpha_s$ at one scale; every hadron mass; the quark masses.

**Refused, as results**: colour inside the algebra; confinement; a derivation of $\theta_{\mathrm{vac}}$; the baryon-number–colour connection; any dynamical input to the condensate.

**The one-line verdict.** The part builds everything the algebra's own $\mathrm{SU}(2)$ can carry, transcribes the rest of QCD with the boundary marked on every article, and turns the failure into a theorem with a price list attached to it.

**One member without a block, and it is the informational reading.** `confinement-and-the-loss-of-partonic-information-in-biquaternionic-form` translates confinement into information language: the partonic information is lost rather than confined, and the reading adds no dynamics. It is the section's ledger in another vocabulary.

## 17. The Lagrangian Articles of This Category

**Three exist, and the sharp statement is narrower than "no action".** The chiral sector and the CP-odd sector have actions — the sigma model, the Skyrme model, the axion — and they are the part's only Lagrangian articles. What does not exist is an action carrying a colour label: the method needs fields that are elements of the algebra, colour is a three-dimensional representation, and the algebra's largest compact group is $\mathrm{U}(2)$. No article of the family corresponds to a gluon, a quark or a hadron.

**The three, and what each settles.**

- *The Lagrangian and the Nonlinear Sigma Model* — $S=-\frac{f^{2}}{2}\int d^{4}r\,\mathrm{Sc}\bigl(\bar j_{\imath} j_{\imath}\bigr)$ with $j_{\imath}=\tilde U^{\natural}\partial_{\imath}\tilde U$ and $\tilde U\tilde U^{\natural}=e_t$. The constraint is the nonlinearity and it is what gives the three degrees of freedom; the variation inside the constraint is $\partial_{\imath}\bar j_{\imath}=0$, the parent's equation; the coefficient $f^{2}$ cancels from that equation and enters only in the interactions; the target admits no invariant but the derivative series, so the model is effective by geometry and not by choice.
- *The Lagrangian and the Skyrme Model* — $S=\int d^{4}r\,[-\frac{f^{2}}{2}\mathrm{Sc}(\bar j_{\imath} j_{\imath})+\frac{1}{16e^{2}}\mathrm{Sc}([j_{\imath},j_{\jmath}][j_{\imath},j_{\jmath}])]$. The second term is a commutator because the current is flat on $\mathbb{H}^{1}$, and the "at most quadratic in time" condition selects it among the four-derivative invariants. One term alone is solitonless by Derrick's identity and the second is exactly what cancels the obstruction; stability at the level of the action is the bound $E\ge6\pi^{2}(f/e)\lvert N\rvert$.
- *The Lagrangian and the Axion* — kinetic term, periodic potential, and $aF\tilde F/f_a$ as a total derivative; the variation is $\Box_\Phi a+V'(a)=g_s^{2}F\tilde F/(32\pi^{2}f_a)$. Periodicity is consistent with the anomaly because the topological charge is an integer, so a shift changes the action by $2\pi\mathbb{Z}$; the potential must therefore be a cosine and not a parabola; $m_a=\Lambda^{2}/f_a$ and the coupling $1/f_a$ are tied, which is why a light axion is weakly coupled.

**The pairing, which here is the scalar part and not the trace.** The two chiral actions pair with the real scalar part, and the pairing is forced rather than chosen: $j_{\imath}$ is anti-Hermitian, so $\mathrm{Sc}(\bar j_{\imath} j_{\imath})=-\mathrm{Sc}(j_{\imath}^{\dagger}j_{\imath})$ is the negative of a Hermitian norm, real with no condition imposed, and the same argument carries the Skyrme commutator because the commutator of two anti-Hermitian elements is anti-Hermitian. The axion's field is real and the pseudoscalar character is a statement about parity, so the integrand is a scalar and the action a real functional. The non-abelian trace is the exception in this family, not the rule.

**What none of the three buys.** A coefficient, and this is where each article puts its boundary. $f_\pi$, $e$, $f_a$, $\Lambda^{4}$ and $\bar\theta$ are imported. Stability comes from the topology and the scaling, not from the reality of the action. Nothing is quantised: the soliton's spin and statistics need the collective coordinates, and the actions make that possible without performing it.

**What the absence still says.** For colour there is no such article, and the reason is the dimension ceiling stated in *Why the Biquaternion Algebra Reaches SU(2) but Not SU(3)*. The transcribed block of this part — the octet, the running, the condensate — is unaffected, because it imports its numbers and its fields; nothing in the sixty articles of the Lagrangian family bears on colour. The family's spin ladder stops at $\tfrac32$ for a different reason — a missing contraction — and the two boundaries are independent.

**Source.** `articles_physics/the-lagrangian-and-the-nonlinear-sigma-model.md`, `articles_physics/the-lagrangian-and-the-skyrme-model.md`, `articles_physics/the-lagrangian-and-the-axion.md`.

## Summary

**What the part refuses.** Colour inside the algebra; confinement; a derivation of $\theta_{\mathrm{vac}}$; the baryon-number–colour connection. Each refusal is a proved boundary.

**Five formulas to keep.**

$$
\dim_\mathbb{R}\mathrm{SU}(2)=3,\ \dim_\mathbb{R}\mathrm{U}(2)=4,\ \dim_\mathbb{R}\mathrm{SU}(3)=8;\qquad
Ϙ=\frac{1}{8\pi^2}\int\mathrm{Tr}(F\wedge F)\in\mathbb{Z};\qquad
S\ge\frac{8\pi^2}{g^2}|Ϙ|;
$$

$$
m_\pi^2f_\pi^2=-(m_u+m_d)\langle\bar qq\rangle;\qquad
m=m_0+\alpha+\beta Y+\gamma\Bigl(I(I+1)-\tfrac14Y^2\Bigr);\qquad
m_a=\frac{\Lambda^2}{f_a}.
$$

**Five results to keep.** The ceiling is a theorem with two independent proofs, dimension and module parity, and it is not lifted by any change of basis. The abelian topological density is a framework invariant; the non-abelian one needs a second algebra slot the norm does not have. The chiral field, the pion, the Skyrme soliton, the condensate and the axion all run on objects the algebra already has. The $\mathrm{SU}(3)$ multiplet bookkeeping is standard and compatible with the algebra's $\mathrm{SU}(2)$ as its isospin subgroup, and that compatibility is not colour. Every QCD number in the part is imported, and the part says so on every page.

**What the actions settle, and what they do not.** Three actions exist without a colour label — the sigma model, Skyrme, the axion — and each states its pairing and its imported coefficient. Their existence is not a retreat on the ceiling: none of the three carries a colour index, and none is an action of QCD.

**The five open items.** A colour representation for the quark; a string tension or a mass gap; the value of $\theta_{\mathrm{vac}}$; the coefficient of the Skyrme term; the dynamics that forms the condensate.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_\Phi$ | material sector, $\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$ |
| $Ϙ$ | topological charge, $\tfrac{1}{8\pi^2}\int\mathrm{Tr}(F\wedge F)$ |
| $I_1,I_2$ | the two field-strength invariants, $I_2=\vec E\cdot\vec B$ |
| $\tilde U$ | group-valued chiral field |
| $f_\pi$, $B_0$ | pion decay constant, GMOR constant |
| $B_{\imath}$ | Skyrme topological (baryon-number) current |
| $C_A$, $C_F$, $T_R$ | $\mathrm{SU}(3)$ Casimir and index, $3$, $\tfrac43$, $\tfrac12$ |
| $b_0$ | one-loop beta coefficient, $11-\tfrac23N_f$ |
| $\Lambda$ | QCD scale |
| $f_a$ | axion decay constant |

## Further Reading

Core: `why-the-biquaternion-algebra-reaches-su-2-but-not-su-3`, `quantum-chromodynamics-as-the-residual-of-su4`, `instantons-and-solitons-in-biquaternionic-form`, `the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form`. Actions: `the-lagrangian-and-the-nonlinear-sigma-model`, `the-lagrangian-and-the-skyrme-model`, `the-lagrangian-and-the-axion`. Traps: `su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form` (bookkeeping is not colour), `the-gluon-an-octet-outside-the-biquaternion-algebra` (the $\mathrm{U}(4)$ embedding is not a derivation), `instantons-and-solitons-in-biquaternionic-form` (the non-invariance of the norm under local transformations). For the outer boundary of the whole category: `internal-summary-physics-of-the-vacuum-restructuring`.
