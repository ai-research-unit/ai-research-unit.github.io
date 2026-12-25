
# __The Adjoint Representation and the Involution__

## Introduction

The **adjoint representation** of a Lie algebra $\mathfrak{g}$ is the map

$$
\operatorname{ad}:\mathfrak{g}\longrightarrow\mathfrak{gl}(\mathfrak{g}),\qquad \operatorname{ad}_x(y)=[x,y],
$$

and an involution $\mathrm{J}$ of $\mathfrak{g}$ acts on both sides of it: on $\mathfrak{g}$ by $\mathrm{J}$ itself and on the operators by conjugation, $\mathrm{J}(T)=\mathrm{J} T\mathrm{J}^{-1}$. The two actions are **compatible**, $\operatorname{ad}_{\mathrm{J} x}=\mathrm{J}\operatorname{ad}_x\mathrm{J}^{-1}$, so $\operatorname{ad}$ is a morphism of algebras-with-involution, and the adjoint representation carries the involution to the operator algebra. This article, the fourth of the `- * Operator Theory` group of the category, treats the adjoint representation under an involution: its equivariance, the induced decomposition of the endomorphism algebra along the eigenspaces of $\mathrm{J}$, the **self-duality** of the adjoint representation through the Killing form, the **orthogonal** and **symplectic** types that a self-dual representation takes according to the symmetry of its invariant form, and the **self-dual representations** as the objects fixed by the duality. The adjoint action as an operator is *The Adjoint Action of a Lie Algebra*; the extension $\mathrm{J}$ and the module theory are *Representations of Lie Algebras*; the symmetric pair and the Cartan involution are *The Cartan Involution and the Cartan Decomposition* and *Symmetric Pairs of a Lie Algebra*; the analysis of unitarity belongs to a later Part and is named only.

The base is a field $K$ of characteristic not two; $\mathfrak{g}$ is a finite-dimensional Lie algebra with Killing form $B$, $\mathrm{J}$ an involution, $\mathrm{J}$ the conjugation action on $\mathfrak{gl}(\mathfrak{g})$, and $B_\mathrm{J}(x,y)=-B(x,\mathrm{J} y)$ the twisted form. The article uses the bracket, the operator algebra and the form algebraically, and forms no length from $B$.

## The Equivariance of the Adjoint Representation

**Theorem.** Let $\mathrm{J}$ be an involution of $\mathfrak{g}$ and let $\mathrm{J}$ be the conjugation $T\mapsto\mathrm{J} T\mathrm{J}^{-1}$ on $\mathfrak{gl}(\mathfrak{g})$. Then

$$
\boxed{\;\operatorname{ad}_{\mathrm{J} x}=\mathrm{J}\operatorname{ad}_x\mathrm{J}^{-1}\;}
$$

for every $x\in\mathfrak{g}$; equivalently $\operatorname{ad}\circ\mathrm{J}=\mathrm{J}\circ\operatorname{ad}$, so the adjoint representation intertwines the involution of $\mathfrak{g}$ with the involution of the operator algebra.

**Proof.** For $y\in\mathfrak{g}$, $\mathrm{J}\operatorname{ad}_x\mathrm{J}^{-1}(y)=\mathrm{J}[x,\mathrm{J}^{-1}y]=[\mathrm{J} x,y]=\operatorname{ad}_{\mathrm{J} x}(y)$, because $\mathrm{J}$ is an algebra automorphism and $\mathrm{J}^{-1}=\mathrm{J}$. The second form is the same statement.

**Corollary.** $\mathrm{J}$ is an involution of $\mathfrak{gl}(\mathfrak{g})$ (the conjugation by an involution), and $\operatorname{ad}$ carries the $\pm1$-eigenspaces of $\mathrm{J}$ into the $\pm1$-eigenspaces of $\mathrm{J}$: $\operatorname{ad}(\mathfrak k)\subseteq\mathfrak{gl}(\mathfrak{g})^{+}$ and $\operatorname{ad}(\mathfrak p)\subseteq\mathfrak{gl}(\mathfrak{g})^{-}$, where $\mathfrak{g}=\mathfrak k\oplus\mathfrak p$ is the decomposition of $\mathrm{J}$.

**Proposition.** The image $\operatorname{ad}(\mathfrak{g})$ is $\mathrm{J}$-stable, and the kernel of $\operatorname{ad}$ is the centre $\mathfrak z(\mathfrak{g})$, which is $\mathrm{J}$-stable; hence the isomorphism $\mathfrak{g}/\mathfrak z(\mathfrak{g})\cong\operatorname{ad}(\mathfrak{g})$ is an isomorphism of algebras with involution.

**Proof.** Stability of the image follows from the equivariance, and stability of the centre because $\mathrm{J}$ is an automorphism; the isomorphism is the first isomorphism theorem, and it respects the involutions because $\operatorname{ad}\circ\mathrm{J}=\mathrm{J}\circ\operatorname{ad}$.

## The Induced Decomposition of the Operator Algebra

**Theorem.** The decomposition $\mathfrak{g}=\mathfrak k\oplus\mathfrak p$ induces a decomposition of the adjoint image,

$$
\boxed{\;\operatorname{ad}(\mathfrak{g})=\operatorname{ad}(\mathfrak k)\oplus\operatorname{ad}(\mathfrak p)\;},
$$

with $\operatorname{ad}(\mathfrak k)$ a Lie subalgebra of $\mathfrak{gl}(\mathfrak{g})$, $\operatorname{ad}(\mathfrak p)$ a module over it, and the brackets $[\operatorname{ad}(\mathfrak k),\operatorname{ad}(\mathfrak k)]\subseteq\operatorname{ad}(\mathfrak k)$, $[\operatorname{ad}(\mathfrak k),\operatorname{ad}(\mathfrak p)]\subseteq\operatorname{ad}(\mathfrak p)$, $[\operatorname{ad}(\mathfrak p),\operatorname{ad}(\mathfrak p)]\subseteq\operatorname{ad}(\mathfrak k)$; the involution $\mathrm{J}$ acts by $+1$ on the first summand and by $-1$ on the second.

**Proof.** The image is $\operatorname{ad}(\mathfrak{g})$, and $\operatorname{ad}$ is linear with $\mathrm{J}$-invariant kernel, so $\operatorname{ad}(\mathfrak{g})=\operatorname{ad}(\mathfrak k)+\operatorname{ad}(\mathfrak p)$ and the sum is direct because $\operatorname{ad}$ is injective on $\mathfrak k\cap\mathfrak p=0$ modulo the centre; the brackets are the images of the brackets of $\mathfrak k$ and $\mathfrak p$, and the eigenvalue statement is the equivariance.

**Corollary.** The pair $(\operatorname{ad}(\mathfrak{g}),\operatorname{ad}(\mathfrak k))$ is a symmetric pair, the image of $(\mathfrak{g},\mathfrak k)$ under $\operatorname{ad}$, and the $\mathrm{J}$-grading of the operator algebra restricts to the grading of the adjoint image.

**Proposition.** The fixed algebra of $\mathrm{J}$ on the whole of $\mathfrak{gl}(\mathfrak{g})$ is the centraliser of the decomposition, consisting of the operators preserving $\mathfrak k$ and $\mathfrak p$ separately, and the anti-fixed part consists of the operators exchanging them; the adjoint image lies in the even part when $\mathfrak{g}$ is a symmetric pair.

**Proof.** An operator $T$ commutes with $\mathrm{J}$ exactly when it preserves the two eigenspaces, and anticommutes exactly when it exchanges them; for $T=\operatorname{ad}_x$ with $x\in\mathfrak k$ the operator preserves $\mathfrak k$ and $\mathfrak p$ by the bracket relations, while for $x\in\mathfrak p$ it exchanges them.

## Self-Duality through the Killing Form

**Definition.** A representation $V$ of $\mathfrak{g}$ is **self-dual** when it carries a nondegenerate bilinear form $\digamma_{\mathrm{map}}$ invariant under the action, $\digamma_{\mathrm{map}}(x\cdot u,v)+\digamma_{\mathrm{map}}(u,x\cdot v)=0$; the form is then unique up to a scalar when $V$ is irreducible, and the representation is **orthogonal** when $\digamma_{\mathrm{map}}$ is symmetric and **symplectic** when $\digamma_{\mathrm{map}}$ is antisymmetric.

**Theorem.** The adjoint representation is self-dual, with the invariant form the Killing form:

$$
\boxed{\;B(\operatorname{ad}_x y,z)+B(y,\operatorname{ad}_x z)=0\;} .
$$

**Proof.** The invariance $B([x,y],z)+B(y,[x,z])=0$ is the associativity of the Killing form; it is exactly the displayed relation.

**Corollary.** The Killing form is symmetric, $B(y,z)=B(z,y)$, so the adjoint representation is of **orthogonal** type; the isomorphism $\mathfrak{g}\to\mathfrak{g}^{*}$, $x\mapsto \langle x,\cdot\rangle$, intertwines the adjoint action with the negative transpose action, $\operatorname{ad}_x^{*}=-\operatorname{ad}_x$ for the contragredient action on the dual, which is the self-duality expressed on the dual.

**Proposition.** When $\mathrm{J}$ is an involution, the twisted form $B_\mathrm{J}(x,y)=-B(x,\mathrm{J} y)$ is invariant under the $\mathrm{J}$-twisted action, $B_\mathrm{J}(\mathrm{J} x,\mathrm{J} y)=B_\mathrm{J}(x,y)$; it pairs the two eigenspaces $\mathfrak k,\mathfrak p$ with themselves and $\mathfrak k$ with $\mathfrak p$ according to the parity, and it is symmetric because $B$ and $\mathrm{J}$ commute with the symmetry.

**Proof.** The invariance of $B_\mathrm{J}$ is the invariance of $B$ composed with the automorphism $\mathrm{J}$; the parity of the pairing is read off the eigenvalues of $\mathrm{J}$ on the two arguments.

## The Two Types and the Self-Dual Representations

**Theorem.** Let $V$ be an irreducible self-dual representation with invariant form $\digamma_{\mathrm{map}}$. Then either $\digamma_{\mathrm{map}}$ is symmetric or $\digamma_{\mathrm{map}}$ is antisymmetric, and the two cases are exclusive; in the first case $V$ is orthogonal, in the second symplectic. The symmetric resp. antisymmetric form on $V\oplus V$ defined by $\digamma_{\mathrm{map}}$ pairs the two summands in the respective ways, and an irreducible representation that is not self-dual occurs in pairs $V,V^{*}$ with no invariant form on $V$.

**Proof.** The form $\digamma_{\mathrm{map}}$ is determined up to a scalar by irreducibility (Schur's lemma applied to the isomorphism $V\to V^{*}$); a scalar multiple of a symmetric form is symmetric and of an antisymmetric form antisymmetric, so the type is well defined; non-self-dual irreducible representations have $V\not\cong V^{*}$ and admit no invariant form.

**Corollary.** The adjoint representation is orthogonal, since its invariant form the Killing form is symmetric; the fundamental representation of $\mathrm{sl}(2,K)$ is symplectic, its invariant form being the determinant pairing $\det(u,v)$; the two types occur among the self-dual representations of a semisimple algebra, and the type of an irreducible is its **Frobenius–Schur type**, named and computed by the analysis of a later Part.

**Proposition (the involution on the self-dual representations).** An involution $\mathrm{J}$ of $\mathfrak{g}$ acts on the set of isomorphism classes of self-dual representations by twisting the action through $\mathrm{J}$, and it fixes the adjoint representation; a self-dual representation is **$\mathrm{J}$-self-dual** when the twist is isomorphic to the original, equivalently when the invariant form can be chosen $\mathrm{J}$-invariant.

**Proof.** The twist $V^\mathrm{J}$ is the module with action $x\cdot_\mathrm{J} v=\mathrm{J}(x)\cdot v$; its isomorphism class is well defined, and the adjoint representation is fixed because $\operatorname{ad}\circ\mathrm{J}=\mathrm{J}\circ\operatorname{ad}$ exhibits the isomorphism; the invariant form is $\mathrm{J}$-invariant exactly when the twist is isomorphic to $V$ via that form.

**Corollary.** The self-dual representations of a symmetric pair $(\mathfrak{g},\mathfrak k)$ split according to their behaviour under $\mathrm{J}$; the adjoint representation splits as $\operatorname{ad}(\mathfrak k)\oplus\operatorname{ad}(\mathfrak p)$, the fixed and the twisted parts, and the two summands are the components of the adjoint representation as a $\mathfrak k$-module.

## Worked Case: $\mathrm{sl}(2,K)$

Let $\mathfrak{g}=\mathrm{sl}(2,K)$ with basis $e,h,f$, brackets $[h,e]=2e$, $[h,f]=-2f$, $[e,f]=h$, and Killing form $B$ with $B(e,f)=B(h,h)/2=4$ up to a normalisation, $B(e,e)=B(f,f)=0$. The adjoint representation has dimension three and is irreducible; it is self-dual and orthogonal, the invariant form being $B$; in the basis $(e,h,f)$ the form has matrix proportional to $\begin{pmatrix}0&0&4\\0&8&0\\4&0&0\end{pmatrix}$, symmetric with nonzero determinant.

The involution $\mathrm{J}(x)=-x^{t}$ acts by $\mathrm{J}(e)=-f$, $\mathrm{J}(f)=-e$, $\mathrm{J}(h)=-h$; the induced involution $\mathrm{J}$ on the adjoint image fixes $\operatorname{ad}_h$ up to the sign convention and exchanges $\operatorname{ad}_e$ and $\operatorname{ad}_f$ up to signs; the fixed part $\operatorname{ad}(\mathfrak k)=\langle\operatorname{ad}_{e-f}\rangle$ is one-dimensional and the anti-fixed part $\operatorname{ad}(\mathfrak p)=\langle\operatorname{ad}_h,\operatorname{ad}_{e+f}\rangle$ is two-dimensional, matching $\dim\mathfrak k=1$, $\dim\mathfrak p=2$. The twisted form $B_\mathrm{J}$ pairs $\mathfrak k$ with itself and $\mathfrak p$ with itself and is nondegenerate on each, as the Cartan decomposition requires.


## Summary

The **adjoint representation** $\operatorname{ad}$ of a Lie algebra is **equivariant** under an involution $\mathrm{J}$: with $\mathrm{J}$ the conjugation $T\mapsto\mathrm{J} T\mathrm{J}^{-1}$ on the operator algebra, $\operatorname{ad}_{\mathrm{J} x}=\mathrm{J}\operatorname{ad}_x\mathrm{J}^{-1}$, so $\operatorname{ad}$ is a morphism of algebras with involution and carries the eigenspace decomposition $\mathfrak{g}=\mathfrak k\oplus\mathfrak p$ to the decomposition of the adjoint image, a symmetric pair with $\mathrm{J}$ acting by $\pm1$. The adjoint representation is **self-dual**, its invariant form the symmetric Killing form, and it is therefore of **orthogonal** type; the **symplectic** type is the other possibility for a self-dual irreducible representation and is exemplified by the fundamental representation of $\mathrm{sl}(2,K)$. Self-dual representations are those carrying an invariant nondegenerate form, unique up to a scalar for an irreducible, and an **involution** acts on them by twisting; those fixed by the twist are the $\mathrm{J}$-self-dual representations, the adjoint being one of them. For $\mathrm{sl}(2,K)$ the adjoint representation is three-dimensional, orthogonal, and splits under the Cartan involution into a one-dimensional fixed part and a two-dimensional anti-fixed part, matching the Cartan decomposition. The analytic determination of the type and the unitarity belong to a later Part.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $K$ | the base field, of characteristic not two |
| $\mathfrak{g}$ | a finite-dimensional Lie algebra |
| $\operatorname{ad}_x(y)=[x,y]$ | the adjoint representation |
| $\mathrm{J},\mathrm{J}$ | the involution of $\mathfrak{g}$ and the conjugation on the operators |
| $B$ | the Killing form |
| $B_\mathrm{J}(x,y)=-B(x,\mathrm{J} y)$ | the twisted form |
| $\mathfrak k,\mathfrak p$ | the $\pm1$-eigenspaces of $\mathrm{J}$ |
| $\digamma_{\mathrm{map}}$ | an invariant form on a self-dual representation |

## Further Reading

- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory*, Graduate Texts in Mathematics 9 (Springer, 1972), for the adjoint representation, the Killing form and self-dual representations.
- Jean-Pierre Serre, *Complex Semisimple Lie Algebras* (Springer, 2001), for the types of self-dual representations and the invariant forms.
- Anthony W. Knapp, *Lie Groups Beyond an Introduction*, Progress in Mathematics 140 (Birkhäuser, 2nd ed. 2002), for the adjoint representation of a symmetric pair.
- Nicolas Bourbaki, *Lie Groups and Lie Algebras*, Chapters 4–6 (Springer, 2002), for the adjoint representation and its involutions.
