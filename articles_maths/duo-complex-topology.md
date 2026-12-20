# __Duo-Complex Topology__

## Introduction

The duo-complex algebra $\mathcal{D}$ is the complex vector space $\mathbb{C}^{2}$ with coordinates $(Q_{\mathrm{id}},Q_{\mathrm{nil}})$ and the product
$$
Q_1Q_2=Q_{1\mathrm{id}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{id}}
+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{nil}}.
$$
This article gives $\mathcal{D}$ the Euclidean topology of $\mathbb{C}^{2}$ and records its strata, the continuity of the operations and the closures.

## The Topology

**The topology is the product topology of the two complex coordinates, equivalently the Euclidean topology of $\mathbb{C}^{2}$.**

**Definition.** A sequence $Q^{(n)}$ converges to $Q$ in $\mathcal{D}$ if and only if
$$
Q^{(n)}_{\mathrm{id}}\longrightarrow Q_{\mathrm{id}}
\qquad\text{and}\qquad
Q^{(n)}_{\mathrm{nil}}\longrightarrow Q_{\mathrm{nil}}
\quad\text{in }\mathbb{C}.
$$
The topology is that of $\mathbb{R}^{4}$ under the identification $Q\mapsto(Q_{\mathrm{id}},Q_{\mathrm{nil}})$.

**Proposition (the operations are continuous).** Addition, scalar multiplication and multiplication are continuous; the character $\chi(Q)=Q_{\mathrm{id}}$ is continuous.

*Proof.* In coordinates the operations are polynomial:
$$
(Q,R)\longmapsto Q+R
=(Q_{\mathrm{id}}+R_{\mathrm{id}})\Pi_{\mathrm{id}}+(Q_{\mathrm{nil}}+R_{\mathrm{nil}})\Pi_{\mathrm{nil}},
$$
$$
(Q,R)\longmapsto QR
=Q_{\mathrm{id}}R_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}R_{\mathrm{id}}\Pi_{\mathrm{nil}},
$$
and a polynomial in real and imaginary parts is continuous. The character is a coordinate projection. ∎

**The algebra is a topological algebra over $\mathbb{C}$.** Its completion for the Euclidean topology is itself, since $\mathbb{C}^{2}$ is complete.

## The Strata

**The nilradical line is the closed zero set of the character; its complement is an open stratum; the right identities form a closed affine line.**

**Definition (the strata).** The following subsets are the strata of $\mathcal{D}$:
$$
\mathcal{N}=\{Q:Q_{\mathrm{id}}=0\},
\qquad
\mathcal{U}=\{Q:Q_{\mathrm{id}}\neq0\},
\qquad
\mathcal{R}=\{\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}:\lambda\in\mathbb{C}\}.
$$

**Proposition (the nilradical is closed).** The set $\mathcal{N}=\mathbb{C}\Pi_{\mathrm{nil}}$ is a closed complex line through the origin, homeomorphic to $\mathbb{C}$. Its complement $\mathcal{U}=\{Q_{\mathrm{id}}\neq0\}$ is open.

*Proof.* $\mathcal{N}=\chi^{-1}(0)$ is the inverse image of a closed point under a continuous map; $\mathcal{U}=\chi^{-1}(\mathbb{C}^{\times})$ is the inverse image of an open set. ∎

**Proposition (the right identities).** The set $\mathcal{R}=\Pi_{\mathrm{id}}+\mathbb{C}\Pi_{\mathrm{nil}}$ is a closed affine complex line, homeomorphic to $\mathbb{C}$, disjoint from $\mathcal{N}$ and contained in $\mathcal{U}$.

*Proof.* It is the image of the closed embedding $\lambda\mapsto\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$; the first coordinate is the constant $1$, so it is disjoint from $\mathcal{N}$. ∎

**Proposition (the closures).** The closure of $\mathcal{U}$ is $\mathcal{D}$; the closure of $\mathcal{N}$ is $\mathcal{N}$; the closure of $\mathcal{R}$ is $\mathcal{R}$.

*Proof.* The last two statements are closedness. For $\mathcal{U}$, every point $Q$ of $\mathcal{N}$ is a limit of points of $\mathcal{U}$: if $Q=Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ and $\varepsilon>0$, then $Q+\varepsilon\Pi_{\mathrm{id}}\in\mathcal{U}$ converges to $Q$ as $\varepsilon\to0$. ∎

**The closure of the open stratum is the whole algebra, and the nilradical is the boundary stratum.** Every point with nonzero idempotent coefficient is interior to $\mathcal{U}$; every point of $\mathcal{N}$ is a boundary point of $\mathcal{U}$.

## Connectedness and Homotopy

**The algebra is connected; the complement of the nilradical has the homotopy type of a circle.**

**Proposition.** The spaces $\mathcal{D}$, $\mathcal{N}$ and $\mathcal{R}$ are contractible, hence connected and simply connected. The complement $\mathcal{U}$ is homeomorphic to $\mathbb{C}^{\times}\times\mathbb{C}$ and deformation-retracts onto the circle $S^{1}\times\{1\}$.

*Proof.* Convexity gives the contractions of $\mathcal{D}$ and its affine lines $\mathcal{N}$, $\mathcal{R}$. The map $(Q_{\mathrm{id}},Q_{\mathrm{nil}})\mapsto(Q_{\mathrm{id}}/|Q_{\mathrm{id}}|,Q_{\mathrm{nil}})$ is a deformation retraction of $\mathcal{U}$ onto $S^{1}\times\{0\}$. ∎

**Corollary.** The fundamental group of the open stratum $\mathcal{U}$ is $\mathbb{Z}$, with generator the loop $t\mapsto e^{2\pi i t}\Pi_{\mathrm{id}}$; the algebra $\mathcal{D}$ itself is contractible.

## The Topology of the Operations

**The left and right multiplications are continuous linear maps of the underlying space.**

**Proposition.** For each $Q$, the maps $L_Q(R)=QR$ and $R_Q(R)=Q_{\mathrm{id}}R$ are continuous linear endomorphisms of $\mathcal{D}$. The map $Q\mapsto L_Q$ is continuous from $\mathcal{D}$ to $\operatorname{End}(\mathcal{D})$ and has rank one for $Q\neq0$.

*Proof.* Both are linear in $R$, and in coordinates $L_Q(R)=R_{\mathrm{id}}Q$ is the product of the continuous linear functional $R\mapsto R_{\mathrm{id}}$ and the vector $Q$. ∎

**The character map.** The map $\chi:\mathcal{D}\to\mathbb{C}$ is a continuous algebra homomorphism; its kernel is the closed line $\mathcal{N}$, and it is open on $\mathcal{U}$ onto $\mathbb{C}^{\times}$. Thus the quotient $\mathcal{D}/\mathcal{N}\cong\mathbb{C}$ is also the topological quotient for this map.

## Summary

The duo-complex algebra is $\mathbb{C}^{2}$ with the Euclidean topology. The nilradical $\mathcal{N}=\mathbb{C}\Pi_{\mathrm{nil}}$ is a closed complex line; its complement $\mathcal{U}=\{\chi\neq0\}$ is open, with closure all of $\mathcal{D}$ and homotopy type $S^{1}$. The right identities form the closed affine line $\mathcal{R}=\Pi_{\mathrm{id}}+\mathbb{C}\Pi_{\mathrm{nil}}$. The algebra is contractible and connected, the operations are continuous, and the character $\chi$ is continuous with kernel $\mathcal{N}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{N}=\{Q_{\mathrm{id}}=0\}$ | the nilradical, a closed complex line |
| $\mathcal{U}=\{Q_{\mathrm{id}}\neq0\}$ | the open stratum, homotopy type $S^{1}$ |
| $\mathcal{R}=\Pi_{\mathrm{id}}+\mathbb{C}\Pi_{\mathrm{nil}}$ | the right identities, a closed affine line |
| $\chi(Q)=Q_{\mathrm{id}}$ | the continuous character with kernel $\mathcal{N}$ |
| $\overline{\mathcal{U}}=\mathcal{D}$ | the open stratum is dense |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the topology of the carrier as a space.
- [Duo-Complex Analysis](duo-complex-analysis.html), for the differential calculus on the algebra.
- [The Ideals and the Nilradical of the Duo-Complex Algebra](the-ideals-and-the-nilradical-of-the-duo-complex-algebra.html), for the algebraic role of $\mathcal{N}$.
