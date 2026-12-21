# __The Two Commuting Complex Triples (simplified)__

----> <a href="../articles_physics/the-two-commuting-complex-triples.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the complexification, the change of basis $\vec J_{\pm}=\tfrac12(\vec J\pm i\vec K)$ turns the six-generator Lorentz table into two three-generator rotation tables with every cross bracket zero, so the complexified algebra is a direct sum of two copies of $\mathfrak{sl}(2,\mathbb{C})$ — and the triples are the two halves of the complexification, not the real $\mathfrak{su}(2)$ inside the Lorentz algebra, which is why they say nothing about unitarity.

## The Load-Bearing Ideas

### 1. The $i$ in the definition is the scalar of the complexification

$\vec J_{+}=\tfrac12(\vec J+i\vec K)$ and $\vec J_{-}=\tfrac12(\vec J-i\vec K)$, component by component $J_{\pm k}=\tfrac12(J_{\imath}\pm iK_{\imath})$. That $i$ is the scalar of the complexification, not the central element of the algebra, and the difference is not pedantic: with the central element the combination vanishes identically, since $iK_{\imath}=i\cdot\tfrac12i\vec e_{\imath}=-\tfrac12\vec e_{\imath}=-J_{\imath}$ and therefore $J_{\imath}+iK_{\imath}=0$. That identity is correct, and it is why the two triples have no meaning inside the real algebra, and none inside the algebra read with its own complex structure either. The complexification is the space of formal combinations $\mathfrak{so}(1,3)_{\mathbb{C}}=\mathbb{C}\otimes_{\mathbb{R}}\mathfrak{so}(1,3)$, in which the scalar multiplies a real basis without being an element of the algebra; the natural map into the algebra is not injective — $i\otimes\vec e_x-1\otimes i\vec e_x$ is nonzero there and maps to $i\vec e_x-i\vec e_x=0$ — so $\mathbb{B}$ is a quotient of the complexification and the complexification is not a subalgebra of $\mathbb{B}$.

### 2. Each triple closes, and the two triples do not talk

$$
[J_{+i},J_{+j}]=\tfrac14\bigl(2\epsilon_{\imath\jmath\ell}J_{\imath}+2i\epsilon_{\imath\jmath\ell}K_{\imath}\bigr)=\epsilon_{\imath\jmath\ell}J_{+k},
$$

and the same with $i\to-i$ gives $[J_{-i},J_{-j}]=\epsilon_{\imath\jmath\ell}J_{-k}$; the factor $\tfrac12$ is exactly what makes the constant $\epsilon$ rather than $2\epsilon$. The cross brackets vanish: the terms cancel in pairs,

$$
[J_{+i},J_{-j}]=\tfrac14\bigl(\epsilon J_{\imath}-i\epsilon K_{\imath}+i\epsilon K_{\imath}-\epsilon J_{\imath}\bigr)=0 .
$$

This is the whole content of the change of basis: a table with three non-trivial blocks becomes two three-generator tables and a block of zeros. Verified on the four-vector representation: closure on all six ordered pairs of each triple with structure constants $\epsilon_{\imath\jmath\ell}$, and all nine cross brackets vanish to machine precision, using the complex $4\times4$ matrices of the congruence representation.

### 3. The triples are the self-dual and anti-self-dual bivectors

A Lorentz generator is a bivector $M_{\imath\jmath}=-M_{\jmath\imath}$ with six components, with $M_{0i}\leftrightarrow K_i$ and $M_{ij}\leftrightarrow\epsilon_{\imath\jmath\ell}J_{\imath}$ — a boost is a timelike-spacelike bivector and a rotation a spacelike-spacelike one. On bivectors the Hodge star satisfies $\star^{2}=-1$ on real bivectors, the sign of the square being the Lorentzian sign pattern's: in the Euclidean case the star squares to $+1$ and there is no splitting, which is why the self-dual decomposition is a Lorentzian phenomenon. With $\star J_{\imath}=-K_{\imath}$ and $\star K_{\imath}=J_{\imath}$,

$$
\star(J_{\imath}+iK_{\imath})=-K_{\imath}+iJ_{\imath}=i(J_{\imath}+iK_{\imath}),\qquad \star(J_{\imath}-iK_{\imath})=-i(J_{\imath}-iK_{\imath}),
$$

so $\vec J_{+}$ spans the self-dual bivectors and $\vec J_{-}$ the anti-self-dual ones — the two eigenspaces of the star, with $\mathsf{P}_{\pm}=\tfrac12(1\mp i\star)$ the complementary projectors and the $\tfrac12$ the normalisation that makes the projector formula come out with unit coefficient.

### 4. The adjoint splits as $(0,0)\oplus(0,0)\oplus(1,0)\oplus(0,1)$

The adjoint action is eight-dimensional over $\mathbb{R}$; its complexification splits as the two central directions plus the scalar-free part, and the latter splits into the two triples:

$$
\mathbb{B}\ \text{under }[-,-]\cong(0,0)\oplus(0,0)\oplus(1,0)\oplus(0,1),
$$

the two $(0,0)$ being $e_t$ and $ie_t$. That the traceless part is $(1,0)\oplus(0,1)$ and not $(\tfrac12,\tfrac12)$ is read from the Casimirs: the first takes the value $0$ on the two central directions and $\pm2$ on the traceless part, in the two summands with opposite signs of the second; the second takes $+2$ on the self-dual triple and $-2$ on the anti-self-dual one; and $2=j(j+1)$ at $j=1$, so each triple carries spin one under its own $\mathfrak{sl}(2,\mathbb{C})$. The signs are a convention of the generators; the magnitudes $2$ and the splitting are not conventional. A frequent error is to identify the adjoint with the four-vector $(\tfrac12,\tfrac12)$ because both have "four" or "six" in them: the adjoint is six-dimensional and scalar-free, the four-vector four-dimensional and the module $\mathbb{B}_\Phi$ under the congruence, and the numbers $1+1$ and $\tfrac12+\tfrac12$ are what tell them apart.

### 5. Why the real form decides unitarity

The trap: the complexified algebra has two summands, each $\mathfrak{sl}(2,\mathbb{C})$, and $\mathfrak{sl}(2,\mathbb{C})$ has a compact real form $\mathfrak{su}(2)$, so a reader may conclude that the Lorentz algebra is a sum of two copies of $\mathfrak{su}(2)$, hence compact, hence that its finite-dimensional representations are unitary. The conclusion is false and the reasoning is the trap. Two facts, each decisive: the two triples are not the compact real form — in $\mathfrak{su}(2)$ all three generators are anti-Hermitian with all directions equivalent, whereas here the three $J$ are anti-Hermitian and the three $K$ Hermitian, and $\vec J_{+}$ contains $i\vec K$, which has no Hermiticity property of its own, since a complex basis element cannot be tested for Hermiticity without a real form to test against; and the compact real form is a different real slice — $\mathfrak{so}(4)$ has $[K_i,K_j]=+J_{\imath}$ and is a sum of two $\mathfrak{su}(2)$'s, $\mathfrak{so}(1,3)$ has the minus sign and is not, and the sign of one block of the table is what separates them.

What unitarity needs: an inner product preserved by the representation, and that needs a real form on which the star is positive definite; on a non-compact real form no such form exists for a nontrivial finite-dimensional representation, since the boosts are Hermitian generators with real eigenvalues and a Hermitian operator with a nonzero real eigenvalue cannot be unitary in a finite-dimensional space. The rule for this block: the two triples are a computational device and not a statement of compactness — used to label representations, compute Casimirs and split bivectors, never to conclude that a representation is unitary, and any sentence of the form "the Lorentz group is $SU(2)\times SU(2)$" is wrong in this block.

## What the Article Does Not Claim

- The two triples are not the real $\mathfrak{su}(2)$ inside the Lorentz algebra, and do not make the group compact or its finite-dimensional representations unitary.
- The complexification is not a subalgebra of $\mathbb{B}$; $\mathbb{B}$ is a quotient of it, and $J_{\imath}+iK_{\imath}=0$ when the $i$ is the central element.
- The signs of the two Casimirs are conventional; only their magnitudes and the splitting are not.
- The adjoint is not the four-vector representation.

## Five-Sentence Summary

1. The change of basis $\vec J_{\pm}=\tfrac12(\vec J\pm i\vec K)$ lives in the complexification, where the $i$ is the coefficient field's scalar and not the central element that would make $J+iK$ vanish.
2. Each triple closes with structure constants $\epsilon_{\imath\jmath\ell}$ and every one of the nine cross brackets vanishes, so the complexified algebra is a direct sum of two copies of $\mathfrak{sl}(2,\mathbb{C})$.
3. Geometrically the two triples are the self-dual and anti-self-dual bivectors, the $\pm i$ eigenspaces of a Hodge star that squares to $-1$ only in the Lorentzian sign pattern.
4. The eight-dimensional adjoint is the two central directions plus $(1,0)\oplus(0,1)$, with Casimir values $0$ and $\pm2$, $\pm2$, i.e. spin one in each summand — not the $(\tfrac12,\tfrac12)$ four-vector.
5. Because the triples are complex and the real form is non-compact, they give no positive-definite invariant inner product, and a finite-dimensional unitary representation cannot follow from them.

## One-Sentence Version

Two commuting complex triples turn the Lorentz algebra into $\mathfrak{sl}(2,\mathbb{C})\oplus\mathfrak{sl}(2,\mathbb{C})$ and its bivectors into self-dual and anti-self-dual halves, but they are a labelling device for a non-compact real form and never a proof of compactness or unitarity.

## What This Simplification Omits

- The full derivation of the cross brackets, the projector algebra, the discussion of what direct sum means for representations, the field-strength comparison, and the Summary of Notation and Further Reading.

Kept: both definitions; the central-element identity with its consequence; the non-injective map and the quotient statement; the closure computation with the factor $\tfrac12$ remark; the vanishing cross bracket with the block-structure reading; the verification on six pairs and nine brackets to machine precision; the bivector dictionary; $\star^{2}=-1$ with the Euclidean contrast; the star action on $J$ and $K$, both eigenvalue equations, the projectors and the normalisation; the adjoint decomposition with both Casimir values, the $j=1$ reading, the convention caveat and the four-vector contrast; the unitarity trap, both refutations, the Hermiticity argument, the non-compact obstruction and the rule for the block.
