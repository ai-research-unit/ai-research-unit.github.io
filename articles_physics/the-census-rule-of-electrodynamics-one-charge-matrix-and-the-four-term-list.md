# __The Census Rule of Electrodynamics: One Charge Matrix and the Four-Term List__

----> <a href="../articles_physics_simplified/the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The fields slot ends with a list of twenty rows and ten parameters. Where does the list come from,
and why can it not be longer? The answer is a counting rule of four steps, and the rule is the one the three model
categories use; what changes here is only the content it is applied to — one abelian generator instead of a
semi-simple group.

**The claim.** The rule runs *content → slots → structures → parameters*. The content fixes which fields exist; each
field contributes the slots its spin allows at dimension four; each slot is filled by the unique gauge-invariant
structure it admits; each structure carries one coefficient, except the curvature, whose coefficient is the field's
normalisation. For $N_f$ charged Dirac species and one optional charged scalar the rule gives

$$
\boxed{\;
N_{\mathrm{rows}}=1+2N_f+3,\qquad N_{\mathrm{par}}=1+N_f+2,
\qquad\text{and with }N_f=9:\quad 22\ \text{structures},\ 12\ \text{parameters},\ 10\ \text{after the projection.}
\;}
$$

**Why the rule is not a mnemonic.** A count is a mnemonic when it is a list learned by heart. This count is a
procedure: every row of the list is produced by a step, and every step is forced by one of four requirements —
locality, invariance under the algebra's Lorentz action, invariance under the abelian phase, and dimension four. The
rule applied to a different content gives a different list, and the article closes by computing two other contents to
show that the procedure, and not the number, is what is asserted.

**What it does not do.** It does not prove that no eighth structure exists; that is the next article's proof, and this
one takes each slot's uniqueness as an assumption, flagged where it is used. It does not count the tower above
dimension four — the effective theory's truncation is a choice of order, not a theorem — and it does not fix the
values of the coefficients it counts. A census counts citizens; it does not weigh them.

**Standing.** The conventions are those of *Algebra and Element Conventions* and *Frame and Metric Conventions*: the
metric is $\delta_{\imath\jmath}$ with four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the charge is $e$
with $e^{2}=\alpha_u=1/861.023$, and $h$ enters only through the angle $\theta=2\pi S$.

## The Rule in Four Steps

### Step one: the content

The content is the projection's output, stated once in
[The Electromagnetic Projection](the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html):
one massless vector — the photon — the nine charged Dirac species of the display's three families, the three neutral
neutrinos, and an optional charged scalar that the abelian sector may carry and does not have to. The neutrinos are
content too, and their charge is zero; the rule will count nothing for them, and that zero is a result and not an
omission.

The content is not chosen here. A reader who changes it changes the output, which is the point of stating the rule
before the count.

### Step two: the slots

A slot is a *kind* of term that a given spin can support at dimension four. The slots are read off the engineering
dimensions of the fields:

| field | engineering dimension | the slots at dimension four |
|---|---|---|
| $A_{\imath}$, the connection | $1$ | one: $F^{2}$, built from two derivatives of $A$ |
| $\tilde{Ξ}$, Dirac | $\tfrac32$ | two: $-i\bar{\tilde{Ξ}}\,\mathbf{D}_{\partial}\tilde{Ξ}$, and $\bar{\tilde{Ξ}}\tilde{Ξ}$ with a coefficient of dimension one |
| $\Xi$, scalar | $1$ | three: $(D\Xi)^{\natural}(D\Xi)$, $\Xi^{\natural}\Xi$ with a squared coefficient, $(\Xi^{\natural}\Xi)^{2}$ |

The counting is arithmetic. A term of dimension four is a product of fields and derivatives whose dimensions sum to
four, a derivative carrying one. For the connection, $A$ has dimension one, so $A^{2}$ has dimension two and $A^{4}$
dimension four; $F^{2}$ has dimension four because $F=\partial A-\partial A$ and each derivative contributes one. For
the fermion, $\tilde{Ξ}$ has dimension $\tfrac32$, so a bilinear is dimension three and needs exactly one derivative — or
one mass — to reach four. For the scalar, $\Xi$ has dimension one, so a bilinear is dimension two and needs two
derivatives or two masses, and a quartic is dimension four with no derivative at all.

**Why the connection has only one slot.** $A^{2}$ is dimension two, and a dimension-two term for a vector is a mass,
which gauge invariance forbids — this is the article's first use of uniqueness: the only dimension-two invariant
built from $A$ alone is $A_{\imath} A_{\imath}$, and the shift $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\alpha$ moves it by
a term no boundary condition removes. $A^{3}$ is dimension three; $A^{4}$ is dimension four and not invariant,
because the shift produces cubic and quartic terms in $\partial\alpha$. So the vector's only dimension-four slot is
the curvature squared, and the slot is one.

**Why the scalar has three and not two.** The kinetic and the mass slots every scalar has. The quartic is the third,
and it exists because four scalars can be contracted into a singlet with no derivative. A fermion has no quartic at
dimension four: four fermions make dimension six. That is the whole of the asymmetry between the two matter carriers,
and it is why the scalar's presence changes the parameter count by two — its mass and its quartic — and the row count
by three.

### Step three: the structures

Each slot is filled by the unique invariant it admits, with the charge matrix inserted where the field is charged.

**The curvature.** $F_{\imath\jmath}F_{\imath\jmath}$ is the only invariant square: two antisymmetric objects with both
indices contracted give a scalar, and the other contraction, $\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath} F_{\rho\sigma}$,
is the total derivative the completeness article removes.

**The fermion's kinetic term.** $+\sum_{\imath}i\bar{\tilde{Ξ}}\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)}$ with
$D_{\imath}=\partial_{\imath}+i e QA_{\imath}$. The charge enters here, once per species, as an eigenvalue of $Q$ —
the only place in the list where the matrix is read as a matrix.

**The fermion's mass.** $\bar{\tilde{Ξ}}\tilde{Ξ}$, coefficient $m_fc$. There is one such structure per species, because the other
bilinear, $-i\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z$, is removed by a chiral rotation: multiplying the left and right halves by opposite
phases changes it by a total derivative and leaves the kinetic term invariant, so it is a field redefinition and not a
parameter.

**The scalar's three.** $(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)$ with the same covariant derivative,
$\Xi^{\natural}\Xi$ with coefficient $\mu^{2}$, and $(\mathrm{Sc}\,\Xi^{\natural}\Xi)^{2}$ with coefficient
$\lambda$. The two quartic contractions, $(\Xi^{\natural}\Xi)^{2}$ and $\Xi^{\natural}\Xi\,\Xi^{\natural}\Xi$, are one
structure by the algebra's composition: the second is the first with the trace written twice, and the difference is a
total derivative of a singlet.

**The vertex.** The vertex is not a fifth kind. It is the kinetic term's expansion: writing
$D_{\imath}=\partial_{\imath}+i e QA_{\imath}$ and multiplying out gives the free kinetic term plus one term linear in
$A$. The rule counts the vertex separately because the diagram slot needs it separately, and the count of *structures*
does not change: the vertex's coefficient is the charge the kinetic term already carries.

### Step four: the parameters

Each structure carries one coefficient, and the coefficients are the parameters. The curvature's is not free: it is
fixed by the normalisation of $A$, which is fixed in turn by the statement that the field's canonical momentum is the
electric field. That leaves

$$
N_{\mathrm{par}}=\underbrace{1}_{e}+\underbrace{N_f}_{\text{masses}}+\underbrace{2}_{\imath^{2},\lambda},
$$

and for $N_f=9$ the number is twelve.

**The projection's arithmetic.** The rotation that removes the weak mixing angle acts on the parameter list and leaves
ten: the nine masses and the charge, with the scalar's two gone because the projection deletes the scalar's sector.
The structure count for the same content is $1+18+3=22$ before the projection, and the display's twenty rows are that
count with the scalar dropped and the vertex written on its own line:

$$
1\ (\text{curvature})+9\ (\text{kinetic})+9\ (\text{mass})+1\ (\text{vertex})=20 .
$$

The two counts agree because they count different things: $22$ counts structures and includes the scalar's three;
$20$ counts display rows, has no scalar row, and does count the vertex. A reader who finds the numbers disagreeing
has compared a structure count with a row count.

## The One Charge Matrix

The charge matrix is diagonal in the species basis:

$$
Q=\mathrm{diag}\Bigl(\underbrace{\tfrac23,\tfrac23,\tfrac23}_{u,c,t};\,
\underbrace{-\tfrac13,-\tfrac13,-\tfrac13}_{d,s,b};\,
\underbrace{-1,-1,-1}_{e,\imath,\tau}\Bigr),
$$

with the three neutrinos absent because their entry is zero. The matrix is diagonal, and that is the whole of the
category's flavour structure: no mixing matrix, no phase, no flavour-changing photon vertex, and no off-diagonal
entry that a loop could generate — a diagonal matrix commutes with itself, and the photon couples to the diagonal
combination only.

**Why the entries are what they are.** They are the electric charges in units of $e$, read off the display's
charge table: the up-type quarks at $+\tfrac23$, the down-type at $-\tfrac13$, the charged leptons at $-1$. The three
copies of each entry are the three families, and the repetition is the statement that the photon cannot tell the
families apart.

**The two sums.** Two invariants of the matrix are used by later articles, and they are computed once here:

$$
\sum_f Q_f^{2}
=\underbrace{3\cdot\tfrac49}_{u,c,t}+\underbrace{3\cdot\tfrac19}_{d,s,b}+\underbrace{3\cdot1}_{e,\imath,\tau}
=\tfrac43+\tfrac13+3=\tfrac{14}{3},
$$

$$
\sum_f Q_f^{4}
=\underbrace{3\cdot\tfrac{16}{81}}_{u,c,t}+\underbrace{3\cdot\tfrac1{81}}_{d,s,b}+\underbrace{3\cdot1}_{e,\imath,\tau}
=\tfrac{48}{81}+\tfrac{3}{81}+3=\tfrac{51}{81}+\tfrac{243}{81}=\tfrac{98}{27}.
$$

The first is the running's weight: each species contributes $-\tfrac43$ times its charge squared, so the fermion
block of the coefficient is $-\tfrac43\cdot\tfrac{14}{3}=-\tfrac{56}{9}$, and the scalar block, if the scalar is kept
at unit charge, adds $-\tfrac13$. The second is the effective theory's weight: the Euler–Heisenberg coefficient is
proportional to $\sum Q^{4}$, and the proportionality is the only place the fourth power appears.

| quantity | value | where it is used |
|---|---|---|
| $\sum_f Q_f^{2}$ | $\tfrac{14}{3}$ | the one-loop coefficient, the running |
| $\sum_f Q_f^{4}$ | $\tfrac{98}{27}$ | the Euler–Heisenberg coefficient |
| $\operatorname{tr}Q$ | $0$ | neutrality, family by family |
| $\operatorname{tr}Q^{2}$ | $\tfrac{14}{3}$ | the first, written as a trace |

**The vanishing trace** is not an accident of the entries: it is the statement that the content is neutral, family by
family, $\tfrac23+\tfrac23+\tfrac23-\tfrac13-\tfrac13-\tfrac13-1-1-1=0$. A content with $\operatorname{tr}Q\neq0$
would have a photon tadpole, and the projection's content does not. The same cancellation is the content's
anomaly-freedom in its simplest form: the triangle diagram's three charge factors cancel for the same reason the
tadpole's one does.

**What the matrix fixes and what it does not.** It fixes the vertex's relative strengths — the up-type quark couples
at twice the down-type's magnitude and opposite sign, the electron at three times — and it fixes the two sums above.
It does not fix the masses, which are the other block of parameters, and it does not fix $e$ itself, which the
projection promotes from derived to primitive.

**Why a diagonal matrix is still a matrix.** A reader may ask why the corpus carries a matrix when one number would
do. One number does not do: the vertex's strength depends on the species, and the dependence is what the sums above
compute. A single charge multiplies the matrix; the matrix says which species feels what fraction of it. Writing the
vertex as $eiL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ alone would be writing the electron's coupling and calling it the photon's.

## The Four Kinds

The list's rows fall into four kinds, and the kinds are the rule's, not an editorial grouping.

**Curvature.** One row, no parameter. It is the only term whose coefficient is fixed by a normalisation rather than
chosen, and the reason is that the field's normalisation is the definition of the field.

**Kinetic.** $N_f$ rows, one per species, coefficients fixed. Each carries the charge inside its derivative, so each
is also the vertex's parent. The kinetic term is where the gauge principle enters the matter sector, and the entry is
one substitution, $\partial\mapsto D$, applied per species.

**Mass.** $N_f$ rows, coefficients $m_fc$. They are the only rows that pair the two values, and that pairing is
why a mass is a parameter of the matter sector and not of the gauge sector: the gauge field couples to the chiral
current, and a mass mixes the values the field keeps apart.

**Vertex.** One structural row per distinct charge insertion, coefficient the charge. It is the kinetic row's
expansion, counted separately for the diagram slot's convenience. In the abelian case there is exactly one such
structure, because there is one gauge field and one charge matrix; a non-abelian group would have one per generator
and the structure constants would add self-couplings on top.

**The scalar's three** sit beside these: kinetic, mass and quartic, with the quartic the only one carrying a coupling
that is neither a mass nor the charge. If the scalar is dropped the three rows and the two parameters go with it, and
that deletion is the projection's.

## What the Rule Does Not Count

**Flavour structure.** A diagonal $Q$ has no mixing. The rule would count a mixing matrix if the content had one, and
the abelian content does not: the photon's coupling is diagonal in the species basis at every order, because a
diagonal matrix commutes with the propagator it multiplies.

**The neutral fields.** The neutrino has $Q=0$ and gets no row; the photon does not see it. The rule counts nothing
for it, and the nothing is exact — not a small coupling, a zero.

**The tower.** The rule is dimension four. At dimension five the magnetic-moment operator
$\bar{\tilde{Ξ}}S_{\imath\jmath}F_{\imath\jmath}\tilde{Ξ}$ appears with a coefficient of inverse mass, and at dimension six
the four-fermion operators appear. The effective theory counts them with the same four steps at higher dimension, and
the truncation is a choice of where to stop.

**The gauge-fixing and ghost rows.** They are not physical structures: the fixing term is $s$-exact, changes no
observable, and the abelian ghost decouples. A count that included them would be counting coordinates.

## Checks

1. The steps. Four: content, slots, structures, parameters.
2. The fermion rows. Two per species, $2\times9=18$.
3. The scalar rows. Three; $1+18+3=22$ structures.
4. The curvature. One row, no parameter; the coefficient is the normalisation.
5. The charge matrix. Diagonal, entries $\tfrac23$, $-\tfrac13$, $-1$; neutrinos absent.
6. The second sum. $\sum Q^{2}=3\cdot\tfrac49+3\cdot\tfrac19+3\cdot1=\tfrac{14}{3}$.
7. The fourth sum. $\sum Q^{4}=3\cdot\tfrac{16}{81}+3\cdot\tfrac1{81}+3=\tfrac{98}{27}$.
8. The trace. $\tfrac23+\tfrac23+\tfrac23-\tfrac13-\tfrac13-\tfrac13-1-1-1=0$, family by family.
9. The parameters. $1+9+2=12$; ten after the projection.
10. The display. $1+9+9+1=20$ rows, scalar dropped, vertex counted once.
11. The weight. $-\tfrac43\cdot\tfrac{14}{3}=-\tfrac{56}{9}$ for the fermion block.
12. The tower. Not counted; dimension five and six belong to the effective theory.

## Summary

The census rule is four steps: content, slots, structures, parameters. With one abelian generator it gives two rows
per fermion, three per scalar, one for the curvature and one vertex per distinct charge insertion, and $1+N_f+2$
parameters.

The charge matrix is diagonal with entries $\tfrac23$, $-\tfrac13$ and $-1$; its two sums, $\tfrac{14}{3}$ and
$\tfrac{98}{27}$, are the running's and the effective theory's coefficients. The rule counts twenty display rows for
the projected content, twenty-two structures with the scalar kept, twelve parameters before the projection and ten
after it, and it leaves the tower to the effective theory.

The rule's value is that it is a procedure. Applied to another content it gives another list, and the two counts in
this article differ for a reason statable in one sentence: a structure is what the Lagrangian holds, and a row is
what the display prints.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N_f$ | the number of charged fermion species; nine here |
| $Q$ | the diagonal charge matrix, entries in units of $e$ |
| $N_{\mathrm{rows}}$ | the number of dimension-four structures |
| $N_{\mathrm{par}}$ | the number of parameters |
| $\sum Q^{2}$, $\sum Q^{4}$ | the two charge sums, $\tfrac{14}{3}$ and $\tfrac{98}{27}$ |
| $D_{\imath}$ | $\partial_{\imath}+2\pi ieQA_{\imath}$ |

## Further Reading

- [The Fields and Admissible Terms of Electrodynamics](the-fields-and-admissible-terms-of-electrodynamics.html). The list the rule produces.
- [The Completeness of the Abelian List](the-completeness-of-the-abelian-list-why-no-other-dimension-four-piece-exists.html). Why the rule's list is exhaustive.
- [The Census Rule](the-census-rule-dimension-four-residual-invariance-and-one-canonical-term-per-field.html). The general rule.
- [The QED Piece](the-qed-piece-one-charge-matrix-and-the-charge-table-it-fixes.html). The same matrix from the display's side.
- [The Electromagnetic Projection](the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html). Where the content comes from.
- [The Complete Action of Electrodynamics](the-complete-action-of-electrodynamics-the-integral-of-the-density.html). The rows integrated.
- [The One-Loop Coefficient](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). Where $\sum Q^{2}$ enters.
- [The Electrodynamic Effective Theory](the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html). Where $\sum Q^{4}$ enters.
