# __The Rotors of the Fifteen Generators: Three in Space, Three in the Quartet, Nine Complex, with No Boost (simplified)__

----> <a href="../articles_physics/the-rotors-of-the-fifteen-generators.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Three of the fifteen generators turn the carrier's three-space, three turn the four-space of the quartet and carry the lepton line into a spatial line, nine are not real matrices at all so their exponentials move the real quartet off itself, and no exponential of the fifteen is a Lorentz boost — because a boost preserves the algebra's norm and is not unitary, and every element of the group is unitary.

## The Load-Bearing Ideas

### 1. A rotor is a pair, and the two forms on the carrier decide everything

A rotor is an element of a spin group — a single exponential of a generator — acting by a rotation on a quadratic space, and the space is part of the word: the same group element is a rotor of one space and not of another, and rotors are not transitive. Two forms live on the carrier, and the two candidate groups are their automorphism groups. The Hermitian form $\langle X,Y\rangle_*=\operatorname{Sc}(XY^*)$ is positive definite and $\mathrm{SU}(4)=\{M:M^{\dagger}M=\mathrm{I},\ \det M=1\}$ is its unitary group, with $\mathfrak{su}(4)=\{X:X^{\dagger}=-X,\ \operatorname{tr}X=0\}$. The symmetric form $\langle Q\rangle_{\natural}=\sum_{\imath}Q_{\imath}^2$ is the algebra's own multiplicative quadratic form, whose automorphisms on the real slice are the Lorentz group.

Theorem: $\mathrm{SU}(4)\cap\mathrm{SO}(4,\mathbb{C})=\mathrm{SO}(4)$. An element of the intersection is unitary and complex orthogonal, $M^{\dagger}M=\mathrm{I}$ and $M^{\mathsf{T}}M=\mathrm{I}$, so $M^{\dagger}=M^{\mathsf{T}}$, that is $\bar M=M$, and $M$ is real; a real unitary matrix is orthogonal and conversely, so the intersection is the real orthogonal group and the determinant condition cuts it to $\mathrm{SO}(4)$. The shared elements are the rotations of a four-dimensional Euclidean space: the Lorentz group contains three rotations and three boosts, the rotations are in the intersection and the boosts cannot be, because they are not unitary.

### 2. The Cartan split decides which exponentials are real

$$
\mathfrak{su}(n)=\mathfrak{so}(n)\oplus i\,\mathrm{Sym}_0(n,\mathbb{R}),
$$

a direct sum of real vector spaces of dimensions $\tfrac{n(n-1)}{2}$ and $\tfrac{n(n+1)}{2}-1$ — at $n=4$, $6+9=15$ — because a matrix is anti-Hermitian exactly when its real part is antisymmetric and its imaginary part is $i$ times a real symmetric matrix. Lemma: of the fifteen, exactly six have a real exponential, and they are the six of $\mathfrak{so}(4)$ — a real matrix has a real exponential, and conversely differentiating $\exp(\theta X)$ at $\theta=0$ gives $X$ real, so the real exponentials are exactly the real generators and no generator outside $\mathfrak{so}(4)$ contributes one; the other nine have complex exponentials, and a complex matrix carries the real quartet off itself.

The split is a grading and not a sum of algebras: the bracket takes $\mathfrak{so}(4)$ to itself, $i\,\mathrm{Sym}_0$ to $\mathfrak{so}(4)$, and mixes them in pairs — a symmetric pair with symmetric space $\mathrm{SU}(4)/\mathrm{SO}(4)$. A reader who reads the sum as two ideals has asserted that $i\,\mathrm{Sym}_0$ is closed under the bracket, which it is not.

### 3. The three that turn space, and the three that turn the quartet

The three real generators of the spatial planes fix the lepton line — $A_{xy}e_t=A_{xz}e_t=A_{yz}e_t=0$ — which is the statement that the strong group fixes the lepton line, read on the generators: $\mathfrak{so}(3)\subset\mathfrak{su}(3)\subset\mathfrak{su}(4)$, and the three are the real-rotation part of the eight. Their exponentials are rotors of three-space:

$$
\exp(\theta A_{xy})e_t=e_t,\qquad \exp(\theta A_{xy})\vec e_z=\vec e_z,\qquad \exp(\theta A_{xy})\vec e_x=\cos\theta\,\vec e_x-\sin\theta\,\vec e_y,
$$

the exponential fixing the lepton line point by point, turning the three lines and preserving the Euclidean form. The check: at $\theta=0.4$ the image of $\vec e_x$ is $(0,\,0.9211,\,-0.3894,\,0)$ with $e_t$ and $\vec e_z$ fixed, and at $\theta=1.2$ it is $(0,\,0.3624,\,-0.9320,\,0)$ — the angle is $\theta$ and not $2\theta$, because the rotation acts on the three lines, a vector of $\mathfrak{so}(3)$ and not a spinor of it.

The mixed band is where the shape of a boost appears, and the identification fails for one sign. $A_{tx}=E_{tx}-E_{xt}$ is real, anti-Hermitian and traceless, so its exponential is a rotation of the $t$–$x$ plane:

$$
\exp(\theta A_{tx})e_t=\cos\theta\,e_t-\sin\theta\,\vec e_x,\qquad \exp(\theta A_{tx})\vec e_y=\vec e_y,\qquad \exp(\theta A_{tx})\vec e_z=\vec e_z,
$$

at $\theta=0.4$ the image of $e_t$ being $(0.9211,-0.3894,0,0)$; it is real and orthogonal, so a rotor of the quartet, and not a boost, since it preserves the Euclidean form and not the Minkowski one. The boost of the same plane is the second cell read with the other sign of the $i$: $K_{tx}=S_{tx}=-i(iS_{tx})$ — so the boost direction is a cell of the grid and the boost itself is $-i$ times the cell; the cell is in the group with a unitary exponential, the boost is Hermitian with a non-unitary one. At rapidity $\eta$, $\exp(\eta K_{tx})^{\mathsf{T}}\eta_{\mathrm{M}}\exp(\eta K_{tx})=\eta_{\mathrm{M}}$ with $\eta_{\mathrm{M}}=\operatorname{diag}(1,-1,-1,-1)$ and eigenvalues $e^{\eta},e^{-\eta},1,1$; at $\eta=0.75$ the moduli are $0.4724$, $1$, $1$, $2.1170$ — a real eigenvalue other than one is exactly what a unitary matrix cannot have.

What the model keeps is the direction and not the boost: the six cells of the mixed band are the six leptoquarks, with $B-L=\pm\tfrac43$ and $Q=\pm\tfrac23$; in a Lorentzian reading those would be the three boost planes with two generators apiece, and the frame keeps the planes and drops the sign of the form, so they are compact rotations of a plane through the lepton line — the reason the leptoquarks are massive vector bosons of a compact group rather than connections of a non-compact one.

### 4. Three one-line proofs that no boost is in the group

1. Eigenvalues: for $X\in\mathfrak{su}(4)$ the matrix $iX$ is Hermitian, so $X$ has purely imaginary eigenvalues and $\exp X$ has eigenvalues on the unit circle; a boost has the real eigenvalues $e^{\pm\eta}$, and no choice of basis, conjugation or product of exponentials avoids this, since a product of unit-modulus eigenvalues still has unit modulus.
2. Trace of the square: $\operatorname{tr}X^2=-\operatorname{tr}(XX^{\dagger})=-\lVert X\rVert^2\le0$ for $X\in\mathfrak{su}(4)$, while $\operatorname{tr}K_{tx}^2=+2$ for the boost; the trace of the square is conjugation-invariant, so no conjugate of a boost lands in the algebra either — the Killing-form argument in its smallest form, $\mathfrak{su}(4)$ having inertia $(0,15)$ and $\mathfrak{so}(3,1)$ having $(3,3)$.
3. Compactness: $\mathrm{SU}(4)$ is compact, a closed subgroup of a compact group is compact, and $\mathrm{SO}^{+}(3,1)$ is not — a non-compact group cannot sit inside a compact one at any level.

What the Lorentz algebra does do: the six matrices $\{A_{xy},A_{yz},A_{zx}\}$ and $\{S_{tx},S_{ty},S_{tz}\}$ close under the bracket and form $\mathfrak{so}(3,1)$ on the quartet, all fifteen brackets landing in the span, with commutators of rotations giving rotations, of a rotation and a boost giving boosts, and of two boosts giving a rotation; of the six, three are anti-Hermitian and in $\mathfrak{su}(4)$ and three are Hermitian and outside it, separated by the trace of the square, $-2$ against $+2$. So the Lorentz algebra is present in the frame's cells and only half of it is present in the group: the rotations survive exponentiation and the boosts need the $-i$, which takes them out.

### 5. The roots are outside the algebra, and their exponentials are shears

$\mathfrak{su}(4)$ has rank three and twelve roots, not fifteen: fifteen is the dimension, and $12+3=15$. The check computes the twelve as the nonzero eigenvalues of $\operatorname{ad}_H$ at the regular $H=\tfrac i2\operatorname{diag}(3,1,-1,-3)$: they are $\pm i,\pm2i,\pm3i$, each twice, the half putting them at unit spacing since $\operatorname{ad}_H$ multiplies $E_{jk}$ by $\tfrac i2(\lambda_j-\lambda_k)$ and the differences of $(3,1,-1,-3)$ are $2,4,6$ and their negatives.

A root vector $E_{jk}$ with $j\ne k$ is traceless and not anti-Hermitian, so it is in $\mathfrak{sl}(4,\mathbb{C})$ and not in $\mathfrak{su}(4)$; the compact generators of the same plane are $E_{jk}-E_{kj}$ and $i(E_{jk}+E_{kj})$, the cells of the grid. And a root's exponential is a shear: $\exp(\theta E_{jk})=\mathrm{I}+\theta E_{jk}$ because $E_{jk}^2=0$, so on $e_k$ the result is $e_k+\theta e_j$ of norm $\sqrt{1+\theta^2}$ — at $\theta=0.5$ the norm is $1.118$, at $\theta=2$ it is $2.236$. A shear changes lengths; a rotor does not. The compact combination has square $-1$ on its plane, a periodic exponential and a preserved norm: the difference between a root and a compact generator is the difference between a shear and a rotation, and it is not a convention.

### 6. The six real planes, and the rotors inside them

The two-sided action supplies $\mathfrak{k}_L=\{L_{\vec e_x},L_{\vec e_y},L_{\vec e_z}\}$ and $\mathfrak{k}_R=\{R_{\vec e_x},R_{\vec e_y},R_{\vec e_z}\}$, six anti-Hermitian traceless independent matrices spanning $\operatorname{span}(\mathfrak{k}_L\cup\mathfrak{k}_R)=\mathfrak{so}(4)$; every pair commutes across the two triples, $[L_{e_a},R_{e_b}]=0$, so the two triples are two commuting $\mathfrak{su}(2)$'s inside $\mathfrak{so}(4)$, and the exponentials are rotors of the carrier's four-space. One correction of reading, and it is the whole of the model's change: $\mathfrak{so}(4)$ is a subalgebra *of* $\mathfrak{su}(4)$ and not a pair of factors *beside* it, so no connection of this model is a left or a right rotor.

A single factor is not a spatial rotor: $\exp(\theta L_{\vec e_x})e_t=\cos\theta\,e_t+\sin\theta\,\vec e_x$, at $\theta=0.7$ with coefficients $0.7648$ and $0.6442$ — the time direction has moved into a adjoint direction, so this is a rotation of the four-space and not of three-space. The spatial rotors are the paired ones: the two-sided action $X\mapsto uXu^{-1}$ is left multiplication by $u$ and right by $u^{-1}$ together, and with $u=e^{\theta \vec e_x}$ it gives $e_t\mapsto e_t$, $\vec e_x\mapsto \vec e_x$, $\vec e_y\mapsto\cos2\theta\,\vec e_y+\sin2\theta\,\vec e_z$ — at $\theta=0.5$ the coefficients $0.5403$ and $0.8415$, that is $\cos1$ and $\sin1$, the rotor turning space by twice its own angle, the half-angle statement read on the carrier. The spatial rotors are the pairs $(L_u,R_{u^{-1}})$, the diagonal of $\mathrm{Spin}(4)$, not either factor and not the naive diagonal: the pair $(L_u,R_u)$ sends $e_t$ to $u^2e_t=\cos2\theta\,e_t+\sin2\theta\,\vec e_x$, leaving the lepton line only at $\theta=\pi/2$ and then reversing it. So the second claim has a true form — left and right multiplication are the two triples of four-space rotors, generating the spatial rotors through the pairing — and a false form: either factor alone is not a group of spatial rotors.

### 7. The ledger

| block | count | the exponential is | a rotor of | of spacetime? |
|---|---|---|---|---|
| spatial planes, real generator | $3$ | a rotation of $B_V$, lepton line fixed | the carrier's three-space | no, of the carrier |
| spatial planes, imaginary generator | $3$ | a complex rotation, not a real matrix | a plane of the six | no |
| mixed planes, real generator | $3$ | a rotation of a plane through the lepton line | the carrier's four-space | no |
| mixed planes, imaginary generator | $3$ | a complex rotation, the boost's partner | a plane of the six | no |
| diagonal, four cells less the trace | $3$ | a phase on a spatial line or on the lepton line | no real plane | no |
| boost directions, a second reading of the mixed imaginary cells | — | not in the group: the Hermitian generator, $-i$ times the cell | — | — |

Three of the fifteen turn the carrier's three-space and no others; three more turn the four-space, each carrying the lepton line into a spatial line, which is why the leptoquarks are that block's bosons; the nine imaginary generators turn planes of a six-dimensional space and no real plane of the quartet; and no exponential is a Lorentz boost, for a sign in the form and not a gap in the algebra.

### 8. What the article does not claim

- It does not identify the carrier's space with spacetime: the quartet is a formal copy, and the proof is that if $\mathrm{SU}(4)$ acted on the same four dimensions as the Lorentz action it would sit in that action's commutant, whose compact part is $\mathfrak{su}(2)$ of dimension three, not fifteen.
- It does not claim the frame derives the Lorentz group: the Lorentz group is the automorphism group of the algebra's norm on the real slice — a different group on a different form acting on a different module — and the two meet in the rotations of a four-dimensional Euclidean space.
- It does not claim the compact rotations are physical rotations: the eight gluons do not rotate apparatus; what is claimed is smaller and exact — which exponentials are real, which are not, and which preserve which form.
- It does not claim no boost exists in the corpus: the boosts are there, in the split directions $K_{\imath}=\tfrac12i\vec e_{\imath}$, Hermitian, with real rapidity; what is added is that they are not in $\mathfrak{su}(4)$, and the reason is a trace.

## Five-Sentence Summary

1. A rotor is a pair of group element and quadratic space, and the carrier has two forms — the definite Hermitian one whose unitaries are $\mathrm{SU}(4)$ and the algebra's own norm whose real-slice automorphisms are the Lorentz group — with $\mathrm{SU}(4)\cap\mathrm{SO}(4,\mathbb{C})=\mathrm{SO}(4)$ because a unitary complex-orthogonal matrix is real.
2. The split $\mathfrak{su}(4)=\mathfrak{so}(4)\oplus i\,\mathrm{Sym}_0$, $6+9=15$, is a grading, and exactly six generators have real exponentials, the six of $\mathfrak{so}(4)$.
3. Three real spatial generators fix the lepton line and rotate the three lines by $\theta$, three real mixed generators rotate a plane through the lepton line by $\theta$ without being boosts, and nine imaginary generators move the real quartet off itself.
4. No boost is in the group, for three independent reasons — unit-modulus eigenvalues, $\operatorname{tr}X^2\le0$ against $\operatorname{tr}K^2=+2$, and compactness — while the Lorentz algebra sits in the cells with three anti-Hermitian and three Hermitian generators.
5. The roots are twelve and outside the algebra, their exponentials are shears of norm $\sqrt{1+\theta^2}$, and the spatial rotors are the paired left-right rotations $(L_u,R_{u^{-1}})$ that turn space by twice the parameter — the diagonal of $\mathrm{Spin}(4)$, not either factor.

## One-Sentence Version

The fifteen exponentials are three rotations of the carrier's three-space, three rotations of the quartet through the lepton line, nine complex matrices and not one Lorentz boost, and the reason the boost is absent is a sign in the form: it is Hermitian where every element of $\mathrm{SU}(4)$ is unitary.

## What This Simplification Omits

- The five-sense table of the word rotor, the cell-by-cell block table of the Cartan split, the checks, and the summary, notation table and further reading.

Kept: the rotor definition and the two forms; the intersection theorem with its proof; the split, the real-exponential lemma and the grading warning; both rotation families with all numerical images; the boost cell and its eigenvalues; all three no-boost proofs and the $\mathfrak{so}(3,1)$ presence; the root count, the $H$ spectrum and the shear norms; the six-plane triples with both counter-examples and the half-angle; the full ledger; and all four disclaimers.
