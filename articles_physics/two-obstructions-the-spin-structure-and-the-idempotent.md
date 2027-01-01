# __Two Obstructions: the Spin Structure and the Idempotent__

----> <a href="../articles_physics_simplified/two-obstructions-the-spin-structure-and-the-idempotent_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Two articles of the gravity series name a topological obstruction, and they name the same one. *Horizons Without a Global Structure* says "the existence of the spinor field on a manifold is obstructed by the second Stiefel–Whitney class", and *Curved Spacetime and the Biquaternion Framework* says "even the existence of the field on a manifold is a topological condition — the vanishing of the second Stiefel–Whitney class — that the copy cannot see". Both sentences are in a paragraph whose next clause is that the copies "globalise to a bundle of algebras" and that the bundle is not constructed.

*The Algebra Bundle over a Curved Base* constructs that bundle and shows that it needs no spin structure at all. So the two sentences appear to be in conflict with the construction, and this article is about the resolution. It is not a refutation: **the corpus's sentences are right, and they are about a different object than the one they sit next to.** The algebra bundle is unobstructed; the *one-sided* field is obstructed, by exactly $w_{2}$; and the chiral *half* the Weyl field occupies is obstructed, if at all, by an Euler class in a different degree.

The article therefore has two halves and one table. §*The Two Gluing Actions* recalls why the algebra has no obstruction. §*The One-Sided Field Needs a Double Cover* states and proves the $w_{2}$ theorem for the Dirac field, which confirms the corpus's sentence. §*The Value Needs an Axis* states the second obstruction and shows it vanishing on the corpus's standing setting. §*The Two Classes Are Independent* separates them, and §*Which Field Needs What* is the table.

What the article does not do is decide any physics. It does not say whether the corpus's chiral content needs a value at all, or only a projection applied to the equation, and it does not construct a field on a base where either obstruction is non-zero. Those are open and §*What Remains* says so.

## The Two Gluing Actions

**The result of the construction, in one line.** The algebra bundle $\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$ glues by $Q\mapsto\Lambda Q\Lambda^{-1}$, and $\Lambda$ and $-\Lambda$ induce the same automorphism, so the structure group is $\mathrm{SO}_{+}(1,3)$ and not its double cover. No lift of the transition functions is needed, no spin structure is used, and $w_{2}$ does not appear. The proof is the sign computation $(-\Lambda)Q(-\Lambda)^{-1}=\Lambda Q\Lambda^{-1}$ and nothing else.

**What that covers, and it is easy to over-read.** It covers every field whose gluing is by an automorphism: the frame, the connection, the material sector, the scalar, the vector. It does **not** cover the Dirac or Weyl field, because their action is not an automorphism. A reader who stops at the sign argument concludes that the framework is free of topological obstruction, and the next two sections are why that conclusion is wrong.

## The One-Sided Field Needs a Double Cover

**The action, and the representation it is.** The Dirac field transforms by left multiplication, $\tilde\Xi\mapsto\Lambda\tilde\Xi$, because its field equation is a left multiplication: the corpus's one-sided derivative is one-sided for exactly this reason, and the corpus's account of chirality as "the side on which an operator multiplies" is the same fact in another form. On $\mathbb{B}=\mathsf{M}_{2}(\mathbb{C})$, left multiplication acts on the row index and leaves the column index inert, so as a representation of $\mathrm{SL}(2,\mathbb{C})$ it is two copies of the defining two-dimensional representation — two copies of the Weyl spinor, carried on the two columns.

**The sign is visible here.** On the defining representation, $-\Lambda$ acts as $-\mathbb{1}$. So the left action is not a representation of $\mathrm{SO}_{+}(1,3)$, where $-\mathbb{1}$ is the identity, and a bundle with fibre $\mathbb{B}$ glued by it requires a lift of the $\mathrm{SO}_{+}(1,3)$ transition functions to $\mathrm{SL}(2,\mathbb{C})$.

**The theorem.** Such a lift exists if and only if $w_{2}(TM)=0$. *Sketch.* A lift of the structure group of $P$ from $\mathrm{SO}_{+}(1,3)$ to its double cover $\mathrm{SL}(2,\mathbb{C})$ is a principal $\mathrm{SL}(2,\mathbb{C})$ bundle $\tilde P$ with $\tilde P/\{\pm1\}=P$; the obstruction to its existence is the second Stiefel–Whitney class, which is the image of the extension class in $H^{2}(M;\mathbb{Z}/2)$ under the connecting map of the sequence $1\to\mathbb{Z}/2\to\mathrm{Spin}(1,3)\to\mathrm{SO}_{+}(1,3)\to1$. Where it vanishes, the associated bundle $\tilde P\times_{\mathrm{SL}(2,\mathbb{C})}\mathbb{B}$ exists and its sections are the Dirac fields.

**So the corpus's sentence is confirmed, and its scope is now exact.** The sentence is about the one-sided field. It is not about the algebra, and the algebra's freedom from $w_{2}$ does not transfer to it. That is the whole content of the section: the same group, two actions, opposite answers.

**Why the mass term does not change the gluing.** The corpus's mass couples the two parts of the field, and a coupling is a second structure on the fibre and not a change of which representation glues the bundle. A field with a mass term is still a section of the same associated bundle, so the obstruction is the same.

## The Value Needs an Axis

**The value, said as a choice of direction.** The corpus's chiral field keeps one of the two Weyl values of the Dirac field. Said algebraically the Dirac field is a $2\times2$ matrix whose two columns are its two values; said geometrically, keeping one value cuts the four-complex-dimensional fibre to a two-complex-dimensional piece. The pieces the corpus uses are not arbitrary: each is the image of $\tilde Q_{\mathrm{id}}=\tfrac12(e_{t}+i\vec u)$ with $\vec u$ a unit spacelike vector, so the choice at a point is a **unit spacelike direction**, and the whole family of choices is the unit sphere of the spacelike three-plane.

**The family is two-dimensional and the direction is its parameter.** An arbitrary two-complex-dimensional subspace of a four-dimensional space has four real parameters; the values the corpus uses have two, because the direction fixes the half. So a value is a point of $S^{2}$ and not a point of a Grassmannian, and a **global** value is a unit vector field on the spacelike three-plane bundle $E\subset TM$ — the orthogonal complement of the time direction, an oriented Euclidean rank-three bundle. With the frame in place the gluing of $E$'s sphere bundle is the frame's $\mathrm{SO}(3)$ and not the full Lorentz group, because $E$ is what the frame defines; without a frame the same family of values is a $\mathbb{C}P^{1}$-bundle associated by the Möbius action, and the two agree only after the reduction.

**The obstruction, and its degree.** A unit vector field on $E$ exists if and only if $E$ has a nowhere-zero section, which is the vanishing of the Euler class $e(E)$. For an oriented rank-three bundle that class lies in $H^{3}(M;\mathbb{Z})$, and its mod-two reduction is $w_{3}(E)$ — degree three, the rank of the fibre and not the dimension of the base. That is why it is not the class the corpus's sentence names, and why the two obstructions cannot be the same one.

**On the corpus's standing setting it vanishes identically.** Take $M\cong\mathbb{R}\times\Sigma$ with $\Sigma$ a closed three-manifold and the spacelike distribution equal to $\Sigma$'s own tangent bundle. Then $e(E)=\chi(\Sigma)\,[\Sigma]$, and $\chi(\Sigma)=0$ for every closed manifold of odd dimension, by Poincaré duality. So the value is unobstructed on that entire family, and a global Weyl field exists there. The obstruction is not empty in general — a base whose spacelike distribution is not a slice's tangent bundle could in principle carry it — but this article exhibits no such base and knows of none in the corpus.

**A second vanishing, independent of the first.** On a closed base a Lorentzian metric already forces $\chi(M)=0$, because the timelike direction is a nowhere-zero vector field and Poincaré–Hopf applies. That does not by itself say anything about $e(E)$ for a general rank-three $E$, but it removes the Euler class of $TM$ from every closed case, which is the invariant an unfamiliar reader would reach for first.

**The frame the gravity series posits hands the axis over for free.** The gravity articles do not merely allow a frame; they *posit* one, an orthonormal field identifying each tangent space with $\mathbb{B}_{\Phi}$. A frame contains a unit spacelike leg, so it produces the chiral axis with no further condition at all. The only freedom left is which leg to call the third, and that is a discrete relabelling and not a class. This is the article's account of why the second obstruction never appears in the series: not that the class vanishes by luck, but that the hypothesis the series already makes is stronger than the class and forbids it.

**What an axis is not, and the trap in reading it as a frame.** The converse is where a careless reader goes wrong: $e(E)=0$ gives **one** vector per point and not three, so it does not give a frame. If $e(E)=0$ there is a nowhere-zero section $s$, and $E\cong L\oplus\varepsilon^{1}$ with $L=s^{\perp}$ a rank-two oriented bundle; then $E$ is trivial exactly when $L$ is, which is the vanishing of $e(L)\in H^{2}(M;\mathbb{Z})$, and $w_{2}(E)=w_{2}(L)\equiv e(L)\bmod 2$. So the **integral lift** of $w_{2}$ is invisible to both $e(E)$ and $w_{2}(E)$, and no combination of those two classes detects it. A base can hand the value its axis and still refuse the frame — the same warning *The Algebra Bundle over a Curved Base* gives in another key: a class belongs to the bundle it is computed from, not to the one next door.

**The four bases, worked.**

| base | $w_{2}(TM)$ | $e(E)$ with $E$ the slice's tangent | Dirac field | value |
|---|---|---|---|---|
| $\mathbb{R}\times S^{3}$ | $0$ | $0$ | exists | exists |
| Schwarzschild exterior, $\mathbb{R}^{2}\times S^{2}$ | $0$ | $0$ | exists | exists |
| $T^{2}\times S^{2}$ | $0$ | $0$ | exists | exists |
| $\mathbb{C}P^{2}$ with a point removed | $\neq0$ | — | **does not exist** | — |

**The fourth row is the one that separates the sections.** $\mathbb{C}P^{2}$ is not spin, and removing a point leaves the class non-zero on the interior while making the manifold open and therefore Lorentzian. There the algebra bundle exists, the frame exists locally, every two-sided field exists, and the Dirac field does not. That is the sharpest single statement of the article: **a base on which the framework's algebra bundle is fine and its Dirac field cannot be written.**

## The Two Classes Are Independent

**Different degrees, different coefficients, no implication.** $w_{2}(P)\in H^{2}(M;\mathbb{Z}/2)$ and $e(E)\in H^{3}(M;\mathbb{Z})$. Neither implies the other on a general base, and no sentence that calls one "weaker" or "stronger" than the other is available without naming the base. What can be said is structural and is enough: they obstruct different objects. $w_{2}$ obstructs the gluing of the one-sided field; $e(E)$ obstructs the existence of the chiral subspace inside a field that already exists.

**Why both are needed and neither subsumes the other.** A Dirac field on a spin base exists as a section of $\tilde P\times_{\mathrm{SL}(2,\mathbb{C})}\mathbb{B}$ and needs no axis: it is the whole algebra, both columns. A Weyl field is cut to one column, so it needs the axis on top of the spin structure. The chain is therefore: algebra always; Dirac field iff $w_{2}=0$; Weyl field iff $w_{2}=0$ and $e(E)=0$.

## Which Field Needs What

| field | action | gluing | obstruction |
|---|---|---|---|
| frame, connection, material sector, scalar | automorphism | $\mathrm{SO}_{+}(1,3)$, no lift | none |
| Dirac | left regular | $\mathrm{SL}(2,\mathbb{C})$, a lift | $w_{2}(TM)=0$ |
| Weyl, chiral | left regular, cut to a value | a lift and a chiral axis | $w_{2}(TM)=0$ and $e(E)=0$, the second automatic on $\mathbb{R}\times\Sigma$ |

**The reading of the table.** The corpus's two sentences are the second row, and they are correct. The construction of the algebra bundle is the first row. The third row is the corpus's chiral content and it has two conditions, one of which is vacuous on every base the corpus uses — §*Every Base the Corpus Uses Is Spin* says why that is structural and not a coincidence.

## Every Base the Corpus Uses Is Spin

**The carrier table leaves a question it should answer rather than pose.** Its third row carries two classes, and if no base the series names has either, the row is decoration. This section answers it: none does, and not by luck.

**[Theorem] A globally hyperbolic product is spin.** Let $M=\mathbb{R}\times\Sigma$ with $\Sigma$ an orientable three-manifold. Then $TM\cong\varepsilon^{1}\oplus T\Sigma$, and $T\Sigma$ is **trivial** by Stiefel's theorem, so $TM\cong\varepsilon^{4}$ and $\Sigma$ carries three everywhere independent vector fields. The conclusion is much stronger than the vanishing of $w_{2}$, and the strength is the point: on this family a global frame is not an extra hypothesis to be granted, it is a consequence of the topology.

**[Theorem] The stationary exterior is spin.** For $M=\mathbb{R}^{2}\times S^{2}$, $w_{2}(TM)=w_{2}(TS^{2})$, and $TS^{2}$ is a complex line bundle with $c_{1}=\pm2[S^{2}]$, so $w_{2}=c_{1}\bmod 2=0$.

| base the series uses | type | global frame | $w_{2}$ | $e(E)$ |
|---|---|---|---|---|
| Minkowski $\mathbb{R}^{4}$ | product, $\Sigma=\mathbb{R}^{3}$ | yes | $0$ | $0$ |
| de Sitter, $\mathbb{R}\times S^{3}$ | product, $\Sigma=S^{3}$ | yes | $0$ | $0$ |
| FLRW with closed spatial section | product, $\Sigma=S^{3}/\Gamma$ | yes | $0$ | $0$ |
| anti-de Sitter, $\cong\mathbb{R}^{4}$ | product | yes | $0$ | $0$ |
| Schwarzschild, Reissner–Nordström, Kerr exteriors | $\mathbb{R}^{2}\times S^{2}$ | no | $0$ | $0$ |

**The corpus is not lucky, and the reason is stronger than the two theorems.** A global frame is a trivialisation of $TM$, and a trivialisation forces every characteristic class to vanish, so on the five bases of the first four rows both obstructions are absent because the hypothesis that removes them is already in force. The fifth row is the only one where the frame is merely local, and there the two theorems do the work. What remains is the corpus's *silence*: the series works on a chart whenever it does not name a base, and a chart trivialises, so the obstructions cannot appear in the sense the articles are written in.

**What this does to the two corpus sentences.** They are true, and they are true of nothing the series describes. That is not a defect in them — a statement about fields on manifolds should be stated for manifolds and not for the models — but it fixes their status: they are statements about the boundary of the corpus's model class, not about its interior. A reader who meets "$w_{2}$ may obstruct the spinor field" in *Horizons Without a Global Structure* should read it as a condition on leaving that class, and the class is left in one place only: the Euclidean sector, where the metric is positive definite, $M$ need not be a product, and $\mathbb{C}P^{2}$ becomes available.

## What Remains

**Two questions remain and one has been answered.**

- **Does the corpus's chiral content need a value at all?** This one decides how much of the article matters. If every chiral statement can be made with the Dirac field and a projection applied at the level of the *equation* rather than of the *bundle*, then the third row collapses into the second and $e(E)$ never enters. The corpus's own chirality language — the side on which an operator multiplies — is exactly that reading, and it suggests the answer is yes, no bundle-level half is needed; but the chiral action it writes is a restriction of the value to one column, and the question is which of the two is the operative one. What is no longer in question is the *cost* of the bundle-level reading: one axis, and on the corpus's setting the frame hands it over.
- **Would the programme ever want a base outside its model class?** *Answered:* no base the series names is non-spin or carries a non-zero $e(E)$ — §*Every Base the Corpus Uses Is Spin* proves it for both families and shows the frame hypothesis already forbids both classes. The question that survives is the opposite one: the Euclidean sector leaves the class, and if the programme develops one, $\mathbb{C}P^{2}$ or $K3$ become live and both obstructions with them. Until then $w_{2}$ and $e(E)$ are conditions on a door the corpus has not opened.

**A grainy base with fermions.** An additional theory in the corpus, [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), whose medium is grainy and whose particles are fermionic, inherits this condition on its base: the algebra bundle is unobstructed and the one-sided Dirac field is not.

## Summary

The algebra bundle is unobstructed because its gluing is by inner automorphisms and $\Lambda$, $-\Lambda$ induce the same one. The corpus's two sentences about the second Stiefel–Whitney class are not in conflict with that construction, because they are about the one-sided field: the Dirac field transforms by left multiplication, the left regular action is two copies of the defining representation of $\mathrm{SL}(2,\mathbb{C})$, $-\mathbb{1}$ acts as $-\mathbb{1}$ there, and the bundle therefore needs a lift of the structure group, which exists exactly when $w_{2}(TM)=0$. The chiral field needs a second thing on top of that — a chiral axis at each point, a unit vector field on the spacelike three-plane bundle — obstructed by the Euler class in $H^{3}(M;\mathbb{Z})$, which vanishes identically on $\mathbb{R}\times\Sigma$ with $\Sigma$ closed because $\chi(\Sigma)=0$. An axis is not a frame, and the gap between them is the integral lift of $w_{2}$, which neither class sees.

Neither obstruction occurs on any base the series names, and the reason is structural: the corpus's bases are globally hyperbolic products, which are spin and in fact parallelisable, and stationary exteriors $\mathbb{R}^{2}\times S^{2}$, where $c_{1}(TS^{2})=\pm2$ makes $w_{2}$ vanish; and the frame field the gravity articles posit is itself a trivialisation, which forbids every characteristic class. So the article's content is a statement about the **boundary** of the corpus's model class. $\mathbb{C}P^{2}$ with a point removed shows the boundary is real: the algebra bundle exists there and the Dirac field does not. What the article does not decide is whether the corpus's chiral content needs a bundle-level value at all, and that question is what would make the second obstruction anything other than a condition on a door the corpus has not opened.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$ | the algebra bundle, gluing by $Q\mapsto\Lambda Q\Lambda^{-1}$ |
| $\tilde P\times_{\mathrm{SL}(2,\mathbb{C})}\mathbb{B}$ | the bundle of one-sided fields, gluing by $Q\mapsto\Lambda Q$ |
| $w_{2}(TM)\in H^{2}(M;\mathbb{Z}/2)$ | the obstruction to a spin structure, hence to the one-sided field |
| $\tilde Q_{\mathrm{id}}(x)$ | the chiral projector, a point of the fibre's $S^{2}$ at each $x$ |
| $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+i\vec u)$ | the idempotent, a point of $S^{2}$ |
| $\mathcal{S}^{2}=P\times_{\mathrm{SO}_{+}(1,3)}S^{2}$ | the bundle of chiral axes, the unit sphere bundle of $E$ |
| $E\subset TM$ | the spacelike three-plane bundle, the orthogonal complement of the time direction |
| $e(E)\in H^{3}(M;\mathbb{Z})$ | the Euler class, the obstruction to a nowhere-zero section of $E$ |

## Further Reading

- [The Algebra Bundle over a Curved Base](the-algebra-bundle-over-a-curved-base.html), for the construction, the two actions and the sign argument this article takes as given.
- [Horizons Without a Global Structure](horizons-without-a-global-structure.html), for the sentence about the second Stiefel–Whitney class that this article confirms and locates.
- [Curved Spacetime and the Biquaternion Framework](curved-spacetime-and-the-biquaternion-framework.html), for the same sentence in the boundary list, and for the pointwise algebra that cannot see it.
- [The Hopf Fibration and the Biquaternion Bundle](../articles_maths/the-hopf-fibration-and-the-biquaternion-bundle.html), for the idempotents as $S^{2}$, the compact factor as $S^{3}$, and the principal bundle inside the algebra.
- [Bundles of Algebras](../articles_maths/bundles-of-algebras.html), for the general statement about which actions descend and which need a lift.
- [The Spinor Module in Biquaternionic Form and Its Lorentz Action](the-spinor-module-in-biquaternionic-form-and-its-lorentz-action.html), for the module structure of the one-sided field at a point.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the additional theory whose grainy base with a Dirac field inherits this condition.
