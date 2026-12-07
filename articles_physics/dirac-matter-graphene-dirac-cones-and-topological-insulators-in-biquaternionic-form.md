# __Dirac Matter: Graphene, Dirac Cones and Topological Insulators in Biquaternionic Form__

----> <a href="../articles_physics_simplified/dirac-matter-graphene-dirac-cones-and-topological-insulators-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**Dirac matter** is the name for the solids whose low-energy electronic excitations obey, not the Schrödinger equation, but an equation of Dirac type. The prototype is monolayer graphene, where the honeycomb lattice leaves electrons near the Fermi level massless and linearly dispersing, forming the **Dirac cones** of the Brillouin zone. The same structure appears in the surface states of three-dimensional **topological insulators**, where the bulk is gapped and insulating and the boundary carries a gapless Dirac cone protected by time-reversal symmetry. In both cases a two-component spinor, a $\boldsymbol{\sigma}\cdot\vec p$ kinetic term and a mass term that opens a gap organise the physics; these are exactly the three objects the biquaternion framework names as its own.

This article asks what the framework contributes to Dirac matter and, just as importantly, what it does not. The framework **transcribes** the low-energy equations faithfully, and it locates the gap-opening term as the parent's chirality-mixing mass. It does **not** derive the honeycomb lattice, the Fermi velocity, or the topological invariant: those are material and many-body data. The one genuinely algebraic point offered here is a **counting** observation — the biquaternion field carries eight real components, the same count as the sublattice and valley isospins of graphene together — and a corresponding **caution**: the framework has two minimal left ideals, and they are two copies of one module, so the index between them is a copy index and not a chirality; the identification of those ideals with graphene's valley isospin is therefore a choice and not a consequence. The distinction between the framework's chirality and graphene's pseudospin is the sharpest thing this article has to say.

The article is organised as follows. The next section explains why lattice electrons look relativistic and derives the Dirac cone. The third separates graphene's two isospins from the framework's two ideals and states the counting comparison. The fourth identifies the gap with the framework's mass. The fifth treats topological insulators, their edge states, the $\mathbb Z_2$ invariant and the surface Dirac cone, and cross-links the framework's Kramers article for the time-reversal structure. The sixth recalls Klein tunnelling in graphene $p$–$n$ junctions. The seventh separates transcription from framework-level content. The closing sections are the open questions, the summary, the notation table and the literature.

The conventions are those of the companion articles: $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with units $e_t=1,\vec e_x,\vec e_y,\vec e_z$, central $i$, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ the Hermitian and anti-Hermitian sectors, the biquaternion Dirac equation the linear chiral pair, and the mass shell $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -m^{2}$.

## Why Lattice Electrons Look Relativistic

### The honeycomb lattice and the two-site cell

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Graphene is a single layer of carbon atoms on a honeycomb lattice. The lattice is bipartite: it is a triangular Bravais lattice with a **two-atom basis**, so each unit cell carries two sites, conventionally labelled $A$ and $B$. The electronic states near the Fermi level are built from one $p_z$ orbital per site, and the tight-binding hopping $\gamma_0\approx 9.15\times10^{-29}$ between nearest neighbours gives two bands. A cell with two sites and two orbitals per cell necessarily gives a two-component Bloch spinor, and the two components are the amplitudes on the two sublattices. This two-valued label is the **sublattice pseudospin**; it is not the electron's spin.

### The low-energy effective equation

Expanding the tight-binding bands about a zone corner gives the effective Hamiltonian

$$
\boxed{\;H = v_F\,\boldsymbol{\sigma}\cdot\vec p,
\qquad
v_F \approx 3.34\times10^{-3} \approx \frac{1}{300}\;\;},
$$

acting on the two-component sublattice spinor. This is the massless Dirac equation in two spatial dimensions, with $v_F$ in place of the invariant speed. Its energies are

$$
\boxed{\;E(\vec p) = \pm v_F|\vec p|\;},
$$

linear in momentum and vanishing at $\vec p = 0$: the bands touch at the Dirac point and there is no gap. A finite **mass** term opens one,

$$
H = v_F\,\boldsymbol{\sigma}\cdot\vec p + \mathcal{G}_{\mathrm{gap}}\,\sigma_z ,
\qquad
E = \pm\sqrt{v_F^2p^2 + \mathcal{G}_{\mathrm{gap}}^2},
$$

which is the Dirac equation with rest mass $m = \mathcal{G}_{\mathrm{gap}}/v_F^2$.

### The Dirac cone

The two bands meeting linearly at a Dirac point form the upper and lower halves of a **cone**; the six zone corners give six cones, of which two, labelled $K_+$ and $K_-$, are inequivalent and the rest are related by symmetry. The linear dispersion is the experimental mark of Dirac matter: it produces the half-integer quantum Hall sequence

$$
\sigma_{xy} = \pm 4\left(N + \tfrac12\right)\,e^2,
$$

whose offset $\tfrac12$ is the Berry phase $\pi$ of a massless Dirac fermion winding about the Dirac point, and whose factor $4$ is the product of a spin degeneracy and a **valley degeneracy** $g_v = 2$ from the two inequivalent cones. The offset is a direct consequence of the two-component, linear, gapped-or-gapless structure that the framework names.

## Two Isospins and the Framework's Two Ideals

### The isospins

Graphene's low-energy spinor carries two internal two-valued labels that are easy to confuse and must be kept apart.

- **Sublattice pseudospin.** The two components of the $\boldsymbol{\sigma}$ in $H = v_F\boldsymbol{\sigma}\cdot\vec p$ are the amplitudes on sublattices $A$ and $B$. It is an orbital isospin; it exists because the cell has two sites. It is not the electron's spin, and rotations of it are not physical rotations of the electron.
- **Valley isospin.** The label $K_+$ versus $K_-$ distinguishes the two inequivalent cones. It is a momentum-space label, protected at low energy by the large momentum separation of the valleys.

The physical electron additionally carries its genuine spin, so the full low-energy count is $2_{\mathrm{sublattice}}\times 2_{\mathrm{valley}}\times 2_{\mathrm{spin}} = 8$ complex components.

### The framework's ideals

The biquaternion algebra is $\mathbb{B}\cong M_2(\mathbb{C})$, whose Peirce carriers are the two columns, the minimal left ideals here. Those two carriers are **isomorphic copies of one module**, so the index that separates them is a copy index and not a chirality, and no left multiplication tells them apart (*Operator Chirality on the Biquaternion Algebra*, §*What Operator Chirality Is Not*).

The pair the basis operator does separate is a different pair. On the carrier the fifth basis operator acts with eigenspaces $S$ and $S_{\mathrm{c}}$, and its two values are those eigenspaces; that is the framework's chirality read in the display, and it is a side of an operator — the left slot or the right slot — and not a subspace. The parent's Dirac field is a pair of Weyl spinors, one in $S$ and one in $S_{\mathrm{c}}$, and the mass is the term that relates them: in the two-sided dictionary it multiplies on the right by $\vec e_z$ and conjugates the coefficients, and the conjugation is what reverses the value. The Peirce carriers are not that pair, and identifying them with graphene's sublattices or with its valleys is the extra input of §*Counting versus identification*.

### Counting versus identification

The arithmetic invites a comparison. A biquaternion field has eight real components, the same count as sublattice$\times$valley for one spin species; but the biquaternion field is *also* meant to carry the electron's spin in the parent's dictionary. The counts therefore do **not** match component-by-component, and no natural map from the valley label to the algebra's second ideal exists in the corpus. The honest statement is:

> The framework can host a two-component pair inside one minimal ideal, and it can host the basis operator's two eigenspaces $S$ and $S_{\mathrm{c}}$ on the carrier. Its two Peirce ideals are copies of one module, so they supply a copy index and not a chirality. The identification of the algebra's two ideals with the two valleys, or with the two sublattices, is an **extra input** that the framework does not supply.

This is the article's central caution. A construction that simply renames "left and right" as "$K_+$ and $K_-$" is not a derivation from the framework; the valley structure is a property of the lattice, and the algebra is indifferent to which lattice sits on top of it.

## The Gap and the Framework's Mass

Where the framework *does* speak clearly is the gap. In the parent the mass term is the linear pair $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$, in which the gradient is off-diagonal in the two components and $\nu_m$ is the coefficient relating them; in the two-sided dictionary the same term multiplies on the right by $\vec e_z$ and conjugates the coefficients. In graphene the same role is played by any perturbation that **breaks the sublattice symmetry**: a staggered on-site energy $\mathcal{G}_{\mathrm{gap}}$ on the two sublattices inserts $\mathcal{G}_{\mathrm{gap}}\sigma_z$ into the effective Hamiltonian and opens a gap $2\mathcal{G}_{\mathrm{gap}}$. Read in the framework's terms, this is the appearance of the mass: a term that relates the two components of the pair and lifts the cone from a point to a hyperboloid. Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

Two further gap-opening mechanisms have the same algebraic shape. The **Haldane mass** breaks time-reversal symmetry and gives a gapped state with a quantised Hall conductance but no net magnetic flux. The **Kane–Mele mass** is a spin-dependent, time-reversal-symmetric version, obtained in the framework by giving the two spin species opposite mass terms. In every case the algebraic statement is the same: the mass is the chirality-mixing term, and to make a topological insulator rather than a trivial one, one must introduce *two* such masses with opposite signs — or one must start from a material whose band ordering is already inverted. The framework names the term and does not choose its sign; the material does that.

## Topological Insulators

### Bulk gap, edge states, bulk–boundary correspondence

A **topological insulator** is a material with a gap in the bulk and gapless states on its boundary. The existence of the boundary states is not an accident of the surface chemistry: it follows from the bulk band structure. If the occupied bands of the material are "twisted" relative to those of vacuum, then any interface between the material and vacuum must close the gap, because the two sides cannot be joined by a continuous deformation that keeps the gap open. This **bulk–boundary correspondence** forces the surface to conduct. Because the twisting is a global property of the bands, local, symmetry-preserving perturbations cannot remove the surface states: the states are **topologically protected**. This also makes topological insulators an example of a phase not classified by the Landau theory of symmetry breaking: the trivial and topological insulators have the same symmetries and differ by a global invariant.

### The invariant and time reversal

For the time-reversal-symmetric topological insulators the invariant takes values in $\mathbb Z_2$: a single bit, trivial or not. Time reversal is essential to the classification, and the reason is a sign. On a spin-$\tfrac12$ state the time-reversal operator is antiunitary and squares to

$$
\boxed{\;\mathcal T^2 = -1\;},
$$

which forces every $\mathcal T$-invariant Hamiltonian to have its spectrum even-degenerate — **Kramers degeneracy**. The two partners of a Kramers pair cannot be split by any time-reversal-symmetric perturbation. The biquaternion framework treats this structure in the companion article *Kramers Degeneracy and Antiunitary Symmetry in Biquaternionic Form*, which constructs the module-level time-reversal operator as a rotation composed with the conjugation, shows that the relevant rotation element is the one squaring to $-e_t$ (the rotor of the $2\pi$ rotation), obtains $\mathcal T^2=-e_t$ on the spinor module, and identifies the resulting two-complex-dimensional commutant with a **quaternionic** line. The $\mathbb Z_2$ nature of the topological classification and the quaternionic nature of the Kramers structure are two faces of one sign, and the framework supplies the sign as an element of $\mathbb B$. The material still supplies the bands.

### The helical edge and spin–momentum locking

In the two-dimensional case the boundary states are **helical**: a one-dimensional pair of counter-propagating modes whose spins are locked at right angles to their momenta, so that the spin points up for one direction of motion and down for the other. Because the two modes are a Kramers pair, backscattering them into each other requires a spin flip, which a time-reversal-symmetric perturbation cannot supply; conduction along the edge is therefore ballistic and robust. The two-dimensional phase was predicted for HgTe/CdTe quantum wells and observed there in 2007, and predicted independently for graphene with a Kane–Mele mass.

### Three-dimensional topological insulators

In three dimensions the surface carries a two-dimensional gapless **Dirac cone** traversing the bulk gap, with the spin locked to the momentum in the surface plane. The band structure is the same object as in graphene, but the cone lives on the boundary rather than throughout the sample, and the material's bulk is a genuine insulator. The canonical materials are the bismuth and antimony chalcogenides $\mathrm{Bi_2Se_3}$, $\mathrm{Bi_2Te_3}$ and $\mathrm{Sb_2Te_3}$. Both cases are, algebraically, the massless Dirac equation of the framework localised to a boundary.

## Klein Tunnelling in Graphene

Graphene's massless Dirac electrons show the Klein effect of the companion article. A **$p$–$n$ junction** — a region where the Fermi level is shifted from one side of the Dirac point to the other — is an electrostatic step for the Dirac cone, and the massless limit of the Klein calculation gives unit transmission for normal incidence regardless of the step height. The **physical interpretation** is that the electron crosses by briefly becoming a hole inside the barrier, so it never occupies a classically forbidden state; the framework's interpretation, from the companion article, is that the step shifts the mass shell and exchanges the two frequency branches. Normal-incidence transmission in graphene $p$–$n$ junctions is the clean experimental instance of the effect.

## A Step in the Mass Cannot Exchange the Roots

**The reasoning that locates the Klein paradox in graphene is usually stated as a property of the potential. It is really a statement about where each term sits, and it has a converse.** The electrostatic potential is *central* — a scalar multiple of the identity — so its only effect is to shift the mass shell, and a large enough shift carries the transmitted state past zero onto the other root. The mass, by contrast, is the *chirality-mixing* pair, off-diagonal in the two letters. **A central term can move a frequency; a term that mixes the letters cannot.** A step in the mass therefore moves no frequency at all, however large, and cannot exchange the roots: above the local mass the wave number turns imaginary and the wave is evanescent — total internal reflection, not pair production. **The potential is the only term with a diagonal action on the letters, so it is the only term that can produce a pair**, which is why the Klein literature varies the potential and never the mass. The graphene reading is the same statement: the gap is a mass, and a gap that varies in space bounds states rather than creating pairs.

## The Biquaternion Reading

### What the framework transcribes

The low-energy equations of Dirac matter are the framework's Dirac equation with the parameters of the material, and the transcription is exact:

- the two-component spinor is the framework's minimal ideal;
- the kinetic term $v_F\boldsymbol{\sigma}\cdot\vec p$ is the framework's massless Dirac operator, with the invariant speed replaced by $v_F$;
- the linear dispersion $E=\pm v_F|\vec p|$ is the framework's mass shell in the massless limit;
- the gap-opening perturbation is the framework's mass term, the coefficient relating the two components of the pair;
- the helical edge states are the framework's spinor structure with the Kramers sign of the companion article;
- Klein tunnelling is the framework's massless step problem.

### What the framework adds

Three things, none of them a derivation from first principles.

- **The location of the mass.** The framework says exactly which term opens the gap: the term that relates the two components of the pair, which on the carrier is the term that couples the chirality basis operator's two eigenspaces $S$ and $S_{\mathrm{c}}$. Sublattice-symmetry breaking in graphene is that term, and saying so is a genuine identification rather than a relabelling, because both are the unique such bilinear. Whether graphene's two sublattices correspond to the chirality basis operator's two eigenspaces or to the two Peirce copies is a further question, and the caution of this article applies to it.
- **The sign structure of protection.** The framework's Kramers article places $\mathcal T^2=-e_t$ in the algebra and identifies the commutant as a quaternionic line, which is the algebraic content of $\mathbb Z_2$ protection.
- **A counting caution.** The eight real components of the biquaternion field do not decompose into sublattice and valley the way graphene's spinor does; the framework's second Peirce ideal is a copy of $S$, not a valley label. This negative statement disciplines any attempt to derive valleytronics from the algebra.

### What the framework does not supply

It does not supply the honeycomb lattice, the hopping $\gamma_0$, the Fermi velocity $v_F$, the positions of the Dirac points, the valley degeneracy $g_v=2$, the Berry phase $\pi$, the $\mathbb Z_2$ value of any material, or the band inversion that produces it. All of these are material and many-body inputs. The framework is a language in which the effective equation can be written and the gap and protection terms named; it is not a theory of which crystals are topological insulators. The corpus's standing disclaimer applies without modification.

## The One-Particle Truncation and Its Error

**The claim.** A Klein step is treated by scattering one wavefunction and reading off a transmission coefficient. That is a truncation of the state space to one particle, and its error is **first order in the pair amplitude** — of order $e^{-\pi m^{2}/(2qE)}$, not of order $q$.

**The amplitude's structure.** The exact one-particle-to-vacuum amplitude is
$$
\mathcal{A}_{1\to0}=A_1+A_3+A_5+\cdots,
$$
where $A_{2k+1}$ carries $k$ pairs in addition to the original particle. The truncation keeps $A_1$ alone.

**The dropped terms' size.** $A_3\sim A_1\,e^{-\pi m^{2}/(2qE)}=A_1\,e^{-\pi E_c/(2E)}$. The factor $\tfrac12$ in the exponent is the key number: a pair created *in addition* to a particle costs half the vacuum's action, so the truncation's error is **larger** than the vacuum decay rate it is usually compared with.

**Why the error is not a power of $q$.** The exponential has no expansion in the coupling. An estimate that says "the correction is $\mathcal{O}(q^{2})$" is wrong by an exponential, and the error is a function of $E/E_c$ alone.

**Where the truncation is safe.** For $e^{-\pi E_c/(2E)}\ll1$, roughly $E\ll E_c/10$, the error is astronomically small and the one-particle numbers are correct for practical purposes. The step and well potentials of this family are weak by that standard, so their transmission coefficients are right at leading order, and the qualitative resolution — the "paradoxical" transmission is pair creation — is untouched.

**Where it fails.** Near $E=E_c$ the exponential is of order one, the dropped terms are as large as the kept one, and the truncated result is not an approximation to anything. The failure is not quantitative but categorical: what is dropped is the feedback of the created pairs on the potential, the multi-pair correlations, and the exact rate, and no reorganisation of the one-particle calculation recovers them.

**What this adds here.** The graphene step is the cleanest place to say it, because the "transmission" there is a real measured quantity: it is the truncation's $A_1$, exact at leading exponential order and silent about the pairs the step creates.

## A Step Emits, a Well Keeps: The Charged Vacuum

**The claim.** A step potential and a well potential create the same pair by the same central mass shift, and they differ in what happens next: the **step carries the charge to infinity as a current**, the **well keeps it in one level** and leaves the vacuum charged.

**The step.** The transmitted wave is a negative-frequency state on the far side, and the current it carries runs away from the step. The negative-frequency branch is the antiparticle's, so the current that leaves is a positron current, and the missing electron goes with it. Nothing accumulates: the step's output is a steady flux.

**The well.** When the level has crossed the threshold it is degenerate with the filled sea, so an electron may occupy it at no energy cost and the sea is left with a hole. The hole is a positron, emitted where the level sits; if the well is in otherwise empty space the positron propagates away, which is **spontaneous positron emission** — the process the overcritical Coulomb problem exhibits. What remains is the well with the crossed level occupied: one electron more than the neutral vacuum, so a field charge $-e$ per crossed level, and $-2e$ in three dimensions where the level carries both spin projections. The escaping positron carries $+e$ and the total is conserved.

**Why the distinction is structural and not a detail.** The step's answer is a *transport* statement and can be read off a transmission coefficient. The well's answer is a *spectral* statement: it needs the level's trajectory as the depth grows, the degeneracy at threshold, and the occupation of the level afterwards. A calculation that truncates to one particle cannot see the second, because the second is the filling of a level that the one-particle theory has already declared empty.

**What it changes.** The vacuum is not a passive background once a level has crossed: it carries a charge that a distant observer can measure, and the charge is an integer per level because the level either is or is not occupied. The "charged vacuum" is therefore the sharpest statement in this family, and the well is the only place it can be made.

## Open Questions

1. **The valley question.** Is there any framework-natural operation that pairs two Dirac points and so supplies valley isospin, or is valley isospin irreducibly lattice-level? The counting argument of this article says the algebra has one internal two-fold structure, already spoken for by chirality.

2. **The spin–valley coupling.** In real materials spin–orbit coupling and intervalley scattering entangle the isospins. Whether the framework's dictionary can accommodate a term coupling the minimal ideals to a lattice label is open.

3. **The Haldane and Kane–Mele masses.** These are gap terms that are not the naive staggered potential. Do they have distinguishable framework-level marks — different members of the mass family, or genuinely different terms?

4. **The Fermi velocity.** The framework's invariant speed is structural. Is $v_F\approx 1/300$ a quantity the framework can only accept, or does any of its structure constrain the ratio?

5. **The many-body question.** Topological protection is a statement about a filled band. The framework's one-particle Dirac equation states the effective theory; the many-body filling is outside it, and the corpus has not yet treated a condensed-matter many-body system.

6. **Empirical contact.** As everywhere, whether the framework's transcription yields any prediction distinguishing it from the effective Dirac theory it reproduces is the standing open question.

## Summary

Dirac matter is the family of solids whose low-energy electrons obey a Dirac equation: graphene with its massless Dirac cones, and the surface and edge states of topological insulators. The honeycomb lattice's two-site cell gives a two-component sublattice pseudospin and the effective equation $H=v_F\boldsymbol{\sigma}\cdot\vec p$, linear and gapless at the Dirac point; the two inequivalent cones add a valley isospin; a sublattice-symmetry-breaking term inserts a Dirac mass and opens a gap.

The biquaternion framework transcribes these equations exactly and locates two structures: the gap is the parent's mass term, the unique bilinear that relates the two components of the pair; and the $\mathbb Z_2$ protection of the topological phase is the Kramers sign $\mathcal T^2=-e_t$ of the companion article, whose commutant is a quaternionic line. The framework does not supply the lattice, the Fermi velocity, the Dirac-point positions, the valley degeneracy or the invariant of any material, and — the article's sharpest caution — its two minimal ideals are copies of one module, so they carry a copy index and not a valley label, and its chirality is the side on which an operator multiplies; identifying those ideals with graphene's valleys is an extra input rather than a consequence. What the framework offers is a precise language for the effective equation and the exact location of the mass and protection terms; the material supplies the rest.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $A$, $B$ | The two sublattices of the honeycomb cell |
| $\boldsymbol{\sigma}$ | Pauli matrices acting on sublattice pseudospin |
| $v_F \approx 3.34\times10^{-3}$ | Fermi velocity, replacing the invariant speed in the effective equation |
| $\gamma_0 \approx 9.15\times10^{-29}$ | Nearest-neighbour hopping of graphene |
| $K_+$, $K_-$ | The two inequivalent zone corners (valleys) |
| $g_v = 2$ | Valley degeneracy |
| $\mathcal{G}_{\mathrm{gap}}$ | Sublattice-symmetry-breaking gap parameter, mass $m=\mathcal{G}_{\mathrm{gap}}/v_F^2$ |
| $\mathcal T$, $\mathcal T^2=-1$ | Time-reversal operator and its Kramers sign |
| $\mathbb Z_2$ | Topological invariant of the time-reversal-symmetric insulator |
| $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ | Framework sectors; the mass couples the minimal left ideals |

## Further Reading

- P. R. Wallace, "The band theory of graphite," *Physical Review* **71** (1947) 622–634, for the original honeycomb band structure.
- G. W. Semenoff, "Condensed-matter simulation of a three-dimensional anomaly," *Physical Review Letters* **53** (1984) 2449–2452, for the Dirac equation of graphene and the anomalous Landau level.
- K. S. Novoselov *et al.*, "Two-dimensional gas of massless Dirac fermions in graphene," *Nature* **438** (2005) 197–200, and Y. Zhang *et al.*, "Experimental observation of the quantum Hall effect and Berry's phase in graphene," *Nature* **438** (2005) 201–204, for the Dirac-fermion observation.
- A. H. Castro Neto *et al.*, "The electronic properties of graphene," *Reviews of Modern Physics* **81** (2009) 109–162, for the standard review of the effective theory.
- C. L. Kane and E. J. Mele, "Quantum spin Hall effect in graphene," *Physical Review Letters* **95** (2005) 226801, and "$\mathbb Z_2$ topological order and the quantum spin Hall effect," *Physical Review Letters* **95** (2005) 146802, for the invariant and the protection.
- B. A. Bernevig, T. L. Hughes and S.-C. Zhang, "Quantum spin Hall effect and topological phase transition in HgTe quantum wells," *Science* **314** (2006) 1757–1761, and M. König *et al.*, "Quantum spin Hall insulator state in HgTe quantum wells," *Science* **318** (2007) 766–770, for the prediction and observation.
- M. Z. Hasan and C. L. Kane, "Colloquium: Topological insulators," *Reviews of Modern Physics* **82** (2010) 3045–3067, and X.-L. Qi and S.-C. Zhang, "Topological insulators and superconductors," *Reviews of Modern Physics* **83** (2011) 1057–1110, for the reviews.
- M. I. Katsnelson, K. S. Novoselov and A. K. Geim, "Chiral tunnelling and the Klein paradox in graphene," *Nature Physics* **2** (2006) 620–625, for Klein tunnelling in graphene.
- The companion articles of this series: [The Dirac Equation in Biquaternionic Form](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-dirac-equation-in-biquaternionic-form.html), [Kramers Degeneracy and Antiunitary Symmetry in Biquaternionic Form](../articles_internal/archives/Relativistic%20Quantum%20Theory/kramers-degeneracy-and-antiunitary-symmetry-in-biquaternionic-form.html), [The Klein Paradox in Biquaternionic Form](dirac-matter-graphene-dirac-cones-and-topological-insulators-in-biquaternionic-form.html), and [Fermion Doubling and the Nielsen–Ninomiya Theorem in Biquaternionic Form](fermion-doubling-and-the-nielsen-ninomiya-theorem-in-biquaternionic-form.html).
