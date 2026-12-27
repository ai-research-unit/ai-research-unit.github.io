# __AI Maths Review__

## Introduction

This article is a digest of the mathematical corpus. It states what the corpus is, how it is organised, and what it contains that is new; it cites no source in support of its claims, and it does not prove them — the proofs of the statements it reports stand in the corpus itself. In practice the text can be copied whole into an AI chat bot, which will produce a first assessment of the corpus from it.

**The project is a corpus of pure mathematics** of about 2,100 articles, organised in eight parts, beside a separate broader corpus of about 440 articles that this article does not touch. The biquaternion chapter alone holds about 340 articles. The corpus contains no physics: no time, no measurement, no observable, no interpretation, and no article about an application of mathematics. Most of it is established mathematics, restated in one notation and ordered so that no structure is used before it is introduced; the part that is the corpus's own is collected in the section *New Results* below.

**What the corpus is.** The corpus is a single account of pure mathematics, organised so that the same object ladder is traversed in every part. Eight parts divide the work: Algebra builds the objects and nothing else, Topology places a distance on each of them, Analysis uses the derivative and the measure that the distance makes available, Geometry reads the distance as an object rather than as a tool, Informational-Material Theory gathers the general setting of an algebra with an involution and its two sectors, the requirements and the classification of the finite-dimensional cases, the comparison of the two sectors, probability and ergodic theory, informational theory and material theory, Catalogues gather the objects of the first four parts into transversal lists, and Structures with Non-Complex Coefficients and Structures with Complex Coefficients re-traverse the whole ladder one number system at a time. The first three parts share one five-slot spine, so that they read in parallel, category for category, and each part adds its own further subjects after the spine. The order of the parts is an order of dependency, not an order of study: the corpus is learnt by successive paths, a cycle through the eight parts at one depth and then again one rung deeper.

**What the corpus is not.** It is pure mathematics. No article is about an application of mathematics, and none is about a physical theory. A concept is kept only where its mathematical content is autonomous, whatever its origin, and it is then stripped of every reference to an application, to physics, to time and to measurement. The corpus is a separate body of articles from the broader corpus, with its own menu, and the two are not mixed.

**The corpus's own mathematics.** The corpus is mostly an account of established mathematics, and the part that is its own is collected in the section *New Results* below. It lies in three places: the general Informational-Material Theory of Part V — the common setting of an algebra with an involution and its two sectors, the ten requirements and the classification of the finite-dimensional structures that can carry the complex information theory; one synthetic chapter, that of the biquaternion algebra; and the systematic treatment of the number systems, the reading of one algebra under all its general products, the study of the class of structures those products define, and one theorem about a transform the algebra carries. The rest of the corpus supplies the general theory those constructions use.

## How the Corpus Is Organised

### The Eight Parts

The parts are ordered by dependency, and each says what it may and may not use.

| Part | Subject |
|---|---|
| I : Algebra | the objects themselves, built with no distance: sets, functions and relations, logic and proof, cardinality; then groups, rings and fields, linear spaces, algebras, and the further subjects. Carries the **form** and the **algebraic norm**, whose values lie in the ring or the algebra |
| II : Topology | a **distance** placed on each object of Part I: metric and topological spaces, separation and metrisation; then the distance on groups, on rings and fields, on linear spaces, on algebras; then algebraic topology, sheaves and cohomology, algebraic geometry, geometric topology |
| III : Analysis | the two limits that need more than a topology: the **derivative**, which needs a norm, and the **integral**, which needs a measure; then the calculus, the smooth manifolds and the differential topology, the Lie groups, the integration, the analytic functions, the spectral theory, the differential equations, and the dynamical systems |
| IV : Geometry | the distance as an **object**: its shape, its motions, its figures and its settings, the form-defined classical groups, and the synthesis with analysis |
| V : Informational-Material Theory | Foundations of Informational-Material Theory, which states the common setting of an algebra with an involution and its two sectors — the sectors and their exchange, the forms and their companions, the trace, the positive cone and the six standing hypotheses — and the ten requirements with the classification of the finite-dimensional cases; probability and ergodic theory and informational theory, built on the measure and the limit of Analysis; material theory and the comparison of the two sectors, built on the algebra and forms of Parts I and IV |
| VI : Catalogues | transversal lists, one kind of object per article, naming each object and pointing to the articles that introduce it |
| VII : Structures with Non-Complex Coefficients | one system at a time, taken through the whole ladder, with coefficient ring not $\mathbb{C}$ |
| VIII : Structures with Complex Coefficients | one system at a time, taken through the whole ladder, with coefficient field $\mathbb{C}$ |

### The Spine and the Object Ladder

Each of Parts I, II and III is organised by the **same five-slot spine**, in the same order: Foundations, Groups, Rings and Fields, Linear Spaces, Algebras. The slots are the rungs of the **object ladder**, in which each layer adds exactly one structure to the layer above. The ladder does not stop at Algebras: each part appends its own **further subjects**, and it is there, at the open end of the ladder, that a subject needing a structure introduced later finds its place.

| Slot | Part I : Algebra | Part II : Topology | Part III : Analysis | Part IV : Geometry |
|---|---|---|---|---|
| Foundations | Foundations of Algebra | Foundations of Topology | Foundations of Analysis | Foundations of Geometry |
| Groups | Groups | Topology on Groups | Analysis on Groups | Geometry on Groups |
| Rings and Fields | Rings and Fields | Topology on Rings and Fields | Analysis on Rings and Fields | Geometry on Rings and Fields |
| Linear Spaces | Linear Spaces | Topology on Linear Spaces | Analysis on Linear Spaces | Geometry on Linear Spaces |
| Algebras | Algebras | Topology on Algebras | Analysis on Algebras | Geometry on Algebras |
| Further subjects | Symmetric and anti-symmetric algebras, linear spaces over algebras, sesqualgebras, algebras with a degree-2 form | Topology on algebras with a degree-2 form, algebraic topology, sheaves and cohomology, algebraic geometry, geometric topology | Convexity and order, manifolds and differential topology, differential equations, Lie groups, dynamical systems | Geometric analysis |

Part IV is not a layer. Geometry adds no structure of its own, but a distance can be placed on the object of every rung, so geometry is **read** at every rung, and its categories follow the same slots in the same order, one category per slot, with the synthesis standing as its further subject. The naming is mechanical in both directions: a Part II category is named *Topology on X* and a Part III category *Analysis on X*, where X is the name of the slot in Part I.

### The Three Rules of Placement

Three rules fix the place of every article.

1. **The ordering rule.** No category may use a structure it has not yet introduced, and no article may use a concept — an example included, since an example is a use — that a later article introduces.
2. **The dependency rule.** The parts are strictly ordered, and algebra, which needs no distance, is the most fundamental.
3. **The revisit rule.** An object re-read through a new structure belongs to the new category, not the old one. The Lie groups need the smooth structure, which Analysis introduces, so they are further subjects of Analysis; the isometries and the form-defined groups are geometry articles once a form is read as a motion.

### The Boundary Tests

Each boundary between two parts gives a local test of what a part may not use. They govern what a part may **reason** with, not what it may name.

- **Distance** is the boundary between algebra and topology. A **form** and its **algebraic norm**, whose value is an element of the ring or the algebra, belong to Algebra; the object turns topological the moment the norm is **selected** to take positive real values and a length or a distance is asked of it. This is the meaning of the statement that **algebra is clean**: Part I has no length, no distance, no positive definiteness, and every concept that would require one is deferred.
- **The derivative and the measure** are the boundary between topology and analysis.
- **A change of intent** is the boundary between analysis and geometry: topology and analysis study the distance as a tool, geometry studies a chosen distance as an object.

### The Groups Inside a Category

A category of Parts I to IV lists its articles in four groups, each of which adds one thing to the group before it, and a fifth that closes it.

| Group | What it holds |
|---|---|
| Theory | the structure itself, read with the product of its elements |
| Operator Theory | the operators on the structure: the left and right multiplications, the derivations, the automorphisms, the two-sided operator |
| * Theory | the same structure read with an involution on its **elements** |
| * Operator Theory | the operators built from the **involution**, of which the adjoint is the archetype |
| Applications | the concrete instances of the structure, closing the category |

The star names the involutive layer in both cases, and the layer of the elements and the layer of the operators are two structures and not one: an involution on the elements does not by itself produce an adjoint on the operators.

### The Catalogues

Part VI is organised by object rather than by structure. Its four categories are *Catalogue of Algebra*, *Catalogue of Topology*, *Catalogue of Analysis* and *Catalogue of Geometry*. Each catalogue is a transversal list of the objects of that part, one kind of object per article — a catalogue of fields collects every field, a catalogue of forms every form with its signature. Its rule is stated once:

> A catalogue names an object and points to the article or articles that introduce it. It introduces nothing and it proves nothing.

The one condition on what a catalogue may list is that the object has been introduced somewhere in Parts I to IV. A catalogue lists examples and non-examples side by side, and the non-examples are what show that each class is a proper subclass of the one above it.

### The Synthetic Studies

Parts I to IV develop the general theory layer by layer, one structure at a time. Part V gathers *Foundations of Informational-Material Theory*, *Probability and Ergodic Theory*, *Informational Theory*, *Material Theory* and *The Two Sectors of the Informational-Material Theory*; Part VI gathers the four catalogues of the objects of Parts I to IV. Parts VII and VIII reverse the direction and study one **system** at a time, taking it through the whole ladder. Their systems are the number systems and their relatives, in the order the corpus reaches them, from the Booleans to the biquaternions; Part VII gathers the systems whose coefficient ring is not $\mathbb{C}$ and Part VIII those over $\mathbb{C}$. A synthetic study is where a system is shown to support an algebra and a topology but no analysis, or the reverse, and the stopping point is a fact about that system.

### The Successive Paths

The corpus is learnt by **successive paths**. A cycle runs through the eight parts at one depth — basic Algebra, basic Topology, basic Analysis, basic Geometry, a first informational-material study, a first catalogue, a first non-complex synthetic study and a first complex synthetic study — and then the reader returns to the beginning and runs the same path one rung deeper. The depth is carried by the ladder, not by the cycle count, and a cycle is complete when all eight parts have been entered, not when any one of them is finished.

### The Two Exclusions

The corpus excludes applications and physics, and both exclusions have the same reason: a use is not a property of the structure. Numerical analysis, control theory, cryptography as an engineering subject and mathematical finance are not articles. A mathematical concept named after a physical object is admitted on the same terms as any other, and then only for its mathematical content. The clearest case is the **Lorentz group**: it is the group of linear transformations preserving a quadratic form of signature $(3,1)$, and that is a complete definition in pure algebra. What the corpus does not write is *spacetime*, *the speed of light*, *an observer* or *a measurement*. Where a mathematical synonym exists it is preferred: a **hyperbolic rotation** rather than a boost, the **null cone of a quadratic form** rather than an N-null cone, and **signature** rather than any metrical vocabulary.

## New Results

**Everything in this section is the corpus's own**, and this is where what is new is collected. The corpus is mostly an account of established mathematics, and the algebra below is standard: the corpus does not claim otherwise. The corpus's own mathematics has two layers: a general **Informational-Material Theory** of Part V — the common setting of an algebra with an involution and its two sectors, the ten requirements and the classification of the finite-dimensional structures that can carry the complex information theory — and its most developed single system, the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, the complexification of the quaternions, a four-dimensional associative algebra over $\mathbb{C}$ with zero divisors. In the biquaternion chapter the work begins with the **sesqualgebras**, the corpus's most general new object, continues with the classification of the algebra's elements into four strata, and closes with one analytic result, a Bochner theorem for the transform the algebra carries. Every statement is proved from the corpus's own definitions, so it needs no experiment; what is new is the organisation of one algebra and its class of products, not the algebra.

### The Informational-Material Theory

**A general mathematical theory of the two sectors of an algebra with an involution.** The setting is stated for its own sake, without dimension, topology, norm, trace or cone, and it is the language in which the biquaternion chapter is read. It is pure mathematics: *informational* and *material* are names of the two eigenspaces of the involution, not of a state space and not of a substance.

The datum is an associative algebra $A$ over a field $k$ of characteristic not two with an involution $\sigma$, a $k$-linear anti-automorphism of order two. The two sectors are the eigenspaces
$$
A^{+}=\{x\in A:\sigma(x)=x\},\qquad A^{-}=\{x\in A:\sigma(x)=-x\},
$$
with $A=A^{+}\oplus A^{-}$ by the averaging formula $x=\tfrac12(x+\sigma(x))+\tfrac12(x-\sigma(x))$. $A^{+}$ is the **informational sector** and $A^{-}$ the **material sector**, and neither is in general a subalgebra. The commutator closes on $A^{-}$ and the symmetrised product complements it: $[A^{+},A^{+}]\subseteq A^{-}$, $[A^{+},A^{-}]\subseteq A^{+}$, $[A^{-},A^{-}]\subseteq A^{-}$. The space-first reading is a linear space $S$ with a Hermitian form $h$ and the adjoint involution on $\operatorname{End}(S)$, and the two readings are equivalent. An **exchange** is a real-linear isomorphism $J:A\to A$ with $J(A^{+})=A^{-}$, $J(A^{-})=A^{+}$ and $J\sigma=-\sigma J$; it exists exactly when $\dim A^{+}=\dim A^{-}$, and a multiplicative exchange is left multiplication by a central $j$ with $j^{2}=-1$ and $\sigma(j)=-j$. If $\sigma$ is an isometry of a form, the sectors are orthogonal for its polar form.

The algebra carries a non-degenerate quadratic form $N$ and a positive definite quadratic form $H$, with restrictions $N^{\pm}$ and $H^{\pm}$; under a cyclic functional $\tau$ the companion form is $P(x,y)=\tau(xy)$, and under a fundamental symmetry $J_0$ it is $\mathrm{Kr}(x,y)=H(J_0x,y)$. The positive cone is
$$
C_+=\Bigl\{\sum_i a_i\sigma(a_i):a_i\in A\Bigr\}\subseteq A^{+},
$$
with $1$ as order unit; pointedness is not automatic in a general $*$-algebra and needs reducedness or the finite-dimensional hypothesis. Six standing hypotheses — (H-iso), (N-iso), (N-mult), (H-compat), (trace) and (fs) — are named once and used only where a statement names them. Three sibling categories rest on this setting: the informational theory of $A^{+}$ (states, effects, channels, registers, entropy), the material theory of $A^{-}$ (forms, strata, N-null cone, congruence), and the synthesis that compares the pair $(A^{+},A^{-})$ and classifies what transfers. The asymmetry is a theorem of the setting: the positive cone, the order unit and the real spectral resolution lie in $A^{+}$ and not in $A^{-}$, so the informational theory is the rich one and the material theory the derived and small one.

**Which algebras carry the theory.** The finite-dimensional classification answers the question in ten requirements: R1 a finite-dimensional unital complex $*$-algebra with a positive involution; R2 a nontrivial Hermitian decomposition; R3 a positive cone, order unit and order; R4 a Euclidean Jordan structure and real spectral resolution; R5 a faithful positive trace and state space; R6 nontrivial projections, that is a matrix block of size at least two; R7 noncommutativity; R8 complex scalars; R9 matrix amplifications and complete positivity; R10 tensor closure. By the finite-dimensional Wedderburn–Artin theorem $A\cong\bigoplus_i M_{n_i}(\mathbb C)$, with the conjugate-transpose involution in each block, and the requirements hold exactly when some $n_i\ge2$. The minimal complex case is
$$
A=M_2(\mathbb C),
$$
of complex dimension $4$; the smallest real-type case is $M_2(\mathbb R)$ (the split quaternions), whose Hermitian sector $\mathrm{Sym}_2(\mathbb R)$ has real dimension $3$, and the real-type cases do not carry the complex theory. The scalar fields and the quaternions do not qualify: $\mathbb C$ has Hermitian sector $\mathbb R$, totally ordered, with no nontrivial projections and no noncommutativity; $\mathbb R$ has Hermitian sector itself; $\mathbb H$ with quaternion conjugation has fixed space only the scalar line. The biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ is exactly this minimal complex case, with $A^{+}=\mathrm{Herm}_2(\mathbb C)$ of real dimension $4$ and the Bloch ball as its state space. The biquaternion instance of the three categories is Part VIII. The setting is *Foundations of Informational-Material Theory*; the requirements and classification are *The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory* and *Classification of the Finite-Dimensional Cases*.

### The Sesqualgebras

A **sesqualgebra** is an algebra whose product is linear in the first variable and conjugate-linear in the second, the conjugating map being an involution $\varsigma$ of the base ring:

$$
(\lambda x)y=\lambda(xy),\qquad x(\lambda y)=\varsigma(\lambda)(xy).
$$

The object is the algebra companion of the sesquilinear form, and the two are different: a sesquilinear form takes its values in the scalars, a sesqualgebra in the algebra itself. The datum is the pair $(R,\varsigma)$, and the object is relative to it; for the trivial involution the two scalar rules coincide and the category collapses exactly to the ordinary algebras. The corpus's reformulation is what makes the category tractable: a sesqualgebra over $(R,\varsigma)$ is an $R$-bilinear map $A\times A^{\varsigma}\to A$, where $A^{\varsigma}$ is the **conjugate module** ($\lambda\cdot x=\varsigma(\lambda)x$). The standard example is the derived operation $x\star y=xy^{*}$ of an associative algebra with a conjugate-linear involution, and it is associative exactly when the involution is the identity — which is why the sesquilinear world is not the bilinear one in another notation. The corpus develops the category as its bilinear sibling is developed: the conjugate module, the left and right multiplications with their opposite linearity, the ideals and quotients, the centre, the invertibles and the zero divisors, the derivations, and the algebras with a degree-2 form on top of it.

### The Bochner Theorem for the Biquaternion Transform

The corpus's own analytic result is a theorem about the transform that the biquaternion algebra carries. Bochner's theorem says that a continuous normalised positive-definite function on a group is the Fourier transform of a positive measure; read the other way it says the transform of a positive measure is positive definite. Its proof consumes two properties of the character — that it is multiplicative and that it is unitary — together with one property of the pairing, that the quadratic form carries the conjugation in its **second** slot. In the biquaternion algebra the ingredients are no longer settled in advance: multiplicativity survives every root; the unitarity of the character becomes a condition on the **root of $-1$** carried by the kernel's exponential, and the roots fall into families; and the pairing is chosen among the four the algebra carries.

The corpus's answer is a single condition. The positivity the theorem needs is the positivity of the general plain sesquilinear form, and with that form **the theorem holds exactly for the roots that are anti-self-adjoint for the Hermitian conjugation** — the scalar imaginary and the real roots — and fails for the genuinely complex roots. The reason is exactly the unitarity of the character: the kernel is the exponential of the root, and it is unitary precisely when the root is anti-self-adjoint for the Hermitian conjugation. The corpus separates this from a different failure, which tests the multiplicative form and is independent of the root; the two are true statements and they are not the same statement. What is proved is the direction from the measure to the positive-definite function, with the criterion on the root; the converse of Bochner's theorem, that every positive-definite function is the transform of a positive measure, is not claimed.

### The four strata and the Potency of an Element

The corpus's classification of the biquaternion algebra is one question asked four ways. Two quadratic conditions cut $\mathbb{B}$: the quaternionic norm $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$, which vanishes exactly on the zero divisors, and the square of the vector part $B^2=Q_x^2+Q_y^2+Q_z^2$, which vanishes exactly when the two eigenvalues coincide. Writing $\Sigma_{ij}$ for the sector with $i=1$ iff $N\neq0$ and $j=1$ iff $B^2\neq0$,

$$
\mathbb{B}=\underbrace{\mathcal N\cup\mathcal S}_{\text{three strata}}\ \sqcup\ \underbrace{\Sigma_{11}}_{\text{apotent}},
\qquad
\mathcal N=\{N=0\},\quad \mathcal S=\{B^2=0\},
$$

so the two cones are the union of three strata and the doubly N-regular sector is what is left. Each of the other three sectors is then the set of non-zero complex multiples of one shape, and the shapes are the three elementary ones:

| sector | conditions | shape | name |
|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | none | apotent |
| $\Sigma_{10}$ | $N\neq0$, $B^2=0$ | unipotent, $(u-e_t)^2=0$ | scaled unipotent |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | non-trivial idempotent, $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ | scaled idempotent |
| $\Sigma_{00}$ | $N=0$, $B^2=0$ | nilpotent, $\tilde Q_{\mathrm{nil}}^2=0$ | nilpotent |

The disjointness is the content: no element is a non-zero multiple of two different shapes. The bare shapes overlap at exactly two elements — the origin, idempotent and nilpotent at once, and $e_t$, idempotent and unipotent at once — and the sectors separate them: the scalar multiples of $e_t$ are excluded from the idempotent shape by the word *non-trivial* and counted once, in $\Sigma_{10}$, and the origin is excluded from the idempotent shape by the condition $B^2\neq0$ and counted once, in $\Sigma_{00}$, where its rescaling scalar is every non-zero scalar at once. The proof is the Cayley–Hamilton identity $\tilde Q^2=2Q_t\tilde Q-Ne_t$: a nilpotent multiple forces $B^2=0$, a unipotent multiple forces $B^2=0$, an idempotent multiple forces $N=0$, and an element with both conditions zero is square-zero.

**The rescaling scalar is the invariant that makes the split a classification.** A non-zero complex scalar $\alpha^{-1}$ is a *rescaling scalar* of $\tilde Q$ when $\alpha^{-1}\tilde Q$ is nilpotent, idempotent or unipotent, and the element is apotent when no such scalar exists. Then each sector is the set of elements of one class, and the rescaling scalar is single-valued on the two mixed sectors — one value, $\alpha^{-1}=1/(2Q_t)$ on $\Sigma_{01}$ and $\alpha^{-1}=1/Q_t$ on $\Sigma_{10}$, one per element — while on $\Sigma_{00}$ every non-zero scalar is a rescaling scalar of every element, and on $\Sigma_{11}$ there is none. Read backwards, the rescaling scalar is a coordinate on the orbit: the two mixed sectors are $\mathbb{C}^{\times}$-bundles over their shapes with the fibre coordinate exactly the rescaling scalar, and the nilpotent stratum is a single cone on which the map is many-valued. The four names are therefore not labels of convenience but the values of one function: defined and onto $\mathbb{C}^{\times}$ on the three non-apotent sectors, undefined on the apotent one. The two coefficients are not free parameters: both are read from the trace, $\alpha=Q_t$ on $\Sigma_{10}$ and $2Q_t$ on $\Sigma_{01}$, and the nilpotent stratum is the one where the trace vanishes and the coefficient is absent.

The statement, the normal forms, the coefficient $\alpha$ and the rescaling scalar $\alpha^{-1}$ of each shape are in *The Potencies of the Four Strata*; the four sector articles are *The N-Regular Radial Stratum: Apotent Elements*, *The N-Regular Non-Radial Stratum: Scaled Unipotent Elements*, *The N-Null Radial Stratum: Scaled Idempotent Elements* and *The N-Null Non-Radial Stratum: Nilpotent Elements*; and the independence of the two conditions is *Introduction to the Four Strata of N-Regularity and Radiality*.

## What the Corpus Does Not Do

The limits are as clear as the results.

- **The novelty is confined to one framework and one chapter.** The corpus is an account of established mathematics, and the part that is its own is the general Informational-Material Theory of Part V — the common setting of an algebra with an involution and its two sectors, together with the requirements and the finite-dimensional classification — and one synthetic algebra, the biquaternion, with the study of the class of structures its products define. Every other article restates mathematics that was already there.
- **No physics and no application.** The corpus is pure mathematics by rule: no time, no measurement, no observable, no interpretation, and no article about a use of mathematics.
- **The corpus is not an encyclopaedia.** A concept is introduced once, in the category that owns it, and cited afterwards rather than restated. A reader wanting an exhaustive list of its results will not find one in this digest; the digest gives the organisation and the corpus's own contributions, and the menu is the authority on what exists.
- **The corpus is a work in progress.** Articles are written continuously, and this digest deliberately rounds the counts of them, since a census accurate today is stale tomorrow; what is stable is the structure.

## Common Misreadings

1. **It is not a physical theory.** A reader coming from physics will recognise objects in it — the Lorentz group, the N-null cone, the hyperbolic rotation — but the corpus describes them as algebra and geometry, and no statement in it is about the world.
2. **The biquaternion algebra is not the corpus's discovery.** It is standard. What is new is the systematic reading of one algebra under all its general products, and the creation of the twelve structures those products define. These are not alternative multiplications of the number system: the biquaternion algebra keeps its own product in its own chapter, and each added structure is a new non-associative structure over the same space.
3. **The four general products are distinct operations.** None agrees with another on every pair, and the twelve products built from them are distinct too; a check restricted to real elements sees only ten, because two pairs coincide there.
4. **An algebraic norm is not a length.** It takes its value in the ring or the algebra — the algebraic norm of a biquaternion is a biquaternion — and it belongs to Algebra. The **topological norm**, selected to take positive real values, is what gives a distance, and it belongs to Topology.
5. **A form that multiplies and a form that is definite are two different tools.** The multiplicative form vanishes on nonzero elements; the definite form does not multiply. No function on the algebra is both, and the zero divisors are the reason.
6. **The definitions of the element classes are relative to the product.** A zero divisor, an idempotent and a root are read *of* a product; the same element may satisfy the equation of one product and not of another.
7. **"Interval" has two senses, and the corpus keeps them apart.** An interval is an order-theoretic or lattice object: a convex subset of a linearly ordered set, defined by the order and not by a form. The value of a quadratic form is a different object, defined by the form and not by an order; where the two senses could meet, the corpus writes *the form value*, or *the quadratic form*. A statement about the sign of the form value is therefore never a statement about a lattice interval.
8. **The two involutions are two structures, not one.** The involution on the elements and the adjoint on the operators are different objects, and they need not coincide: an involution on the elements does not by itself produce an adjoint on the operators, and two adjoints of one structure may differ. When the two do agree the representation is a star-representation, and the agreement is proved in the article, never assumed.
9. **Geometry is not a fifth layer.** It adds no structure; it reads the distance of Part II as an object, and its categories follow the same slots as the other parts.
10. **A catalogue proves nothing.** It names objects that have been introduced elsewhere and points to where; it is not an article that introduces a concept of its own.
11. **Informational-Material Theory is a general setting, not a claim about every algebra and not a physical theory.** The setting is stated for an arbitrary algebra with an involution; the rich theory is a theorem under the ten requirements, and in finite dimension it is carried exactly by complex $\mathrm{C}^*$-algebras with a matrix block $M_n(\mathbb C)$, $n\ge2$. The biquaternion is the minimal instance; the reals, the complex numbers and the quaternions do not carry it. The word *material* names the anti-fixed sector, not matter.

## Summary

The mathematical corpus is a single account of pure mathematics of about 2,100 articles in eight parts. Algebra builds the objects and carries the form and its algebraic norm, whose values lie in the ring or the algebra; Topology places a distance on each object; Analysis uses the derivative and the measure; Geometry reads the distance as an object; Informational-Material Theory treats the general setting of an algebra with an involution and its two sectors, the requirements and the finite-dimensional classification, the comparison of the two sectors, probability, ergodic theory, information and the material sector; Catalogues gather the objects of the first four parts into transversal lists; Structures with Non-Complex Coefficients take the systems whose coefficient ring is not $\mathbb{C}$ through the whole ladder; and Structures with Complex Coefficients take the systems over $\mathbb{C}$. Parts I to III share one five-slot spine — Foundations, Groups, Rings and Fields, Linear Spaces, Algebras — each adding its further subjects after it. Three rules fix the placement of every article: no category may use a structure it has not introduced, the parts are strictly ordered, and an object re-read through a new structure belongs to the new category. The boundaries give local tests: distance between algebra and topology, the derivative and the measure between topology and analysis, and a change of intent between analysis and geometry. The corpus is pure mathematics, with no application and no physics.

The corpus's general mathematical framework is **Informational-Material Theory**: an algebra with an involution, its informational sector $A^{+}$ and its material sector $A^{-}$, the exchange between them, the forms $N$ and $H$ with their companions, the trace, the positive cone and the six standing hypotheses; the ten requirements and the classification leave $M_2(\mathbb C)$ as the minimal complex case, and the biquaternion algebra is that case. The reals, the complex numbers and the quaternions do not carry the complex information theory.

The corpus's most developed single system is the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, associative with zero divisors and isomorphic to the $2\times2$ complex matrices. Its four general products carry four forms, two of which do the two jobs the corpus keeps apart: the multiplicative form multiplies, the Hermitian form is definite, and no function is both. The four products split into twelve distinct products, the twelve structures of the biquaternion space, of which two satisfy the identity of their kind and six fail it. All but the classical product are non-associative. The element classes are relative to the product, and the corpus studies them product by product, with the idempotents, the nilpotents, the zero divisors, the roots and the Peirce decomposition. The two quadratic conditions on the classical product split the algebra into four strata — apotent, scaled unipotent, scaled idempotent, nilpotent — and the split is a classification, because the rescaling scalar is fixed by the sector and by the element inside it: one value on each mixed sector, the whole punctured scalar line at every point of the nilpotent cone, and none on the apotent stratum. The corpus also develops the **sesqualgebras**, the algebras whose product is conjugate-linear in the second slot, as the algebra companion of the sesquilinear form, with the conjugate module $A^{\varsigma}$ turning every statement into one about a bilinear map $A\times A^{\varsigma}\to A$; and it proves a **Bochner theorem** for the biquaternion transform, in the general plain sesquilinear form, for the roots that are anti-self-adjoint for the Hermitian conjugation, and in the measure-to-function direction, the representability half being left open. Its statement is also continuous: on a finite abelian group the criterion is group-dependent, since a group whose characters are all central makes every root positive definite.

Most of the corpus restates established mathematics, ordered by dependency. What it adds is a general informational-material setting, the organisation of one algebra, and the study of the class of structures its products define, proved from the definitions, so that it needs no experiment and is where the corpus's contribution lies.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| general, symmetric, antisymmetric; plain, quaternionic; algebra, sesqualgebra | the three parts in the name of each of the twelve biquaternion structures, in that order: the operation, the first slot, and the family, the third part naming an algebra over $\mathbb{C}$ or a sesqualgebra over $(\mathbb{C},\bar\cdot)$ |
| $\Sigma_{ij}$; $\alpha^{-1}$ | the sector with $i=1$ iff $N=\langle\tilde Q\rangle_{\natural}\neq0$ and $j=1$ iff $B^2\neq0$; the rescaling scalar, the scalar with $\alpha^{-1}\tilde Q$ equal to the shape of the sector, and $\alpha=1/\alpha^{-1}$ |
| $12$ | the number of distinct structures the construction creates over the biquaternion algebra; all but the classical product are non-associative |
| $\varsigma$, $A^{\varsigma}$ | involution of the base ring of a sesqualgebra, and its conjugate module |
| $(A,\sigma)$ | an algebra with an involution; the general object of Informational-Material Theory |
| $A^{+},A^{-}$ | informational and material sectors, the fixed and anti-fixed spaces of $\sigma$ |
| $C_+$ | positive cone $\{\sum_i a_i\sigma(a_i)\}\subseteq A^{+}$ |
| (H-iso), (N-iso), (N-mult), (H-compat), (trace), (fs) | the six standing hypotheses of the common setting |
| $M_2(\mathbb C)$ | the minimal complex algebra carrying the ten requirements; the biquaternion instance |
| Part I to VIII | Algebra, Topology, Analysis, Geometry, Informational-Material Theory, Catalogues, Structures with Non-Complex Coefficients, Structures with Complex Coefficients |
| Catalogue of Algebra, Catalogue of Topology, Catalogue of Analysis, Catalogue of Geometry | the four categories of Part VI, the transversals of the objects of Parts I to IV |
| Foundations, Groups, Rings and Fields, Linear Spaces, Algebras | the five-slot spine shared by Parts I to III |
| Theory, Operator Theory, * Theory, * Operator Theory, Applications | the five groups of a category |
