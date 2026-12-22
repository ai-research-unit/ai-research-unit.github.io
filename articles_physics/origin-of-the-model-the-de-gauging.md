# __The De-Gauging of the Standard Model Display: The Ray, the Counts, and the Four Free Types__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/origin-of-the-model-the-de-gauging_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Standard Model density is one object, printed as five spin blocks and counted at nineteen
parameters. The free layer is supposed to be a particular case of it, but the approximation lattice has no corner
that produces it: every corner of that lattice keeps the parameter count at nineteen, because every corner discards
terms of a computation and no corner sets a constant of the theory to zero. What kind of move produces the free
layer, what does it delete, what does it keep, and why is the result a case of the density and not a different
theory?

**The answer.**

$$
\boxed{\;
g_s,\;g,\;g_{\mathrm Y},\;y_f,\;\varpi_{\mathrm{cpl}}\longrightarrow0,
\qquad
v\longrightarrow\infty,
\qquad
M_W,\;M_Z,\;m_h,\;m_f\ \text{fixed}.\;}
$$

The move is a specialisation of the parameter space, taken along the ray on which the five couplings vanish and the
four masses stay. It deletes every vertex and every scalar self-coupling, keeps every kinetic term and every mass,
and leaves a density that is quadratic in every field. The counts that follow are the counts of the surviving
rows: \(49\to29\) printed rows, \(53\to0\) vertices, \(20\to10\) folded rows, \(5\to4\)
spin blocks and \(19\to10\) parameters. The four block types that survive are the four free Lagrangians, and the four
leaves of the case tree are Maxwell, Proca, Dirac and Klein–Gordon.

**Where the result sits.**
The move is the exact half of the reduction of *Reducing the Complete Standard Model Density to Its Cases*. A
case is a named selection of rows, together with the field list and the parameter values it keeps; an
approximation is a truncation of a series and owes an error bar. The free layer is a case: it deletes whole rows
and carries no truncation error. It is not a corner of the approximation lattice, and the distinction is the
first thing the article establishes. The same ray is the axis the Standard Model's lattice does not cover: the
article [*De-Gauging: Nineteen Parameters to Ten, and the Free Layer as a Particular Case*](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html)
runs it corner by corner and carries the composition table.

**What the article does not do.** It does not derive the free equations, the chain or the diagrams; the rungs that
follow do. It does not choose a model: the five blocks are the Standard Model's, and the surgery is performed on that
display. It states what the layer is, what it keeps, what it deletes and how the counts close.

## The Object

The density is one object, written as five spin blocks:

$$
\mathcal L=\mathcal L_1+\mathcal L_{1/2}+\mathcal L_0+\mathcal L_{1/2\otimes0}+\mathcal L_{1,\mathrm{top}}.
$$

The blocks are the spin decomposition, not five independent theories and not a list of numbered terms. Each block is
a sum of rows, and the rows are what a case keeps or deletes. The first block carries the gauge
kinetic terms and the gauge self-interactions; the second carries the fermion kinetic terms and the gauge–fermion
vertices; the third carries the scalar kinetic term, the scalar potential and the vector masses; the fourth carries
the fermion masses and the Yukawa couplings; the fifth carries the topological term.

| block | name | contents |
|---|---|---|
| $\mathcal L_1$ | spin-1 | gluon kinetic and gluon self-interactions; $W$ kinetic and $W$ self-interactions; $B$ kinetic; in the mass basis $G,A,Z,W_\pm$ |
| $\mathcal L_{1/2}$ | spin-1/2 | fermion kinetic; QCD vertex; QED vertex; quark charged current; lepton charged current; neutral current |
| $\mathcal L_0$ | spin-0 | $h$ kinetic; $h$ mass; $h^3$; $h^4$; $W$ and $Z$ masses; $hVV$; $hhVV$ |
| $\mathcal L_{1/2\otimes0}$ | spin-1/2–spin-0 | fermion masses; $h\bar ff$ |
| $\mathcal L_{1,\mathrm{top}}$ | spin-1 topological | $\theta_{\mathrm{QCD}}$ |

In the unbroken basis the five blocks read

$$
\begin{aligned}
\mathcal L_1
&=-\tfrac14\sum_a\sum_{\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_a\sum_{\imath\jmath}W_{a,\imath\jmath}W_{a,\imath\jmath}
-\tfrac14\sum_{\imath\jmath}B_{\imath\jmath}B_{\imath\jmath},\\
\mathcal L_{1/2}
&=-\sum_f\sum_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)},\\
\mathcal L_0
&=\sum_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)
-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}
&=-\sum_{u,d,e}\left(y_u\bar Q_L\tilde\omicron_{\mathrm{hgs}} u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)+\text{h.c.},\\
\mathcal L_{1,\mathrm{top}}
&=\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
\end{aligned}
$$

The gauge interactions are inside $D_{\imath}$; the gauge self-interactions are inside the curvatures; the fermion masses
and the $h\bar ff$ couplings are inside the Yukawa block. In the mass basis the same object reads

$$
\begin{aligned}
\mathcal L_1
&=-\tfrac14\sum_a\sum_{\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath}
-\tfrac14\sum_{\imath\jmath}Z_{\imath\jmath}Z_{\imath\jmath}
-\tfrac12\sum_{\imath\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath},\\
\mathcal L_{1/2}
&=-\sum_{\imath}\sum_{\imath}\bar{\tilde{Ξ}}_i\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_i)\,\vec e_{\mathrm{spt}(\imath)},\\
\mathcal L_0
&=\sum_{\imath}\tfrac12\partial_{\imath} h\,\partial_{\imath} h
-\tfrac12m_h^2h^2
+\sum_{\imath} M_W^2W_{+,\imath} W_{-,\imath}
+\sum_{\imath}\tfrac12M_Z^2Z_{\imath} Z_{\imath}\\
&\quad+\sum_{\imath}\tfrac{2M_W^2}{v}h\,W_{+,\imath} W_{-,\imath}
+\sum_{\imath}\tfrac{M_Z^2}{v}h\,Z_{\imath} Z_{\imath}
+\sum_{\imath}\tfrac{M_W^2}{v^2}h^2W_{+,\imath} W_{-,\imath}
+\sum_{\imath}\tfrac{M_Z^2}{2v^2}h^2Z_{\imath} Z_{\imath}+\cdots,\\
\mathcal L_{1/2\otimes0}
&=-\sum_i m_i\bar{\tilde{Ξ}}_i\tilde{Ξ}_i-\sum_{\imath}\frac{m_i}{v}h\bar{\tilde{Ξ}}_i\tilde{Ξ}_i,\\
\mathcal L_{1,\mathrm{top}}
&=\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
\end{aligned}
$$

The two writings are the same object in two bases. The first is the one the surgery acts on, because its
rows are the gauge vertices and the scalar couplings in their unbroken form; the second is the one the free
layer prints, because its rows are already separated into kinetic terms, masses and vertices.

A case is specified by five decisions: which blocks are kept; which rows of each kept block are kept; which
fields are kept in the flavour sums; which couplings are specialised; and which parameters are set. The decisions are
the case's address, and the ledger is its arithmetic. The next section states the decisions for the free layer.

## The Surgery

The operations are the ones of the reduction note. Each row is kept whole or deleted whole; a field-list
restriction keeps the row and shortens its flavour sum; a coupling specialisation keeps the row and
sets a coupling to zero; a parameter-only case changes no row.

| operation | effect | the free layer's use |
|---|---|---|
| keep | the row survives | every kinetic term and every mass |
| delete a row | the row is absent | every vertex, every scalar self-coupling, the topological term |
| delete a block | the whole block is absent | none; the topological block loses its only row |
| delete a field | the field is removed from every flavour sum | none; the twelve fermions and the scalar stay |
| restrict | the flavour sum is shortened | none; the flavour sums stay complete |
| specialise | a coupling is set to zero | $g_s,g,g_{\mathrm Y},y_f,\varpi_{\mathrm{cpl}}\to0$ |
| free | a coefficient is freed | none; the masses are kept as parameters |
| set parameter | no row changes | none at this rung |

**The free-layer decisions.** Keep the gauge kinetic terms with the self-interactions deleted; keep the fermion
kinetic terms with the gauge vertices removed; keep the $h$ kinetic and mass and the $W$ and $Z$ masses; keep the
fermion masses with the $h\bar ff$ couplings removed; delete $\mathcal L_{1,\mathrm{top}}$.

The decisions are five deletions and one preservation. The preservation is the point of the case: the masses stay. A
literal \(g\to0\) would remove them, because in the broken phase

$$
M_W=\frac{\hat g\,v}{2},\qquad
M_Z=\frac{\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v}{2},\qquad
m_h=\sqrt{2\varpi_{\mathrm{cpl}}}\,v,\qquad
m_f=\frac{y_f v}{\sqrt2},
$$

and every right-hand side is proportional to a coupling. Sending the couplings to zero at fixed \(v\) sends every
mass to zero. The result is a massless free theory: free Maxwell, free Yang–Mills, free massless Dirac and free
massless Klein–Gordon. The free layer is not that. It has a Proca equation, a massive Dirac equation and a massive
scalar, and the difference is the whole reason the move is taken along a ray rather than as a limit.

The ray makes the masses independent parameters of the free layer. The display's mass matrix is the image of the
couplings and \(v\); the free layer's mass matrix is the same numbers, kept. The move is therefore a specialisation
of the parameter space that changes the parameter's kind: what was a derived quantity in the display becomes a
parameter in the case. The change of kind is the formal content of de-gauging, and it is why the case is not a limit
of the display in the ordinary sense.

## The Ray

The ray is the one-dimensional locus in the nineteen-dimensional parameter space on which the five couplings vanish
and the four masses stay. Its existence is the statement that the map from the display's parameters to the masses has
a direction in which the masses are constant while the couplings change. The direction is not approximate; it is
exact, and it is the direction the free layer takes.

The order of the two operations is the whole result. If \(v\) is sent to infinity first, at fixed couplings, every
mass grows and the theory is not the free layer; if the couplings are sent to zero first, at fixed \(v\), every mass
vanishes and the theory is massless. The ray takes the two together, with the products \(gv\), \(g_{\mathrm Y}v\),
\(y_fv\) and \(\sqrt{\varpi_{\mathrm{cpl}}}\,v\) fixed. The products are the masses, and the ray is the statement that
the products are the parameters while the factors are not.

The ray is also the reason the free layer has ten parameters and not nineteen. The nine fermion masses and \(m_h\)
are the survivors. The two vector masses \(M_W\) and \(M_Z\) are carried as Proca masses, but they are not independent
parameters: they are the images of \(g\), \(g_{\mathrm Y}\) and \(v\), and the free layer prints them as the two
numbers that the display's mass matrix produces. The counting is therefore

$$
19\;\longrightarrow\;10
=\underbrace{9}_{\text{fermion masses}}+\underbrace{1}_{m_h},
$$

with \(M_W\) and \(M_Z\) carried as Proca masses and \(\theta_W\) surviving as the determined ratio \(M_W/M_Z\).
The four mixing parameters are removed by rephasing, because with no vertex there is no charged current to mix;
\(\theta_{\mathrm{QCD}}\) multiplies nothing, because the topological block is deleted.

## The Free Density

The five decisions assemble one density:

$$
\begin{aligned}
\mathcal L_{\mathrm{free}}
={}&-\tfrac14\sum_{a=1}^{8}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14F_{\imath\jmath}F_{\imath\jmath}
-\tfrac14Z_{\imath\jmath}Z_{\imath\jmath}
-\tfrac12W_{+,\imath\jmath}W_{-,\imath\jmath}\\
&+\tfrac12\partial_{\imath} h\,\partial_{\imath} h-\tfrac12m_h^2h^2
-\sum_f\sum_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)} - \sum_f m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f
+M_W^2W_{+,\imath} W_{-,\imath}+\tfrac12M_Z^2Z_{\imath} Z_{\imath} .
\end{aligned}
$$

Every term is quadratic. The curvatures carry no self-interaction because the structure constants multiply the
coupling; the fermion line carries no vertex because \(D_\imath\) has become \(\partial_\imath\); the scalar line carries no
potential because \(h^3\), \(h^4\), \(hVV\) and \(hhVV\) are deleted; the Yukawa block contributes only the masses.

The density is the object the remaining fifteen rungs act on. The field-equation rung varies it; the promotion rung
quantises it; the chain rung inverts it; the diagram rung finds no vertex in it; the regulator rung finds the one
vacuum divergence; the one-loop rung finds the zero coefficient; the effective rung identifies it as the leading
term; the gauge rung splits its massless and massive sectors; the fluid rung charts it; the thermodynamic rung counts
its gases; the components rung takes its four leaves.

The density is also the complete content of the case. Every later rung reads it; none adds a term. A rung that
appeared to add a term would be a rung of the display and not of the free layer, and the ledger would show it: the
row count would rise above 29, or a vertex would appear where the ledger says zero.

## The Ledger

The surgery is counted in five columns.

| column | the display | the free layer | the arithmetic |
|---|---|---|---|
| rows | 49 printed | 29 kept | 20 deleted |
| vertices | 53 | 0 | all deleted |
| folded rows | 20 | 10 | 10 deleted |
| spin blocks | 5 | 4 | the topological block deleted |
| parameters | 19 | 10 | 9 removed |

The twenty deleted rows are the nine \(h\bar ff\) rows, the five gauge–fermion vertices, and the six scalar rows
that are not quadratic: the two \(hVV\), the two \(hhVV\), \(h^3\) and \(h^4\). The nine removed parameters are
\(g_s\), \(g\), \(g_{\mathrm Y}\), the vacuum value \(v\), the four mixing parameters and \(\theta_{\mathrm{QCD}}\).

The counts are the case's check. A case closes when the kept rows, the recomputed vertices, the parameters
and the closure's input agree. Here the closure adds no row, because the four free types are the four block types of
the display, and the arithmetic is

$$
49-20=29,\qquad
53-53=0,\qquad
20-10=10,\qquad
5-1=4,\qquad
19-9=10 .
$$

The arithmetic is not decorative. Each subtraction is a named deletion, and the name is the reason the case is
exact: a deleted row carries no error, because it is absent and not truncated. The case's error is therefore
zero for the free theory, and the interaction's size is the error of using the case for an interacting measurement.
That distinction is the subject of the radius section.

## The Ten Parameters

The ten survivors are the nine fermion masses and \(m_h\). The two vector masses are Proca masses, and the two
statements are not in conflict: a Proca mass is a parameter of the free vector's equation, and the fact that the
display derives it from \(g\), \(g_{\mathrm Y}\) and \(v\) does not make it derived in the case. The case keeps the
number and drops the derivation.

\(\theta_W\) survives as the determined ratio \(M_W/M_Z\). In the display it is an independent angle; in the free
layer the ratio is fixed by the two masses, and the angle is not a parameter. The four mixing parameters are removed
by rephasing: the CKM and PMNS matrices multiply charged currents, and the free layer has no charged current. The
rephasing is exact, because the fermion kinetic terms are invariant under independent phase rotations of each field.

\(\theta_{\mathrm{QCD}}\) multiplies the topological term, and the topological block is deleted. The parameter
therefore multiplies nothing, and it is removed with its block. The removal is not a fine-tuning and not a
strong-CP solution; it is the statement that the case has no term for the parameter to multiply.

The ten parameters are the complete parameter content of the free layer. Every later rung uses them and no others:
the field equation uses the masses, the promotion uses the masses, the chain uses the masses, the regulator uses the
masses, and the thermodynamics uses the masses. No rung uses a coupling, because there is none.

## The Four Components

The case tree below the free layer has four leaves. Each is a further deletion of one block type.

| leaf | kept | deleted | the density |
|---|---|---|---|
| Maxwell | $\mathcal L_{1,A}$ | every other row | $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ |
| Proca | free $W_\pm$ kinetic and the $W$ mass | every other row | $-\tfrac12W_{+,\imath\jmath}W_{-,\imath\jmath}+M_W^2W_{+,\imath} W_{-,\imath}$ |
| Dirac | electron kinetic and mass | every other row | $-\sum_{\imath}\bar{\tilde{Ξ}}_e\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_e)\,\vec e_{\mathrm{spt}(\imath)} - m_e\bar{\tilde{Ξ}}_e\tilde{Ξ}_e$ |
| Klein–Gordon | $h$ kinetic and mass | every other row | $\tfrac12\partial_{\imath} h\,\partial_{\imath} h-\tfrac12m_h^2h^2$ |

The four leaves are the four block types, which is why the category has four and not five: the topological block is
deleted at the free layer, and the scalar line is an inclusion rather than an identity. The Proca leaf keeps the
$W$ mass but not the $Z$ mass; the Maxwell leaf keeps the photon kinetic term but no mass; the Dirac leaf keeps one
fermion; the Klein–Gordon leaf keeps the scalar. Each leaf is a case of the free layer, and each carries its own
ledger.

The same row is reached from two directions. Maxwell is the photon-kinetic part of Electrodynamics and the
spin-1 leaf of the free layer; Proca is the massive-vector part of the electroweak sector and the spin-1 leaf with a
mass; Dirac is the fermion-kinetic part of QED and the spin-1/2 leaf; Klein–Gordon is the scalar-kinetic part of the
scalar sector and the spin-0 leaf. The two ledgers agree in each case, and the agreement is the check that the case
tree is a tree of one object and not a list of unrelated theories.

## The Case Tree and the Corners

The free layer is one branch of the case tree, and the branch has a composition with the approximation corners. The
composition is the statement that a case and an approximation can be taken in either order when the operations act on
different objects, and that the order matters when they do not.

De-gauging acts on the couplings; an approximation acts on a ratio. The two commute when the ratio is built from
quantities that de-gauging does not touch, and they do not commute when the ratio is built from a coupling. The
canonical composition is case 2, the heavy limit: the free layer with the heavy fields integrated out. Cases 3, 4 and
5 are the non-relativistic and kinematic faces: the free layer with a small velocity, a small momentum or a small
gradient. Case 6 is well defined and empty, because the Fermi constant is proportional to \(\hat g^2/M_W^2\) and the
free layer has \(g=0\). Case 8 has no expansion to compose with, because it is a parameter-only corner.

The composition is not a new case. It is the free layer read in the coordinates of an approximation, and its ledger is
the free ledger plus the approximation's fifth column, the error. The fifth column is zero for the case and non-zero
for the approximation, and the distinction is the one the reduction note insists on: a case deletes and is exact, an
approximation truncates and owes an error bar.

## The Radius

The case has a radius, and the radius is the interaction it deleted.

**Inside the radius.** The masses, the dispersion, the spin, the propagators and the free flows. These are exact for
the free theory. A measurement that needs only the masses is inside, and the free layer predicts it exactly.

**Outside the radius.** Every vertex, every loop, every cross section, every running, every anomalous moment and
every Lamb shift. The free layer is silent about them, not approximately right. A measurement that needs a vertex is
outside, and the free layer has no prediction for it.

**The boundary.** The boundary is the definition of the case, not a limitation of the calculation. The case is the
free theory; the free theory is exact; the interaction is the error of using the case for an interacting measurement.
The error is the interaction's size, not a power of a ratio, and it is not small in general.

The radius is also the answer to a common misreading. The free layer is not the \(g\to0\) limit of the Standard
Model, because that limit is massless and the free layer is massive. The free layer is the ray, and the ray is the
case. The distinction is the article's first sentence and its last.

## Five Checks

**The parameter check.** The display has nineteen parameters; the free layer has ten; the nine removed are named in
the ledger. The count closes.

**The vertex check.** The display has fifty-three vertices; the free layer has zero; every vertex is a gauge or
scalar row that the surgery deletes. The count closes.

**The block check.** The display has five blocks; the free layer has four; the topological block is deleted because
its only row is \(\theta_{\mathrm{QCD}}\). The count closes.

**The ray check.** The literal \(g\to0\) limit is massless; the ray is massive; the masses are the products \(gv\),
\(g_{\mathrm Y}v\), \(y_fv\) and \(\sqrt{\varpi_{\mathrm{cpl}}}\,v\), held fixed. The check is the mass spectrum.

**The leaf check.** The four leaves are Maxwell, Proca, Dirac and Klein–Gordon; each is a deletion of one block type;
each density is the one printed in the components table. The check is the density.

## Summary

The free layer is the branch of the Standard Model case tree obtained by deleting every vertex and every scalar
self-coupling from the five-block density and keeping the kinetic terms and the masses. The surgery keeps 29 of 49
rows, deletes all 53 vertices, keeps 10 of 20 folded rows and 10 of 19 parameters, and leaves four
block types. The vector masses survive as Proca masses because the ray takes \(v\to\infty\) with \(gv\) fixed, not
because the literal \(g\to0\) limit is taken. The four leaves are Maxwell, Proca, Dirac and Klein–Gordon, and the
radius of the case is the interaction it deleted.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal L_1,\mathcal L_{1/2},\mathcal L_0,\mathcal L_{1/2\otimes0},\mathcal L_{1,\mathrm{top}}$ | the five spin blocks of the display |
| $G_{a,\imath\jmath},F_{\imath\jmath},Z_{\imath\jmath},W_{\pm,\imath\jmath}$ | the gluon, photon, $Z$ and $W$ curvatures |
| $g_s,g,g_{\mathrm Y}$ | the strong, weak and hypercharge couplings |
| $y_f,\varpi_{\mathrm{cpl}}$ | the Yukawa and quartic couplings |
| $v$ | the vacuum expectation value |
| $M_W,M_Z,m_h,m_f$ | the vector, scalar and fermion masses |
| $\theta_W,\theta_{\mathrm{QCD}}$ | the weak and strong angles |
| $\mathcal L_{\mathrm{free}}$ | the free density of the case |

## Further Reading

- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the Standard Model density, the mass basis and the Proca propagator.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. II (Cambridge University Press, 1996), for the spontaneous breaking and the vector masses as \(gv\) and \(\sqrt{g^2+g_{\mathrm Y}^2}\,v\).
- Matthew D. Schwartz, *Quantum Field Theory and the Standard Model* (Cambridge University Press, 2014), for the five-block organisation and the free-field limits.
- Alexandre Proca, “Sur la théorie ondulatoire des électrons positifs et négatifs,” *Journal de Physique et le Radium* 7 (1936), for the massive vector equation.
- The internal note *Reducing the Complete Standard Model Density to Its Cases: The Full Expression, the Row Surgery, and the Particular Cases*, for the five-block row list and the case tree.
