# __The Non-Regular Non-Radial Stratum: Nilpotent Elements__

## Introduction

The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ carries many quadratic conditions. Two of them cut the algebra into four strata. The quaternionic norm $\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$, with $B^2=Q_x^2+Q_y^2+Q_z^2$, vanishes exactly on the non-invertibles; its zero locus is the null cone $\mathcal{N}$. The square $B^2$ of the vector part vanishes exactly when the two eigenvalues of $\tilde Q$ coincide; its zero locus is the non-radial cone $\mathcal S$. Write $\Sigma_{ij}$ for the stratum with $i=1$ if $\langle\tilde Q\rangle_{\natural}\neq0$ and $i=0$ if $\langle\tilde Q\rangle_{\natural}=0$, and $j=1$ if $B^2\neq0$ and $j=0$ if $B^2=0$. This article treats $\Sigma_{00}$, the stratum on which both conditions degenerate; the doubly regular stratum $\Sigma_{11}$ is the stratum on which neither does.

The stratum is the set-theoretic intersection of the two cones. It has three descriptions, given in §*The Stratum and Its Three Descriptions*: it is $\{Q_t=0,\ \vec Q^2=0\}$, it is the set of square-zero elements, and it is the pure stratum of the null cone with the origin adjoined. The article then proves that the nilpotent index is two and no higher, computes the geometry (a complex cone of dimension two), parametrises the stratum by $r(\vec u+i\vec u_\perp)$ and identifies every nilpotent as a rotation of the standard one, describes the elements and the special role of the origin, and records the behaviour under multiplication. The last sections compare it with the other three strata and collect the consequences.

**Scope and naming.** The product is the plain product of $\mathbb{B}$; the algebra is $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$, with $\vec e_k^2=-e_t$; the conjugation is ${}^{\natural}$, and $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$ is central. The null cone is written $\mathcal{N}$ and the non-radial cone $\mathcal S$, as in *Regularity and Non-Regularity in the Biquaternion Algebra* and *The Spectrum of a Biquaternion*. A **stratum** is one of the four strata cut out by the two conditions. The word degenerate is qualified by the condition it refers to, so "doubly degenerate" means $\langle\tilde Q\rangle_{\natural}=0$ and $B^2=0$. **The name.** It is literal rather than shorthand: by the first description the stratum *is* the set of square-zero elements, so every element of it is nilpotent, the origin trivially, and no rescaling is needed to reach the shape. The other three strata are named the same way up to scale, the scaled idempotent stratum being the non-zero multiples of the non-trivial idempotents, the scaled unipotent stratum the multiples of the unipotents, and the apotent stratum their complement; the four names are defined and compared in *The Regular Radial Stratum: Apotent Elements*, §*The Name: Potent and Apotent*. On this stratum the potency is never unique: every non-zero scalar is a potency, $\digamma_{\mathrm{ptc}}\tilde Q$ being square-zero for every $\digamma_{\mathrm{ptc}}\in\mathbb{C}^{\times}$, so the name needs no qualification. Where a multiple of the nilpotent direction is written, the scale is the coefficient $\digamma_{\mathrm{scl}}$.

## The Stratum and Its Three Descriptions

**Definition.** The stratum is

$$
\Sigma_{00}=\{N=0,\ B^2=0\}=\{Q_t^2+B^2=0,\ B^2=0\}.
$$

**Theorem (three descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $\tilde Q\in\Sigma_{00}$;

(ii) $\tilde Q^2=0$;

(iii) $Q_t=0$ and $\vec Q^2=0$.

*Proof.* The identity

$$
\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q
$$

separates the central and the vector parts, so $\tilde Q^2=0$ exactly when $Q_t^2=B^2$ and $Q_t\vec Q=0$. If $Q_t\neq0$, the second equation gives $\vec Q=0$, hence $B^2=0$, hence $Q_t^2=0$, a contradiction. Therefore $Q_t=0$, and then $B^2=0$. Conversely, $Q_t=0$ and $B^2=0$ give $\tilde Q^2=-B^2e_t=0$. This proves (ii) $\iff$ (iii). For (i), $\langle\tilde Q\rangle_{\natural}=0$ with $Q_t=0$ gives $B^2=0$; conversely $\langle\tilde Q\rangle_{\natural}=0$ with $B^2=0$ gives $Q_t^2=0$, hence $Q_t=0$.

**Remark (the names of the pieces).** On $\Sigma_{00}\setminus\{0\}$ the three descriptions say: pure, square-zero, nilpotent of index two. This is exactly the **pure stratum** $\mathcal{N}_{\mathrm p}$ of the null cone of *Regularity and Non-Regularity in the Biquaternion Algebra*, §*The degeneracy case: the origin together with the zero divisors*. The stratum adds the origin, which is square-zero but is not a nilpotent of index two, since the word is reserved for non-zero elements. The name "nilpotent cone" refers to $\mathcal{N}_{\mathrm p}$; the stratum is that cone with its apex adjoined. Every non-zero element of the stratum is a zero divisor, non-invertible and Non-Regular; the status table and the comparison with the idempotent stratum are *Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra*.

## The Index

**Proposition (index two, and no higher).** For $\tilde Q\in\mathbb{B}$,

$$
\tilde Q^3=0\iff\tilde Q^2=0.
$$

The nilpotent index of an element of $\mathbb{B}$ is therefore at most two: it is one at the origin and two on every non-zero element of $\Sigma_{00}$. There is no nilpotent of index $k\geq3$, because $\mathbb{B}\cong\mathsf M_2(\mathbb{C})$, where a nilpotent is a single $2\times2$ Jordan block at most.

*Proof.* One direction is immediate: $\tilde Q^3=\tilde Q\tilde Q^2$, so $\tilde Q^2=0$ gives $\tilde Q^3=0$. Conversely, if $\tilde Q^3=0$ then the minimal polynomial of $\tilde Q$ divides $X^3$, so $0$ is the only eigenvalue; the characteristic polynomial $X^2-2Q_tX+N$ of the two-dimensional representation is then $X^2$, that is $2Q_t=0$ and $N=0$, and Cayley--Hamilton, $\tilde Q^2=2Q_t\tilde Q-Ne_t$, gives $\tilde Q^2=0$. At the origin the minimal polynomial is $X$; on every non-zero element of the stratum it is $X^2$, since $\tilde Q\neq0$ and $\tilde Q^2=0$.

**Powers.** Consequently $\tilde Q^n=0$ for every $n\geq2$ on the stratum, and no power beyond the second is informative: the vanishing index is a property of the algebra and not of the element, every non-zero nilpotent being a single Jordan block $J_2(0)$ and the origin the zero block.

## Geometry

**Theorem (a complex cone of dimension two).** $\Sigma_{00}$ is a complex cone of complex dimension $2$ and real dimension $4$ in $\mathbb{B}\cong\mathbb{C}^4$. It is smooth away from the origin and singular only at the origin.

*Proof.* The stratum is the common zero set of $Q_t$ and $B^2=Q_x^2+Q_y^2+Q_z^2$. Their gradients are $(1,0,0,0)$ and $(0,2Q_x,2Q_y,2Q_z)$, which are linearly independent whenever $\vec Q\neq0$. Off the origin the intersection is therefore smooth of complex dimension $4-2=2$, hence of real dimension $4$. At the origin the second gradient vanishes: the variety is the cone over the smooth conic $\{Q_x^2+Q_y^2+Q_z^2=0\}\subset\mathbb{P}^2$ with apex $0$. Its Zariski tangent space there is $\{Q_t=0\}$, of dimension $3$, while the variety has dimension $2$, so the origin is singular. It is the only singular point.

**Scheme-theoretic form.** As a scheme, the intersection of the two cones is defined by

$$
(Q_t^2+B^2,\ B^2)=(Q_t^2,\ B^2),
$$

whose radical is $(Q_t,\ B^2)$: the point set is the same, and the stratum is a complete intersection of codimension two. The ideal is generated by $Q_t^2$ and the irreducible quadratic $B^2$, so the scheme is non-reduced only in the scalar direction, with multiplicity two along $Q_t=0$; the isotropic cone $B^2=0$ is reduced.

## Parametrisation

**The bivector split.** Write $\vec Q=\vec\rho+i\vec\rho'$ with $\vec\rho,\vec\rho'\in\mathbb{R}^3$. Then

$$
B^2=(|\vec\rho|^2-|\vec\rho'|^2)+2i\,\vec\rho\cdot\vec\rho',
$$

so $B^2=0$ is equivalent to the two real conditions $|\vec\rho|=|\vec\rho'|$ and $\vec\rho\perp\vec\rho'$. Every point of the stratum is therefore

$$
\boxed{\ \tilde Q=r(\vec u+i\vec u_\perp),\qquad r\geq0,\quad \vec u,\ \vec u_\perp\ \text{real unit vectors with}\ \vec u\perp\vec u_\perp\ }
$$

the origin occurring at $r=0$. In this normalisation $r$ is the modulus of the coefficient of the nilpotent direction, and the phase of that coefficient is the rotation of the ordered pair $(\vec u,\vec u_\perp)$ within its own plane: $\digamma_{\mathrm{scl}}=re^{i\phi}$ gives $\vec u'=\cos\phi\,\vec u-\sin\phi\,\vec u_\perp$ and $\vec u'_\perp=\sin\phi\,\vec u+\cos\phi\,\vec u_\perp$.

**The count.** Four real parameters: one for $r$, two for the axis $\vec u\in S^2$, and one for the position of $\vec u_\perp$ on the circle $S^1$ perpendicular to $\vec u$. This is the real dimension $4$ of §*Geometry*, the two parameters lost from $\mathbb{C}^3$ being the two real equations of $B^2=0$. This is the parametrisation of the pure stratum of *Regularity and Non-Regularity in the Biquaternion Algebra*, §*The degeneracy case: the origin together with the zero divisors*, with $r=0$ adjoined.

**The standard nilpotents at a declared frame.** Fix a real unit axis $\vec u_{\mathrm r}$ and an orthonormal pair $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ perpendicular to it. The two mixed Peirce units of *The Peirce Index as a Pair of Weights*,

$$
\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(\pm\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}),
$$

are nilpotent, $(\vec\Pi_{\mathrm{nil},\pm})^2=0$, because the two cross terms cancel; with $\vec u_{\mathrm r}=\vec e_z$, $\vec u_{\mathrm r2}=\vec e_x$ and $\vec u_{\mathrm r3}=\vec e_y$ the unit $\vec\Pi_{\mathrm{nil},+}$ is $\tfrac12(\vec e_x+i\vec e_y)$, that is, half the standard nilpotent of §*The Generators, the Eigenvalues, and the Element*.

**Every nilpotent is a rotation of the standard one.** A real rotation $g\in SO(3)$ carries the orthonormal pair $(\vec u,\vec u_\perp)$ to $(\vec e_x,\vec e_y)$; extended to $\mathbb{B}$ as the conjugation by the corresponding unit quaternion, it is an algebra automorphism preserving $N$ and $B^2$, and it sends $r(\vec u+i\vec u_\perp)$ to $r(\vec e_x+i\vec e_y)$. Hence

$$
\boxed{\ \Sigma_{00}=\{0\}\cup\bigl\{\digamma_{\mathrm{scl}}\,g(\vec e_x+i\vec e_y):\ \digamma_{\mathrm{scl}}\in\mathbb{C}^{\times},\ g\in SO(3)\bigr\}\ }
$$

Modulo the rotation, the stratum is the single ray $\mathbb{R}_{>0}(\vec e_x+i\vec e_y)$; with the scalars restored, it is the cone $\mathbb{C}(\vec e_x+i\vec e_y)$ on one projective point of the conic. The parameter count closes: two real parameters for the complex coefficient and three for the rotation, less the one-dimensional stabiliser of the ray, the rotations in the $(\vec e_x,\vec e_y)$ plane, which act on the ray by the phase of the coefficient; the total is four.

**The real forms.** On a real-type subspace of *The Spectrum of a Biquaternion*, §*The Two Cases on the Remarkable Subspaces* — the quaternion subspace $\mathbb{B}_{H}=\mathbb{H}$, the anti-quaternion subspace $\mathbb{B}_{iH}$, the Hermitian $\mathbb{B}_{\Psi}$ and the anti-Hermitian $\mathbb{B}_{\Phi}$ — the restriction of $B^2$ is a sum of three squares with a sign, so $B^2=0$ leaves only a real or an imaginary scalar line; a non-zero scalar there has $N=Q_t^2\neq0$, so the only point of $\Sigma_{00}$ is the origin. A non-zero nilpotent needs both a real and an imaginary vector component, of equal norm and perpendicular, and is therefore a genuinely complex object: on every real form the stratum degenerates to its apex.

## The Elements

Let $\tilde Q\in\Sigma_{00}$ with $\tilde Q\neq0$, so $\tilde Q=\vec\Pi_{\mathrm{nil}}$ is a pure nilpotent of index two.

**Annihilators.** In the plain product, the left and right annihilators

$$
A(\tilde Q)=\ker L_{\tilde Q}=\{\tilde X:\tilde Q\tilde X=0\},\qquad
B(\tilde Q)=\ker R_{\tilde Q}=\{\tilde X:\tilde X\tilde Q=0\}
$$

are distinct complex planes of $\mathbb{C}^4$, each of dimension two, meeting in the line $\mathbb{C}\tilde Q$. Both contain $\tilde Q$ because $\tilde Q^2=0$. The image of $L_{\tilde Q}$ is the left ideal $\mathbb{B}\tilde Q$, non-zero and proper, hence minimal of complex dimension two (*The Polarized Module of the Biquaternion Algebra*, §*The Two Minimal Left Ideals*), so $L_{\tilde Q}$ has rank two and its kernel is a plane; the same argument on the right gives rank two for $R_{\tilde Q}$. The two planes cannot coincide, because $A(\tilde Q)$ is a right ideal and $B(\tilde Q)$ is a left ideal, so a common plane would be a two-sided ideal of the simple algebra $\mathbb{B}$, which a plane is not. Finally, $X\tilde Q=0$ is equivalent to $\tilde Q X^{\natural}=0$ because $\tilde Q^{\natural}=-\tilde Q$, so the conjugation exchanges the two planes:

$$
A(\tilde Q)^{\natural}=B(\tilde Q).
$$

Under the $\natural$-bilinear product $\tilde Q_2\circ\tilde Q=\tilde Q_2^{\natural}\tilde Q$, the left annihilator of $\tilde Q$ is therefore the other plane, $B(\tilde Q)$.

**One-sided multiplication.** Left and right multiplication by $\tilde Q$ both have complex rank $2$, with kernels $A(\tilde Q)$ and $B(\tilde Q)$. Both are square-zero operators,

$$
L_{\tilde Q}^2=L_{\tilde Q^2}=0,\qquad R_{\tilde Q}^2=R_{\tilde Q^2}=0,
$$

because $\tilde Q^2=0$. Neither is injective and neither is surjective, so $\tilde Q$ has no inverse on either side.

**Centraliser.** The centraliser is the plane

$$
\mathbb{C}[\tilde Q]=\{a e_t+b\tilde Q\ :\ a,b\in\mathbb{C}\}.
$$

Indeed, an element $X=x_0e_t+\vec x$ commutes with $\tilde Q=\vec\Pi_{\mathrm{nil}}$ exactly when $\vec x\times\vec\Pi_{\mathrm{nil}}=0$, that is, exactly when $\vec x$ is a multiple of $\vec\Pi_{\mathrm{nil}}$. Its only idempotents are $0$ and $e_t$: from $a^2=a$ and $2ab=b$ one obtains $(a,b)=(0,0)$ or $(1,0)$. Hence **no non-trivial idempotent commutes with $\tilde Q$**, and $\tilde Q$ admits no Peirce decomposition attached to it.

**Peirce form.** Let $e$ be an idempotent with $\tilde Q=e\tilde Q(e_t-e)$; such an idempotent exists because $\tilde Q$ generates a minimal left ideal. Then $e\tilde Q=\tilde Q$ and $\tilde Qe=0$; with $f=e_t-e$, the Peirce form is purely off-diagonal:

$$
e\tilde Qe=0,\qquad e\tilde Qf=\tilde Q,\qquad f\tilde Qe=0,\qquad f\tilde Qf=0.
$$

So $\tilde Q$ lies wholly in the mixed corner $\mathbb{B}_{\mathrm{nil},+}$ of that pair. No Peirce decomposition relative to $\tilde Q$ can exist, since such a decomposition would place $\tilde Q$ in the diagonal corners $\mathbb{B}_{\mathrm{id},+}\oplus\mathbb{B}_{\mathrm{id},-}$.

**Spectrum and minimal polynomial.** The spectrum is $\{0\}$ and the minimal polynomial is $X^2$, not $X$: the element is defective, a single Jordan block of size two with eigenvalue $0$.

**The spectral decomposition.** There is none: the minimal polynomial $X^2$ is not squarefree, the only idempotents in the centraliser are $0$ and $e_t$, and the eigenspace of $L_{\tilde Q}$ for $0$ is the annihilator $A(\tilde Q)$, a complex plane, which cannot contain a basis. The powers vanish, $\tilde Q^n=0$ for $n\geq2$.

## Peirce Data

**Off the origin the Peirce form is purely off-diagonal and no Peirce decomposition relative to $\tilde Q$ exists. At the origin every idempotent commutes with $\tilde Q$ and the Peirce matrix is zero.**

Let $\tilde Q=\vec\Pi_{\mathrm{nil}}$ with $\vec\Pi_{\mathrm{nil}}^2=0$ and $\vec\Pi_{\mathrm{nil}}\neq0$. Its centraliser is $\mathbb{C}[\tilde Q]=\{ae_t+b\vec\Pi_{\mathrm{nil}}\}$, whose only idempotents are $0$ and $e_t$. Hence no non-trivial idempotent commutes with $\tilde Q$, and there is no Peirce decomposition relative to $\tilde Q$.

A non-zero nilpotent generates a minimal left ideal, so there is an idempotent $e$ with $\vec\Pi_{\mathrm{nil}}=e\vec\Pi_{\mathrm{nil}}(e_t-e)$. With $f=e_t-e$ the Peirce form is

$$
e\tilde Qe=0,\qquad
e\tilde Qf=\vec\Pi_{\mathrm{nil}},\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=0.
$$

The element lies wholly in the mixed corner $\mathbb{B}_{\mathrm{nil},+}$ of that pair; by the argument of §*The Elements* no Peirce decomposition relative to $\tilde Q$ can exist. In the corner coordinates fixed by $(e,\vec\Pi_{\mathrm{nil}})$ and $(f,\vec X)$, where $\vec X$ spans $f\mathbb{B}e$, the Peirce matrix is the single nilpotent block

$$
\begin{pmatrix}0&1\\0&0\end{pmatrix}=J_2(0).
$$

**No eigenbasis.** The construction needs a root $\vec{Ζ}=-i\vec Q/B$, and here $B=0$. The root is undefined, and the regular construction attaches no Peirce pair to $\tilde Q$. The Hermitian form attaches one, and the canonical Jordan basis of *The Jordan Basis of a Non-Radial Biquaternion* exists; what fails is the eigenbasis.

## The Origin

The origin $\tilde Q=0$ lies in $\Sigma_{00}$ and is its only element that is not a nilpotent of index two.

- It is scalar, central and semisimple, with minimal polynomial $X$.
- It is the apex of the null cone, and it lies on the vertex $\mathbb{C}e_t$ of the spectral cone.
- It is the only element of the stratum on which both multiplications are the zero map, $L_0=R_0=0$, of rank $0$ and kernel $\mathbb{B}$.
- It lies in the closure of every other stratum: every stratum is invariant under the scaling $\tilde Q\mapsto\lambda\tilde Q$ for $\lambda\neq0$, so every punctured neighbourhood of $0$ meets all four.
- It is the only diagonalisable element of the stratum, which is why "Non-Radial ($B^2=0$)" does not coincide with "non-diagonalisable".
- Its spectral decomposition is the one-term writing $0=0\cdot e_t$, with every idempotent commuting with it and the Peirce matrix zero in every Peirce basis; it is the only element of the stratum for which a spectral decomposition exists.

## Multiplication

**The stratum is not closed under the product.** The quaternionic norm is multiplicative, so $\langle\tilde Q_2\tilde Q\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}=0$ for $\tilde Q,\tilde Q_2\in\Sigma_{00}$: products stay on the null cone. They do not stay on the stratum. The witness is

$$
(\vec e_x+i\vec e_y)(\vec e_x-i\vec e_y)=-2e_t-2i\vec e_z,
$$

whose vector square is $B^2=(-2i)^2=-4\neq0$. The product lies in the Non-Regular Radial Stratum $\Sigma_{01}$.

**Theorem (where the products go).** A product of two elements of $\Sigma_{00}$ is either $0$ or lies in $\Sigma_{01}$:

$$
\Sigma_{00}\cdot\Sigma_{00}\subseteq\{0\}\cup\Sigma_{01}.
$$

*Proof.* Write the non-zero factors as pure vectors, $\tilde Q_2=\vec u$ and $\tilde Q=\vec v$, with $\vec u^2=\vec v^2=0$. Then

$$
\tilde Q_2\tilde Q=-\vec u\cdot\vec v+\vec u\times\vec v.
$$

If the scalar part vanishes, $\vec u$ and $\vec v$ are orthogonal isotropic vectors of $\mathbb{C}^3$, hence proportional, since otherwise they would span a totally isotropic plane, which the form $Q_x^2+Q_y^2+Q_z^2$ does not admit; then the product is zero. If the scalar part does not vanish, the product has norm $0$ and

$$
B^2(\tilde Q_2\tilde Q)=-(\vec u\cdot\vec v)^2\neq0,
$$

so it lies in $\Sigma_{01}$.

Both alternatives occur: the square of any element of the stratum is $0$, and the witness above lands in $\Sigma_{01}$. Consequently the stratum is a set of nilpotents, not a subalgebra: it is not closed under multiplication, and it is not a subsemigroup of the multiplicative semigroup $\mathcal{N}$.

## Relation to the Two Cones

**The stratum is the intersection.** As point sets, $\Sigma_{00}=\mathcal{N}\cap\mathcal S$; as schemes, the ideal is $(Q_t^2,B^2)$, as computed in §*Geometry*. It is the only stratum contained in both cones.

**The two cones are tangent along the whole stratum.** Their algebraic gradients are

$$
\nabla N=2(Q_t,\vec Q),\qquad \nabla B^2=2(0,\vec Q),
$$

and they agree wherever $Q_t=0$, that is, on all of $\Sigma_{00}$. At the origin both vanish. The intersection is therefore nowhere transverse: it is a tangency of the two cones, not a transverse crossing, which is why its dimension is the expected $4-2=2$ while its scheme is non-reduced.

**The unique coincidence of the two degenerations.** $\Sigma_{00}$ is the only stratum on which both questions of the arrangement — can $\tilde Q$ be inverted? can its two eigenvalues be told apart? — receive the negative answer. It is what the two cones have in common beyond their shared apex.

## Comparison with the Other three strata

| stratum | conditions | elements | spectrum | Peirce decomposition | product |
|---|---|---|---|---|---|
| **doubly regular** $\Sigma_{11}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2\neq0$ | $\lambda_+e_++\lambda_-e_-$, $\lambda_\pm$ distinct and non-zero | $\{\lambda_+,\lambda_-\}$, distinct and non-zero | exists, unique | stays in $\mathbb{B}^\times$; lands in $\Sigma_{11}$ or $\Sigma_{10}$ |
| **Non-Regular Radial** $\Sigma_{01}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2\neq0$ | $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$, $\digamma_{\mathrm{scl}}\neq0$, $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent; the scaled idempotents | $\{\digamma_{\mathrm{scl}},0\}$, $\digamma_{\mathrm{scl}}\neq0$ | exists, unique; one term vanishes | stays on $\mathcal N$; lands in $\Sigma_{01}$, $0$ or $\Sigma_{00}\setminus\{0\}$ |
| **Regular Non-Radial** $\Sigma_{10}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2=0$ | $Q_tu$, $u$ unipotent; the scaled unipotents | $\{Q_t\}$, repeated, $Q_t\neq0$ | fails on $\Sigma_{10}^{\mathrm{J}}$, one-term and non-unique on $\Sigma_{10}^{\mathrm{s}}$ | stays in $\mathbb{B}^\times$; lands in $\Sigma_{11}$ or $\Sigma_{10}$ |
| **doubly degenerate** $\Sigma_{00}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2=0$ | non-zero nilpotents of index two, plus the origin | $\{0\}$ | fails off the origin | lands in $0$ or $\Sigma_{01}$ |

On the two Non-Radial rows the spectral pair fails, but a canonical Jordan pair, the one selected by the definite Hermitian form, exists off the origin, and the corresponding Jordan basis is constructed in *The Jordan Basis of a Non-Radial Biquaternion*.

**No stratum is closed under multiplication.** Only the norm dichotomy is: $\mathcal{N}$ is a semigroup and $\mathbb{B}^{\times}$ is a group. The four witnesses are

$$
(e_t+\vec e_x)(e_t-\vec e_x)=2e_t\in\Sigma_{10},
$$

$$
(e_t+i\vec e_x)(e_t-i\vec e_x)=0\in\Sigma_{00},
$$

$$
(e_t+\vec e_x+i\vec e_y)(2e_t+\vec e_x-i\vec e_y)=3\vec e_x+i\vec e_y-2i\vec e_z\in\Sigma_{11},
$$

$$
(\vec e_x+i\vec e_y)(\vec e_x-i\vec e_y)=-2e_t-2i\vec e_z\in\Sigma_{01}.
$$

The first product has norm $4$ and $B^2=0$; the second vanishes because $(e_t+i\vec e_x)(e_t+i\vec e_x)^{\natural}=\langle e_t+i\vec e_x\rangle_{\natural}e_t=0$; the third has norm $4$ and $B^2=4$; the fourth has norm $0$ and $B^2=-4$. So each stratum leaks into another, and the finer spectral split is not multiplicative.

The two mixed strata, $\Sigma_{01}$ and $\Sigma_{10}$, are the witnesses that the two problems are independent: each is degenerate in one respect and non-degenerate in the other. The stratum $\Sigma_{00}$ is the opposite case, where the two answers coincide, both negative, and it is the unique such stratum.

## Consequences

**Eigenbasis.** None, except at the origin. Every non-zero element of $\Sigma_{00}$ has characteristic and minimal polynomial $X^2$: it is a single Jordan block with eigenvalue $0$; the eigenspace is the annihilator plane $A(\tilde Q)$.

**The flow.** There is no root on the stratum and no frequency. On the non-zero part $Q_t=0$ and $\vec Q^2=0$, so the exponential is

$$
e^{\theta\tilde Q}=e_t+\theta\vec Q,
$$

and at the origin it is $e_t$. The Hermitian norm on the non-zero part, $\langle\tilde X\rangle_*=\operatorname{Sc}(\tilde X\tilde X^*)$, is

$$
\langle e^{\theta\tilde Q}\rangle_*=1+\lvert\theta\rvert^2\lVert\vec Q\rVert^2,
$$

polynomial in $\theta$; the flow is never oscillatory, and no Fourier basis is attached to the element. The exponential is invertible on the stratum, although the element is a zero divisor or the origin.

**Polar decomposition.** The modulus is $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}=0$, so the modulus–unit polar decomposition of *The Complete Polar Decomposition of a Regular Biquaternion* has no value on the stratum: there is no unit factor of norm one.

**One-sided operators.** Rank $2$, square-zero; the kernels are the two annihilator planes; neither multiplication is invertible on either side.

**The "everything fails" stratum.** It is the stratum in which invertibility, the Peirce decomposition relative to $\tilde Q$ (off the origin), the eigenbasis, the polar decomposition and the injectivity of both multiplications all fail. It is what makes the two problems look alike before the mixed strata separate them.

## The Generators, the Eigenvalues, and the Element

For $\tilde Q\neq0$ the nilpotent generator is the element itself,

$$
\boxed{\ \vec\Pi_{\mathrm{nil}}=\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad \vec\Pi_{\mathrm{nil}}^2=0\ }
$$

Choose an idempotent $e$ with $\tilde Q=e\tilde Q(e_t-e)$, put $f=e_t-e$, and let $\vec X$ span $f\mathbb{B}e$. The four Peirce generators of the pair $(e,f)$ are $e,\vec\Pi_{\mathrm{nil}},\vec X,f$, and the Peirce form is

$$
\boxed{\ e\tilde Qe=0,\qquad e\tilde Qf=\tilde Q,\qquad f\tilde Qe=0,\qquad f\tilde Qf=0\ }
$$

The eigenvalue is zero, with multiplicity two:

$$
\boxed{\ \lambda=0\ \text{with multiplicity }2,\qquad \langle\tilde Q\rangle_{\natural}=B^2(\tilde Q)=0\ }
$$

On $\mathbb{B}$, the operators $L_{\tilde Q}$ and $R_{\tilde Q}$ have the single eigenvalue $0$, of multiplicity four. There is no eigenbasis off the origin. In the Peirce basis $(e,\vec\Pi_{\mathrm{nil}},\vec X,f)$ relative to the pair $(e,f)$ the element is the sum

$$
\boxed{\ \tilde Q=0\cdot e+1\cdot\vec\Pi_{\mathrm{nil}}+0\cdot\vec X+0\cdot f\ }
$$

The only eigenvalue is $0$; the coefficient $1$ of the nilpotent is a normalisation, not an eigenvalue. The pair $(e,f)$ is not unique, but the displayed sum does not depend on the choice, because $e+f=e_t$ and $\tilde Q$ itself is the nilpotent generator. At the origin $\tilde Q=0$, and the nilpotent generator vanishes.

**The standard nilpotent.** The pair $(e,f)$ and the corner vector $\vec X$ are not functions of $\tilde Q$: they are a frame group, and the Peirce form above is the invariant statement. For

$$
\boxed{\ \tilde Q=\vec\Pi_{\mathrm{nil}}=\digamma_{\mathrm{scl}}(\vec e_x+i\vec e_y),\qquad \digamma_{\mathrm{scl}}\neq0\ }
$$

one choice of frame group is

$$
\boxed{\ e=\frac12(e_t+i\vec e_z)\ }
$$

$$
\boxed{\ f=\frac12(e_t-i\vec e_z)\ }
$$

$$
\boxed{\ \vec X=\frac12(\vec e_x-i\vec e_y),\qquad \vec X\in f\mathbb{B}e,\quad \vec X^2=0\ }
$$

gives $e\tilde Qe=0$, $e\tilde Qf=\tilde Q$, $f\tilde Qe=0$, $f\tilde Qf=0$.

**The matrix image.** In the compressed representation of *Matrix Representations Conventions*,

$$
\mathsf M_2(\tilde Q)=\begin{pmatrix}Q_t-iQ_z&-iQ_x-Q_y\\-iQ_x+Q_y&Q_t+iQ_z\end{pmatrix},
$$

the standard nilpotent is

$$
\mathsf M_2(\vec e_x+i\vec e_y)=\begin{pmatrix}0&-2i\\0&0\end{pmatrix},
\qquad
\mathsf M_2(\tilde Q)=\begin{pmatrix}0&-2i\digamma_{\mathrm{scl}}\\0&0\end{pmatrix}.
$$

It is trace-free and singular, of rank one, and conjugate to $\begin{pmatrix}0&1\\0&0\end{pmatrix}=J_2(0)$; in $\mathsf M_2(\mathbb{C})$ the non-zero nilpotents are exactly the non-zero trace-free singular matrices, since trace zero and determinant zero give the characteristic polynomial $X^2$ and conversely. The product of §*Multiplication* is the matrix product, $\mathsf M_2(\vec e_x+i\vec e_y)\,\mathsf M_2(\vec e_x-i\vec e_y)=\begin{pmatrix}-4&0\\0&0\end{pmatrix}=\mathsf M_2(-2e_t-2i\vec e_z)$.

## The Hermitian Subspace and the Anti-Hermitian Subspace

The two subspaces are the eigenspaces of the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ for the eigenvalues $+1$ and $-1$:

$$
\mathbb{B}_{\Psi}=\{\tilde Q:\tilde Q^{*}=\tilde Q\},\qquad
\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{*}=-\tilde Q\}.
$$

Each has real dimension four. On $\mathbb{B}_{\Psi}$ the element is $\tilde Q=q_te_t+i\vec q'$ with $q_t\in\mathbb{R}$ and $\vec q'\in\mathbb{R}^3$, so

$$
B^2=-|\vec q'|^2,\qquad N=q_t^2-|\vec q'|^2;
$$

on $\mathbb{B}_{\Phi}$ it is $\tilde Q=iq'_te_t+\vec q$ with $q'_t\in\mathbb{R}$ and $\vec q\in\mathbb{R}^3$, so

$$
B^2=|\vec q|^2,\qquad N=|\vec q|^2-q'_t{}^2.
$$

In both spaces $B^2$ is, up to sign, a sum of three real squares, so $B^2=0$ forces the vector part to vanish. Multiplication by $i$ exchanges the two subspaces and negates both invariants, $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$, so it preserves every stratum.

### The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the condition $B^2=0$ is $|\vec q'|^2=0$, so $\vec q'=0$; then $N=0$ is $q_t^2=0$, so $q_t=0$. Hence

$$
\Sigma_{00}\cap\mathbb{B}_{\Psi}=\{0\}.
$$

The origin is the only Hermitian nilpotent. Since $\tilde Q=\tilde Q^{*}$ together with $\tilde Q^2=0$ forces $\tilde Q=0$ (a Hermitian square-zero element would have $N=\tilde Q^{\natural}\tilde Q$ vanish, and on $\mathbb{B}_{\Psi}$ the norm is definite), no non-zero nilpotent lies in this subspace. Multiplication by $i$ fixes the origin.

### The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the condition $B^2=0$ is $|\vec q|^2=0$, so $\vec q=0$; then $N=0$ is $q'_t{}^2=0$, so $q'_t=0$. Hence

$$
\Sigma_{00}\cap\mathbb{B}_{\Phi}=\{0\}.
$$

The origin is the only anti-Hermitian nilpotent. Every non-zero nilpotent has both a Hermitian and an anti-Hermitian part, $\tilde Q=\tfrac12(\tilde Q+\tilde Q^{*})+\tfrac12(\tilde Q-\tilde Q^{*})$, and it is mixed; neither part can vanish, for a Hermitian or anti-Hermitian nilpotent is zero.

## The Centre Subspace and the Vector Subspace

The two subspaces are the eigenspaces of the quaternion conjugation ${}^{\natural}$ for $+1$ and $-1$:

$$
\mathbb{B}_{C}=\{\tilde Q:\tilde Q^{\natural}=\tilde Q\}=\mathbb{C}e_t,\qquad
\mathbb{B}_{V}=\{\tilde Q:\tilde Q^{\natural}=-\tilde Q\}=\{\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\}.
$$

On the centre $B^2=0$ and $N=Q_t^2$; on the vector subspace $Q_t=0$ and $N=B^2$.

### The Centre Subspace

On $\mathbb{B}_{C}$ the element is $\tilde Q=Q_te_t$ with $Q_t\in\mathbb{C}$. Then $B^2=0$ and $N=Q_t^2$, so the condition $N=0$ is $Q_t=0$. Hence

$$
\Sigma_{00}\cap\mathbb{B}_{C}=\{0\}.
$$

The origin is the only nilpotent on the centre; every non-zero scalar is in $\Sigma_{10}$.

### The Vector Subspace

On $\mathbb{B}_{V}$ the element is $\tilde Q=\vec Q$ with $\vec Q\in\mathbb{C}^3$ and $Q_t=0$, so $N=B^2$. The two conditions $N=0$ and $B^2=0$ collapse to the single condition $B^2=0$:

$$
\Sigma_{00}\cap\mathbb{B}_{V}=\{\vec Q\in\mathbb{C}^3:\ \vec Q\cdot\vec Q=0\}.
$$

Conversely, every element of $\Sigma_{00}$ has scalar part $Q_t=0$: from $B^2=0$ and $N=Q_t^2+B^2=0$ one gets $Q_t^2=0$. Hence

$$
\boxed{\ \Sigma_{00}=\mathbb{B}_{V}\cap\{B^2=0\}=\{\vec Q\in\mathbb{C}^3:\ Q_x^2+Q_y^2+Q_z^2=0\}.\ }
$$

The nilpotent stratum *is* the isotropic cone of the vector subspace: it is contained in $\mathbb{B}_{V}$ and equals the whole fibre of $B^2=0$ there. A parametrisation is

$$
\boxed{\ \tilde Q=r(\vec u+i\vec u_\perp),\qquad r\geq0,\quad \vec u,\vec u_\perp\in S^2,\quad \vec u\perp\vec u_\perp.\ }
$$

The complex cone has complex dimension $2$ and real dimension $4$; its singular locus is the origin, because the gradient $2(0,\vec Q)$ of $B^2$ vanishes only at $\vec Q=0$. The other five subspaces meet it only at the origin.

## The Quaternion Subspace and the Anti-Quaternion Subspace

The two subspaces are the fixed and anti-fixed spaces of the coefficient conjugation $\bar{\cdot}$:

$$
\mathbb{B}_{H}=\{\tilde Q:\bar{\tilde Q}=\tilde Q\},\qquad
\mathbb{B}_{iH}=\{\tilde Q:\bar{\tilde Q}=-\tilde Q\}=i\mathbb{B}_{H}.
$$

On $\mathbb{B}_{H}$ the coordinates $q_t,q_x,q_y,q_z$ are real, so $B^2=|\vec q|^2$ and $N=q_t^2+|\vec q|^2$; on $\mathbb{B}_{iH}$ the element is $i(r_te_t+\vec r)$ with real coordinates, so $B^2=-|\vec r|^2$ and $N=-(r_t^2+|\vec r|^2)$.

### The Quaternion Subspace

In $\mathbb{B}_{H}$ the norm is $N=q_t^2+|\vec q|^2$, a sum of four real squares, so $N=0$ forces $q_t=0$ and $\vec q=0$. Hence

$$
\Sigma_{00}\cap\mathbb{B}_{H}=\{0\}.
$$

The real quaternion algebra has no non-zero nilpotent: it is a division algebra, and the norm vanishes only at the origin.

### The Anti-Quaternion Subspace

In $\mathbb{B}_{iH}$ the norm is $N=-(r_t^2+|\vec r|^2)$, a negative sum of four real squares, so $N=0$ again forces $r_t=0$ and $\vec r=0$. Hence

$$
\Sigma_{00}\cap\mathbb{B}_{iH}=\{0\}.
$$

Thus the nilpotent stratum lies entirely in the vector subspace $\mathbb{B}_{V}$; on the Hermitian, anti-Hermitian, quaternion, anti-quaternion and centre subspaces it degenerates to its apex. A non-zero nilpotent needs both a real and an imaginary vector component, of equal norm and perpendicular, and is therefore a genuinely complex object.

## The Three Matrix Representations

The three matrix models are the axis-free left regular matrix $L_{\mathrm{axf}}(\tilde Q)$ in the coefficient basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$, the compressed $2\times2$ Pauli image $A=\mathsf M_2(\tilde Q)$, and the repeated $4\times4$ Pauli left matrix $L(\tilde Q)=\mathrm I_2\otimes A$. The right matrices $R_{\mathrm{axf}}(\tilde Q)$ and $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ have the same trace, determinant, characteristic polynomial, rank and spectrum as their left counterparts. In every model the invariants of the element are the coefficients of the characteristic polynomial: $\operatorname{tr}L_{\mathrm{axf}}=4Q_t$, $\det L_{\mathrm{axf}}=N^2$, $\operatorname{tr}A=2Q_t$, $\det A=N$, and

$$
\chi_{L_{\mathrm{axf}}}(X)=\chi_{L(\tilde Q)}(X)=\bigl(X^2-2Q_tX+N\bigr)^2,\qquad \chi_A(X)=X^2-2Q_tX+N.
$$

### The $M_4(\mathbb{C})$ Axis-Free Representation

In the coefficient basis the left regular matrix is

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-Q_x&-Q_y&-Q_z\\
Q_x&Q_t&-Q_z&Q_y\\
Q_y&Q_z&Q_t&-Q_x\\
Q_z&-Q_y&Q_x&Q_t
\end{pmatrix}.
$$

For $\tilde Q\in\Sigma_{00}$ one has $Q_t=0$, $N=0$, $B^2=0$ and $\tilde Q^2=0$, so

$$
L_{\mathrm{axf}}(\tilde Q)^2=0.
$$

Its trace is zero, its determinant is zero, its characteristic polynomial is $X^4$, and its rank is two for $\tilde Q\neq0$ and zero at the origin. On the non-zero stratum the minimal polynomial is $X^2$; at the origin it is $X$. The two-sided ideal generated by $L_{\mathrm{axf}}(\tilde Q)$ is the left ideal $\mathbb{B}\tilde Q$ of complex dimension two.

### The $M_2(\mathbb{C})$ Pauli Representation

The compressed Pauli image is

$$
A=\mathsf M_2(\tilde Q)=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix},
\qquad \det A=N,\quad \operatorname{tr}A=2Q_t.
$$

For $\tilde Q\in\Sigma_{00}$ one has $Q_t=0$, $\det A=0$, $\operatorname{tr}A=0$, and

$$
A^2=0
$$

by Cayley–Hamilton. The characteristic polynomial is $X^2$, the matrix is singular, and its rank is one for $\tilde Q\neq0$ and zero at the origin. In $\mathsf M_2(\mathbb{C})$ the non-zero nilpotents are exactly the non-zero trace-free singular matrices: trace zero and determinant zero give the characteristic polynomial $X^2$, and conversely. Every non-zero $A$ is conjugate to the Jordan block $J_2(0)=\begin{pmatrix}0&1\\0&0\end{pmatrix}$. For the standard nilpotent $\tilde Q=\digamma_{\mathrm{scl}}(\vec e_x+i\vec e_y)$,

$$
A=\begin{pmatrix}0&-2i\digamma_{\mathrm{scl}}\\0&0\end{pmatrix}.
$$

### The $M_4(\mathbb{C})$ Pauli Representation

The repeated $4\times4$ Pauli left matrix is

$$
L(\tilde Q)=\mathrm I_2\otimes A=
\begin{pmatrix}
a&b&0&0\\
c&d&0&0\\
0&0&a&b\\
0&0&c&d
\end{pmatrix},
\qquad
a=Q_t-iQ_z,\quad b=-iQ_x-Q_y,\quad c=-iQ_x+Q_y,\quad d=Q_t+iQ_z.
$$

For $\tilde Q\in\Sigma_{00}$ one has $A^2=0$, so $L(\tilde Q)=\mathrm I_2\otimes A$ has $L(\tilde Q)^2=0$, trace zero, determinant zero, characteristic polynomial $X^4$, and rank two for $\tilde Q\neq0$, with minimal polynomial $X^2$; at the origin the rank is zero and the minimal polynomial is $X$. The right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ has the same properties.

### The Matrix Forms in the Subspaces

Substituting the coordinates of the six subspaces into the displays above, with $\vec q'=(q'_x,q'_y,q'_z)$ and $\vec q=(q_x,q_y,q_z)$ real, gives the following forms. In every row $L(\tilde Q)=\mathrm I_2\otimes A$ and $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$.

**Hermitian.** With $Q_t=q_t\in\mathbb{R}$ and $Q_k=iq'_k$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
q_t&-iq'_x&-iq'_y&-iq'_z\\
iq'_x&q_t&-iq'_z&iq'_y\\
iq'_y&iq'_z&q_t&-iq'_x\\
iq'_z&-iq'_y&iq'_x&q_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
q_t+q'_z&q'_x-iq'_y\\
q'_x+iq'_y&q_t-q'_z
\end{pmatrix}.
$$

On $\Sigma_{00}$ one has $q_t=0$ and $\vec q'=0$: both matrices are zero.

**Anti-Hermitian.** With $Q_t=iq'_t$ and $Q_k=q_k$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
iq'_t&-q_x&-q_y&-q_z\\
q_x&iq'_t&-q_z&q_y\\
q_y&q_z&iq'_t&-q_x\\
q_z&-q_y&q_x&iq'_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
iq'_t-iq_z&-iq_x-q_y\\
-iq_x+q_y&iq'_t+iq_z
\end{pmatrix}.
$$

On $\Sigma_{00}$ one has $q'_t=0$ and $\vec q=0$: both matrices are zero.

**Centre.** With $Q_t\in\mathbb{C}$ and $\vec Q=0$,

$$
L_{\mathrm{axf}}(\tilde Q)=Q_t\mathrm I_4,\qquad A=Q_t\mathrm I_2.
$$

On $\Sigma_{00}$ one has $Q_t=0$: both matrices are zero.

**Vector.** With $Q_t=0$ and $\vec Q\in\mathbb{C}^3$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
0&-Q_x&-Q_y&-Q_z\\
Q_x&0&-Q_z&Q_y\\
Q_y&Q_z&0&-Q_x\\
Q_z&-Q_y&Q_x&0
\end{pmatrix},
\qquad
A=\begin{pmatrix}
-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&iQ_z
\end{pmatrix}.
$$

On $\Sigma_{00}$ one has $\vec Q\cdot\vec Q=0$; both matrices are trace-free, $A^2=0$ and $L_{\mathrm{axf}}^2=0$, with rank one and two respectively for $\vec Q\neq0$, and zero at the origin. Since $\Sigma_{00}\subset\mathbb{B}_{V}$, these are the matrix forms of the whole stratum.

**Quaternion.** With $q_t,q_k\in\mathbb{R}$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
q_t&-q_x&-q_y&-q_z\\
q_x&q_t&-q_z&q_y\\
q_y&q_z&q_t&-q_x\\
q_z&-q_y&q_x&q_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
q_t-iq_z&-iq_x-q_y\\
-iq_x+q_y&q_t+iq_z
\end{pmatrix}.
$$

On $\Sigma_{00}$ one has $q_t=q_x=q_y=q_z=0$: both matrices are zero.

**Anti-quaternion.** With $Q_t=ir_t$ and $Q_k=ir_k$,

$$
L_{\mathrm{axf}}(\tilde Q)=
i\begin{pmatrix}
r_t&-r_x&-r_y&-r_z\\
r_x&r_t&-r_z&r_y\\
r_y&r_z&r_t&-r_x\\
r_z&-r_y&r_x&r_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
ir_t+r_z&r_x-ir_y\\
r_x+ir_y&ir_t-r_z
\end{pmatrix}.
$$

On $\Sigma_{00}$ one has $r_t=r_x=r_y=r_z=0$: both matrices are zero.

## Summary

| question | answer |
|---|---|
| definition | $\Sigma_{00}=\{N=0,\ B^2=0\}$ |
| three descriptions | $\tilde Q^2=0$; $Q_t=0$ and $\vec Q^2=0$; the pure stratum with the origin adjoined |
| index | two on every non-zero element, one at the origin; $\tilde Q^3=0\iff\tilde Q^2=0$ |
| parametrisation | $\tilde Q=r(\vec u+i\vec u_\perp)$, $r\geq0$, $\vec u\perp\vec u_\perp$ real unit vectors; every nilpotent is $\digamma_{\mathrm{scl}}g(\vec e_x+i\vec e_y)$ with $g\in SO(3)$ |
| geometry | complex cone of complex dimension $2$ and real dimension $4$; smooth off $0$, singular only at $0$ |
| elements | non-zero nilpotents of index two, plus the origin |
| annihilators | two distinct planes of dimension $2$ meeting in $\mathbb{C}\tilde Q$, exchanged by the conjugation |
| centraliser | $\mathbb{C}[\tilde Q]$, with idempotents $0$ and $e_t$ |
| Peirce form | purely off-diagonal; no Peirce decomposition relative to $\tilde Q$ off the origin |
| spectrum | $\{0\}$, minimal polynomial $X^2$ |
| subspaces | $\mathbb{B}_{V}$: the whole stratum, $\vec Q\cdot\vec Q=0$; $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$, $\mathbb{B}_{C}$, $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$: only the origin |
| matrix models | $L_{\mathrm{axf}}^2=0$ and $L^2=0$ with characteristic polynomial $X^4$, rank $2$; $A^2=0$ with characteristic polynomial $X^2$, rank $1$; all zero at the origin |
| multiplication | $\Sigma_{00}\cdot\Sigma_{00}\subseteq\{0\}\cup\Sigma_{01}$ |
| relation to the cones | $\Sigma_{00}=\mathcal{N}\cap\mathcal S$, with the two cones tangent along the whole stratum |
| place in the arrangement | the only stratum on which both answers are negative |

The stratum is the doubly degenerate stratum: the set of square-zero elements, the intersection of the two cones, the locus on which invertibility and spectral separation are both answered in the negative, and the one place where the origin, a semisimple point, sits among the defective ones.

**In one line.** A nilpotent is $\tilde Q=Q_te_t+\vec Q$ with $Q_t=0$ and $\vec Q^2=0$: purely vector, isotropic for $Q_x^2+Q_y^2+Q_z^2$, of index two, norm- and Non-Radial. It is a zero divisor with $\tilde Q^2=0$, rank-two one-sided multiplications, a plane centraliser holding no non-trivial idempotent, and no eigenbasis. The nilpotents are the pure stratum of the null cone, $\mathcal{N}\cap\mathcal S$ off the origin: a complex cone of complex dimension two, parametrised by $r(\vec u+i\vec u_\perp)$, smooth off the apex and singular there; products of two nilpotents are either $0$ or scaled idempotents of $\Sigma_{01}$, and on a real form only the origin survives.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Sigma_{ij}$ | the stratum with $i=1$ iff $\langle\tilde Q\rangle_{\natural}\neq0$, $j=1$ iff $B^2\neq0$ |
| $\Sigma_{00}$ | the doubly degenerate stratum, this article |
| $\mathcal{N}=\{N=0\}$ | the null cone of the quaternionic norm |
| $\mathcal S=\{B^2=0\}$ | the non-radial cone |
| $\mathcal{N}_{\mathrm p}$ | the pure stratum of the null cone, $\Sigma_{00}\setminus\{0\}$ |
| $\vec\Pi_{\mathrm{nil}}$ | a non-zero pure vector with $\vec\Pi_{\mathrm{nil}}^2=0$ |
| $r,\vec u,\vec u_\perp$ | the parametrisation $\tilde Q=r(\vec u+i\vec u_\perp)$, $r\geq0$, $\vec u\perp\vec u_\perp$ real unit vectors |
| $\vec u_{\mathrm r}$; $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ | a declared real unit axis and an orthonormal pair perpendicular to it; $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(\pm\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$ |
| $\mathsf M_2(\tilde Q)$ | the defining representation $Q_tI_2-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$ |
| $L_{\tilde Q}$, $R_{\tilde Q}$ | left and right multiplication |
| $A(\tilde Q)=\ker L_{\tilde Q}$ | the left annihilator, a right ideal |
| $B(\tilde Q)=\ker R_{\tilde Q}$ | the right annihilator, a left ideal |
| $\digamma_{\mathrm{scl}}$; $\digamma_{\mathrm{ptc}}$ | the coefficient of a shape in the element, and the potency $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}$; on this stratum every non-zero scalar is a potency |
| $\nabla N$, $\nabla B^2$ | the algebraic gradients $2(Q_t,\vec Q)$ and $2(0,\vec Q)$ |

## Further Reading

- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), for $\Sigma_{11}$, the generic stratum that avoids both cones.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the stratum $\Sigma_{10}$ and its Jordan part.
- [Regularity and Non-Regularity in the Biquaternion Algebra](regularity-and-non-regularity-in-the-biquaternion-algebra.html), for the quaternionic norm, the null cone and its pure and non-pure strata.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the stratum as a whole: the equation, the three strata, the geometry and the Jordan basis.
- [The Peirce Index as a Pair of Weights](the-peirce-index-as-a-pair-of-weights.html), for the mixed Peirce units $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(\pm\vec u_{\mathrm{r}2}+i\vec u_{\mathrm{r}3})$ at a declared axis.
- [Matrix Representations Conventions](matrix-representations-conventions.html), for the defining representation $\mathsf M_2$ and the Pauli convention used in the matrix image of the standard nilpotent.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the spectral criterion, the two cases and the degenerate cone.
- [Relations between the N Norm and the Regular and Radial Strata](relations-between-the-n-norm-and-the-regular-and-radial-strata.html), for the independence of the two cones, the nilpotent intersection and the four strata.
- [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html), for the nilpotent stratum as a class of zero divisors, with the status table.
- [The Complete Polar Decomposition of a Regular Biquaternion](the-complete-polar-decomposition-of-a-regular-biquaternion.html), for the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{N}$ and the unit factor of norm one.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce corners and their dimensions.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html), for the place of $\langle\tilde Q\rangle_{\natural}$ among the four norms and of $B^2$ outside them.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the companion stratum $\Sigma_{01}$, the scaled idempotents and their products.
- [Relations between the Biquaternion Exponential and the Fourier Kernel](relations-between-the-biquaternion-exponential-and-the-fourier-kernel.html), for the exponential as a Fourier kernel, the root supplied by the element and the Hermitian norm of the flow.
- [Potency, the N Norm and the Regular and Radial Strata](potency-the-n-norm-and-the-regular-and-radial-strata.html), for the classification of every element and the place of $\Sigma_{00}$ in it.
