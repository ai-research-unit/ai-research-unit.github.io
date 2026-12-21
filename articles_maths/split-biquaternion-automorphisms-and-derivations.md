
# __Split-Biquaternion Automorphisms and Derivations__

## Introduction

The **split biquaternion algebra** is $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$, an eight-dimensional real algebra isomorphic to $\mathbb{H} \oplus \mathbb{H}$. It carries two structures distinguished by the ground ring: over the split complex algebra $\mathbb{C}_{\mathrm{spl}}$ it is a free $\mathbb{C}_{\mathrm{spl}}$-algebra of rank $4$, and over $\mathbb{R}$ the same set is an eight-dimensional real algebra. This article describes its algebra **automorphisms** and its **derivations**, over each ground structure, and compares them with the biquaternion case. The algebra and its decomposition are used from *Split-Biquaternion Algebra* and *Split-Biquaternion Ideals and Peirce Decomposition*; the split complex unit and the idempotents are those of *Split-Complex Algebra*.

We use the conventions of the split biquaternion algebra: the basis $\{e_t,\vec e_x,\vec e_y,\vec e_z\}$ with $\vec e_k^2 = -e_t$; the central split complex unit $j$ with $j^2 = +1$; the idempotents $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$; the conjugations ${}^{\natural}$ (quaternion), $\bar{\cdot}$ (split complex), ${}^{*} = \bar{\cdot}\circ{}^{\natural}$ (Hermitian) and ${}^{\flat} = -{}^{*}$ (anti-Hermitian); and the four distinguished subspaces $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$, $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$, $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$. A general element is $\tilde{Q} = \tilde q + j\tilde q'$ with $\tilde q, \tilde q' \in \mathbb{H}$.

No physics is invoked and no new results are claimed. Everything below is the standard structure theory of a product of two quaternion algebras.

## Standing Facts: the Centre and the Two Halves

Two structural facts govern the whole article.

**The centre.** The centre of $\mathbb{B}_{\mathrm{spl}}$ is $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}} = \mathbb{C}_{\mathrm{spl}} e_t = \mathrm{span}_{\mathbb{R}}\{e_t, je_t\}$, a real two-dimensional algebra isomorphic to $\mathbb{C}_{\mathrm{spl}}$, with the idempotents $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ as its two nontrivial idempotents. Hence $\mathbb{B}_{\mathrm{spl}}$ is **not** central over $\mathbb{R}$: its centre is strictly larger than $\mathbb{R}e_t$.

**The two halves.** The algebra is a product of two copies of the quaternion division algebra, $\mathbb{B}_{\mathrm{spl}} \cong \mathbb{H} \oplus \mathbb{H}$, the isomorphism sending $\tilde{Q}$ to the pair $(\tilde{Q}_+, \tilde{Q}_-)$ of its idempotent components. It is **semisimple but not simple**: the two factors are its minimal two-sided ideals. Every automorphism and every derivation must respect this splitting, up to the one permutation that interchanges the two factors.

## Automorphisms over the Split Complex Numbers

Throughout this section the ground ring is $\mathbb{C}_{\mathrm{spl}}$, and an automorphism is $\mathbb{C}_{\mathrm{spl}}$-linear.

**Definition.** A **$\mathbb{C}_{\mathrm{spl}}$-algebra automorphism** of $\mathbb{B}_{\mathrm{spl}}$ is a bijective $\mathbb{C}_{\mathrm{spl}}$-linear map $\sigma$ with $\sigma(\tilde Q_1\tilde Q_2) = \sigma(\tilde Q_1)\sigma(\tilde Q_2)$ and $\sigma(1) = 1$. These maps form a group $\mathrm{Aut}_{\mathbb{C}_{\mathrm{spl}}}(\mathbb{B}_{\mathrm{spl}})$.

**Theorem.** $\mathrm{Aut}_{\mathbb{C}_{\mathrm{spl}}}(\mathbb{B}_{\mathrm{spl}}) \cong SO(3) \times SO(3)$.

**Proof.** A $\mathbb{C}_{\mathrm{spl}}$-linear automorphism fixes the centre $\mathbb{C}_{\mathrm{spl}}$ pointwise, hence fixes the idempotents $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ and preserves each of the two factors $\mathbb{H} \tilde\Pi_{\mathrm{id},++}$ and $\mathbb{H} \tilde\Pi_{\mathrm{id},--}$. On each factor it is an $\mathbb{R}$-algebra automorphism of $\mathbb{H}$, and every such automorphism is inner, by the Skolem–Noether theorem for the division algebra $\mathbb{H}$: it is $\operatorname{Ad}_{u}(\tilde q) = u \tilde q u^{-1}$ for some $u \in \mathbb{H}^\times$, depending only on $u$ modulo the central scalars $\mathbb{R}^\times$. Thus the automorphisms of the first factor form $\mathbb{H}^\times / \mathbb{R}^\times \cong S^3/\{\pm 1\} = SO(3)$, and likewise for the second, giving the product.

**Corollary.** As a Lie group, $\mathrm{Aut}_{\mathbb{C}_{\mathrm{spl}}}(\mathbb{B}_{\mathrm{spl}})$ has dimension $6$ and is connected and compact.

**Example.** Conjugation by an invertible element of the first factor, $\sigma(\tilde{Q}_+,\tilde{Q}_-) = (u\tilde{Q}_+ u^{-1}, \tilde{Q}_-)$ with $|u| = 1$, is a $\mathbb{C}_{\mathrm{spl}}$-algebra automorphism; conjugation by an invertible element of the second factor is the companion. Every $\mathbb{C}_{\mathrm{spl}}$-automorphism is a pair of such conjugations, one per factor.

## Automorphisms over $\mathbb{R}$

Now the ground ring is $\mathbb{R}$, so automorphisms need only be $\mathbb{R}$-linear, and the group is strictly larger.

**Automorphisms preserve the centre.** If $\sigma$ is an $\mathbb{R}$-algebra automorphism and $A$ is central then $\sigma(A)$ is central, so $\sigma$ restricts to an $\mathbb{R}$-algebra automorphism of $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}} \cong \mathbb{C}_{\mathrm{spl}}$. Since $\mathbb{C}_{\mathrm{spl}} \cong \mathbb{R} \oplus \mathbb{R}$ has exactly two $\mathbb{R}$-algebra automorphisms, the identity and the swap $\tilde\Pi_{\mathrm{id},++} \leftrightarrow \tilde\Pi_{\mathrm{id},--}$, restriction gives a homomorphism

$$
\rho : \mathrm{Aut}_{\mathbb{R}}(\mathbb{B}_{\mathrm{spl}}) \longrightarrow \mathrm{Aut}_{\mathbb{R}}(\mathbb{C}_{\mathrm{spl}}) \cong \mathbb{Z}/2 .
$$

**The kernel is the $\mathbb{C}_{\mathrm{spl}}$-linear part.** An automorphism lies in $\ker\rho$ exactly when it fixes the centre pointwise, equivalently when it fixes $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ and so preserves each factor. Hence $\ker\rho = \mathrm{Aut}_{\mathbb{C}_{\mathrm{spl}}}(\mathbb{B}_{\mathrm{spl}}) \cong SO(3)\times SO(3)$, the group of the previous section, consisting of the inner automorphisms.

**The swap coset.** The map

$$
c(\tilde{Q}) = \bar{\tilde{Q}} , \qquad c(j) = -j ,
$$

is an $\mathbb{R}$-algebra automorphism, because $\bar{\cdot}$ is a ring automorphism of the commutative coefficient algebra $\mathbb{C}_{\mathrm{spl}}$ and fixes the quaternion units $\vec e_k$. It induces the nontrivial element of $\mathbb{Z}/2$ on the centre, it is not $\mathbb{C}_{\mathrm{spl}}$-linear since $c(j) = -j \neq j$, and it is not inner because inner automorphisms fix the centre pointwise. So $\rho$ is surjective and the extension is nontrivial. Since $c^{2} = \mathrm{id}$, the sequence splits:

**Theorem.** $\mathrm{Aut}_{\mathbb{R}}(\mathbb{B}_{\mathrm{spl}}) \cong \left(SO(3) \times SO(3)\right) \rtimes \mathbb{Z}/2$, the generator of $\mathbb{Z}/2$ acting by interchanging the two factors of $SO(3)\times SO(3)$.

**Proof.** There is a short exact sequence $1 \to SO(3)\times SO(3) \to \mathrm{Aut}_{\mathbb{R}}(\mathbb{B}_{\mathrm{spl}}) \xrightarrow{\rho} \mathbb{Z}/2 \to 1$, split by $c$ because $c^2 = \mathrm{id}$. The action of $c$ on the kernel conjugates an automorphism of the first factor into one of the second and conversely, that is, swaps the factors.

**Concretely**, every real automorphism of $\mathbb{B}_{\mathrm{spl}}$ has exactly one of the two forms

$$
\boxed{\;
\sigma(\tilde Q_+, \tilde Q_-) = (u_+ \tilde Q_+ u_+^{-1},\, u_- \tilde Q_- u_-^{-1}) \quad\text{or}\quad \sigma(\tilde Q_+, \tilde Q_-) = \left(u_+ \tilde Q_- u_+^{-1},\, u_- \tilde Q_+ u_-^{-1}\right)
\;},
$$

with $u_\pm$ determined up to a real scalar; the first family is the identity coset, the second the coset of $c$.

**Corollary.** $\mathrm{Aut}_{\mathbb{R}}(\mathbb{B}_{\mathrm{spl}})$ has real dimension $6$ and exactly two connected components, each a copy of $SO(3)\times SO(3)$.

**Remark.** Quaternion conjugation ${}^{\natural}$ is an anti-automorphism, not an automorphism, so it is not in either group. The split complex conjugation $\bar{\cdot}$ is an automorphism and appears above. The Hermitian conjugation ${}^{*}$ and the anti-Hermitian conjugation ${}^{\flat}$ are anti-automorphisms and do not appear.

## Derivations

**Definition.** An **$\mathbb{R}$-linear derivation** of $\mathbb{B}_{\mathrm{spl}}$ is an $\mathbb{R}$-linear map $D$ with $D(\tilde Q_1\tilde Q_2) = D(\tilde Q_1)\tilde Q_2 + \tilde Q_1 D(\tilde Q_2)$. The set is a real vector space $\mathrm{Der}(\mathbb{B}_{\mathrm{spl}})$, a Lie algebra under $[D_1,D_2] = D_1D_2 - D_2D_1$. A **$\mathbb{C}_{\mathrm{spl}}$-linear derivation** is additionally $\mathbb{C}_{\mathrm{spl}}$-linear; the set is $\mathrm{Der}_{\mathbb{C}_{\mathrm{spl}}}(\mathbb{B}_{\mathrm{spl}})$.

**Every real derivation is $\mathbb{C}_{\mathrm{spl}}$-linear.** A derivation maps the centre to the centre, since for central $A$ and every $\tilde Q$, $D(A)\tilde Q = D(A\tilde Q) - A D(\tilde Q) = D(\tilde Q A) - D(\tilde Q)A = \tilde Q D(A)$. A derivation of $\mathbb{C}_{\mathrm{spl}}$ over $\mathbb{R}$ vanishes, because $0 = D(1) = D(j^2) = 2jD(j)$ forces $D(j) = 0$ and $j$ generates $\mathbb{C}_{\mathrm{spl}}$ over $\mathbb{R}$. Hence $D$ vanishes on the centre and, since $j$ is central, $D(j\tilde Q) = jD(\tilde Q)$, so $D$ is $\mathbb{C}_{\mathrm{spl}}$-linear. Therefore

$$
\boxed{\;
\mathrm{Der}(\mathbb{B}_{\mathrm{spl}}) = \mathrm{Der}_{\mathbb{C}_{\mathrm{spl}}}(\mathbb{B}_{\mathrm{spl}})
\;}.
$$

**Theorem.** $\mathrm{Der}(\mathbb{B}_{\mathrm{spl}}) \cong \mathrm{SO}(3) \oplus \mathrm{SO}(3) \cong \mathrm{SO}(4)$, a real Lie algebra of dimension $6$, and every derivation is inner.

**Proof.** A derivation $D$ fixes each central idempotent: from $D(\tilde\Pi_{\mathrm{id},++}) = D(\tilde\Pi_{\mathrm{id},++}^2) = \tilde\Pi_{\mathrm{id},1D}(\tilde\Pi_{\mathrm{id},++}) + D(\tilde\Pi_{\mathrm{id},++})\tilde\Pi_{\mathrm{id},++}$ and the centrality of $D(\tilde\Pi_{\mathrm{id},++})$ one obtains $D(\tilde\Pi_{\mathrm{id},++}) = 0$, and similarly $D(\tilde\Pi_{\mathrm{id},--}) = 0$. Hence $D$ kills no element of the form $\tilde Q_+ \tilde\Pi_{\mathrm{id},++}$ into the other factor and, by the Leibniz rule, preserves the splitting; so $D$ acts as a derivation of $\mathbb{H}$ on the first factor and one on the second, and

$$
\mathrm{Der}(\mathbb{B}_{\mathrm{spl}}) \cong \mathrm{Der}(\mathbb{H}) \oplus \mathrm{Der}(\mathbb{H}) .
$$

For the division algebra $\mathbb{H}$, every derivation is inner: $\mathrm{Der}(\mathbb{H}) = \mathrm{ad}(\mathbb{H})$ with kernel the centre $\mathbb{R}$, so $\mathrm{Der}(\mathbb{H}) \cong \mathbb{H}/\mathbb{R} \cong \mathrm{SO}(3)$, of dimension $3$. Summing the two factors gives $\mathrm{SO}(3) \oplus \mathrm{SO}(3) \cong \mathrm{SO}(4)$.

**Inner derivations.** For $a \in \mathbb{B}_{\mathrm{spl}}$ the map $\mathrm{ad}_a(\tilde Q) = a\tilde Q - \tilde Q a$ is a derivation, and $\mathrm{ad}$ has kernel the centre $Z(\mathbb{B}_{\mathrm{spl}}) = \mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$ and image all derivations, so

$$
\boxed{\;
\mathrm{Der}(\mathbb{B}_{\mathrm{spl}}) \cong \mathbb{B}_{\mathrm{spl}} / \mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}
\;},
$$

an isomorphism of Lie algebras because $[\mathrm{ad}_a,\mathrm{ad}_b] = \mathrm{ad}_{[a,b]}$.

**Derivations and automorphisms.** The two structures are linked by the exponential, $\exp(t\,\mathrm{ad}_a)(\tilde Q) = \exp(ta)\tilde Q \exp(-ta)$, the inner automorphism determined by $\exp(ta)$. Hence the Lie algebra of the identity component of $\mathrm{Aut}_{\mathbb{R}}(\mathbb{B}_{\mathrm{spl}})$ is the derivation algebra: $\mathrm{Lie}\left(SO(3)\times SO(3)\right) \cong \mathrm{SO}(3)\oplus\mathrm{SO}(3)$.

**An explicit basis.** The derivations $A_k = \tfrac{1}{2}\mathrm{ad}_{\vec e_k}$, $k = 1,2,3$, act on the two factors simultaneously, each as $\mathrm{ad}_{\vec e_k}$, and satisfy $[A_1,A_2] = A_3$ together with its cyclic permutations; the companion derivations $\tfrac{1}{2}\mathrm{ad}_{j\vec e_k}$ act with opposite signs on the two factors. Their combinations

$$
D_k^{+} = \tfrac{1}{2}\left(A_k + \tfrac{1}{2}\mathrm{ad}_{j\vec e_k}\right) = \tfrac{1}{2}\mathrm{ad}_{\vec e_k \tilde\Pi_{\mathrm{id},++}}, \qquad D_k^{-} = \tfrac{1}{2}\left(A_k - \tfrac{1}{2}\mathrm{ad}_{j\vec e_k}\right) = \tfrac{1}{2}\mathrm{ad}_{\vec e_k \tilde\Pi_{\mathrm{id},--}}
$$

act on the first and on the second factor respectively and vanish on the other, and each triple satisfies $[D_1^{\pm},D_2^{\pm}] = D_3^{\pm}$ together with its cyclic permutations. The six elements $D_k^{\pm}$ are linearly independent and form a real basis of the six-dimensional derivation algebra.

## Worked Examples

**The factor swap.** The map $c(\tilde{Q}) = \tilde{Q}^{*}$ fixes $\vec e_k$ and $j\vec e_k$ in the sense $c(\vec e_k) = \vec e_k$, $c(j\vec e_k) = -j\vec e_k$, and swaps the two halves: $c(\tilde Q_+,\tilde Q_-) = (\tilde Q_-,\tilde Q_+)$ in components. It satisfies $c^2 = \mathrm{id}$, preserves the product because ${}^{*}$ is an automorphism of $\mathbb{C}_{\mathrm{spl}}$, and is not inner, since the inner automorphisms fix the centre pointwise.

**An inner automorphism.** For $u = \vec e_x$ in the first factor, $\sigma(\tilde Q_+,\tilde Q_-) = (\vec e_x \tilde Q_+ \vec e_x^{-1}, \tilde Q_-)$ has $\vec e_x^{-1} = -\vec e_x$, so it fixes $\vec e_x$ and reverses the signs of $\vec e_y$ and $\vec e_z$ in the first factor while leaving the second untouched: $\sigma(\vec e_y,0) = (-\vec e_y,0)$, $\sigma(\vec e_z,0) = (-\vec e_z,0)$.

**A derivation.** Take $D = D_3^{+} = \tfrac{1}{2}\mathrm{ad}_{\vec e_z \tilde\Pi_{\mathrm{id},++}}$, acting on the first factor alone. Its exponential acts by $\exp(tD)(\vec e_x,0) = (\cos t\,\vec e_x + \sin t\,\vec e_y, 0)$, matching $A(\exp(t\vec e_z/2),0)$; the second factor is fixed, because $\mathrm{ad}_{\vec e_z\tilde\Pi_{\mathrm{id},++}}$ acts as zero there.

**A derivation that mixes nothing.** Any $a = a_+ \tilde\Pi_{\mathrm{id},++} + a_- \tilde\Pi_{\mathrm{id},--}$ gives the pair $\mathrm{ad}_a = (\mathrm{ad}_{a_+}, \mathrm{ad}_{a_-})$, and $\mathrm{ad}_a$ depends only on $a$ modulo the centre: adding a central element changes neither component.

## Summary

The split biquaternion algebra is the product $\mathbb{H} \oplus \mathbb{H}$ of two quaternion division algebras, with centre $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}} \cong \mathbb{C}_{\mathrm{spl}}$ and two minimal two-sided ideals. Over the split complex algebra every automorphism is $\mathbb{C}_{\mathrm{spl}}$-linear and consists of an inner automorphism of each factor, so $\mathrm{Aut}_{\mathbb{C}_{\mathrm{spl}}}(\mathbb{B}_{\mathrm{spl}}) \cong SO(3) \times SO(3)$, connected, of dimension $6$. Over $\mathbb{R}$ an automorphism may also interchange the two factors, and the split complex conjugation $c(\tilde{Q}) = \bar{\tilde{Q}}$ realises that swap, an outer automorphism; hence $\mathrm{Aut}_{\mathbb{R}}(\mathbb{B}_{\mathrm{spl}}) \cong (SO(3)\times SO(3)) \rtimes \mathbb{Z}/2$, of dimension $6$ with two connected components. Every real derivation is automatically $\mathbb{C}_{\mathrm{spl}}$-linear, because the centre $\mathbb{C}_{\mathrm{spl}}$ admits no nonzero derivation; every derivation preserves the splitting and is inner, so $\mathrm{Der}(\mathbb{B}_{\mathrm{spl}}) \cong \mathbb{B}_{\mathrm{spl}}/\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}} \cong \mathrm{SO}(3)\oplus\mathrm{SO}(3) \cong \mathrm{SO}(4)$, of dimension $6$, the Lie algebra of the identity component of the automorphism group. The contrast with the biquaternion case is exact: there the algebra is simple and central over $\mathbb{C}$, every automorphism is inner, $\mathrm{Aut}_{\mathbb{C}}(\mathbb{B}) = PGL(2,\mathbb{C}) = PSL(2,\mathbb{C})$ and $\mathrm{Aut}_{\mathbb{R}}(\mathbb{B}) \cong PGL(2,\mathbb{C}) \rtimes \mathbb{Z}/2$, with derivation algebra $\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}} \cong \mathrm{SO}(1,3)$; here the semisimple product structure replaces the simple algebra, the compact group $SO(3)\times SO(3)$ replaces the projective Lorentz group, and the derivation algebra $\mathrm{SO}(4)$ replaces $\mathrm{SO}(1,3)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H} \cong \mathbb{H}\oplus\mathbb{H}$ | Split biquaternion algebra; product of two quaternion algebras |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | Algebra basis, $e_t = 1$, $\vec e_k^2 = -e_t$ |
| $j$ | Central split complex unit, $j^2 = +1$ |
| $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1+ j),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1- j)$ | Central idempotents, the two factors |
| $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}} = \mathrm{span}_{\mathbb{R}}\{e_t, je_t\}$ | Centre of the algebra |
| $\tilde{Q} \mapsto (\tilde{Q}_+,\tilde{Q}_-)$ | Isomorphism to $\mathbb{H}\oplus\mathbb{H}$ |
| ${}^{\natural}, \bar\cdot, {}^{*}, {}^{\flat}$ | Quaternion, split complex, Hermitian, anti-Hermitian conjugations |
| $\mathrm{Aut}_{\mathbb{C}_{\mathrm{spl}}}(\mathbb{B}_{\mathrm{spl}}) \cong SO(3)\times SO(3)$ | $\mathbb{C}_{\mathrm{spl}}$-linear automorphisms |
| $\mathrm{Aut}_{\mathbb{R}}(\mathbb{B}_{\mathrm{spl}}) \cong (SO(3)\times SO(3))\rtimes\mathbb{Z}/2$ | Real automorphisms |
| $c(\tilde{Q}) = \bar{\tilde{Q}}$ | Factor swap, the outer real automorphism |
| $\mathrm{Der}(\mathbb{B}_{\mathrm{spl}}) = \mathrm{Der}_{\mathbb{C}_{\mathrm{spl}}}(\mathbb{B}_{\mathrm{spl}}) \cong \mathrm{SO}(3)\oplus\mathrm{SO}(3)\cong\mathrm{SO}(4)$ | Derivation algebra |
| $\mathrm{ad}_a(\tilde Q) = a\tilde Q - \tilde Q a$ | Inner derivation |
| $D_k^{+} = \tfrac{1}{2}\mathrm{ad}_{\vec e_k \tilde\Pi_{\mathrm{id},++}},\quad D_k^{-} = \tfrac{1}{2}\mathrm{ad}_{\vec e_k \tilde\Pi_{\mathrm{id},--}}$ | Derivation basis: $D_k^{+}$ acts on the first factor, $D_k^{-}$ on the second, $[D_1^{\pm},D_2^{\pm}]=D_3^{\pm}$ |

## Further Reading

- Richard S. Pierce, *Associative Algebras*, Graduate Texts in Mathematics 88 (Springer, 1982), for Skolem–Noether and the automorphisms and derivations of a product of simple algebras.
- I. N. Herstein, *Noncommutative Rings*, Carus Mathematical Monographs 15 (Mathematical Association of America, 1968), for inner automorphisms and derivations of central simple algebras.
- John Voight, *Quaternion Algebras*, Graduate Texts in Mathematics 288 (Springer, 2021), for the automorphism group and derivation algebra of the quaternion algebra.
- Nathan Jacobson, *Lie Algebras* (Dover, 1979), for derivations of associative algebras and the isomorphism $\mathrm{SO}(4)\cong\mathrm{SO}(3)\oplus\mathrm{SO}(3)$.
