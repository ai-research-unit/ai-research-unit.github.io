# __The Jordan Basis of a Non-Radial Biquaternion__

## Introduction

The Non-Radial branch is the pair $\mathcal S=\{B^2=0\}=\Sigma_{10}\cup\Sigma_{00}$. On the elements with $\vec Q\neq0$ the Jordan basis below is the basis in which the element is a single Jordan block $J_2(Q_t)$; in $\Sigma_{00}$ this is the non-zero nilpotents with $Q_t=0$. The central elements with $\vec Q=0$ in $\Sigma_{10}$ and the origin in $\Sigma_{00}$ have every basis and select none: no Jordan basis is constructed there. On $\vec Q\neq0$ the flag replaces the root, the frame is chosen, and the Jordan form does not depend on the choice. In the Peirce reading of *The Spectral Bases as Peirce Bases*, the frame is a complete orthogonal pair with $\vec Q\in\mathbb B_{+-}$, equivalently a root $\tilde\zeta$ of $+1$ with $\tilde\zeta\vec Q=\vec Q$ and $\vec Q\tilde\zeta=-\vec Q$; the Jordan basis is the Peirce basis of that pair in the normalisation $\vec\Pi_{\mathrm{nil},+-}=\vec Q$.

The biquaternion algebra carries many quadratic conditions. Two of them organise this article. The first is the determinant $\det\mathsf{M}_2(\tilde Q)=Q_t^2+B^2$, whose zero set is the null cone. The second is the square of the vector part,

$$
B^2=Q_x^2+Q_y^2+Q_z^2,
$$

whose zero set is the **Non-Radial pair**

$$
\mathcal S=\{B^2=0\}=\Sigma_{10}\cup\Sigma_{00}.
$$

This article studies that sector and the spectral basis it carries. On the complement $B^2\neq0$ the two eigenvalues are distinct, and *The Eigenbasis of a Radial Biquaternion* builds an eigenbasis. On $\mathcal S$ they coincide; on its defective part no eigenbasis exists, because the eigenspace has complex dimension two and four eigenvectors cannot be found. The root $\vec{Ζ}=-i\vec Q/B$ of the Radial construction diverges at $B=0$, and the two spectral idempotents have no limit.

The sector is not without a basis. Off the central line the element is $\tilde Q=Q_te_t+\vec Q$ with $\vec Q^2=0$ and $\vec Q\neq0$, and the **flag** replaces the root. It selects a complete orthogonal pair of idempotents $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, and with them the two corner generators $\vec\Pi_{\mathrm{nil},-+},\quad \vec\Pi_{\mathrm{nil},+-}$; the pair is chosen, and the Jordan form does not depend on the choice. The quadruple

$$
\mathcal{J}(\tilde Q)=(\vec\Pi_{\mathrm{nil},+-},\ \tilde\Pi_{\mathrm{id},--},\ \tilde\Pi_{\mathrm{id},++},\ \vec\Pi_{\mathrm{nil},-+}),
$$

listed chain by chain, is then a basis of the algebra, a **Jordan basis**, in which left multiplication by $\tilde Q$ is $\operatorname{diag}(J_2(Q_t),J_2(Q_t))$ and right multiplication is the same two blocks with the other pairing. Every biquaternion has a unique expansion in it, and the coordinate model sends $\tilde Q$ to the single block $J_2(Q_t)$. The construction is the repeated-eigenvalue twin of the eigenbasis: it covers the defective parts of the two Non-Regular strata at once, and it does not depend on the scalar part.

The Non-Radial pair is the union of the two strata of the four-stratum arrangement,

$$
\mathcal S=\Sigma_{10}\sqcup\Sigma_{00},
$$

and each stratum has its own article: *The Regular Non-Radial Stratum: Scaled Unipotent Elements* for $\Sigma_{10}$ and *The Non-Regular Non-Radial Stratum: Nilpotent Elements* for $\Sigma_{00}$. Those articles compute the frame data, the generators and the comparison with the other strata. This article treats what the two Non-Radial strata have in common: the equation, the conditions inside the strata, the geometry, the matrix form, the construction of the Jordan basis, the multiplicative behaviour, and the way the Non-Radial pair sits inside the four-stratum partition. The Radial branch is *The Eigenbasis of a Radial Biquaternion*, and the worked companion of this article is *Worked Examples of the Jordan Basis of a Non-Radial Biquaternion*.

**A repeated eigenvalue is not by itself a defect.** The two eigenvalues coincide, but that does not say the element is a zero divisor or that it fails to be diagonalisable. Two warnings fix the reading. The central line $\mathbb C e_t$ lies in the pair, and its points are central, hence semisimple; the origin is diagonalisable as well. The defective elements are those with $\vec Q\neq0$, a proper subset of the Non-Radial pair. Conversely, an element outside the pair can be a zero divisor: the Hermitian idempotent $\tfrac12(e_t+i\vec u)$ with $\vec u\cdot\vec u=1$ has $B^2=-\tfrac14$ and $\det\mathsf{M}_2(\tilde Q)=0$. Non-Radiality and the zero-divisor condition are independent.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, of complex dimension four and real dimension eight, with $\vec e_x\vec e_y=\vec e_z$, $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$, and central scalar imaginary $i$. An element is $\tilde Q=Q_te_t+\vec Q$ with $Q_\mu\in\mathbb{C}$ and $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The quaternion conjugation is $\tilde Q^{\natural}=Q_t-\vec Q$ and the Hermitian conjugation is $\tilde Q^{*}=\overline{Q_t}-\overline{\vec Q}$; the product is the plain product, with unit $e_t$. The **determinant** is $\det\mathsf{M}_2(\tilde Q)=Q_t^2+B^2$. A **spectral sector** is one of the two groups $B^2\neq0$ or $B^2=0$; a **stratum** is one of the four intersections $\Sigma_{ij}$, with $i=1$ for $\det\mathsf{M}_2(\tilde Q)\neq0$ and $i=0$ for $\det\mathsf{M}_2(\tilde Q)=0$, and $j=1$ for $B^2\neq0$ and $j=0$ for $B^2=0$.

## Definition and Characterisation

**Definition.** The **Non-Radial pair** is

$$
\mathcal S=\{\tilde Q\in\mathbb{B}:B^2=0\}=\{\tilde Q\in\mathbb{B}:\vec Q^2=0\},
$$

the zero set of the square of the vector part. Its complement $\mathbb{B}\setminus\mathcal S=\{B^2\neq0\}$ is the **Radial pair** $\Sigma_{11}\cup\Sigma_{01}$.

**Theorem (five descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $B^2=0$;

(ii) $\vec Q^2=0$;

(iii) the discriminant of the characteristic polynomial vanishes, $\operatorname{disc}p_{\tilde Q}=0$;

(iv) the two eigenvalues of $\tilde Q$ coincide, $\lambda_+=\lambda_-=Q_t$;

(v) the characteristic polynomial is a square, $p_{\tilde Q}(X)=(X-Q_t)^2$.

*Proof.* The identity $\vec Q^2=-B^2e_t$ gives (i)$\iff$(ii). The characteristic polynomial of *The Spectrum of a Biquaternion* is

$$
p_{\tilde Q}(X)=X^2-2Q_tX+Q_t^2+B^2,
$$

of discriminant $-4B^2$ and roots $Q_t\pm iB$; hence (i), (iii), (iv) and (v) are the same equation read in four ways. ∎

**Corollary (the spectral data).** On the sector the eigenvalue is $Q_t$, the trace is $2Q_t$, the determinant is

$$
\det\mathsf{M}_2(\tilde Q)=Q_t^2,
$$

and the spectrum is the single point $\{Q_t\}$: the two roots have merged, so no symmetric function of them can separate them.

**Remark (three readings of one equation).** The equation is **geometric** — the vector part is isotropic, $\vec Q\cdot\vec Q=0$ for the complex dot product of the vector subspace; **algebraic** — the vector part is square-zero, hence nilpotent of index two when it is non-zero; and **spectral** — the discriminant vanishes. The three readings are those of *The Spectrum of a Biquaternion*, §*The Non-Radial Cone*, where the proofs are given; the conditions inside the strata are §*The Conditions inside the Non-Radial Strata* below.

**Remark (a closed cone, not a subspace).** The sector is a complex cone: it is closed under multiplication by scalars, since $B^2$ is homogeneous of degree two. It is not closed under addition, since $\vec e_x+i\vec e_y$ and $\vec e_x-i\vec e_y$ both lie in it while their sum $2\vec e_x$ does not. It is a proper algebraic subset, of empty interior in $\mathbb{B}$.

## The Determinant inside the Sector

**The determinant is not an independent condition on the sector: it is the square of the scalar part.**

**Theorem (the determinant of the image on the sector).** For $\tilde Q\in\mathcal S$,

$$
\det\mathsf{M}_2(\tilde Q)=Q_t^2.
$$

*Proof.* The determinant of the image is $Q_t^2+B^2$, and $B^2=0$ on the sector. ∎

**Corollary (the sector splits by the scalar part).** The scalar part cuts $\mathcal S$ into exactly two halves,

$$
\Sigma_{10}=\mathcal S\setminus\mathcal N=\{Q_t\neq0\},\qquad
\Sigma_{00}=\mathcal S\cap\mathcal N=\{Q_t=0\},
$$

and on the sector the three conditions "$\det\mathsf{M}_2(\tilde Q)\neq0$", "$Q_t\neq0$" and "$\tilde Q$ is invertible with repeated eigenvalue" are equivalent.

*Proof.* By the theorem, $\det\mathsf{M}_2(\tilde Q)=Q_t^2$. A complex square vanishes exactly when its argument does. The last equivalence is the criterion of *Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors*, which identifies $\det\mathsf{M}_2(\tilde Q)\neq0$ with invertibility. ∎

**Corollary (both kinds of element).** The sector contains units and zero divisors. Its unit half is $\Sigma_{10}$; its zero-divisor half is $\Sigma_{00}\setminus\{0\}$, the non-zero nilpotent elements. Hence Non-Radiality is not a form of non-invertibility: every element of $\Sigma_{10}$ is invertible, with inverse

$$
\tilde Q^{-1}=Q_t^{-1}\left(e_t-\frac{\vec Q}{Q_t}\right).
$$

**Remark (the determinant as the squared eigenvalue).** The determinant is the product of the eigenvalues. On the sector the two eigenvalues are equal to $Q_t$, so the product is $Q_t^2$; the identity of the theorem is the spectral reading of that product, not a new constraint.

## The Conditions inside the Non-Radial Strata

**Definition (the conditions).** On $\mathcal S=\{B^2=0\}$ the conditions $\vec Q=0$ and $Q_t=0$ give four cases:
- $\vec Q=0$, $Q_t\neq0$: central elements in $\Sigma_{10}$;
- $\vec Q\neq0$, $Q_t\neq0$: defective elements in $\Sigma_{10}$;
- $\vec Q=0$, $Q_t=0$: the origin in $\Sigma_{00}$;
- $\vec Q\neq0$, $Q_t=0$: defective elements in $\Sigma_{00}$.

The condition $\vec Q=0$ gives the central elements (the vertex $\mathbb{C}e_t$); $\vec Q\neq0$ gives the defective elements. These are conditions inside the two strata $\Sigma_{10}$ and $\Sigma_{00}$, not additional strata.

**Theorem (the cases are exhaustive).** Every element of $\mathcal S$ satisfies exactly one of these four conditions.

*Proof.* Either $\vec Q=0$ or $\vec Q\neq0$; in the second case either $Q_t=0$ or $Q_t\neq0$, and $Q_t$ determines the stratum $\Sigma_{10}$ or $\Sigma_{00}$. ∎

**Theorem (the normal forms).** The four cases have the following normal forms and invariants; $m_{\tilde Q}$ is the minimal polynomial and $L_{\tilde Q}$ is left multiplication.

| condition | stratum | normal form | $m_{\tilde Q}$ | $\operatorname{rank}L_{\tilde Q}$ | centraliser | $\det\mathsf{M}_2$ |
|---|---|---|---|---|---|---|
| $\vec Q=0$, $Q_t\neq0$ | $\Sigma_{10}$ | $Q_te_t$ | $X-Q_t$ | $4$ | $\mathbb{B}$ | $Q_t^2$ |
| $\vec Q\neq0$, $Q_t\neq0$ | $\Sigma_{10}$ | $Q_t(e_t+\vec Q_{\mathrm{nil}})$, $\vec Q_{\mathrm{nil}}=\vec Q/Q_t$ | $(X-Q_t)^2$ | $4$ | $\mathbb{C}[\vec Q]$ | $Q_t^2$ |
| $\vec Q=0$, $Q_t=0$ | $\Sigma_{00}$ | $0$ | $X$ | $0$ | $\mathbb{B}$ | $0$ |
| $\vec Q\neq0$, $Q_t=0$ | $\Sigma_{00}$ | $\vec Q$, with $\vec Q^2=0$ | $X^2$ | $2$ | $\mathbb{C}[\vec Q]$ | $0$ |

*Proof.* If $\vec Q=0$ the element is central, with the stated minimal polynomial, and left multiplication is $Q_t\,\mathrm{id}$, of rank $4$, or zero at the origin. If $\vec Q\neq0$ then $\vec Q^2=0$, so $\tilde Q-Q_te_t$ is non-zero with square zero; the minimal polynomial is $(X-Q_t)^2$ and the centraliser is that of $\vec Q$, the dual numbers $\mathbb{C}[\vec Q]=\{ae_t+b\vec Q\}$, of complex dimension two. If $Q_t=0$ the element is a non-zero square-zero element, with minimal polynomial $X^2$; if $Q_t\neq0$, $u=e_t+\vec Q_{\mathrm{nil}}$ is unipotent, so $\tilde Q=Q_tu$ is invertible with inverse $Q_t^{-1}(e_t-\vec Q_{\mathrm{nil}})$. Left multiplication by a non-zero square-zero element has image contained in its kernel, and both spaces have complex dimension two, so the rank is two; on the invertibles the rank is four. ∎

**Corollary (the spectral behaviour).** The spectral data are collected in the table.

| condition | stratum | spectrum | spectral decomposition | eigenspace | eigenbasis | Jordan basis |
|---|---|---|---|---|---|---|
| $\vec Q=0$ | $\Sigma_{10}$ if $Q_t\neq0$, $\Sigma_{00}$ if $Q_t=0$ | $\{Q_t\}$ | one term, unique | $\mathbb{B}$, of dimension $4$ | every basis | every basis, four blocks $J_1(Q_t)$ |
| $\vec Q\neq0$ | $\Sigma_{10}$ if $Q_t\neq0$, $\Sigma_{00}$ if $Q_t=0$ | $\{Q_t\}$ | none | $\ker L_{\vec Q}$, of dimension $2$ | none | chosen, two blocks $J_2(Q_t)$ |

*Proof.* A two-term spectral decomposition needs two non-trivial orthogonal idempotents commuting with $\tilde Q$. On the defective condition $\vec Q\neq0$ the centraliser is the dual numbers, whose only solutions of $p^2=p$ are $0$ and $e_t$ and which has no potency idempotent; on the central condition $\vec Q=0$ the element is central, and the canonical one-term writing is the only decomposition. The eigenspace is $\ker L_{\tilde Q}=\ker L_{\vec Q}$, which is all of $\mathbb{B}$ when $\vec Q=0$ and has dimension two when $\vec Q\neq0$, by the rank computation of the preceding theorem. The Jordan column is the construction of §*The Jordan Basis* on the defective condition, and the trivial case when $\vec Q=0$. ∎

**Proposition (similarity).** Under the inner automorphisms of $\mathbb{B}$ the orbits are indexed by the condition and the scalar part: the central elements have one orbit for each $Q_t\in\mathbb{C}$ (with the origin its own orbit), the elements with $\vec Q\neq0$ and $Q_t\neq0$ have one orbit for each $Q_t\in\mathbb{C}^\times$, and the elements with $\vec Q\neq0$ and $Q_t=0$ form a single orbit.

*Proof.* The scalar part is invariant under every automorphism, since automorphisms fix the centre. When $\vec Q=0$ the element is central, so its orbit is a point. When $\vec Q\neq0$ and $Q_t\neq0$, $\tilde Q=Q_t(e_t+\vec Q_{\mathrm{nil}})$ with $\vec Q_{\mathrm{nil}}^2=0$ and $\vec Q_{\mathrm{nil}}\neq0$; the group $\mathrm{PGL}_2(\mathbb{C})$ acts transitively on the non-zero square-zero elements, by the matrix picture below, so all such elements with the same $Q_t$ are conjugate. The same argument applies with $Q_t=0$; the origin is fixed. ∎

**Remark (conditions and the two Non-Radial strata).** The determinant split and the condition split do not agree on the non-radial cone. The condition $\vec Q=0$ straddles the two strata: the origin lies in $\Sigma_{00}$, while every other central element $Q_te_t$, $Q_t\neq0$, lies in $\Sigma_{10}$. The defective condition with $Q_t\neq0$ is exactly $\Sigma_{10}\setminus\mathbb{C}^\times e_t$, and the defective condition with $Q_t=0$ is exactly $\Sigma_{00}\setminus\{0\}$. Thus

$$
\Sigma_{10}=\mathbb{C}^\times e_t\sqcup\{\vec Q\neq0,\ Q_t\neq0\},\qquad
\Sigma_{00}=\{0\}\sqcup\{\vec Q\neq0,\ Q_t=0\}.
$$

## Geometry

**Theorem (the sector as a product).** Let $C=\{\vec Q\in\mathbb{B}_{V}:\vec Q^2=0\}$ be the isotropic cone of the vector subspace. Then

$$
\mathcal S=\mathbb{C}e_t\times C.
$$

The sector is a complex algebraic cone of complex dimension $3$ and real dimension $6$. Its singular locus is the whole central line $\mathbb{C}e_t$; off that line it is a smooth hypersurface of $\mathbb{B}$.

*Proof.* The equation $B^2=0$ involves no $Q_t$, so the sector is the product of the central line and $C$. It is one complex equation in four complex variables, homogeneous of degree two, so its complex dimension is $3$ and its real dimension is $6$, away from the locus where the equation is singular. The gradient of $B^2$ with respect to $(Q_t,Q_x,Q_y,Q_z)$ is

$$
(0,\,2Q_x,\,2Q_y,\,2Q_z),
$$

which vanishes exactly when $\vec Q=0$. Off the central line the gradient is non-zero, and the sector is a smooth hypersurface; on the line the cone is $\mathbb{C}e_t\times C$ with $C$ singular at its apex, and the product is singular along the whole line. ∎

**Proposition (connectedness).** The sector is connected and path-connected. So are its two halves $\Sigma_{10}$ and $\Sigma_{00}$.

*Proof.* The isotropic cone $C$ of $\mathbb{C}^3$ is the affine cone over the smooth conic $Q_x^2+Q_y^2+Q_z^2=0$ of $\mathbb{P}^2$, which is isomorphic to $\mathbb{P}^1$; a cone over a connected projective variety, with the apex adjoined, is connected and path-connected. A product of connected sets is connected, and $\Sigma_{10}=\{Q_t\neq0\}\times C$ and $\Sigma_{00}=\{0\}\times C$ are connected for the same reason. ∎

**The isotropic line and the flag.** Let $(\vec X,\vec Y)=X_xY_x+X_yY_y+X_zY_z$ be the symmetric form of the vector subspace, so that $(\vec Q,\vec Q)=B^2$. Off the sector the line $\mathbb{C}\vec Q$ is non-isotropic and $\mathbb{C}^3=\mathbb{C}\vec Q\oplus\vec Q^{\perp}$ is a direct sum of non-degenerate summands. On the sector, for $\vec Q\neq0$, the line is isotropic and $\vec Q\in\vec Q^{\perp}$, so $\mathbb{C}\vec Q+\vec Q^{\perp}=\vec Q^{\perp}$ and the sum is not direct. No complement of the line is determined by $\vec Q$: the canonical objects are the line, the plane $\vec Q^{\perp}$ that contains it, and the flag

$$
0\subset\mathbb{C}\vec Q\subset\vec Q^{\perp}\subset\mathbb{C}^3.
$$

On the algebra the same failure appears as $\operatorname{im}L_{\vec Q}\subseteq\ker L_{\vec Q}$ with equal dimensions, hence equality, and the canonical flag

$$
0\subset\mathbb{C}\vec Q\subset\ker L_{\vec Q}=\operatorname{im}L_{\vec Q}\subset\mathbb{B}.
$$

A Jordan basis of $L_{\vec Q}$ needs two vectors outside the kernel whose images span it; the quotient $\mathbb{B}/\ker L_{\vec Q}$ is two-dimensional, but no splitting of it is determined by $\vec Q$ alone. This is the structural reason the eigenbasis fails on the defective part: the isotropic line admits no canonical complement, so there is no spectral second direction. The obstruction is not removed by the product; §*The Frame on the Sector* records the choice that replaces it.

## The Matrix Picture

Under $\mathsf{M}_2$ of *$M_2(\mathbb{C})$ Pauli Representation* the sector becomes the set of matrices whose two eigenvalues coincide. The characteristic polynomial is $(X-Q_t)^2$, the trace is $2Q_t$ and the determinant is $Q_t^2$. The Jordan form is determined by the minimal polynomial:

| condition | stratum | $\mathsf{M}_2(\tilde Q)$ | Jordan form | rank |
|---|---|---|---|---|
| $\vec Q=0$, $Q_t\neq0$ | $\Sigma_{10}$ | $Q_t\mathrm{I}_2$ | $Q_t\mathrm{I}_2$ | $2$ |
| $\vec Q\neq0$, $Q_t\neq0$ | $\Sigma_{10}$ | $Q_t(\mathrm{I}_2+N)$, $N^2=0$, $N\neq0$ | $J_2(Q_t)$ | $2$ |
| $\vec Q=0$, $Q_t=0$ | $\Sigma_{00}$ | $0$ | $0$ | $0$ |
| $\vec Q\neq0$, $Q_t=0$ | $\Sigma_{00}$ | a non-zero matrix of square zero | $J_2(0)$ | $1$ |

**Proposition (diagonalisability).** An element of the non-radial cone is diagonalisable exactly when $\vec Q=0$. Off that line the minimal polynomial is $(X-Q_t)^2$, of degree two, while the characteristic polynomial has the same two roots; the matrix is a single Jordan block.

**Remark (not a determinantal variety).** The null cone is the determinantal variety of rank at most one, so the rank is a complete invariant of it. The Non-Radial pair is not of that kind: it contains matrices of rank two (the invertibles of $\Sigma_{10}$), of rank one (the nilpotents) and of rank zero (the origin). Its defining equation is the discriminant, not a rank condition, and its conditions are distinguished by the minimal polynomial and the scalar part rather than by the rank alone.

## The Frame on the Sector

**The flag is canonical; the frame is not. The idempotents that split the flag are chosen, and the Jordan form does not depend on the choice.**

### The Obstruction

The vector part is isotropic, $(\vec Q,\vec Q)=B^2=0$, so $\vec Q\in\vec Q^{\perp}$ and the line $\mathbb{C}\vec Q$ lies in its own orthogonal plane. On the algebra,

$$
\operatorname{im}L_{\vec Q}=\ker L_{\vec Q}=\vec Q\mathbb{B},
$$

of complex dimension two: the image is the kernel, and the quotient $\mathbb{B}/\ker L_{\vec Q}$ has no canonical splitting. The Radial construction escapes this by the root, a pure square root of $e_t$; the root does not exist at $B=0$.

### The Chosen Frame

A **frame adapted to $\vec Q$** is a complete orthogonal pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ with

$$
\tilde\Pi_{\mathrm{id},++}\vec Q=\vec Q,\qquad \vec Q\tilde\Pi_{\mathrm{id},--}=\vec Q,\qquad \tilde\Pi_{\mathrm{id},--}\vec Q=\vec Q\tilde\Pi_{\mathrm{id},++}=0.
$$

Such a pair exists: choose a complement of $\mathbb{C}\vec Q$ in $\ker L_{\vec Q}$, let $\tilde\Pi_{\mathrm{id},++}$ be the projection onto $\mathbb{C}\vec Q$ along that complement, and put $\tilde\Pi_{\mathrm{id},--}=e_t-\tilde\Pi_{\mathrm{id},++}$.

**Proposition.** Every adapted pair is complete and orthogonal, and $\vec Q\in\mathbb{B}_{+-}$.

*Proof.* The identities give $\tilde\Pi_{\mathrm{id},++}\vec Q=\vec Q$ and $\tilde\Pi_{\mathrm{id},--}\vec Q=0$, so $\vec Q=\tilde\Pi_{\mathrm{id},++}\vec Q\tilde\Pi_{\mathrm{id},--}$ lies in the corner $\mathbb{B}_{+-}$; completeness and orthogonality are the definition of the pair. ∎

**Remark (the choice is real).** The complement is not determined by $\vec Q$: two complements differ by a linear map from $\mathbb{C}\vec Q$ to the complement, and the idempotents differ by the affine family $\tilde\Pi_{\mathrm{id},++}(b)=\tilde\Pi_{\mathrm{id},++} + b\vec Q$, $b\in\mathbb{C}$, with $\tilde\Pi_{\mathrm{id},--}(b)=e_t-\tilde\Pi_{\mathrm{id},++}(b)$. The Jordan form below is independent of $b$; the frame is not. No canonical value of $b$ is claimed for the product alone. The definite Hermitian form selects one, and it is constructed in the next subsection.

**Remark (not a limit).** The idempotents are not the limits of the Radial spectral idempotents $(e_t\pm\vec{Ζ})/2$, which diverge as $B\to0$. They are a new pair, attached to the flag of $\vec Q$ and to the chosen complement. In Peirce terms the pair is not in the centraliser: the centraliser is the dual numbers $\mathbb C[\vec Q]$, whose only idempotents are $0$ and $e_t$. The root of the pair is $\tilde\zeta=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$, and the admissibility condition is $\tilde\zeta\vec Q=\vec Q$, $\vec Q\tilde\zeta=-\vec Q$ (see *The Spectral Bases as Peirce Bases*).

### The Canonical Frame

**The definite Hermitian form selects one value of $b$.** The form is $\langle X,Y\rangle_*=\operatorname{Sc}(XY^*)$ of *Product and Form Conventions*, §*The Form Convention*, and $\langle\vec Q\rangle_*=\sum\lvert Q_k\rvert^2>0$ on the sector off the central line.

**Theorem (the canonical pair).** Put $\vec\Pi_{\mathrm{nil},+-}=\vec Q$ and

$$
\tilde\Pi_{\mathrm{id},++}=\frac{\vec Q\vec Q^*}{2\langle\vec Q\rangle_*},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{\vec Q^*\vec Q}{2\langle\vec Q\rangle_*},\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac{\vec Q^*}{2\langle\vec Q\rangle_*}.
$$

Then $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are the **support idempotents**: Hermitian idempotents with $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$, $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$, and

$$
\tilde\Pi_{\mathrm{id},++}\vec Q=\vec Q,\qquad
\vec Q\tilde\Pi_{\mathrm{id},--}=\vec Q,\qquad
\vec Q\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec Q=\tilde\Pi_{\mathrm{id},--}.
$$

*Proof.* In the fixed model $Q=\mathsf M_2(\vec Q)$ is a rank-one nilpotent with singular value $s=\sqrt{2\langle\vec Q\rangle_*}$, so $Q=suv^\dagger$ with $u,v$ orthonormal. The Frobenius norm gives $s^2=2\operatorname{Sc}(Q^\dagger Q)=2\langle\vec Q\rangle_*$. The four elements are the images of $uu^\dagger$, $suv^\dagger$, $s^{-1}vu^\dagger$ and $vv^\dagger$, and the identities are the matrix-unit identities. ∎

**Corollary (uniqueness).** The canonical pair is the value $b=0$ of the affine family. Every adapted pair is $\tilde\Pi_{\mathrm{id},++}(b)=\tilde\Pi_{\mathrm{id},++} + b\vec Q$ with $\tilde\Pi_{\mathrm{id},--}(b)=\tilde\Pi_{\mathrm{id},--} - b\vec Q$, and the pair is Hermitian exactly when $b=0$.

*Proof.* If $\tilde\Pi_{\mathrm{id},++}(b)$ is Hermitian, then $\bar b\vec Q^*=b\vec Q$. If $b\neq0$, then $\vec Q^*=\mu\vec Q$ with $\lvert\mu\rvert=1$, hence $\vec Q^*\vec Q=\mu\vec Q^2=0$, contrary to $\vec Q^*\vec Q$ being a nonzero projection. Hence $b=0$. ∎

**Remark (the matrix form).** The pair is the SVD frame of the nilpotent. The Jordanising matrix, its determinant and its freedom are in *The Jordan Basis of a Non-Radial Biquaternion*.

## The Corners and the Two Mixed Generators

**The two idempotents split the algebra into four one-dimensional corners, as in the Radial case. The mixed corners carry the two generators of the chain.**

### The Spectral Corners

**Definition (corners).** For $s,t\in\{+,-\}$ put

$$
\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}=\{\tilde Q_2:\ \tilde\Pi_{\mathrm{id},s}\tilde Q_2=\tilde Q_2,\ \tilde Q_2\tilde\Pi_{\mathrm{id},t}=\tilde Q_2\}.
$$

The corner rule is

$$
\mathbb{B}_{st}\mathbb{B}_{uv}\subseteq\delta_{tu}\mathbb{B}_{sv}.
$$

Each corner is a complex line, and the direct sum is the algebra:

$$
\mathbb{B}=\mathbb{B}_{++}\oplus\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}\oplus\mathbb{B}_{--}.
$$

The diagonal corners are spanned by the idempotents,

$$
\mathbb{B}_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++},\qquad
\mathbb{B}_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--},
$$

and the mixed corners by the generators of the next subsection,

$$
\mathbb{B}_{+-}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-},\qquad
\mathbb{B}_{-+}=\mathbb{C}\vec\Pi_{\mathrm{nil},-+}.
$$

The proposition of the preceding section places the vector part in the first mixed corner: $\tilde\Pi_{\mathrm{id},++}\vec Q=\vec Q$ and $\vec Q\tilde\Pi_{\mathrm{id},--}=\vec Q$, so $\vec Q\in\mathbb{B}_{+-}$. The four corner lines together with the two mixed generators form the Peirce basis of the chosen pair (*The Spectral Bases as Peirce Bases*).

### The Two Mixed Generators

**Definition (the pair).** Put $\vec\Pi_{\mathrm{nil},+-}=\vec Q$. Left multiplication by $\vec Q$ is an isomorphism from $\mathbb{B}_{-+}$ onto $\mathbb{B}_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}$, so there is a unique $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$ with $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$.

**Theorem (the pair).** The two elements satisfy

$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},-+}^2=0,
,\qquad 
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}^2=0,
$$

and they are the unique pair with these properties and with $\vec\Pi_{\mathrm{nil},+-}=\vec Q$.

*Proof.* The products are the proposition, and the square of $\vec\Pi_{\mathrm{nil},+-}$ is $\vec Q^2=0$. The square of $\vec\Pi_{\mathrm{nil},-+}$ vanishes because the star preserves the cone. For uniqueness, let $\vec Q_{\mathrm{nil}}$ lie in $\mathbb{B}_{-+}$ with $\vec Q\vec Q_{\mathrm{nil}}=\tilde\Pi_{\mathrm{id},++}$. Then $\vec Q(\vec Q_{\mathrm{nil}}-\vec\Pi_{\mathrm{nil},-+})=0$, and the difference lies in the corner. Left multiplication by $\vec Q$ is injective on $\mathbb{B}_{-+}$: it sends the generator $\vec\Pi_{\mathrm{nil},-+}$ to $\tilde\Pi_{\mathrm{id},++}\neq0$, and a non-zero linear map between lines is injective. Hence $\vec Q_{\mathrm{nil}}=\vec\Pi_{\mathrm{nil},-+}$. ∎

**Remark (the scale is fixed by the element).** In the Radial case the admissible pair is determined only up to the reciprocal rescaling $\vec\Pi_{\mathrm{nil},-+}\mapsto\mu\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},+-}\mapsto\mu^{-1}\vec\Pi_{\mathrm{nil},+-}$. The rescaling is still an automorphism of the pair here, but only one representative has $\vec\Pi_{\mathrm{nil},+-}=\vec Q$. The condition that the element itself be a basis vector, $\tilde Q=Q_te_t+1\cdot\vec\Pi_{\mathrm{nil},+-}$, fixes $\mu=1$. The normalisation is the one of the Jordan block: the superdiagonal entry is one.

## The Jordan Basis

**With the pair fixed, the four vectors are a basis, and the two multiplications are Jordan blocks.**

### The Basis and the Left Action

**Definition (the Jordan basis).** For a Non-Radial ($B^2=0$) $\tilde Q$ with $\vec Q\neq0$, the **Jordan basis** is

$$
\mathcal{J}(\tilde Q)=(\vec\Pi_{\mathrm{nil},+-},\ \tilde\Pi_{\mathrm{id},--},\ \tilde\Pi_{\mathrm{id},++},\ \vec\Pi_{\mathrm{nil},-+}).
$$

The vectors are listed chain by chain. The corner order, used for the multiplication table and for the coordinate model, is the same four vectors in the order $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$. The four vectors are determined by the frame; their corner labels are canonical, and the order of the two chains is a convention. They are the Peirce basis of the chosen pair in the normalisation $\vec\Pi_{\mathrm{nil},+-}=\vec Q$, so the coefficient matrix of $\tilde Q$ is the single block $J_2(Q_t)$.

**Theorem (basis and Jordan form).** The four vectors are non-zero and lie in the four corners, in the corner order $\mathbb{B}_{++},\mathbb{B}_{+-},\mathbb{B}_{-+},\mathbb{B}_{--}$ respectively. They form a basis of $\mathbb{B}$. Put

$$
J_2(Q_t)=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}.
$$

In the order of the definition,

$$
L_{\tilde Q}=\operatorname{diag}\bigl(J_2(Q_t),J_2(Q_t)\bigr).
$$

In the corner order the matrix is

$$
L_{\tilde Q}=
\begin{pmatrix}
Q_t&0&1&0\\
0&Q_t&0&1\\
0&0&Q_t&0\\
0&0&0&Q_t
\end{pmatrix}.
$$

*Proof.* The corners are lines and their direct sum is $\mathbb{B}$, so one non-zero vector in each forms a basis. The actions are

$$
\tilde Q\tilde\Pi_{\mathrm{id},++}=Q_t\tilde\Pi_{\mathrm{id},++},\qquad
\tilde Q\vec\Pi_{\mathrm{nil},+-}=Q_t\vec\Pi_{\mathrm{nil},+-},
$$

$$
\tilde Q\tilde\Pi_{\mathrm{id},--}=Q_t\tilde\Pi_{\mathrm{id},--}+\vec\Pi_{\mathrm{nil},+-},\qquad
\tilde Q\vec\Pi_{\mathrm{nil},-+}=Q_t\vec\Pi_{\mathrm{nil},-+}+\tilde\Pi_{\mathrm{id},++}.
$$

The first pair is diagonal, and the second pair gives the superdiagonal entry one in each chain. ∎

The multiplication of the four basis vectors is the table. The row is the left factor and the column is the right factor.

| product | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $0$ | $0$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $0$ | $0$ | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ |
| $\vec\Pi_{\mathrm{nil},-+}$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ | $0$ | $0$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $0$ | $0$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ |

The table is the one of the eigenbasis, unchanged: in both cases the four vectors are the matrix units. What changes is the element expanded in the basis, not the multiplication of the basis.

### The Right Action

**Theorem (the right action).** In the order of the definition,

$$
R_{\tilde Q}=
\begin{pmatrix}
Q_t&0&1&0\\
0&Q_t&0&1\\
0&0&Q_t&0\\
0&0&0&Q_t
\end{pmatrix}.
$$

In the order $(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--},\vec\Pi_{\mathrm{nil},-+})$ it is $\operatorname{diag}(J_2(Q_t),J_2(Q_t))$.

*Proof.* The actions are

$$
\tilde\Pi_{\mathrm{id},++}\tilde Q=Q_t\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-},\qquad
\vec\Pi_{\mathrm{nil},+-}\tilde Q=Q_t\vec\Pi_{\mathrm{nil},+-},
$$

$$
\vec\Pi_{\mathrm{nil},-+}\tilde Q=Q_t\vec\Pi_{\mathrm{nil},-+}+\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},--}\tilde Q=Q_t\tilde\Pi_{\mathrm{id},--}.
$$

The two chains are $(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},++})$ and $(\tilde\Pi_{\mathrm{id},--},\vec\Pi_{\mathrm{nil},-+})$. ∎

**Remark (no simultaneous Jordan basis).** If one basis put both $L_{\tilde Q}$ and $R_{\tilde Q}$ in Jordan form, both would be $\operatorname{diag}(J_2(Q_t),J_2(Q_t))$, since the Jordan form of a single eigenvalue with two blocks of size two is unique, hence $L_{\tilde Q}=R_{\tilde Q}$. But $L_{\tilde Q}\tilde\Pi_{\mathrm{id},++}=Q_t\tilde\Pi_{\mathrm{id},++}$ while $R_{\tilde Q}\tilde\Pi_{\mathrm{id},++}=Q_t\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}$. The two actions have different chain pairings and no common Jordan form.

### The 2×2 Matrix Model

Assign the four vectors, in the corner order, to the matrix units by

$$
\mathsf M_2^{\tilde Q}(\tilde\Pi_{\mathrm{id},++})=E_{11},\quad
\mathsf M_2^{\tilde Q}(\vec\Pi_{\mathrm{nil},+-})=E_{12},\quad
\mathsf M_2^{\tilde Q}(\vec\Pi_{\mathrm{nil},-+})=E_{21},\quad
\mathsf M_2^{\tilde Q}(\tilde\Pi_{\mathrm{id},--})=E_{22}.
$$

The assignment is an algebra isomorphism onto $M_2(\mathbb{C})$, because the table above is the matrix-unit table. In it,

$$
\mathsf M_2^{\tilde Q}(\tilde Q)=J_2(Q_t),
$$

and left and right multiplication by $\tilde Q$ become left and right multiplication by $J_2(Q_t)$ on $2\times2$ matrices. The coordinate matrix of a general element is

$$
\mathsf M_2^{\tilde Q}(\tilde X)=\begin{pmatrix}X_{11}&X_{12}\\X_{21}&X_{22}\end{pmatrix}.
$$

## Expansion of Every Biquaternion

**The Jordan basis is a coordinate system: every element has one expansion, and the coordinates multiply as matrices.**

**Theorem (expansion).** Every $\tilde X\in\mathbb{B}$ has a unique expansion

$$
\tilde X=X_{11}\tilde\Pi_{\mathrm{id},++}+X_{12}\vec\Pi_{\mathrm{nil},+-}+X_{21}\vec\Pi_{\mathrm{nil},-+}+X_{22}\tilde\Pi_{\mathrm{id},--},
$$

and the map $\tilde X\mapsto\mathsf M_2^{\tilde Q}(\tilde X)$ is an algebra isomorphism onto $M_2(\mathbb{C})$.

*Proof.* The four vectors are a basis, and the products are the table of $\mathsf M_2^{\tilde Q}$. ∎

**Corollary (the centraliser).** The matrices commuting with $J_2(Q_t)$ are the upper triangular Toeplitz matrices $\begin{pmatrix}a&b\\0&a\end{pmatrix}$. Hence the centraliser of $\tilde Q$ is $\mathbb{C}[\tilde Q]=\{ae_t+b\vec Q\}$, the dual numbers, of complex dimension two, with maximal ideal $\mathbb{C}\vec Q$ and only the idempotents $0$ and $e_t$.

*Proof.* A direct computation gives $c=0$ and $d=a$ for a matrix $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ commuting with $J_2(Q_t)$. The coordinate matrix of $ae_t+b\vec Q$ is $aI+bE_{12}$. ∎

**Corollary (the trace).** $\operatorname{tr}\mathsf M_2(\tilde X)=X_{11}+X_{22}$.

*Proof.* The trace is twice the scalar part, and the scalar part of the expansion is $(X_{11}+X_{22})/2$. ∎

### A Worked Example

Take

$$
\tilde Q=e_t+\vec e_x+i\vec e_y.
$$

Then $Q_t=1$, $\vec Q=\vec e_x+i\vec e_y$, $\vec Q^2=0$. The adapted frame is

$$
\tilde\Pi_{\mathrm{id},++}=\frac12(e_t+i\vec e_z),\qquad
\tilde\Pi_{\mathrm{id},--}=\frac12(e_t-i\vec e_z),
$$

$$
\vec\Pi_{\mathrm{nil},+-}=\vec e_x+i\vec e_y,\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac14(-\vec e_x+i\vec e_y).
$$

The checks are

$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},
$$

and

$$
\tilde Q=\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--}.
$$

In the chain order $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$,

$$
L_{\tilde Q}=\operatorname{diag}\left(\begin{pmatrix}1&1\\0&1\end{pmatrix},\begin{pmatrix}1&1\\0&1\end{pmatrix}\right),
$$

and in the coordinate model $\mathsf M_2^{\tilde Q}(\tilde Q)=\begin{pmatrix}1&1\\0&1\end{pmatrix}$.

### Change of Element

**Proposition (the affine family).** Let $\tilde Q=Q_te_t+\vec Q$ with $\vec Q^2=0$ and $\vec Q\neq0$, let $b\in\mathbb{C}$ and $a\in\mathbb{C}^\times$.

1. $\tilde Q+be_t$ has the same vector part, hence the same basis $\mathcal{J}(\tilde Q)$, and $\mathsf M_2^{\tilde Q}(\tilde Q+be_t)=J_2(Q_t+b)$.
2. The Jordan basis of $a\tilde Q$ is obtained from $\mathcal{J}(\tilde Q)$ by

$$
\tilde\Pi_{\mathrm{id},++}\longmapsto\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},+-}\longmapsto a\vec\Pi_{\mathrm{nil},+-},\qquad
\vec\Pi_{\mathrm{nil},-+}\longmapsto a^{-1}\vec\Pi_{\mathrm{nil},-+},
,\qquad 
\tilde\Pi_{\mathrm{id},--}\longmapsto\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}\longmapsto a\vec\Pi_{\mathrm{nil},+-},\qquad
\vec\Pi_{\mathrm{nil},-+}\longmapsto a^{-1}\vec\Pi_{\mathrm{nil},-+},
$$

and $\mathsf M_2^{\tilde Q}(a\tilde Q)=J_2(aQ_t)$.

*Proof.* The vector part of $\tilde Q+be_t$ is $\vec Q$. For $a\tilde Q$ the vector part is $a\vec Q$; the flag is unchanged, so the idempotents are unchanged and the generators scale as stated. In the rescaled basis the element is $aQ_te_t+a\vec\Pi_{\mathrm{nil},+-}$, whose coefficient on $\vec\Pi_{\mathrm{nil},+-}'$ is one, so its matrix is $J_2(aQ_t)$. ∎

## The Frame Attached to the Vector Part

**The idempotents see the complex line of the vector part. The chain vectors see the vector itself, with the scale fixed by the normal form.**

**Proposition (dependence).** Let $\lambda\in\mathbb{C}^\times$.

1. The idempotents are unchanged under $\vec Q\mapsto\lambda\vec Q$: $\tilde\Pi_{\mathrm{id},++}(\lambda\vec Q)=\tilde\Pi_{\mathrm{id},++}(\vec Q),\quad \tilde\Pi_{\mathrm{id},--}(\lambda\vec Q)=\tilde\Pi_{\mathrm{id},--}(\vec Q)$.
2. The generators are homogeneous of degrees $\pm1$:

$$
\vec\Pi_{\mathrm{nil},+-}(\lambda\vec Q)=\lambda\vec\Pi_{\mathrm{nil},+-}(\vec Q),\qquad
\vec\Pi_{\mathrm{nil},-+}(\lambda\vec Q)=\lambda^{-1}\vec\Pi_{\mathrm{nil},-+}(\vec Q).
$$

*Proof.* The line $\mathbb{C}\vec Q$ and the chosen complement are unchanged, so the idempotents are unchanged. The generator $\vec\Pi_{\mathrm{nil},+-}=\vec Q$ scales by $\lambda$, and the relation $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ forces $\vec\Pi_{\mathrm{nil},-+}$ to scale by $\lambda^{-1}$. ∎

**Remark (comparison with the eigenbasis).** The eigenbasis of the Radial pair is attached to the direction $[\vec Q]\in\mathbb{P}^2$; the eigenvalues move affinely with the element and the basis does not move. Here the idempotents are attached to the direction, and the two chain vectors are not: the chain carries the scale of the vector part. The price of the normal form $J_2$ is that its superdiagonal entry one is a scale, and that scale is the scale of $\vec Q$.

**Proposition (equivariance).** Let $S\in\mathbb{B}^\times$ with $S^*=S^{-1}$. Then

$$
\mathcal{J}(S\tilde QS^{-1})=S\,\mathcal{J}(\tilde Q)\,S^{-1}.
$$

A general inner automorphism need not preserve the chosen frame, and the image of a Jordan basis is then a Jordan basis, but not the same one.

*Proof.* The conjugation preserves the product, the unit, the trace and the star, hence the flag and the formulas of the construction. ∎

**Remark (the boundary).** The construction is defined on $\mathcal S\setminus\mathbb{C}e_t$; on the central line the vector part vanishes, the flag collapses, and no adapted frame is distinguished. On that line $\tilde Q=Q_te_t$, every basis is admissible and none is selected; the Jordan type is four blocks $J_1(Q_t)$, and at the origin $L_{\tilde Q}=0$.

## The Spinor Spaces and the Two Sides

**The two minimal left ideals are the two Jordan blocks of the left action, and the right action distinguishes them only partly.**

The general statement is in *The Polarized Module of the Biquaternion Algebra*, §*The Left Action on a Couple*: the four basis vectors split into the couples, and left multiplication acts on each couple by the same matrix. Here that matrix is $J_2(Q_t)$, so each couple is a single Jordan chain. The eigenline in $\mathcal{C}_+$ is $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ and the eigenline in $\mathcal{C}_-$ is $\mathbb{C}\vec\Pi_{\mathrm{nil},+-}=\mathbb{C}\vec Q$; the two lines span the two-dimensional eigenspace.

**Definition (the spinor spaces).** Put $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$, the two spinor carriers, here the two minimal left ideals.

**Proposition (the splitting).** $S_+=\operatorname{span}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\}$ and $S_-=\operatorname{span}\{\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}\}$, and $\mathbb{B}=S_+\oplus S_-$.

*Proof.* The products of the table give $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+}$, and $\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$; the other side is the same. ∎

**Theorem (the actions on the spinor spaces).** Each $S_\pm$ is invariant under $L_{\tilde Q}$, and $L_{\tilde Q}$ acts on each as one Jordan block $J_2(Q_t)$. The right action preserves $S_-$ and is scalar there, $R_{\tilde Q}|_{S_-}=Q_t\,\mathrm{id}$, but it does not preserve $S_+$:

$$
R_{\tilde Q}(\tilde\Pi_{\mathrm{id},++})=Q_t\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-},\qquad
R_{\tilde Q}(\vec\Pi_{\mathrm{nil},-+})=Q_t\vec\Pi_{\mathrm{nil},-+}+\tilde\Pi_{\mathrm{id},--}.
$$

In particular the two spinor copies are the two blocks of the left action, and the right action mixes $S_+$ into $S_++S_-$.

*Proof.* The left action is the theorem of §*The Basis and the Left Action* read on the two chains $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ and $(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$. The right action is computed in the table. ∎

**Remark (why the two copies are not two values).** The index $\pm$ of $S_\pm$ is a copy index: the two spaces are isomorphic, and no left multiplication tells them apart. A sector does not grade this pair either, since the theorem shows that $R_{\tilde Q}$ carries $S_+$ into $S_++S_-$ and is scalar only on $S_-$; a right multiplier therefore does not preserve the two copies. The pair is not the operator chirality of *Operator Chirality on the Biquaternion Algebra*: the label there is the side on which an operator multiplies, and the two values of a sector are its two eigenspaces on a carrier, which are not these two copies.

The four labels are collected in the table.

| vector | corner | left ideal | $L_{\tilde Q}$ | $R_{\tilde Q}$ |
|---|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\mathbb{B}_{++}$ | $S_+$ | $Q_t\tilde\Pi_{\mathrm{id},++}$ | $Q_t\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $\mathbb{B}_{+-}$ | $S_-$ | $Q_t\vec\Pi_{\mathrm{nil},+-}$ | $Q_t\vec\Pi_{\mathrm{nil},+-}$ |
| $\vec\Pi_{\mathrm{nil},-+}$ | $\mathbb{B}_{-+}$ | $S_+$ | $Q_t\vec\Pi_{\mathrm{nil},-+}+\tilde\Pi_{\mathrm{id},++}$ | $Q_t\vec\Pi_{\mathrm{nil},-+}+\tilde\Pi_{\mathrm{id},--}$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $\mathbb{B}_{--}$ | $S_-$ | $Q_t\tilde\Pi_{\mathrm{id},--}+\vec\Pi_{\mathrm{nil},+-}$ | $Q_t\tilde\Pi_{\mathrm{id},--}$ |

**Remark (the corner index).** In the Radial case right multiplication is scalar on each $S_\pm$, and the corner index is a right-multiplication label. Here it is not: $S_-$ is an eigenspace of $R_{\tilde Q}$, but $S_+$ is not invariant, and its image carries a $Q_t$ part in $S_+$ and a nilpotent part in $S_-$. The corner index survives as the label of the two minimal left ideals and of the two blocks of the left action.

## Multiplication, Inversion, and the Exponential

**The sector is a cone, but it is not a subalgebra.**

**Proposition (scalars and inverses).** The sector is closed under multiplication by complex scalars. Its unit half $\Sigma_{10}$ is closed under inversion, with the inverse of the corollary of §*The Norm inside the Sector*, and the inverse of a unipotent is unipotent.

*Proof.* $B^2(\lambda\tilde Q)=\lambda^2B^2(\tilde Q)$, so the cone is closed under scalar multiplication. For $\tilde Q=Q_t(e_t+\vec Q_{\mathrm{nil}})$ with $Q_t\neq0$ and $\vec Q_{\mathrm{nil}}^2=0$, the inverse is $Q_t^{-1}(e_t-\vec Q_{\mathrm{nil}})$, whose vector part $-\vec Q_{\mathrm{nil}}$ is again square-zero and whose scalar part is non-zero. ∎

**Proposition (the two failures of closure).** The sector is closed under neither addition nor multiplication.

*Proof.* For addition, $\vec e_x+i\vec e_y$ and $\vec e_x-i\vec e_y$ lie in $\mathcal S$, because each has square zero, and their sum $2\vec e_x$ has $B^2=4\neq0$. For multiplication, put

$$
u_1=e_t+\vec e_x+i\vec e_y,\qquad u_2=e_t+\vec e_x+i\vec e_z .
$$

Both lie in $\Sigma_{10}$: their vector parts $\vec e_x+i\vec e_y$ and $\vec e_x+i\vec e_z$ are square-zero, and their scalar parts are $1$. Their product is computed from the multiplication table as

$$
u_1u_2=e_t+\bigl(2\vec e_x+i\vec e_y+i\vec e_z\bigr)+\bigl(-e_t-\vec e_x-i\vec e_y-i\vec e_z\bigr)=\vec e_x,
$$

which has $B^2=1$ and $\det\mathsf{M}_2(\tilde Q)=1$: it lies in the Regular Radial stratum $\Sigma_{11}$, outside the sector. ∎

**Remark (the unit half is not a group).** The product of two unipotents need not be unipotent, as the proposition shows. The unit half $\Sigma_{10}$ is therefore a union of similarity orbits closed under inversion, not a subgroup of $\mathbb{B}^\times$. The central line minus the origin is a subgroup, and the elements with $\vec Q\neq0$ and $Q_t\neq0$ form a single orbit for each scalar part, but the two conditions do not compose within the sector.

**Proposition (the truncated exponential).** Let $\tilde Q=Q_te_t+\vec Q$ with $\vec Q^2=0$. Then, for every complex $\theta$,

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec Q\right).
$$

*Proof.* The scalar part commutes with $\vec Q$ and $\vec Q^2=0$, so the exponential series truncates after the linear term. ∎

**Corollary (the exponential lands in the unit half).** For every $\tilde Q\in\mathcal S$ and every $\theta$, the exponential $e^{\theta\tilde Q}$ lies in $\Sigma_{10}$. In particular the exponential of a nilpotent is the unipotent $e_t+\theta\vec Q$, and the exponential of the origin is $e_t$.

*Proof.* The vector part of $e^{\theta\tilde Q}$ is $e^{\theta Q_t}\theta\vec Q$, whose square is zero; its scalar part is $e^{\theta Q_t}$, which is never zero. ∎

**Remark (no oscillation).** On the sector the exponential is polynomial in $\theta$: there is no frequency and no periodic term. The root-parametrised form $e^{\theta Q_t}(\cos(B\theta)e_t+\sin(B\theta)\rho)$ of the Radial sector does not extend to $B=0$ as a formula in $\rho$, because the root $\rho=\vec Q/B$ does not exist; the entire form in $B$ does extend, and its value is the truncated expression above.

## Relation to the Radial Pair

The Radial pair is the complement $\mathbb{B}\setminus\mathcal S=\{B^2\neq0\}$. It is open and dense, and consists of the two strata

$$
\Sigma_{11}=\{\det\mathsf{M}_2(\tilde Q)\neq0,\ B^2\neq0\},\qquad
\Sigma_{01}=\{\det\mathsf{M}_2(\tilde Q)=0,\ B^2\neq0\}.
$$

On the Radial pair the eigenvalues are distinct, the discriminant is non-zero, the root $\vec{Ζ}=-i\vec Q/B$ exists, and the eigenbasis of *The Eigenbasis of a Radial Biquaternion* is constructed. The root and the eigenbasis do not cross the boundary; the defective part of the Non-Radial pair has the Jordan basis instead, selected by an adapted frame. The two constructions are separated by the single equation $B^2=0$, and the passage from one to the other is the collapse of the two eigenvalues. In the Peirce reading they are the same construction at two different complete orthogonal pairs: the eigenbasis is the Peirce basis of the spectral root $\vec{Ζ}$, the Jordan basis is the Peirce basis of a chosen adapted root (see *The Spectral Bases as Peirce Bases*).

The Radial article reads its basis in a root-adapted Fourier form. There is no such reading here: the Fourier form needs the pure root $\rho=i\vec{Ζ}$ with $\rho^2=-1$, and the isotropic vector part is nilpotent. The counterpart is the truncated exponential, $e^{\theta\tilde Q}=e^{\theta Q_t}(e_t+\theta\vec Q)$, of §*Multiplication, Inversion, and the Exponential*.

The four strata are collected in the table.

| stratum | $\det\mathsf{M}_2$ | $B^2$ | complex dimension | description |
|---|---|---|---|---|
| $\Sigma_{11}$ | $\neq0$ | $\neq0$ | $4$ | the generic unit, with distinct non-zero eigenvalues |
| $\Sigma_{10}$ | $\neq0$ | $=0$ | $3$ | the unit of the Non-Radial pair: $\mathbb{C}^\times e_t$ and the elements with $\vec Q\neq0$ |
| $\Sigma_{01}$ | $=0$ | $\neq0$ | $3$ | the zero divisor with distinct eigenvalues, one of them zero |
| $\Sigma_{00}$ | $=0$ | $=0$ | $2$ | the nilpotents, with the origin |

**Remark (density and boundary).** The non-radial cone is closed with empty interior, so every point of it is a limit of points of the Radial pair; it is the boundary of the open set on which the eigenbasis exists. The two conditions are independent, and the strata $\Sigma_{10}$ and $\Sigma_{01}$ are the witnesses: each is a non-empty open part of one cone on which the other condition is non-zero. The comparison of the two cones is *Introduction to the Four Strata of Regularity and Radiality*.

## Consequences

- **No splitting, no root, no frequency.** The two eigenvalues coincide at $Q_t$; the discriminant $-4B^2$ vanishes; the root $\vec{Ζ}=-i\vec Q/B$ and the frequency $B$ are undefined; the spectral projectors and the two-term spectral decomposition do not exist.
- **No eigenbasis off the central line.** The eigenspace has complex dimension two, the minimal polynomial is $(X-Q_t)^2$, and the isotropic line admits no canonical complement. Only the central line is diagonalisable, and there every basis is admissible and none is selected.
- **A flag survives, and a complement is chosen.** The canonical objects are the line $\mathbb{C}\vec Q$, the plane $\vec Q^{\perp}$, the kernel–image space $\ker L_{\vec Q}=\operatorname{im}L_{\vec Q}$, and the two flags they form. A complement of the line inside the kernel is not canonical; an adapted frame supplies one.
- **A Jordan basis replaces the eigenbasis.** An adapted frame supplies two idempotents and two generators, and the quadruple $\mathcal{J}(\tilde Q)$ is determined by the frame. In it the left and the right actions are each two Jordan blocks $J_2(Q_t)$, with different pairings, and every biquaternion has a unique expansion.
- **The truncated exponential survives.** On the sector the exponential is polynomial, $e^{\theta\tilde Q}=e^{\theta Q_t}(e_t+\theta\vec Q)$, and it maps the whole sector into its unit half $\Sigma_{10}$.
- **The determinant is the square of the eigenvalue.** On the Non-Radial pair $\det\mathsf{M}_2(\tilde Q)=Q_t^2$, so the determinant restricted to the sector is the partition by the scalar part, and the sector is split into an invertible element half and a zero-divisor half by one complex number.
- **Non-Radiality is not non-invertibility.** $\Sigma_{10}$ consists of invertibles; the central line is semisimple; only the non-scalar part is defective. The sector is the discriminant locus, not the zero-divisor set and not the set of non-diagonalisable elements.
- **The sector is not a subalgebra.** It is a cone closed under scalars and, on its unit half, under inversion; it is closed under neither addition nor multiplication, and the exponential of a nilpotent is a unipotent outside the zero-divisor half.

## The Two Stratum Articles as Specialisations

**The corner construction needs a complete orthogonal pair and nothing else. The two companion articles obtain the pair from one element, and the corner matrix of that element records the difference.**

Fix a complete orthogonal pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ and normalised generators $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$ and $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$, with $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$. The four vectors

$$
\mathcal{P}=(\tilde\Pi_{\mathrm{id},++},\ \vec\Pi_{\mathrm{nil},+-},\ \vec\Pi_{\mathrm{nil},-+},\ \tilde\Pi_{\mathrm{id},--})
$$

are a basis of $\mathbb{B}$, unique up to the reciprocal rescaling $(\mu,\mu^{-1})$ of the two mixed generators. For $\tilde Q_2\in\mathbb{B}$, let $\mathsf M_{\tilde Q_{\mathrm{id}}}(\tilde Q_2)=(p_{ij})$ be its corner matrix in this basis, so that $\tilde Q_2=p_{11}\tilde\Pi_{\mathrm{id},++}+p_{12}\vec\Pi_{\mathrm{nil},+-}+p_{21}\vec\Pi_{\mathrm{nil},-+}+p_{22}\tilde\Pi_{\mathrm{id},--}$. For the standard pair $\mathsf M_{\tilde Q_{\mathrm{id}}}$ is the model $\mathsf M_2$ of §*The corner Coordinates and the Matrix Model*.

Both stratum articles use a basis of this shape. They differ only in the pair, and the pair is visible in the matrix of the element. Write $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, and put $B^2=Q_x^2+Q_y^2+Q_z^2$. Write $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ for the two minimal left ideals, and split the four basis vectors into the couples $\mathcal{C}_+=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ and $\mathcal{C}_-=(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$.

| | general corner | Radial, $B^2\neq0$ | Non-Radial, $B^2=0$, $\vec Q\neq0$ |
|---|---|---|---|
| pair | any complete orthogonal pair | the spectral pair $\tilde\Pi_{\mathrm{id},++}=(e_t+\vec{Ζ})/2,\quad \tilde\Pi_{\mathrm{id},--}=(e_t-\vec{Ζ})/2$, $\vec{Ζ}=-i\vec Q/B$ | a chosen adapted pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ |
| relation to $\tilde Q$ | none required | $[\tilde\Pi_{\mathrm{id},++},\tilde Q]=0,\quad [\tilde\Pi_{\mathrm{id},--},\tilde Q]=0$ | $\tilde Q\tilde\Pi_{\mathrm{id},++}=Q_t\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},++}\tilde Q=Q_t\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}$ |
| corner matrix $\mathsf M_{\tilde Q_{\mathrm{id}}}(\tilde Q)$ | any matrix, with trace $2Q_t$ | $\operatorname{diag}(\lambda_+,\lambda_-)$ | $J_2(Q_t)$ |
| each couple | two spinors | two eigenvectors | a Jordan chain |
| right action | mixes the couples in general | scalar on $S_+$ and on $S_-$ | scalar on $S_-$, mixes $S_+$ |
| basis | a normalised Jordan basis | the eigenbasis $\mathcal{B}(\tilde Q)$ | the Jordan basis $\mathcal{J}(\tilde Q)$ |
| scale | reciprocal $\mathbb{C}^\times$ | fixed by the normalisation | fixed by $\vec\Pi_{\mathrm{nil},+-}=\vec Q$ |

Here $\lambda_\pm=Q_t\pm iB$ are the two eigenvalues, $J_2(Q_t)=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}$ is the Jordan block of the repeated eigenvalue.

**The rigidity applies to all three columns.** Every pair of primitive orthogonal idempotents summing to $e_t$ is the image of the standard pair under an inner automorphism. The pairs are therefore conjugate, and the three columns are not three decompositions of different kinds: what changes from one column to the next is the position of the element in the decomposition, not the decomposition itself. The spectral pair commutes with $\tilde Q$; the support pair does not; on the central line every pair commutes.

**The Radial case.** For $B^2\neq0$ the pair is the spectral pair of $\tilde Q$. It satisfies $[\tilde\Pi_{\mathrm{id},++},\tilde Q]=0,\quad [\tilde\Pi_{\mathrm{id},--},\tilde Q]=0$, so $\mathsf M_{\tilde Q_{\mathrm{id}}}(\tilde Q)=\operatorname{diag}(\lambda_+,\lambda_-)$ and each couple is a pair of eigenvectors. The basis $\mathcal{P}$ is the eigenbasis $\mathcal{B}(\tilde Q)$ of *The Eigenbasis of a Radial Biquaternion*; the reciprocal freedom is fixed there by the normalisation of the mixed generators.

**The Non-Radial case.** For $B^2=0$ and $\vec Q\neq0$ the root is gone, and an adapted frame supplies the pair. The pair is still complete, orthogonal and primitive, so the four corners and the basis are the general frame data. What changes is the corner matrix: $\mathsf M_{\tilde Q_{\mathrm{id}}}(\tilde Q)=J_2(Q_t)$, with $\tilde Q\tilde\Pi_{\mathrm{id},++}=Q_t\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},++}\tilde Q=Q_t\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}$. Each couple is a single Jordan chain rather than a pair of eigenvectors. The basis is the Jordan basis $\mathcal{J}(\tilde Q)$ of §*The Jordan Basis*; the reciprocal freedom is fixed there by $\vec\Pi_{\mathrm{nil},+-}=\vec Q$.

**The central line.** For $\vec Q=0$ the element is $\tilde Q=Q_te_t$ and central. Every pair commutes with it, $\mathsf M_{\tilde Q_{\mathrm{id}}}(\tilde Q)=Q_tI$, and every couple is a pair of eigenvectors. No pair is distinguished and no basis is canonical: every basis of $\mathbb{B}$ is admissible and none is selected.


## Summary

The Non-Radial pair $\mathcal S=\Sigma_{10}\cup\Sigma_{00}$ is the set $\{B^2=0\}$ on which the two eigenvalues of a biquaternion coincide. It is a complex cone of complex dimension three and real dimension six, the product of the central line and the isotropic cone of the vector subspace, singular exactly along the central line and smooth off it. It is connected, closed, of empty interior, and it is the boundary of the open set on which the eigenbasis exists; it is also the domain of the Jordan basis.

The determinant restricted to the Non-Radial pair is the square of the scalar part, $\det\mathsf{M}_2(\tilde Q)=Q_t^2$. This one identity separates $\Sigma_{10}=\{Q_t\neq0\}$ from $\Sigma_{00}=\{Q_t=0\}$, and it shows that Non-Radiality and the zero-divisor condition are independent: the elements with $\vec Q\neq0$ and $Q_t\neq0$ are invertibles with a repeated eigenvalue, while the idempotent $\tfrac12(e_t+i\vec u)$ is a zero divisor with distinct eigenvalues.

On the Non-Radial pair the condition $\vec Q=0$ is central and semisimple; the condition $\vec Q\neq0$, $Q_t=0$ is the single similarity class of $J_2(0)$; the condition $\vec Q\neq0$, $Q_t\neq0$ is, for each scalar part, the single similarity class of $J_2(Q_t)$. Under the defective condition $\vec Q\neq0$ the minimal polynomial is $(X-Q_t)^2$, the eigenspace has dimension two, and there is no spectral decomposition and no eigenbasis. An adapted frame supplies a pair of idempotents and a pair of generators, and the quadruple $\mathcal{J}(\tilde Q)$ is a Jordan basis: the left and the right actions are each two blocks $J_2(Q_t)$, with different pairings, the four vectors are the matrix units of the coordinate model, and every biquaternion has a unique expansion. The exponential truncates, and the sector is closed under neither addition nor multiplication.

The two constructions are compared in the table.

| | Radial pair, $B^2\neq0$ | Non-Radial pair, $B^2=0$, $\vec Q\neq0$ |
|---|---|---|
| root | $\vec{Ζ}=-i\vec Q/B$, with $\vec{Ζ}^2=e_t$ | none |
| idempotents | $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\vec{Ζ})$ | the canonical pair of §*The Canonical Frame* |
| generators | a pair, up to reciprocal rescaling, then one normalisation | $\vec\Pi_{\mathrm{nil},+-}=\vec Q$, and $\vec\Pi_{\mathrm{nil},-+}$ is the unique element with $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ |
| left action | $\operatorname{diag}(\lambda_+,\lambda_+,\lambda_-,\lambda_-)$ | $J_2(Q_t)\oplus J_2(Q_t)$ |
| right action | $\operatorname{diag}(\lambda_+,\lambda_-,\lambda_+,\lambda_-)$ | $J_2(Q_t)\oplus J_2(Q_t)$, other pairing |
| coordinate matrix | $\operatorname{diag}(\lambda_+,\lambda_-)$ | $J_2(Q_t)$ |
| spectrum | two distinct eigenvalues | one eigenvalue, minimal polynomial $(X-Q_t)^2$ |
| dependence | the direction $[\vec Q]\in\mathbb{P}^2$ | the vector $\vec Q$ |

The Jordan basis is not the limit of the eigenbasis. The spectral idempotents diverge as $B\to0$; the new pair is selected by the definite Hermitian form, and the two constructions meet through the flag of the isotropic line.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra, complex dimension four, real dimension eight |
| $\tilde Q=Q_te_t+\vec Q$ | an element and its scalar–vector split |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $\det\mathsf{M}_2(\tilde Q)=Q_t^2+B^2$ | the determinant of the image |
| $\mathcal S=\{B^2=0\}$ | the Non-Radial pair |
| $\mathbb{B}\setminus\mathcal S=\{B^2\neq0\}$ | the Radial pair |
| $\mathcal N=\{\det\mathsf{M}_2(\tilde Q)=0\}$ | the null cone, the zero-divisor set |
| $\Sigma_{ij}$ | the stratum with $\det\mathsf{M}_2(\tilde Q)\neq0$ for $i=1$ and $B^2\neq0$ for $j=1$ |
| $\Sigma_{10}=\{Q_t\neq0\}$ | the unit half of the Non-Radial pair |
| $\Sigma_{00}=\{Q_t=0\}$ | the zero-divisor half of the Non-Radial pair |
| $\vec Q=0$ | the central elements, the vertex |
| $p_{\tilde Q}(X)=(X-Q_t)^2$ | the characteristic polynomial on the sector |
| $\mathsf{M}_2(\tilde Q)$ | the $2\times2$ matrix model, with $\det\mathsf{M}_2(\tilde Q)=Q_t^2+B^2$ |
| $J_2(Q_t)$ | the Jordan block of the defective elements |
| $\mathbb{C}[\vec Q]=\{ae_t+b\vec Q\}$ | the dual numbers, the centraliser of a defective element |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | the idempotents of an adapted frame; the canonical pair is $\vec Q\vec Q^*/(2\langle\vec Q\rangle_*)$ and $\vec Q^*\vec Q/(2\langle\vec Q\rangle_*)$ |
| $\vec\Pi_{\mathrm{nil},+-}=\vec Q$, $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ | the generators of the mixed corners, unique given the frame |
| $\mathcal{J}(\tilde Q)=(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--},\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ | the Jordan basis, chain by chain; the corner order is $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ |
| $\mathsf M_2^{\tilde Q}$ | the coordinate model of the Jordan basis, with $\mathsf M_2^{\tilde Q}(\tilde Q)=J_2(Q_t)$ |
| $\vec{Ζ}=-i\vec Q/B$ | the root of the Radial sector, undefined on $\mathcal S$ |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the quadratic, its roots and the four strata
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the spectral criterion, the cone, the conditions inside the strata and the similarity classification
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the Jordan basis as the Peirce basis of a chosen adapted pair, and the comparison with the eigenbasis
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the Peirce basis, the frame group and the matrix-unit reading
- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the complementary Radial pair, the eigenbasis construction and the matrix reading
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the Regular Non-Radial stratum, with the frame data and the limits of the eigenbasis on the Non-Radial pair
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the Non-Regular Non-Radial stratum, with the same frame data
- [Relations between the Complete Polar Decomposition and Eigenbasis of a Regular Biquaternion](relations-between-the-complete-polar-decomposition-and-eigenbasis-of-a-regular-biquaternion.html), for the chain as the limit of a rescaled eigenbasis
- [Worked Examples of an Eigenbasis of a Biquaternion](worked-examples-of-an-eigenbasis-of-a-biquaternion.html), for the six Radial cases in coordinates
- [Worked Examples of the Jordan Basis of a Non-Radial Biquaternion](worked-examples-of-the-jordan-basis-of-a-non-radial-biquaternion.html), for the explicit Jordan-basis constructions in coordinates
- [One-Sided Operators on the Regular stratum](one-sided-operators-on-the-regular-stratum.html), for the defective operator on the two-sided module
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the four strata, the two halves of the norm partition and the independence of the two cones
- [The Polar Decomposition of a Non-Regular Biquaternion](the-polar-decomposition-of-a-non-regular-biquaternion.html), for the vanishing modulus and the partial isometry
- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the algebra, its coordinates and its conjugations
- [The $M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the matrix model, the determinant and the trace
- [Biquaternion Elementary Functions](biquaternion-elementary-functions.html), for the exponential and its truncated form
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
