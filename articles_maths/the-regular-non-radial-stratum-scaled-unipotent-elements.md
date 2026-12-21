# __The Regular Non-Radial Stratum: Scaled Unipotent Elements__

## Introduction

This article treats the stratum $\Sigma_{10}$, the **regular non-radial stratum**: the elements $\tilde Q$ with

$$
N=\langle\tilde Q\rangle_{\natural}\neq0,\qquad B^2=Q_x^2+Q_y^2+Q_z^2=0 .
$$

It is the difference of the non-radial cone and the null cone, $\Sigma_{10}=\mathcal S\setminus\mathcal N$, and it is one of the two mixed strata. The arrangement, the two cones and the partition are *Introduction to the Four Strata of Regularity and Radiality*; the two conditions are *Introduction to the Four Strata of Regularity and Radiality* and *The Spectrum of a Biquaternion*.

Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, and $\tilde Q=Q_te_t+\vec Q$; the conjugation is ${}^{\natural}$ and the quaternionic norm is $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$; the product is the plain product. The null cone is $\mathcal N=\{N=0\}$ and the non-radial cone is $\mathcal S=\{B^2=0\}$.

## Potency

Every element of $\Sigma_{10}$ is a **scaled unipotent**: it is $\tilde Q=Q_tu$ with $u$ unipotent, $(u-e_t)^2=0$, and $Q_t\neq0$. The stratum contains the unipotents and their non-zero complex multiples, and $e_t$ is the trivial unipotent. The coefficient is $\alpha=Q_t$ and the rescaling scalar is $\alpha^{-1}=1/Q_t$, unique to the element. The general notion of potency, and the proof of the potency of this stratum, are in *The Potencies of the Four Strata*.

## Definition and Characterisation

**Definition.** The stratum $\Sigma_{10}$ is

$$
\Sigma_{10}=\{N\neq0,\ B^2=0\}=\{Q_t^2+B^2\neq0,\ B^2=0\}.
$$

**Theorem (seven descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $\tilde Q\in\Sigma_{10}$, the Regular Non-Radial Stratum;

(ii) $\tilde Q$ is regular and non-radial, that is $N\neq0$ and $B^2=0$;

(iii) $\tilde Q$ is a scaled unipotent;

(iv) $B^2=0$ and $Q_t\neq0$;

(v) $\tilde Q=Q_t(e_t+\vec Q_{\mathrm{nil}})$ with $Q_t\in\mathbb{C}^\times$ and $\vec Q_{\mathrm{nil}}$ a pure nilpotent, $\vec Q_{\mathrm{nil}}^2=0$;

(vi) $\tilde Q=Q_tu$ with $Q_t\in\mathbb{C}^\times$ and $u$ a unipotent element, $(u-e_t)^2=0$;

(vii) $\tilde Q$ is invertible whose two eigenvalues coincide at $Q_t$.

*Proof.* (i) $\iff$ (ii): definition of $\Sigma_{10}$. (ii) $\iff$ (iii): by the theorem of *The Potencies of the Four Strata*, §*The Potency of Each Stratum*. (ii) $\iff$ (iv): on $B^2=0$ one has $\langle\tilde Q\rangle_{\natural}=Q_t^2$, so $\langle\tilde Q\rangle_{\natural}\neq0$ exactly when $Q_t\neq0$. (iv) $\iff$ (v): the vector part is pure, and $\vec Q^2=-B^2e_t=0$, so $\vec Q_{\mathrm{nil}}=\vec Q$ is nilpotent; conversely $B^2=0$ follows from $\vec Q_{\mathrm{nil}}^2=0$. (v) $\iff$ (vi): $u=e_t+\vec Q_{\mathrm{nil}}$ has $u-e_t$ nilpotent, and conversely. (iv) $\iff$ (vii): with $B^2=0$ the characteristic polynomial is $X^2-2Q_tX+Q_t^2=(X-Q_t)^2$, so both eigenvalues are $Q_t$; and $\langle\tilde Q\rangle_{\natural}=Q_t^2\neq0$ makes $\tilde Q$ an invertible element.

**Corollary (positive characterisation).** The stratum is the non-zero complex cone over the unipotent variety:

$$
\Sigma_{10}=\{Q_tu\ :\ Q_t\in\mathbb{C}^\times,\ (u-e_t)^2=0\}.
$$

The pair $(Q_t,u)$ is determined by $\tilde Q$: the scalar part gives $Q_t$, and $u=\tilde Q/Q_t$. So the description is a bijection.

**Corollary (automatic scalar part).** Every element of the stratum has $Q_t\neq0$. The non-vanishing of the scalar part is not an extra condition: on $\mathcal S$ it is exactly the Invertibility condition. The stratum is the part of $\mathcal S$ on which the scalar part survives.

**Remark (two orbits).** The unipotent variety is $\{e_t\}$ together with a single orbit of the group of invertibles: a non-zero pure nilpotent generates a minimal left ideal, and the group of invertibles is transitive on the minimal left ideals. The stratum is the union of the corresponding two orbits of $\mathbb{C}^\times\times\mathbb{B}^\times$ acting by scaling and inner automorphisms: the central line, and the cone over the non-trivial unipotents.

## Geometry

**Theorem (the cone and its vertex).** $\mathcal S=\{B^2=0\}$ is the cone in $\mathbb{C}^4$ over the smooth conic $\{Q_x^2+Q_y^2+Q_z^2=0\}\subset\mathbb{P}^2$, with vertex the central line $\mathbb{C}e_t$. Its singular locus is exactly that line. The stratum $\Sigma_{10}=\mathcal S\setminus\Sigma_{00}\subset\mathcal S$ is Zariski-open, of complex dimension $3$ and real dimension $6$, connected, and it contains the singular locus of $\mathcal S$ with the origin removed.

*Proof.* The gradient of $B^2$ is $2(0,\vec Q)$, which vanishes exactly on $\vec Q=0$, the central line; off that line the cone is smooth, and the projection to $\mathbb{P}^2$ exhibits it as the cone over the conic. In $\mathcal S$ one has $\langle\tilde Q\rangle_{\natural}=Q_t^2$, so $\mathcal N\cap\mathcal S=\{Q_t=0,\ B^2=0\}=\Sigma_{00}$, and $\Sigma_{10}=\{Q_t\neq0\}$ is Zariski-open in $\mathcal S$. Its dimension is that of $\mathcal S$, namely $4-1=3$ over $\mathbb{C}$ and $6$ over $\mathbb{R}$. It is connected because it is $\mathbb{C}^\times$ times the punctured nilpotent cone, both factors connected.

**Remark (a cone with the apex removed).** The stratum is stable under every non-zero complex scalar and under no zero scalar: $0\cdot\tilde Q=0$ lies in $\Sigma_{00}$. It is a cone with its apex deleted, and the apex belongs to its closure.

**Remark (two pieces, one of them singular).** The scalar line $\{\vec Q=0\}\cap\Sigma_{10}$ is the vertex of $\mathcal S$ minus its apex; it lies in the stratum and is part of its singular locus. The non-scalar part $\{\vec Q\neq0\}$ is the smooth part of $\mathcal S$. This is the geometric origin of the split in the next section.

## Parametrisation

**The general parametrisation.** The map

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

The scalar line is the factor $n=0$, namely $\mathbb{C}^\times e_t$, and the defective part is $n\neq0$. The pure nilpotent cone is the cone over a smooth conic in $\mathbb{P}^2$, of complex dimension $2$ and real dimension $4$; the $\mathbb{C}^\times$ factor adds $2$ real dimensions. The count is $2+4=6$, in agreement with the theorem. The coefficient of the unipotent shape is the scalar part itself, $\alpha=Q_t$: the scale is unique, because $\operatorname{Sc}(u)=1$ for every unipotent $u$.

**The angular form.** With the nilpotent cone in its parametrisation $n=r(\vec u+i\vec u_\perp)$ of *The Non-Regular Non-Radial Stratum: Nilpotent Elements*, §*Parametrisation*, the stratum reads

$$
\boxed{\ \tilde Q=Q_te_t+r(\vec u+i\vec u_\perp),\qquad Q_t\in\mathbb{C}^\times,\quad r\geq0,\quad \vec u\perp\vec u_\perp,\quad |\vec u|=|\vec u_\perp|=1,\ }
$$

with $1+2+1=4$ real parameters for the nilpotent part — one for $r$, two for the axis $\vec u\in S^2$, one for $\vec u_\perp$ on the circle $S^1\subset\vec u^\perp$ — and two more for $Q_t$: six in all, the real dimension of the stratum.

## The Two Regimes

The stratum is not homogeneous in its spectral behaviour, although it is homogeneous under the group of invertibles. It splits by the vector part:

$$
\Sigma_{10}=\Sigma_{10}\cap\{\vec Q=0\}\sqcup\Sigma_{10}\cap\{\vec Q\neq0\}.
$$

This split is the spectral refinement of the stratum: the conditions $\vec Q=0$ and $\vec Q\neq0$ are separated by the minimal polynomial, not by the two predicates.

### The scalar line

**Definition.** $\Sigma_{10}\cap\{\vec Q=0\}=\{\tilde Q=Q_te_t\ :\ Q_t\in\mathbb{C}^\times\}$.

**Properties.** These elements are central and semisimple, with minimal polynomial $X-Q_t$, not $(X-Q_t)^2$: the eigenvalue is repeated but the element is diagonalisable. The centraliser is all of $\mathbb{B}$, and every idempotent commutes with $\tilde Q$. The spectral idempotent is $e_t$ itself, and it is unique; what is **not unique** is its refinement: every orthogonal pair $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ gives

$$
\tilde Q=Q_t\tilde\Pi_{\mathrm{id},++}+Q_{t}\tilde\Pi_{\mathrm{id},--}
$$

with the same coefficient on both terms, and the pair is not determined by $\tilde Q$. The canonical Peirce decomposition attached to $\tilde Q$ has the **one-term** form $\tilde Q=Q_te_t$; every two-term refinement is non-unique.

This is the sharpest warning in the arrangement: $\mathcal S$ is not the locus of non-diagonalisable elements. The identity $e_t$ lies here, with $Q_t=1$, spectrum $\{1\}$ and a repeated eigenvalue, and it is invertible. The punctured scalar line is the only place in the algebra where a non-zero element admits several two-term Peirce decompositions with commuting idempotents.

### The non-scalar part

**Definition.** $\Sigma_{10}\cap\{\vec Q\neq0\}=\{\tilde Q=Q_te_t+\vec Q_{\mathrm{nil}}\ :\ Q_t\in\mathbb{C}^\times,\ \vec Q_{\mathrm{nil}}\neq0,\ \vec Q_{\mathrm{nil}}^2=0\}$.

**Properties.** These elements are defective. From $(\tilde Q-Q_te_t)^2=\vec Q_{\mathrm{nil}}^2=0$ and $\tilde Q\neq Q_te_t$, the minimal polynomial is $(X-Q_t)^2$: a single Jordan block of size two with eigenvalue $Q_t$.

**Centraliser.** An element $X=x_0e_t+\vec x$ commutes with $\tilde Q$ exactly when $\vec x\times\vec Q_{\mathrm{nil}}=0$, that is, exactly when $\vec x$ is a multiple of $\vec Q_{\mathrm{nil}}$. The centraliser is therefore the plane

$$
\mathbb{C}[\tilde Q]=\{a e_t+b\vec Q_{\mathrm{nil}}\ :\ a,b\in\mathbb{C}\}\cong\mathbb{C}[\varepsilon]/(\varepsilon^2),
$$

the dual numbers. Its only solutions of the idempotent equation are $0$ and $e_t$, neither a potency idempotent: from $a^2=a$ and $2ab=b$ one obtains $(a,b)=(0,0)$ or $(1,0)$. Hence **no non-trivial idempotent commutes with $\tilde Q$**, and $\tilde Q$ admits **no non-trivial Peirce decomposition attached to it**.

**Peirce form.** A non-zero nilpotent generates a minimal left ideal, so there is an idempotent $e$ with $\vec Q_{\mathrm{nil}}=e\vec Q_{\mathrm{nil}}(e_t-e)$. Relative to that $e$ the Peirce form of $\tilde Q$ is diagonal plus off-diagonal:

$$
e\tilde Qe=Q_te,\qquad
e\tilde Q(e_t-e)=\vec Q_{\mathrm{nil}},\qquad
(e_t-e)\tilde Qe=0,\qquad
(e_t-e)\tilde Q(e_t-e)=Q_t(e_t-e).
$$

The semisimple part $Q_te_t$ is diagonal and the nilpotent part sits wholly in one mixed corner. This is the closest available structure to a spectral decomposition, and it is not one: the off-diagonal component does not vanish.

**The spectral decomposition.** It exists only on the central line, and only in the one-term form $\tilde Q=Q_te_t$; the two-projector refinement is non-unique. On the non-scalar part it fails: the only solutions of the idempotent equation in the centraliser are $0$ and $e_t$, so no pair of non-trivial potency idempotents summing to $e_t$ is attached to $\tilde Q$. There is no eigenbasis either: the eigenspace of $L_{\tilde Q}$ for $Q_t$ is the left annihilator of $\vec Q_{\mathrm{nil}}$, a complex plane of dimension $2$, and a basis of eigenvectors would need four independent vectors in it.

**Powers and inverse.** From $(\tilde Q-Q_te_t)^2=\vec Q_{\mathrm{nil}}^2=0$, for $n\geq1$,
$$
\tilde Q^n=Q_t^ne_t+nQ_t^{n-1}\vec Q_{\mathrm{nil}},\qquad
\tilde Q^{-1}=\frac{1}{Q_t}e_t-\frac{1}{Q_t^2}\vec Q_{\mathrm{nil}}.
$$

**The unipotent reading.** Put $u=e_t+\vec Q_{\mathrm{nil}}/Q_t$, so that $\tilde Q=\alpha u$ at the coefficient $\alpha=Q_t$. Then $u$ is unipotent, of spectrum $\{1\}$, and

$$
u^2=e_t+2\frac{\vec Q_{\mathrm{nil}}}{Q_t}=2u-e_t,\qquad
u^{-1}=e_t-\frac{\vec Q_{\mathrm{nil}}}{Q_t}=2e_t-u,
$$

the second from $(e_t+n)(e_t-n)=e_t-n^2=e_t$. The inverse of $\tilde Q$ is therefore

$$
\tilde Q^{-1}=\frac{2e_t-u}{Q_t},
$$

which is the formula above read through the shape: inverting a scaled unipotent inverts the coefficient and reflects the unipotent about $e_t$.

### The split

$\Sigma_{10}\cap\{\vec Q=0\}$ is a closed complex submanifold of the stratum, of complex dimension $1$; its complement $\Sigma_{10}\cap\{\vec Q\neq0\}$ is open and dense, of complex dimension $3$. The scalar part is central and semisimple, the non-scalar part is regular in the sense $\vec Q\neq0$ and defective. The union is the whole stratum, and the two pieces meet only in the limit: a sequence of non-scalar elements with $\vec Q_{\mathrm{nil}}\to0$ converges to a point of the central line.

## Peirce Data

**The stratum contains two Peirce behaviours. On the central line every idempotent commutes with $\tilde Q$ and the Peirce matrix is $Q_tI$. On the non-scalar part no non-trivial idempotent commutes with $\tilde Q$, and the Peirce matrix relative to a nilpotent-generated idempotent is a single Jordan block.**

### Peirce data on the central line

Let $\tilde Q=Q_te_t$ with $Q_t\neq0$. Every idempotent commutes with $\tilde Q$, so every complete pair is a Peirce pair relative to $\tilde Q$. Relative to any complete pair $(e,f)$,

$$
e\tilde Qe=Q_te,\qquad
e\tilde Qf=0,\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf,
$$

and the Peirce matrix is $Q_tI$ in every Peirce basis. The spectral decomposition has one term, $\tilde Q=Q_te_t$; a two-term refinement $Q_t\tilde\Pi_{\mathrm{id},++}+Q_{t}\tilde\Pi_{\mathrm{id},--}$ exists for every orthogonal pair summing to $e_t$ and is not determined by $\tilde Q$. The Peirce data therefore see a repeated eigenvalue as a repeated diagonal entry, and the freedom of the refinement as the freedom of the Peirce pair.

### Peirce data on the non-scalar part

Let $\tilde Q=Q_te_t+\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}^2=0$, $\vec Q_{\mathrm{nil}}\neq0$ and $Q_t\neq0$. Its centraliser is $\mathbb{C}[\tilde Q]=\{ae_t+b\vec Q_{\mathrm{nil}}\}$, the dual numbers, whose only solutions of the idempotent equation are $0$ and $e_t$, neither a potency idempotent. Hence no non-trivial idempotent commutes with $\tilde Q$ and there is no non-trivial Peirce decomposition attached to $\tilde Q$.

A non-zero nilpotent generates a minimal left ideal, so there is an idempotent $e$ with $\vec Q_{\mathrm{nil}}=e\vec Q_{\mathrm{nil}}(e_t-e)$. With $f=e_t-e$ the Peirce form is

$$
e\tilde Qe=Q_te,\qquad
e\tilde Qf=\vec Q_{\mathrm{nil}},\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf.
$$

The semisimple part is diagonal and the nilpotent part lies in one mixed corner; in the corner coordinates fixed by $(e,\vec Q_{\mathrm{nil}})$ and $(f,\vec X)$, where $\vec X$ spans $f\mathbb{B}e$, the Peirce matrix of $\tilde Q$ is the single block

$$
\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}=J_2(Q_t).
$$

**No eigenbasis.** The construction needs a root $\vec{Ζ}=-i\vec Q/B$, and here $B=0$. The root is undefined, and the regular construction attaches no Peirce pair to $\tilde Q$. The Hermitian form attaches one, and the canonical Jordan basis of *The Jordan Basis of a Non-Radial Biquaternion* exists; what fails is the eigenbasis. This is the spectral particularity of the stratum: the norm is non-zero, so the element is invertible, and still no eigenbasis is attached to it.

### Peirce coordinates

At the standard frame $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$, $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(+\vec e_x+i\vec e_y),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(-\vec e_x+i\vec e_y)$, every element is

$$
\tilde Q=X_{11}\tilde\Pi_{\mathrm{id},++}+X_{12}\vec\Pi_{\mathrm{nil},+-}+X_{21}\vec\Pi_{\mathrm{nil},-+}+X_{22}\tilde\Pi_{\mathrm{id},--},
$$

with the Peirce coordinates $X_{kl}\in\mathbb{C}$ of *The Jordan Basis of a Non-Radial Biquaternion*. Writing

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

and the product of two elements of the stratum can lie in $\Sigma_{10}\cap\{\vec Q=0\}$, can lie in $\Sigma_{10}\cap\{\vec Q\neq0\}$, and can lie in $\Sigma_{11}$.

*Witnesses.* Write $\tilde Q=Q_t(e_t+\vec Q_{\mathrm{nil}})$ with $\vec Q_{\mathrm{nil}}^2=0$. Then

$$
\tilde Q^2=Q_t^2(e_t+2\vec Q_{\mathrm{nil}}+\vec Q_{\mathrm{nil}}^2)=Q_t^2(e_t+2\vec Q_{\mathrm{nil}}),
$$

whose vector part squares to $4Q_t^2\vec Q_{\mathrm{nil}}^2=0$ and whose norm is $Q_t^4\neq0$: the square lies in $\Sigma_{10}$, and in $\Sigma_{10}\cap\{\vec Q\neq0\}$ when $\vec Q_{\mathrm{nil}}\neq0$. For the central line, $Q_te_t\cdot Q'_te_t=QQ'_te_t\in\Sigma_{10}\cap\{\vec Q=0\}$. For the exit to $\Sigma_{11}$, take

$$
\tilde Q_2=e_t+\vec e_x+i\vec e_y,\qquad \tilde Q=e_t+i\vec e_x+\vec e_y,
$$

both in $\Sigma_{10}\cap\{\vec Q\neq0\}$ since $1+i^2=0$ and $i^2+1=0$. Their product is

$$
\tilde Q_2\tilde Q=(1-2i)e_t+(1+i)\vec e_x+(1+i)\vec e_y+2\vec e_z,
$$

with $B^2=4+4i\neq0$ and $\langle\tilde Q\rangle_{\natural}=1$. So the product lies in $\Sigma_{11}$.

**Inversion stays inside the stratum.** Since $\langle\tilde Q\rangle_{\natural}=Q_t^2\neq0$, every element of the stratum is invertible, with

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{\langle\tilde Q\rangle_{\natural}}
=\frac{Q_t-\vec Q_{\mathrm{nil}}}{Q_t^2}
=\frac{1}{Q_t}\left(e_t-\frac{\vec Q_{\mathrm{nil}}}{Q_t}\right).
$$

The element $-\vec Q_{\mathrm{nil}}$ is again nilpotent, so $\tilde Q^{-1}\in\Sigma_{10}$; it lies in the central line exactly when $\tilde Q$ does.

**Consequence.** The stratum is **closed under inversion and not closed under multiplication**. It is a symmetric subset of the group of invertibles, not a subgroup. The only part of it closed under both is the punctured scalar line $\Sigma_{10}\cap\{\vec Q=0\}$, a subgroup isomorphic to $\mathbb{C}^\times$.

## Products of Two Unipotents and Their Spectrum

The unipotent elements are the elements $U=e_t+\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}$ a pure nilpotent, $\vec Q_{\mathrm{nil}}^2=0$; they are the norm-one part of the non-scalar part of the stratum (the non-trivial ones have $\vec Q_{\mathrm{nil}}\neq0$). They are units of norm one, their spectrum is the double eigenvalue $1$, and the non-trivial ones have minimal polynomial $(X-1)^2$. The product of two non-trivial unipotents is again a unit of norm one, but it is not usually unipotent. One complex number decides its spectrum.

**Conventions for this section.** The product is the plain product; $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ and the matrix model is the $M_2(\mathbb{C})$ Pauli model, with $\det\mathsf M_2(\tilde Q)=N(\tilde Q)$ and $\operatorname{Tr}\mathsf M_2(\tilde Q)=2Q_t$. The norm-one group is $\mathbb{B}^{\times}_1=\{N=1\}\cong SL_2(\mathbb{C})$. The dot product is $\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}=\sum_k\upsilon_{1k}\upsilon_{2k}$, and $\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})=-\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}$.

**The spectral criterion on the slice.** On $N=1$ the characteristic polynomial is $p_{\tilde Q}(X)=X^2-2Q_tX+1$, of discriminant $\Delta=4(Q_t^2-1)=-4B^2$, and the element is defective exactly when $B^2=0$ and $\vec Q\neq0$, which forces $Q_t=\pm1$. The part $Q_t=1$ consists of the unipotents $e_t+\vec Q_{\mathrm{nil}}$, and the part $Q_t=-1$ of their negatives.

| element | $Q_t$ | $B^2$ | spectrum | minimal polynomial |
|---|---|---|---|---|
| $e_t$ | $1$ | $0$ | $\{1\}$ | $X-1$ |
| $e_t+\vec Q_{\mathrm{nil}}$ | $1$ | $0$ | $\{1\}$ | $(X-1)^2$ |
| $-e_t$ | $-1$ | $0$ | $\{-1\}$ | $X+1$ |
| $-e_t+\vec Q_{\mathrm{nil}}$ | $-1$ | $0$ | $\{-1\}$ | $(X+1)^2$ |

**Theorem (the product).** Let $\vec Q_{\mathrm{nil},1},\vec Q_{\mathrm{nil},2}$ be non-zero pure nilpotents, $U_i=e_t+\vec Q_{\mathrm{nil},i}$, $T=U_1U_2$, and $t=2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})$. Then

(i) $T=e_t+\vec Q_{\mathrm{nil},1}+\vec Q_{\mathrm{nil},2}+\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2}$;

(ii) $2\operatorname{Sc}T=2+t$ and $\det\mathsf{M}_2(T)=1$;

(iii) the characteristic polynomial is

$$
p_T(\lambda)=\lambda^2-(2+t)\lambda+1,
$$

with discriminant $\Delta=t(t+4)$;

(iv) the scalar part and the vector square are

$$
Q_t=1+\frac t2,\qquad B^2(T)=-\frac{t(t+4)}4;
$$

(v) with $s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}$, one has $t=-2s$ and

$$
B^2(T)=s(2-s).
$$

*Proof.* The expansion is the product. Since $\vec Q_{\mathrm{nil},i}$ is a pure vector, $2\operatorname{Sc}\vec Q_{\mathrm{nil},i}=0$, and since $\vec Q_{\mathrm{nil},i}^2=0$, $\det\mathsf{M}_2(U_i)=N(U_i)=1$. Hence $2\operatorname{Sc}T=2+t$ and $\det\mathsf{M}_2(T)=1$. The characteristic polynomial of the $2\times2$ image is $\lambda^2-2\operatorname{Sc}T\,\lambda+\det T$, which gives (iii), and its discriminant is $(2+t)^2-4=t(t+4)$. The scalar part is $Q_t=1+t/2$. The product is a unit of norm one, because the norm is multiplicative and $N(U_i)=1$; hence $B^2(T)=N(T)-Q_t^2=1-Q_t^2=-t(t+4)/4$. Finally, $\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})=-\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}$ gives $t=-2s$, and substitution gives $B^2(T)=s(2-s)$.

**Remark (the product law on the sector).** For $\tilde Q_i=Q_{ti}(e_t+\vec Q_{\mathrm{nil},i})$, *The Complete Polar Decomposition of a Regular Biquaternion*, §*The Group Law*, proves

$$
B^2(\tilde Q_1\tilde Q_2)=Q_{t1}^2Q_{t2}^2\,s(2-s),\qquad s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}.
$$

On the norm-one slice $Q_{t1}=Q_{t2}=1$, and $t=-2s$; the two formulas agree. The sector's criterion that the product stays on the non-radial cone exactly when $s=0$ or $s=2$ is the present criterion $t=0$ or $t=-4$.

**Theorem (defective or regular).** With $T=U_1U_2$ and $t=2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})$:

(i) if $t\notin\{0,-4\}$, then $T$ is regular, with two distinct eigenvalues;

(ii) if $t=0$, then $T$ has the single eigenvalue $1$; it is $e_t$ exactly when $\vec Q_{\mathrm{nil},2}=-\vec Q_{\mathrm{nil},1}$, and otherwise it is a non-trivial unipotent, hence defective;

(iii) if $t=-4$, then $T$ has the single eigenvalue $-1$; it is $-e_t$ times a non-trivial unipotent, hence defective, and $T=-e_t$ is impossible.

*Proof.* (i) The discriminant $t(t+4)$ is non-zero, so the two roots of $p_T$ are distinct; a $2\times2$ matrix with distinct eigenvalues is diagonalisable, hence semisimple.

(ii) For $t=0$, $p_T(\lambda)=(\lambda-1)^2$. A semisimple element with this spectrum is $e_t$. If $T=e_t$, then $U_2=U_1^{-1}=e_t-\vec Q_{\mathrm{nil},1}$, so $\vec Q_{\mathrm{nil},2}=-\vec Q_{\mathrm{nil},1}$; conversely this choice gives $T=e_t$. If $T\neq e_t$, the minimal polynomial is $(X-1)^2$, so $T-e_t$ is a non-zero nilpotent and $T$ is a non-trivial unipotent.

(iii) For $t=-4$, $p_T(\lambda)=(\lambda+1)^2$. A semisimple element with this spectrum is $-e_t$. If $T=-e_t$, then $U_2=-U_1^{-1}=-e_t+\vec Q_{\mathrm{nil},1}$, whose scalar part is $-1$, but $U_2=e_t+\vec Q_{\mathrm{nil},2}$ has scalar part $1$; contradiction. Hence $T\neq-e_t$, the minimal polynomial is $(X+1)^2$, and $T=-e_t+M$ with $M^2=0$, $M\neq0$, that is $T=-(e_t-M)$ with $e_t-M$ unipotent.

| $t$ | $p_T(\lambda)$ | $T$ | type |
|---|---|---|---|
| $t\notin\{0,-4\}$ | two distinct roots | regular | semisimple |
| $t=0$, $\vec Q_{\mathrm{nil},2}=-\vec Q_{\mathrm{nil},1}$ | $(\lambda-1)^2$ | $e_t$ | scalar |
| $t=0$, $\vec Q_{\mathrm{nil},2}\neq-\vec Q_{\mathrm{nil},1}$ | $(\lambda-1)^2$ | non-trivial unipotent | defective |
| $t=-4$ | $(\lambda+1)^2$ | $-e_t$ times a non-trivial unipotent | defective |

**Theorem (the regular spectrum).** Let $t\notin\{0,-4\}$. The eigenvalues of $T$ are

$$
\lambda_\pm=1+\frac t2\pm\frac12\sqrt{t(t+4)},\qquad \lambda_+\lambda_-=1.
$$

(i) If $t$ is real and $-4<t<0$, the eigenvalues are non-real conjugates on the unit circle, $\lambda_-=\bar\lambda_+=\lambda_+^{-1}$; this is the **unit-circle type**.

(ii) If $t$ is real and $t>0$ or $t<-4$, the eigenvalues are real and reciprocal; they are both positive for $t>0$ and both negative for $t<-4$; this is the **real type**.

(iii) If $t$ is not real, the eigenvalues are non-real and reciprocal, with $\lvert\lambda_\pm\rvert\neq1$; this is the **non-real type**.

*Proof.* The formula is the quadratic formula for $p_T$, and the product of the roots is the constant term, one.

(i) For real $t$ in $(-4,0)$, $\Delta=t(t+4)<0$, so the roots are non-real conjugates; a conjugate pair with product one has modulus one.

(ii) For real $t$ outside $[-4,0]$, $\Delta>0$, so the roots are real and distinct; their product is one, so they are reciprocal. For $t>0$, $Q_t=1+t/2>1$ and both roots are positive; for $t<-4$, $Q_t<-1$ and both are negative.

(iii) If $t$ is not real, the roots cannot be real, since their sum $2+t=2Q_t$ would then be real. They are reciprocal because the product is one. If $\lvert\lambda\rvert=1$, then $1/\lambda=\bar\lambda$, so the two roots are $\lambda$ and $\bar\lambda$, and their sum $2Q_t$ is real, which forces $t$ real; contradiction. Hence $\lvert\lambda\rvert\neq1$.

| $t$ | $Q_t$ | spectrum | type |
|---|---|---|---|
| real, $-4<t<0$ | $-1<Q_t<1$ | $Q_t\pm iB$, $\lvert\lambda\rvert=1$ | unit circle |
| real, $t>0$ | $Q_t>1$ | real, reciprocal, positive | real |
| real, $t<-4$ | $Q_t<-1$ | real, reciprocal, negative | real |
| not real | not real | non-real, reciprocal, $\lvert\lambda\rvert\neq1$ | non-real |

**Remark (the special line $t=-2+ib$).** On this line, $Q_t=ib/2$ is purely imaginary and $B^2=1+b^2/4>0$ is real positive, but the eigenvalues are $i(b/2\pm\sqrt{1+b^2/4})$, purely imaginary and reciprocal. They are not on the unit circle unless $b=0$. Thus $B^2>0$ alone does not imply the unit-circle type; the reality of $Q_t$ is also needed. For the product, $Q_t$ is real exactly when $t$ is real.

**The sign of the pairing.** In terms of $s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}=-t/2$, the criterion reads as follows.

| $s$ | $t=-2s$ | spectrum | type |
|---|---|---|---|
| real, $s<0$ | $t>0$ | real, reciprocal, positive | real, positive |
| real, $0<s<2$ | $-4<t<0$ | unit circle | unit circle |
| real, $s>2$ | $t<-4$ | real, reciprocal, negative | real, negative |
| not real | not real | non-real, reciprocal | non-real |
| $s=0$ | $t=0$ | $\{1\}$ | trivial or non-trivial unipotent |
| $s=2$ | $t=-4$ | $\{-1\}$ | $-e_t$ times a non-trivial unipotent |

The sign of $s$ alone does not decide the type. It is positive on $(0,2)$ and on $(2,\infty)$, which give the unit-circle and the real types respectively; it is negative on $(-\infty,0)$, which gives the real type. The type is fixed by whether $s$ lies in $(0,2)$ or outside it, equivalently by the sign of $s(2-s)$ when $s$ is real; the sign of $s$ then separates the two real branches. Since $B^2(T)=s(2-s)$, the type is read off the sign of $B^2(T)$ on the real line away from the two roots.

In particular, the statement that a positive pairing gives a real spectrum and a negative pairing a unit-circle spectrum is false as stated: the positive interval $(0,2)$ gives the unit-circle type, and the positive interval $(2,\infty)$ gives the real type. The correct statement is that the unit-circle type is the interval $0<s<2$, the real type is $s<0$ or $s>2$, and the two endpoints are the scalar and defective roots.

**Examples.** Two products, differing only in the pairing of the two nilpotent parts.

*A unit-circle product.* Take $\vec Q_{\mathrm{nil},1}=\frac i2\vec e_x-\frac12\vec e_y$ and $\vec Q_{\mathrm{nil},2}=-\frac i2\vec e_x-\frac12\vec e_y$. Both are pure nilpotents: each has $B^2=(i/2)^2+(-1/2)^2=0$. Their pairing is $s=\frac i2(-\frac i2)+(-\frac12)(-\frac12)=\frac12$, hence $t=-1$. The unipotents are $U_1=e_t+\frac i2\vec e_x-\frac12\vec e_y$ and $U_2=e_t-\frac i2\vec e_x-\frac12\vec e_y$, with matrix images $\mathsf M_2(U_1)=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ and $\mathsf M_2(U_2)=\begin{pmatrix}1&0\\-1&1\end{pmatrix}$. The product is $T=U_1U_2=\frac12e_t-\vec e_y-\frac i2\vec e_z$, with $\mathsf M_2(T)=\begin{pmatrix}0&1\\-1&1\end{pmatrix}$; its invariants are $Q_t=1/2$, $B^2(T)=3/4$, $N(T)=1$, and $p_T(\lambda)=\lambda^2-\lambda+1$, with eigenvalues $e^{\pm i\pi/3}$. The product is regular and of unit-circle type.

*A real product.* Keep $\vec Q_{\mathrm{nil},1}$ and replace the second nilpotent by $\vec Q_{\mathrm{nil},3}=\frac i2\vec e_x+\frac12\vec e_y=-\vec Q_{\mathrm{nil},2}$. Then $s=-\frac12$, hence $t=1$, and $U_3=e_t+\frac i2\vec e_x+\frac12\vec e_y$, $\mathsf M_2(U_3)=\begin{pmatrix}1&0\\1&1\end{pmatrix}$. The product is $T_3=U_1U_3=\frac32e_t+i\vec e_x+\frac i2\vec e_z$, with $\mathsf M_2(T_3)=\begin{pmatrix}2&1\\1&1\end{pmatrix}$; its invariants are $Q_t=3/2$, $B^2(T_3)=-5/4$, $N(T_3)=1$, and $p_{T_3}(\lambda)=\lambda^2-3\lambda+1$, with eigenvalues $(3\pm\sqrt5)/2$. The product is regular and of real type.

| data | unit-circle example | real example |
|---|---|---|
| second nilpotent | $\vec Q_{\mathrm{nil},2}=-\frac i2\vec e_x-\frac12\vec e_y$ | $\vec Q_{\mathrm{nil},3}=\frac i2\vec e_x+\frac12\vec e_y$ |
| $s$ | $1/2$ | $-1/2$ |
| $t$ | $-1$ | $1$ |
| product | $\frac12e_t-\vec e_y-\frac i2\vec e_z$ | $\frac32e_t+i\vec e_x+\frac i2\vec e_z$ |
| $p_T$ | $\lambda^2-\lambda+1$ | $\lambda^2-3\lambda+1$ |
| spectrum | $e^{\pm i\pi/3}$ | $(3\pm\sqrt5)/2$ |
| type | unit circle | real |

**The two roots.**

*The identity at $t=0$.* At $t=0$ the product is $e_t$ or a non-trivial unipotent. Both occur, and the difference is the inverse: with $U_2=U_1^{-1}=e_t-\vec Q_{\mathrm{nil},1}$ the product is $T=e_t$; with $U_2=U_1$ the product is $T=e_t+2\vec Q_{\mathrm{nil},1}$, a non-trivial unipotent. Both have $s=0$, characteristic polynomial $(\lambda-1)^2$, norm one and scalar part one; they differ in the minimal polynomial, $X-1$ against $(X-1)^2$. The root $t=0$ is therefore not a defective locus without exception: it is the coalescence of the scalar $e_t$ and the unipotent Jordan block.

*The second root at $t=-4$.* A witness is $\vec Q_{\mathrm{nil},1}=\frac i2\vec e_x-\frac12\vec e_y$ and $\vec Q_{\mathrm{nil},4}=-\frac32i\vec e_x-\frac52\vec e_y+2i\vec e_z$. The second is a pure nilpotent, because $(-\frac32i)^2+(-\frac52)^2+(2i)^2=-\frac94+\frac{25}4-4=0$, and its pairing with $\vec Q_{\mathrm{nil},1}$ is $s=\frac i2(-\frac32i)+(-\frac12)(-\frac52)=\frac34+\frac54=2$, hence $t=-4$. The product is $T_4=U_1U_4=-e_t-2i\vec e_x-2\vec e_y=-(e_t+2i\vec e_x+2\vec e_y)$, and the bracket is unipotent, since the square of its vector part is zero. So $T_4$ is $-e_t$ times a non-trivial unipotent. The scalar $-e_t$ itself is not a product: if $U_1U_2=-e_t$, then $U_2=-U_1^{-1}=-e_t+\vec Q_{\mathrm{nil},1}$, whose scalar part is $-1$, not $1$.

**Theorem (the image of the product map).** Every element of the norm-one group except $-e_t$ is a product of two non-trivial unipotent elements. The element $-e_t$ is not.

*Proof.* Work in $M_2(\mathbb{C})$, with $I=\mathrm I_2$. If $g=-I$, suppose $g=U_1U_2$ with $U_i=I+K_i$, $K_i^2=0$. Then $U_2=-U_1^{-1}=-I+K_1$, whose trace is $-2$, while $U_2$ has trace $2$; contradiction. If $g=I$, take any non-zero nilpotent $K$ and write $I=(I+K)(I-K)$. If $g$ is unipotent and $g\neq I$, put $K=g-I$; then $K^2=0$, $K\neq0$, and $g=(I+K/2)^2$. Otherwise $g$ is neither scalar nor unipotent, so $\operatorname{Tr}g\neq2$ and $g$ is not scalar. The linear form $\digamma_{\mathrm{map}}(K)=\operatorname{Tr}(Kg)$ is non-zero on $\mathfrak{sl}_2$, because the trace pairing is non-degenerate and $g$ is not scalar. Since the nilpotent cone spans $\mathfrak{sl}_2$ (the remark below), $\digamma_{\mathrm{map}}$ is non-zero at some nilpotent $K_0$; the cone is closed under scaling, so $K=\lambda K_0$ with $\lambda=(\operatorname{Tr}g-2)/\digamma_{\mathrm{map}}(K_0)$ is a non-zero nilpotent with $\digamma_{\mathrm{map}}(K)=\operatorname{Tr}g-2$. Put $U_1=I+K$ and $X=U_1^{-1}g=(I-K)g$. Then $\operatorname{Tr}X=\operatorname{Tr}g-\operatorname{Tr}(Kg)=2$ and $\det X=1$. If $X=I$, then $g=I+K$ is unipotent, contrary to the case; so $X\neq I$, and a non-scalar element of trace $2$ and determinant $1$ is unipotent. Hence $g=U_1X$ is a product of two unipotent elements. In each construction the two factors are non-trivial: the nilpotent $K$ is chosen non-zero, and in the last case $X\neq I$.

**Remark (the spanning of $\mathfrak{sl}_2$).** The matrices

$$
A_+=\begin{pmatrix}-1&1\\-1&1\end{pmatrix},\qquad
A_-=\begin{pmatrix}1&1\\-1&-1\end{pmatrix}
$$

are nilpotent, and $A_- - A_+ = 2\operatorname{diag}(1,-1)$. Together with $E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ and $E_{21}=\begin{pmatrix}0&0\\1&0\end{pmatrix}$, which are also nilpotent, they span $\mathfrak{sl}_2$. Hence the nilpotent cone spans $\mathfrak{sl}_2$.

**Corollary.** The product map from pairs of non-trivial unipotent elements to the norm-one group is surjective onto $\mathbb{B}^{\times}_1\setminus\{-e_t\}$. In particular, every regular element and every defective element of the norm-one group occurs; the only element missed is the scalar $-e_t$.

**Scaling to the general stratum.** Every element of the non-scalar part of the stratum is $\tilde Q_2=c\,U$ with $c\in\mathbb{C}^{\times}$, $U=e_t+\vec Q_{\mathrm{nil}}$ and $\vec Q_{\mathrm{nil}}^2=0$, $\vec Q_{\mathrm{nil}}\neq0$ (§*Definition and Characterisation*). For two such elements $\tilde Q_{2,i}=c_iU_i$,

$$
\tilde Q_{2,1}\tilde Q_{2,2}=c_1c_2\,T,
$$

with $T=U_1U_2$ the product on the norm-one slice. The characteristic polynomial is

$$
p(\lambda)=\lambda^2-c_1c_2(2+t)\lambda+(c_1c_2)^2,
$$

the discriminant is $(c_1c_2)^2t(t+4)$, and the norm is $(c_1c_2)^2$. The discriminant vanishes exactly when $t(t+4)=0$, so the product is scalar or defective exactly at the two roots; the scalar exception at $t=0$ is scaled to $c_1c_2e_t$. The spectrum is scaled by the central factor $c_1c_2$: the modulus is multiplied by $\lvert c_1c_2\rvert$ and the argument is shifted by $\arg(c_1c_2)$. The unit-circle type is preserved only when $\lvert c_1c_2\rvert=1$, and the real/non-real dichotomy is preserved by a real scale but not in general by a non-real one. The three types are properties of the norm-one slice, and that is why the classification is stated there.

## Relation to the Two Cones

**The stratum is the complement of one cone inside the other.** As point sets,

$$
\Sigma_{10}=\mathcal S\setminus\mathcal N,\qquad
\mathcal S=\Sigma_{00}\sqcup\Sigma_{10}.
$$

The closure of $\Sigma_{10}$ is $\mathcal S$; the boundary it loses is exactly $\Sigma_{00}$, the nilpotent stratum.

**Independence witness.** Every element of the stratum is a **unit with a repeated eigenvalue**. The standard examples are

$$
\tilde Q=e_t+\vec e_x+i\vec e_y,\qquad N=1,\qquad B^2=0,\qquad (\tilde Q-e_t)^2=0,
$$

a single Jordan block with eigenvalue $1$, and the identity $e_t$ itself, a semisimple unit with a repeated eigenvalue and no defect at all. Neither is a zero divisor; both lie on the non-radial cone. The general independence of the two conditions is *Introduction to the Four Strata of Regularity and Radiality*.

**Vertex warning.** The singular locus of $\mathcal S$ is the central line, and $\Sigma_{10}$ contains all of it except the origin. The scalar part is semisimple. So $\mathcal S$, and this stratum in particular, is **not** the set of non-diagonalisable elements; that set is the set of elements with $\vec Q\neq0$. Non-Radiality is the vanishing of the discriminant, not the failure of diagonalisability.

**Real slices.** On a real slice — $\mathbb{B}_{\Phi}$ with basis $ie_t,\vec e_x,\vec e_y,\vec e_z$, where the scalar part is imaginary and the vector part real, or $\mathbb{B}_{\Psi}$ with basis $e_t,i\vec e_x,i\vec e_y,i\vec e_z$, where the scalar part is real and the vector part imaginary — the vector coordinates are real up to the factor $i$, so $B^2=\pm(q_x^2+q_y^2+q_z^2)$ and it vanishes only at $\vec q=0$. The stratum meets a real slice in its scalar line alone:

$$
\boxed{\ \Sigma_{10}\cap\mathbb{B}_{\Phi}=i\mathbb{R}^\times e_t,\qquad \Sigma_{10}\cap\mathbb{B}_{\Psi}=\mathbb{R}^\times e_t,\ }
$$

the punctured time axis, with norm $N=-a^2$ on the first and $N=a^2$ on the second; it is non-zero either way, so every point of the intersection is in the stratum. This is the rest frame of the companion reading. The defective part $n\neq0$ is a genuinely complex object, exactly as the non-zero nilpotents are: it needs one real and one imaginary vector component, of equal norm and perpendicular.

## Position

Stratum $10$ is the **degenerate half of the group of invertibles**, $\mathbb{B}^\times=\Sigma_{10}\sqcup\Sigma_{11}$, and it splits into the punctured scalar line $\Sigma_{10}\cap\{\vec Q=0\}$ and the non-scalar part $\Sigma_{10}\cap\{\vec Q\neq0\}$. The split is by the minimal polynomial and is recorded in *Introduction to the Four Strata of Regularity and Radiality*, §*The Chain of Invariants*.

## Consequences

**Eigenbasis.** It fails on the non-scalar part, where the element is a single Jordan block; it exists trivially on the central line, where the one-term decomposition into eigenspaces is all there is and any two-term refinement is non-unique. There is no genuine two-term spectral decomposition anywhere in the stratum.

**The flow.** There is no root on the stratum, and no frequency. On the non-scalar part the exponential is the truncated

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec Q\right),\qquad \vec Q^2=0,
$$

and on the central line it is $e^{\theta Q_t}e_t$. The Hermitian norm on the non-scalar part, $\langle\tilde X\rangle_*=\operatorname{Sc}(\tilde X\tilde X^*)$, is

$$
\langle e^{\theta\tilde Q}\rangle_*=\lvert e^{\theta Q_t}\rvert^2\left(1+\lvert\theta\rvert^2\lVert\vec Q\rVert^2\right),
$$

which is polynomial in $\theta$; it grows even when $Q_t$ is purely imaginary. The flow is never oscillatory, and no Fourier basis is attached to the element.

**Polar decomposition.** It exists throughout the stratum, because $\langle\tilde Q\rangle_{\natural}\neq0$ and the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}\neq0$ is defined; the modulus–unit polar decomposition of *The Complete Polar Decomposition of a Regular Biquaternion* applies. This is the stratum's positive feature and its sharpest contrast with $\Sigma_{01}$: there the eigenbasis exists and the polar decomposition does not; here the polar decomposition exists and the eigenbasis does not.

**One-sided operators.** Since $\tilde Q$ is invertible, $L_{\tilde Q}$ and $R_{\tilde Q}$ are bijections of complex rank $4$, with zero kernel, and both annihilators are $\{0\}$. The spectral defectivity is invisible to the one-sided structure: on $\Sigma_{10}$ and on $\Sigma_{11}$ alike, both multiplications are invertible. No ideal-theoretic condition can detect a repeated eigenvalue.

**The degenerate half of the group of invertibles.** The group of invertibles splits as $\mathbb{B}^\times=\Sigma_{10}\sqcup\Sigma_{11}$. The stratum $\Sigma_{10}$ is the degenerate half: closed under inversion, not under multiplication, and made of the invertibles whose two eigenvalues have merged.

## The Generators, the Eigenvalues, and the Element

The nilpotent generator is the vector part,

$$
\boxed{\ \vec Q_{\mathrm{nil}}=\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad \vec Q_{\mathrm{nil}}^2=0,\qquad Q_t\neq0\ }
$$

Choose an idempotent $e$ with $\vec Q_{\mathrm{nil}}=e\vec Q_{\mathrm{nil}}(e_t-e)$, put $f=e_t-e$, and let $\vec X$ span the opposite mixed corner $f\mathbb{B}e$. The four Peirce generators of the pair $(e,f)$ are $e,\vec Q_{\mathrm{nil}},\vec X,f$, and the Peirce form is

$$
\boxed{\ e\tilde Qe=Q_t\,e,\qquad e\tilde Qf=\vec Q_{\mathrm{nil}},\qquad f\tilde Qe=0,\qquad f\tilde Qf=Q_t\,f\ }
$$

The eigenvalue is repeated:

$$
\boxed{\ \lambda=Q_t\ \text{with multiplicity }2,\qquad \lambda^2=\langle\tilde Q\rangle_{\natural}\ }
$$

On $\mathbb{B}$, the operators $L_{\tilde Q}$ and $R_{\tilde Q}$ have the single eigenvalue $Q_t$, of multiplicity four. There is no Q-adapted root, and no eigenbasis off the central line, because $B=0$. On the central line every basis diagonalises $L_{\tilde Q}$, but the two eigenvalues coincide and no spectral pair is singled out. In the Peirce basis $(e,\vec Q_{\mathrm{nil}},\vec X,f)$ relative to the pair $(e,f)$ the element is the sum

$$
\boxed{\ \tilde Q=Q_t\,e+1\cdot\vec Q_{\mathrm{nil}}+0\cdot\vec X+Q_t\,f\ }
$$

The diagonal entries carry the eigenvalue $Q_t$; the nilpotent generator is the off-diagonal term, and its coefficient $1$ is a normalisation, not an eigenvalue. The pair $(e,f)$ is not unique, but the displayed sum does not depend on the choice, because $e+f=e_t$ and $\vec Q_{\mathrm{nil}}=\tilde Q-Q_t e_t$. On the central line $\vec Q_{\mathrm{nil}}=0$ the element is $\tilde Q=Q_te_t$, and the sum collapses to $Q_t\,e+Q_t\,f$.

**The standard representative.** The pair $(e,f)$ and the corner vector $\vec X$ are not functions of $\tilde Q$: they are a frame group, and the Peirce form above is the invariant statement. For the standard element

$$
\boxed{\ \tilde Q=Q_te_t+r(\vec e_x+i\vec e_y),\qquad \vec Q_{\mathrm{nil}}=r(\vec e_x+i\vec e_y),\qquad r>0\ }
$$

with $r$ the magnitude of the nilpotent part — not the coefficient $\alpha=Q_t$ of the unipotent shape — one choice of frame group is

$$
\boxed{\ e=\frac12(e_t+i\vec e_z)\ }
$$

$$
\boxed{\ f=\frac12(e_t-i\vec e_z)\ }
$$

$$
\boxed{\ \vec X=\frac12(\vec e_x-i\vec e_y),\qquad \vec X\in f\mathbb{B}e,\quad \vec X^2=0\ }
$$

reproduces the Peirce form and the sum: $e\tilde Qe=Q_te$, $e\tilde Qf=\vec Q_{\mathrm{nil}}$, $f\tilde Qe=0$, $f\tilde Qf=Q_tf$, and $\tilde Q=Q_te+\vec Q_{\mathrm{nil}}+Q_tf$.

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

In both spaces $B^2$ is, up to sign, a sum of three real squares, so $B^2=0$ forces the vector part to vanish. Multiplication by $i$ exchanges the two subspaces and negates both invariants, $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$, so it preserves every stratum and carries $\Sigma_{10}\cap\mathbb{B}_{\Psi}$ onto $\Sigma_{10}\cap\mathbb{B}_{\Phi}$.

### The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the conditions $B^2=0$ and $N\neq0$ read $|\vec q'|^2=0$ and $q_t^2-|\vec q'|^2\neq0$. The first forces $\vec q'=0$, and then the second is $q_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{\Psi}=\{q_te_t:\ q_t\in\mathbb{R}^{\times}\}=\mathbb{R}^{\times}e_t.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=q_te_t,\qquad q_t\in\mathbb{R}^{\times}.\ }
$$

There is one real parameter and the intersection has two connected components, the positive and the negative real scalar half-lines. The invariants are $B^2=0$ and $N=q_t^2>0$; the unipotent shape is $u=e_t$, the coefficient is $Q_t=q_t$, the spectrum is the single real value $\{q_t\}$ and the minimal polynomial is $X-q_t$. The element is scalar and semisimple: it is the real part of the central line $\Sigma_{10}\cap\{\vec Q=0\}$ of §*The Two Regimes*.

### The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the conditions $B^2=0$ and $N\neq0$ read $|\vec q|^2=0$ and $|\vec q|^2-q'_t{}^2\neq0$. They force $\vec q=0$ and then $q'_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{\Phi}=\{iq'_te_t:\ q'_t\in\mathbb{R}^{\times}\}=i\mathbb{R}^{\times}e_t.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=iq'_te_t,\qquad q'_t\in\mathbb{R}^{\times}.\ }
$$

Again there is one real parameter and two components. The invariants are $B^2=0$ and $N=-q'_t{}^2<0$; the spectrum is the single purely imaginary value $\{iq'_t\}$ and the minimal polynomial is $X-iq'_t$. Multiplication by $i$ sends $q_te_t$ to $iq_te_t$ and $iq'_te_t$ to $-q'_te_t$.

## The Centre Subspace and the Vector Subspace

The two subspaces are the eigenspaces of the quaternion conjugation ${}^{\natural}$ for $+1$ and $-1$:

$$
\mathbb{B}_{C}=\{\tilde Q:\tilde Q^{\natural}=\tilde Q\}=\mathbb{C}e_t,\qquad
\mathbb{B}_{V}=\{\tilde Q:\tilde Q^{\natural}=-\tilde Q\}=\{\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\}.
$$

On the centre $B^2=0$ and $N=Q_t^2$; on the vector subspace $Q_t=0$ and $N=B^2$.

### The Centre Subspace

On $\mathbb{B}_{C}$ the element is $\tilde Q=Q_te_t$ with $Q_t\in\mathbb{C}$. The vector square vanishes identically and the norm is $N=Q_t^2$, so the condition $N\neq0$ is $Q_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{C}=\{Q_te_t:\ Q_t\in\mathbb{C}^{\times}\}=\mathbb{C}^{\times}e_t.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=Q_te_t,\qquad Q_t=re^{i\theta},\quad r>0,\quad \theta\in[0,2\pi).\ }
$$

The intersection has two real parameters and is the whole scalar line $\Sigma_{10}\cap\{\vec Q=0\}$ of §*The Two Regimes*: it is the punctured vertex of the non-radial cone $\mathcal S$, and it is the singular locus of $\mathcal S$ with its apex removed. Its two real halves are $\Sigma_{10}\cap\mathbb{B}_{\Psi}$ and $\Sigma_{10}\cap\mathbb{B}_{\Phi}$; a point with $Q_t\in\mathbb{C}\setminus(\mathbb{R}\cup i\mathbb{R})$ is mixed. The spectrum is the single value $\{Q_t\}$, repeated, and the minimal polynomial is $X-Q_t$; the unipotent shape is $u=e_t$ and the scale is $Q_t$ itself.

### The Vector Subspace

On $\mathbb{B}_{V}$ the element is $\tilde Q=\vec Q$ with $\vec Q\in\mathbb{C}^3$, $Q_t=0$. Then $N=B^2$, so the two conditions $N\neq0$ and $B^2=0$ are contradictory. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{V}=\varnothing.
$$

On the vector subspace the two predicates coincide, $N=B^2$, so $\mathbb{B}_{V}$ is the disjoint union of $\{\vec Q\neq0,\ B^2\neq0\}\subset\Sigma_{11}$ and the nilpotent cone $\{\vec Q:\vec Q\cdot\vec Q=0\}\subset\Sigma_{00}$. Neither mixed stratum meets it.

## The Quaternion Subspace and the Anti-Quaternion Subspace

The two subspaces are the fixed and anti-fixed spaces of the coefficient conjugation $\bar{\cdot}$:

$$
\mathbb{B}_{H}=\{\tilde Q:\bar{\tilde Q}=\tilde Q\},\qquad
\mathbb{B}_{iH}=\{\tilde Q:\bar{\tilde Q}=-\tilde Q\}=i\mathbb{B}_{H}.
$$

On $\mathbb{B}_{H}$ the coordinates $q_t,q_x,q_y,q_z$ are real, so $B^2=|\vec q|^2$ and $N=q_t^2+|\vec q|^2$; on $\mathbb{B}_{iH}$ the element is $i(r_te_t+\vec r)$ with real coordinates, so $B^2=-|\vec r|^2$ and $N=-(r_t^2+|\vec r|^2)$.

### The Quaternion Subspace

In $\mathbb{B}_{H}$ the condition $B^2=0$ is $|\vec q|^2=0$, so $\vec q=0$; then $N=q_t^2\neq0$ is $q_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{H}=\{q_te_t:\ q_t\in\mathbb{R}^{\times}\}=\mathbb{R}^{\times}e_t=\Sigma_{10}\cap\mathbb{B}_{\Psi}.
$$

A parametrisation is $\tilde Q=q_te_t$ with $q_t\in\mathbb{R}^{\times}$, one real parameter. The element is scalar, with the repeated real eigenvalue $q_t$, the spectrum $\{q_t\}$ and the minimal polynomial $X-q_t$.

### The Anti-Quaternion Subspace

In $\mathbb{B}_{iH}$ the condition $B^2=0$ is $|\vec r|^2=0$, so $\vec r=0$; then $N=-r_t^2\neq0$ is $r_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{iH}=\{ir_te_t:\ r_t\in\mathbb{R}^{\times}\}=i\mathbb{R}^{\times}e_t=\Sigma_{10}\cap\mathbb{B}_{\Phi}.
$$

A parametrisation is $\tilde Q=ir_te_t$ with $r_t\in\mathbb{R}^{\times}$, one real parameter. The eigenvalue is $ir_t$.

**The non-scalar part is invisible on the six subspaces.** On each of the six subspaces the condition $B^2=0$ forces $\vec Q=0$: on $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ because $B^2$ is a signed sum of squares, on $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$ for the same reason, on $\mathbb{B}_{C}$ trivially, and on $\mathbb{B}_{V}$ because there $N=B^2$ and $N\neq0$ fails. Hence every point of $\Sigma_{10}$ lying in one of the six subspaces is scalar; the non-scalar part $\Sigma_{10}\cap\{\vec Q\neq0\}$ lies outside all six.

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

For $\tilde Q\in\Sigma_{10}$ one has $N=Q_t^2\neq0$ and $B^2=0$. Writing $\vec Q=(n_x,n_y,n_z)$, the vector coefficients obey $n_x^2+n_y^2+n_z^2=0$ and

$$
L_{\mathrm{axf}}(\tilde Q)=Q_t\mathrm I_4+L_{\mathrm{axf}}(\vec Q),\qquad L_{\mathrm{axf}}(\vec Q)^2=0.
$$

The characteristic polynomial is $(X-Q_t)^4$, the trace is $4Q_t$, the determinant is $Q_t^4\neq0$, and the matrix has rank four. On the central line $\vec Q=0$ it is $Q_t\mathrm I_4$, with minimal polynomial $X-Q_t$; on the non-scalar part $\vec Q\neq0$ its minimal polynomial is $(X-Q_t)^2$, and the matrix is conjugate to the direct sum of two Jordan blocks of size two at $Q_t$.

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

For $\tilde Q\in\Sigma_{10}$,

$$
A=Q_t\mathrm I_2+A_n,\qquad
A_n=\begin{pmatrix}
-in_z&-in_x-n_y\\
-in_x+n_y&in_z
\end{pmatrix},
\qquad A_n^2=0,
$$

since $A_n$ is trace-free and has determinant $B^2=n_x^2+n_y^2+n_z^2=0$. The characteristic polynomial is $(X-Q_t)^2$, the determinant is $Q_t^2\neq0$, and the rank is two. On the central line $A=Q_t\mathrm I_2$; on the non-scalar part $A$ is conjugate to the single Jordan block $\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}$. For the standard scaled unipotent $\tilde Q=Q_te_t+r(\vec e_x+i\vec e_y)$,

$$
A=\begin{pmatrix}Q_t&-2ir\\0&Q_t\end{pmatrix}.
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

For $\tilde Q\in\Sigma_{10}$ one has $A=Q_t\mathrm I_2+A_n$ with $A_n^2=0$, hence

$$
L(\tilde Q)=Q_t\mathrm I_4+\mathrm I_2\otimes A_n,\qquad (\mathrm I_2\otimes A_n)^2=0.
$$

The characteristic polynomial is $(X-Q_t)^4$, the determinant is $Q_t^4\neq0$, and the rank is four. The right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ has the same properties, with the square-zero shift $A_n^{\mathsf T}\otimes\mathrm I_2$.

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

On $\Sigma_{10}$ one has $\vec q'=0$ and $q_t\neq0$: both matrices reduce to $q_t\mathrm I_4$ and $q_t\mathrm I_2$.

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

On $\Sigma_{10}$ one has $\vec q=0$ and $q'_t\neq0$: both matrices reduce to $iq'_t\mathrm I_4$ and $iq'_t\mathrm I_2$.

**Centre.** With $Q_t\in\mathbb{C}$ and $\vec Q=0$,

$$
L_{\mathrm{axf}}(\tilde Q)=Q_t\mathrm I_4,\qquad A=Q_t\mathrm I_2.
$$

On $\Sigma_{10}$ one has $Q_t\neq0$; these are the scalar matrices of the central line $\Sigma_{10}\cap\{\vec Q=0\}$.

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

The vector subspace contains no point of $\Sigma_{10}$.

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

On $\Sigma_{10}$ one has $\vec q=0$ and $q_t\neq0$: both matrices reduce to $q_t\mathrm I_4$ and $q_t\mathrm I_2$.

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

On $\Sigma_{10}$ one has $\vec r=0$ and $r_t\neq0$: both matrices reduce to $ir_t\mathrm I_4$ and $ir_t\mathrm I_2$.

## Summary

| question | answer |
|---|---|
| definition | $\Sigma_{10}=\{N\neq0,\ B^2=0\}$ |
| descriptions | $\mathcal S\setminus\mathcal N$, i.e. regular and non-radial; scaled unipotent; $Q_t\neq0$ on $\mathcal S$; $Q_t(e_t+\vec Q_{\mathrm{nil}})$ with $\vec Q_{\mathrm{nil}}^2=0$; $Q_tu$ with $u$ unipotent; unit with spectrum $\{Q_t\}$ |
| spectrum | $\{Q_t\}$, repeated; $\eta^2-2Q_t\eta+Q_t^2=(\eta-Q_t)^2$ |
| minimal polynomial | $(X-Q_t)^2$ on the non-scalar part, $X-Q_t$ on the central line |
| invertibility | $\langle\tilde Q\rangle_{\natural}=Q_t^2\neq0$: invertible, never a zero divisor |
| parametrisation | $\tilde Q=Q_te_t+n$, $Q_t\in\mathbb{C}^\times$, $n^2=0$; $\Sigma_{10}\cong\mathbb{C}^\times\times\mathcal N_{\mathrm{nil}}$; angular form $\tilde Q=Q_te_t+r(\vec u+i\vec u_\perp)$ |
| coefficient | $\alpha=Q_t$, unique, the scalar part |
| Peirce coordinates | $B^2=\alpha^2+\beta^2+\gamma^2$; the stratum is $\alpha^2+\beta^2+\gamma^2=0$ with $Q_t\neq0$ |
| subspaces | $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{H}$: $\mathbb{R}^{\times}e_t$; $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{iH}$: $i\mathbb{R}^{\times}e_t$; $\mathbb{B}_{C}$: $\mathbb{C}^{\times}e_t$; $\mathbb{B}_{V}$: empty; the non-scalar part avoids all six |
| matrix models | all matrices are scalar plus a square-zero shift; $A$ has characteristic polynomial $(X-Q_t)^2$, determinant $Q_t^2$, rank $2$; $L_{\mathrm{axf}}$ and $L$ have $(X-Q_t)^4$, determinant $Q_t^4$, rank $4$ |
| geometry | Zariski-open in $\mathcal S$; complex cone of complex dimension $3$ and real dimension $6$; connected; contains the punctured scalar line, the singular locus of $\mathcal S$ |
| regimes | $\Sigma_{10}\cap\{\vec Q=0\}$: scalar, semisimple, non-unique spectral idempotents, dimension $1$, closed; $\Sigma_{10}\cap\{\vec Q\neq0\}$: Jordan, defective, dual-number centraliser, dimension $3$, open dense |
| Peirce decomposition | the spectral pair fails on the non-scalar part; there the Hermitian form selects a canonical pair and a Jordan basis (see *The Jordan Basis of a Non-Radial Biquaternion*); one-term and non-unique on the central line |
| annihilators | both zero: the element is invertible |
| multiplication | $\Sigma_{10}\cdot\Sigma_{10}\subseteq\Sigma_{10}\cup\Sigma_{11}$, with all three outcomes; inverse-closed, not product-closed |
| products of unipotents | $T=U_1U_2$ has $p_T(\lambda)=\lambda^2-(2+t)\lambda+1$, $t=2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})=-2s$, $\Delta=t(t+4)$; defective at $t=0,-4$, regular else; every element of $\mathbb{B}^{\times}_1$ except $-e_t$ is such a product |
| relation to the cones | $\Sigma_{10}=\mathcal S\setminus\mathcal N$; gradients independent on the non-scalar part; singular on the central line; intersection and tangency only on $\Sigma_{00}$ |
| place in the arrangement | the Jordan and scalar strata: units with a repeated eigenvalue |

The stratum is the scaled unipotent stratum. It is the non-zero scalar cone over the unipotent elements, the complement of the nilpotent stratum inside the non-radial cone, and the degenerate half of the group of invertibles. Its elements are exactly the invertibles whose two eigenvalues are equal: invertibility survives, the spectral separation fails. It contains, in its scalar line, the identity and the whole singular locus of the spectral cone, and it is the sharpest reminder that Non-Radiality and non-diagonalisability are not the same property.

**In one line.**

$$
\boxed{\ \Sigma_{10}=\{Q_te_t+n:\ Q_t\in\mathbb{C}^\times,\ n^2=0\}=\mathbb{C}^\times\times\mathcal N_{\mathrm{nil}}=\{Q_te_t+r(\vec u+i\vec u_\perp)\}\ }
$$

A scaled unipotent is an **invertible** element whose spectrum is a single repeated value $Q_t\neq0$; its vector part is an arbitrary nilpotent, and its coefficient is its scalar part, $\alpha=Q_t$. On a real slice only the punctured time axis survives, $\mathbb{R}^\times e_t$ on $\mathbb{B}_{\Psi}$ and $i\mathbb{R}^\times e_t$ on $\mathbb{B}_{\Phi}$, which is the rest frame of the companion reading.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Sigma_{ij}$ | the stratum with $i=1$ iff $\langle\tilde Q\rangle_{\natural}\neq0$, $j=1$ iff $B^2\neq0$ |
| $\Sigma_{10}$ | the Regular Non-Radial Stratum, this article |
| $\mathcal N=\{N=0\}$ | the null cone of the quaternionic norm |
| $\mathcal S=\{B^2=0\}$ | the non-radial cone |
| $\Sigma_{10}\cap\{\vec Q=0\}=\mathbb{C}^\times e_t$ | the central line |
| $\Sigma_{10}\cap\{\vec Q\neq0\}$ | the non-scalar part, $\vec Q_{\mathrm{nil}}\neq0$ |
| $\vec Q_{\mathrm{nil}}$ | a pure nilpotent, $\vec Q_{\mathrm{nil}}^2=0$ |
| $n$; $\mathcal N_{\mathrm{nil}}$ | the vector part as a nilpotent, $n=\vec Q_{\mathrm{nil}}$; the nilpotent cone $\{n\in\mathbb{B}_{V}:n^2=0\}$ |
| $r,\vec u,\vec u_\perp$ | the angular form $n=r(\vec u+i\vec u_\perp)$, $r\geq0$, $\vec u\perp\vec u_\perp$ real unit vectors |
| $X_{kl}$ | the Peirce coordinates at the standard frame, $\tilde Q=X_{11}\tilde\Pi_{\mathrm{id},++}+X_{12}\vec\Pi_{\mathrm{nil},+-}+X_{21}\vec\Pi_{\mathrm{nil},-+}+X_{22}\tilde\Pi_{\mathrm{id},--}$ |
| $\alpha,\beta,\gamma$ | the transverse coordinates, $X_{11}=Q_t-i\alpha$, $X_{22}=Q_t+i\alpha$, $X_{12}=\beta-i\gamma$, $X_{21}=-\beta-i\gamma$; $B^2=\alpha^2+\beta^2+\gamma^2$ |
| $\alpha$ | the coefficient of the unipotent shape, $\alpha=Q_t$ on this stratum |
| $u=e_t+\vec Q_{\mathrm{nil}}$ | a unipotent element, $(u-e_t)^2=0$ |
| $U_i=e_t+\vec Q_{\mathrm{nil},i}$, $T=U_1U_2$ | two non-trivial unipotents and their product |
| $t=2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})$ | twice the scalar part of the product of the nilpotent parts |
| $s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}=-t/2$ | the pairing of the two nilpotent parts |
| $p_T(\lambda)=\lambda^2-(2+t)\lambda+1$ | the characteristic polynomial of $T$ |
| $\Delta=t(t+4)=-4B^2(T)$ | the discriminant of $p_T$ |
| $\mathfrak{sl}_2$ | the traceless matrices in the $M_2(\mathbb{C})$ model |
| $Q_t$ | the scalar part, non-zero on the stratum |
| $L_{\tilde Q}$, $R_{\tilde Q}$ | left and right multiplication, both invertible on the stratum |
| $L_{\mathrm{axf}}(\tilde Q)$ | the left regular matrix in the coefficient basis |
| $A=\mathsf M_2(\tilde Q)$ | the compressed $2\times2$ Pauli image |
| $L(\tilde Q)=\mathrm I_2\otimes A$ | the repeated $4\times4$ Pauli left matrix |

## Further Reading

- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two conditions, the two cones and the four strata.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for potency in general and the proof of the potency of each stratum.
- [The Non-Scalar Fibres of the Squaring Map in the Biquaternion Algebra](the-non-scalar-fibres-of-the-squaring-map-in-the-biquaternion-algebra.html), for the non-scalar square-root fibre over $\Sigma_{10}\cap\{\vec Q\neq0\}$, and [The Square Roots of a Complex Scalar in the Biquaternion Algebra](the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html), for the central line.

- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), for $\Sigma_{11}$, the generic stratum that avoids both cones.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for $\Sigma_{00}$, the nilpotents and the origin.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the partner mixed stratum $\Sigma_{01}$, the scaled idempotents.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the null cone, its two strata and the group of invertibles.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the Non-Radial pair as a whole: the equation, the conditions inside the two strata, the geometry and the Jordan basis.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the spectral criterion, the discriminant and the non-radial cone.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce corners.
- [The Complete Polar Decomposition of a Regular Biquaternion](the-complete-polar-decomposition-of-a-regular-biquaternion.html), for the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt N$, the unit factor and the group law $B^2=Q_{t1}^2Q_{t2}^2s(2-s)$.
- [Relations between the Biquaternion Exponential and the Fourier Kernel](relations-between-the-biquaternion-exponential-and-the-fourier-kernel.html), for the exponential as a Fourier kernel, the root supplied by the element and the Hermitian norm of the flow.
