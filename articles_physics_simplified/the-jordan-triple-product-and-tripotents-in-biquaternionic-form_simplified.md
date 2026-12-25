# __The Jordan Triple Product and Tripotents in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-jordan-triple-product-and-tripotents-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The informational sector $\mathbb B_\Psi = H_2(\mathbb C)$ carries the third product $\{x,y,z\} = \tfrac12(xyz + zyx)$, which is the same data as the Jordan product: $\{x,1,y\} = x\circ y$ and $\{x,y,z\} = (x\circ y)\circ z + (y\circ z)\circ x - (x\circ z)\circ y$. Its "roots of $+1$" are the tripotents, $e$ with $\{e,e,e\} = e^3 = e$, which are $0$, $\pm I$, the rank-one projections $\pm P$ and the signed differences $2P - I$: the Bloch sphere a third time. The Peirce decomposition $\{e,e,x\} = k x$ at a rank-one tripotent is $4 = 1 + 2 + 1$; at a signed tripotent it is trivial, since the triple product cannot see the sign.

## The Load-Bearing Ideas

### 1. The triple product is the Jordan product read three ways

$$
\{x,y,z\} = \tfrac12(xyz + zyx),\qquad \{x,y,z\} = \{z,y,x\},\qquad \{x,1,y\} = x\circ y .
$$
The triple product and the Jordan product are one trilinear form in two readings; the full linearisation of the cube is the fully symmetric part $\tfrac13(\{x,y,z\} + \{x,z,y\} + \{y,x,z\})$, not the triple product itself.

### 2. Tripotents

$e$ is a tripotent when $\{e,e,e\} = e$, equivalently $e^3 = e$, equivalently its two eigenvalues lie in $\{-1,0,+1\}$, equivalently $e = P - Q$ with $P$, $Q$ orthogonal projections. In $H_2(\mathbb C)$: $0$, $\pm I$, $\pm P$ and $2P - I$ with $P$ a rank-one projection. The rank-one projections form the Bloch sphere; the signed differences $2P - I$ form it again.

### 3. The Peirce decomposition at a tripotent

$\mathbb B_k(e) = \{x : \{e,e,x\} = k x\}$, $k\in\{1,\tfrac12,0\}$.

| $e$ | $\dim\mathbb B_1$ | $\dim\mathbb B_{1/2}$ | $\dim\mathbb B_0$ |
|---|---|---|---|
| $P$ or $-P$ | $1$ | $2$ | $1$ |
| $2P - I$ or $\pm I$ | $4$ | $0$ | $0$ |
| $0$ | $0$ | $0$ | $4$ |

At $P$ the splitting is the Jordan Peirce splitting $\mathbb RP \oplus \text{off-diagonal} \oplus \mathbb R(I-P)$. At $2P-I$ the operator $x\mapsto\{e,e,x\}$ is the identity: the triple product is even in the first two slots and does not see the sign.

## Five-Sentence Summary

1. The triple product $\{x,y,z\} = \tfrac12(xyz+zyx)$ is symmetric in $x$ and $z$ and equals the combination of Jordan products $(x\circ y)\circ z + (y\circ z)\circ x - (x\circ z)\circ y$.
2. The Jordan product is recovered from it by $\{x,1,y\} = x\circ y$, so the triple system and the algebra are the same data.
3. The tripotents are the roots of $+1$ with square $I$: $0$, $\pm I$, $\pm P$ and $2P - I$, the Bloch sphere reappearing as the projection and as the signed tripotent.
4. The Peirce spaces at a rank-one tripotent have dimensions $1$, $2$, $1$ and coincide with the Jordan Peirce spaces; at a signed tripotent the decomposition is trivial.
5. The Peirce data record the support of a tripotent, not its sign, and the graded odd extension is developed in *Jordan Superalgebras*.

## One-Sentence Version

The triple product of the informational sector is the Jordan product read three ways, its tripotents are the Bloch sphere in its three appearances, and the Peirce decomposition at a tripotent sees its support and not its sign.

## What This Simplification Omits

- The full table of identities (the linearised cube, $\{x,y,x\} = 2x\circ(y\circ x) - x^2\circ y$) with their proofs; the block computation of the Peirce ranks; the statement on the product of Peirce spaces ($\mathbb B_i\circ\mathbb B_j\subseteq\mathbb B_{i+j}$, truncated at $1$); the graded form $\{x,y,z\}^* = \{z^*,y^*,x^*\}$; the physics reading in full (the triple product as the two-slot composition, the tripotent as a two-outcome observable with sign); the Summary of Notation and Further Reading.

Kept: the definition of the triple product; the identity with the Jordan product, both ways; the tripotent criterion in its four forms; the tripotent set; the Peirce table at the three kinds of tripotent; the support-versus-sign statement; and the pointer to the graded extension in *Jordan Superalgebras*.

*The residual names printed above — the off-diagonal block, the signed tripotent — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
