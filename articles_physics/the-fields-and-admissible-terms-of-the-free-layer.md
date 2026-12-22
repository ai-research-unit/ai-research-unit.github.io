# __The Fields and Admissible Terms of the Free Layer: The Four Carrier Types and the Four Spin Blocks__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-fields-and-admissible-terms-of-the-free-layer_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Origin article states the surgery and the ray; the Density article assembles the action. Between
the two there is a question that neither answers: which fields does the free layer keep, in which representations do
they sit, and which terms may appear in their density? The question is not rhetorical, because the display's field
list and the free layer's field list are not the same list written twice: the free layer keeps the display's
carriers but deletes the display's vertices, and the deletion changes what counts as an admissible term.

**The answer.** The free layer has four carrier types and four spin blocks. The carriers are the massless vectors,
the massive vectors, the Dirac fermions and the real scalar; the blocks are the spin-1 kinetic block, the spin-1/2
kinetic block, the spin-0 kinetic block and the mass block. The admissible terms are exactly the kinetic terms and the
mass terms; every cubic and quartic term is absent. The ledger is

$$
\boxed{\;49\ \text{rows printed}\;\longrightarrow\;29\ \text{rows kept};\qquad
53\ \text{vertices}\;\longrightarrow\;0;\qquad
5\ \text{blocks}\;\longrightarrow\;4;\qquad
19\ \text{parameters}\;\longrightarrow\;10.\;}
$$

**Where the result sits.**
The roster is the second rung of the sixteen. It presupposes the five-block object of [the Origin
article](origin-of-the-model-the-de-gauging.html) and it supplies the field and term lists that [the Density
article](the-density-and-the-action-of-the-free-layer.html) integrates and [the Field Equation
article](the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon.html) varies. The four
carrier types named here are the four leaves of the case tree: Maxwell, Proca, Dirac and Klein–Gordon.

**What the article does not do.** It does not write the density or vary it; the next two rungs do. It does not derive
the mass spectrum; the masses are the parameters the case keeps, and their values are the display's. It states the
roster, the representations, the admissible terms and the ledger.

## The Carrier Content

The free layer keeps the display's carriers and deletes the display's vertices. The carriers are:

| spin | carrier | gauge label | polarisations | mass | the kinetic term |
|---|---|---|---|---|---|
| 1 | photon $\gamma$ | $\mathrm{U}(1)_{\mathrm{em}}$ | 2 | 0 | $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ |
| 1 | gluons $G_a$, $a=1,\dots,8$ | $\mathrm{SU}(3)_c$ | 2 each | 0 | $-\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}$ |
| 1 | $W_{\pm}$ | $\mathrm{SU}(2)_L$ | 3 | $M_W$ | $-\tfrac12W_{+,\imath\jmath}W_{-,\imath\jmath}$ |
| 1 | $Z$ | $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | 3 | $M_Z$ | $-\tfrac14Z_{\imath\jmath}Z_{\imath\jmath}$ |
| 1/2 | twelve Dirac fields $\tilde{Ξ}_f$ | colour and flavour | 2 each | $m_f$ | $-\sum_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)}$ |
| 0 | one real scalar $h$ | none | 1 | $m_h$ | $\tfrac12\partial_{\imath} h\,\partial_{\imath} h$ |

The twelve Dirac fields are the six quarks and the six leptons of the display, with colour carried as a label. The six
quarks are $u,d,s,c,b,t$, each in three colours; the six leptons are $e,\mu,\tau,\nu_e,\nu_\mu,\nu_\tau$. In the free
layer the colour label multiplies no vertex, so the twelve Dirac fields are twelve independent fields with twelve
masses; the colour multiplicity is a degeneracy of each quark field and not a symmetry that acts.

The scalar is the radial mode of the display's doublet. The display's doublet has four real components; three are the
Goldstones eaten by $W_{\pm}$ and $Z$, and one is the radial mode $h$. In the free layer the three Goldstones are not
separate fields: they are the longitudinal polarisations of the massive vectors, and the counting of degrees of
freedom is

$$
4\ \text{doublet components}=1\ \text{scalar}+3\ \text{longitudinal polarisations}.
$$

The counting is the reason the free layer has one scalar and not four, and it is the reason the massive vectors have
three polarisations and not two.

## The Representations

The free layer's fields sit in Lorentz representations, and the representations fix the kinetic terms.

**Spin 1.** The vector representation. The field is $A_{\imath}$, the curvature is $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}- \partial_{\jmath} A_{\imath}$,
and the kinetic term is $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$. The mass term is $\tfrac12m^2A_{\imath} A_{\imath}$
for a real vector, or $m^2W_{+,\imath} W_{-,\imath}$ for a complex one.

**Spin 1/2.** The Dirac representation. The field is $\tilde{Ξ}$, the kinetic term is $-\sum_{\imath}\bar{\tilde{Ξ}}\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)}$,
and the mass term is $-m\bar{\tilde{Ξ}}\tilde{Ξ}$. The representation is reducible into two Weyl representations, and the mass
couples them.

**Spin 0.** The scalar representation. The field is $h$, the kinetic term is $\tfrac12\partial_{\imath} h\,\partial_{\imath} h$,
and the mass term is $-\tfrac12m_h^2h^2$.

The gauge labels are not representations of the free layer's symmetry. With no vertex, no generator acts on the
fields; the labels $\mathrm{SU}(3)_c$, $\mathrm{SU}(2)_L$ and $\mathrm{U}(1)_Y$ remain as addresses, and the only
symmetry that acts is the Lorentz group. The distinction is the one the Origin article draws between an unused
invariance and an absent one: the massless sector's gauge invariance is present and unused; the massive sector's is
absent; and in both cases the free density is invariant under the Lorentz group alone.

## The Rows

The display prints forty-nine rows over five blocks. The free layer keeps twenty-nine. The rows are enumerated
block by block, because the enumeration is the ledger and the ledger is the check.

**The spin-1 block.** Four rows, the four curvatures: gluon, photon, $Z$ and $W$. The free layer keeps all four,
because a curvature is a kinetic term. The self-interactions sit inside the curvatures and vanish with the coupling,
so no row is deleted here.

**The spin-1/2 block.** Seventeen rows: twelve fermion kinetic terms, the QCD and QED vertices, the two charged
currents and the neutral current. The free layer keeps the twelve kinetic rows and deletes the five vertices, because
each vertex multiplies a gauge coupling.

**The spin-0 block.** Ten rows: eight scalar rows and the two Proca masses. The eight are the $h$ kinetic term, the
$h$ mass, the two $hVV$, the two $hhVV$, $h^3$ and $h^4$; the two are the $W$ and $Z$ masses. The free layer keeps
four — the $h$ kinetic term, the $h$ mass and the two Proca masses — and deletes the six rows that are not quadratic.

**The Yukawa block.** Eighteen rows: nine masses and nine $h\bar ff$. The free layer keeps the nine masses and
deletes the nine $h\bar ff$ rows.

**The topological block.** No row. $\theta_{\mathrm{QCD}}$ multiplies the topological term, and the term is deleted
with its block.

| block | rows printed | rows kept | rows deleted |
|---|---|---|---|
| $\mathcal L_1$ | 4 | 4 | none |
| $\mathcal L_{1/2}$ | 17 | 12 | QCD vertex; QED vertex; quark charged current; lepton charged current; neutral current |
| $\mathcal L_0$ | 10 | 4 | $h^3$; $h^4$; two $hVV$; two $hhVV$ |
| $\mathcal L_{1/2\otimes0}$ | 18 | 9 | nine $h\bar ff$ |
| $\mathcal L_{1,\mathrm{top}}$ | 0 | 0 | the block |

The table's arithmetic is \(4+17+10+18=49\) printed rows and \(4+12+4+9=29\) kept rows, which is the ledger's
\(49\to29\). The twenty deleted are \(5+6+9\): the five vertices, the six scalar rows and the nine $h\bar ff$ rows.

The folded column of the ledger folds each flavour sum into a single group, which is how twenty groups cover the
forty-nine rows: the twelve kinetic rows fold once, the nine masses fold once, the nine $h\bar ff$ rows fold once, and
the rest stand alone. The kept twenty-nine fold into ten groups. The two counts measure different things, and the
article prints both so that a reader who checks one is not surprised by the other.

## The Admissible Terms

A term is admissible in the free layer if it is quadratic in the fields and has dimension four. The two conditions are
not independent: a term of dimension four that is not quadratic is a vertex or a self-coupling, and a term that is
quadratic but of dimension other than four is a higher-derivative operator or a mass term with the wrong power.

**Gauge kinetic.**

$$
-\tfrac14\sum_{a=1}^{8}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14F_{\imath\jmath}F_{\imath\jmath}
-\tfrac14Z_{\imath\jmath}Z_{\imath\jmath}
-\tfrac12W_{+,\imath\jmath}W_{-,\imath\jmath}.
$$

Each term has dimension four and is quadratic in the vector field. The coefficients are fixed by the normalisation of
the generators, and the relative $\tfrac12$ of the $W$ term is the complex-field normalisation.

**Vector mass.**

$$
M_W^2W_{+,\imath} W_{-,\imath}+\tfrac12M_Z^2Z_{\imath} Z_{\imath}.
$$

Each term has dimension two in the field and dimension two in the mass, so the total is four. The terms are quadratic
and carry no derivative.

**Fermion kinetic and mass.**

$$
-\sum_f\sum_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)} - \sum_f m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f.
$$

The kinetic term has dimension four; the mass term has dimension three in the field and one in the mass. Both are
quadratic.

**Scalar kinetic and mass.**

$$
\tfrac12\partial_{\imath} h\,\partial_{\imath} h-\tfrac12m_h^2h^2.
$$

The kinetic term has dimension four; the mass term has dimension two in the field and two in the mass.

Every admissible term is quadratic. The quadraticity is the algebraic statement of the deletion: a cubic or quartic
term would be a vertex, and the free layer has none. The dimension-four condition is the statement that the case is
the leading term of the de-gauged expansion; a term of dimension five or more belongs to the tower.

## The Absent Terms

| absent term | the coefficient that removes it | why it is absent |
|---|---|---|
| gluon self-interaction | $g_s$ | the structure constant multiplies $g_s$ |
| $W$ self-interaction | \(g\) | the structure constant multiplies \(g\) |
| QCD vertex | $g_s$ | the quark current multiplies $g_s$ |
| QED vertex | $e$ | the fermion current multiplies the charge |
| quark charged current | $\hat g/\sqrt2$ | the weak vertex multiplies \(g\) |
| lepton charged current | $\hat g/\sqrt2$ | the weak vertex multiplies \(g\) |
| neutral current | $\hat g/\cos\theta_W$ | the weak vertex multiplies \(g\) |
| $h^3$ | $\varpi_{\mathrm{cpl}}$ | the cubic potential multiplies the quartic coupling |
| $h^4$ | $\varpi_{\mathrm{cpl}}$ | the quartic potential multiplies the quartic coupling |
| $hVV$ | $g$ or $g_{\mathrm Y}$ | the coupling multiplies the vector mass |
| $hhVV$ | $g^2$ or $g_{\mathrm Y}^2$ | the coupling multiplies the vector mass squared |
| $h\bar ff$ | $y_f$ | the Yukawa coupling multiplies the fermion bilinear |
| $\theta_{\mathrm{QCD}}$ | the block | the topological block is deleted whole |
| four-fermion operators | the tower | they are dimension six |
| the SMEFT tower | the truncation | it is above dimension four |

The absences are not approximations. Each is a named deletion, and the reason is a parameter set to zero or a block
deleted whole. The distinction matters for the error: a deleted row carries no truncation error, because it
is absent; a truncated series carries the first neglected term. The free layer is the first kind of operation, and the
next section states the parameters it keeps.

## The Masses

The free layer has ten parameters: the nine fermion masses and \(m_h\). The two vector masses \(M_W\) and \(M_Z\) are
carried as Proca masses; they are the images of \(g\), \(g_{\mathrm Y}\) and \(v\), and the free layer prints them as
the two numbers the display's mass matrix produces.

The nine fermion masses are the eigenvalues of the display's Yukawa matrix, and in the free layer they are the
parameters of the nine Dirac equations. The colour multiplicity does not multiply the count: a quark mass is one
parameter, and the three colours are a degeneracy of the same parameter. The nine are the display's nine: three
charged leptons, three up-type and three down-type quarks. The neutrinos are massless in the display and are not among
them; a Dirac or Majorana mass would add rows, and the free layer has neither the weak vertex nor the lepton-number
violation that would distinguish the two.

The scalar mass \(m_h\) is the curvature of the display's potential at the vacuum. In the free layer it is the
parameter of the Klein–Gordon equation, and the potential is absent. The three Goldstones are not parameters; they are
the longitudinal polarisations of the massive vectors, and their masses are the vector masses.

The mass matrix in the free layer is diagonal in the flavour basis, because the free layer has no vertex to rotate it.
The display's mixing matrices are removed by rephasing, and the removal is exact: the fermion kinetic term is
invariant under independent phase rotations, so the phases can be chosen to diagonalise the mass matrix without
changing the density.

## The Flavour Sums

The fermion line is a sum over the twelve Dirac fields:

$$
-\sum_f\sum_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)} - \sum_f m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f
=-\sum_{f=1}^{12}\sum_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)} - \sum_{f=1}^{12} m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f .
$$

The sum is complete: the free layer does not restrict the flavour list. The restriction is a different operation, used
by the one-generation and two-generation cases, and it is not the free layer's. The free layer keeps all twelve
fields and all nine masses, and the nine are the display's nine.

The colour multiplicity is a label on each quark field. In the free layer it multiplies no vertex, so it is a
degeneracy: each quark field has three identical copies, and the mass is the same for the three. The copies are not
independent parameters; they are one parameter with a multiplicity.

## The Gauge Labels

The gauge labels are bookkeeping. With no vertex, no generator acts; the labels \(\mathrm{SU}(3)_c\),
\(\mathrm{SU}(2)_L\) and \(\mathrm{U}(1)_Y\) remain as addresses, not as symmetries. The only symmetry that acts on the
free layer is the Lorentz group, and it acts on the spin indices.

The distinction is visible in the conserved currents. The display has a colour current, a weak current and a
hypercharge current, and each is conserved because the corresponding vertex is present. The free layer has the
fermion number current of each field, and it is conserved because the kinetic term is invariant under a phase
rotation; the colour and weak currents are not conserved in any nontrivial sense, because there is no vertex to carry
them.

## The Ledger

| column | the display | the free layer | the arithmetic |
|---|---|---|---|
| rows | 49 | 29 | 20 deleted |
| vertices | 53 | 0 | all deleted |
| folded rows | 20 | 10 | 10 deleted |
| spin blocks | 5 | 4 | the topological block deleted |
| parameters | 19 | 10 | 9 removed |

The folded count is the count the Origin article uses. The rows table counts the same forty-nine rows without folding
the flavour sums, which is why its entries are per block and not per group. The two counts agree on the deletions and
differ only in how the kept rows are grouped.

The ledger is the case's check. The twenty deleted rows are the five vertices, the six scalar rows and the nine
$h\bar ff$ rows; the nine removed parameters are the three couplings, the vacuum value \(v\), the four mixing
parameters and the strong angle. The arithmetic closes:

$$
49-20=29,\qquad 53-53=0,\qquad 20-10=10,\qquad 5-1=4,\qquad 19-9=10.
$$

## Five Checks

**The carrier check.** The four carrier types are the massless vectors, the massive vectors, the Dirac fermions and
the real scalar. Each has the polarisations its spin requires: two for the massless vectors, three for the massive
vectors, two for each Dirac field and one for the scalar. The count of degrees of freedom is

$$
2\times9+3\times3+2\times12+1=18+9+24+1=52,
$$

which is the display's count after the Goldstones are eaten.

**The term check.** Every admissible term is quadratic and dimension four. The kinetic terms and the mass terms are
the whole list; no cubic or quartic term survives.

**The vertex check.** Every vertex is a gauge or scalar row, and every one is deleted. The count is zero.

**The mass check.** The ten parameters are the nine fermion masses and \(m_h\); the two vector masses are Proca
masses and are not independent. The count is ten.

**The representation check.** The vector, Dirac and scalar representations fix the kinetic terms; the gauge labels do
not act. The only acting symmetry is the Lorentz group.

## Summary

The free layer has four carrier types and four spin blocks: the massless vectors, the massive vectors, the Dirac
fermions and the real scalar. Twenty-nine of the display's forty-nine rows survive; the vertices, the scalar
self-couplings and the topological block do not. Every admissible term is quadratic and dimension four, the ten
parameters are the nine fermion masses and \(m_h\), and the gauge labels are bookkeeping with no generator acting.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde{Ξ}_f$ | the twelve Dirac fields |
| $h$ | the real scalar |
| $G_{a,\imath\jmath},F_{\imath\jmath},Z_{\imath\jmath},W_{\pm,\imath\jmath}$ | the gauge curvatures |
| $m_f,m_h,M_W,M_Z$ | the masses |
| $g_s,g,g_{\mathrm Y}$ | the couplings set to zero |
| $y_f,\varpi_{\mathrm{cpl}}$ | the Yukawa and quartic couplings set to zero |

## Further Reading

- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the Standard Model field content and the mass basis.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. II (Cambridge University Press, 1996), for the Goldstone mechanism and the longitudinal polarisations.
- Matthew D. Schwartz, *Quantum Field Theory and the Standard Model* (Cambridge University Press, 2014), for the quadratic action and the free-field term list.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the 49-row list and the keep/delete ledger.
