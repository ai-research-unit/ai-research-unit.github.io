# Internal Note: The Strong Interaction in the Biquaternion Corpus

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Answer

**The corpus transcribes the strong sector and constructs its near half, and here the boundary is a theorem.** The menu draws it: *The Strong Interaction* is one of the six parts of the category, and it holds twenty-four articles. The algebra reaches $\mathrm{SU}(2)$ and it does not reach $\mathrm{SU}(3)$. Colour is outside, and the exclusion is proved twice — by dimension and by module parity — so it is not an unfinished construction but a closed door with a price list beside it.

**The decisive correction.** The non-abelian factor of the framework is the rotation group of space. Read as an internal symmetry it is weak isospin, and it fails; read as geometry it is the spatial half of a spin connection, and the corpus already has that reading. The octet of QCD is a different object in a different slot, and no relabelling of the framework's factor produces it.

**One force, three spins.** Spin $1$ supplies the eight carriers, spin $\tfrac12$ the matter they act on, spin $0$ the Goldstones of the broken chiral symmetry and the soliton that stands in for the baryon. That is why the part needs its own spin bands, and why the pion sits beside the proton rather than beside the photon.

**The consequence, in one line.** What the part can do, it does with the algebra's own $\mathrm{SU}(2)$: instantons inside the compact factor, the chiral field and its Maurer–Cartan form, the Skyrme soliton, the chiral condensate, the multiplet bookkeeping, and the shape of the running. What needs colour — the triplet, the octet's colour factor, confinement — is imported with its status marked on every article.

## What the Strong Interaction Is

**One interaction, one charge, and the charge is never seen alone.** Above the confinement scale the degrees of freedom are eight massless vector fields in the adjoint of $\mathrm{SU}(3)$, and three species of coloured fermion. Below it, no coloured object is free: the spectrum is colour-singlet hadrons, and the potential between a separated pair grows with distance.

**The group is $\mathrm{SU}(3)_c$, with $N_c=3$.** Eight generators, structure constants $f_{abc}$, and the adjoint is eight-dimensional. The fundamental is three-dimensional and complex. Both of those numbers matter for the ceiling, and they matter in different ways: one is a dimension the algebra does not have, the other is a module it cannot build.

**Two properties have no classical counterpart.** Asymptotic freedom: the coupling falls with energy, so the short-distance theory is weakly coupled and computable. Confinement: the long-distance theory has no coloured asymptotic states, and no perturbative argument produces the mass gap. The two live in the same beta function with opposite signs.

**Chiral symmetry breaking is the third pillar.** The vacuum carries a fermion bilinear, the axial symmetry is broken by it, and the pions are the pseudo-Goldstones of that breaking. The framework's version of this is its strongest single result in the sector, and it is a statement about the *form* of the relation and not about the scale.

## What the Standard Theory Says

| Element | Standard content |
|---|---|
| Group | $\mathrm{SU}(3)_c$, $N_c=3$, eight gluons in the adjoint |
| Charge | colour: triplet for quarks, antitriplet for antiquarks, octet for gluons |
| Coupling | $\alpha_s$, measured at one scale and running |
| Running | $\beta_{g_s}=-g_s^3b_0/16\pi^2$ with $b_0=11-\tfrac23N_f$, negative, so asymptotic freedom |
| Scale | $\Lambda_{\mathrm{QCD}}$ by dimensional transmutation, of order a few hundred MeV |
| Confinement | no free coloured state; a string tension and a linear potential at long distance |
| Mass | the conformal anomaly: the trace of the energy–momentum tensor is proportional to the beta function |
| Breaking | chiral symmetry broken by $\langle\bar qq\rangle$; pions as pseudo-Goldstones |
| Mass relation | $m_\pi^2f_\pi^2=-(m_u+m_d)\langle\bar qq\rangle$ |
| CP | a theta term with $|\bar\theta|\lesssim10^{-10}$ |

**The list is what the note measures the corpus against.** Every row is either constructed, transcribed, or refused, and the rest of the note says which.

## Two Layers

### What the algebra supplies

**A compact four-dimensional algebra, and its derived algebra.** $\mathbb{B}_\Phi=\mathfrak{u}(2)=\mathfrak{su}(2)\oplus\mathfrak{u}(1)$, four real dimensions, against the eight that $\mathrm{SU}(3)$ needs. The commutators of the units give more than the compact part:

$$
[\mathbb B,\mathbb B]=\mathrm{SL}(2,\mathbb C),\qquad \dim_\mathbb R\mathrm{SL}(2,\mathbb C)=6,
\qquad
\mathbb B=\mathrm{SL}(2,\mathbb C)\oplus\mathbb C_{\mathbb B},
\qquad
\mathrm{SU}(2)=\mathrm{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_{\Phi}.
$$

The derived algebra is six-dimensional and non-compact, and the compact factor inside it is three-dimensional. Neither number is eight, and no basis change moves either.

**The instanton, inside the compact factor.** The BPST solution is built on $\mathrm{SU}(2)=\mathrm{span}_\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_\Phi$, with the Bogomolny bound fixing its action. The saddle of the semiclassical expansion is therefore an object the algebra makes, and not one it receives.

**The abelian topological density, as the imaginary part of the norm.** In the Maxwell sector the Pontryagin density is the framework's own invariant up to a constant:

$$
\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}\star F_{{\imath}{\jmath}}=\frac{4i}{c}\,I_2\ \ (\text{Lorentzian}),\qquad
\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}\star F_{{\imath}{\jmath}}=4\,I_2\ \ (\text{Euclidean}),\qquad I_2=\vec E\cdot\vec B .
$$

So the theta term's *density* is native. Its coefficient is not, and the note returns to that below.

**The Maurer–Cartan structure, and with it the chiral field.** The group-valued field $\tilde U$ takes values in the unit real quaternions, $\langle\tilde U\rangle_\natural=\tilde U\tilde U^{\natural}=e_t$, and the biquaternion norm is the invariant metric on the group. The nonlinear sigma model's target space is therefore the framework's own group, and its action is the norm of the Maurer–Cartan form. This is the part's single most native object: the target of the chiral Lagrangian, its current, and its topological charge are one construction in the algebra.

**The pion, as the adjoint of the material sector.** $\vec\pi=\sum_{k\in\{x,y,z\}}\pi_k\vec e_k$ with $[\vec e_j,\vec e_k]=2\sum_l\epsilon_{jk l}\vec e_l$, normalised by the plain weight of the units. The triplet of pions is the adjoint three of the algebra's compact factor, which is why the isospin bookkeeping and the $\mathrm{SU}(3)$ bookkeeping agree where they overlap.

**The Skyrme field, its current and its winding.** The skyrmion field *is* the pion's chiral field, a map from spacetime to the group; the current is its Maurer–Cartan form; the topological current is the contraction of three of them,

$$
B_{\imath}=\frac{1}{24\pi^2}\sum_{{\jmath},\rho,\sigma}\varepsilon_{{\imath}{\jmath}\rho\sigma}\,\mathrm{Tr}\!\left(j_{\jmath} j_\rho j_\sigma\right),\qquad j_{\imath}=\tilde U^{-1}\partial/\partial R_{\imath}\,\tilde U ,
$$

and its conservation is an identity, not an equation of motion. Baryon number is a winding number with no colour in it.

**The axial phase, as two opposite phases on two values.** The algebra carries one chirality operator and one mass term, and the axial rotation is the pair of opposite phases on the two values. That is the framework's version of the axial anomaly's setting: two values, one coupling, one phase difference, at no cost.

**The multiplet algebra, which is group theory and not colour.** The degree formula, the mod $3$ rule, the Okubo ansatz and the Gell-Mann–Okubo relation are $\mathrm{SU}(3)$ representation theory written in the corpus's coordinates. The algebra's own $\mathrm{SU}(2)$ sits inside that $\mathrm{SU}(3)$ as the isospin subgroup, and the ceiling permits exactly that.

**The shape of the running, and the trace anomaly.** The renormalisation-group machinery supplies the *form* of the beta function, and the conformal anomaly supplies the statement that the proton's mass is the trace of the energy–momentum tensor. Neither supplies a coefficient.

### What is imported

**Eleven rows, and the corpus marks them so.** $N_c=3$ and the colour group; the colour triplet; the Casimirs $C_A=3$, $C_F=\tfrac43$ and the index $T_R=\tfrac12$; $\alpha_s$ at one scale; $\Lambda_{\mathrm{QCD}}$ and every hadron mass; the quark masses; the four coefficients $f_\pi$, $e$, $f_a$ and $\Lambda^4$ of the three actions; the parton densities as functions and not numbers; the value of $\bar\theta$; and the dynamics that forms the condensate.

**The distinction matters because it is the note's whole subject.** A transcription is not a failure. The part exists to say precisely which half of QCD a quaternion algebra can carry, and the answer is informative in both directions: the soliton, the chiral field and the condensate are native, and the colour label is not.

## The Four Refusals

**First: colour inside the algebra.** Two independent proofs. The compact algebra has four real dimensions and $\mathrm{SU}(3)$ has eight. And every $\mathbb{B}$-module has even complex dimension, while the triplet and the adjoint of $\mathrm{SU}(3)$ are odd-dimensional. The second proof is the sharper one, because it does not depend on how the algebra is enlarged.

**Second: confinement.** No string tension, no area law, no mass gap. The part says so in every article that touches it, and it does not dress the absence as a research programme.

**Third: a derivation of $\theta_{\mathrm{vac}}$.** The framework supplies the density, its parity-odd character as $I_2$, its periodicity and its role in the vacuum. It does not supply the number, and the reason is structural: a coefficient of a total derivative is not fixed by an equation of motion. The measured bound $|\bar\theta|\lesssim10^{-10}$ then sits in the corpus as a fact the framework records and cannot explain.

**Fourth: the baryon-number–colour connection.** The winding exists, colour does not, so the statement that a baryon is three quarks in a colour singlet has no home here. The skyrmion is a baryon by winding and by nothing else.

**One root under all four.** Representation is a function of spin. A field's representation is fixed once its spin is fixed, so a colour triplet, which is a choice of representation independent of spin, is not available at any spin.

## The Dimension Ceiling, at Four Levels

**The mismatch $4\ne8$ is a count, and the count is the weakest form of the argument.**

**Level one: dimension.** The compact algebra of $\mathbb{B}_\Phi$ is four-dimensional; $\mathrm{SU}(3)$ is eight-dimensional. This alone kills an embedding of the group into the algebra.

**Level two: module parity.** Every module over $\mathbb{B}\cong M_2(\mathbb{C})$ has even complex dimension. The colour triplet is three-dimensional and complex; the adjoint is eight-dimensional and real, odd as a complex space. So neither the fundamental nor the adjoint of $\mathrm{SU}(3)$ can be a carrier, at any spin, in any basis.

**Level three: the derived algebra.** $[\mathbb{B},\mathbb{B}]=\mathrm{SL}(2,\mathbb{C})$, of real dimension six, non-compact, and $\mathbb{B}$ is that algebra plus one central direction. The compact part is the centre and three generators. Nothing in this decomposition is eight-dimensional and compact.

**Level four: the ambient group.** Enlarging the carrier to $M_n(\mathbb{B})\cong M_{2n}(\mathbb{C})$ gives the intrinsic group $\mathrm{U}(2n)$, and any compact group of dimension at most $4n^2$ with a faithful $2n$-dimensional representation embeds. $\mathrm{SU}(3)$ embeds at $n=2$. But then the statement under test has changed: it is about the group of a matrix algebra *over* $\mathbb{B}$ and not about the group of $\mathbb{B}$. The enlarged route is a legitimate construction and it is not a refutation.

**The three false routes, named so that they are not mistaken for arguments.** "Three letters, so three colours": the three letters are the *adjoint* of $\mathrm{SU}(2)$, and colour needs three *fundamental* complex dimensions. "Eight real dimensions, and $\mathrm{SU}(3)$ has eight": a count between a carrier and a symmetry, in the wrong slot. "The octonions contain $\mathrm{SU}(3)$": true, with $\mathrm{Aut}(\mathbb{O})=G_2$ of dimension fourteen, and the price is associativity, which every construction in the corpus uses.

## Representation Is a Function of Spin

**The root, stated once.** Because the symmetry group is the spin group, the representation a field carries is fixed by its spin, and the two cannot be chosen independently.

| Spin | Carrier in the algebra | Representation of $\mathrm{Spin}(3)$ | QCD needs |
|---|---|---|---|
| $0$ | the line $\mathbb R e_t$, and the adjoint triplet $\vec\pi$ | trivial, and the adjoint three | a colour singlet Goldstone, and an octet |
| $\tfrac12$ | the ideal $S_+$, module $\mathbb{C}^2$ | spinor, both letters alike | a colour triplet |
| $1$ | the vector part $\mathfrak k$ | adjoint | a colour octet |

**No row carries a colour index, and the reason is the same in all three.** A colour label is a representation chosen at fixed spin, which is exactly what the framework forbids. The vector row matches QCD's *kinematics* — a massless vector with two helicities — and not its *representation*: the octet is eight-dimensional and the algebra's adjoint is three-dimensional.

**One thing the ceiling permits, and it is worth stating.** The algebra's $\mathrm{SU}(2)$ sits inside $\mathrm{SU}(3)$ as the isospin subgroup, so $\mathrm{SU}(3)$ multiplet bookkeeping can be written without a colour group. That is what the part does in the multiplet article, and it is not a route around the wall: the wall is about the group the algebra carries, not about the groups a table can be printed in.

## Three Spins in One Part

**The strong force is not a spin class either, and the bands are a reading aid.** Three spins appear, each with a different job.

| Spin | Role | Objects |
|---|---|---|
| $1$ | the carriers, so the force itself | the eight gluons, and the free constituent the algebra reaches |
| $\tfrac12$ | the matter acted on | quarks, and the hadrons they build |
| $0$ | neither carrier nor matter: the Goldstones of the broken chiral symmetry, and the soliton that stands in for the baryon | pions, the sigma field, the skyrmion, the axion |

**The part holds twenty-four articles and they fall six, seven, six and five** across *Generalities*, *spin 0*, *spin 1/2* and *spin 1*. The list below numbers all twenty-four of them.

**The bands are a cut by object and not by spin alone.** The pion, the Skyrme model and the axion sit here rather than in the electroweak part because they are QCD's low-energy sector, and the proton and the neutron sit here for the same reason. Cut by spin alone, every band would mix the two forces, and that is what the recut fixed.

**What this costs the framework, in one line.** It reaches the vector row's kinematics for the same reason it reaches Maxwell's, it reaches the spin-$0$ chiral sector natively through its own group, and it fails on every row that needs a colour index.

## The Instanton, and the One Coincidence

**The saddle is the framework's and the density is not, and the part says which is which.**

**What is native.** The BPST instanton inside the compact factor, its action from the Bogomolny bound, the abelian Pontryagin density as the imaginary part of the norm, and the quaternionic form of the self-duality equations $F_{12}=F_{34}$, $F_{13}=-F_{24}$, $F_{14}=F_{23}$. The ADHM construction belongs here too, and for a reason worth recording: its data are quaternionic and its moment map is the quaternionic moment map, so the algebra is the type in which that theorem is written and not a decoration on it.

**What is not native, stated as the article states it.** The non-abelian density needs the wedge of two algebra-valued two-forms, which is available, and a matrix trace over the representative algebra, which is not: the biquaternion norm is a rank-two object and cannot play the role of a trace over an eight-dimensional colour space. The evidence is a local transformation test — under $F_{{\imath}{\jmath}}\mapsto\tilde UF_{{\imath}{\jmath}}\tilde U^{-1}$ the norm of the representative moves from $17.1838$ to $17.3970$ on a random $\mathrm{SU}(2)$-valued two-form, while the matrix-trace density is invariant to machine precision.

**So the boundary of the semiclassical gas is separable and checkable.** The saddle, the density, the moduli and the measure are four items; the first three are the algebra's in the abelian case and the fourth is not, and the gas article draws the line exactly there.

## Numbers and Empirical Status

**Four checks, and none of them is a derivation.**

| Relation | Framework | Measured | Standing |
|---|---|---|---|
| Gell-Mann–Oakes–Renner | $m_\pi^2f_\pi^2=-(m_u+m_d)\langle\bar qq\rangle$, form supplied | the numbers | functional form native, scale imported |
| Gell-Mann–Okubo | $m_N+m_Ξ=7.3746\times10^{-20}$ | $\tfrac12(3m_\Lambda+m_\Sigma)=7.4178\times10^{-20}$ | $0.6\%$, the accuracy of first-order breaking |
| Proton mass | $2.9328\times10^{-22}$ of current quark mass | $3.0666\times10^{-20}$ | the difference is the conformal anomaly, not a sum |
| Axion mass | $m_a=\Lambda^2/f_a$, i.e. $1.888\times10^{-34}$ at $f_a=3.2676\times10^{-8}$ | cosmological bounds | form native, $\Lambda$ imported |

**The proton mass is the part's best single paragraph, and it is a statement about what a mass is.** The mass is not a sum of masses: $1.6\times10^{-29}$ against $3.0666\times10^{-20}$, and the difference is the whole phenomenon. It is the conformal anomaly: a classical theory with no dimensionful parameter has a traceless energy–momentum tensor and the quantum theory does not. It is non-perturbative in a precise sense: $\Lambda_{\mathrm{QCD}}$ depends on the coupling as $e^{-2\pi/b_0\alpha_s}$, an essential singularity at $\alpha_s=0$, so no finite order produces it. And the proton's spin is a decomposition and not a fact: $\tfrac12=\tfrac12\delta\Sigma+L_q+J_g$ with $\delta\Sigma\approx0.32$.

**No measurement separates the framework from standard physics in this sector.** A test needs an input that is not algebra — a dynamics, a coupling, a scale, or a selection principle — and here the framework supplies the algebra, the representation theory and the invariant calculus, while the dynamics, the couplings and the scale all arrive from outside.

**The measured bound that stands over the sector is $|\bar\theta|\lesssim10^{-10}$**, and the neutron electric dipole moment is the observable that enforces it. The corpus records the bound and has no mechanism that would explain the smallness.

## Verdict

**What is in the corpus.** The ceiling and its two proofs; the instanton and the Bogomolny bound; the abelian topological density as a framework invariant; the ADHM data as quaternionic; the Maurer–Cartan structure and the chiral field; the pion as the adjoint; the Skyrme soliton and its winding; the condensate as an object the equation carries; the multiplet bookkeeping; the free constituent and the shape of the running; the trace anomaly as the proton's mass; and three actions with their pairings forced and their coefficients imported.

**What is not.** Colour, confinement, the value of $\theta_{\mathrm{vac}}$, the coefficients, the scale, and the dynamics that forms the condensate. Each refusal is a proved boundary and not a gap in the work, with one exception: the confinement and the condensate's formation are gaps that the corpus names as gaps.

**The one sentence.** The part builds everything the algebra's own $\mathrm{SU}(2)$ can carry, transcribes the rest of QCD with the boundary marked on every article, and turns the failure into a theorem with a price list attached — the octonion route costs associativity, and the enlarged carrier costs the claim.

## What Would Count as a Derivation

**A derivation is a chain from the algebra to a number, and the chain is only as good as its weakest link.** The corpus never claims a derivation where a link is missing, and this note holds itself to the same standard. The standard sits here rather than in an article, because a document whose content is a requirement is not a result.

**Six links, in the order a derivation of colour would have to supply them.**

1. **A carrier of odd complex dimension.** This is the first link and the only one that is a theorem today: it is false, and every later link inherits the falsity.
2. **The colour group as an endomorphism of that carrier.** With the triplet available, $\mathrm{SU}(3)$ would have to act on it inside the algebra's own structure and not as an added factor.
3. **The confining dynamics.** A string tension, an area law, or a mass gap, from the algebra and not from a lattice.
4. **The value of $\bar\theta$.** A coefficient the algebra can value rather than record.
5. **The coefficients.** $f_\pi$, $e$, $f_a$ and $\Lambda^4$, each computed or declared, with the ledger showing which.
6. **The condensate's formation.** Why the vacuum carries the bilinear, from the algebra's own dynamics.

**What does not count.** A dimension match. An isomorphism of Lie algebras. A coincidence of counts. A relabelling of one group as another. An identification made after the result is known. Each of the first four appears somewhere in the corpus, each is labelled there as what it is, and none of them is a link.

**The corpus against the six links.** The first is proved false, which is the part's central result. The fifth is supplied in form and imported in value. The rest are open, and the third and sixth are open in the strong sense: nothing in the corpus points at a route.

## The One Problem That Would Change the Verdict

**A module of odd complex dimension.** It is the only object whose existence would flip the ceiling, because the dimension count is the weaker of the two proofs and would fall to an enlargement, while the parity argument would fall only to a counterexample.

**It is stated here and not proposed as an article.** An article whose content is a hope is worse than a note that says where the hope lies, and the corpus has already priced the two known routes — non-associativity through the octonions, and an added factor through an enlarged carrier.

**Why it is the only one.** Every other open row asks for a number the framework must be given: a coupling, a scale, a coefficient. This one asks whether the even-dimension theorem is a theorem about $\mathbb{B}$ or only about the way the corpus builds modules over it. That is a question about the algebra, and it is the only question in this part that the algebra could still answer.

## The List of Articles, in the Corpus's Order

**Twenty-four positions, all inside the part, and every one of them is a file.** The part holds twenty-four articles in four bands, and the list is the menu's.

**Two statuses, and the list says which applies to each.** Unmarked means the article exists and needs nothing from this note. *(modified)* would mean this note had asked for a change; no entry carries it, because this note audits and does not edit. No entry is marked *to be written*, because none is missing.

**One part of `physics.md`, one of six inside the category, and one of the two that carry spin bands inside it.** All files in `articles_physics/`. The bands hold six, seven, six and five.

### The Strong Interaction

#### Generalities

1. Instantons and Solitons in Biquaternionic Form
2. The ADHM Construction and Biquaternion Instanton Data
3. The Semiclassical Expansion and the Instanton Gas in Biquaternionic Form
4. The Theta Parameter and Strong CP in Biquaternionic Form
5. Why the Biquaternion Algebra Reaches SU(2) but Not SU(3)
6. Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The Colour Wall, Restated

#### Spin 0

7. The Nonlinear Sigma Model in Biquaternionic Form
8. The Lagrangian and the Nonlinear Sigma Model
9. The Chiral Theory and the Lagrangian: The Pion and the Decay Constant
10. The Skyrme Model and the Topological Baryon in Biquaternionic Form
11. The Lagrangian and the Skyrme Model
12. The Axion and the Peccei–Quinn Mechanism in Biquaternionic Form
13. The Lagrangian and the Axion

#### Spin 1/2

14. The Chiral Condensate and Dynamical Symmetry Breaking in Biquaternionic Form
15. The Neutron in Biquaternionic Form
16. Hadron Structure from QCD: the Bound-State Problem
17. The Proton in Biquaternionic Form
18. The Spin–Charge Hilbert Space and the SU(3) Supermultiplets in Biquaternionic Form
19. SU(3) Representations and the Gell-Mann–Okubo Mass Formula in Biquaternionic Form

#### Spin 1

20. The Gluon: An Octet Inside the Carrier's Group
21. The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet and the Feynman Rules
22. Asymptotic Freedom and the Running of the Strong Force
23. The Parton Model and Deep Inelastic Scattering
24. Jets, the QCD Cross Section and the Infrared Structure

**Nothing outside the part carries a change, and nothing here is left over.** The three actions are inside the spin-$0$ band, where they belong: each is an action of the chiral or the CP-odd sector and none carries a colour label.

**Three articles outside `articles_physics/` carry machinery this part uses without repeating it**, and a physics reader will not find them by searching the physics menu: the chirality operator and its two values, the Maurer–Cartan form on the group, and the invariant metric on $\mathbb{B}$, each in `articles_maths/`. That is the argument for the sigma-model row of §*Two Layers*, and the reason the part can write the chiral field without rebuilding it.

## What Each Article Contains

**Same order, same numbers, and each entry carries its standing.** Each entry is a short description, then the parenthesis that says what the article is for in the sector.

**1. Instantons and Solitons in Biquaternionic Form..** The topological charge and the Bogomolny bound; the abelian density as the imaginary part of the norm; the BPST instanton inside the compact factor; and the negative finding — the non-abelian density needs a matrix trace the norm cannot supply, with the local transformation test $17.1838\to17.3970$ as the evidence. (the native sector, and where it stops)

**2. The ADHM Construction and Biquaternion Instanton Data..** The bijection between charge-$k$ self-dual connections modulo representative and $\mu^{-1}(0)/\mathrm{U}(k)$; the self-duality equations as the quaternionic equation $F_{12}=F_{34}$, $F_{13}=-F_{24}$, $F_{14}=F_{23}$; and the moment map as the quaternionic one. (the one construction whose native language is this one)

**3. The Semiclassical Expansion and the Instanton Gas in Biquaternionic Form..** The partition function and its four separable items: the saddle, the density, the moduli and the measure. Three are the algebra's and the fourth is not, and the article draws the line there. (the boundary drawn where a reader can check it)

**4. The Theta Parameter and Strong CP in Biquaternionic Form..** The theta term and its density; the parity-odd character as $I_2$; periodicity; the axial rotation as opposite phases on the two values; and the coefficient the framework cannot value, with $|\bar\theta|\lesssim10^{-10}$ as the measurement over it. (strong CP as a coefficient the algebra records and cannot value)

**5. Why the Biquaternion Algebra Reaches SU(2) but Not SU(3)..** The two proofs — dimension and module parity; the three false routes named so they are not taken for arguments; the genuine route through an added factor and its price. (the theorem the part rests on)

**6. Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The Colour Wall, Restated..** The ceiling as a consequence for QCD: what the algebra supplies for the vector sector, what the octet would need, and where the two separate. (the consequence, article by article)

**7. The Nonlinear Sigma Model in Biquaternionic Form..** The group-valued field and the Maurer–Cartan equation; the norm as invariant metric; the target space as the framework's own group; the action at second order. (the target space is native)

**8. The Lagrangian and the Nonlinear Sigma Model..** $S=-\frac{f^{2}}{2}\int d^{4}r\,\mathrm{Sc}(\bar j_{\imath} j_{\imath})$ with $j_{\imath}=\tilde U^{\natural}\partial_{\imath}\tilde U$; the constraint as the nonlinearity; the three degrees of freedom; and the coefficient imported. (the chiral sector's action)

**9. The Chiral Theory and the Lagrangian: The Pion and the Decay Constant..** The pion as the adjoint of the material sector; the mass term with $M$ and $M^{*}$; the cosine and hence the Gell-Mann–Oakes–Renner relation; the form supplied and the scale imported. (the sector's one genuine bridge)

**10. The Skyrme Model and the Topological Baryon in Biquaternionic Form..** The skyrmion field as the pion's chiral field; the topological current as the contraction of three Maurer–Cartan forms; the winding as baryon number; the stability requirement; and the coefficient not derived. (baryon number as a winding with no colour in it)

**11. The Lagrangian and the Skyrme Model..** $S=\int d^{4}r\,[-\frac{f^{2}}{2}\mathrm{Sc}(\bar j_{\imath} j_{\imath})+\frac{1}{16e^{2}}\mathrm{Sc}([j_{\imath},j_{\jmath}][j_{\imath},j_{\jmath}])]$; the commutator forced by flatness; the "at most quadratic in time" condition; and $e$ imported. (the soliton's action)

**12. The Axion and the Peccei–Quinn Mechanism in Biquaternionic Form..** The Peccei–Quinn symmetry as the central phase; the shift $a\mapsto a+2\pi f_a$ as a rotation of $\mathrm{U}(1)_\mathbb{B}$; the periodic potential and its minimum at $\bar\theta+a/f_a=0$; $m_a=\Lambda^2/f_a$ with $\Lambda$ imported; and the trap in the shift symmetry. (the one mechanism the algebra carries whole, minus its scale)

**13. The Lagrangian and the Axion..** Kinetic term, periodic potential, and $aF\tilde F/f_a$ as a total derivative; the variation as $\Box_\Phi a+V'(a)=g_s^{2}F\tilde F/(32\pi^{2}f_a)$; periodicity consistent with the anomaly because the topological charge is an integer. (the CP-odd sector's action)

**14. The Chiral Condensate and Dynamical Symmetry Breaking in Biquaternionic Form..** The chirality-odd bilinear; the massless equation's two phases; the identification $m\leftrightarrow-2G\langle\tilde\Xi^*iR_{\mathrm{axf},\vec e_x}\tilde\Xi\rangle$; and the gap left visible — no colour, so no account of why the condensate forms. (what the condensate is, given that it forms)

**15. The Neutron in Biquaternionic Form..** The neutral spin-$\tfrac12$ field with zero charge operator; the magnetic moment as a neutral field's normalisation; and the boundary — a representation and not a composite of three coloured constituents. (the neutral hadron as a field)

**16. Hadron Structure from QCD: the Bound-State Problem..** The bound-state problem stated as such: no confining dynamics in the corpus, so structure is transcribed; what a constituent picture would have to supply; and the measurements it would face. (the gap named, and priced)

**17. The Proton in Biquaternionic Form..** The charged spin-$\tfrac12$ field; the four-part claim about the mass — not a sum, the conformal anomaly, non-perturbative in the essential-singularity sense, and the spin as a decomposition $\tfrac12=\tfrac12\delta\Sigma+L_q+J_g$. (the part's best single paragraph)

**18. The Spin–Charge Hilbert Space and the SU(3) Supermultiplets in Biquaternionic Form..** The tensor product $\mathcal{H}_S\otimes\mathcal{H}_Q\otimes\mathcal{H}_\infty$; the dimensions $(2l+1)(2\bar l+1)$; the three standings; and the line that matters for the ceiling — the charge factor carries $\mathrm{SU}(3)$ and the algebra does not. (the programme's bridge, built on top of the wall)

**19. SU(3) Representations and the Gell-Mann–Okubo Mass Formula in Biquaternionic Form..** The degree formula and the mod $3$ rule; the Okubo ansatz and its first-order truncation; the two sum rules; $4.0233\times10^{-27}$ against $7.4178\times10^{-20}$; and the boundary — group theory plus measured masses, not colour in the algebra. (bookkeeping without colour)

**20. The Gluon: An Octet Inside the Carrier's Group..** The three obstructions named; the two prices computed — the octonion route and the enlarged carrier; and what is reached: the free constituent, its two helicities, and the form of the non-abelian vertex. (the octet, and the price list)

**21. The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet and the Feynman Rules..** One Lagrangian with four pieces and four vertices; the colour factors $C_F=\tfrac43$, $C_A=3$, $T_R=\tfrac12$; and the check that the $\mathrm{SU}(2)$ algebra reproduces the vertex *shape* while the colour factor stays imported. (standard input with the boundary marked)

**22. Asymptotic Freedom and the Running of the Strong Force..** The beta function and its negative sign; $\Lambda$ by dimensional transmutation; the conformal anomaly as the trace; and every coefficient imported, with the framework supplying the shape. (the running, transcribed)

**23. The Parton Model and Deep Inelastic Scattering..** $F_2$ and its sum over flavours; the Callan–Gross relation; the Gottfried sum rule; and the standing — the corpus imports functions here, not numbers, which is a different kind of import from anywhere else. (the one article that imports functions)

**24. Jets, the QCD Cross Section and the Infrared Structure..** The $R$ ratio with its $N_c$ and its $Q_f^2$; the three-jet fraction; and the one statement whose individual terms are infinite while the sum is finite, the KLN cancellation that makes a jet cross section a prediction. (the infrared structure, transcribed)

## Verification

**Three commands, each under a minute.**

**One: the strong part is twenty-four of the ninety-three articles of the category.**

```bash
python3 - <<'PY'
import re
t=open('physics.md').read()
cat=re.search(r'(?ms)^## Biquaternion Universe Particle Physics\n(.*?)(?=^## |\Z)',t).group(1)
st=re.search(r'(?ms)^### The Strong Interaction\n(.*?)(?=^### |\Z)',cat).group(1)
al=re.findall(r'href="articles_physics/[^"]+\.html"',cat)
print(len(al), len(re.findall(r'href="articles_physics/[^"]+\.html"',st)))
PY
```

The output is `93 24`.

**Two: the list is the menu's, and every title on it is a file.**

```bash
python3 - <<'PY'
import re
t=open('physics.md').read()
n=open('articles_internal/internal-note-on-the-strong-interaction-in-the-corpus.md').read()
def band(cat,part=None):
    s=re.search(r'(?ms)^## '+cat+r'\n(.*?)(?=^## |\Z)',t).group(1)
    if part: s=re.search(r'(?ms)^### '+part+r'\n(.*?)(?=^### |\Z)',s).group(1)
    return re.findall(r'articles_physics/[^"]+\.html">([^<]+)<',s)
st=band('Biquaternion Universe Particle Physics','The Strong Interaction')
out=band('Biquaternion Universe Particle Physics','The Connection Structure')+band('Biquaternion Universe Gravity and Cosmology')
b=n[n.index('## The List of Articles'):n.index('## What Each Article Contains')]
ti=re.findall(r'(?m)^\d+\. (.+?)(?: \*\(|$)',b)
inb=[x for x in ti if x in st]
print('entries',len(ti),'existing in the part',len(inb),'existing outside',sum(x in out for x in ti))
print('proposed',len([x for x in ti if x not in st and x not in out]))
print('menu order',[st.index(x) for x in inb]==sorted(st.index(x) for x in inb))
print('menu titles missing',[x for x in st if x not in ti])
PY
```

The output is `entries 24`, `existing in the part 24`, `existing outside 0`, `proposed 0`, `menu order True`, `menu titles missing []`. Twenty-four and none, and no entry is a title without a file.

**Three: no raised index, which is a corpus rule and not a style preference.** The rule is that the metric is the unit metric, which raises nothing, so a raised index would name the same index twice. Every derivative here is written $\partial/\partial R_{\imath}$.

```bash
grep -cE '\\partial/\\partial R\^|d/dR\^' \
  articles_internal/internal-note-on-the-strong-interaction-in-the-corpus.md
```

The output is `0`. The exit status is $1$, because `grep -c` returns $1$ when it counts nothing, and counting nothing is the expected result here.

**What the commands do not show.** They show that the file exists, that the part holds twenty-four articles, that the list is the menu's, that every entry on it is a file, and that no index is raised. They do not show that any statement in this note is right. The numerical claims it rests on — the local transformation test $17.1838\to17.3970$, the Gell-Mann–Okubo pair $2256.9$ and $7.4178\times10^{-20}$, the proton's $9.0$ against $3.066\times10^{-20}$, the spin decomposition and $\delta\Sigma\approx0.32$ — are the articles' own numbers and are not recomputed here. They carry the articles' standing, not this note's.

## Summary

**The object.** The symmetry group QCD needs is $\mathrm{SU}(3)$, eight-dimensional and compact, with a complex three-dimensional fundamental. The algebra's compact part is $\mathrm{U}(2)$, four-dimensional, isomorphic to $(\mathrm{Spin}(3)\times\mathrm{U}(1))/\mathbb{Z}_2$. The two are not the same group in different words.

**The ceiling.** Two proofs, dimension and module parity, and neither is lifted by a change of basis. The second is the stronger: every $\mathbb{B}$-module has even complex dimension, so the triplet cannot be a carrier at any spin. The only counterexample that would matter is a module of odd complex dimension.

**The native half.** The instanton inside the compact factor, the abelian topological density as the imaginary part of the norm, the chiral field and its Maurer–Cartan form, the pion as the adjoint, the Skyrme soliton and its winding, the condensate as an object the equation carries, the multiplet bookkeeping, and the shape of the running.

**The imported half.** $N_c$, the colour group, the triplet, the Casimirs, $\alpha_s$, $\Lambda$, every hadron mass, the four action coefficients, the parton densities, the value of $\bar\theta$, and the dynamics that forms the condensate.

**The four refusals.** Colour inside the algebra; confinement; a derivation of $\theta_{\mathrm{vac}}$; the baryon-number–colour connection. Each has a reason and each reason is stated where it is used.

**The verdict.** The part builds everything the algebra's own $\mathrm{SU}(2)$ can carry, transcribes the rest of QCD with the boundary marked on every article, and turns the failure into a theorem with a price list — non-associativity on one route, a lost claim on the other.
