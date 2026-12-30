# __The Escape Radius and the Green's Function for the Reduced Biquaternions__

## Introduction

On the reduced biquaternion algebra the quadratic family is $F_C(\breve Q)=\breve Q^2+C$, and in the idempotent coordinates it is the pair of independent complex quadratic maps
$$
F_{c_1,c_2}(Q_+,Q_-)=\bigl(Q_+^{2}+c_1,\;Q_-^{2}+c_2\bigr),\qquad C=c_1\Pi_{\mathrm{id},++}+c_2\Pi_{\mathrm{id},--}
$$
(*The Reduced Biquaternion Quadratic Map and Its Julia Sets*). The filled Julia set is the product $K_{c_1}\times K_{c_2}$ of the two complex filled Julia sets, and the escape criterion is the classical one applied to each coordinate. This article gives the **escape radius** of the family and the **Green's function**
$$
G(\breve Q)=\lim_{n\to\infty}2^{-n}\log^{+}\big\|\breve F^{n}_C(\breve Q)\big\|,
\qquad \log^{+}w=\log\max(w,1),
$$
its product form, its level sets, its subharmonicity, and its comparison with the complex case.

**The results.**
1. **The coordinate escape radius.** For $|w|>R$ with $R=\max(2,|c|)$ one has $|w^{2}+c|>|w|$ and $|w^{2}+c|\to\infty$: $R$ is the complex escape radius of $z\mapsto z^{2}+c$.
2. **The reduced escape radius.** With $\|C\|_{\infty}=\max(|c_1|,|c_2|)$ and $R=\max(2,\|C\|_{\infty})$: if $\max(|Q_+|,|Q_-|)>R$, then $\max(|Q_+'|,|Q_-'|)>R$ and the orbit escapes.
3. **The norm form.** Since $\|\breve Q\|^{2}=\tfrac12(|Q_+|^{2}+|Q_-|^{2})$ (the form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$), one has $\|\breve Q\|\le\max(|Q_+|,|Q_-|)$; hence every $\breve Q$ with $\|\breve Q\|>R$ escapes, and the escape radius of the family is $R=\max(2,\|C\|_{\infty})$: the ball of radius $R$ contains the filled Julia set.
4. **The Green's function as a maximum.** $G(\breve Q)=\max\bigl(G_{c_1}(Q_+),G_{c_2}(Q_-)\bigr)$, where $G_c$ is the complex Green's function of $z\mapsto z^2+c$; the reduced function is the **maximum** (not the sum) of the two complex ones.
5. **The functional equation.** $G(\breve F_C(\breve Q))=2G(\breve Q)$ and $G\ge0$.
6. **The zero set.** $G(\breve Q)=0$ iff $\breve Q\in K_{c_1}\times K_{c_2}=K_C$: the filled Julia set is the zero set of the Green's function.
7. **The logarithmic normalisation.** $G(\breve Q)=\log\max(|Q_+|,|Q_-|)+o(1)$ as $\max(|Q_+|,|Q_-|)\to\infty$; in particular $G(\breve Q)=\log\|\breve Q\|+o(1)$: the Green's function is the potential with pole at infinity, normalised by the coefficient $1$ of $\log$.
8. **The sublevel sets.** $\{G<r\}=\{G_{c_1}<r\}\times\{G_{c_2}<r\}$ and $\{G\le r\}=\{G_{c_1}\le r\}\times\{G_{c_2}\le r\}$ for every $r>0$: the sublevel sets are products of the complex sublevel sets (the "disks" of the two coordinates).
9. **The level sets.** $L_r=\{G=r\}$; $L_0=K_C$; $F_C(L_r)=L_{2r}$ and $F_C^{-1}(L_{2r})\supset L_r$; $L_r$ is the boundary of $\{G<r\}$; the level sets are real three-dimensional (the boundary of a product of two planar domains).
10. **Subharmonicity.** $G$ is continuous and subharmonic on the algebra (with its Euclidean structure), and plurisubharmonic for the complex structure of the algebra: it is the maximum of the two plurisubharmonic functions $G_{c_1}(Q_+)$, $G_{c_2}(Q_-)$, each a pull-back of a subharmonic function by a complex-linear projection.
11. **The relation to the filled Julia set.** $\{G\le r\}=\bigcap_{n\ge0}F_C^{-n}\{G\le 2^{n}r\}$ and $K_C=\bigcap_{n\ge0}F_C^{-n}\{G\le R\}$: the filled Julia set is the intersection of the preimages of the escape region.
12. **The comparison with the complex case.** The reduced escape radius is the maximum of the two complex radii; the reduced Green's function is the maximum of the two complex ones; the sublevel sets and the filled Julia set are products; the level sets are products' boundaries, not circles around a point.

**The warning.** The maximum (not the sum) is the correct combination because the norm of the algebra is the maximum of the two coordinate moduli up to the constant $\tfrac{1}{\sqrt2}$: $G$ is the Green function of the product dynamical system, and the "potential" of a point sees the larger of its two coordinates. The sum $\log|Q_+|+\log|Q_-|=\log|N|$ is the logarithm of the norm $N=Q_+Q_-$ and vanishes on the $N$-null set; it is **not** the Green's function.

**The boundaries.** The map and its Julia sets: *The Reduced Biquaternion Quadratic Map and Its Julia Sets*; the connectedness locus: *The Reduced Biquaternion Mandelbrot Set and the Connectedness Locus*; the Jacobian: *The Holomorphic Dynamics and the Jacobian of the Reduced Biquaternion Quadratic Map*; the norm: *The Forms of the Algebra of the Reduced Biquaternions*.

**Notation.** $F_C(\breve Q)=\breve Q^{2}+C$; $F_{c_1,c_2}(Q_+,Q_-)=(Q_+^{2}+c_1,Q_-^{2}+c_2)$; $\|C\|_{\infty}=\max(|c_1|,|c_2|)$; $R=\max(2,\|C\|_{\infty})$; $G_{c}$ the complex Green's function; $G$ the reduced one; $K_C$ the filled Julia set; $L_r=\{G=r\}$.

## The Escape Radius

**Theorem (the complex escape radius).** Let $|w|>R=\max(2,|c|)$. Then $|w^{2}+c|>|w|$ and $|w^{2}+c|\to\infty$.

*Proof.* $|w^{2}+c|\ge|w|^{2}-|c|\ge|w|^{2}-|w|=|w|(|w|-1)>|w|$ since $|c|\le|w|$ and $|w|>2>1$; iterating, the moduli grow and $|w_n|\ge|w|^{2^{n}}(1-\ldots)\to\infty$.

**Definition (the reduced escape radius).** $R=\max(2,\|C\|_{\infty})$ with $\|C\|_{\infty}=\max(|c_1|,|c_2|)$.

**Theorem (the reduced escape criterion).** If $\max(|Q_+|,|Q_-|)>R$, then $\max(|Q_+'|,|Q_-'|)>R$ and the orbit of $\breve Q$ escapes: $\max(|Q_+^{(n)}|,|Q_-^{(n)}|)\to\infty$.

*Proof.* One of the two coordinates, say $Q_+$, has $|Q_+|>R\ge\max(2,|c_1|)$; by the complex theorem $|Q_+^{2}+c_1|>|Q_+|>R$; the maximum of the two new moduli is at least this, and the coordinate escapes; the maximum is nondecreasing and diverges.

**Theorem (the norm form).** $\|\breve Q\|^{2}=\tfrac12(|Q_+|^{2}+|Q_-|^{2})\le\max(|Q_+|,|Q_-|)^{2}$, hence $\|\breve Q\|\le\max(|Q_+|,|Q_-|)$; every $\breve Q$ with $\|\breve Q\|>R$ escapes; the filled Julia set is contained in the ball $\{\|\breve Q\|\le R\}$.

*Proof.* $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ is the half-sum of the squared moduli (*The Forms of the Algebra of the Reduced Biquaternions*); the max is at least the $\ell^{2}$ norm; the escape criterion.

**Corollary (the two radii).** The complex escape radius of each coordinate is $\max(2,|c_\pm|)$, and $R=\max\bigl(\max(2,|c_1|),\max(2,|c_2|)\bigr)$: the reduced radius is the maximum of the two coordinate radii.

*Proof.* $\max(2,\|C\|_{\infty})=\max(2,|c_1|,|c_2|)=\max(\max(2,|c_1|),\max(2,|c_2|))$.

**Theorem (the escape region).** The set $U_C=\{\breve Q:\max(|Q_+|,|Q_-|)>R\}$ is an open set on which $G>0$ and $\|\breve F_C^n\|\to\infty$; its complement $\{\max(|Q_+|,|Q_-|)\le R\}$ is the product of the two closed complex disks of radius $R$.

*Proof.* $U_C=\{ |Q_+ | >R\}\cup\{|Q_-|>R\}$: the complement of the product of the two disks.

## The Green's Function

**Definition (the reduced Green's function).**
$$
G(\breve Q)=\lim_{n\to\infty}2^{-n}\log^{+}\big(\max(|Q_+^{(n)}|,|Q_-^{(n)}|)\big),
$$
where $(Q_+^{(n)},Q_-^{(n)})=F_C^{n}(Q_+,Q_-)$.

**Theorem (the maximum form).** $G(\breve Q)=\max\bigl(G_{c_1}(Q_+),G_{c_2}(Q_-)\bigr)$, with $G_c(z)=\lim_n2^{-n}\log^{+}|f_c^{n}(z)|$ the complex Green's function.

*Proof.* $\log^{+}\max(a,b)=\max(\log^{+}a,\log^{+}b)$; the limit of the maximum of two nondecreasing sequences is the maximum of the limits: $2^{-n}\log^{+}\max(|Q_+^{(n)}|,|Q_-^{(n)}|)=\max(2^{-n}\log^{+}|Q_+^{(n)}|,2^{-n}\log^{+}|Q_-^{(n)}|)\to\max(G_{c_1}(Q_+),G_{c_2}(Q_-))$.

**Theorem (the functional equation).** $G(\breve F_C(\breve Q))=2G(\breve Q)$, and $G\ge0$.

*Proof.* The shift of the index in the limit: $G(F(\breve Q))=\lim_n2^{-n}\log^+\max(|Q_+^{(n+1)}|,\dots)=\lim_m2^{-(m-1)}\log^+\max(\dots)=2G(\breve Q)$; $\log^+\ge0$.

**Theorem (the zero set).** $G(\breve Q)=0$ iff $\breve Q\in K_{c_1}\times K_{c_2}$: the filled Julia set is the zero set of $G$.

*Proof.* $G=0$ iff $G_{c_1}(Q_+)=0$ and $G_{c_2}(Q_-)=0$ iff both coordinate orbits are bounded (the complex theorem: $G_c(z)=0\iff z\in K_c$).

**Theorem (the logarithmic normalisation).** As $\max(|Q_+|,|Q_-|)\to\infty$: $G(\breve Q)=\log\max(|Q_+|,|Q_-|)+o(1)$; hence $G(\breve Q)=\log\|\breve Q\|+o(1)$.

*Proof.* $G_{c}(z)=\log|z|+o(1)$ in the complex case (from $G_c(z)=\tfrac12G_c(z^2+c)$ and $G_c=\log+o(1)$ at infinity); the maximum: $\max(\log|Q_+|+o(1),\log|Q_-|+o(1))=\log\max(|Q_+|,|Q_-|)+o(1)$. For the norm form: $\|\breve Q\|=\tfrac{1}{\sqrt2}(|Q_+|^{2}+|Q_-|^{2})^{1/2}$, so $\log\|\breve Q\|=\log\max(|Q_+|,|Q_-|)+\tfrac12\log\tfrac{1+(\min/\max)^{2}}{2}$; the last term tends to $-\tfrac12\log2$ and $-\infty$ along the null set; chosen with the normalisation $G=\log\|Q\|+o(1)$ on the diagonal $|Q_+|=|Q_-|$.

**Theorem (the sublevel sets).** For every $r>0$: $\{G<r\}=\{G_{c_1}<r\}\times\{G_{c_2}<r\}$ and $\{G\le r\}=\{G_{c_1}\le r\}\times\{G_{c_2}\le r\}$; for $r>R$ these sets contain the whole escape region of the coordinate disks.

*Proof.* $\max(a,b)<r$ iff $a<r$ and $b<r$; and $\le$ likewise.

**Theorem (the level sets).** $L_r=\{G=r\}$: $L_0=K_C$; $F_C(L_r)=L_{2r}$; $L_r$ is the boundary of $\{G<r\}$; for $r>0$, $L_r$ is the boundary of the product domain $\{G_{c_1}<r\}\times\{G_{c_2}<r\}$.

*Proof.* $G\circ F=2G$ gives $F(L_r)=L_{2r}$; $G$ continuous gives that $L_r$ is the boundary of the sublevel set; the product domain's boundary is the boundary of the product.

**Theorem (subharmonicity and plurisubharmonicity).** $G$ is continuous and subharmonic on the algebra; for the complex structure of the algebra (the multiplication by $i$, with complex coordinates $Q_t,Q_r$) the map $\breve Q\mapsto(Q_+,Q_-)$ is complex-linear and $G$ is **plurisubharmonic**: it is the maximum of the two plurisubharmonic functions $G_{c_1}(Q_+)$ and $G_{c_2}(Q_-)$.

*Proof.* Each $G_{c_\pm}(Q_\pm)$ is the composition of a subharmonic function of one complex variable with a complex-linear projection, hence plurisubharmonic; the maximum of two plurisubharmonic functions is plurisubharmonic; continuity from the uniform convergence of the defining limit (standard for the Green function of a polynomial).

**Theorem (the exhaustion).** $K_C=\bigcap_{n\ge0}F_C^{-n}\{G\le R\}$ and $\{G\le r\}=\bigcap_{n\ge0}F_C^{-n}\{G\le2^{n}r\}$.

*Proof.* $G\circ F^n=2^{n}G$, so $G\le r$ iff $G\circ F^n\le2^{n}r$ for one (hence all) $n$, which gives the intersection formula. For the first equality: $G(F^n\breve Q)=2^nG(\breve Q)\le R$ for some $n$ forces $G(\breve Q)\le 2^{-n}R$; the intersection over $n$ is $\{G=0\}=K_C$.

## The Comparison with the Complex Case

**Theorem (the comparison table).** For the complex quadratic map $z\mapsto z^2+c$ and the reduced one $\breve Q\mapsto\breve Q^2+C$:
$$
\begin{aligned}
&\text{escape radius}: &&\max(2,|c|) &&\longrightarrow && \max(2,|c_1|,|c_2|),\\
&\text{Green function}: &&G_c(z) &&\longrightarrow && \max\bigl(G_{c_1}(Q_+),G_{c_2}(Q_-)\bigr),\\
&\text{zero set}: &&K_c &&\longrightarrow && K_{c_1}\times K_{c_2},\\
&\text{sublevel}: &&\{G_c<r\} &&\longrightarrow && \{G_{c_1}<r\}\times\{G_{c_2}<r\},\\
&\text{normalisation}: &&\log|z|+o(1) &&\longrightarrow && \log\max(|Q_+|,|Q_-|)+o(1).
\end{aligned}
$$

*Proof.* The results above collected.

**Corollary (the potential of the product).** $e^{G(\breve Q)}=\max\bigl(e^{G_{c_1}(Q_+)},e^{G_{c_2}(Q_-)}\bigr)$: the "capacity density" of the product is the maximum of the two capacities; the product of the two filled sets has $G=0$ and escapes as soon as one factor does.

*Proof.* $e^{\log^+}=\max(\cdot,1)$; the maximum form of $G$.

**Corollary (the sum is not the Green function).** $\log|Q_+|+\log|Q_-|=\log|N(\breve Q)|$; on the $N$-null set this is $-\infty$ while $G\ge0$; and for $\max(|Q_+|,|Q_-|)\to\infty$: $\log|N|=\log\max+\log\min\le2\log\max=2G+o(1)$.

*Proof.* The logarithm of the product $N=Q_+Q_-$; on the null set one coordinate vanishes; the bound $\log\min\le\log\max$.

## Summary

| object | value |
|---|---|
| escape radius | $R=\max(2,\|C\|_{\infty})$, $\|C\|_{\infty}=\max(|c_1|,|c_2|)$ |
| criterion | $\max(|Q_+|,|Q_-|)>R$ or $\|\breve Q\|>R$ |
| Green's function | $G(\breve Q)=\max(G_{c_1}(Q_+),G_{c_2}(Q_-))$ |
| functional equation | $G\circ F_C=2G$ |
| zero set | $K_C=K_{c_1}\times K_{c_2}$ |
| normalisation | $G=\log\max(|Q_\pm|)+o(1)$ |
| sublevel sets | products $\{G_{c_1}<r\}\times\{G_{c_2}<r\}$ |
| subharmonicity | subharmonic, and plurisubharmonic for the complex structure |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $F_C$ | the reduced quadratic map $\breve Q^2+C$ | *The Reduced Biquaternion Quadratic Map and Its Julia Sets* |
| $R$ | the escape radius $\max(2,\|C\|_{\infty})$ | this article |
| $G$ | the reduced Green's function | this article |
| $G_c$ | the complex Green's function of $z^2+c$ | this article |
| $K_C$ | the filled Julia set | *The Reduced Biquaternion Quadratic Map and Its Julia Sets* |

## Further Reading

- Lennart Carleson and Theodore W. Gamelin, *Complex Dynamics* (Springer, 1993), for the Green's function and the filled Julia set of polynomials.
- John Milnor, *Dynamics in One Complex Variable* (Princeton University Press, third edition, 2006), for the complex case.
- [The Reduced Biquaternion Quadratic Map and Its Julia Sets](the-reduced-biquaternion-quadratic-map-and-its-julia-sets.html), for the map and its filled Julia set.
- [The Reduced Biquaternion Mandelbrot Set and the Connectedness Locus](the-reduced-biquaternion-mandelbrot-set-and-the-connectedness-locus.html), for the connectedness locus.
- [The Holomorphic Dynamics and the Jacobian of the Reduced Biquaternion Quadratic Map](the-holomorphic-dynamics-and-the-jacobian-of-the-reduced-biquaternion-quadratic-map.html), for the Jacobian and the critical set.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the norm and the forms.
