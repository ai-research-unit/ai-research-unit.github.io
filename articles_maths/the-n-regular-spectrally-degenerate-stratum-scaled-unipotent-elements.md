# __The N-Regular, Spectrally Degenerate Stratum: Scaled Unipotent Elements__

## Introduction

This is stratum $10$ of the four-stratum arrangement of the two quadratic conditions

$$
\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2,\qquad B^2=Q_x^2+Q_y^2+Q_z^2,
$$

the stratum on which the quaternionic norm does not vanish and the vector square does. It is the difference of the spectral-degenerate cone and the null cone,

$$
\Sigma_{10}=\mathcal S\setminus\mathcal N,
$$

and it is one of the two **mixed** strata: the two strata on which the norm problem and the spectral problem give different answers. Its partner is $\Sigma_{01}=\mathcal N\setminus\mathcal S$; the two together are the witness that the problems are independent. The vocabulary, the two cones and the naming convention are those of *N-Regularity and N-Degeneracy in the Biquaternion Algebra* and *The Spectrum of a Biquaternion*. The opposite corner $\Sigma_{00}$ is treated in *The N-Degenerate, spectrally degenerate stratum: Nilpotent Elements* and $\Sigma_{01}$ in *The N-Degenerate, spectrally regular stratum: Scaled Idempotent Elements*.

Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, and $\tilde Q=Q_te_t+\vec Q$; the conjugation is ${}^{\natural}$; the quaternionic norm is $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$, central; and the product is the plain product unless stated otherwise. The null cone is $\mathcal N=\{N=0\}$; the spectral-degenerate cone is $\mathcal S=\{B^2=0\}$; **spectrally degenerate** means $B^2=0$, and it is a statement about the spectrum, not about diagonalisability.

**The name.** The elements of the stratum are $Q_tu$ with $u$ unipotent, $(u-e_t)^2=0$, so the stratum is the *unipotent line* over the punctured scalar line: it contains the unipotents and also their scalings $\digamma_{\mathrm{scl}} u$, which satisfy $(\tilde Q-\digamma_{\mathrm{scl}} e_t)^2=0$ rather than $(\tilde Q-e_t)^2=0$. The name is exact up to one potency. Each element is unipotent at exactly one potency, $\digamma_{\mathrm{ptc}}=1/Q_t$, equivalently at the one coefficient $\digamma_{\mathrm{scl}}=Q_t$, and at no other. That is the word of the title: the stratum is the set of **scaled unipotents**, the non-zero complex multiples of the unipotents, and the trivial unipotent $e_t$ is one of them, at $\digamma_{\mathrm{ptc}}=1$. The stratum contains $e_t$, the trivial unipotent, which is why it is not made of defective elements only. The four names are defined and compared in *The N-Regular, spectrally regular stratum: Apotent Elements*, §*The Name: Potent and Apotent*.

## Definition and Characterisation

**Definition.** The stratum $\Sigma_{10}$ is

$$
\Sigma_{10}=\{N\neq0,\ B^2=0\}=\{Q_t^2+B^2\neq0,\ B^2=0\}.
$$

**Theorem (five descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $\tilde Q\in\Sigma_{10}$;

(ii) $B^2=0$ and $Q_t\neq0$;

(iii) $\tilde Q=Q_t(e_t+\vec\Pi_{\mathrm{nil}})$ with $Q_t\in\mathbb{C}^\times$ and $\vec\Pi_{\mathrm{nil}}$ a pure nilpotent, $\vec\Pi_{\mathrm{nil}}^2=0$;

(iv) $\tilde Q=Q_tu$ with $Q_t\in\mathbb{C}^\times$ and $u$ a unipotent element, $(u-e_t)^2=0$;

(v) $\tilde Q$ is invertible whose two eigenvalues coincide at $Q_t$.

*Proof.* (i) $\iff$ (ii): on $B^2=0$ one has $\langle\tilde Q\rangle_{\natural}=Q_t^2$, so $\langle\tilde Q\rangle_{\natural}\neq0$ exactly when $Q_t\neq0$. (ii) $\iff$ (iii): the vector part is pure, and $\vec Q^2=-B^2e_t=0$, so $\vec\Pi_{\mathrm{nil}}=\vec Q$ is nilpotent; conversely $B^2=0$ follows from $\vec\Pi_{\mathrm{nil}}^2=0$. (iii) $\iff$ (iv): $u=e_t+\vec\Pi_{\mathrm{nil}}$ has $u-e_t$ nilpotent, and conversely. (ii) $\iff$ (v): with $B^2=0$ the characteristic polynomial is $X^2-2Q_tX+Q_t^2=(X-Q_t)^2$, so both eigenvalues are $Q_t$; and $\langle\tilde Q\rangle_{\natural}=Q_t^2\neq0$ makes $\tilde Q$ an invertible element.

**Corollary (positive characterisation).** The stratum is the non-zero complex cone over the unipotent variety:

$$
\Sigma_{10}=\{Q_tu\ :\ Q_t\in\mathbb{C}^\times,\ (u-e_t)^2=0\}.
$$

The pair $(Q_t,u)$ is determined by $\tilde Q$: the scalar part gives $Q_t$, and $u=\tilde Q/Q_t$. So the description is a bijection.

**Corollary (automatic scalar part).** Every element of the stratum has $Q_t\neq0$. The non-vanishing of the scalar part is not an extra condition: on $\mathcal S$ it is exactly the norm-regularity condition. The stratum is the part of $\mathcal S$ on which the scalar part survives.

**Remark (two orbits).** The unipotent variety is $\{e_t\}$ together with a single orbit of the group of invertibles: a non-zero pure nilpotent generates a minimal left ideal, and the group of invertibles is transitive on the minimal left ideals. The stratum is the union of the corresponding two orbits of $\mathbb{C}^\times\times\mathbb{B}^\times$ acting by scaling and inner automorphisms: the scalar line, and the cone over the non-trivial unipotents.

## Geometry

**Theorem (the cone and its vertex).** $\mathcal S=\{B^2=0\}$ is the cone in $\mathbb{C}^4$ over the smooth conic $\{Q_x^2+Q_y^2+Q_z^2=0\}\subset\mathbb{P}^2$, with vertex the scalar line $\mathbb{C}e_t$. Its singular locus is exactly that line. The stratum $\Sigma_{10}=\mathcal S\setminus\Sigma_{00}\subset\mathcal S$ is Zariski-open, of complex dimension $3$ and real dimension $6$, connected, and it contains the singular locus of $\mathcal S$ with the origin removed.

*Proof.* The gradient of $B^2$ is $2(0,\vec Q)$, which vanishes exactly on $\vec Q=0$, the scalar line; off that line the cone is smooth, and the projection to $\mathbb{P}^2$ exhibits it as the cone over the conic. In $\mathcal S$ one has $\langle\tilde Q\rangle_{\natural}=Q_t^2$, so $\mathcal N\cap\mathcal S=\{Q_t=0,\ B^2=0\}=\Sigma_{00}$, and $\Sigma_{10}=\{Q_t\neq0\}$ is Zariski-open in $\mathcal S$. Its dimension is that of $\mathcal S$, namely $4-1=3$ over $\mathbb{C}$ and $6$ over $\mathbb{R}$. It is connected because it is $\mathbb{C}^\times$ times the punctured nilpotent cone, both factors connected.

**Parametrisation.** The map

$$
\mathbb{C}^\times\times\mathcal N_{\mathrm{nil}}\longrightarrow\Sigma_{10},\qquad (Q_t,n)\mapsto Q_te_t+n,\qquad
\mathcal N_{\mathrm{nil}}=\{n\in\mathbb{B}_{V}\ :\ n^2=0\},
$$

with $\mathbb{B}_{V}\subset\mathbb{B}$ the vector subspace, is a bijection: the scalar part recovers $Q_t$, the vector part recovers $n$. The stratum is therefore the **product variety**

$$
\Sigma_{10}\cong\mathbb{C}^\times\times\mathcal N_{\mathrm{nil}},
$$

and an element of it is an arbitrary non-zero scalar part plus an arbitrary nilpotent vector part:

$$
\boxed{\ \tilde Q=Q_te_t+n,\qquad Q_t\in\mathbb{C}^\times,\quad n\in\mathbb{B}_{V},\quad n^2=0.\ }
$$

The scalar line is the factor $n=0$, namely $\mathbb{C}^\times e_t$, and the defective part is $n\neq0$. The pure nilpotent cone is the cone over a smooth conic in $\mathbb{P}^2$, of complex dimension $2$ and real dimension $4$; the $\mathbb{C}^\times$ factor adds $2$ real dimensions. The count is $2+4=6$, in agreement with the theorem. The coefficient of the unipotent shape is the scalar part itself, $\digamma_{\mathrm{scl}}=Q_t$: the scale is unique, because $\operatorname{Sc}(u)=1$ for every unipotent $u$.

**The angular form.** With the nilpotent cone in its parametrisation $n=r(\vec u+i\vec u_\perp)$ of *The N-Degenerate, spectrally degenerate stratum: Nilpotent Elements*, §*Parametrisation*, the stratum reads

$$
\boxed{\ \tilde Q=Q_te_t+r(\vec u+i\vec u_\perp),\qquad Q_t\in\mathbb{C}^\times,\quad r\geq0,\quad \vec u\perp\vec u_\perp,\quad |\vec u|=|\vec u_\perp|=1,\ }
$$

with $1+2+1=4$ real parameters for the nilpotent part — one for $r$, two for the axis $\vec u\in S^2$, one for $\vec u_\perp$ on the circle $S^1\subset\vec u^\perp$ — and two more for $Q_t$: six in all, the real dimension of the stratum.

**Remark (a cone with the apex removed).** The stratum is stable under every non-zero complex scalar and under no zero scalar: $0\cdot\tilde Q=0$ lies in $\Sigma_{00}$. It is a cone with its apex deleted, and the apex belongs to its closure.

**Remark (two pieces, one of them singular).** The scalar line $\{\vec Q=0\}\cap\Sigma_{10}$ is the vertex of $\mathcal S$ minus its apex; it lies in the stratum and is part of its singular locus. The Jordan part $\{\vec Q\neq0\}$ is the smooth part of $\mathcal S$. This is the geometric origin of the split in the next section.

## The Two Regimes

The stratum is not homogeneous in its spectral behaviour, although it is homogeneous under the group of invertibles. It splits by the vector part:

$$
\Sigma_{10}=\Sigma_{10}^{\mathrm{s}}\sqcup\Sigma_{10}^{\mathrm{J}}.
$$

This split is the spectral refinement of the stratum: the scalar and Jordan strata are separated by the minimal polynomial, not by the two predicates.

### The scalar line

**Definition.** $\Sigma_{10}^{\mathrm{s}}=\{\tilde Q=Q_te_t\ :\ Q_t\in\mathbb{C}^\times\}$.

**Properties.** These elements are central and semisimple, with minimal polynomial $X-Q_t$, not $(X-Q_t)^2$: the eigenvalue is repeated but the element is diagonalisable. The centraliser is all of $\mathbb{B}$, and every idempotent commutes with $\tilde Q$. The spectral idempotent is $e_t$ itself, and it is unique; what is **not unique** is its refinement: every orthogonal pair $\tilde\Pi_{\mathrm{id},1+}\tilde\Pi_{\mathrm{id},2}=e_t$ gives

$$
\tilde Q=Q_t\tilde\Pi_{\mathrm{id},1}+Q_{t}\tilde\Pi_{\mathrm{id},2}
$$

with the same coefficient on both terms, and the pair is not determined by $\tilde Q$. The canonical Peirce decomposition attached to $\tilde Q$ has the **one-term** form $\tilde Q=Q_te_t$; every two-term refinement is non-unique.

This is the sharpest warning in the arrangement: $\mathcal S$ is not the locus of non-diagonalisable elements. The identity $e_t$ lies here, with $Q_t=1$, spectrum $\{1\}$ and a repeated eigenvalue, and it is invertible. The punctured scalar line is the only place in the algebra where a non-zero element admits several two-term Peirce decompositions with commuting idempotents.

### The Jordan part

**Definition.** $\Sigma_{10}^{\mathrm{J}}=\{\tilde Q=Q_te_t+\vec\Pi_{\mathrm{nil}}\ :\ Q_t\in\mathbb{C}^\times,\ \vec\Pi_{\mathrm{nil}}\neq0,\ \vec\Pi_{\mathrm{nil}}^2=0\}$.

**Properties.** These elements are defective. From $(\tilde Q-Q_te_t)^2=\vec\Pi_{\mathrm{nil}}^2=0$ and $\tilde Q\neq Q_te_t$, the minimal polynomial is $(X-Q_t)^2$: a single Jordan block of size two with eigenvalue $Q_t$.

**Centraliser.** An element $X=x_0e_t+\vec x$ commutes with $\tilde Q$ exactly when $\vec x\times\vec\Pi_{\mathrm{nil}}=0$, that is, exactly when $\vec x$ is a multiple of $\vec\Pi_{\mathrm{nil}}$. The centraliser is therefore the plane

$$
\mathbb{C}[\tilde Q]=\{a e_t+b\vec\Pi_{\mathrm{nil}}\ :\ a,b\in\mathbb{C}\}\cong\mathbb{C}[\varepsilon]/(\varepsilon^2),
$$

the dual numbers. Its only idempotents are $0$ and $e_t$: from $a^2=a$ and $2ab=b$ one obtains $(a,b)=(0,0)$ or $(1,0)$. Hence **no non-trivial idempotent commutes with $\tilde Q$**, and $\tilde Q$ admits **no non-trivial Peirce decomposition attached to it**.

**Peirce form.** A non-zero nilpotent generates a minimal left ideal, so there is an idempotent $e$ with $\vec\Pi_{\mathrm{nil}}=e\vec\Pi_{\mathrm{nil}}(e_t-e)$. Relative to that $e$ the Peirce form of $\tilde Q$ is diagonal plus off-diagonal:

$$
e\tilde Qe=Q_te,\qquad
e\tilde Q(e_t-e)=\vec\Pi_{\mathrm{nil}},\qquad
(e_t-e)\tilde Qe=0,\qquad
(e_t-e)\tilde Q(e_t-e)=Q_t(e_t-e).
$$

The semisimple part $Q_te_t$ is diagonal and the nilpotent part sits wholly in one mixed corner. This is the closest available structure to a spectral decomposition, and it is not one: the off-diagonal component does not vanish.

**The spectral decomposition.** It exists only on the scalar line, and only in the one-term form $\tilde Q=Q_te_t$; the two-projector refinement is non-unique. On the Jordan part it fails: the only idempotents in the centraliser are $0$ and $e_t$, so no pair of non-trivial orthogonal idempotents summing to $e_t$ is attached to $\tilde Q$. There is no eigenbasis either: the eigenspace of $L_{\tilde Q}$ for $Q_t$ is the left annihilator of $\vec\Pi_{\mathrm{nil}}$, a complex plane of dimension $2$, and a basis of eigenvectors would need four independent vectors in it.

**Powers and inverse.** From $(\tilde Q-Q_te_t)^2=\vec\Pi_{\mathrm{nil}}^2=0$, for $n\geq1$,
$$
\tilde Q^n=Q_t^ne_t+nQ_t^{n-1}\vec\Pi_{\mathrm{nil}},\qquad
\tilde Q^{-1}=\frac{1}{Q_t}e_t-\frac{1}{Q_t^2}\vec\Pi_{\mathrm{nil}}.
$$

**The unipotent reading.** Put $u=e_t+\vec\Pi_{\mathrm{nil}}/Q_t$, so that $\tilde Q=\digamma_{\mathrm{scl}}u$ at the coefficient $\digamma_{\mathrm{scl}}=Q_t$. Then $u$ is unipotent, of spectrum $\{1\}$, and

$$
u^2=e_t+2\frac{\vec\Pi_{\mathrm{nil}}}{Q_t}=2u-e_t,\qquad
u^{-1}=e_t-\frac{\vec\Pi_{\mathrm{nil}}}{Q_t}=2e_t-u,
$$

the second from $(e_t+n)(e_t-n)=e_t-n^2=e_t$. The inverse of $\tilde Q$ is therefore

$$
\tilde Q^{-1}=\frac{2e_t-u}{Q_t},
$$

which is the formula above read through the shape: inverting a scaled unipotent inverts the coefficient and reflects the unipotent about $e_t$.

### The split

$\Sigma_{10}^{\mathrm{s}}$ is a closed complex submanifold of the stratum, of complex dimension $1$; its complement $\Sigma_{10}^{\mathrm{J}}$ is open and dense, of complex dimension $3$. The scalar part is central and semisimple, the Jordan part is regular in the sense $\vec Q\neq0$ and defective. The union is the whole stratum, and the two pieces meet only in the limit: a sequence of Jordan elements with $\vec\Pi_{\mathrm{nil}}\to0$ converges to a point of the scalar line.

## Peirce Data

**The stratum contains two Peirce behaviours. On the scalar line every idempotent commutes with $\tilde Q$ and the Peirce matrix is $Q_tI$. On the Jordan part no non-trivial idempotent commutes with $\tilde Q$, and the Peirce matrix relative to a nilpotent-generated idempotent is a single Jordan block.**

### Peirce data on the scalar line

Let $\tilde Q=Q_te_t$ with $Q_t\neq0$. Every idempotent commutes with $\tilde Q$, so every complete pair is a Peirce pair relative to $\tilde Q$. Relative to any complete pair $(e,f)$,

$$
e\tilde Qe=Q_te,\qquad
e\tilde Qf=0,\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf,
$$

and the Peirce matrix is $Q_tI$ in every Peirce basis. The spectral decomposition has one term, $\tilde Q=Q_te_t$; a two-term refinement $Q_t\tilde\Pi_{\mathrm{id},1}+Q_{t}\tilde\Pi_{\mathrm{id},2}$ exists for every orthogonal pair summing to $e_t$ and is not determined by $\tilde Q$. The Peirce data therefore see a repeated eigenvalue as a repeated diagonal entry, and the freedom of the refinement as the freedom of the Peirce pair.

### Peirce data on the Jordan part

Let $\tilde Q=Q_te_t+\vec\Pi_{\mathrm{nil}}$ with $\vec\Pi_{\mathrm{nil}}^2=0$, $\vec\Pi_{\mathrm{nil}}\neq0$ and $Q_t\neq0$. Its centraliser is $\mathbb{C}[\tilde Q]=\{ae_t+b\vec\Pi_{\mathrm{nil}}\}$, the dual numbers, whose only idempotents are $0$ and $e_t$. Hence no non-trivial idempotent commutes with $\tilde Q$ and there is no non-trivial Peirce decomposition attached to $\tilde Q$.

A non-zero nilpotent generates a minimal left ideal, so there is an idempotent $e$ with $\vec\Pi_{\mathrm{nil}}=e\vec\Pi_{\mathrm{nil}}(e_t-e)$. With $f=e_t-e$ the Peirce form is

$$
e\tilde Qe=Q_te,\qquad
e\tilde Qf=\vec\Pi_{\mathrm{nil}},\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf.
$$

The semisimple part is diagonal and the nilpotent part lies in one mixed corner; in the corner coordinates fixed by $(e,\vec\Pi_{\mathrm{nil}})$ and $(f,\vec X)$, where $\vec X$ spans $f\mathbb{B}e$, the Peirce matrix of $\tilde Q$ is the single block

$$
\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}=J_2(Q_t).
$$

**No eigenbasis.** The construction needs a root $\vec{Ζ}=-i\vec Q/B$, and here $B=0$. The root is undefined, and the regular construction attaches no Peirce pair to $\tilde Q$. The Hermitian form attaches one, and the canonical Jordan basis of *The Jordan Basis of a Spectrally Degenerate Biquaternion* exists; what fails is the eigenbasis. This is the spectral particularity of the stratum: the norm is non-zero, so the element is invertible, and still no eigenbasis is attached to it.

### Peirce coordinates

At the standard frame $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec e_z)$, $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(\pm\vec e_x+i\vec e_y)$, every element is

$$
\tilde Q=X_{11}\tilde\Pi_{\mathrm{id},+}+X_{12}\vec\Pi_{\mathrm{nil},+}+X_{21}\vec\Pi_{\mathrm{nil},-}+X_{22}\tilde\Pi_{\mathrm{id},-},
$$

with the Peirce coordinates $X_{kl}\in\mathbb{C}$ of *The Jordan Basis of a Spectrally Degenerate Biquaternion*. Writing

$$
X_{11}=Q_t-i\alpha,\qquad X_{22}=Q_t+i\alpha,\qquad X_{12}=\beta-i\gamma,\qquad X_{21}=-\beta-i\gamma,
$$

so that $2Q_t=X_{11}+X_{22}$ and $(\alpha,\beta,\gamma)$ is the vector part read in the frame order $(z,x,y)$, the two conditions are

$$
B^2=\alpha^2+\beta^2+\gamma^2,\qquad \tilde Q\in\Sigma_{10}\iff \alpha^2+\beta^2+\gamma^2=0\ \text{and}\ Q_t\neq0.
$$

In the Peirce frame, therefore, the stratum is the **isotropic cone of $\mathbb{C}^3$** in the transverse coordinates crossed with the punctured scalar line: the diagonal entries are $Q_t\mp i\alpha$, with $\alpha$ the diagonal asymmetry, and the mixed ones are $\beta-i\gamma$ and $-\beta-i\gamma$. This is the coordinate form of the product variety $\Sigma_{10}\cong\mathbb{C}^\times\times\mathcal N_{\mathrm{nil}}$ of §*Geometry*: the transverse coordinates lie on $B^2=0$, and the scalar coordinate is free and non-zero.

## Multiplication and Inversion

**Products stay off the null cone.** The norm is multiplicative, so for $\tilde Q,\tilde Q_2\in\Sigma_{10}$,

$$
\langle\tilde Q_2\tilde Q\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}\neq0,
$$

and the product lies in the group of invertibles $\mathbb{B}^\times=\Sigma_{10}\sqcup\Sigma_{11}$. All three outcomes inside the group of invertibles occur.

**Theorem (what products do).**

$$
\Sigma_{10}\cdot\Sigma_{10}\subseteq\Sigma_{10}\cup\Sigma_{11},
$$

and the product of two elements of the stratum can lie in $\Sigma_{10}^{\mathrm{s}}$, can lie in $\Sigma_{10}^{\mathrm{J}}$, and can lie in $\Sigma_{11}$.

*Witnesses.* Write $\tilde Q=Q_t(e_t+\vec\Pi_{\mathrm{nil}})$ with $\vec\Pi_{\mathrm{nil}}^2=0$. Then

$$
\tilde Q^2=Q_t^2(e_t+2\vec\Pi_{\mathrm{nil}}+\vec\Pi_{\mathrm{nil}}^2)=Q_t^2(e_t+2\vec\Pi_{\mathrm{nil}}),
$$

whose vector part squares to $4Q_t^2\vec\Pi_{\mathrm{nil}}^2=0$ and whose norm is $Q_t^4\neq0$: the square lies in $\Sigma_{10}$, and in $\Sigma_{10}^{\mathrm{J}}$ when $\vec\Pi_{\mathrm{nil}}\neq0$. For the scalar line, $Q_te_t\cdot Q'_te_t=QQ'_te_t\in\Sigma_{10}^{\mathrm{s}}$. For the exit to $\Sigma_{11}$, take

$$
\tilde Q_2=e_t+\vec e_x+i\vec e_y,\qquad \tilde Q=e_t+i\vec e_x+\vec e_y,
$$

both in $\Sigma_{10}^{\mathrm{J}}$ since $1+i^2=0$ and $i^2+1=0$. Their product is

$$
\tilde Q_2\tilde Q=(1-2i)e_t+(1+i)\vec e_x+(1+i)\vec e_y+2\vec e_z,
$$

with $B^2=4+4i\neq0$ and $\langle\tilde Q\rangle_{\natural}=1$. So the product lies in $\Sigma_{11}$.

**Inversion stays inside the stratum.** Since $\langle\tilde Q\rangle_{\natural}=Q_t^2\neq0$, every element of the stratum is invertible, with

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{\langle\tilde Q\rangle_{\natural}}
=\frac{Q_t-\vec\Pi_{\mathrm{nil}}}{Q_t^2}
=\frac{1}{Q_t}\left(e_t-\frac{\vec\Pi_{\mathrm{nil}}}{Q_t}\right).
$$

The element $-\vec\Pi_{\mathrm{nil}}$ is again nilpotent, so $\tilde Q^{-1}\in\Sigma_{10}$; it lies in the scalar line exactly when $\tilde Q$ does.

**Consequence.** The stratum is **closed under inversion and not closed under multiplication**. It is a symmetric subset of the group of invertibles, not a subgroup. The only part of it closed under both is the punctured scalar line $\Sigma_{10}^{\mathrm{s}}$, a subgroup isomorphic to $\mathbb{C}^\times$.

## Relation to the Two Cones

**The stratum is the complement of one cone inside the other.** As point sets,

$$
\Sigma_{10}=\mathcal S\setminus\mathcal N,\qquad
\mathcal S=\Sigma_{00}\sqcup\Sigma_{10}.
$$

The closure of $\Sigma_{10}$ is $\mathcal S$; the boundary it loses is exactly $\Sigma_{00}$, the nilpotent stratum.

**Transversality, and where it fails.** The gradients are

$$
\nabla N=2(Q_t,\vec Q),\qquad \nabla B^2=2(0,\vec Q).
$$

On the Jordan part both gradients are non-zero and they are proportional only if $Q_t=0$; since $Q_t\neq0$ there, the two gradients are independent. The stratum nevertheless lies on $\mathcal S$ and off $\mathcal N$, so it is disjoint from the null cone; the two cones themselves intersect only on $\Sigma_{00}$. On the scalar line $\nabla B^2=0$: the spectral cone is singular there, so transversality is not defined, and the stratum runs along the vertex of $\mathcal S$. The tangency of the two cones is confined to $\Sigma_{00}$, where the two gradients coincide.

**Independence witness.** Every element of the stratum is a **unit with a repeated eigenvalue**. The standard examples are

$$
\tilde Q=e_t+\vec e_x+i\vec e_y,\qquad N=1,\qquad B^2=0,\qquad (\tilde Q-e_t)^2=0,
$$

a single Jordan block with eigenvalue $1$, and the identity $e_t$ itself, a semisimple unit with a repeated eigenvalue and no defect at all. Neither is a zero divisor; both lie on the spectral-degenerate cone. This is the half of the independence proof that the null cone cannot supply.

**Vertex warning.** The singular locus of $\mathcal S$ is the scalar line, and $\Sigma_{10}$ contains all of it except the origin. The scalar part is semisimple. So $\mathcal S$, and this stratum in particular, is **not** the set of non-diagonalisable elements; that set is the union of the Jordan part and the nilpotent stratum. Spectral degeneracy is the vanishing of the discriminant, not the failure of diagonalisability.

**Real slices.** On a real slice — $\mathbb{B}_{\Phi}$ with basis $ie_t,\vec e_x,\vec e_y,\vec e_z$, where the scalar part is imaginary and the vector part real, or $\mathbb{B}_{\Psi}$ with basis $e_t,i\vec e_x,i\vec e_y,i\vec e_z$, where the scalar part is real and the vector part imaginary — the vector coordinates are real up to the factor $i$, so $B^2=\pm(q_x^2+q_y^2+q_z^2)$ and it vanishes only at $\vec q=0$. The stratum meets a real slice in its scalar line alone:

$$
\boxed{\ \Sigma_{10}\cap\mathbb{B}_{\Phi}=i\mathbb{R}^\times e_t,\qquad \Sigma_{10}\cap\mathbb{B}_{\Psi}=\mathbb{R}^\times e_t,\ }
$$

the punctured time axis, with norm $N=-a^2$ on the first and $N=a^2$ on the second; it is non-zero either way, so every point of the intersection is in the stratum. This is the rest frame of the companion reading. The defective part $n\neq0$ is a genuinely complex object, exactly as the non-zero nilpotents are: it needs one real and one imaginary vector component, of equal norm and perpendicular.

## Comparison with the Other three strata

| stratum | conditions | elements | spectrum | Peirce decomposition | product |
|---|---|---|---|---|---|
| **doubly regular** $\Sigma_{11}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2\neq0$ | $\lambda_+e_++\lambda_-e_-$, $\lambda_\pm$ distinct and non-zero | $\{\lambda_+,\lambda_-\}$, distinct and non-zero | exists, unique | stays in $\mathbb{B}^\times$; lands in $\Sigma_{11}$ or $\Sigma_{10}$ |
| **norm-degenerate, spectrally regular** $\Sigma_{01}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2\neq0$ | $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$, $\digamma_{\mathrm{scl}}\neq0$, $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent; the scaled idempotents | $\{\digamma_{\mathrm{scl}},0\}$, $\digamma_{\mathrm{scl}}\neq0$ | exists, unique; one term vanishes | stays on $\mathcal N$; lands in $\Sigma_{01}$, $0$ or $\Sigma_{00}\setminus\{0\}$ |
| **norm-regular, spectrally degenerate** $\Sigma_{10}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2=0$ | $Q_tu$, $u$ unipotent; the scaled unipotents | $\{Q_t\}$, repeated, $Q_t\neq0$ | fails on $\Sigma_{10}^{\mathrm{J}}$, one-term and non-unique on $\Sigma_{10}^{\mathrm{s}}$ | stays in $\mathbb{B}^\times$; lands in $\Sigma_{11}$ or $\Sigma_{10}$ |
| **doubly degenerate** $\Sigma_{00}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2=0$ | non-zero nilpotents of index two, plus the origin | $\{0\}$ | fails off the origin | lands in $0$ or $\Sigma_{01}$ |

**The two mixed strata.** $\Sigma_{01}$ and $\Sigma_{10}$ are the independence witnesses: $\Sigma_{01}$ is norm-degenerate with a full eigenbasis, $\Sigma_{10}$ is norm-regular with none. Neither cone contains the other, and these are the strata that show it.

**Position among the four strata.** Stratum $10$ is the **scaled unipotent stratum**, the **degenerate half of the group of invertibles**, $\mathbb{B}^\times=\Sigma_{10}\sqcup\Sigma_{11}$, and it has two strata: the punctured scalar line $\Sigma_{10}^{\mathrm{s}}$ and the Jordan part $\Sigma_{10}^{\mathrm{J}}$. These are strata of the stratum, not strata of their own: both have $\langle\tilde Q\rangle_{\natural}\neq0$ and $B^2=0$, so no predicate separates them. The split is by the minimal polynomial and is recorded in *Relations between the N Norm and Spectral Regularity and Degeneracy*, §*The Chain of Invariants*.

## Consequences

**Eigenbasis.** It fails on the Jordan part, where the element is a single Jordan block; it exists trivially on the scalar line, where the one-term decomposition into eigenspaces is all there is and any two-term refinement is non-unique. There is no genuine two-term spectral decomposition anywhere in the stratum.

**The flow.** There is no root on the stratum, and no frequency. On the Jordan part the exponential is the truncated

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec Q\right),\qquad \vec Q^2=0,
$$

and on the scalar line it is $e^{\theta Q_t}e_t$. The Hermitian norm on the Jordan part, $\langle\tilde X\rangle_*=\operatorname{Sc}(\tilde X\tilde X^*)$, is

$$
\langle e^{\theta\tilde Q}\rangle_*=\lvert e^{\theta Q_t}\rvert^2\left(1+\lvert\theta\rvert^2\lVert\vec Q\rVert^2\right),
$$

which is polynomial in $\theta$; it grows even when $Q_t$ is purely imaginary. The flow is never oscillatory, and no Fourier basis is attached to the element.

**Polar decomposition.** It exists throughout the stratum, because $\langle\tilde Q\rangle_{\natural}\neq0$ and the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}\neq0$ is defined; the modulus–unit polar decomposition of *The Complete Polar Decomposition of an N-Regular Biquaternion* applies. This is the stratum's positive feature and its sharpest contrast with $\Sigma_{01}$: there the eigenbasis exists and the polar decomposition does not; here the polar decomposition exists and the eigenbasis does not.

**One-sided operators.** Since $\tilde Q$ is invertible, $L_{\tilde Q}$ and $R_{\tilde Q}$ are bijections of complex rank $4$, with zero kernel, and both annihilators are $\{0\}$. The spectral defectivity is invisible to the one-sided structure: on $\Sigma_{10}$ and on $\Sigma_{11}$ alike, both multiplications are invertible. No ideal-theoretic condition can detect a repeated eigenvalue.

**The degenerate half of the group of invertibles.** The group of invertibles splits as $\mathbb{B}^\times=\Sigma_{10}\sqcup\Sigma_{11}$. The stratum $\Sigma_{10}$ is the degenerate half: closed under inversion, not under multiplication, and made of the invertibles whose two eigenvalues have merged.

## The Generators, the Eigenvalues, and the Element

The nilpotent generator is the vector part,

$$
\boxed{\ \vec\Pi_{\mathrm{nil}}=\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad \vec\Pi_{\mathrm{nil}}^2=0,\qquad Q_t\neq0\ }
$$

Choose an idempotent $e$ with $\vec\Pi_{\mathrm{nil}}=e\vec\Pi_{\mathrm{nil}}(e_t-e)$, put $f=e_t-e$, and let $\vec X$ span the opposite mixed corner $f\mathbb{B}e$. The four Peirce generators of the pair $(e,f)$ are $e,\vec\Pi_{\mathrm{nil}},\vec X,f$, and the Peirce form is

$$
\boxed{\ e\tilde Qe=Q_t\,e,\qquad e\tilde Qf=\vec\Pi_{\mathrm{nil}},\qquad f\tilde Qe=0,\qquad f\tilde Qf=Q_t\,f\ }
$$

The eigenvalue is repeated:

$$
\boxed{\ \lambda=Q_t\ \text{with multiplicity }2,\qquad \lambda^2=\langle\tilde Q\rangle_{\natural}\ }
$$

On $\mathbb{B}$, the operators $L_{\tilde Q}$ and $R_{\tilde Q}$ have the single eigenvalue $Q_t$, of multiplicity four. There is no Q-adapted root, and no eigenbasis off the scalar line, because $B=0$. On the scalar line every basis diagonalises $L_{\tilde Q}$, but the two eigenvalues coincide and no spectral pair is singled out. In the Peirce basis $(e,\vec\Pi_{\mathrm{nil}},\vec X,f)$ relative to the pair $(e,f)$ the element is the sum

$$
\boxed{\ \tilde Q=Q_t\,e+1\cdot\vec\Pi_{\mathrm{nil}}+0\cdot\vec X+Q_t\,f\ }
$$

The diagonal entries carry the eigenvalue $Q_t$; the nilpotent generator is the off-diagonal term, and its coefficient $1$ is a normalisation, not an eigenvalue. The pair $(e,f)$ is not unique, but the displayed sum does not depend on the choice, because $e+f=e_t$ and $\vec\Pi_{\mathrm{nil}}=\tilde Q-Q_t e_t$. On the scalar line $\vec\Pi_{\mathrm{nil}}=0$ the element is $\tilde Q=Q_te_t$, and the sum collapses to $Q_t\,e+Q_t\,f$.

**The standard representative.** The pair $(e,f)$ and the corner vector $\vec X$ are not functions of $\tilde Q$: they are a frame group, and the Peirce form above is the invariant statement. For the standard element

$$
\boxed{\ \tilde Q=Q_te_t+r(\vec e_x+i\vec e_y),\qquad \vec\Pi_{\mathrm{nil}}=r(\vec e_x+i\vec e_y),\qquad r>0\ }
$$

with $r$ the magnitude of the nilpotent part — not the coefficient $\digamma_{\mathrm{scl}}=Q_t$ of the unipotent shape — one choice of frame group is

$$
\boxed{\ e=\frac12(e_t+i\vec e_z)\ }
$$

$$
\boxed{\ f=\frac12(e_t-i\vec e_z)\ }
$$

$$
\boxed{\ \vec X=\frac12(\vec e_x-i\vec e_y),\qquad \vec X\in f\mathbb{B}e,\quad \vec X^2=0\ }
$$

reproduces the Peirce form and the sum: $e\tilde Qe=Q_te$, $e\tilde Qf=\vec\Pi_{\mathrm{nil}}$, $f\tilde Qe=0$, $f\tilde Qf=Q_tf$, and $\tilde Q=Q_te+\vec\Pi_{\mathrm{nil}}+Q_tf$.

## The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the element has the form

$$
\tilde Q=q_t e_t+i\vec q,\qquad q_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3,
$$

so $B^2=-|\vec q|^2$ and $N=q_t^2-|\vec q|^2$. The conditions $B^2=0$ and $N\neq0$ give $\vec q=0$ and $q_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{\Psi}=\mathbb{R}^{\times}e_t.
$$

A parametrisation is

$$
\tilde Q=q_t e_t,\qquad q_t\in\mathbb{R}^{\times}.
$$

The unipotent shape is $u=e_t$, the coefficient is $Q_t=q_t$, the spectrum is the repeated real eigenvalue $\{q_t\}$, and $N=q_t^2>0$.

Multiplication by $i$ gives $q_t e_t\mapsto i q_t e_t$. Since

$$
N(i\tilde Q)=-N(\tilde Q),\qquad B^2(i\tilde Q)=-B^2(\tilde Q),
$$

the vanishing and non-vanishing of both invariants is unchanged. Multiplication by $i$ therefore preserves $\Sigma_{10}$ as a set and swaps its Hermitian and anti-Hermitian halves; it does not permute the four strata. The inverse move is multiplication by $-i$, since $i^2=-1$.

## The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the element has the form

$$
\tilde Q=i r_t e_t+\vec r,\qquad r_t\in\mathbb{R},\quad \vec r\in\mathbb{R}^3,
$$

so $B^2=|\vec r|^2$ and $N=|\vec r|^2-r_t^2$. The conditions $B^2=0$ and $N\neq0$ give $\vec r=0$ and $r_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{\Phi}=i\mathbb{R}^{\times}e_t.
$$

A parametrisation is

$$
\tilde Q=i r_t e_t,\qquad r_t\in\mathbb{R}^{\times}.
$$

The unipotent shape is $u=e_t$, the coefficient is $Q_t=ir_t$, the spectrum is the repeated eigenvalue $\{ir_t\}$, and $N=-r_t^2<0$. Multiplication by $-i$ returns $i r_t e_t\mapsto r_t e_t$.

The two identities $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$ again show that the stratum is preserved and its two halves are swapped, not that the four strata are permuted. The inverse move is multiplication by $-i$, since $i^2=-1$.

The non-scalar Jordan part of the stratum has $\vec Q\neq0$ and $B^2=0$; it needs at least one real and one imaginary vector component and is therefore not in either pure stratum. The two pure intersections are the real and imaginary punctured scalar axes; the remaining points of the scalar line $\mathbb{C}^{\times}e_t$, with both a real and an imaginary scalar part, are mixed.

## Summary

| question | answer |
|---|---|
| definition | $\Sigma_{10}=\{N\neq0,\ B^2=0\}$ |
| descriptions | $\mathcal S\setminus\mathcal N$; $Q_t\neq0$ on $\mathcal S$; $Q_t(e_t+\vec\Pi_{\mathrm{nil}})$ with $\vec\Pi_{\mathrm{nil}}^2=0$; $Q_tu$ with $u$ unipotent; unit with spectrum $\{Q_t\}$ |
| spectrum | $\{Q_t\}$, repeated; $\eta^2-2Q_t\eta+Q_t^2=(\eta-Q_t)^2$ |
| minimal polynomial | $(X-Q_t)^2$ on the Jordan part, $X-Q_t$ on the scalar line |
| invertibility | $\langle\tilde Q\rangle_{\natural}=Q_t^2\neq0$: invertible, never a zero divisor |
| parametrisation | $\tilde Q=Q_te_t+n$, $Q_t\in\mathbb{C}^\times$, $n^2=0$; $\Sigma_{10}\cong\mathbb{C}^\times\times\mathcal N_{\mathrm{nil}}$; angular form $\tilde Q=Q_te_t+r(\vec u+i\vec u_\perp)$ |
| coefficient | $\digamma_{\mathrm{scl}}=Q_t$, unique, the scalar part |
| Peirce coordinates | $B^2=\alpha^2+\beta^2+\gamma^2$; the stratum is $\alpha^2+\beta^2+\gamma^2=0$ with $Q_t\neq0$ |
| real slices | $\mathbb{R}^\times e_t$ on $\mathbb{B}_{\Psi}$, $i\mathbb{R}^\times e_t$ on $\mathbb{B}_{\Phi}$: the punctured time axis, the rest frame |
| geometry | Zariski-open in $\mathcal S$; complex cone of complex dimension $3$ and real dimension $6$; connected; contains the punctured scalar line, the singular locus of $\mathcal S$ |
| regimes | $\Sigma_{10}^{\mathrm{s}}$: scalar, semisimple, non-unique spectral idempotents, dimension $1$, closed; $\Sigma_{10}^{\mathrm{J}}$: Jordan, defective, dual-number centraliser, dimension $3$, open dense |
| Peirce decomposition | the spectral pair fails on the Jordan part; there the Hermitian form selects a canonical pair and a Jordan basis (see *The Jordan Basis of a Spectrally Degenerate Biquaternion*); one-term and non-unique on the scalar line |
| annihilators | both zero: the element is invertible |
| multiplication | $\Sigma_{10}\cdot\Sigma_{10}\subseteq\Sigma_{10}\cup\Sigma_{11}$, with all three outcomes; inverse-closed, not product-closed |
| relation to the cones | $\Sigma_{10}=\mathcal S\setminus\mathcal N$; gradients independent on the Jordan part; singular on the scalar line; intersection and tangency only on $\Sigma_{00}$ |
| place in the arrangement | the Jordan and scalar strata: units with a repeated eigenvalue |

The stratum is the scaled unipotent stratum. It is the non-zero scalar cone over the unipotent elements, the complement of the nilpotent stratum inside the spectral-degenerate cone, and the degenerate half of the group of invertibles. Its elements are exactly the invertibles whose two eigenvalues are equal: invertibility survives, the spectral separation fails. It contains, in its scalar line, the identity and the whole singular locus of the spectral cone, and it is the sharpest reminder that spectral degeneracy and non-diagonalisability are not the same property.

**In one line.**

$$
\boxed{\ \Sigma_{10}=\{Q_te_t+n:\ Q_t\in\mathbb{C}^\times,\ n^2=0\}=\mathbb{C}^\times\times\mathcal N_{\mathrm{nil}}=\{Q_te_t+r(\vec u+i\vec u_\perp)\}\ }
$$

A scaled unipotent is an **invertible** element whose spectrum is a single repeated value $Q_t\neq0$; its vector part is an arbitrary nilpotent, and its coefficient is its scalar part, $\digamma_{\mathrm{scl}}=Q_t$. On a real slice only the punctured time axis survives, $\mathbb{R}^\times e_t$ on $\mathbb{B}_{\Psi}$ and $i\mathbb{R}^\times e_t$ on $\mathbb{B}_{\Phi}$, which is the rest frame of the companion reading.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Sigma_{ij}$ | the stratum with $i=1$ iff $\langle\tilde Q\rangle_{\natural}\neq0$, $j=1$ iff $B^2\neq0$ |
| $\Sigma_{10}$ | the norm-regular, spectrally degenerate stratum, this article |
| $\mathcal N=\{N=0\}$ | the null cone of the quaternionic norm |
| $\mathcal S=\{B^2=0\}$ | the spectral-degenerate cone |
| $\Sigma_{10}^{\mathrm{s}}=\mathbb{C}^\times e_t$ | the scalar line |
| $\Sigma_{10}^{\mathrm{J}}$ | the Jordan part, $\vec\Pi_{\mathrm{nil}}\neq0$ |
| $\vec\Pi_{\mathrm{nil}}$ | a pure nilpotent, $\vec\Pi_{\mathrm{nil}}^2=0$ |
| $n$; $\mathcal N_{\mathrm{nil}}$ | the vector part as a nilpotent, $n=\vec\Pi_{\mathrm{nil}}$; the nilpotent cone $\{n\in\mathbb{B}_{V}:n^2=0\}$ |
| $r,\vec u,\vec u_\perp$ | the angular form $n=r(\vec u+i\vec u_\perp)$, $r\geq0$, $\vec u\perp\vec u_\perp$ real unit vectors |
| $X_{kl}$ | the Peirce coordinates at the standard frame, $\tilde Q=X_{11}\tilde\Pi_{\mathrm{id},+}+X_{12}\vec\Pi_{\mathrm{nil},+}+X_{21}\vec\Pi_{\mathrm{nil},-}+X_{22}\tilde\Pi_{\mathrm{id},-}$ |
| $\alpha,\beta,\gamma$ | the transverse coordinates, $X_{11}=Q_t-i\alpha$, $X_{22}=Q_t+i\alpha$, $X_{12}=\beta-i\gamma$, $X_{21}=-\beta-i\gamma$; $B^2=\alpha^2+\beta^2+\gamma^2$ |
| $\digamma_{\mathrm{scl}}$ | the coefficient of the unipotent shape, $\digamma_{\mathrm{scl}}=Q_t$ on this stratum |
| $u=e_t+\vec\Pi_{\mathrm{nil}}$ | a unipotent element, $(u-e_t)^2=0$ |
| $Q_t$ | the scalar part, non-zero on the stratum |
| $L_{\tilde Q}$, $R_{\tilde Q}$ | left and right multiplication, both invertible on the stratum |

## Further Reading

- [The N-Degenerate, spectrally degenerate stratum: Nilpotent Elements](the-n-degenerate-spectrally-degenerate-stratum-nilpotent-elements.html), for $\Sigma_{00}$, the nilpotents and the origin.
- [The N-Degenerate, spectrally regular stratum: Scaled Idempotent Elements](the-n-degenerate-spectrally-regular-stratum-scaled-idempotent-elements.html), for the partner mixed stratum $\Sigma_{01}$, the scaled idempotents.
- [N-Regularity and N-Degeneracy in the Biquaternion Algebra](n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html), for the null cone, its two strata and the group of invertibles.
- [The Jordan Basis of a Spectrally Degenerate Biquaternion](the-jordan-basis-of-a-spectrally-degenerate-biquaternion.html), for the stratum as a whole: the equation, the three strata, the geometry and the Jordan basis.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the spectral criterion, the discriminant and the spectral-degenerate cone.
- [Relations between the N Norm and Spectral Regularity and Degeneracy](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html), for the four strata and the comparison of the two cones.
- [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html), for the two zero-divisor classes and their status against the norm and the spectrum.
- [The Product of Two Unipotent Elements and Its Spectrum](the-product-of-two-unipotent-elements-and-its-spectrum.html), for the product law on the Jordan part, its spectrum and the defective locus.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce corners.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt N$ and the unit factor.
- [Relations between the Biquaternion Exponential and the Fourier Kernel](relations-between-the-biquaternion-exponential-and-the-fourier-kernel.html), for the exponential as a Fourier kernel, the root supplied by the element and the Hermitian norm of the flow.
- [Potency, the N Norm and Spectral Regularity and Degeneracy](potency-the-n-norm-and-spectral-regularity-and-degeneracy.html), for the classification of every element and the place of $\Sigma_{10}$ in it.
