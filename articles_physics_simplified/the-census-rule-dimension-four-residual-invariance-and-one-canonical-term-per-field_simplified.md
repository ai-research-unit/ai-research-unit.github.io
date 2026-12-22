# __The Census Rule: Dimension Four, Residual Invariance, and One Canonical Term per Field (simplified)__

----> <a href="../articles_physics/the-census-rule-dimension-four-residual-invariance-and-one-canonical-term-per-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Lagrangian of the Standard Model, written in the broken phase and in the mass basis, is a list, and this article states the rule that generates the list before it counts it — so that a reader with a pencil can add the rows up and get the same number:

$$
47=4+8+17+18,\qquad 49=47+2,\qquad 53=47+6,\qquad 20=47-27.
$$

Every piece in the list is standard theory: nothing is derived from the biquaternion algebra and no coefficient is computed. What the article and its companions add is a criterion saying which pieces are possible, a proof that nothing else is, and a count with its rule attached.

Why a rule and not a list: a list of terms is unfalsifiable — given a Lagrangian a reader can delete a term and ask why it was there, and "it is in the Standard Model" is circular — while a criterion makes every term answerable, since it is in the list because it is a dimension-four invariant of the residual group, and every such invariant is in the list.

## The Load-Bearing Ideas

### 1. The criterion: four conditions, all required

A piece is admissible when it is a Lorentz scalar, invariant under the residual group $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, of mass dimension at most four, and built from the fields the broken phase contains. The first two are symmetries, the third is renormalisability, and the fourth is what makes this a broken-phase list rather than a symmetric-phase one: the fields are the mass eigenstates, so a piece is built from $G_{a,\imath}$, $A_{\imath}$, $Z_{\imath}$, $W_{\pm,\imath}$, $h$ and the twelve fermion species, and not from $W_{a,\imath}$, $B_{\imath}$ and the doublet.

Why the broken phase: because the list is then one list. In the symmetric phase a piece may be built from a doublet, and the number of pieces depends on how the scalar is written, on whether the conjugate doublet is a second object, and on how many components are counted separately; in the broken phase every field has a definite mass, one scalar remains, and the residual group is a product of a colour factor and a phase.

The price, stated at once: residual invariance alone is too weak. A Majorana mass $\tfrac12m_\nu\bar\nu_{L,c}\nu_L$ is a dimension-three invariant of $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ and would be admitted; it is excluded not by this criterion but by a second one — every piece must descend from an invariant of the *unbroken* group, or from its vacuum.

### 2. Four counting conventions

A count needs a convention as much as a criterion needs a rule, and four are used:

- one piece per canonical term — a sum over colour, and a sum over the species of one type, is one piece, which excludes counting eighteen quark kinetic terms separately;
- $\mathrm{h.c.}$ counted once — a term and its Hermitian conjugate are one piece, which excludes doubling the charged current;
- self-interactions inside the curvature — the triple and quartic gauge vertices are sub-structures of the curvatures, counted as vertices and not as pieces, which excludes six extra rows;
- coefficient-blind — two pieces differing only by a coefficient are one piece, which excludes counting $h\bar uu$ and $h\bar dd$ as different kinds.

The second convention decides the total: the charged current has two terms, one with quarks and one with leptons, and they are two rows and not one, its Hermitian conjugate making a third and a fourth term of the same two pieces. The third decides between the two counts: with the self-interactions folded in the count is $47$, with them separated it is $53$, the six added structures being the two triple vertices $\gamma W_+W_-$ and $ZW_+W_-$ and the four quartic vertices $W_+W_-W_+W_-$, $W_+W_-AA$, $W_+W_-ZZ$ and $W_+W_-AZ$. The fourth keeps the count finite: nine $h\bar ff$ rows differ only by which species carries the coefficient, and they are nine and not one because a piece is a monomial with definite field content.

### 3. The summation

$$
\underbrace{4}_{\text{curvatures}}+\underbrace{8}_{\text{scalar}}+\underbrace{17}_{\text{fermion kinetic and interactions}}+\underbrace{18}_{\text{Yukawa}}=47.
$$

The row groups: four curvatures — gluon, photon, $Z$, $W$; eight scalar rows — kinetic, mass, $hWW$, $hZZ$, $hhWW$, $hhZZ$, $h^3$, $h^4$; seventeen fermion rows — twelve kinetics, QCD, QED, two charged currents, neutral current; and eighteen Yukawa rows — nine masses and nine $h\bar ff$.

The two rows the summation excludes: the $W$ and $Z$ masses are not invariants of the unbroken group, exist only after the vacuum is chosen, and are counted separately — so the row count is $47+2=49$. The forty-seven counts rows with an ancestor term; the forty-nine counts rows.

### 4. The three counts, and why they differ

| Count | Value | The question it answers |
|---|---|---|
| pieces | $47$ | how many monomials with distinct field content and coefficient |
| rows | $49$ | how many monomials including the two Proca masses |
| vertices | $53$ | how many Feynman rules at tree level |
| folded row groups | $20$ | how many structures once the flavour sums are folded |
| constants | $18$ | how many numbers carry the rows |
| parameters | $19$ | how many numbers the theory has |

They do not contradict each other because they count different objects — a monomial, a vertex, a row group with a sum inside it — and the list has three purposes, to enumerate terms, to draw diagrams and to count parameters. The piece count is smaller than the vertex count because six structures are vertices and not pieces, each a monomial in the field strength rather than in the fields: a vertex is what a diagram uses, a piece is what a Lagrangian writes. The folded-row count is smaller because a folded row group is a piece with its colour and flavour sums folded — twelve kinetic rows are one group since they share a coefficient and a tensor structure, likewise nine masses and nine $h\bar ff$; the folding is $47-11-8-8=20$.

The five spin blocks are a different grouping. $\mathcal L_1$ (the four curvatures), $\mathcal L_{1/2}$ (the fermion kinetics and five gauge-interaction rows), $\mathcal L_0$ (the eight scalar rows plus the two Proca rows), $\mathcal L_{1/2\otimes0}$ (nine masses and nine $h\bar ff$) and $\mathcal L_{1,\mathrm{top}}$ ($\theta_{\mathrm{QCD}}$, no row) carry $4+17+18+8=47$, and $49$ with the Proca rows. The twenty folded row groups are not these five: the first folds flavour sums, the second groups by spin. Vertices come from $47+6=53$; constants are eighteen, and nineteen with the vacuum angle.

### 5. What the count is not

It is not a count of measurements: the nineteen parameters are nineteen measurements in principle, but several are measured once and determine many rows — a count of rows would be a count of observables only if every row were measured separately, and most are not. It is not a derivation: the rule says which terms are possible, not why the content is the content, why the group is the group, or why the couplings have the values they have.

## Five-Sentence Summary

1. A piece is admissible only if it is a Lorentz scalar, invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, of dimension at most four, and built from broken-phase fields — the fourth condition being what makes the list a single list.
2. Four conventions fix the counting, and the one folding gauge self-interactions into the curvatures is what makes the piece count $47$ rather than $53$.
3. The pieces sum as $4+8+17+18=47$, add two Proca masses for $49$ rows, and unfold into six more vertices for $53$.
4. Folding flavour and colour sums gives $20$ folded row groups, eighteen constants and nineteen parameters — different questions asked of one list; the five spin blocks are a different grouping of the same rows.
5. Residual invariance alone would admit a Majorana mass, so a second criterion is required: every piece must descend from an invariant of the unbroken group or its vacuum, and the count is neither a count of measurements nor a derivation.

## One-Sentence Version

The rule is four conditions — scalar, residual invariance, dimension four, broken-phase fields — and applying it under four stated conventions gives $47=4+8+17+18$ pieces, $49$ rows, $53$ vertices, $20$ folded row groups, five spin blocks and nineteen parameters.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, and the companion-article citations behind the gauge self-interaction and vertex rows.

Kept: the claim; the boxed count identities; the standing; the unfalsifiability argument; all four conditions and the broken-phase rationale; the Majorana price and the second criterion; all four conventions with what each excludes; the charged-current row argument; the six added vertex structures named; the nine-$h\bar ff$ argument; the summation display with all four block contents; the two excluded Proca rows with $49$; the full six-row count table; the three-purpose argument; the vertex-versus-piece and block-versus-piece explanations with the folding arithmetic; and the two "not a count of" statements.
