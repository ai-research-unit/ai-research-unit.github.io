# __The Rotors of the Fifteen Generators: Three in Space, Three in the Quartet, Nine Complex, with No Boost__

----> <a href="../articles_physics_simplified/the-rotors-of-the-fifteen-generators_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Exponentiate a generator and the result is an element of the group. Whether that element is a **rotor** is a second question, and it has no answer until a real space and a form are named. This article names them, block by block, for the fifteen generators of the Primordial Model.

The answer, in three lines. Three generators turn the carrier's three-space: their exponentials are rotors of ordinary space. Three turn the four-space of the quartet, mixing the lepton line with a spatial line: their exponentials are rotors of the quartet and not of space. Nine are not real matrices at all, so their exponentials move the real quartet off itself. And no generator of the fifteen has a Lorentz boost as its exponential, for a reason that fits in one line: a boost preserves the algebra's norm and is not unitary, and every element of the group is unitary.

The two claims this article was written to test.

The first is that exponentiated $\mathrm{SU}(4)$ generators are Lorentz rotors, because $\mathrm{SU}(4)\cong\mathrm{Spin}(6)$ and a spin group is a group of rotors. Half of that is true and the half that is true is not the half that matters. $\mathrm{SU}(4)$ is $\mathrm{Spin}(6)$, so every exponential is a rotor of a six-dimensional real space. That space is not spacetime and its form is definite, so the rotor is not a Lorentz rotor. §*Six Dimensions, and the Shape That Looks Like Lorentz* gives the count and the reason the shape is misleading.

The second is that left and right multiplication by the imaginary units are the left and right spatial rotors. This one is close to true and the correction is exact. The six arrays $\{L_{e_a},R_{e_a}\}$ span $\mathfrak{so}(4)$, a real six-dimensional subalgebra of the fifteen, and each triple is a group of rotors of the carrier's four-space. Neither is a group of rotors of three-space: a left rotor alone carries the time direction into a adjoint direction. The spatial rotors are the pairs in which the right parameter is the inverse of the left, and that pairing is the diagonal of $\mathrm{Spin}(4)$ and not either triple. §*The Six Real Planes, and the Rotors Inside Them* computes it, and it states the one thing the old reading got wrong: a subalgebra of the fifteen is not a factor beside it.

One correction of vocabulary at the start. The question speaks of the fifteen roots of $\mathfrak{su}(4)$. The number fifteen is the dimension of the algebra, and the roots are twelve, with a Cartan of three. The roots are not generators of $\mathfrak{su}(4)$ at all: they are the $E_{jk}$ of $\mathfrak{sl}(4,\mathbb{C})$, they are not anti-Hermitian, and their exponentials are shears and not rotors. §*The Roots Are Outside the Algebra* settles the point, and it is the one place where the correction changes the answer rather than the wording.

## What a Rotor Is, and What It Needs

A rotor is an element of a spin group, a single exponential of a generator, and it acts by a rotation on a quadratic space. The corpus uses the word this way, and the definition carries a condition that is easy to drop: the quadratic space is part of the word.

Two consequences follow, and the article rests on them.

A rotor is a pair, not an element. The same group element is a rotor of one space and not of another. The element is an exponential in either case; the rotation is what needs the space.

**Rotors are not transitive.** A rotor of a six-dimensional Euclidean space need not be a rotor of any four-dimensional subspace of it, and a rotor of a four-dimensional space need not fix a three-dimensional subspace.

The word is used in the physics literature in five different senses, and each sense carries the space it belongs to.

| group | what acts | the quadratic space | the rotor turns |
|---|---|---|---|
| $\mathrm{SU}(2)\cong\mathrm{Spin}(3)$ | unit quaternions on the vector part | $B_V$, definite | the carrier's three-space |
| $\mathrm{SU}(3)$ | the eight that fix the lepton line | $B_V$, definite, on the $\mathfrak{so}(3)$ part | the three lines, three of the eight |
| $\mathrm{SU}(4)\cong\mathrm{Spin}(6)$ | the carrier's unitaries | six real dimensions, definite | a six-dimensional space, not spacetime |
| $\mathfrak{so}(4)$, the six real planes | left and right multiplication | the quartet, definite | the carrier's four-space |
| $\mathrm{SO}^{+}(3,1)\cong\mathrm{SL}(2,\mathbb{C})$ | norm automorphisms of the real slice | the Minkowski slice, indefinite | spacetime |

The table is the reason the question needs an answer longer than yes or no. The third and fifth rows are different groups on different forms, and no relabelling makes one the other.

## The Two Forms on the Carrier

Two forms live on the carrier, and the two groups of the question are their automorphism groups. This is the whole of the obstruction, and it is worth stating before any generator is exponentiated.

**The Hermitian form.** $\langle X,Y\rangle_{*}=\operatorname{Sc}(XY^{*})$ is positive definite, and $\mathrm{SU}(4)$ is its unitary group:
$$
\mathrm{SU}(4)=\{M:M^{\dagger}M=\mathrm I,\ \det M=1\},\qquad
\mathfrak{su}(4)=\{X:X^{\dagger}=-X,\ \operatorname{tr}X=0\}.
$$

**The symmetric form.** $\langle Q\rangle_{\natural}=\sum_{\imath}Q_{\imath}^{2}$ is the algebra's own multiplicative quadratic form, and the group that preserves it on the complex algebra is the complex orthogonal group. Read on the real slice, its automorphisms are the Lorentz group, as [The Lorentz Group as Biquaternion Norm Automorphisms](the-lorentz-group-as-biquaternion-norm-automorphisms.html) proves.

**Theorem.** $\mathrm{SU}(4)\cap\mathrm{SO}(4,\mathbb{C})=\mathrm{SO}(4)$.

*Proof.* An element of the intersection is unitary and complex orthogonal, $M^{\dagger}M=\mathrm I$ and $M^{\mathsf T}M=\mathrm I$. Then $M^{\dagger}=M^{\mathsf T}$, that is $\bar M=M$, so $M$ is real. A real unitary matrix is orthogonal and conversely, so the intersection is the real orthogonal group, and the determinant condition cuts it to $\mathrm{SO}(4)$.

The theorem is the article in one line. The shared elements are the rotations of a four-dimensional **Euclidean** space. The Lorentz group contains three rotations and three boosts; the rotations are in the intersection and the boosts cannot be, because they are not unitary. The group of the carrier has no room for the other half.

**The check.** A rotation $\exp(\theta A_{xy})$ is real, orthogonal and unitary, all three, and a generic unitary matrix is not orthogonal: on $\exp(0.8\,i(E_{xy}+E_{yx}))$ the largest imaginary entry is $0.717$. The boost $\exp(\eta K_{tx})$ preserves $\eta=\operatorname{diag}(1,-1,-1,-1)$ and fails unitarity. §*The Checks* collects the numbers.

## The Cartan Split Decides Which Generators Are Real

The algebra's own split says which exponentials act on the real quartet, before any group theory.

**The split.** A matrix is anti-Hermitian exactly when its real part is antisymmetric and its imaginary part is $i$ times a real symmetric matrix, so
$$
\mathfrak{su}(n)=\mathfrak{so}(n)\oplus i\,\mathrm{Sym}_0(n,\mathbb{R}),
$$
a direct sum of real vector spaces of dimensions $\tfrac{n(n-1)}{2}$ and $\tfrac{n(n+1)}{2}-1$. At $n=4$ that is $6+9=15$.

**Lemma.** Of the fifteen generators, exactly six have a real exponential, and they are the six of $\mathfrak{so}(4)$.

**Proof.** A real matrix has a real exponential: the exponential series then has real terms. Conversely, if $\exp(\theta X)$ is real for every $\theta$, differentiating at $\theta=0$ gives $X=\frac{d}{d\theta}\exp(\theta X)\big|_{\theta=0}$ real. So the real exponentials are exactly the real generators, six of them, and no generator outside $\mathfrak{so}(4)$ contributes one. The other nine have complex exponentials, and a complex matrix carries the real quartet off itself.

The split is a grading and not a sum of algebras. The bracket takes $\mathfrak{so}(4)$ to itself, $i\,\mathrm{Sym}_0$ to $\mathfrak{so}(4)$, and mixes them in pairs. The pair is a symmetric pair, and the symmetric space is $\mathrm{SU}(4)/\mathrm{SO}(4)$. The reader who reads the sum as two ideals has asserted that $i\,\mathrm{Sym}_0$ is closed under the bracket, which it is not.

Counting in the frame's own cells. The fifteen cells of the $4\times4$ grid fall into three blocks, and each block has one behaviour.

| block | cells | generators | the exponential is |
|---|---|---|---|
| planes $(x,y)$, $(x,z)$, $(y,z)$ | $6$ | $3$ real and $3$ imaginary | a rotation of the carrier's three-space, and a complex rotation |
| planes $(t,x)$, $(t,y)$, $(t,z)$ | $6$ | $3$ real and $3$ imaginary | a rotation of a plane through the lepton line, and a complex rotation |
| the diagonal: four cells, one trace removed | $4$ | $3$ imaginary | a phase |

Six planes with two generators each, plus the three diagonal generators of the four diagonal cells: $6\cdot2+3=15$, and the sixteen cells are $12+4$. The count is the grid's count. What the table adds is that in each plane one generator is real and one is not, and the two behave differently under exponentiation.

## The Three That Turn Space

The three real generators of the spatial planes are the only ones of the fifteen whose exponential is a rotation of the carrier's three-space.

They fix the lepton line. With $A_{xy}=E_{xy}-E_{yx}$ and the order $(t,x,y,z)$,
$$
A_{xy}e_t=0,\qquad A_{xz}e_t=0,\qquad A_{yz}e_t=0 .
$$
This is the statement that the strong group fixes the lepton line, read on the generators rather than on the group: $\mathfrak{so}(3)\subset\mathfrak{su}(3)\subset\mathfrak{su}(4)$, and the three are the real-rotation part of the eight.

Their exponentials are rotors of three-space. For every $\theta$,
$$
\exp(\theta A_{xy})\,e_t=e_t,\qquad
\exp(\theta A_{xy})\,\vec e_z=\vec e_z,\qquad
\exp(\theta A_{xy})\,\vec e_x=\cos\theta\,\vec e_x-\sin\theta\,\vec e_y .
$$
The exponential fixes the lepton line point by point, turns the three lines, and preserves the Euclidean form. It is a rotor, and the space it turns is the space the model declares the block.

**What the check gives.** At $\theta=0.4$ the image of $\vec e_x$ is $(0,\,0.9211,\,-0.3894,\,0)$, and $e_t$ and $\vec e_z$ are fixed. At $\theta=1.2$ the image is $(0,\,0.3624,\,-0.9320,\,0)$. The angle is $\theta$ and not $2\theta$, because the rotation acts on the three spatial lines, which is a vector of $\mathfrak{so}(3)$ and not a spinor of it.

One caution about the word space. The three-space turned here is $B_V$, the carrier's vector part. The corpus says in as many words that the physical quartet of the model is a formal copy of the carrier, and that the copy does not inherit the Lorentz action; §*What the Article Does Not Claim* quotes the theorem. So the rotor is a rotor of the carrier's three-space, and identifying that space with laboratory space is a further step that this frame does not take.

## The Three That Turn the Lepton Line into the Spatial Lines

The mixed band of the grid — six cells, three planes, one plane for each adjoint direction with the lepton line — is where the shape of a boost appears. The appearance is exact and the identification fails, for a reason that is one sign.

The real generator of a mixed plane. $A_{tx}=E_{tx}-E_{xt}$ is anti-Hermitian, real and traceless, so it is in $\mathfrak{su}(4)$. Its exponential is a rotation of the $t$–$x$ plane:
$$
\exp(\theta A_{tx})\,e_t=\cos\theta\,e_t-\sin\theta\,\vec e_x,\qquad
\exp(\theta A_{tx})\,\vec e_y=\vec e_y,\qquad
\exp(\theta A_{tx})\,\vec e_z=\vec e_z .
$$
The sign is the one of $A_{xy}$ and not a second convention: $A_{tx}$ carries the index $t$ into the index $x$ with the same orientation that $A_{xy}$ carries $x$ into $y$, so both give the minus on the second vector. At $\theta=0.4$ the image of $e_t$ is $(0.9211,-0.3894,0,0)$.

It is real and orthogonal, so it is a rotor of the quartet. It is not a boost: it preserves the Euclidean form and not the Minkowski form, and the boost of the same plane is the matrix with the plus, which is outside the algebra (*The Other Generator of the Same Plane*, below).

The other generator of the same plane. The second cell of the plane is $iS_{tx}$ with $S_{tx}=E_{tx}+E_{xt}$, and it is in the algebra because $i$ times a real symmetric matrix is anti-Hermitian. The boost is the same matrix read with the other sign of the $i$:
$$
K_{tx}=S_{tx}=-i\,(iS_{tx}).
$$
So the boost direction is a cell of the grid, and the boost itself is $-i$ times the cell. The cell is in the group; its exponential is unitary. The boost is Hermitian; its exponential is not unitary.

What the boost's exponential is. At rapidity $\eta$,
$$
\exp(\eta K_{tx})^{\mathsf T}\,\eta_{\mathrm{M}}\,\exp(\eta K_{tx})=\eta_{\mathrm{M}}\,,\qquad
\eta_{\mathrm{M}}=\operatorname{diag}(1,-1,-1,-1),
$$
with eigenvalues $e^{\eta},e^{-\eta},1,1$. At $\eta=0.75$ the moduli are $0.4724$, $1$, $1$, $2.1170$, and $e^{\pm0.75}=0.4724$, $2.1170$. A real eigenvalue other than one is exactly what a unitary matrix cannot have.

Why the direction and not the boost is what the model keeps. The six cells of the mixed band are the six leptoquarks, the only bosons of the frame that carry a triplet index and mix the lepton line, with $B-L=\pm\tfrac43$ and $Q=\pm\tfrac23$. In a Lorentzian reading those are the three boost planes with two generators apiece. The frame keeps the planes and drops the sign of the form, so the bosons are compact rotations of a plane through the lepton line and not boosts. That is a statement about the frame's form, and it is the reason the leptoquarks are massive vector bosons of a compact group rather than connections of a non-compact one.

## Why No Boost Is in the Group: Three Proofs

Three independent arguments, each one line, and each one checked.

**First, the eigenvalues.** For $X\in\mathfrak{su}(4)$ the matrix $iX$ is Hermitian, so $X$ has purely imaginary eigenvalues and $\exp X$ has eigenvalues on the unit circle. A boost has the real eigenvalues $e^{\pm\eta}$. No choice of basis, no conjugation, no product of exponentials avoids this: a product of unit-modulus eigenvalues still has unit modulus.

Second, the trace of the square. For $X\in\mathfrak{su}(4)$,
$$
\operatorname{tr}X^{2}=-\operatorname{tr}(XX^{\dagger})=-\lVert X\rVert^{2}\le 0 .
$$
For the boost, $\operatorname{tr}K_{tx}^{2}=+2$. The trace of the square is invariant under conjugation, $X\mapsto UXU^{-1}$, so no conjugate of a boost lands in the algebra either. This is the Killing-form argument in the smallest possible form: $\mathfrak{su}(4)$ has Killing inertia $(0,15)$ and $\mathfrak{so}(3,1)$ has $(3,3)$, and a subalgebra's form is the restriction of the ambient one.

**Third, compactness.** $\mathrm{SU}(4)$ is compact, a closed subgroup of a compact group is compact, and $\mathrm{SO}^{+}(3,1)$ is not compact. A non-compact group cannot sit inside a compact one at any level: not as a closed subgroup, not as a subalgebra, not as the image of an exponential.

What the algebra of the Lorentz group does do. The six matrices
$$
\{A_{xy},A_{yz},A_{zx}\}\ \text{and}\ \{S_{tx},S_{ty},S_{tz}\}
$$
close under the bracket and form $\mathfrak{so}(3,1)$ acting on the quartet: the three rotations and the three boosts of four-dimensional Minkowski space. All fifteen brackets of the six land in the span; the commutator of two rotations is a rotation, of a rotation and a boost is a boost, of two boosts is a rotation. Of the six, three are anti-Hermitian and in $\mathfrak{su}(4)$; three are Hermitian and outside it. The trace of the square separates them, $-2$ against $+2$.

That is the sharpest available form of the answer. The Lorentz algebra is present in the frame's cells, and only half of it is present in the group. The rotations survive exponentiation inside $\mathrm{SU}(4)$; the boosts need the $-i$, and the $-i$ takes them out.

## The Roots Are Outside the Algebra

The question names the roots, so the roots get a section. The count is the first correction and the exponential is the second.

**The count.** $\mathfrak{su}(4)$ has rank three and twelve roots, not fifteen. Fifteen is the dimension, and $12+3=15$. The check computes the twelve as the nonzero eigenvalues of $\operatorname{ad}_{H}$ at a regular $H=\tfrac i2\operatorname{diag}(3,1,-1,-3)$: they are $\pm i,\pm2i,\pm3i$, each twice. The half is what puts the roots at unit spacing: $\operatorname{ad}_{H}$ multiplies $E_{jk}$ by $\tfrac i2(\lambda_j-\lambda_k)$, and the differences of $(3,1,-1,-3)$ are $2,4,6$ and their negatives.

The roots are not in the algebra. A root vector is $E_{jk}$ with $j\neq k$. It is traceless and it is not anti-Hermitian, so it is not in $\mathfrak{su}(4)$. It is in $\mathfrak{sl}(4,\mathbb{C})$, and in the split form $\mathfrak{sl}(4,\mathbb{R})$. The compact generators of the same plane are the two combinations $E_{jk}-E_{kj}$ and $i(E_{jk}+E_{kj})$, and those are the cells of the grid.

**Their exponentials are shears.** For a root vector,
$$
\exp(\theta E_{jk})=\mathrm I+\theta E_{jk},
$$
because $E_{jk}^{2}=0$. On the vector $e_k$ the result is $e_k+\theta e_j$, of norm $\sqrt{1+\theta^{2}}$: at $\theta=0.5$ the norm is $1.118$, at $\theta=2$ it is $2.236$. A shear changes lengths. A rotor does not. So exponentiating a root gives the one thing a rotor can never be.

The same computation in the compact basis gives the rotation of §*The Three That Turn Space*: the anti-Hermitian combination has square $-1$ on its plane, the exponential is periodic, and the norm is preserved. The difference between a root and a compact generator is the difference between a shear and a rotation, and it is not a convention.

## Six Dimensions, and the Shape That Looks Like Lorentz

**The isomorphism.** $\mathrm{SU}(4)$ is the double cover of $\mathrm{SO}(6)$, and at the level of algebras this is the coincidence $A_{3}=D_{3}$: dimension $15$ both, rank $3$ both, twelve roots both, Weyl group of order $24$ both. The list of low-dimensional coincidences records it beside $B_{2}=C_{2}$ and $A_{1}=B_{1}=C_{1}$, in [List of Lie Groups](../articles_maths/list-of-lie-groups.html).

**What that buys.** Every exponential of a generator is a rotation of a six-dimensional real space, and the quartet of the model is a spinor of that rotation rather than a vector of it. The six-dimensional space is a real form of the antisymmetric square of the quartet, and under the split $\mathbf4=\mathbf1\oplus\mathbf3$ it decomposes as
$$
\Lambda^{2}(\mathbf1\oplus\mathbf3)=\Lambda^{2}\mathbf3\ \oplus\ (\mathbf1\otimes\mathbf3)=3+3,
$$
which is $3$ spatial planes and $3$ planes through the lepton line. The dimension count is the grid's count of planes, and it is the reason the article could speak of six planes without choosing a basis.

What that does not buy. The shape $3+3$ is the shape of the Lorentz algebra, rotations plus boosts, and this is exactly why the leptoquark directions are mistaken for boosts in a hurry. The form on the six-dimensional space is definite, because it is induced by the definite Hermitian form of the carrier. A Lorentzian six would be $\mathfrak{so}(1,5)$; a Lorentzian four inside it would be $\mathfrak{so}(3,1)$, and that is a different real form of a different complex algebra. The shape is a coincidence of dimensions and the signature is what decides.

The honest statement of the coincidence. Three planes turn the three lines and three turn a plane through the lepton line. In the compact form the second three are Euclidean rotations. In a Lorentzian form the second three would be the boosts. The frame is the compact form, so they are rotations, and the word boost names a direction of the grid and not an element of the group.

## The Six Real Planes, and the Rotors Inside Them

**The generators.** The algebra's two-sided action supplies the six arrays
$$
\mathfrak k_L=\{L_{\vec e_x},L_{\vec e_y},L_{\vec e_z}\},\qquad
\mathfrak k_R=\{R_{\vec e_x},R_{\vec e_y},R_{\vec e_z}\},\qquad
\operatorname{span}(\mathfrak k_L\cup\mathfrak k_R)=\mathfrak{so}(4),
$$
six matrices, anti-Hermitian and traceless, independent, spanning the six-dimensional space of real antisymmetric matrices. Every pair commutes across the two triples, $[L_{e_a},R_{e_b}]=0$, so the two triples are two commuting $\mathfrak{su}(2)$'s inside $\mathfrak{so}(4)$. This is $\mathrm{Spin}(4)\to\mathrm{SO}(4)$, and the exponentials are rotors of the carrier's four-space. One correction of reading, and it is the whole of the model's change: $\mathfrak{so}(4)$ is a subalgebra **of** $\mathfrak{su}(4)$ and not a pair of factors **beside** it, so no connection of this model is a left or a right rotor. The six arrays are combinations of the fifteen, and the three lines are what the fifteen contain.

A single factor is not a spatial rotor. Take the left rotor $\exp(\theta L_{\vec e_x})$ and apply it to the time direction:
$$
\exp(\theta L_{\vec e_x})\,e_t=\cos\theta\,e_t+\sin\theta\,\vec e_x .
$$
At $\theta=0.7$ the coefficients are $0.7648$ and $0.6442$, that is $\cos0.7$ and $\sin0.7$. The time direction has moved into a adjoint direction. A rotor that does this is a rotation of the four-space and not of three-space. The right factor alone does the same to $e_t$; the two differ only on the second plane each of them turns, $\{y,z\}$, where the right factor's angle carries the opposite sign.

The spatial rotors are the paired ones. The two-sided action of the algebra is $X\mapsto uXu^{-1}$, which is left multiplication by $u$ and right multiplication by $u^{-1}$ together. That pairing fixes the time direction and turns the three lines:
$$
u=e^{\theta \vec e_x}:\qquad
e_t\mapsto e_t,\qquad
\vec e_x\mapsto \vec e_x,\qquad
\vec e_y\mapsto\cos2\theta\,\vec e_y+\sin2\theta\,\vec e_z .
$$
At $\theta=0.5$ the coefficients are $0.5403$ and $0.8415$, that is $\cos1$ and $\sin1$: the rotor turns space by twice its own angle, which is the corpus's half-angle statement read on the carrier. The spatial rotors are the pairs $(L_{u},R_{u^{-1}})$. That is the diagonal of $\mathrm{Spin}(4)$ in the convention $x\mapsto u_{1}xu_{2}^{-1}$, and it is not either factor and not their naive diagonal: the pair $(L_{u},R_{u})$, with equal parameters, sends $e_t$ to $u^{2}e_t=\cos2\theta\,e_t+\sin2\theta\,\vec e_x$, which leaves the lepton line only at $\theta=\pi/2$, and then reverses it rather than fixing it.

So the second claim has a true form and a false form. True: left and right multiplication are the two triples of rotors, each a group of rotors of the carrier's four-space, and together they generate the spatial rotors through the paired action. False: either factor alone is a group of spatial rotors. The pair is what turns space.

And a local version would be a third thing. If these six arrays were made local, their exponentials on an isospin doublet would be rotations of a two-state space, the Bloch ball. That is a statement about a different model: this one makes the local fifteen and nothing else, and the doublet action is written downstream, where the weak pair is an index and not a piece of the algebra.

## The Ledger of the Fifteen

| block | count | the exponential is | a rotor of | of spacetime? |
|---|---|---|---|---|
| spatial planes, real generator | $3$ | a rotation of $B_V$, the lepton line fixed | the carrier's three-space | no, of the carrier |
| spatial planes, imaginary generator | $3$ | a complex rotation, not a real matrix | a plane of the six | no |
| mixed planes, real generator | $3$ | a rotation of a plane through the lepton line | the carrier's four-space | no |
| mixed planes, imaginary generator | $3$ | a complex rotation, the boost's partner | a plane of the six | no |
| diagonal, four cells less the trace | $3$ | a phase on a spatial line or on the lepton line | no real plane | no |
| boost directions, a second reading of the mixed imaginary cells | — | not in the group: the Hermitian generator, $-i$ times the cell | — | — |

Fifteen entries, and one row that is not a generator. The last row is the article: the boost directions are named by cells of the grid and the boosts themselves are outside the algebra.

The four statements the ledger supports.

- Three of the fifteen turn the carrier's three-space, and no others do.
- Three more turn the four-space of the quartet, and each carries the lepton line into a spatial line, which is why the leptoquarks are the bosons of that block.
- The nine imaginary generators of $\mathrm{SU}(4)$ turn planes of a six-dimensional space and no real plane of the quartet.
- No exponential of the fifteen is a Lorentz boost, and the reason is a sign in the form and not a gap in the algebra.

## What the Article Does Not Claim

It does not identify the carrier's space with spacetime. The model's quartet is a formal copy. The proof is in [The Primordial Model](the-primordial-model-four-lines-fifteen-generators-one-declaration.html), §*The Carrier Is a Copy, and Here Is the Theorem*: if $\mathrm{SU}(4)$ acted on the same four dimensions as the Lorentz action, it would sit in that action's commutant, and the compact part of the commutant is $\mathfrak{su}(2)$ of dimension three, not fifteen. So a rotor of the carrier's three-space is a rotor of the carrier's three-space, and the identification of that space with laboratory space is a separate claim that this frame refuses.

It does not claim that the frame derives the Lorentz group. The Lorentz group is derived in the corpus, as the automorphism group of the algebra's norm on the real slice. It is a different group on a different form, acting on a different module. The frame and the Lorentz group meet in the rotations of a four-dimensional Euclidean space, and that intersection is the theorem of §*The Two Forms on the Carrier*.

It does not claim that the compact rotations of the model are physical rotations. The eight gluons do not rotate apparatus. The three real eight generators turn the three lines, and whether the three lines is a direction of space is the open identification above. What is claimed is exact and smaller: which exponentials are real matrices, which are not, and which of them preserve which form.

It does not claim that no boost exists in the corpus. The corpus has the boosts, in the split directions $K_{\imath}=\tfrac12 i\vec e_{\imath}$, Hermitian, with real rapidity, in [The Six Generators and Their Commutators](the-six-generators-and-their-commutators.html) and [The Two Casimirs of the Lorentz Algebra](the-two-casimirs-of-the-lorentz-algebra.html). What this article adds is that they are not in $\mathfrak{su}(4)$, and that the reason is a trace.

## The Checks

Fifteen recomputations on the coefficient frame, the quartet ordered $(t,x,y,z)$.

| check | result |
|---|---|
| fifteen generators of $\mathfrak{su}(4)$ anti-Hermitian and traceless | $15/15$ |
| forty-five exponentials unitary, determinant one, eigenvalues of modulus one | $0$ failures |
| the six $\mathfrak{so}(4)$ arrays inside the fifteen | coordinates, and rank of the fifteen with the six, $15$ |
| $\operatorname{tr}X^{2}=-\lVert X\rVert^{2}$ on twenty random elements | largest deviation $1.4\times10^{-14}$ |
| the boost: $\operatorname{tr}K^{2}$, Hermitian, in the algebra | $+2$, yes, no |
| the boost's exponential: preserves $\eta_{\mathrm{M}}$, unitary | yes, no |
| boost eigenvalue moduli at rapidity $0.75$ | $0.4724$, $1$, $1$, $2.1170$ |
| the rotation $\exp(\theta A_{xy})$: fixes $e_t$ and $\vec e_z$, image of $\vec e_x$ at $\theta=0.4$ | yes, $(0,0.9211,-0.3894,0)$ |
| the rotation $\exp(\theta A_{tx})$: image of $e_t$ at $\theta=0.4$ | $(0.9211,-0.3894,0,0)$ |
| the rotation is real, orthogonal, unitary; a generic unitary is not orthogonal | yes; largest imaginary entry $0.717$ |
| the six matrices $\{A_{xy},A_{yz},A_{zx},S_{tx},S_{ty},S_{tz}\}$ close | $15/15$ brackets inside |
| their traces of squares | $-2,-2,-2,+2,+2,+2$ |
| root exponentials are shears: norm of $\exp(\theta E_{tx})\vec e_x$ | $1.118$ at $\theta=0.5$, $2.236$ at $\theta=2$ |
| roots of $\mathfrak{su}(4)$ at $H=\tfrac i2\operatorname{diag}(3,1,-1,-3)$ | twelve, values $\pm i,\pm2i,\pm3i$ twice each |
| $\{L_{e_a}\}\cup\{R_{e_a}\}$: anti-Hermitian, traceless, independent, spanning $\mathfrak{so}(4)$ | $6/6$, rank $6$ |
| all nine cross-commutators $[L_{e_a},R_{e_b}]$; the paired rotor's action on $\vec e_y$ | zero; $\cos2\theta$, $\sin2\theta$ |

## Summary

Exponentiating a generator gives a group element, and a rotor only after a real space and a form are named. For the fifteen generators of the frame the naming has an exact answer.

Three generators turn the carrier's three-space: the real spatial planes, which fix the lepton line. Their exponentials are the only rotors of that space among the fifteen.

Three turn the four-space of the quartet, each carrying the lepton line into a adjoint direction: the real generators of the mixed planes, the six leptoquark cells paired into three planes.

Nine are not real matrices. They exponentiate to complex matrices that turn planes of the six-dimensional space of $\mathrm{Spin}(6)$ and move the real quartet off itself.

No exponential is a Lorentz boost. A boost preserves the algebra's norm and is not unitary; every element of the group is unitary; $\mathrm{SU}(4)$ and $\mathrm{SO}(4,\mathbb{C})$ meet exactly in $\mathrm{SO}(4)$. Three independent proofs, one sign, and a trace of the square that reads $-2$ against $+2$.

Left and right multiplication are the two triples of rotors of the carrier's four-space, and they span the six real planes of $\mathfrak{so}(4)$ inside the fifteen. Neither triple is a group of spatial rotors; the spatial rotors are the pairs with the right parameter the inverse of the left, and that pairing is what turns the three lines and fixes the lepton line. They are a subalgebra and not a factor: nothing of this model is made local on them, and the weak pair below $M_{\mathrm{VR}}$ is an index that this algebra does not carry.

The roots are twelve, not fifteen, they are outside $\mathfrak{su}(4)$, and their exponentials are shears.

## Summary of Notation

| symbol | what it is |
|---|---|
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the base of $\mathbb B$, with $\vec e_k^{2}=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically |
| $B_V$ | the three lines, $\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}$ |
| $E_{jk}$ | the matrix unit of $M_4(\mathbb{C})$ in the order $(t,x,y,z)$ |
| $A_{jk}=E_{jk}-E_{kj}$ | the real antisymmetric generator of the plane $\{j,k\}$ |
| $S_{jk}=E_{jk}+E_{kj}$ | the real symmetric partner; $iS_{jk}$ is the cell in the algebra |
| $K_{tx}=S_{tx}$ | the boost of the $t$–$x$ plane, Hermitian and outside $\mathfrak{su}(4)$ |
| $\eta_{\mathrm{M}}$ | $\operatorname{diag}(1,-1,-1,-1)$, the Minkowski form on the quartet |
| $L_{e_a}$, $R_{e_a}$ | left and right multiplication by an imaginary unit |
| $\mathfrak k_L,\mathfrak k_R$ | the two commuting $\mathfrak{su}(2)$'s spanning $\mathfrak{so}(4)\subset\mathfrak{su}(4)$; not group factor |
| $\langle X,Y\rangle_{*}=\operatorname{Sc}(XY^{*})$ | the Hermitian form of the carrier, definite |
| $\langle Q\rangle_{\natural}=\sum_{\imath}Q_{\imath}^{2}$ | the algebra's multiplicative quadratic form |
| $\mathfrak{su}(4)=\mathfrak{so}(4)\oplus i\,\mathrm{Sym}_0(4,\mathbb{R})$ | the Cartan split, $6+9=15$ |

## Further Reading

- S. Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces*, Academic Press, 1978 — the Cartan decomposition, the symmetric pair $\mathrm{SU}(n)/\mathrm{SO}(n)$ and the compact real form.
- R. Gilmore, *Lie Groups, Lie Algebras, and Some of Their Applications*, Wiley, 1974 — the exponential map, the compact and split real forms, and the inertia that separates them.
- H. Georgi, *Lie Algebras in Particle Physics*, Benjamin Cummings, 1982 — the physicists' Hermitian generators, the $i$ in the exponential, and the $\mathrm{SU}(n)$ conventions.
- J. F. Cornwell, *Group Theory in Physics*, Academic Press, 1984 — $\mathrm{SU}(4)$ and its identification with $\mathrm{Spin}(6)$.
- The corpus: [The Two Casimirs of the Lorentz Algebra](the-two-casimirs-of-the-lorentz-algebra.html) for the two generator conventions and the signs each carries; [The Lorentz Group as Biquaternion Norm Automorphisms](the-lorentz-group-as-biquaternion-norm-automorphisms.html) for the Lorentz group as the automorphism group of the norm; [Classification of the Bosons](classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy.html) for the cells and the planes used here; [The Primordial Model](the-primordial-model-four-lines-fifteen-generators-one-declaration.html) for the frame, the ladder and the copy theorem. [Construction of the AXF Matrices of the Fifteen Generators](construction-of-the-axf-matrices-of-the-fifteen-generators.html) for the fifteen arrays printed one apiece and separated by algebra, the fifteen of $\mathfrak{su}(4)$ with the six halves beside them.
