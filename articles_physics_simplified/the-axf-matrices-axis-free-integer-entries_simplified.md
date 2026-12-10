# __The AXF Matrices: Axis-Free, Integer Entries (simplified)__

----> <a href="../articles_physics/the-axf-matrices-axis-free-integer-entries.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the coefficient basis — the four units $e_t,\vec e_x,\vec e_y,\vec e_z$ themselves — the left multiplication $L_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=[\tilde Qe_{\jmath}]_{\imath}$ gives a $4\times4$ array whose entries are the multiplication table, so it chooses no spatial direction, adds no datum, and holds ten structural properties at once; and that array is one representative of a conjugacy class of $96$ signed-permutation relatives, which is what makes the frame of a printed matrix readable from its entries.

## The Load-Bearing Ideas

### 1. The array is the product, written out

The unit is $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_{\imath}=q_{\imath}+iq'_{\imath}$ (real parts $q_{\imath}$, $q'_{\imath}$; $i$ the central imaginary unit), the product is the table $e_{\imath}e_{\jmath}=\sum_\rho\varepsilon_{\imath\jmath\rho}e_\rho$ with $\varepsilon_{\imath\jmath\rho}\in\{0,+1,-1\}$, and the array is

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-Q_x&-Q_y&-Q_z\\
Q_x&Q_t&-Q_z&Q_y\\
Q_y&Q_z&Q_t&-Q_x\\
Q_z&-Q_y&Q_x&Q_t
\end{pmatrix}.
$$

The ${\jmath}$-th column is the product with the ${\jmath}$-th unit, so the first column recovers the element ($\tilde Qe_t=\tilde Q$), the assignment is injective and multiplicative, and its image is a four-complex-dimensional subalgebra $\mathbb{B}_L$ with unit $\mathrm{I}_4$. No complex number appears in the table because $i$ is central and carried by the coefficients. The right family, $R_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=[\vec e_{\jmath}\tilde Q]_{\imath}$, is the same rule on the other side, is anti-multiplicative, and commutes with the left family.

A consequence for checking: an identity between elements becomes an identity between integer arrays, and a wrong sign shows up as a wrong entry where the table says $\pm1$ — whereas in a display whose entries are in $\mathbb{Z}[i]$ and equal the table conjugated by a dense matrix, the same error is a wrong complex number inside a sum and the table must be reconstructed before it can be checked.

### 2. The ten properties, all at once

| | Property |
|---|---|
| (a) | every entry lies in $\{0,+1,-1\}$; no imaginary unit appears |
| (b) | each matrix is a signed permutation matrix |
| (c) | each is orthogonal over $\mathbb{R}$, hence also unitary |
| (d) | the entries are the structure constants, read by columns |
| (e) | the transpose is the quaternion conjugation, $L(\tilde Q)^{\mathsf T}=L(\tilde Q^{\natural})$ |
| (f) | the stitch is real and diagonal, $R=DL^{\mathsf T}D$ with $D=\operatorname{diag}(1,-1,-1,-1)$ |
| (g) | the eight matrices $\pm L_{\mathrm{axf},e_{\imath}}$ are the quaternion group $Q_8$ |
| (h) | a cyclic relabelling of the three directions conjugates every matrix by a permutation matrix |
| (i) | the real slice is preserved: $\mathbb{H}\subset\mathbb{B}$ lands in $M_4(\mathbb{R})$ |
| (j) | $\det L_{\mathrm{axf},e_{\imath}}=1$ and $2\,\mathrm{Sc}L_{\mathrm{axf},e_{\imath}}=4\delta_{\imath t}$ |

(b) and (d) are the root: the basis is multiplicative, so each column of a matrix is a signed basis vector; the rest follow. Every one is a property of this frame, not of the algebra.

### 3. The stitch, and the two adjoints that need no frame

$$
R_{\mathrm{axf}}(\tilde Q)=D\,L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}D,
\qquad
R_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=s_{\imath}s_{\jmath}L_{\mathrm{axf}}(\tilde Q)_{\jmath\imath},
\qquad s_t=1,\ s_x=s_y=s_z=-1 .
$$

$D$ is three objects in one: the switch between the families, the Gram matrix of the symmetric form $\beta(\tilde X,\tilde Y)=\operatorname{Sc}(\tilde X\tilde Y)$, and the matrix of the quaternion conjugation in this basis. Two identities follow, and they are the reason the frame is used:

$$
L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}=L_{\mathrm{axf}}(\tilde Q^{\natural}),
\qquad
L_{\mathrm{axf}}(\tilde Q)^{\dagger}=L_{\mathrm{axf}}(\tilde Q^{*}),
$$

the transpose being the quaternion conjugation and the dagger the Hermitian conjugation. In a general frame the transpose of a left matrix is a conjugate of a right one, $L^{\mathsf T}=\mathsf{W}R\mathsf{W}^{-1}$, so both identities are properties of this basis. The gain is that a pairing is visible: the quaternionic conjugation is the pairing the norm $N$ uses and the Hermitian one the pairing $H$ uses, each an operation of one letter on the array with no conjugating matrix between them. Boundary: the pairings themselves are extra data, and the Dirac adjoint is not an operator on the element at all but a pairing of two elements, so no frame supplies it.

### 4. The invariants and the four norms

$$
2\,\mathrm{Sc}L_{\mathrm{axf}}(\tilde Q)=4Q_t,\qquad
\det L_{\mathrm{axf}}(\tilde Q)=\langle\tilde Q\rangle_{\natural}^{2}=N^{2},
$$

$$
\chi(\eta)=\bigl((\eta-Q_t)^{2}+B^{2}\bigr)^{2},\qquad
\operatorname{spec}=\{Q_t+iB,\ Q_t-iB\}\ \text{each twice},\qquad B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2},
$$

with $\eta$ the eigenvalue and $\chi(\eta)$ the characteristic polynomial. The rank is even — twice the rank of the $2\times2$ image — hence $0$, $2$ or $4$; a matrix of rank one or three is a general matrix of the ambient and not the left matrix of any element.

Each norm is the quarter-trace of one word in the array, the quarter being the price of the block: a quadratic word in the $4\times4$ matrix carries four times its $2\times2$ value.

| Norm | Algebra value | Matrix formula | Value ring | Definite |
|---|---|---|---|---|
| plain $P$ | $Q_t^{2}-B^{2}$ | $\tfrac142\,\mathrm{Sc}(M^{2})$ | $\mathbb{C}$ | no |
| quaternionic $N$ | $Q_t^{2}+B^{2}$ | $\tfrac14\operatorname{Tr}(M^{\mathsf T}M)$ | $\mathbb{C}$ | no |
| Hermitian $H$ | $\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ | $\tfrac142\,\mathrm{Sc}(M^{\dagger}M)$ | $\mathbb{R}$ | yes |
| Krein $K$ | $\lvert Q_t\rvert^{2}-\sum_{\imath\in\{x,y,z\}}\lvert Q_{\imath}\rvert^{2}$ | $\tfrac14\operatorname{Tr}(M^{\mathsf T}M^{\dagger})$ | $\mathbb{R}$ | no |

The second and fourth rows use the transpose identity $M^{\mathsf T}=M^{\natural}$; in another frame $\tfrac14\operatorname{Tr}(M^{\mathsf T}M)$ is none of the four norms.

The determinant is one function with three readings: on the material slice it is $-(q'_t)^{2}+\lvert\vec q\rvert^{2}$, the interval; on the informational slice $q_t^{2}-\lvert\vec q'\rvert^{2}$, the causal type; on the unit-weight state slice $\tfrac14(1-\lvert\vec s_\Psi\rvert^{2})$, the mixedness. One zero set, three meanings — the light cone, the boundary of the state space and the set of pure states are one locus in three slices, and a statement about the determinant must say which slice it is on.

### 5. The six subspaces as four entrywise conditions

| Subspace | Condition on $\tilde Q$ | Condition on $M$ | Real dim. |
|---|---|---|---|
| $\mathbb{B}_{C}$ | $\tilde Q^{\natural}=\tilde Q$ | $M=\digamma_{\mathrm{scl}}\mathrm{I}_4$ | $2$ |
| $\mathbb{B}_{V}$ | $\tilde Q^{\natural}=-\tilde Q$ | $\operatorname{Tr}M=0$, equivalently $M^{\mathsf T}=-M$ | $6$ |
| $\mathbb{B}_{H}$ | $\bar{\tilde Q}=\tilde Q$ | $M=\overline M$ | $4$ |
| $\mathbb{B}_{iH}$ | $\bar{\tilde Q}=-\tilde Q$ | $M=-\overline M$ | $4$ |
| $\mathbb{B}_{\Psi}$ | $\tilde Q^{*}=\tilde Q$ | $M=M^{\dagger}$ | $4$ |
| $\mathbb{B}_{\Phi}$ | $\tilde Q^{\flat}=\tilde Q$ | $M=-M^{\dagger}$ | $4$ |

The vector condition is one condition here and two in the ambient: inside the image the trace condition and the antisymmetry coincide, because the transpose is the quaternion conjugation and $\tilde Q^{\natural}=-\tilde Q$ exactly when $Q_t=0$. The dictionary is exact on the image and only on the image — the real, Hermitian and anti-Hermitian matrices each form a real space of dimension sixteen in the ambient, and the image selects four dimensions inside each. The closure is not uniform: the centre and the quaternion subspace are subalgebras, the vector subspace is a Lie subalgebra under the commutator, and the anti-quaternion subspace and the two Hermitian subspaces are neither.

### 6. No other basis keeps the sparsity, and no direction is chosen

Let $\mathcal{F}$ be a basis in which all sixteen matrices of the four units are signed permutations. Then, after relabelling,

$$
f_t=\pm e_t,\qquad f_{\imath}=\pm e_{\sigma(k)}\ (k=x,y,z),\qquad \sigma\in S_3 ,
$$

and the count is $3!\cdot2^{4}=96$ with the scalar unit in the first slot, $3!\cdot2^{3}=48$ if the scalar unit is also fixed at $+e_t$, and $4!\cdot2^{4}=384$ if the four slots are free. So the sparse frames are the axis-free basis up to a permutation of the three directions and a sign on each vector: sparsity is a name for the frame, not a coincidence of it.

The display carries the asymmetry the algebra has and invents no other. The three vector columns are produced from the same table by the same substitution, no coefficient is singled out by position, and the symmetry of the display is the cyclic relabelling $x\mapsto y\mapsto z\mapsto x$, an algebra automorphism whose permutation matrix conjugates every array into itself. A transposition reverses the orientation and flips the sign of the table, because $\vec e_x\vec e_y=\vec e_z$ becomes $\vec e_y\vec e_x=-\vec e_z$ — a sign of the quaternion product, not a preference of the basis. Time is different, and the difference is in the object: the signs are carried by the squares, $e_t^{2}=+e_t$ and $\vec e_{\imath}^{2}=-e_t$, so the display inherits the difference without a sentence — the scalar unit occupies the first slot and the trace is $4\delta_{\imath t}$. Physical space is isotropic and spacetime is not; the array shows the first as a symmetry of the entries and the second as a sign.

Boundary: this is a statement about a frame, not a canonical basis — the axis-free family is one representative of a conjugacy class and nothing in the physics selects it; what it does is decline to add a direction the algebra does not contain.

### 7. Why the Pauli and gamma displays are refused

Both carry a spatial direction inside the notation: one entry of one matrix is diagonal by privilege, and every construction that reads a root from the display inherits that direction. No relabelling removes it, and the display then adds a direction the equation does not have — hiding structures, properties and correspondences that a reader would otherwise see. Not every frame is a defect: the test is covariance, and an array whose entries are the table needs no frame declared in a sentence that can be lost.

## What the Article Does Not Claim

- The entry reads one family, not the algebra: the Peirce display, the root, the idempotents and the compression at size two belong to the companion entry, and the refusal argument belongs to the section above it.
- It does not read the spectrum; the eigenvalue pair is named only because the matrix invariants carry it, and what is established is that the pair is the same at both sizes and that the multiplicity is the module's dimension.
- The ten properties are properties of the frame: every one changes under a general change of basis, and none is a symmetry of the algebra.
- No factor in the entry is physical: the factors two and four and the quarter are the dimensions of the spinor and regular modules and the price of the block — exact, unavoidable, and not measurements.
- A volume in the module and a volume in spacetime are different objects with one algebraic ancestor, so a volume-preservation statement does not transfer between two realifications.

## Five-Sentence Summary

1. The left matrix in the coefficient basis has the product with each unit as its column, so its first column recovers the element, the assignment is injective and multiplicative, and the array is the multiplication table read aloud.
2. Ten properties hold simultaneously — integer signed-permutation entries, orthogonality, structure constants, transpose as quaternion conjugation, the real diagonal stitch $R=DL^{\mathsf T}D$ with $D=\operatorname{diag}(1,-1,-1,-1)$, the group $Q_8$, cyclic symmetry, the real slice, determinant one and trace $4\delta_{\imath t}$ — and all belong to the frame.
3. The invariants are $4Q_t$, $N^{2}$, the squared characteristic polynomial and a spectrum of two modes counted twice, with even rank.
4. The four norms are four quarter-traces, the determinant is one function read as interval, causal type or mixedness on three slices, and the six subspaces are four entrywise conditions with the vector condition collapsing to one inside the image.
5. No other basis keeps the sparsity — the signed-permutation frames are the $96$ ($48$, or $384$) relabellings — so the display chooses no spatial direction and shows time only by a sign.

## One-Sentence Version

Display the algebra in its own four units: the array is then the multiplication table with integer entries, it holds ten properties at once, and its frame is legible rather than declared.

## What This Simplification Omits

- The operator-behind-the-array section, the Peirce and Pauli-pair companion material, the migration dictionary and the four traps of moving from the Pauli framework, the Summary of Notation and the Further Reading.
- The detailed argument of §*Why the Pauli and the Gamma Displays Are Refused* beyond its stated ground and its covariance test.

Kept: the array definition and formula, the injectivity and image, the right family; the ten properties as a table with the root pair (b) and (d); the stitch with $D$'s three readings and both adjoint identities plus the general-frame contrast; the invariants with $4Q_t$, $N^{2}$, $\chi(\eta)$, the spectrum and the even rank; the four-norm table with its quarter-traces and the transpose-identity warning; the three determinant readings; the six-subspace table with dimensions, the single vector condition and the non-uniform closure; the uniqueness count with all three numbers; the no-direction and time-as-sign reading; the covariance test; and all five limits.

*The frame is a double cover: a rotation by $2\pi$ is $U(2\pi)=-e_t$, which acts as $-1$ in the left slot and $+1$ in the right slot.*

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
