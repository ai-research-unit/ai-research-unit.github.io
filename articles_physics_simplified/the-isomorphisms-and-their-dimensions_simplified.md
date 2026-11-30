# __The Isomorphisms and Their Dimensions (simplified)__

----> <a href="../articles_physics/the-isomorphisms-and-their-dimensions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra is a complex algebra isomorphic to $M_2(\mathbb{C})$; its scalar-free part under the commutator is the six-dimensional real Lorentz algebra, the whole algebra under the commutator is the eight-dimensional $\mathfrak{gl}(2,\mathbb{C})$ and *not* a Lorentz algebra, and the complexified Lorentz algebra splits into two copies of the three-dimensional complex traceless algebra — four different objects with four different dimensions, and every error in this neighbourhood comes from running them into a single chain.

## The Load-Bearing Ideas

### 1. One vector space, three structures, one adjective that must be supplied

$\mathbb{B}$ has basis $e_t,\vec e_x,\vec e_y,\vec e_z$ with the quaternion multiplication and the central scalar $i$, so $\dim_{\mathbb{C}}\mathbb{B}=4$ and $\dim_{\mathbb{R}}\mathbb{B}=8$ — both correct, describing the same set, with real basis $e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z$. On that one space: the associative algebra is $\mathbb{B}$ itself under the biquaternion product; the Lie algebra $\mathfrak{gl}(2,\mathbb{C})$ is all of $\mathbb{B}$ under $[\tilde Q,\tilde P]=\tilde Q\tilde P-\tilde P\tilde Q$; and the Lorentz algebra $\mathfrak{so}(1,3)$ is that same commutator restricted to the scalar-free part. The word *algebra* in this block therefore always needs its adjective: the associative algebra is where the rotors live, the two Lie algebras are where the generators live, and only the second of them is the Lorentz algebra.

### 2. The associative isomorphism, and the determinant that is the norm

$\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ as associative algebras over $\mathbb{C}$, the map written $\mathsf M_2$:

$$
\mathsf M_2(\tilde Q)=\begin{pmatrix}Q_t-iQ_z & -iQ_x-Q_y\\ -iQ_x+Q_y & Q_t+iQ_z\end{pmatrix},
$$

with $\mathsf M_2(e_t)=I_2$ and the three vector images $-i$ times the Pauli matrices. The assignment is forced: $\vec e_{\imath}^{2}=-e_t$ forces the factor, since a real symmetric matrix squares to $+I_2$ and only an imaginary one to $-I_2$; $\vec e_x\vec e_y=\vec e_z$ fixes the relative sign; and the trace must vanish on vectors, so a Hermitian image would put a real number where the algebra has $i$. A reviewer must not make the three images real — that destroys the sector dictionary — and must not negate all three, which destroys the multiplication.

It is an isomorphism of associative algebras and it carries the star as the conjugate transpose, $\mathsf M_2(\tilde Q^{*})=\mathsf M_2(\tilde Q)^{\dagger}$; conjugating the entries on their own is a different operation and no involution of the algebra. It is also not an isometry of the quadratic forms: on the algebra side the form is $N$, on the matrix side the determinant, and

$$
\det\mathsf M_2(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=N(\tilde Q),
$$

checked on a hundred random elements to better than $10^{-14}$, which is why the numerical practice of the block runs through matrices: the form, the invertibility criterion, the group of invertibles and the unit-norm group are all read from one determinant. The form $N$ is complex: on $e_t+i\vec e_x$ it takes the value $1+i^{2}=0$, and on $e_t+\vec e_x$ it takes $2$ while the Minkowski interval of the corresponding four-vector is $1-1=0$ — the two forms are different functions.

### 3. The traceless part under the commutator is the Lorentz algebra

Since $\operatorname{Tr}\mathsf M_2(\tilde Q)=2Q_t$, the traceless part is the set of pure biquaternions, spanned over $\mathbb{C}$ by $\vec e_x,\vec e_y,\vec e_z$: $\dim_{\mathbb{C}}=3$, $\dim_{\mathbb{R}}=6$ — and six is the number of Lorentz generators, three rotations and three boosts. It is closed under the commutator because the trace of a commutator vanishes in any associative algebra, and with $J_{\imath}=\tfrac12\vec e_{\imath}$, $K_{\imath}=\tfrac12i\vec e_{\imath}$,

$$
[J_i,J_j]=\epsilon_{\imath\jmath\ell}J_{\imath},\qquad [J_i,K_j]=\epsilon_{\imath\jmath\ell}K_{\imath},\qquad [K_i,K_j]=-\epsilon_{\imath\jmath\ell}J_{\imath}.
$$

That table is the Lorentz algebra. Two warrants: the dimension and the bracket — the three $J$ close as a rotation algebra and the three $K$ transform as a vector under it; and the invariant form — the Killing form has eigenvalues $\pm4$ in that basis and determinant $-4096$, hence is non-degenerate with inertia $(3,3)$, which is the inertia of $\mathfrak{so}(1,3)$ and of nothing else in this neighbourhood: $\mathfrak{so}(4)$ has $(6,0)$ and $\mathfrak{so}(2,2)$ has $(4,2)$. The misreading to avoid: the table has $[K_i,K_j]=-\epsilon_{\imath\jmath\ell}J_{\imath}$ and not $+\epsilon$; a plus sign gives $\mathfrak{so}(4)$, the Euclidean algebra, the algebra of a different real form of the same complex algebra. The generators' Hermiticity is a convention of the generator and not a statement about the group: with $\vec e_{\imath}^{*}=-\vec e_{\imath}$ and $i^{*}=-i$, the rotations are anti-Hermitian, $J_{\imath}^{*}=-J_{\imath}$, and the boosts Hermitian, $K_{\imath}^{*}=K_{\imath}$ — which is why the structure constants are real and no explicit $i$ appears in the table.

### 4. The whole algebra under the bracket is larger, and is not a Lorentz algebra

$\mathbb{B}$ under $[-,-]$ is $\mathfrak{gl}(2,\mathbb{C})$ as a real Lie algebra, of $\dim_{\mathbb{R}}=8$. The scalar part is central, $[e_t,\tilde X]=[ie_t,\tilde X]=0$, so $\mathfrak{gl}(2,\mathbb{C})=\mathfrak{sl}(2,\mathbb{C})\oplus\mathbb{C}e_t$ with the second summand of real dimension two, spanned by $e_t$ and $ie_t$, and abelian. It is not a Lorentz algebra for three reasons, each sufficient: dimension (eight against six, and an isomorphism preserves dimension); centre (two-dimensional and nontrivial, whereas the Lorentz algebra is semisimple with zero centre); and the invariant form (the Killing form is degenerate with the two central directions in its radical). This matters because the adjoint action of the group on the algebra is an eight-dimensional representation, and a computation that reads it as a Lorentz representation of dimension eight gets the wrong decomposition: the correct reading is the six-dimensional adjoint plus two trivial directions. The two central directions are the scale and the phase, $r$ and $e^{i\theta_{\mathrm{pha}}}$ — neither a Lorentz transformation, and the two factors that must be divided out before a biquaternion is a frame change.

### 5. The complexification, and the subscript that decides the statement

$$
\mathfrak{so}(1,3)_{\mathbb{C}}\cong\mathfrak{sl}(2,\mathbb{C})\oplus\mathfrak{sl}(2,\mathbb{C})
$$

as complex Lie algebras, of complex dimension six and real dimension twelve.

| symbol | as written | complex dimension | real dimension |
|---|---|---|---|
| $\mathfrak{sl}(2,\mathbb{C})_{\mathbb{R}}$ | the traceless part as a real Lie algebra | — | $6$ |
| $\mathfrak{sl}(2,\mathbb{C})$ | the traceless part as a complex Lie algebra | $3$ | $6$ |
| $\mathfrak{so}(1,3)_{\mathbb{C}}$ | the complexification of the real Lorentz algebra | $6$ | $12$ |

The subscript decides which statement is meant, and a sentence that drops the subscript is a sentence that cannot be checked. Why the complexification doubles: the traceless part is already a complex vector space, and complexifying a complex Lie algebra regarded as real gives two copies, one for $+i$ and one for $-i$ — the self-dual and anti-self-dual bivectors, written by the triples $\vec J_{\pm}=\tfrac12(\vec J\pm i\vec K)$, each closing as a complex rotation algebra while commuting with the other. This is why the representation theory lives here: an irreducible finite-dimensional representation of the complexified algebra is a tensor product of one representation of each summand, each labelled by a half-integer, so the label is the pair $(m,n)$ and that pair is the whole classification — with the first summand's fundamental representation $(\tfrac12,0)$ and the second's $(0,\tfrac12)$, the two Weyl spinors, and $(m,n)$ is not a pair of spins of one object but one label for each of the two independent complex algebras.

### 6. No physical prediction depends on the Pauli convention

A physical prediction is a number computed from a frame transformation and a physical object, and three transformations of the bookkeeping leave every such number unchanged: relabelling the three axes, which permutes the images and the Pauli matrices together and is seen by no scalar invariant; an overall unitary change of the module, conjugating every image by one fixed $S$, giving another isomorphism with the same determinant, trace and bracket, so only the entries change and no entry is physical; and the sign of $i$ — which sends the algebra to its opposite, replaces the image by its transpose and reverses the sign of every commutator, so this one is not free: the corpus fixes the sign of $i$ once and every article inherits it. The convention is a choice of coordinates on a space of representations, physical predictions are invariant under the choices that remain, and what is not invariant is the bracket table.

## What the Article Does Not Claim

- It does not claim the four statements are four ways of saying one thing: they are four different objects with four different dimensions, and the article's purpose is to keep them apart.
- The isomorphism is not an isometry of the two quadratic forms, and neither form is the Minkowski interval.
- The Hermiticity of $J$ and $K$ is a convention of the generator, not a statement about the group, and a Casimir written with these generators may differ in sign from one written with the physicist's $i\vec J$ and $i\vec K$.
- The complex traceless algebra's label $(m,n)$ is not a pair of spins of one object.
- The bracket table is derived elsewhere; here it is needed only to identify the object.

## Five-Sentence Summary

1. One real vector space of dimension eight, four over $\mathbb{C}$, carries three structures — an associative algebra, the eight-dimensional $\mathfrak{gl}(2,\mathbb{C})$ under the commutator, and the six-dimensional Lorentz algebra on its traceless part — so the word *algebra* always needs its adjective.
2. The associative isomorphism to $M_2(\mathbb{C})$ is forced up to the sign of $i$, carries the star as the conjugate transpose, and makes the determinant equal to the norm, verified to better than $10^{-14}$, though that norm is a complex form and not the Minkowski interval.
3. The traceless part, being the pure biquaternions, is closed under the commutator with the bracket table of $\mathfrak{so}(1,3)$, identified by its dimension and by a Killing form of inertia $(3,3)$ and determinant $-4096$, which rules out the sign error that would give $\mathfrak{so}(4)$.
4. The whole algebra under the commutator is $\mathfrak{gl}(2,\mathbb{C})$, larger by an abelian centre of real dimension two — the scale and the phase — and degenerate in its Killing form, hence not a Lorentz algebra.
5. Complexifying the Lorentz algebra doubles it into two copies of the complex traceless algebra of complex dimension three, which is where the $(m,n)$ classification and the two chiralities come from, while the Pauli convention affects no physical prediction except through the fixed sign of $i$.

## One-Sentence Version

The biquaternion algebra is $M_2(\mathbb{C})$ associatively, $\mathfrak{gl}(2,\mathbb{C})$ under the commutator, $\mathfrak{so}(1,3)$ on its traceless part, and two copies of $\mathfrak{sl}(2,\mathbb{C})$ after complexification — four objects and four dimensions that must never be chained together.

## What This Simplification Omits

- The verification of the multiplication table, the proofs of closure and of the Killing-form computation, the placement of the three real forms side by side, the Casimir dictionary, and the Summary of Notation and Further Reading.

Kept: both dimensions of $\mathbb{B}$ with both bases; the three structures and the adjective requirement; the isomorphism with the full matrix; the three reasons the assignment is forced and the two corrections forbidden; the star statement and the entry-wise conjugation warning; the determinant identity with its residual; the two numerical values of $N$ against the interval; the traceless subspace with both dimensions and $\operatorname{Tr}\mathsf M_2(\tilde Q)=2Q_t$; the six generators and all three brackets; both warrants including the eigenvalues $\pm4$, determinant $-4096$ and the comparison with $\mathfrak{so}(4)$ and $\mathfrak{so}(2,2)$; the sign warning; the Hermiticity convention with the consequences; the $\mathfrak{gl}$ statement, the central decomposition, all three reasons it is not Lorentz, the eight-dimensional representation warning, and the scale/phase reading; the complexification with the symbol table, the doubling argument, the $\vec J_\pm$ triples, the $(m,n)$ label and the chirality reading; the three bookkeeping freedoms with the non-freedom of the sign of $i$.
