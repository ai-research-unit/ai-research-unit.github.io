# __The Fields and Admissible Terms of QCD: The Octet, the Triplet, and the Dimension-Four List__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-fields-and-admissible-terms-of-qcd-the-octet-the-triplet-and-the-dimension-four-list_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Quantum chromodynamics is a *particular case* of the Standard Model, not a parallel theory: its field
content is the coloured part of the display's content, and its admissible terms are what the display's census returns
once the gauge group is reduced to $\mathrm{SU}(3)$ and everything uncoloured is deleted. This article states that
subset explicitly. It answers one question — *which fields, and which terms, survive the projection?* — and it answers
it by exhibiting the parent's list beside the child's, so that the reader can see what was removed rather than being
told that something was.

**The one-line statement.** Three carriers, four pieces, one parameter set of eight numbers; every colour index in
the list is imported from the parent, and the list is complete at dimension four.

**Where this sits.** The previous article of the category,
[Origin of the Model: The Strong Projection and the Colour Wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html),
states the projection and the wall. This one takes the projection as given and writes the resulting content. The next,
[The Density and the Action of QCD](the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term.html),
assembles the same terms into an integrand. Nothing here is quantised; the gauge-fixing and ghost terms are the
promotion's and are deliberately absent.

## The Parent's Content, Restricted

The display's content, written in full, is: the gauge bosons of $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$;
three generations of quark doublets and lepton doublets with their right-handed partners; and one scalar doublet. The
restriction is the selection of the rows that carry a colour index and the deletion of the rows that do not.

| Parent's carrier | Colour content | Fate in this category |
|---|---|---|
| Gluon, eight states | adjoint $\mathbf 8$ | kept unchanged |
| Quark doublet $Q_L$, three generations | $\mathbf 3$ per generation | kept, split into six Dirac fields |
| Up-type and down-type singlets | $\mathbf 3$ per generation | kept, same split |
| Lepton doublet and singlets | none | deleted, three masses go with them |
| $W_{\pm}$, $Z$, photon | none | deleted, with $g$, $g_{\mathrm Y}$ and $\theta_W$ |
| Higgs doublet | none | deleted, with $v$ and $m_h$ |

**Why the quark is split.** In the parent the left-handed quarks sit in $\mathrm{SU}(2)$ doublets and the right-handed
ones in singlets, and that is what forbids a bare mass term. With $\mathrm{SU}(2)$ projected away, the two values
carry the same $\mathrm{SU}(3)$ representation, so each flavour can be written as one four-component Dirac field and a
mass term is allowed. This is the only structural change the projection makes to the matter content, and it is the
reason the child has quark masses as parameters while the parent has Yukawa couplings.

**What the restriction does not touch.** The colour representations. The gluon is an octet before and after; the
quark is a triplet before and after. The projection removes carriers, not colours.

## The Three Carriers

**The gluon.** Spin one, massless, adjoint $\mathbf 8$, hence eight states $G_{a,\imath}$ with $a=1,\dots,8$. Two
transverse polarisations survive the constraint; the third and the timelike component are not states. It carries no
flavour and no baryon number, and it couples to itself.

**The quark.** Spin one half, fundamental $\mathbf 3$, one Dirac field $q_f$ per flavour, six flavours. Each $q_f$
carries a triplet index $i=1,2,3$ that the gauge interaction rotates and flavour does not.

**The antiquark.** The conjugate field $\bar q_f$, transforming in $\bar{\mathbf 3}$. It is not an independent
carrier: it is the conjugate of the quark's, and its existence as a separate line in a diagram is a statement about
charge flow, not about a new field.

**What is absent, and why each absence is a statement.**

- **No elementary scalar.** The pion and the sigma are composite; they appear in the effective theory of a later
  section, not in this list. A fundamental scalar would have to be colour-neutral to be allowed, and a colour-neutral
  scalar is precisely what the projection deleted.
- **No lepton.** Leptons carry no colour, so no term of this category can contain one.
- **No weak boson.** Same reason, and the four CKM parameters go with them: with no flavour-changing current at
  dimension four, there is nothing for a mixing angle to rotate.
- **No colour-octet fermion.** A fermion in the adjoint would be allowed by the gauge symmetry and is simply not in
  the world's content; its absence is data, not a theorem.

## The Dimension-Four List

The census rule of the parent is four conditions: a Lorentz scalar; invariant under the residual group; built from the
fields of the category; of dimension at most four. Applied to the three carriers, it returns four pieces. Each is
written here with its dimension, and the point of the table is that the fourth column is short.

| Piece | Expression | Dimension | Status |
|---|---|---|---|
| Connection kinetic | $-\tfrac14\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}$ | 4 | allowed |
| Quark kinetic | $\sum_f\bar q_f\left(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\right)q_f$ | 4 | allowed |
| Quark mass | $-\sum_f m_f\bar q_f q_f$ | 4 | allowed, six coefficients |
| Theta | $\theta_{\mathrm{QCD}}\,\dfrac{g_s^2}{32\pi^2}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}$ | 4 | allowed, one coefficient |

**Why the gluon mass is not in the list.** A term $m_G^2\sum_{a,\imath}G_{a,\imath}G_{a,\imath}$ is not invariant under
the gauge transformation: the shift $G\mapsto G+\delta G$ produces a term linear in the derivative of the parameter
that no coefficient can cancel. This is the Proca obstruction, and in this category it is stronger than in the abelian
one, because a non-abelian mass term also breaks the local algebra that the self-coupling needs. The gluon is massless
because there is no row for a mass, not because a mass was tuned to zero.

**Why the three-gluon and four-gluon couplings are not separate rows.** In an abelian theory the statement "no $AAA$
vertex" is a statement about the absence of a term. Here the cubic and quartic self-couplings are *inside* the
curvature square: the curvature holds a term linear in $G$ with one derivative and a term quadratic in $G$ with
none, so squaring it produces a piece quadratic in $G$ with two derivatives (the inverse propagator), a piece with one
derivative and three $G$'s (the three-gluon vertex), and a piece with no derivative and four $G$'s (the four-gluon
vertex). A reader who looks for a separate $f_{abc}$ term will not find one, and the
absence is not an omission.

**Why the theta term is allowed and why it is one number.** $\sum G\tilde G$ is a total derivative, gauge invariant,
and of dimension four. In the parent the analogous term carries a subscript because there is a second, electroweak
angle; here only one survives, and the subscript is kept to say which parent's angle it is. In perturbation theory
the term integrates to an integer multiple of $32\pi^2$ and contributes to no amplitude; it is kept in the list
because the list is a list of *terms*, and the term exists.

**Why no four-fermion operator.** A term $(\bar qq)(\bar qq)$ has dimension six and belongs to the tower, not to the
display. Its coefficient would be a correction suppressed by a scale the category does not contain at this order.

**Why no colour-octet quark bilinear.** $\bar qT_aq$ is a colour octet and cannot appear alone; it appears only inside
a contraction with $G_{a,\imath}$, which is the quark–gluon vertex already contained in the kinetic term.

## The Completeness Statement, and What It Costs

**The statement.** At dimension four, gauge invariant under $\mathrm{SU}(3)$, built from the octet and the triplet,
there are exactly the four pieces above: one coefficient $g_s$, six masses, one angle. Nothing else exists, and the
argument is the census rule applied exhaustively.

**What the completeness is not.** It is not a completeness of the theory. It is a completeness of the *leading term*.
The tower above dimension four is infinite, and the category's effective-theory section states which of its first
members are computed elsewhere and which are not computed at all.

**What the list imports.** $N_c=3$: measured, four independent ways in
[The Lagrangian and Quantum Chromodynamics](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html).
$T_R=\tfrac12$: a normalisation convention. $C_F=\tfrac43$ and $C_A=3$: arithmetic, once $N_c$ is granted. The colour
index itself: imported from the parent, as the category's opening article states.

## What This Article Does Not Do

It does not write the density. The four pieces above are a list of terms, not an integrand, and assembling them —
with the sign of the covariant derivative, the definition of the curvature and the colour sums — is the next article's
job. It does not fix a gauge: the fixing and ghost terms are not part of the field content and are not part of the
admissible list, because they are not physical. And it does not quantise: nothing here is an operator.

## The Census Rule, Applied Row by Row

The parent's census rule is a filter with four teeth, and a term survives only if it passes all four: it is a Lorentz
scalar; it is invariant under the residual group; it is built from the category's own carriers; it has dimension at
most four. Writing the filter as a table makes the fourth piece's shortness look like what it is — the result of
deleting candidates one reason at a time.

| Candidate | Lorentz scalar | Gauge invariant | Carriers present | Dimension | Verdict |
|---|---|---|---|---|---|
| $G_{a,\imath\jmath}G_{a,\imath\jmath}$ | yes | yes | gluon | 4 | kept |
| $+\sum_{\imath}i\bar q_f\,\vec e_{\imath}\,(D_{\imath}q_f)\,\vec e_{\mathrm{spt}(\imath)}$ | yes | yes | quark, gluon | 4 | kept |
| $\bar q_fq_f$ | yes | yes | quark | 3 | kept, six coefficients |
| $G\tilde G$ | yes | yes | gluon | 4 | kept, one coefficient |
| $G_{a,\imath}G_{a,\imath}$ | yes | no | gluon | 2 | forbidden |
| $G_{a,\imath\jmath}G_{b,\jmath\imath}$ | — | — | gluon | 4 | not independent of the first row |
| $\bar q_fS_{\imath\jmath}G_{a,\imath\jmath}q_f$ | yes | yes | quark, gluon | 5 | tower |
| $(\bar q_fq_f)^2$ | yes | yes | quark | 6 | tower |
| $\bar q_fT_aq_f\,\bar q_gT_aq_g$ | yes | yes | quark | 6 | tower |
| $-i\bar q_f\,q_f\,\vec e_z$ | pseudoscalar | yes | quark | 3 | not a scalar |
| $G_{a,\imath}G_{a,\imath}G_{b,\jmath}G_{b,\jmath}$ | yes | no | gluon | 4 | forbidden |

**The two rows that need a word.** The antisymmetric contraction $G_{a,\imath\jmath}G_{b,\jmath\imath}$ is the same
monomial as the first row up to a sign and a relabelling, so it is a rewriting and not a second term. The magnetic
moment operator $\bar q\sigma Gq$ is the first genuinely new piece above the display, and its dimension-five
coefficient is suppressed by one power of a scale — which is why the effective-theory section can state the tower's
first member without computing it.

**Why the filter is a filter and not a generator.** The census rule does not produce terms; it removes them. The
category therefore owes the reader an argument that no term has been missed, and the argument is that the list of
independent Lorentz-and-gauge invariants at each dimension built from $\{G,q,\bar q\}$ is finite and classified. At
dimension four that classification is short enough to print, which is exactly what the table above does.

## The Gluon's Two Polarisations, and Why the Count Is Eight

A gluon has eight colour states and two helicities, and the product is sixteen, not twenty-four. The counting is worth
one section because it is where the colour and spacetime counts meet, and because three of the four numbers involved
are easy to confuse.

**The spacetime count.** A four-vector has four components; the source-free equation removes one combination and the
residual gauge freedom removes one more, leaving two transverse polarisations. At the level of states the statement is
that the little group of a massless particle in four dimensions is the two-element rotations about the momentum, whose
representations of the vector type are one-dimensional: two of them.

**The colour count.** The adjoint of $\mathrm{SU}(3)$ has $N_c^2-1=8$ states. The count is exact and it is the reason
the gluon is called an octet. Nothing in the counting depends on the gauge coupling: at $g_s=0$ the eight states are
still eight, they simply stop interacting.

**The product.** Sixteen states per momentum, and this is the number that enters the Stefan–Boltzmann count of the
thermodynamic article as $2(N_c^2-1)=16$. A reader who uses four polarisations per gluon will get twenty-four and a
pressure the lattice disagrees with by a factor of one and a half; the error is the most common one in this category's
arithmetic.

**The off-shell count, and why it is not the physical one.** Off shell the field has four components per colour,
thirty-two in all, and the gauge fixing removes the unphysical ones through the ghost. The Faddeev–Popov determinant is
the bookkeeping of that removal, and it is why the promotion article's action has a ghost term rather than a
polarisation-counting rule.

**Why the gluon cannot be given a mass by hand.** A mass term would remove the residual gauge freedom and with it the
removal of the fourth component: the theory would have three polarisations per colour, and the longitudinal one would
be physical. In the abelian theory that is the Proca field and it is a consistent theory. Here the mass term also
destroys the local algebra that the cubic and quartic couplings require, so a massive Yang–Mills theory is not QCD with
one more parameter; it is a different theory, and the category does not contain it.

## The Triplet, the Antitriplet, and Charge Conjugation

The quark and the antiquark are two lines and one field, and the sense in which that is true is a statement about the
conjugate representation.

**The generators in the two representations.** On the triplet the covariant derivative is
$D_{\imath}=\partial_{\imath}-ig_sG_{a,\imath}T_a$ with $T_a=\digamma_{\mathrm{gmn},a}/2$. On the antitriplet it is
$\partial_{\imath}+ig_sG_{a,\imath}T_a^{*}$, because the conjugate of a transformation $U$ acts as $U^{*}$ and the
generators of $U^{*}$ are $-T_a^{*}$. The relative sign is the whole of the difference, and it is the reason a gluon
carries no net colour charge in the sense of a conserved additive number: the octet is real.

**Why there is no third representation at this dimension.** The triplet and its conjugate are the only complex
three-dimensional representations of $\mathrm{SU}(3)$ at this level. Higher ones — the sextet, the decuplet — exist and
would be allowed by gauge invariance, and their absence is data about the world's content rather than a theorem of the
category. The census rule permits them; the carrier list does not contain them.

**Charge conjugation on the gauge field.** The quark bilinear $i\bar q\,\vec e_{\imath}\,T_a\,q\,\vec e_{\mathrm{spt}(\imath)}$ is the colour current, and
under charge conjugation the triplet index is conjugated while the adjoint index is real. The consequence is that the
current's colour structure is symmetric under $q\leftrightarrow\bar q$ only after the generator is transposed, which is
why the quark and antiquark contributions to the vacuum polarisation add with the same sign and the same colour weight
$T_R$.

**The singlet bilinear, and why it is not a carrier.** $\bar q_iq_i$ summed over $i$ is a colour singlet and it is the
mass operator. It is not a separate field: it is a composite, and the category's rule is that composites belong to the
effective theory rather than to the field list. The same rule puts the pion and the sigma outside, and it is applied
consistently here.

**What a fourth colour would change.** A quark in the fundamental of $\mathrm{SU}(4)$ has four components; the gluon
has fifteen states; the confinement pattern changes because the centre becomes $\mathbb{Z}_4$; and the
$\bar qq$ singlet mass operator remains allowed. None of these is in the category, and the neighbouring-objects article
records the price of adopting them.

## The Flavour Sector: Six Fields, and What the Projection Did to Mixing

**Six Dirac fields, not three doublets.** In the parent the quarks come in three generations of an $\mathrm{SU}(2)$
doublet plus two singlets; here each of the six flavours is one four-component field. The change is a change of
bookkeeping, not of content: the same twelve Weyl fields are grouped differently because the group that forced the
grouping has been projected away.

**Why no CKM matrix.** Flavour mixing is a property of the charged current, which is a $W$ exchange. With the $W$
deleted, the only flavour-changing object at dimension four would be a four-quark operator, and that is dimension six.
So the four mixing parameters have no row, and the quark mass matrix can be taken diagonal without loss: a
field redefinition that diagonalises it is a symmetry of the dimension-four density, since no other term refers to
flavour.

**What survives of the mass matrix.** Its eigenvalues, six numbers. Their ordering — the hierarchy across generations
— is data the category takes as given. The parent explains the hierarchy's *form* through Yukawa couplings and the
vacuum value; the child cannot, because it has neither.

**Why the masses are the only flavour dependence of the running.** Every quark loop in a gluon self-energy contributes
$T_R$ regardless of flavour, and the only thing a flavour can do is stop contributing when its mass exceeds the scale.
That is why $b_0$ is linear in $N_f$ and why the flavour thresholds of the coefficient article are mass thresholds and
not coupling thresholds.

**Isospin, and why it is not a symmetry here.** With $m_u=m_d$ the density would have an $\mathrm{SU}(2)$ flavour
symmetry, and the world's near-degeneracy makes it a good approximate one. It is not a symmetry of the category,
because the masses are independent inputs and nothing forces them equal. The effective theory uses the approximation;
the exact category does not contain it.

**What the six masses do to the vacuum.** A quark condensate $\langle\bar qq\rangle$ forms for the light flavours and
not for the heavy ones, and that is the boundary of the chiral effective theory's applicability. The category records
the condensate as a vacuum property in its fluid article and states that the dynamics that forms it is outside.

## The Dimension-Four List in the Algebra

The list is written above in components. In the algebra two of the four pieces get shorter and one gets longer, and the
comparison is worth a section because it shows which parts of the density are the dictionary's and which are the
colour's.

**The connection kinetic term.** With $\tilde G_{a,\Phi}=\sum_{\imath} G_{a,\imath}e_{\imath}$ and the curvature
$\tilde G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_sf_{abc}G_{b,\imath}G_{c,\jmath}$,
the kinetic term is $-\tfrac14\sum_{a,\imath,\jmath}\tilde G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}$, which is the
component form written once with a tilde. The algebra does not shorten it, because the colour index is a free index
and the sum over $a$ is a trace in the colour space that the algebra does not see.

**The quark kinetic term.** This one does shorten: $\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}$ is a single
biquaternionic derivative contracted with the Dirac matrices, and the triplet index rides along untouched. The
shortness is the statement that the algebra acts on the spacetime index and the colour index is inert under it.

**The mass term.** Unchanged, because it has no derivative and no colour matrix: $-\sum_fm_f\bar q_fq_f$ is a singlet
in every index.

**The theta term.** Longest in the algebra, because $\tilde G_{\imath\jmath}\tilde G_{\imath\jmath}$ with a dual
requires the Levi-Civita symbol, which is a spacetime object the algebra writes as a product of three units. The
normalisation $\theta g_s^2/32\pi^2$ is the one that makes the integral an integer multiple of the angle, and the
factor $32\pi^2$ is the trace normalisation of the triplet rather than a convention of the algebra.

**The moral.** Two of the four pieces are the algebra's in form and two are the colour's. The colour's two are the ones
that would survive a change of algebra, and the algebra's two are the ones that would survive a change of group. That
split is the dictionary's boundary written in the density.

## What the List Would Look Like With a Scalar

The parent has a Higgs doublet and the child has none, and the reason is worth stating as a counterfactual because it
tests the census rule.

**A colour-triplet scalar.** A scalar in the $\mathbf 3$ would be allowed by gauge invariance, would have a mass term,
a quartic self-coupling, and a coupling to two quarks of the form $q^T\epsilon q$. None of these appears, and the
reason is data: no such scalar is in the world's content at this scale.

**A colour-octet scalar.** Allowed, with the same list of terms as the triplet case plus a coupling to two gluons
through $d_{abc}$. Also absent, and also for reasons of content.

**A colour-singlet scalar.** This is the one the projection deleted: the Higgs is a singlet under $\mathrm{SU}(3)$, so
the projection removes it with the electroweak group rather than with the colour. A reader who wonders why a
colour-neutral field cannot be kept should look at the projection's table: the singlet scalar is deleted because its
carrier — the doublet — is an $\mathrm{SU}(2)$ object, not because colour forbids it.

**What a scalar would add to the arithmetic.** One mass, one quartic coupling, and a set of Yukawa couplings, which is
the parent's Higgs sector read in the child's notation. The category would then have a scalar line and the census
table would have three more rows: the mass term, the quartic, and the cubic. Their absence is why the child's parameter
count is eight and not twenty.

**The general lesson.** The census rule is a filter on *terms*; the carrier list is a filter on *fields*; and the two
filters are independent. A term can be allowed and absent because its field is not in the world, and a field can be
present and its terms forbidden by gauge invariance. The dimension-four list is the intersection, and its shortness is
the product of the two filters.

## Checks

**The count of pieces.** Four: connection kinetic, quark kinetic, quark mass, theta. The quark kinetic and the mass are
one monomial each with a sum over flavour; the theta term is one monomial; the connection kinetic is one monomial with
two sums.

**The count of parameters.** $g_s$ (one), $m_f$ (six), $\theta_{\mathrm{QCD}}$ (one): eight. The number matches the
projection's output in the origin article, and it is the only place in the category where the two counts are printed
side by side.

**The dimensions.** $[G]=1$, $[q]=\tfrac32$, $[g_s]=0$, $[m]=1$, $[\theta]=0$. Then $[G^2]=4$, $[\bar qDq]=4$,
$[\bar qq]=3$ with the mass supplying the fourth power, and $[G\tilde G]=4$. Every row of the table checks against
these four assignments.

**The invariance checks.** $G^2$ is invariant because the trace of two generators is a delta; $\bar qDq$ is invariant
because the derivative's inhomogeneous piece cancels the generator's transformation; $\bar qq$ is invariant because the
triplet and antitriplet indices are contracted; $G\tilde G$ is invariant and additionally a total derivative.

**The forbidden-row checks.** The mass term fails by the shift of the connection; the four-fermion terms fail by
dimension; the magnetic moment fails by dimension; the pseudoscalar fails by parity.

**The representation checks.** $\mathbf 3\otimes\bar{\mathbf 3}=\mathbf 1\oplus\mathbf 8$ gives the singlet mass
operator and the octet current; $\mathbf 8\otimes\mathbf 8=\mathbf 1\oplus\mathbf 8\oplus\mathbf 8\oplus\mathbf{10} \oplus\overline{\mathbf{10}}\oplus\mathbf{27}$
gives the gluon's self-couplings and the reason the four-gluon vertex has
two independent colour structures.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbf 3$, $\bar{\mathbf 3}$, $\mathbf 8$ | quark, antiquark, gluon representations |
| $G_{a,\imath}$, $a=1,\dots,8$ | the connection |
| $G_{a,\imath\jmath}$ | the field strength |
| $q_f$, $f=1,\dots,6$ | one Dirac field per flavour |
| $D_{\imath}$ | the covariant derivative, $-ig_sG_{a,\imath}T_a$ on the triplet |
| $T_a=\digamma_{\mathrm{gmn},a}/2$ | the generators |
| $f_{abc}$ | structure constants |
| $\tilde G_{a,\imath\jmath}$ | the dual field strength |
| $\theta_{\mathrm{QCD}}$ | the vacuum angle |
| $g_s$, $m_f$ | the coupling and the six masses |

## Summary

The category's content is the parent's content with every uncoloured row deleted: a massless octet, a triplet per
flavour with its conjugate, six flavours, and no scalar. The dimension-four list is four pieces long — curvature
square, quark kinetic term, quark mass, theta — and each absence in the list is a statement: the gluon mass is
forbidden by gauge invariance, the self-couplings are inside the curvature, the four-fermion operators are dimension
six, and the leptons and weak bosons are gone with their parameters. Eight numbers remain, and the colour index that
organises them is imported.

## Further Reading

- [Origin of the Model: The Strong Projection and the Colour Wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the projection and the wall stated once.
- [The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet, and the Feynman Rules](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html) — the same list written as an integrand, with the four measurements of $N_c$.
- [The Symmetry Group $\mathrm{SU}(3)$ of the Strong Force](the-symmetry-group-su3-of-the-strong-force.html) — the group whose representations the carriers fill.
- [The Completeness of the Abelian List: Why No Other Dimension-Four Piece Exists](the-completeness-of-the-abelian-list-why-no-other-dimension-four-piece-exists.html) — the same argument in the abelian case, where it is shorter.
- [The Gluon: An Octet Outside the Biquaternion Algebra](the-gluon-an-octet-outside-the-biquaternion-algebra.html) — why the octet is transcribed rather than derived.
