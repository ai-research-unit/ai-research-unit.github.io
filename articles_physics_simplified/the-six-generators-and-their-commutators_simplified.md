# __The Six Generators and Their Commutators (simplified)__

----> <a href="../articles_physics/the-six-generators-and-their-commutators.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Lorentz algebra has six generators and fifteen independent brackets, and the table they obey is a statement about the algebra and not about a representation — every faithful representation reproduces it, and the differences between displays are differences of basis, dimension and real form, never of bracket.

## The Load-Bearing Ideas

### 1. The six generators, and the two kinds

$$
J_{\imath}=\tfrac12\vec e_{\imath}\ (\text{anti-Hermitian},\ J_{\imath}^{*}=-J_{\imath}),\qquad K_{\imath}=\tfrac12i\vec e_{\imath}\ (\text{Hermitian},\ K_{\imath}^{*}=K_{\imath}),
$$

with $\imath=x,y,z$. Each exponentiates to its transformation: $\exp(\theta_{\mathrm{axr}}J_{\vec u})=\cos\tfrac{\theta_{\mathrm{axr}}}{2}+\sin\tfrac{\theta_{\mathrm{axr}}}{2}\vec u$, a rotation; $\exp(\theta_{\mathrm{rpd}}K_{\vec u})=\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}+\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}\vec u$ with $\tanh\theta_{\mathrm{rpd}}=v/c$, a boost. The factor $\tfrac12$ in the generator is the half-angle of the rotor, seen infinitesimally. The two kinds differ as types: $J$ lies in $\mathbb{B}_\Phi$ and gives a compact, periodic exponential, $K$ in $\mathbb{B}_\Psi$ and gives a non-compact, monotone one; twice the scalar part of the square is $-\tfrac12$ for $J$ and $+\tfrac12$ for $K$.

### 2. The brackets

For cyclic $(i,j,k)=(x,y,z)$: $[J_i,J_j]=J_{\imath}$, $[J_i,K_j]=K_{\imath}$, $[K_i,K_j]=-J_{\imath}$. Written out (antisymmetry understood):

| | $J_x$ | $J_y$ | $J_z$ | $K_x$ | $K_y$ | $K_z$ |
|---|---|---|---|---|---|---|
| $J_x$ | $0$ | $J_z$ | $-J_y$ | $0$ | $K_z$ | $-K_y$ |
| $J_y$ | $-J_z$ | $0$ | $J_x$ | $-K_z$ | $0$ | $K_x$ |
| $J_z$ | $J_y$ | $-J_x$ | $0$ | $K_y$ | $-K_x$ | $0$ |
| $K_x$ | $0$ | $-K_z$ | $K_y$ | $0$ | $-J_z$ | $J_y$ |
| $K_y$ | $K_z$ | $0$ | $-K_x$ | $J_z$ | $0$ | $-J_x$ |
| $K_z$ | $-K_y$ | $K_x$ | $0$ | $-J_y$ | $J_x$ | $0$ |

Three blocks, each a statement of its own: $[\mathfrak k,\mathfrak k]\subset\mathfrak k$ — the rotations close, forming the compact $SU(2)$; $[\mathfrak k,\mathfrak p]\subset\mathfrak p$ — the boost directions transform as a vector under the rotations, which is why the boost manifold is a symmetric space; $[\mathfrak p,\mathfrak p]\subset\mathfrak k$ — the boosts do not close, and their bracket is a rotation, with the minus sign that is the Lorentzian sign pattern.

### 3. The structure constants, and the check that is not a proof

With $[T_a,T_b]=f_{abc}T_c$ over $J_x,J_y,J_z,K_x,K_y,K_z$: $f_{ijk}=\epsilon_{\imath\jmath\ell}$, $f_{i,j+3,k+3}=\epsilon_{\imath\jmath\ell}$, $f_{i+3,j+3,k}=-\epsilon_{\imath\jmath\ell}$ — antisymmetric, and satisfying Jacobi because it is a commutator table in an associative algebra: there is nothing to prove. The table is checked by direct multiplication on all thirty-six ordered pairs, and the check is structural — the generators are the traceless part of an associative algebra, so the table holds by construction; what a numerical check can catch is a mis-transcription, a wrong sign in one entry, and it is done that way, on the $2\times2$ images, in exact arithmetic on the integer entries.

### 4. Why this is the Lorentz table and not another

The first block is $\mathfrak{su}(2)$ (three generators with $[J_i,J_j]=\epsilon_{\imath\jmath\ell}J_{\imath}$, up to the factor of $i$ the anti-Hermitian convention absorbs), and no other three-dimensional algebra has that table. The second and third blocks say the boosts are a three-dimensional vector space on which the rotations act by the vector representation and that two boosts bracket to a rotation; those two statements with the sign of the third block are the definition of $\mathfrak{so}(1,3)$. The alternative that fails: had the third block read $[K_i,K_j]=+J_{\imath}$, the table would be that of $\mathfrak{so}(4)$, the Euclidean rotation algebra of four dimensions — both are tables of real forms of the same complex algebra, and the sign decides which, so a reader who "fixes" the sign to remove the minus gets a compact group, a positive-definite metric and no light cone. The identification is confirmed independently by the invariant form: inertia $(3,3)$ for this table and $(6,0)$ for the plus-sign version, distinguishable by a computation that does not use the identification at all.

### 5. The invariant form and the Casimir

The Killing form, computed in the eight-dimensional adjoint representation from the structure constants,

$$
B(J_i,J_j)=-4\delta_{ij},\qquad B(J_i,K_j)=0,\qquad B(K_i,K_j)=+4\delta_{ij},
$$

is proportional to the trace form with ratio $8$ — two forms on a simple algebra are proportional, and the factor is the ratio of normalisations. Its matrix in this basis has determinant $(-4)^{3}(+4)^{3}=-4096$ and eigenvalues $\pm4$, three of each, so it is non-degenerate with inertia $(3,3)$. That inertia is the inertia of $\mathfrak{so}(1,3)$ and of no other form in this family; the three negative directions are the rotations and the three positive ones the boosts, and the split is not a choice — it is the Cartan decomposition, computed from the form. The physical statement: the group's invariant form has a Lorentzian sign pattern because the algebra is the Lorentz algebra; the three compact directions are the ones that close and the three non-compact ones the ones that do not.

The quadratic Casimir is $C=\tfrac12(\vec K^{2}-\vec J^{2})$, sums of products in the universal enveloping algebra. The sign is a convention and not a result: in the physicist's Hermitian convention with $\mathcal J_{\imath}=iJ_{\imath}$ and $\mathcal K_{\imath}=iK_{\imath}$, $\mathcal J^{2}-\mathcal K^{2}=\vec K^{2}-\vec J^{2}$, so $C=\tfrac12(\mathcal J^{2}-\mathcal K^{2})$ there and $\tfrac12(\vec K^{2}-\vec J^{2})$ here — a formula copied from a book using the other convention is off by an overall sign. On the $2\times2$ image $J_{\imath}^{2}=-\tfrac14I_2$ so $\vec J^{2}=-\tfrac34I_2$, and $K_{\imath}^{2}=+\tfrac14I_2$ so $\vec K^{2}=+\tfrac34I_2$, hence

$$
C=\tfrac12\bigl(\tfrac34+\tfrac34\bigr)I_2=\tfrac34I_2,
$$

and $\tfrac34=m(m+1)$ at $m=\tfrac12$, the statement that the defining representation is the $(\tfrac12,0)$ carrier. A Casimir is constant on each irreducible representation, so it labels the representation and is not a property of the element.

### 6. Why the same table appears in every display

The $2\times2$ image, the congruence action on the four-real-dimensional $\mathbb{B}_\Phi$ (whose derived representation is four-vectors), and the adjoint action on the eight-dimensional $\mathbb{B}$ (not irreducible — the six-dimensional adjoint plus two trivial central directions) all carry the table. The reason is one sentence: every faithful representation of a Lie algebra is a homomorphism of Lie algebras, and a homomorphism preserves brackets — so the only things that can differ between displays are the size of the matrices, the field, the basis and the real form. A reader who meets the table in the four-vector display, again in the two-triple display, and again in the Casimir computation is meeting one object three times; the differences between the articles are the differences between what each display is *for*.

## What the Article Does Not Claim

- It does not claim the numerical check proves the table; the table holds by construction, and the check catches only mis-transcription.
- It does not claim the minus sign is removable: the plus sign gives a different real form, $\mathfrak{so}(4)$, a compact group and no light cone.
- The overall sign of the Casimir is a convention and not a result, and the article fixes only the normalisation, not the second invariant.
- It does not claim the eight-dimensional adjoint display is irreducible.

## Five-Sentence Summary

1. Six generators — three anti-Hermitian rotations $J_{\imath}=\tfrac12\vec e_{\imath}$ and three Hermitian boosts $K_{\imath}=\tfrac12i\vec e_{\imath}$ — exponentiate to rotations and boosts, the $\tfrac12$ being the rotor's half-angle seen infinitesimally.
2. The fifteen brackets close the rotations as $SU(2)$, carry the boosts as a vector under them, and give a rotation with a minus sign from two boosts.
3. The structure constants are the Levi-Civita symbol in three blocks, antisymmetric and satisfying Jacobi automatically because they come from an associative algebra, and the table is checked on all thirty-six pairs for mis-transcription only.
4. The minus sign in the third block is what makes the table $\mathfrak{so}(1,3)$ rather than $\mathfrak{so}(4)$, and the Killing form confirms it independently with eigenvalues $\pm4$, determinant $-4096$ and inertia $(3,3)$.
5. The Casimir $\tfrac12(\vec K^{2}-\vec J^{2})$ takes the value $\tfrac34$ on the defining representation, which is $m(m+1)$ at $m=\tfrac12$, and the same table reappears in every faithful representation because a homomorphism preserves brackets.

## One-Sentence Version

Six generators, fifteen brackets, one table: the rotations close, the boosts do not, and the minus sign that separates $\mathfrak{so}(1,3)$ from $\mathfrak{so}(4)$ is the whole Lorentzian content, carried unchanged into every faithful display.

## What This Simplification Omits

- The derivation of each bracket by multiplication, the computation of the trace form, the detailed verification procedure, the uses of the Casimir in later articles, and the Summary of Notation and Further Reading.

Kept: both generator families with their Hermiticity, sectors, exponentials and square scalars; the three cyclic rules; the full six-by-six table; the three block statements with the symmetric-space and sign remarks; all three sets of structure constants with antisymmetry and the Jacobi remark; the thirty-six-pair check and its structural status; the $\mathfrak{su}(2)$ identification; the $\mathfrak{so}(4)$ alternative and its consequence; the inertia cross-check; the Killing values, the ratio $8$, the determinant $-4096$, the eigenvalues, the inertia and the Cartan reading; the Casimir with both conventions and the sign warning; the computation with both $\tfrac14$ values, the value $\tfrac34$ and the $m(m+1)$ reading; the labelling statement; the three displays with their dimensions and the homomorphism argument; the one-object-three-times corollary.
