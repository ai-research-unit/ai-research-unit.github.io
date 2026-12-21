# __Particle Spins in the Biquaternion Algebra: Three Carriers, Their Meaning and Their Order (simplified)__

----> <a href="../articles_physics/particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The algebra has three carriers — the line $\mathbb{R}e_{t}$, the plane $\Sigma(\vec u)=\mathbb{C}\tilde Q_{\mathrm{id}}(\vec u)$, and the real vector part $\mathfrak{k}=\mathbb{R}\vec e_{x}\oplus\mathbb{R}\vec e_{y}\oplus\mathbb{R}\vec e_{z}$ — and three closures: the centre $\mathbb{C}e_{t}$, the spinor space $S_{+}=\mathbb{B}\tilde Q_{\mathrm{id}}$, and the material sector $\mathbb{B}_{\Phi}$. They are ranked by what a statement about each object costs: the vector part costs no choice, the ideal (the plane's closure) one idempotent, and the centre (the line's closure) is the invariant of all choices; that order is the order in which the corpus builds its physics, operator then state then invariant. The carrier dimensions are $1$, $2$, $3$ and the closure dimensions $2$, $4$, $4$; the state counts are $1$, $2$, $3$, which are $2s+1$ at $s=0$, $\tfrac12$, $1$.

## The Load-Bearing Ideas

| carrier | set | carrier dim | closure | closure dim | action | spin |
|---|---|---|---|---|---|---|
| line | $\mathbb{R}e_{t}$ | $1$ | $\mathbb{C}e_{t}$ (centre) | $2$ | conjugation; fixed | $0$ |
| plane | $\Sigma(\vec u)=\mathbb{C}\tilde Q_{\mathrm{id}}(\vec u)$ | $2$ | $S_{+}=\mathbb{B}\tilde Q_{\mathrm{id}}$ (spinor space) | $4$ | left multiplication | $\tfrac12$ |
| vector part | $\mathfrak{k}\subset\mathbb{B}_{V}$ | $3$ | $\mathbb{B}_{\Phi}$ (material sector) | $4$ | conjugation | $1$ on $\mathfrak{k}$ |

The criterion behind the table: ask of each carrier how much must be chosen before it and its closure can be named. The vector part is named by the algebra alone, since conjugation preserves it and a statement about it does not depend on which unit element conjugates; the plane is named by an idempotent, so its closure, the ideal, carries the frame that produced it; the line is named by the algebra alone, and its closure, the centre, is named by a property with no free parameter — the elements that commute with everything — so no choice can move it and none is needed to define it. Three answers: no choice, one choice, and the invariant of all choices.

### 1. The non-commutativity lives exactly on $\mathfrak{k}$

In the framework's basis $\vec e_{x}\vec e_{y}=\vec e_{z}$ while $\vec e_{y}\vec e_{x}=-\vec e_{z}$, so

$$
[\vec e_{x},\vec e_{y}]=2\vec e_{z},
$$

the bracket of any two elements of $\mathfrak{k}$ is again in $\mathfrak{k}$ — for all nine ordered pairs — and the *product* fails for exactly the three squares, $\vec e_{x}^{2}=\vec e_{y}^{2}=\vec e_{z}^{2}=-e_{t}$, which land on the Hermitian scalar while the other six products stay inside: so $\mathfrak{k}$ is a Lie algebra that is not an associative subalgebra, and the three failures are the three squares. This is where the algebra's non-commutativity lives and nowhere else: the centre commutes with everything, $[Q_{t}e_{t},\tilde Q]=[iq'_{t}e_{t},\tilde Q]=0$, and an algebra with no vector part is the centre $\mathbb{C}$, commutative by definition with nothing to rotate. The vector part is not a piece that happens to be three-dimensional; it is the piece that makes the algebra non-commutative, and the non-commutativity is what the framework reads as a connection.

### 2. The adjoint action rotates $\mathfrak{k}$ without choosing anything

A unit rotor $\tilde u=\cos\frac{\theta}{2}e_{t}+\sin\frac{\theta}{2}\vec u$ acts by conjugation, $\tilde R_{\Phi}\mapsto\tilde u\tilde R_{\Phi}\tilde u^{*}$, and on the vector part this is a rotation; three numbers fix the statement, all verified on the matrix of the map in the basis $(\vec e_{x},\vec e_{y},\vec e_{z})$: the trace is $1+2\cos\theta$, the determinant is $1$, and the axis $\vec u$ is fixed. The spectrum is therefore $1$, $e^{i\theta}$, $e^{-i\theta}$ — weights $+1$, $0$, $-1$ — and the carrier is spin one with its three states. The generators are the same three units: the inner derivation $\mathrm{ad}_{\vec e_{z}}(v)=[\vec e_{z},v]$ has eigenvalues $-2i$ on $\vec e_{x}+i\vec e_{y}$, $+2i$ on $\vec e_{x}-i\vec e_{y}$ and $0$ on $\vec e_{z}$, so the one-parameter group it generates is that rotation, and the factor of two in the bracket is exactly the half angle carried by the rotor — no imported representation of $\mathrm{SU}(2)$ is needed. Nothing is chosen: no idempotent, no axis, no basis, no frame enters the definition of $\mathfrak{k}$, every rotor produces another rotation of the same subspace, and the subspace is the same in each — that is the precise sense in which the vector part is canonical. And three matters because the dimension is $2\cdot1+1$: a massive vector has three independent polarization directions, and the corpus does not add the third by hand — it is the number of dimensions the carrier has, so a carrier with two dimensions could not have it.

### 3. The ideal costs one idempotent, and an idempotent is a frame

With

$$
\tilde Q_{\mathrm{id}}=\tfrac12(e_{t}+i\vec u),\qquad \vec u\cdot\vec u=1
$$

(axis along $\vec e_{z}$ for the check), $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ and the left ideal $\mathbb{B}\tilde Q_{\mathrm{id}}$ is four real dimensions, two complex; left multiplication acts on it irreducibly — the operators of left multiplication by the eight basis elements, written on a basis of the ideal, have a commutant of one complex dimension and no invariant subspace — which is the whole content of the spin-$\tfrac12$ carrier; the ideal is its closure, and the plane is the carrier. The carrier has $2\cdot\tfrac12+1=2$ states, and its module is four real dimensions; the even dimension is why there is no spin-one module: every finite-dimensional module of $\mathbb{B}\cong M_{2}(\mathbb{C})$ is a direct sum of copies of the defining module, so its complex dimension is even; a three-dimensional module would need a unital algebra map $M_{2}(\mathbb{C})\to M_{3}(\mathbb{C})$, whose image would be a unital simple subalgebra of $M_{3}(\mathbb{C})$, and the only one is $M_{3}(\mathbb{C})$ itself, of complex dimension nine — the companion's counting argument $1+2+3>4$ is the same obstruction stated on the weights. But conjugation does not preserve the ideal: conjugating the whole ideal by a rotor gives another ideal of the same dimension, and the two are different subspaces — their span has dimension eight, the whole algebra — so the ideal is a property of the algebra together with a chosen axis, which is the proof of the corpus's sentence that the axis is a frame and not a datum. Therefore the ideal carries states and not operators: an operator statement can be made without choosing anything, while a state statement needs the ideal because an amplitude is a component, and a component is a coefficient in a basis of an ideal — the cost of a state is one idempotent, paid once per frame.

### 4. The centre is what no frame can move

Solving $[\tilde Q,\tilde X]=0$ for all eight basis elements $\tilde X$ leaves exactly two real dimensions, spanned by $e_{t}$ and $ie_{t}$ — the corpus calls the centre the fixed line of the adjoint action, and the computation adds the dimension, two over $\mathbb{R}$ and one over $\mathbb{C}$. It is fixed pointwise by every unit element: conjugation by a rotor or by a central phase leaves $e_{t}$ and $ie_{t}$ unchanged, element by element and not up to a rotation — so the centre is not a subspace a frame rotates into itself, like $\mathfrak{k}$, but one no frame touches at all, and that distinction is the whole difference between spin one and spin zero here. The state count is $2\cdot0+1=1$: a single state, no multiplet, no axis, no polarization — a scalar has one component in every frame. And the physics uses it as such: the vacuum value of the scalar sector is central, $\langle\tilde\Xi\rangle=\langle\xi\rangle e_{t}$, and the local redundancy that produces the connection is a localization of the central phase — a scalar has one thing to say, a phase and a magnitude, and the centre is exactly the closure that can say it and nothing else.

### 5. The multiplicity is the price of the frame

$V=\ker\operatorname{tr}$ is **one** subspace and $\mathbb{C}e_t$ is **one** line, but the spinor carrier $\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)$ has **one copy per idempotent** — a sphere's worth, one per frame. **What costs nothing is unique; what costs a frame comes in a sphere of copies**: the vector part is canonical, the ideal needs an axis, and the axis is a point of $S^2$.

This is why module membership tracks integrality. Integer spin lives on the **adjoint action of the material sector**, where the weight is internal and no frame enters; half-integer spin lives on the **ideal**, which *is* a frame. **A spin-one field needs no axis to be written down; a spinor does.** And integer spin has a carrier but **no state module** — the adjoint is where operators live; only the half-integer carrier carries amplitudes.

### 6. Spin is the Casimir label, and the arrow is a shadow

Spin is the highest weight $s$ of the rotation action, defined by the Casimir $\tilde S_\Psi^2=\frac{1}{4\pi^{2}}s(s+1)e_t$. On an irreducible carrier the Casimir is a **scalar**, so $s$ is one number for the carrier and the state count is $2s+1$; **a direction cannot define it**, since at $s=0$ the axis labels nothing.

The arrow is a coherent-state shadow with a measurable error: $\langle\vec S\rangle=\frac{1}{2\pi}s\vec u$ against a Casimir length $\frac{1}{2\pi}\sqrt{s(s+1)}$. At $s=\tfrac12$ the ratio is $0.577$, at $s=1$ it is $0.707$, at $s=2$ it is $0.816$ — **the two agree only as $s\gg1$**. So drawing spin as a little vector is wrong by a factor no scheme removes, and wrong **most** for the electron's carrier. The magnitude is exact, the direction is a state label, and the classical vector is the $s\to\infty$ limit of two different numbers.

### 7. Why these two structures and not another pair

Left multiplication is an algebra homomorphism and gives the defining action — a matter field. Conjugation is not a homomorphism (its differential is the bracket) and gives the adjoint — a vector field. **One action cannot hold both**, by arithmetic: $1+2+3=6$ states against $\dim_{\mathbb{C}}\mathbb{B}=4$, and distinct irreducible submodules intersect trivially. The two-list answer is forced by the dimension count.

And these two actions are the ones the product supplies **without a choice**: the right action is the left's mirror and returns the same list, and any other needs extra data (a form, a grading, an idempotent beyond the ideal's). That is the order's own criterion — native is what the algebra gives for free. It settles that the three values exist and cannot come from one action; it does not settle that nature uses only these.

### 8. The order is a dependency, not a taste

The ideal presupposes an element and an element presupposes the decomposition: $\tilde Q_{\mathrm{id}}$ is an element of $\mathbb{B}$, naming it requires the algebra, and the algebra is understood through the conjugacy decomposition into centre and vector part — an axis is a direction in $\mathfrak{k}$, so the choice that produces the ideal is a choice made on the spin-one carrier. The centre presupposes the action: it is defined as the commutant, the set of elements the adjoint action leaves alone, so its definition quotes the action of the first carrier. Hence the two later objects, the ideal and the centre, are functions of the first, the vector part — one an orbit of a chosen point under it, the other its fixed set — and the costs are $0$, $1$, and $0$-but-only-as-an-invariant. The limit: the three objects are co-defined, the algebra is not assembled in time, and nothing here says $\mathfrak{k}$ is logically prior to the centre in every possible presentation; what is ordered is the cost of a statement, and a presentation that begins with the scalar must first choose a frame in order to say that the scalar does not depend on it.

### 9. The physics in the same order

Operator — the bosons of the connection: the photon, $W_{+}$, $W_{-}$ and $Z$ are components of connections in $\mathbb{B}_{\Phi}=\mathbb{R}(ie_{t})\oplus\mathfrak{k}$, the central slot carrying the temporal component and $\mathfrak{k}$ the three spatial ones, with the conjugation above as transformation law; in the Primordial Model the connection has fifteen directions, nine massless above $M_{\mathrm{VR}}$ and six heavy (the leptoquarks), and the gluons enter as a residual reading of the same fifteen, the three lines being a coordinate label rather than a charge. The mass is not a vector statement: the Proca mass is an input $k_{m}$ put in by hand, and above $M_{\mathrm{VR}}$ the $\mathrm{SU}(4)$ mass form is the commutator double bracket $2v^{2}[D,[D,\cdot\,]]$, vanishing when the condensate does — the carrier supplies the three states and not their splitting. The graviton does not escape the order: its carrier is the symmetric trace-free square of the material vector, $(V\odot V)_{\mathrm{sym}}=0\oplus2$ with $6=1+5$, so spin two is built from the spin-one carrier by a symmetric square and a removal of the trace, the vector part being prior even to the spin above it. State — the fermions: eight Weyl fields in the Primordial Model; chirality is a property of the carrier and not of the algebra, left multiplication carrying the chiral spinor $(\tfrac12,0)$ and its conjugate $(0,\tfrac12)$ being the conjugate module with a conjugate-linear action, not a complex module at all, so the framework has one chiral carrier and reaches the other chirality by conjugation; the statistics sign $(-1)^{2s}$ is also a carrier property, since $-e_{t}$ acts as $-1$ on the ideal and trivially on the centre and on $\mathfrak{k}$; and the cost of a fermion mass is one more choice, the Yukawa matrix and its diagonalisation, an input — a state is free once a frame is fixed, a mass needs a second structure on the same frame. Invariant — the scalars: the Higgs doublet is imported with its representation, and the count balances at $4=4$ because the connection gains a longitudinal mode and the scalar loses one — the scalar's degree of freedom becomes a state of the vector, the order of the carriers performed on a single field; the pion is a rotor, the chiral field a unit quaternion whose diagonal case $g_{L}=g_{R}=g_{V}$ is the adjoint action, so the strong sector's scalar is a group element acting on $\mathfrak{k}$ rather than an element of the centre; and the axion and the sigma belong to the same two families, a phase of the centre and a radial mode of the rotor — no scalar in the corpus is a fourth kind of object, each is either an invariant or a rotation. Above: the Rarita–Schwinger field is a module tensored with a vector index with an imported constraint and equation, and spin two is the symmetric square of the vector — both outside the base algebra because a tensor product is not a subcarrier, the closure of the three carriers being a statement about $\mathbb{B}$ alone.

## What the Article Does Not Claim

- It does not claim the vector carrier is more important, more numerous or more fundamental (not composite). The menu as it stands holds $69$ spin-one entries, $115$ spin-$\tfrac12$ entries, $110$ spin-zero entries and $14$ other-spin entries, counted band by band — the thinnest band being the one the order puts last; the article's introduction quotes $67$ for the first band, which the later band-by-band count supersedes.
- It does not claim the adjoint carrier is a state: no amplitude lives on $\mathfrak{k}$, and a Hilbert space of vectors is not what the algebra offers.
- It does not claim the algebra is built in time or that $\mathfrak{k}$ is logically prior in every presentation.
- It does not claim every sector uses the carriers equally: the electromagnetic block carries one carrier and no matter, and the strong block reads the non-abelian factor as the rotation group of space.
- The algebra alone does not derive the Standard Model: it lists three carriers, not which particle occupies which. The primordial model ($\mathrm{SU}(4)$) recovers it below $M_{\mathrm{VR}}$: the breaking gives $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$, and the weak factors arrive at $M_{\mathrm{VR}}$ — the right triplet on the stage doublet's right index, the left triplet by the separate chiral assumption.

## Five-Sentence Summary

1. Three carriers are ranked by what a statement about each costs: the vector part nothing, the ideal one idempotent, the centre nothing because it is the invariant of every choice.
2. $\mathfrak{k}$ is where the algebra fails to commute, a Lie algebra that is not an associative subalgebra, with exactly the three squares failing.
3. Conjugation rotates $\mathfrak{k}$ with weights $+1,0,-1$ without choosing anything, while the ideal needs an axis and a frame, and the centre is fixed pointwise.
4. The two later carriers are an orbit and a fixed set of the first, so the order operator–state–invariant is a dependency.
5. The physics follows: vector bosons and the graviton's symmetric square on the operator, eight Weyl fields with chirality and statistics from the ideal, and three scalars that are invariants or rotations.

## One-Sentence Version

The biquaternion algebra carries spin one, spin $\tfrac12$ and spin zero on three subspaces ranked by the number of choices each costs — none, one idempotent, and the invariant of all choices — and that ranking is the order in which its physics can be built.

## What This Simplification Omits

- The introduction's framing of why the article stands between the particle-free and particle-carrying blocks, the "consequences for reading the corpus" section on the menu arrangement and the other enumerations, the open question on deriving the ideal dynamically, the summary of notation, the summary, and the further reading.

Kept: the carrier table and criterion; the commutator and product-failure argument with the three squares and the centre's triviality; the rotor's trace, determinant, fixed axis, weights, the $\mathrm{ad}$ eigenvalues and the $2\cdot1+1$ count; the idempotent, irreducibility, the even-dimension obstruction with the $M_{3}(\mathbb{C})$ argument and the $1+2+3>4$ remark, the conjugation failure with the dimension-eight span, and the states-not-operators conclusion; the commutant dimension, pointwise fixing, the $2\cdot0+1$ count and the central vacuum; the dependency with its stated limit; and the operator/state/invariant physics with the fifteen directions, the $2v^{2}[D,[D,\cdot]]$ mass form, $6=1+5$, eight Weyl fields, $(-1)^{2s}$, $4=4$, the pion rotor and the tensor-product spins.
