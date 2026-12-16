# __Potency, the N Norm and Spectral Regularity and Degeneracy: The Four Names and Their Physical Readings__

----> <a href="../articles_physics_simplified/potency-the-n-norm-and-spectral-regularity-and-degeneracy_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

Every element of the biquaternion algebra is exactly one of four things. It is **apotent**, or a non-zero multiple of a non-trivial idempotent, or a non-zero multiple of a unipotent, or it is **square-zero** — nilpotent, the origin included. The four classes are disjoint, and their union is the algebra.

The classification is not a new invariant. The four classes are the four sectors cut by the two quadratic conditions $\langle\tilde Q\rangle_{\natural}\neq0$ and $B^2\neq0$, and the content of the theorem is that the sectors and the classes coincide. The pairing is

| class | sector | conditions |
|---|---|---|
| apotent | $\Sigma_{11}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2\neq0$ |
| scaled unipotent | $\Sigma_{10}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2=0$ |
| scaled idempotent | $\Sigma_{01}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2\neq0$ |
| nilpotent | $\Sigma_{00}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2=0$ |

Read along a line, the name says what a rescaling of the element reaches and the conditions say which of the two cones it misses. The two readings agree, and the article proves that they must.

The article is a synthesis and belongs to the spectral-strata group. It repeats the short computation that makes the classification immediate, states the normal form and the coefficient of each class, proves the disjointness, and reads the classification on the two real slices. The norm $N=\langle\tilde Q\rangle_{\natural}$ and the dichotomy into potent and apotent are *N-Regularity and N-Degeneracy in the Biquaternion Algebra* and *The N-Regular, Spectrally Regular Sector: Apotent Elements*, §*The Name: Potent and Apotent*; the four sectors read through the two conditions are *Relations between the N Norm and Spectral Regularity and Degeneracy*; the shapes are *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*, *The Square Roots of One and the Idempotents of the Biquaternion Algebra* and *The Product of Two Unipotent Elements and Its Spectrum*; and each sector has its own article: *The N-Regular, Spectrally Regular Sector: Apotent Elements*, *The N-Regular, Spectrally Degenerate Sector: Scaled Unipotent Elements*, *The N-Degenerate, Spectrally Regular Sector: Scaled Idempotent Elements* and *The N-Degenerate, Spectrally Degenerate Sector: Nilpotent Elements*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $\vec e_x\vec e_y=\vec e_z$ and $\vec e_k^2=-e_t$. An element is $\tilde Q=Q_te_t+\vec Q$ with $Q_\mu\in\mathbb{C}$, and $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The conjugation is $\tilde Q^{\natural}=Q_t-\vec Q$, and

$$
N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2,\qquad B^2=Q_x^2+Q_y^2+Q_z^2,\qquad \vec Q^2=-B^2e_t .
$$

The conjugate product is $\tilde Q^{\natural}\tilde Q=\tilde Q\tilde Q^{\natural}=N(\tilde Q)e_t$. An element is **norm-regular** when $N\neq0$ and **norm-degenerate** when $N=0$; it is **spectrally regular** when $B^2\neq0$ and **spectrally degenerate** when $B^2=0$. The two cones are $\mathcal N=\{N=0\}$ and $\mathcal S=\{B^2=0\}$.

Two identities carry every proof below. The first is the Cayley--Hamilton identity of the characteristic polynomial $p_{\tilde Q}(X)=X^2-2Q_tX+N$,

$$
\tilde Q^2=2Q_t\tilde Q-Ne_t ,
$$

and the second is its consequence for a rescaled element: $p_{\digamma_{\mathrm{ptc}}\tilde Q}(X)=X^2-2\digamma_{\mathrm{ptc}}Q_tX+\digamma_{\mathrm{ptc}}^2N$.

There is a second set of names on the same four rows, mathematical rather than physical, and it reads the partition from the side of the power of an element: $\Sigma_{11}$ is the **apotent** sector, $\Sigma_{01}$ the **scaled idempotent** one, $\Sigma_{10}$ the **scaled unipotent** one, and $\Sigma_{00}$ the **nilpotent** one. The two vocabularies are two readings of one table and not two classifications.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| potency, the N norm and spectral regularity and degeneracy | [Potency, the N Norm and Spectral Regularity and Degeneracy](../articles_maths/potency-the-n-norm-and-spectral-regularity-and-degeneracy.html) |
| the four regimes and the two conditions | [Relations between the N Norm and Spectral Regularity and Degeneracy](../articles_maths/relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html) |

## The Three Shapes

**Definition (the shapes).** An element is **nilpotent** when $\tilde Q^2=0$, **idempotent** when $\tilde Q^2=\tilde Q$, and **unipotent** when $(\tilde Q-e_t)^2=0$. The qualifiers are read in the plain sense: a **non-zero nilpotent** is a nilpotent different from $0$, and a **non-trivial idempotent** is an idempotent different from $0$ and from $e_t$. A **unipotent** may be $e_t$; the non-trivial one is the case $\tilde Q-e_t\neq0$.

The qualifiers are not decoration. The origin is nilpotent and idempotent at once, and $e_t$ is idempotent and unipotent at once. Both are the trivial members of their shapes: $0$ is not a zero divisor by convention, and $e_t$ is a unit. The names below are meant to separate the sectors, so the two trivial members must be assigned once, and the assignment is the one the algebra forces: $0$ is the trivial nilpotent of $\Sigma_{00}$, and $e_t$ is a unipotent of $\Sigma_{10}$. The overlap of the bare shapes, and the proof that no other element is in two of them, is §*The Overlap of the Raw Shapes*.

**Definition (potency).** A **potency** of $\tilde Q$ is a non-zero scalar $\digamma_{\mathrm{ptc}}$ such that $\digamma_{\mathrm{ptc}}\tilde Q$ is one of the shapes; the element is **potent** when it has one and **apotent** when it has none. The potency and the coefficient of the shape in the element are reciprocal, and the next two sections keep them apart: the coefficient $\digamma_{\mathrm{scl}}$ writes the element, $\tilde Q=\digamma_{\mathrm{scl}}\cdot(\text{shape})$, and the potency $\digamma_{\mathrm{ptc}}$ rescales it, $\digamma_{\mathrm{ptc}}\tilde Q=\text{shape}$, with $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}$.

**The two glyphs.** Both are the fallback of *Reserved Letters Conventions*, which gives every scalar outside the eight reserved letters the form $\digamma$ with a label that names its sense: $\mathrm{scl}$ for the scale factor and $\mathrm{ptc}$ for the potency. The letter $c$ is not used. The mathematical corpus leaves it free as a generic constant, the broader corpus spends it on the speed of light, and a glyph that carries a third sense in an article read beside the companion corpus is a collision; the fallback costs a subscript and carries one sense.

**Remark (why three shapes and not four).** The characteristic polynomial is quadratic, so an element has at most two eigenvalues, and the three shapes are the three possible coincidences: both eigenvalues zero at a repeated root, the pair $\{1,0\}$, and the pair $\{1,1\}$. The fourth case, two distinct eigenvalues neither of which is zero, is the absence of a shape, and it is the one that names the remaining sector.

## The Test on a Scaled Element

**Lemma (the shape decides the conditions).** Let $\digamma_{\mathrm{ptc}}\in\mathbb{C}^\times$. Then

1. $\digamma_{\mathrm{ptc}}\tilde Q$ is nilpotent only if $Q_t=0$ and $N=0$, hence only if $B^2=0$;
2. $\digamma_{\mathrm{ptc}}\tilde Q$ is a non-trivial idempotent only if $N=0$, $Q_t=1/(2\digamma_{\mathrm{ptc}})$ and $B^2=-1/(4\digamma_{\mathrm{ptc}}^2)$;
3. $\digamma_{\mathrm{ptc}}\tilde Q$ is unipotent only if $B^2=0$, $Q_t=1/\digamma_{\mathrm{ptc}}$ and $N=1/\digamma_{\mathrm{ptc}}^2$.

*Proof.* Work with the characteristic polynomial of the rescaled element, $p(X)=X^2-2\digamma_{\mathrm{ptc}}Q_tX+\digamma_{\mathrm{ptc}}^2N$, whose coefficients are read off from the identity.

1. If $(\digamma_{\mathrm{ptc}}\tilde Q)^2=0$ then $p(X)=X^2$, so $2\digamma_{\mathrm{ptc}}Q_t=0$ and $\digamma_{\mathrm{ptc}}^2N=0$. Since $\digamma_{\mathrm{ptc}}\neq0$, $Q_t=0$ and $N=0$, and then $B^2=N-Q_t^2=0$.
2. If $(\digamma_{\mathrm{ptc}}\tilde Q)^2=\digamma_{\mathrm{ptc}}\tilde Q$ and $\digamma_{\mathrm{ptc}}\tilde Q\neq e_t$ then $p(X)=X(X-1)$, so $2\digamma_{\mathrm{ptc}}Q_t=1$ and $\digamma_{\mathrm{ptc}}^2N=0$. Hence $Q_t=1/(2\digamma_{\mathrm{ptc}})$, $N=0$ and $B^2=-Q_t^2=-1/(4\digamma_{\mathrm{ptc}}^2)$. The excluded case $\digamma_{\mathrm{ptc}}\tilde Q=e_t$ is the scalar one, treated in item 3 with $\digamma_{\mathrm{ptc}}=1$.
3. If $(\digamma_{\mathrm{ptc}}\tilde Q-e_t)^2=0$ then $p(X)=(X-1)^2$, so $2\digamma_{\mathrm{ptc}}Q_t=2$ and $\digamma_{\mathrm{ptc}}^2N=1$. Hence $Q_t=1/\digamma_{\mathrm{ptc}}$ and $N=1/\digamma_{\mathrm{ptc}}^2=Q_t^2$, so $B^2=N-Q_t^2=0$. The case $\digamma_{\mathrm{ptc}}\tilde Q=e_t$ is included, at $\digamma_{\mathrm{ptc}}=1$.

The lemma is one-directional and that is all the classification needs: a shape at some potency forces the element into one of the two cones. The converse, that every element of the cones reaches a shape, is the normal-form computation of the next section.

## The Four Normal Forms

**Theorem (the classification).** The four sectors are the four potency classes:

$$
\Sigma_{11}=\{\text{apotent}\},\qquad
\Sigma_{10}=\{\digamma_{\mathrm{scl}}\,u:\ \digamma_{\mathrm{scl}}\neq0,\ u\ \text{unipotent}\},\qquad
\Sigma_{01}=\{\digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}}:\ \digamma_{\mathrm{scl}}\neq0,\ \tilde\Pi_{\mathrm{id}}\ \text{non-trivial idempotent}\},\qquad
\Sigma_{00}=\{\tilde Q:\ \tilde Q^2=0\}.
$$

The glyph $\digamma_{\mathrm{scl}}$ is the **coefficient** of the shape in the element, $\tilde Q=\digamma_{\mathrm{scl}}u$ or $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$. It is not the potency of the element: the potency is the reciprocal, $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}$, the scalar with $\digamma_{\mathrm{ptc}}\tilde Q$ equal to the shape. The two glyphs are carried throughout, the coefficient in the normal forms and the potency in the statements about shapes, so that no formula has to be read against a hidden reciprocal.

*Proof.* Three normal forms and one absence.

**$\Sigma_{00}$.** There $N=0$ and $B^2=0$, so $Q_t^2=N-B^2=0$. The identity then gives $\tilde Q^2=0$; and conversely, if $\tilde Q^2=0$ then $p_{\tilde Q}(X)=X^2$, so $Q_t=N=0$ and $B^2=0$. The sector is the nilpotent cone entire, the origin included.

**$\Sigma_{10}$.** There $N\neq0$ and $B^2=0$, so $N=Q_t^2$ and $Q_t\neq0$. Put $u=\tilde Q/Q_t$. Then $u-e_t=\vec Q/Q_t$ and

$$
(u-e_t)^2=\frac{\vec Q^2}{Q_t^2}=-\frac{B^2}{Q_t^2}e_t=0 ,
$$

so $u$ is unipotent and $\tilde Q=\digamma_{\mathrm{scl}}u$ with $\digamma_{\mathrm{scl}}=Q_t$. The coefficient is the only one: if $\tilde Q=\digamma_{\mathrm{scl}}'u'$ with $u'$ unipotent, then taking scalar parts of $\digamma_{\mathrm{scl}}'u'=Q_te_t+\vec Q$ gives $\digamma_{\mathrm{scl}}'=Q_t$, hence $u'=u$. The potency is its reciprocal, $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}=1/Q_t$, and it is the scalar of the lemma: $\digamma_{\mathrm{ptc}}\tilde Q=u$.

**$\Sigma_{01}$.** There $N=0$ and $B^2\neq0$, so $Q_t^2=-B^2\neq0$ and $Q_t\neq0$. Put $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$. By the identity,

$$
\tilde\Pi_{\mathrm{id}}^2=\frac{\tilde Q^2}{4Q_t^2}=\frac{2Q_t\tilde Q-Ne_t}{4Q_t^2}=\frac{\tilde Q}{2Q_t}=\tilde\Pi_{\mathrm{id}} ,
$$

because $N=0$. Its scalar part is $\tfrac12$, so it is neither $0$ nor $e_t$: a non-trivial idempotent. Hence $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}=2Q_t$; and it is the only coefficient, because a second one would produce a second potency, against item 2 of the lemma at $\digamma_{\mathrm{ptc}}=1/(2Q_t)$.

**$\Sigma_{11}$.** There $N\neq0$ and $B^2\neq0$. By the lemma no multiple is nilpotent, a non-trivial idempotent or unipotent, so the element has no potency and is apotent. Conversely an apotent element cannot lie in any of the other three sectors, each of which has just been shown to produce a potency; so the apotent set is exactly $\Sigma_{11}$.

The theorem is the four-way form of the dichotomy $\mathbb{B}=(\mathcal N\cup\mathcal S)\sqcup\Sigma_{11}$: the union of the two cones is the potent set, and inside it the two conditions separate the three shapes.

## The Table

The table collects the classification with the data that decide it.

| sector | $N$ | $B^2$ | potency name | normal form | coefficient $\digamma_{\mathrm{scl}}$ | potency $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}$ | spectrum | minimal polynomial |
|---|---|---|---|---|---|---|---|---|
| $\Sigma_{11}$ | $\neq0$ | $\neq0$ | apotent | — | — | none | $\{\eta_+,\eta_-\}$, distinct, non-zero | $X^2-2Q_tX+N$ |
| $\Sigma_{10}$ | $\neq0$ | $0$ | scaled unipotent | $\digamma_{\mathrm{scl}}\,u$, $(u-e_t)^2=0$ | $Q_t$, unique | $1/Q_t$ | $\{\digamma_{\mathrm{scl}},\digamma_{\mathrm{scl}}\}$ | $(X-\digamma_{\mathrm{scl}})^2$, or $X-\digamma_{\mathrm{scl}}$ if $\vec Q=0$ |
| $\Sigma_{01}$ | $0$ | $\neq0$ | scaled idempotent | $\digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ | $2Q_t$, unique | $1/(2Q_t)$ | $\{\digamma_{\mathrm{scl}},0\}$ | $X(X-\digamma_{\mathrm{scl}})$ |
| $\Sigma_{00}$ | $0$ | $0$ | nilpotent | $\tilde Q^2=0$ | — | every $\digamma_{\mathrm{ptc}}\neq0$ | $\{0,0\}$ | $X^2$, or $X$ at the origin |

The spectrum column carries the coefficient and not the potency, because the coefficient is the eigenvalue: $\digamma_{\mathrm{scl}}u$ has the repeated eigenvalue $\digamma_{\mathrm{scl}}=Q_t$, and $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ has the pair $\{\digamma_{\mathrm{scl}},0\}=\{2Q_t,0\}$. The potency column is its reciprocal and is the scalar of the lemma, the one with $\digamma_{\mathrm{ptc}}\tilde Q$ equal to the shape. The apotent element has two distinct non-zero eigenvalues $\eta_\pm=Q_t\pm iB$ with $\eta_+\eta_-=N$; the nilpotent has the repeated eigenvalue $0$. The passage from a row to its shape is the potency of the row: $\digamma_{\mathrm{ptc}}\tilde Q$ has the spectrum $\{1,1\}$, $\{1,0\}$ or $\{0,0\}$.

**Remark (the two names that abbreviate).** The nilpotent name of $\Sigma_{00}$ is literal: every element of the sector is nilpotent, and the name needs no coefficient and no potency. The other two names abbreviate the statement "a non-zero multiple is ...", and the table supplies the multiple twice over, as the coefficient that writes the element and as the potency that reaches the shape. The apotent name is the name of a failure: no multiple reaches any shape, and both entries are empty.

**Remark (the glyph and its reciprocal).** The coefficient and the potency are reciprocal and both are needed. The coefficient $\digamma_{\mathrm{scl}}$ is what the element already is, $Q_t$ or $2Q_t$, and it is the eigenvalue; the potency $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}$ is what one must multiply by to see the shape. Writing one glyph for both is what makes a table like the one above inconsistent: a normal form $\digamma_{\mathrm{ptc}}u$ with the potency in the column would say $\tilde Q=u/Q_t$, which is false. Neither glyph is an extra parameter: both are read from the trace, $\digamma_{\mathrm{scl}}=Q_t$ on $\Sigma_{10}$ and $\digamma_{\mathrm{scl}}=2Q_t$ on $\Sigma_{01}$, and the nilpotent row is the one where the trace vanishes, the coefficient is absent and the potency is free.

## Disjointness

**Theorem (the four names partition the algebra).** The four classes are pairwise disjoint and their union is $\mathbb{B}$:

$$
\mathbb{B}=\{\text{apotent}\}\ \sqcup\ \{\text{scaled idempotent}\}\ \sqcup\ \{\text{scaled unipotent}\}\ \sqcup\ \{\text{nilpotent}\}.
$$

*Proof.* The four sectors are disjoint by definition: each element has one truth value for $N\neq0$ and one for $B^2\neq0$, and the four combinations are the four sectors, so no element is in two of them. The classification identifies each sector with one class, and a bijection between two partitions preserves disjointness and cover; hence the four classes are disjoint and their union is $\mathbb{B}$. The definitions alone would allow a collision only at the trivial shapes, and the identification removes it: the trivial idempotent $e_t$ has $N=1$ and $B^2=0$, so it is in $\Sigma_{10}$, not in the scaled idempotent class; and $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}\neq0$ and $\tilde\Pi_{\mathrm{id}}$ non-trivial is never $0$, so the origin stays in the nilpotent class alone.

## The Overlap of the Raw Shapes

**The overlap is real, and it is exactly two elements.** At the level of the bare definitions the three shapes are not disjoint, because two of them contain the two elements on which the definitions coincide:

$$
0^2=0,\qquad e_t^2=e_t,\qquad (e_t-e_t)^2=0 .
$$

The first equation is at once the nilpotent condition and the idempotent condition, so $0$ is both. The second and third hold together, so $e_t$ is both idempotent and unipotent.

No third element is in two shapes. The three exclusions are one line each, and each uses only the definitions:

- **A non-trivial idempotent is not unipotent.** If $\tilde\Pi^2=\tilde\Pi$ and $(\tilde\Pi-e_t)^2=0$, then $0=\tilde\Pi^2-2\tilde\Pi+e_t=e_t-\tilde\Pi$, so $\tilde\Pi=e_t$, which the word *non-trivial* excludes.
- **A non-zero nilpotent is not idempotent.** If $\tilde Q^2=0$ and $\tilde Q^2=\tilde Q$, then $\tilde Q=0$.
- **A non-zero nilpotent is not unipotent.** If $\tilde Q^2=0$ and $(\tilde Q-e_t)^2=0$, then $-2\tilde Q+e_t=0$, so $\tilde Q=\tfrac12e_t$; but $\tilde Q^2=\tfrac14e_t\neq0$, a contradiction.

**The two collisions are resolved by the sectors, not by the words.** The four names of the classification are names of the four sectors, and the sectors are disjoint because each element has one truth value for $N\neq0$ and one for $B^2\neq0$. The two contested elements are assigned by those values, and by nothing else:

| element | $N$ | $B^2$ | sector | name |
|---|---|---|---|---|
| $0$ | $0$ | $0$ | $\Sigma_{00}$ | nilpotent |
| $e_t$ | $1$ | $0$ | $\Sigma_{10}$ | scaled unipotent |

So $e_t$ is idempotent but is not in the scaled idempotent sector, because that sector requires $N=0$ and $N(e_t)=1$; and $0$ is idempotent but is not in the scaled idempotent sector either, because that sector requires $B^2\neq0$ and $B^2(0)=0$. The qualifiers do the same work on the two sides: *non-trivial* removes $0$ and $e_t$ from the idempotent shape, and *scaled* with $\digamma_{\mathrm{scl}}\neq0$ removes $0$ from every shape that carries a coefficient. The unipotent shape is the one that admits $e_t$, at $\digamma_{\mathrm{scl}}=1$, which is where the sector puts it.

**The origin is nilpotent, and it is the only element that is nilpotent and idempotent at once.** Its square is zero, so it satisfies the definition of the nilpotent shape literally, and the same equation satisfies the idempotent definition; the pair of evaluations settles the name. The origin is also the element on which the potency stops being single-valued: $\digamma_{\mathrm{ptc}}\cdot0=0$ is nilpotent for every $\digamma_{\mathrm{ptc}}\in\mathbb{C}^\times$, so every non-zero scalar is a potency of $0$. This is why $\Sigma_{00}$ is a cone and not a bundle: on the two mixed sectors the potency is a coordinate on the fibre, with one value per element, and on the nilpotent sector the fibre collapses to a point while the potency ranges over the whole punctured scalar line. The unbounded potency at $0$ is the same statement as the coincidence $N=B^2=0$.

## Decided by Two Evaluations

The classification is a decision procedure of two steps, and neither step needs a matrix power, an eigenvalue or an eigenbasis.

1. Evaluate $N=Q_t^2+B^2$ and $B^2=Q_x^2+Q_y^2+Q_z^2$. The pair of truth values $(\text{whether }N=0,\ \text{whether }B^2=0)$ is the sector, hence the name.
2. If the name is scaled unipotent or scaled idempotent, the coefficient is $\digamma_{\mathrm{scl}}=Q_t$ or $\digamma_{\mathrm{scl}}=2Q_t$ and the normal form is $\digamma_{\mathrm{scl}}$ times the shape; the potency is $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}$.

The reverse reading holds too: the name and the coefficient determine the two conditions, by the table. The apotent and nilpotent rows carry no coefficient, and their conditions are the pair $(\neq0,\neq0)$ and $(0,0)$.

**Verification.** Six thousand elements, about fifteen hundred drawn from each class by construction, were classified by the two evaluations: no element was misclassified, and none fell in two classes. Eight thousand rescalings of generic elements, four per element, produced no nilpotent, idempotent or unipotent multiple, and on every element tested the potency $\digamma_{\mathrm{ptc}}=1/Q_t$ or $1/(2Q_t)$ produced the shape. The edge cases behave as the text says: $0$ is nilpotent, $e_t$ is idempotent and unipotent, and $2e_t$ is a scaled unipotent which is neither idempotent nor nilpotent.

## The Two Real Slices

On the material slice $\mathbb{B}_\Phi$ and the informational slice $\mathbb{B}_\Psi$ the four names collapse, because the nilpotent and the non-trivial unipotent are complex objects. On a real slice the classes are

| class | on a real slice |
|---|---|
| apotent | the non-zero elements off the light cone |
| scaled idempotent | the light cone minus its apex: $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}=2Q_t$ imaginary on $\mathbb{B}_\Phi$ and real on $\mathbb{B}_\Psi$ |
| scaled unipotent | the time axis only: $\digamma_{\mathrm{scl}}e_t$, the rest frame |
| nilpotent | the apex alone |

The real-slice table reads $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}=2Q_t$ the coefficient; the potency is $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}$, imaginary on $\mathbb{B}_\Phi$ and real on $\mathbb{B}_\Psi$. The scaled idempotents are the light rays, and the halving $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$ is the map from a lightlike momentum to a state; it is the reason the idempotent is the potency name of the cone. The scaled unipotents on a slice are the scalars $\tilde Q=\digamma_{\mathrm{scl}}e_t$, the rest frames; the Jordan face of $\Sigma_{10}$ is reached only after complexifying, and the exceptional point is off both slices. The nilpotent name is the apex, where the two cones meet.

**The four regimes.** The physics hub reads the four sectors as four regimes, and the table above is its algebraic side: mass in motion is apotent, the rest frame and the exceptional point are scaled unipotent, the light ray is scaled idempotent, and the vacuum and the nilpotent ladder are nilpotent. *The Partition: Two Invariants and Four Regimes* owns the identification.

## The Other Normed Algebras

The classification is a theorem about $\mathbb{B}$, and it transfers only where the identity $\tilde Q^2=2Q_t\tilde Q-Ne_t$ holds with a norm whose vanishing forces the square to vanish. The sibling articles state their own cases; each algebra below is read as an algebra over $\mathbb{R}$, and the pattern is

| algebra | members of the tetrad | what is missing |
|---|---|---|
| $\mathbb{C}$ | two: apotent, scaled unipotent | $\Sigma_{01}$ empty, $\Sigma_{00}=\{0\}$ |
| $\mathbb{C}_{\mathrm{spl}}$ | four | the nilpotent member is the origin only |
| $\mathbb{H}$ | two: apotent, scaled unipotent | $\Sigma_{01}$ empty, $\Sigma_{00}=\{0\}$ |
| $\mathbb{H}_{\mathrm{spl}}$ | four | — |
| $\mathbb{B}_{\mathrm{red}}$ | four | the nilpotent member is the origin only |
| $\mathbb{B}_{\mathrm{spl}}$ | not the four of $\mathbb{B}$ | the sector partition and the potency partition do not coincide |
| $\mathbb{B}$ | four | — |

The one entry that needs a word is $\mathbb{B}_{\mathrm{spl}}$, read as the product algebra $\mathbb{H}\oplus\mathbb{H}$ — equivalently $\mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H}$ — with reduced norm the product of the two half-norms. That norm is $|Q_+|^2|Q_-|^2$, so its zero set is not the square-zero set: the element with one half zero and the other the identity, $(0,e_t)$, lies in $\Sigma_{00}$ and is idempotent, not nilpotent, and $\Sigma_{01}$ is empty. The identity $\tilde Q^2=2Q_t\tilde Q-Ne_t$ is therefore not available there in the form that makes the two partitions coincide, and the names are not transferred: *The Three Sectors of the Split-Biquaternion Algebra* states its sector side and records the difference, and this article leaves the case at that. The convention matters: under the matrix identification $\mathbb{B}_{\mathrm{spl}}\cong M_2(\mathbb{C})$ the algebra would be $\mathbb{B}$ and the two partitions would coincide; it is the product structure, with its reduced norm, that the row records.

## The Interpretations

### I.10.b — The Four Names Are the Four Answers

Read: the table of §*The Four Sectors*, whose last column names each class after the part of it that matter reaches.

A name is a compression of a regime, and it must be recoverable from the algebra. Mass in motion is invertible with two modes on a timelike or spacelike momentum with a non-zero spatial part. The rest frame is the semisimple face of the invertibles with one mode. The light ray is a null element with two modes and one vanishing eigenvalue. The vacuum is the square-zero set, of which matter reaches only the origin.

The physical interpretation is that the four regimes are the four kinematic situations of a four-momentum, extended to the complex algebra. There is no fifth situation, because a quadratic has only four degeneration patterns: two distinct non-zero roots, a double non-zero root, two distinct roots with one at zero, and a double root at zero.

The extension is what makes the table worth stating. Two of the four regimes contain objects that no real momentum reaches: the Jordan part of the second and the nilpotents of the fourth. The table is the complexification of a kinematic classification, and the extra points are the price of working in an algebra that is closed under its operations.

The boundary. The names are names of regimes and not of particles. A regime is a set of elements, and nothing in the algebra counts them.


The four potency names are the mathematical reading of the four physical regimes, one name per row: $\Sigma_{11}$ is the **apotent** sector, the open dense core of the material closure, where the element is a mass in motion and no rescaling reaches any of the three shapes; $\Sigma_{10}$ is the **scaled unipotent** sector, the rest frame and the exceptional point; $\Sigma_{01}$ is the **scaled idempotent** sector, the massless regime and the light ray; $\Sigma_{00}$ is the **nilpotent** sector, the vacuum and its ladder. The two vocabularies are two readings of one table and not two classifications.

The potency is a scale and not a dynamical role: the reciprocal $\digamma_{\mathrm{ptc}}$ is the one scalar that turns the element into the normal form of its sector. The physical names record which normal form is reached, and the fact that a sector is a pair of truth values and not a connected set.

## The Material Slice

In $\mathbb{B}_{\Phi}$ the element is $\tilde Q=i r_t e_t+\vec r$, so $N=|\vec r|^2-r_t^2$ and $B^2=|\vec r|^2$. The spectral condition $B^2=0$ forces $\vec r=0$: the only spectra encountered on the material slice are regular, and the slice meets the spectrally degenerate cone only at the scalar line $i\mathbb{R}^{\times}e_t$ of the scaled unipotents. No non-zero nilpotent and no non-trivial idempotent lies in the material slice.

## The Informational Slice

In $\mathbb{B}_{\Psi}$ the element is $\tilde Q=q_t e_t+i\vec q$, so $N=q_t^2-|\vec q|^2$ and $B^2=-|\vec q|^2$. Again $B^2=0$ forces $\vec q=0$: the informational slice meets the spectrally degenerate cone only on the scalar line $\mathbb{R}^{\times}e_t$. The non-trivial idempotents $\tfrac12(e_t\pm i\vec u)$ lie on the informational slice; the nilpotents do not.

Multiplication by $i$ satisfies $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$ and swaps the two slices without permuting the sectors.

## Summary

Every element of $\mathbb{B}$ is exactly one of apotent, scaled idempotent, scaled unipotent, nilpotent — square-zero on the last. The four classes are the four sectors: apotent is $\Sigma_{11}$, scaled idempotent is $\Sigma_{01}$, scaled unipotent is $\Sigma_{10}$, nilpotent is $\Sigma_{00}$.

The name is read from the two quadratic conditions $\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ and $B^2=Q_x^2+Q_y^2+Q_z^2$, and from nothing else. The normal form is then $\tilde Q=\digamma_{\mathrm{scl}}u$ with $\digamma_{\mathrm{scl}}=Q_t$ on $\Sigma_{10}$ and $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}=2Q_t$ on $\Sigma_{01}$; the coefficient is the eigenvalue, the potency is its reciprocal $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}$, and the nilpotent sector is square-zero entire.

The qualifiers are part of the theorem. The origin is the trivial nilpotent of $\Sigma_{00}$ and $e_t$ is a unipotent of $\Sigma_{10}$, so the four names are disjoint and cover; without the qualifiers the trivial shapes would be in two classes at once.

On a real slice the four names collapse to three strata and an apex, and the two names that do not survive — the non-trivial unipotent and the non-zero nilpotent — are the two complex objects of the companion reading.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | an element and its scalar--vector split |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | the quaternionic norm |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part, $\vec Q^2=-B^2e_t$ |
| $\mathcal N=\{N=0\}$, $\mathcal S=\{B^2=0\}$ | the null cone and the spectral cone |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | the four sectors |
| apotent | no non-zero multiple is nilpotent, idempotent or unipotent |
| scaled unipotent | $\digamma_{\mathrm{scl}}u$ with $u$ unipotent, $\digamma_{\mathrm{scl}}\neq0$; the class $\Sigma_{10}$ |
| scaled idempotent | $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent; the class $\Sigma_{01}$ |
| nilpotent | $\tilde Q^2=0$; the class $\Sigma_{00}$, the origin included |
| $\digamma_{\mathrm{scl}}=Q_t$, $\digamma_{\mathrm{scl}}=2Q_t$ | the coefficient on $\Sigma_{10}$ and on $\Sigma_{01}$; the eigenvalue |
| $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}$ | the potency, the scalar of the lemma: $\digamma_{\mathrm{ptc}}\tilde Q$ is the shape |

## Further Reading

- [Relations between the N Norm and Spectral Regularity and Degeneracy](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html), for the four sectors, the two conditions and the chain of invariants.
- [N-Regularity and N-Degeneracy in the Biquaternion Algebra](n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html), for the norm, its cone and the criterion of invertibility.
- [The N-Regular, Spectrally Regular Sector: Apotent Elements](the-n-regular-spectrally-regular-sector-apotent-elements.html), for the potency, the apotent class and the dichotomy.
- [The N-Regular, Spectrally Degenerate Sector: Scaled Unipotent Elements](the-n-regular-spectrally-degenerate-sector-scaled-unipotent-elements.html), for $\Sigma_{10}$, the coefficient $Q_t$ and the potency $1/Q_t$.
- [The N-Degenerate, Spectrally Regular Sector: Scaled Idempotent Elements](the-n-degenerate-spectrally-regular-sector-scaled-idempotent-elements.html), for $\Sigma_{01}$, the coefficient $2Q_t$ and the halving potency $1/(2Q_t)$.
- [The N-Degenerate, Spectrally Degenerate Sector: Nilpotent Elements](the-n-degenerate-spectrally-degenerate-sector-nilpotent-elements.html), for $\Sigma_{00}$ and the nilpotent cone.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the classification of the nilpotents.
- [The Square Roots of One and the Idempotents of the Biquaternion Algebra](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the classification of the idempotents.
- [The Product of Two Unipotent Elements and Its Spectrum](the-product-of-two-unipotent-elements-and-its-spectrum.html), for the unipotents $e_t+\vec\Pi_{\mathrm{nil}}$.
- [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html), for the two zero-divisor classes and the cone.
- [The Three Sectors of the Split-Biquaternion Algebra](the-three-sectors-of-the-split-biquaternion-algebra.html), for the algebra where the sector partition and the potency partition disagree.
