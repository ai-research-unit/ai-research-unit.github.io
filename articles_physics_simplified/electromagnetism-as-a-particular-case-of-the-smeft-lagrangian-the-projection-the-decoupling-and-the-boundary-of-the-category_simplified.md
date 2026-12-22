# __Electromagnetism as a Particular Case of the SMEFT Lagrangian: The Projection, the Decoupling, and the Boundary of the Category (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/electromagnetism-as-a-particular-case-of-the-smeft-lagrangian-the-projection-the-decoupling-and-the-boundary-of-the-category.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** This category is the electromagnetic sector of the display, the display is the dimension-four term of the SMEFT Lagrangian, and the chain between them is four arrows long — remove the tower, project, decouple, transcribe — of which only the first two change a count.

**Symbols:** $\mathcal L_{\mathrm{SMEFT}}$ the full Lagrangian with its tower of higher-dimension terms; $\Lambda$ the tower's scale with $p$ the momentum; $\mathcal L^{(4)}$ the dimension-four term; $\mathcal L_{\mathrm{em}}$ the electromagnetic sector; $g$, $g_{\mathrm Y}$ the $\mathrm{SU}(2)$ and hypercharge couplings; $e$ the electric charge; $Q=T_3+Y$ the charge generator; $F_{\imath\jmath}$ the field strength with $\varepsilon_{\imath}$ the metric signs; $\theta_W$ the weak mixing angle; $\tilde F$ the biquaternion field strength; $\mathbb{B}$ the biquaternion algebra.

## The Load-Bearing Ideas

### 1. The chain, and the three kinds of operation

$\mathcal L_{\mathrm{SMEFT}}\to\mathcal L^{(4)}\to\mathcal L_{\mathrm{em}}\to\mathcal L_{\text{Maxwell}+\text{matter}}\to\mathcal L_{\text{biquaternion}}$, the first arrow taking $p/\Lambda\to0$ (removing the tower), the second the projection, the third the decoupling, the fourth the dictionary. Four arrows, three kinds of operation: the projection is a specialisation and moves nineteen parameters to ten; the decoupling is an expansion and moves no parameter, only the spectrum; the dictionary is neither, rewriting the surviving terms in the algebra and moving nothing at all. In one line: electromagnetism is what the display becomes when the gauge group is reduced to its unbroken abelian factor, the heavy carriers are integrated out, and the surviving twenty rows are transcribed into $\mathbb{B}$.

### 2. What the category is, block by block

Of the blocks, the first two are the particular case exactly, the third is the particular case with an added background, and the fourth is not a case at all: *Generalities* uses row $2$ and the identity $dF=0$ exactly; *Null Fields, Radiation and Congruences* uses rows $2$ and $26$ exactly at this order; *The Field in Media* uses the same rows plus external constitutive parameters; and *Deformations, Speculative Sectors and External Programmes* — non-commutative Maxwell, nonlinear Maxwell, electro-gravimagnetic — carries postulates of its own.

The boundary of the fourth block is a theorem, not a matter of taste: the projection removes the gauge self-coupling structures, so the abelian sector has no $AA$ vertex and the field equation cannot become nonlinear at dimension four — $F^3$ has zero trace, $F\tilde F$ is a total derivative whose coefficient is the omitted $\theta$ angle, and $F^4$ and $(F\tilde F)^2$ are dimension eight. A nonlinear Maxwell equation therefore needs a coefficient that is not one of the nineteen, or a loop, and either way it is not a row of the display.

### 3. No spin subdivision, because there is one carrier

Every other particular category here is organised by spin and this one by problem, and the reason is a count: the sector carries one carrier — the photon has one spin, one mass and one coupling, so there is no "spin 1 block" to set beside a spin-$\tfrac12$ block, and the only fermions in the sector are the sources, entering through row $26$ rather than through a Lagrangian of their own. That is a structural consequence of the projection: in the free layer the four curvatures, two scalar rows, twelve kinetic terms and nine masses are independent enough to need twelve articles apiece, while here they collapse.

### 4. One number separates this category from the free layer

The free layer contains a free Maxwell field and this category Maxwell's equations with a source, and the difference is $e$: the charge is bounded by the couplings it is made of, $e=\frac{gg_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}}\le\min(g,g_{\mathrm Y})$, so the de-gauging ray, which sends both couplings to zero, sends the charge to zero with them. The two categories are therefore complementary rather than nested: the free layer is the sector with the vertex deleted, the sector is the free layer with the vertex restored, and no coupling limit moves between them.

### 5. The biquaternion form is a dictionary, not a move

A transcription cannot change a parameter, a row or a count, so every claim the category makes about the display survives the rewriting. Three things the dictionary does, none a change of theory: it compresses rows $2$ and $26$ into one equation, the field strength becoming a biquaternion element and the derivative the biquaternion gradient, so Maxwell's four equations become the corpus's $\tilde\nabla\tilde F=-\tilde R$; it makes the invariants algebraic, since $\vec E^2-\vec B^2$ and $2\vec E\cdot\vec B$ are the real and imaginary parts of one norm and duality rotation is multiplication by the local $i$; and it supplies a complex structure the display does not name, the local $i$ being a complex structure on the tangent space at each point, read as an optical metric in the media section, where the display has a Lorentzian metric and no such structure. A reader who takes the dictionary for a move will over-read the category in one of two directions — as a different theory that happens to reduce to Maxwell, or as a derivation of Maxwell from the algebra — and it is neither: the twenty rows come from the display, and the algebra says what they are.

### 6. The ledger of survivors

Twenty rows survive in four groups: $1+9+1+9$ — the curvature, nine charged fermion kinetic terms, the vertex and nine fermion masses.

| Row | The piece | What it supplies |
| --- | --- | --- |
| $2$ | $-\frac14\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} F_{\imath\jmath}F_{\imath\jmath}$ | what the field *is* |
| $13$–$21$ | nine charged fermion kinetic terms | what a source *is* |
| $26$ | $-e\bar{\tilde\Xi}\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath} Q\tilde\Xi$ | the only place the two meet |
| $30$–$38$ | nine fermion masses | the source's dispersion relation |

The correspondence is one-to-one between a group and a kind of article. The photon's composition is stated in two frames and the two should not be confused: in the display the neutral connection is a mixture of two, $(W_{3},B)$ rotated by $\theta_W$ into $(Z,A)$; in the four-line frame it is a different statement. What is absent is as legible as what is present: no $hAA$ or $hZA$ because the photon has no mass term to multiply by $(v+h)^2$; no photon mass row, since there is no row $50$ and the residual group is unbroken; no six gauge self-couplings, because $\mathrm{U}(1)$ is abelian; no $AA$ scattering, since there is no vertex at dimension four and Euler–Heisenberg is dimension eight; and no charged or neutral currents, since the $W$ and $Z$ are decoupled.

### 7. What the naming changes and does not change

Not one equation is touched: the articles were written as electrodynamics and remain electrodynamics, and the naming adds the answer to a question none asked — of what is this a case? Three things change and all are about placement: it fixes the category's position relative to the free layer, which is now two selections from one Lagrangian differing by one vertex; it fixes the position relative to the lattice, electromagnetism being a specialisation and not a corner, its classical, non-relativistic, eikonal and fluid faces being corners composed within it; and it fixes what the category cannot be asked for — charge quantisation, a monopole, a running coupling at tree level or a resolution of the hierarchy will not be found, and the reason is a counted one: twenty rows, ten parameters, no scalar, no second carrier. The residual group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ with colour dropped, the abelian factor kept and $Q=T_3+Y$, and the linearity is exact because $\mathrm{U}(1)$ has no structure constants, so superposition holds.

## What the Article Does Not Claim

- It does not touch any equation in the category.
- It does not make the category deliver charge quantisation, a monopole, a tree-level running coupling or a resolution of the hierarchy.
- It does not claim the category is a corner of the lattice.

## Five-Sentence Summary

1. The chain from the SMEFT Lagrangian to this category is four arrows long, and only the projection and the derivative cut change a count.
2. Of the category's blocks, two are the particular case exactly, one is that case with an external background, and one is not a case at all.
3. The sector has one carrier, so it is organised by problem rather than by spin.
4. One vertex separates it from the free layer, and since $e\le\min(g,g_{\mathrm Y})$ no coupling limit crosses the gap.
5. The biquaternion form is a dictionary that changes no parameter, row or count, and twenty rows in four groups are what survive.

## One-Sentence Version

Electromagnetism is the display with its tower removed, its gauge group projected onto the unbroken abelian factor, its heavy carriers decoupled and its twenty surviving rows transcribed into the biquaternion algebra.

## What This Simplification Omits

- The open questions, the notation table, the further reading, and the frame-by-frame comparison of the photon's composition.

Kept: the claim; the symbol list; the arrow chain with the three operation types and the one-line statement; all four block types with their row citations; the dimension-four nonlinearity theorem with the trace, total-derivative and dimension-eight reasons; the one-carrier count and the free-layer contrast; the charge bound and the complementarity; the dictionary's three functions including the complex-structure reading and the over-reading warning; the survivor table with all four row groups; the two-frame warning; the five absences with their reasons; and the placement changes with the residual group and linearity.
