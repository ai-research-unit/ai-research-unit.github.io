# __The Fields and Admissible Terms of Electrodynamics: The Photon, the Charged Fermions, and the Dimension-Four List__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-fields-and-admissible-terms-of-electrodynamics_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** The fields slot of *Biquaternion Universe Quantum Electrodynamics*. It fixes the content, the
representation and the terms allowed at dimension four. It is the first filter the category applies, and every later
slot reads only what survives it.

**The claim.** The category has one massless vector, the photon; one Dirac field per charged fermion; and, if the
scalar is kept, one charged complex singlet. The gauge group is $U(1)_{\mathrm{em}}$, every representation is
one-dimensional, and the charge is the representation's label. At dimension four the list is six structures long, and
the short list is the category's content.

**The answer.**

$$
\boxed{\;
\mathcal L^{(4)}=-\tfrac14 F_{\imath\jmath}F_{\imath\jmath}
+\sum_{f\in\mathrm{ch}}-\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)}
-\sum_{f\in\mathrm{ch}}m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f
+\bigl[(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)-m_0^{2}\Xi^{\natural}\Xi
-\tfrac{\varpi_{\mathrm{cpl}}}{4}\bigl(\mathrm{Sc}(\Xi^{\natural}\Xi)\bigr)^{2}\bigr]
\;}
$$

with $D_{\imath}=\partial_{\imath}+2\pi ieA_{\imath}$ the one covariant derivative and $e$ the one charge.

**What it does not do.** It does not write the coefficients into an action, and it does not vary anything. The
density slot does both. This article states what may appear and why nothing else may.

## The Content

| field | spin | mass | charge | on-shell states |
|---|---|---|---|---|
| photon $A_{\imath}$ | $1$ | $0$ | $0$ | two, transverse |
| fermion $\tilde{Ξ}_f$ | $\tfrac12$ | $m_f$ | $eQ_f$ | two, the two helicities |
| scalar $\Xi$ (optional) | $0$ | $m_0$ | $e$ | two, particle and antiparticle |

The photon is the Maxwell field and not the Proca field: no $A_{\imath} A_{\imath}$ term is admitted, so the masslessness is the
absence of a row and not the tuning of a coefficient. The fermions are Dirac fields, one per charged species. The
scalar is a complex singlet, kept because the abelian sector can carry it and because the projection of the Standard
Model's scalar doublet onto its charged component is a singlet. There is no $\mathrm{SU}(2)$ doublet, no colour
triplet, no generation matrix, no Yukawa coupling and no right-handed neutrino.

**What the content is not.** It is not the Standard Model's content with names deleted. The projection that produces
this category keeps one unbroken abelian factor and the fields charged under it, and deletes everything the factor
does not see. [Electromagnetism as a Particular Case of the SMEFT Lagrangian](electromagnetism-as-a-particular-case-of-the-smeft-lagrangian-the-projection-the-decoupling-and-the-boundary-of-the-category.html)
performs the deletion row by row and counts the survivors; this article takes the survivors as its content and asks
what they may write.

## The Group and the Representation

The group is $U(1)_{\mathrm{em}}$. Its irreducible representations are one-dimensional, and a representation is a
single rational number in units of the charge quantum: the field of charge $Q_f$ transforms as
$\tilde{Ξ}_f\mapsto e^{2\pi iQ_f\theta}\tilde{Ξ}_f$ under the phase $e^{2\pi i\theta}$. There is no multiplet, no
off-diagonal generator and no mixing of species.

**Three consequences, once.** The structure constants vanish, so there is no adjoint representation and no adjoint
trace; the field strength is $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$ with no commutator; and the gauge
field is neutral, so the photon does not carry the charge it mediates. Every later count in the category is a
consequence of these three lines, and [The Census Rule of Electrodynamics](the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list.html)
turns them into a counting rule.

**Why the photon is in the same list as the fermions.** The photon is the connection of the factor and the fermions
are its charged modules. The connection is not a module: it has no charge and no mass, and it enters the density only
through its curvature. A reader who looks for the photon's mass row will not find one, and [The Photon as the Unbroken Mixture](the-photon-as-the-unbroken-mixture.html)
states the other half of the same fact, that the photon of this category is a mixture of neutral connections of a
larger group before the projection.

## The Dimension-Four List

Six structures, counted once each.

**The curvature.** $F_{\imath\jmath}F_{\imath\jmath}$ is one structure. Its coefficient is fixed by the normalisation of $A_{\imath}$,
so it carries no parameter: the residue of the field rescaling is the charge, and the charge is counted at the vertex.
The $-$ sign in front is the choice that makes the energy positive.

**The fermion kinetic term.** $-\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)}$ is one structure per species, and the derivative
contains the charge. Its coefficient is fixed by the normalisation of $\tilde{Ξ}_f$. Expanding the derivative separates
the free kinetic term from the vertex,
$$
-\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)}
=-\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)}
-2\pi ei\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,A_{\imath} Q_f\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\imath)} ,
$$
and the second term is the whole interaction of the category. The equality of the charge in the derivative and the
charge in the vertex is not an assumption: it is what one derivative with one coefficient means, and
[The Density and the Action of Electrodynamics](the-density-and-the-action-of-electrodynamics.html) states it as the
minimal-coupling theorem.

**The fermion mass.** $\bar{\tilde{Ξ}}_f\tilde{Ξ}_f$ is one structure per species, with coefficient $m_f$. Nine charged species
give nine masses. The mass is the only term that pairs the two values, and it is the reason the free fermion's
two helicities are not separately conserved.

**The scalar terms.** Three structures: the kinetic $(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)$, the mass $\Xi^{\natural}\Xi$, and
the quartic $\bigl(\mathrm{Sc}(\Xi^{\natural}\Xi)\bigr)^{2}$. The quartic is written with the scalar part because the
singlet's only invariant quartic is the square of its norm. Two parameters, $m_0$ and $\varpi_{\mathrm{cpl}}$.

**The count.** Six structures for one fermion species, and $2N_f+4$ structures for $N_f$ species with the scalar
kept: one curvature, $N_f$ kinetic terms, $N_f$ masses, three scalar terms. The parameters are $N_f$ masses, $m_0$,
$\varpi_{\mathrm{cpl}}$ and the charge $e$: $N_f+3$ numbers, twelve when $N_f=9$ and the scalar is kept, of which ten
survive the projection's rotation. [The Complete Action of Electrodynamics](the-complete-action-of-electrodynamics-the-integral-of-the-density.html)
integrates the list.

## The Charge Table

The charges are the projection's and the table is fixed once the hypercharges are.

| species | $Q_f$ | the rows |
|---|---|---|
| $u,c,t$ | $+\tfrac23$ | kinetic and mass, one per flavour |
| $d,s,b$ | $-\tfrac13$ | kinetic and mass, one per flavour |
| $e,\mu,\tau$ | $-1$ | kinetic and mass, one per flavour |
| $\nu_e,\nu_\mu,\nu_\tau$ | $0$ | none: the photon does not see them |

**What the table fixes.** The proton is $uud$, so its charge is $\tfrac23+\tfrac23-\tfrac13=+1$; the neutron is
$udd$, so $\tfrac23-\tfrac13-\tfrac13=0$; the hydrogen atom is neutral because $-1$ cancels $+1$. The composite
charges are sums of three entries, and the neutrality of matter is the same table read twice.

**What the table does not fix.** It does not fix the masses: the entry depends on the charge class and not on the
flavour, so $u$, $c$ and $t$ share $+\tfrac23$ and differ only in $m_f$. It does not fix $e$'s value, which is the
measurement's, and it does not admit a flavour-changing coupling, because $Q$ is diagonal and the photon is neutral.
[The QED Piece](the-qed-piece-one-charge-matrix-and-the-charge-table-it-fixes.html) reads the same table from the
Standard Model's side.

## The Forbidden Terms

The terms the category cannot write, with the reason for each. The distinction between *forbidden by the group* and
*forbidden by the truncation* is the boundary of the category, and it is a theorem rather than a taste.

**By the group.**

- **The $AA$ vertex.** The abelian structure constants vanish, so no term cubic or quartic in $A_{\imath}$ alone is gauge
  invariant. There is no gauge self-coupling, and the Maxwell equation is linear in $A_{\imath}$.
- **$F^{3}$.** The trace of a product of three abelian field strengths vanishes, and in four dimensions the only
  gauge-invariant four-form built from $F$ alone is $F\wedge F$.
- **A photon mass $A_{\imath} A_{\imath}$.** It breaks the local phase and would make the longitudinal mode physical.
- **A separate axial coupling.** A parity-odd vertex requires the axial current to be gauged, and
  $U(1)_{\mathrm{em}}$ is vector-like.

**By the truncation.**

- **$F^{4}$ and $(F\tilde F)^{2}$.** Dimension eight. They are the Euler–Heisenberg structures, loop-induced, and
  [The Electrodynamic Effective Theory](the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html)
  computes their coefficients.
- **The four-fermion operators.** Dimension six.
- **$\bar{\tilde{Ξ}}S_{\imath\jmath}F_{\imath\jmath}\tilde{Ξ}$.** Dimension five; it is the anomalous magnetic moment's operator and its
  coefficient is a loop effect.
- **The scalar's $\Xi^{6}$ and $|\Xi|^{6}$.** Dimension six.

**The one term that is neither.** $F\tilde F$ is gauge invariant, Lorentz invariant and dimension four, so the group
does not forbid it. It is a total derivative, $\sum_{\imath}\partial_{\imath}(\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath} F_{\rho\sigma})$, so it
contributes nothing to the equations of motion in a topologically trivial sector. Its coefficient is the $\theta$
angle, which the projection omits, and the omission is recorded rather than denied; the corpus states the same
omission in [The Electromagnetic Projection](the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html).

## The Ledger

Read against the display's rows, the category keeps twenty:

$$
20=1+9+1+9 ,
$$

the curvature, the nine charged kinetic terms, the one abelian vertex and the nine charged masses. The parameters
are ten: nine masses and one charge, with the $\theta$ angle omitted; the two scalar parameters are counted only when
the scalar is kept, and then the ledger is the one [De-Gauging](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html)
reads from the other side.

**The rows that do not survive, by reason.** The colour rows go with the colour group; the weak rows go with the
doublet; the Higgs rows go with the doublet's second component; the Yukawa rows go with the doublet; the ghost rows go
with the non-abelian fixing, of which the abelian sector needs none; the four-fermion rows are dimension six; and the
gravitational row is not in the display at all. Each absence is a theorem about the projection, and the article that
would have carried it is named in [The Electromagnetism as a Particular Case](electromagnetism-as-a-particular-case-of-the-smeft-lagrangian-the-projection-the-decoupling-and-the-boundary-of-the-category.html)'s
table of absences.

## The Engineering Dimensions

Every step below is a count of powers of length, and the count begins with the fields. The table is the one the
census rule reads, and it is worth seeing once in the category itself.

| object | dimension | consequence |
|---|---|---|
| $A_{\imath}$ | $1$ | only $F^{2}$ reaches four; $A^{2}$ is two, $A^{4}$ is four but not invariant |
| $\tilde{Ξ}_f$ | $\tfrac32$ | a bilinear is three, so exactly one derivative or one mass is available |
| $\Xi$ | $1$ | a bilinear is two, so two derivatives or a squared mass; a quartic is four |
| $\partial_{\imath}$ | $1$ | each derivative spends one unit |
| $F_{\imath\jmath}$ | $2$ | two of them make four, and no more fit |

**Why the fermion is the awkward one.** Its dimension is a half-integer, so no product of fermion bilinears alone can
reach four: $(\bar{\tilde{Ξ}}\tilde{Ξ})^{2}$ is six and $(i\bar{\tilde{Ξ}}\,\vec e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)})^{2}$ is six. The fermion can only appear in
pairs $\bar{\tilde{Ξ}}\ldots\tilde{Ξ}$, and the ellipsis must have dimension one — one derivative, one mass, or one power of a
scalar. That is the structural reason the fermion's list is two rows long and not more, and the reason the four-fermion
operators sit at dimension six rather than four.

**Why the photon has one row.** Its dimension is one and its index is one. To make a scalar, the index must be
contracted with another index, and the only objects carrying one are $\partial_{\imath}$ and $A_{\imath}$. The first
gives $A^{2}$ at dimension two (a mass) and $A\partial A$ at dimension three (gauge dependent); the second derivative
gives $F^{2}$ at four. Since $A_{\imath}$ enters the matter sector only through the product
$2\pi eA_{\imath}$, whose dimension is one, the same count applies to the interaction: one curvature squared
and nothing else.

**What the count forecloses before any symmetry argument.** $A^{3}$ is dimension three, $A^{5}$ is five, and there
is no dimension-three or dimension-five scalar built from $A_{\imath}$ alone with a free index contracted properly
except through $F$ or $\partial\cdot A$. The group argument then removes what the count allowed, and the two filters
— dimension and gauge — are applied in that order in the census rule.

## The Vertex, Expanded Twice

The one interaction of the category is the derivative's expansion, and expanding it twice is worth doing because the
second expansion is the seagull and the seagull is where a naive count goes wrong.

**The first expansion.** With $D_{\imath}=\partial_{\imath}+2\pi ieA_{\imath}$ and the charge matrix inserted,

$$
-\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)}
=-\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)}
-2\pi ei\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,A_{\imath} Q_f\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\imath)} ,
$$

so the vertex's coefficient is $2\pi eQ_f$, and its sign is fixed by the sign inside the derivative. The
vertex is a three-point structure: one photon, one fermion, one antifermion.

**The second expansion: the scalar.** For the scalar the derivative is the same, but its square contributes two
structures rather than one:

$$
(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)
=(\partial_{\imath}\Xi)^{\natural}(\partial_{\imath}\Xi)
+2\pi eA_{\imath}\bigl[\Xi^{\natural}i\overleftrightarrow{\partial}_{\imath}\Xi\bigr]
+\Bigl(2\pi e\Bigr)^{2}A_{\imath} A_{\imath}\,\Xi^{\natural}\Xi ,
$$

with $\Xi^{\natural}i\overleftrightarrow{\partial}_{\imath}\Xi=\Xi^{\natural}i\partial_{\imath}\Xi-(\partial_{\imath} \Xi^{\natural})i\Xi$.
The middle term is the scalar's three-point vertex, with a momentum factor where the fermion's
has none; the last is the **seagull**, a four-point structure with two photons and no derivative.

**Why the seagull is not a new row.** It is the second-order term of one expansion, so its coefficient is fixed by the
vertex's: there is no independent parameter. A reader who counts it as a separate structure with its own coefficient
has counted the Taylor series' second term as a new function.

**Why the fermion has no seagull.** The fermion's vertex carries no momentum factor, so the second-order term is
$\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}\mathbf{g}_{\imath} A_{\imath}\sum_{\jmath}\varepsilon_{\jmath}\mathbf{g}_{\jmath} A_{\jmath}\tilde{Ξ}$, which is dimension six and is not part of the dimension-four list. The asymmetry
between the two matter carriers is the same asymmetry that gave the scalar three slots and the fermion two.

## The Composites

The table above lists the charges by species. The composite arithmetic is worth one display because it is the check
that the entries are consistent with the bound states the theory is supposed to describe.

| hadron | content | the sum | charge |
|---|---|---|---|
| proton | $uud$ | $\tfrac23+\tfrac23-\tfrac13$ | $+1$ |
| neutron | $udd$ | $\tfrac23-\tfrac13-\tfrac13$ | $0$ |
| $\pi_{+}$ | $u\bar d$ | $\tfrac23+\tfrac13$ | $+1$ |
| $K_{+}$ | $u\bar s$ | $\tfrac23+\tfrac13$ | $+1$ |
| $\Delta^{++}$ | $uuu$ | $3\cdot\tfrac23$ | $+2$ |

**What the table establishes.** The charge of a bound state is the sum of its constituents' entries, with an
antiquark's entry the negative of its quark's. That is the statement that the charge is additive, which is the
statement that the gauge group is abelian: a non-abelian charge would not add, because the generators would not
commute.

**What the table does not establish.** It does not establish that the bound states exist. The category has no confining
dynamics — the photon's coupling is weak at low energy and there is no colour — so the proton is a state of a
different category, and the table is a consistency check on the charges and not a derivation of the spectrum.

**The neutrality of matter.** A hydrogen atom is $uud$ plus an electron: $+1-1=0$. A neutron is neutral by the same
arithmetic. The two facts are one fact read twice, and it is the reason the photon's masslessness is compatible with
the existence of neutral bulk matter: a massive photon would give the atom a residual long-range interaction, and the
measurement of that interaction's absence is the measurement of the photon's mass.

## The Row Conventions

The same twenty rows can be counted as structures or as diagram rows, and the difference between the two counts is a
bookkeeping statement about what a row is.

**From the display.** Twenty rows survive the projection: $1$ curvature, $9$ charged kinetic terms, $1$ abelian
vertex, $9$ charged masses. The parameters are ten: nine masses and the charge. The $\theta$ angle is omitted, the two
scalar parameters are dropped with the scalar, and the ghost, colour, weak, Yukawa and four-fermion rows are gone with
the structures that carried them.

**From the category's density.** The same content written with the scalar kept is $2N_f+4=22$ structures and
$N_f+3=12$ parameters; with the scalar dropped and the vertex counted as a row it is $1+18+1=20$ rows and $10$
parameters. The two routes agree because the category's density is the display's projection, and the census rule is
the arithmetic that shows it.

**Why the vertex is a row in one count and a piece of a row in the other.** In the density the vertex is the kinetic
term's expansion and carries no independent coefficient; in the display it is printed separately because the diagram
slot needs a line to point at. A count of *structures* therefore gives $2N_f+4$, and a count of *diagram rows* gives
$2N_f+2$. Both are correct counts of different things, and the corpus prints both so that a reader can check either.

**The residual check.** The parameter count is the sharper of the two. Whatever the row convention, the parameters are
ten after the projection, and ten is $9$ masses plus $1$ charge. A count that gave eleven would have admitted a
parameter the projection does not, and a count that gave nine would have lost a mass.

## What the Free Layer Deletes

The free layer is the same content with the charge set to zero, and the deletion is worth stating because it fixes what
the category is.

**One number.** Setting $e=0$ removes the vertex, the current and the covariant derivative's second term, and leaves
the Maxwell and Dirac kinetic terms, the masses and the scalar's three. The rows that remain are the same rows; the
coefficients are the same coefficients; the only thing that changes is that $A_{\imath}$ no longer appears anywhere
except in its own curvature.

**What survives the deletion.** The photon, the fermions, the scalar, the nine masses, the scalar's two parameters and
the free field equations. The free layer therefore has a photon and no charged particle, which is why it is called free
and not neutral: a neutral particle would be one the photon does not see, and a free layer is one where the photon
sees nothing at all.

**What does not survive.** The vertex, the source, the running, the anomalous magnetic moment, the vacuum polarisation,
the Euler–Heisenberg term and every cross section. All of them are proportional to a positive power of $e$, so all of
them vanish exactly at $e=0$.

**Why the deletion is not a limit.** The projection's charge is bounded by the couplings it is made of,
$e=g g_{\mathrm Y}/\sqrt{g^{2}+g_{\mathrm Y}^{2}}\le\min(g,g_{\mathrm Y})$, so a limit that sends the couplings to
zero sends $e$ to zero with them and deletes the gauge sector as well. The free layer is reached by deleting the vertex
and not by taking a limit, and [De-Gauging](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html)
states the complementarity: the two layers' row sets are disjoint in content and equal in cardinality.

## Checks

1. The content. One vector, $N_f$ Dirac fields, one optional scalar; no other field.
2. The photon mass. No $A_{\imath} A_{\imath}$ term, so the masslessness is structural.
3. The group. $U(1)_{\mathrm{em}}$, all representations one-dimensional.
4. The structure constants. Zero, so no adjoint and no self-coupling.
5. The dimension-four list. Six structures for one species.
6. The parameter count. $N_f+3$; twelve for $N_f=9$ with the scalar, ten after the rotation.
7. The charge table. $+\tfrac23$, $-\tfrac13$, $-1$, $0$.
8. The proton. $\tfrac23+\tfrac23-\tfrac13=+1$.
9. The neutron. $\tfrac23-\tfrac13-\tfrac13=0$.
10. The vertex. One, from expanding the one derivative.
11. $F\tilde F$. Dimension four, a total derivative, coefficient $\theta$ omitted.
12. The ledger. Twenty rows, $1+9+1+9$.
13. The dimensions. $[A]=1$, $[\tilde{Ξ}]=\tfrac32$, $[\Xi]=1$, $[F]=2$; every row totals four.
14. The seagull. Coefficient $(2\pi e)^{2}$, fixed by the vertex's; no independent parameter.
15. The composites. $uud\to+1$, $udd\to0$, $\Delta^{++}\to+2$, $u\bar d\to+1$.
16. The free layer. $e=0$ deletes every $e$-odd row and keeps the twenty-row skeleton's free half.

## Summary

The content is one massless vector, the charged Dirac fields and an optional charged singlet. The group is
$U(1)_{\mathrm{em}}$; every representation is one-dimensional; the charge is the label; and the vanishing structure
constants remove the adjoint, the self-coupling and the $AA$ vertex in one stroke.

The dimension-four list is the curvature, one kinetic term and one mass per species, and three scalar terms. It is
$2N_f+4$ structures carrying $N_f+3$ parameters, twelve in the projected content before the rotation and ten after it.
The charge enters once, in the one covariant derivative, and the vertex is the derivative expanded.

$F\tilde F$ is not forbidden; it is a total derivative whose coefficient is the omitted $\theta$. $F^{4}$,
$(F\tilde F)^{2}$, the four-fermion operators and the magnetic-moment operator are dimension five, six and eight, and
belong to the effective theory. Twenty rows of the display survive, and every absence has a named reason.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A_{\imath}$ | the photon, the connection of $U(1)_{\mathrm{em}}$ |
| $F_{\imath\jmath}$ | $\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$, the abelian curvature |
| $\tilde{Ξ}_f$ | the Dirac field of charged species $f$ |
| $\Xi$ | the optional charged complex scalar |
| $Q_f$ | the charge of species $f$ in units of the elementary charge $e$ |
| $e$ | the one charge; the electron is $Q=-1$ |
| $D_{\imath}$ | $\partial_{\imath}+2\pi ieA_{\imath}$ |
| $N_f$ | the number of charged fermion species, nine in the projection |
| $\varpi_{\mathrm{cpl}}$ | the scalar quartic coupling |
| $\theta$ | the coefficient of $F\tilde F$, omitted by the projection |

## Further Reading

- [The Census Rule of Electrodynamics](the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list.html). The counting rule that produces the six structures.
- [The Completeness of the Abelian List](the-completeness-of-the-abelian-list-why-no-other-dimension-four-piece-exists.html). Why the six are all.
- [The Density and the Action of Electrodynamics](the-density-and-the-action-of-electrodynamics.html). The coefficients written into a density.
- [The Complete Action of Electrodynamics](the-complete-action-of-electrodynamics-the-integral-of-the-density.html). The density integrated.
- [The Photon as the Unbroken Mixture](the-photon-as-the-unbroken-mixture.html). Where the photon comes from before the projection.
- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html). The curvature in the algebra, with its two invariants.
- [The Minimal Coupling of the Biquaternion Dirac Field](the-minimal-coupling-in-biquaternionic-form.html). The derivative, derived rather than assumed.
- [The QED Piece](the-qed-piece-one-charge-matrix-and-the-charge-table-it-fixes.html). The same table from the Standard Model's side.
- [The Fields and Admissible Terms of the Free Layer](the-fields-and-admissible-terms-of-the-free-layer.html). The same slot with the charge set to zero.
- [The Electromagnetic Projection](the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html). The move that produces the content.
