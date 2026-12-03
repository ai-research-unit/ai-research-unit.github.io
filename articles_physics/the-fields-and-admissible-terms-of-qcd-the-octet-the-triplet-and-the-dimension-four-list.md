# __The Fields and Admissible Terms of QCD: The Octet, the Triplet, and the Dimension-Four List__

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
| $W^\pm$, $Z$, photon | none | deleted, with $g$, $g_{\mathrm Y}$ and $\theta_W$ |
| Higgs doublet | none | deleted, with $v$ and $m_h$ |

**Why the quark is split.** In the parent the left-handed quarks sit in $\mathrm{SU}(2)$ doublets and the right-handed
ones in singlets, and that is what forbids a bare mass term. With $\mathrm{SU}(2)$ projected away, the two chiralities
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
| Quark kinetic | $\sum_f\bar q_f\left(-i\sum_\imath\varepsilon_\imath\gamma_\imath D_\imath\right)q_f$ | 4 | allowed |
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
