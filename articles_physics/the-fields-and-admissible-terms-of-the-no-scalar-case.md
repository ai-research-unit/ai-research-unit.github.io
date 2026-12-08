# __The Fields and Admissible Terms of the No-Scalar Case: Fifteen Connections, Eight Weyl Fields and a Two-Row Display__

----> <a
href="../articles_physics_simplified/the-fields-and-admissible-terms-of-the-no-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Which fields does the case have, in which representations, and which terms at dimension four
do they admit?

**The answer.** Fifteen connections in the adjoint $\mathbf{15}$ and eight Weyl fields in
$\mathbf4\oplus\bar{\mathbf4}$, which is four Dirac fields and sixteen states. No scalar. At dimension four the
content admits four structures — the curvature square, the fermion kinetic term, the bare mass and the theta
term — of which one is declared zero and one is removed by a total-derivative condition, leaving the two-row
display. The three interaction types are $AAA$, $AAAA$ and $\bar\xi A\xi$.

**Position.** Second article of *Biquaternion Universe Primordial Model No-Scalar*. It states the content and
the census of the case and defers the census rule to [the census
rule](../articles_physics/the-census-rule-above-m-c-four-conditions-two-counting-conventions-and-the-eighteen-candidates.html)
and the writing of the two rows to *The Density and the Action*.

## The Content

**The gauge sector.** Fifteen connections $A_{a,\imath}$, $a=1,\dots,15$, in the adjoint of $\mathrm{SU}(4)$.
The adjoint is fifteen-dimensional because $4^{2}-1=15$; the fifteen are the generators' own representation,
and the structure constants $f_{abc}$ are the adjoint's. The connections are Hermitian and the field strength is

$$
F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}
+g_{4}\sum_{b,c}f_{abc}A_{b,\imath}A_{c,\jmath},
$$

the parent's, with the parent's $g_{4}$.

**The fermion sector.** Eight Weyl fields $\xi_{f}$, $f=1,\dots,8$, in two copies of
$\mathbf4\oplus\bar{\mathbf4}$. The count is worth spelling out because three numbers are in play. Eight Weyl
fields are four Dirac fields, since a Dirac field is a pair of Weyl fields of opposite chirality. Four Dirac
fields are sixteen states, since each Dirac field has two spin states and each Weyl field has one helicity
state doubled by the antiparticle. The row-$2$ summands are eight; the states are sixteen.

**Why two copies.** $\mathrm{SU}(4)$ admits one Dirac field in the fundamental as happily as four. The number
four is a declaration of the model and not a group result; the case inherits it and does not derive it. What the
group fixes is the representation — the fundamental and its conjugate — and the fact that a vector-like pair is
what a Dirac mass needs.

**The scalars.** None. Not a frozen scalar, not a constrained one, not a heavy one integrated out: the field is
absent, so its sixteen real components are absent from the field list, from the measure and from the Fock
space.

## The Representations, and What They Allow

**The product rules.** $\mathbf4\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1$ and
$\mathbf4\otimes\mathbf4=\mathbf{10}\oplus\mathbf6$. The first contains a singlet, the second does not.

**The consequence for masses.** A Dirac mass is a singlet in $\mathbf4\otimes\bar{\mathbf4}$ — the invariant
$\delta^{\alpha}{}_{\beta}$ — so it is allowed by the group and is proportional to the identity in the quartet
index: one number, the same on all four lines, and no component of the fifteen in it. A Majorana mass would need
a singlet in $\mathbf4\otimes\mathbf4$, and $\mathbf{10}\oplus\mathbf6$ has none. So the case's fermions can
have a Dirac mass and cannot have a Majorana mass, and the one Dirac mass they can have is the declared zero.

**The consequence for gauge masses.** A gauge mass term is $\sum_{a,\imath}A_{a,\imath}A_{a,\imath}$, which is
not invariant under the gauge transformation $A\mapsto A+D\alpha$: the shift contributes a term linear in $A$
that no local counterterm cancels. That is the Proca obstruction, and it is why the connection is massless
without any appeal to a symmetry-breaking pattern.

**The consequence for the scalar's absence.** The adjoint times the adjoint contains the singlet, so a scalar in
the adjoint could have coupled as $A\Xi A$; the case has no $\Xi$, so the structure is not merely forbidden but
unwritable. There is no $A\Xi\Xi$ and no $AA\Xi\Xi$ because there is no $\Xi$ to write.

## The Scalar-Free Census

**The four candidates.** At dimension four, with the field content fixed, the admissible structures are:

| structure | operator | status |
| --- | --- | --- |
| the curvature square | $\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ | admitted, written (row $1$) |
| the fermion kinetic term | $\sum_{f}\bar\xi_{f}\,i\varepsilon\!\cdot\!\mathbf{g} D\,\xi_{f}$ | admitted, written (row $2$) |
| the bare mass | $\sum_{f}\bar\xi_{f}\xi_{f}$ | admitted, canonical, declared zero |
| the theta term | $\sum_{a,\imath,\jmath}F_{a,\imath\jmath}\tilde F_{a,\imath\jmath}$ | admitted, removed by a total derivative |

**Three admissible.** The theta term is a total derivative, $\sum F\tilde F=\partial_{\imath}K_{\imath}$ with
$K$ the Chern–Simons current, so its integral depends only on the topology and it multiplies no local dynamics.
It is admitted by the group and removed by the total-derivative condition; the case counts it as a structure
and not as a term. The three that remain are the curvature square, the kinetic term and the mass.

**Two written.** The mass is canonical and is the declared zero. Declaring it zero is not deleting it: the
operator exists in the display as a structure and its coefficient is fixed to zero, which is why the fermions
are exactly massless and why the zero is renormalised multiplicatively rather than protected by a symmetry. The
case writes the two rows that have nonzero coefficients.

**What the census refuses.** The four-fermion term $(\bar\xi\xi)^{2}$ and the $F^{3}$ term are dimension six and
are not in the display; the case inherits the parent's cutoff at four. The gauge-fixing term and the ghost term
are not in the census at all: they are the promotion's, because they exist to make a path integral and not to
describe a force.

## The Group's Numbers

**The table.**

| number | value | what it is |
|---|---|---|
| $N_{c}$ | $4$ | the fundamental's dimension |
| $\dim(\text{adjoint})$ | $15$ | $N_{c}^{2}-1$: the connections |
| rank | $3$ | the maximal torus's dimension |
| roots | $12$ | the non-Cartan generators' directions |
| nonzero brackets | $80$ | the structure constants' independent entries |
| $T(\mathbf4)$ | $\tfrac12$ | the fundamental's index |
| $C_{F}$ | $\tfrac{15}{8}$ | $(N_{c}^{2}-1)/(2N_{c})$ |
| $C_{A}$ | $4$ | $N_{c}$ |
| $d^{ab}$ | nonzero | the symmetric invariant, cubic |

**What the table is for.** Every number the case's articles quote is in it: the thirty states are $2$ times the
fifteen; the colour factors of the amplitudes are $C_{F}$ and $C_{A}$; the anomaly's non-singlet part uses
$d^{ab}$; and the eighty brackets are the precession's content. A reader who has the table has the group.

**The one that is zero.** The fundamental's trace: $\operatorname{tr}t_{a}=0$ for every generator. It is what
makes the gauge anomaly cancel pairwise and what makes the $d^{ab}$ contraction the only cubic invariant. The
zero is as load-bearing as the others.

**What the table does not fix.** $N_{f}$. Four Dirac fields are a declaration and not a group number; the
$\mathrm{SU}(4)$ of the gauge sector would accept any number of vector-like copies. The case's $N_{f}=4$ is the
content's and the table is the group's.

## Chiralities and Their Cost

**The arrangement.** Eight Weyl fields in two copies of $\mathbf4\oplus\bar{\mathbf4}$: for each of the four
Dirac fields, one left-handed and one right-handed Weyl field.

**What the arrangement buys.** A Dirac mass is allowed by the group, so the declared zero is a coefficient and
not a forbidden term. A gauge anomaly cancels pairwise, because the fundamental and the antifundamental
contribute opposite traces. And the axial symmetry exists classically, because the two chiralities are
independent.

**What it costs.** The axial symmetry is anomalous, so the classical $\mathrm{U}(1)_{A}$ is not a symmetry of
the quantum theory. The cost is paid once, in *The Gauge Identity, the Anomaly and the Axioms*, and it is what
makes the theta angle removable.

**The alternative, and why it is refused.** A chiral arrangement — four left-handed Weyl fields in the
fundamental and none in the conjugate — would have a nonzero gauge anomaly and would not be a consistent theory.
The vector-like arrangement is not a convenience; it is the only consistent one for this content.

**What the chiralities do in the phase.** Below $M_{\mathrm{VR}}$, the bilinear $\bar\xi\xi$ pairs a left-handed
with a right-handed field, so the condensate needs both chiralities and breaks the axial symmetry while keeping
the vector one. That is *The Effective Theory*'s mechanism, and it begins here with the field list.

## The Field List, With and Without the Scalar

| slot | parent | case |
|---|---|---|
| connection | $60$ real components | $60$ real components |
| fermion | $8$ Weyl, $32$ real components | $8$ Weyl, $32$ real components |
| scalar | $16$ real components | absent |
| total components | $108$ | $92$ |
| states | $62$ | $46$ |

**The reading.** A Weyl field has two complex components, so four real; the eight are thirty-two. The connection
has four components per generator, so sixty. The scalar's sixteen are sixteen real. The case removes sixteen real
components from a hundred and eight.

**Why components and states are different counts.** A component is a field's degree of freedom before the
equations of motion and the constraints; a state is a physical polarisation after them. Sixty gauge components
become thirty states, thirty-two fermion components become sixteen, and the scalar's sixteen become sixteen — the
scalar has no constraint and no gauge orbit, which is why its two counts coincide. The case's $46$ is therefore
not $92/2$ and not any other halving: it is thirty plus sixteen.

**What the table's last row is for.** It is the one number that appears in every article of the category, and it
is the arithmetic the reader should be able to do from the table: $30+16=46$ against $30+16+16=62$. The component
count is the field list's; the state count is the spectrum's; and the two differ by the constraints.

## The Three Interaction Types

**From the curvature.** $AAA$ and $AAAA$. The first carries one structure constant and one derivative; the
second carries a product of two structure constants and no derivative. The eighty nonzero brackets of the
hundred and five pairs are the whole of the dynamics of these two vertices, and they are the parent's.

**From the fermion kinetic term.** $\bar\xi A\xi$, with the vertex $g_{4}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}$ in the quartet
basis. The fifteen generators are read on the sixteen-dimensional space of two quartets, and the vertex is
block-diagonal in the two copies, with $t_{a}$ on $\mathbf4$ and $-t_{a}^{*}$ on $\bar{\mathbf4}$.

**What is absent.** No $A\Xi\Xi$, no $AA\Xi\Xi$, no quartic vertex, no Yukawa vertex, no scalar–fermion vertex.
The parent's seven vertex types fall to three, and the three are exactly the ones a gauge theory with fermions
in the fundamental has.

## The Global Symmetry

**The exact flavour symmetry.** With the bare mass at zero and no Yukawa, the fermion sector has
$\mathrm{SU}(4)_{L}\times\mathrm{SU}(4)_{R}\times\mathrm{U}(1)_{V}$: independent rotations of the left and
right quartets and a common phase. The parent's Yukawa couplings break this explicitly; the case has none, so
the symmetry is a symmetry of the phase and not only of a term.

**The axial anomaly.** The singlet axial $\mathrm{U}(1)_{A}$ is anomalous: the triangle with one axial current
and two gauge currents has a nonzero coefficient, proportional to $\sum_{f}\operatorname{tr}(t_{a}t_{b})$ over
the content. The non-singlet axial $\mathrm{SU}(4)_{A}$ is not anomalous, because its generator is traceless,
$\operatorname{tr}t_{a}=0$, and the triangle coefficient is proportional to that trace. So the axial symmetry
that survives is the fifteen-dimensional one, and the singlet is broken by the anomaly to a discrete subgroup.

**What the symmetry is not.** It is not gauged, so there are no flavour gauge bosons and no flavour ghosts. It
is not the gauge group, although the two share the letter $\mathrm{SU}(4)$: the gauge group acts on the quartet
index and the flavour group acts on a copy index the case does not have — with four Dirac fields there is a
flavour $\mathrm{U}(4)$ on the four copies, and the vector-like pairing commutes with it. The distinction
matters below: the flavour symmetry is what a condensate would break, and the gauge symmetry is what is never
broken in the phase.

**Anomaly freedom of the gauge symmetry.** The cubic index of $\mathbf4\oplus\bar{\mathbf4}$ is $+1+(-1)=0$;
four copies give four times zero. The content is vector-like, so the gauge anomaly cancels exactly, and the case
needs no Wess–Zumino term and no spectator fermion. This is not an accident of the number four: any
vector-like content cancels, and only a chiral content would not.

## What the Article Does Not Do

It does not derive the census rule — the four conditions that produce the parent's nineteen structures — which
is [the census rule
article](../articles_physics/the-census-rule-above-m-c-four-conditions-two-counting-conventions-and-the-eighteen-candidates.html)'s.
It does not write the two rows, which is *The Density and the Action*'s. It does not compute the anomaly
coefficients, which is *The Gauge Identity, the Anomaly and the Axioms*'s. And it does not discuss the
promotion's gauge-fixing and ghost terms, which are *The Promotion*'s.

## Checks

1. Fifteen connections in the adjoint; $4^{2}-1=15$.
2. Eight Weyl fields in $2\times(\mathbf4\oplus\bar{\mathbf4})$; four Dirac; sixteen states.
3. $\mathbf4\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1$: a Dirac mass exists and is one number.
4. $\mathbf4\otimes\mathbf4=\mathbf{10}\oplus\mathbf6$: no Majorana mass.
5. The Proca obstruction forbids a gauge mass; the connection is massless without breaking.
6. Four scalar-free structures; three admissible; two written.
7. The theta term is a total derivative and multiplies no local dynamics.
8. The bare mass is admitted, canonical and declared zero; the zero is not protected by a symmetry.
9. Three interaction types: $AAA$, $AAAA$, $\bar\xi A\xi$; no scalar vertex of any kind.
10. Cubic index $+1-1=0$: the gauge anomaly cancels; $\operatorname{tr}t_{a}=0$: the non-singlet axial anomaly
    cancels.

## Summary

The case's content is fifteen connections in the adjoint and eight Weyl fields in $\mathbf4\oplus\bar{\mathbf4}$
— four Dirac, sixteen states — with no scalar of any kind. The representations allow a Dirac mass and forbid a
Majorana mass and a gauge mass; the case declares the Dirac mass zero, which is a value and not a protection.
The scalar-free census leaves four structures, of which the theta term is removed by a total derivative and the
bare mass is set to zero, so the display is two rows and the interaction types are three. The gauge symmetry is
vector-like and anomaly-free; the flavour symmetry $\mathrm{SU}(4)_{L}\times\mathrm{SU}(4)_{R}\times \mathrm{U}(1)_{V}$
is exact, and only its singlet axial part is anomalous.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbf{15}$ | the adjoint of $\mathrm{SU}(4)$, the connections' representation |
| $\mathbf4\oplus\bar{\mathbf4}$ | the fermion's representation, one Dirac field per copy |
| $f=1,\dots,8$ | the Weyl index; $16$ states |
| $\bar\xi\xi$ | the Dirac mass structure, admitted and declared zero |
| $F\tilde F$ | the theta structure, a total derivative |
| $AAA$, $AAAA$, $\bar\xi A\xi$ | the three interaction types |

## Further Reading

- [The Content Above $M_{\mathrm{VR}}$: Fifteen Connections, Eight Weyl Fields and One Hermitian Scalar](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html). The parent's content, of which this is a subset.
- [The Eight Weyl Fields Above $M_{\mathrm{VR}}$: Vector-Like by Pairing, Massless by Assumption, Anomaly-Free by Counting](the-eight-weyl-fields-above-m-c.html). The fermion count.
- [Classification of the Fermions in the Primordial Model: Eight Weyl Fields, Four Dirac Fermions, Closed Under $C$ and $CP$](classification-of-the-fermions-in-the-primordial-model-eight-weyl-fields-closed-under-c-and-cp.html). The discrete symmetries of the content.
- [The Census Rule Above $M_{\mathrm{VR}}$: Four Conditions, Two Counting Conventions and the Eighteen Candidates](the-census-rule-above-m-c-four-conditions-two-counting-conventions-and-the-eighteen-candidates.html). How the structures are admitted.
- [The Density and the Action of the No-Scalar Case: The Two-Row Display, One Coupling and No Scalar](the-density-and-the-action-of-the-no-scalar-case.html). What the two rows are.
