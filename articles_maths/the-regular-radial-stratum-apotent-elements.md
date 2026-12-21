# __The Regular Radial Stratum: Apotent Elements__

## Introduction

This is stratum $11$ of the four-stratum arrangement of the two quadratic conditions

$$
\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2,\qquad B^2=Q_x^2+Q_y^2+Q_z^2,
$$

the stratum on which neither vanishes. It is the complement of the union of the two cones,

$$
\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S),
$$

and it is the **generic** stratum: the open dense stratum in which both problems of the arrangement receive the positive answer. The other three strata are the mixed strata $\Sigma_{10}=\mathcal S\setminus\mathcal N$ and $\Sigma_{01}=\mathcal N\setminus\mathcal S$, and the doubly degenerate stratum $\Sigma_{00}=\mathcal N\cap\mathcal S$, treated in *The Regular Non-Radial Stratum: Scaled Unipotent Elements*, *The Non-Regular Radial Stratum: Scaled Idempotent Elements* and *The Non-Regular Non-Radial Stratum: Nilpotent Elements*. The vocabulary, the two cones and the naming convention are those of *Regularity and Non-Regularity in the Biquaternion Algebra* and *The Spectrum of a Biquaternion*.

Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, and $\tilde Q=Q_te_t+\vec Q$; the conjugation is ${}^{\natural}$; the quaternionic norm is $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$, central; and the product is the plain product unless stated otherwise. The null cone is $\mathcal N=\{N=0\}$; the non-radial cone is $\mathcal S=\{B^2=0\}$; **regular** means non-zero: $\langle\tilde Q\rangle_{\natural}\neq0$ for the norm, $B^2\neq0$ for the spectrum.

## Definition and Characterisation

**Definition.** The stratum $\Sigma_{11}$ is

$$
\boxed{\ \Sigma_{11}=\{N\neq0,\ B^2\neq0\}=\{Q_t^2+B^2\neq0,\ Q_x^2+Q_y^2+Q_z^2\neq0\},\ }
$$

the set of elements that **avoid both cones**:

$$
\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S),\qquad \mathcal N=\{N=0\},\quad \mathcal S=\{B^2=0\}.
$$

**Theorem (five descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $\tilde Q\in\Sigma_{11}$;

(ii) $\tilde Q$ is invertible and its two eigenvalues are distinct;

(iii) $\tilde Q$ is invertible and is semisimple with a non-scalar spectrum;

(iv) $\tilde Q$ admits a spectral decomposition into two non-trivial idempotents with distinct non-zero coefficients;

(v) $\tilde Q$ is invertible, non-scalar, and admits a Peirce decomposition with idempotents commuting with it.

*Proof.* (i) $\iff$ (ii): $\langle\tilde Q\rangle_{\natural}\neq0$ is the unit condition, and $B^2\neq0$ is the discriminant condition, so the eigenvalues $\lambda_\pm=Q_t\pm\beta$, with $\beta=iB$ and $B^2\neq0$, are distinct; conversely distinct eigenvalues give $B^2\neq0$ and $\langle\tilde Q\rangle_{\natural}=\lambda_+\lambda_-\neq0$ makes the element an invertible element.

(ii) $\iff$ (iii): in two dimensions a semisimple element with a repeated eigenvalue is a scalar, so semisimplicity with a non-scalar spectrum is the same as two distinct eigenvalues.

(ii) $\iff$ (iv): with distinct eigenvalues the spectral idempotents $e_\pm$ exist, are non-trivial, and are unique; the coefficients $\lambda_\pm$ are distinct and non-zero because $\langle\tilde Q\rangle_{\natural}=\lambda_+\lambda_-\neq0$. Conversely such a decomposition exhibits two distinct eigenvalues and a non-zero norm.

(i) $\iff$ (v): for a non-scalar element a Peirce decomposition relative to $\tilde Q$ exists exactly when $B^2\neq0$, by the existence theorem of *The Spectrum of a Biquaternion*; invertibility is exactly $\langle\tilde Q\rangle_{\natural}\neq0$. So both conditions together are exactly (i).

**Corollary (regular semisimple units).** The stratum is the set of regular semisimple elements of the group of invertibles:

$$
\Sigma_{11}=\{\tilde Q\in\mathbb{B}^\times\ :\ \lambda_+\neq\lambda_-\},
$$

with $\mathbb{B}^\times=\{N\neq0\}$ the group of invertibles. Its complement in $\mathbb{B}^\times$ is the degenerate half $\Sigma_{10}$, so the group of invertibles splits into a generic part and a unipotent part.

**Corollary (eigenvalue parametrisation).** Every element of the stratum is written uniquely as

$$
\tilde Q=\lambda_+e_++\lambda_-e_-,\qquad
\lambda_\pm\in\mathbb{C}^\times,\quad \lambda_+\neq\lambda_-,
$$

with $e_\pm$ the spectral idempotents, $e_+^2=e_+$, $e_-^2=e_-$, $e_+e_-=0$, $e_++e_-=e_t$. Conversely every such choice gives an element of $\Sigma_{11}$. In these terms

$$
Q_t=\frac{\lambda_++\lambda_-}{2},\qquad
B^2=-\left(\frac{\lambda_+-\lambda_-}{2}\right)^2,\qquad
N=\lambda_+\lambda_-.
$$

The two invariants are therefore the two elementary symmetric functions of the spectrum: $\langle\tilde Q\rangle_{\natural}$ is the product, and $B^2$ is minus a quarter of the squared difference.

**Corollary (complement of a hypersurface).** $\Sigma_{11}$ is the complement of the hypersurface $\langle\tilde Q\rangle_{\natural}\,B^2=0$, the union of the two cones. It is Zariski-open and dense in $\mathbb{B}$.

## The Name: Potent and Apotent

The four strata are named after one property, read at the level of the three shapes a two-dimensional element can take. The shapes are the nilpotent, the idempotent and the unipotent, and the property is the freedom to reach one of them by rescaling.

**Definition (potency).** A non-zero complex scalar $\digamma_{\mathrm{ptc}}$ is a **potency** of $\tilde Q$ when $\digamma_{\mathrm{ptc}}\tilde Q$ is nilpotent, idempotent or unipotent. The element $\tilde Q$ is **potent** when it has a potency, and **apotent** when it has none. The origin is potent at every scale, being at once the trivial nilpotent and the trivial idempotent; the identity $e_t$ is potent at $\digamma_{\mathrm{ptc}}=1$, being the trivial unipotent.

**Theorem (the potency dichotomy).** $\tilde Q$ is apotent if and only if $\langle\tilde Q\rangle_{\natural}\neq0$ and $B^2\neq0$. Hence the algebra splits into the potent set and the apotent set,

$$
\mathbb{B}=\underbrace{\mathcal N\cup\mathcal S}_{\text{potent}}\ \sqcup\ \underbrace{\Sigma_{11}}_{\text{apotent}},
$$

and the apotent set is the open dense complement of the union of the two cones.

*Proof.* The whole proof rests on one identity, valid for every element,

$$
\tilde Q^2=2Q_t\tilde Q-\langle\tilde Q\rangle_{\natural}e_t ,
$$

which is the Cayley–Hamilton identity of the characteristic polynomial $X^2-2Q_tX+\langle\tilde Q\rangle_{\natural}$.

*A multiple cannot be nilpotent unless $B^2=0$.* If $(\digamma_{\mathrm{ptc}}\tilde Q)^2=0$ then $\tilde Q^2=0$, so $Q_t\vec Q=0$ and $Q_t^2=B^2$. If $Q_t\neq0$ then $\vec Q=0$, and then $B^2=0$; if $Q_t=0$ then $B^2=0$ directly. So nilpotency of a multiple forces $B^2=0$.

*A multiple cannot be idempotent unless $\langle\tilde Q\rangle_{\natural}=0$ or $B^2=0$.* From $\digamma_{\mathrm{ptc}}^2\tilde Q^2=\digamma_{\mathrm{ptc}}\tilde Q$ and the identity, $(2\digamma_{\mathrm{ptc}}Q_t-1)\tilde Q=\digamma_{\mathrm{ptc}}\langle\tilde Q\rangle_{\natural}e_t$. If $\langle\tilde Q\rangle_{\natural}\neq0$ and $2\digamma_{\mathrm{ptc}}Q_t=1$ the right side is non-zero and the left vanishes, which is impossible; otherwise $\tilde Q$ is a scalar multiple of $e_t$, so $\vec Q=0$ and $B^2=0$.

*A multiple cannot be unipotent unless $B^2=0$.* From $(\digamma_{\mathrm{ptc}}\tilde Q-e_t)^2=0$ and the identity,

$$
(2\digamma_{\mathrm{ptc}}^2Q_t-2\digamma_{\mathrm{ptc}})\tilde Q+(1-\digamma_{\mathrm{ptc}}^2\langle\tilde Q\rangle_{\natural})e_t=0 .
$$

If $\vec Q=0$ then $B^2=0$. Otherwise $\tilde Q$ and $e_t$ are independent, both coefficients vanish, $\digamma_{\mathrm{ptc}}Q_t=1$ and $\digamma_{\mathrm{ptc}}^2\langle\tilde Q\rangle_{\natural}=1$, whence $\langle\tilde Q\rangle_{\natural}=Q_t^2$ and $B^2=Q_t^2-\langle\tilde Q\rangle_{\natural}=0$.

So every potency forces $B^2=0$ or $\langle\tilde Q\rangle_{\natural}=0$, which proves that $\Sigma_{11}$ is apotent. Conversely each of the other three strata is potent, at the potency written in the table below: on $\Sigma_{00}$ the element is already nilpotent; on $\Sigma_{01}$ one has $\tilde Q^2=2Q_t\tilde Q$ with $Q_t^2=-B^2\neq0$, so $\digamma_{\mathrm{ptc}}=1/(2Q_t)$ makes $\digamma_{\mathrm{ptc}}\tilde Q$ idempotent; on $\Sigma_{10}$ one has $\vec Q^2=-B^2e_t=0$, so $(\tilde Q-Q_te_t)^2=0$ and $\digamma_{\mathrm{ptc}}=1/Q_t$ makes $\digamma_{\mathrm{ptc}}\tilde Q$ unipotent, the scalar $Q_t$ being non-zero because $Q_t^2=\langle\tilde Q\rangle_{\natural}\neq0$.

**Definition (the three shape classes).** The three scaled classes are

$$
\mathcal{N}_{\mathrm{nil}}=\{\tilde Q\in\mathbb{B}:\tilde Q^2=0\},
$$

$$
\mathcal{N}_{\mathrm{sid}}=\{\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}:\ \digamma_{\mathrm{scl}}\in\mathbb{C}^{\times},\ \tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}},\ \tilde\Pi_{\mathrm{id}}\notin\{0,e_t\}\},
$$

$$
\mathcal{N}_{\mathrm{suni}}=\{Q_tu:\ Q_t\in\mathbb{C}^{\times},\ u\in\mathbb{B},\ (u-e_t)^2=0\},
$$

and the fourth class is the apotent set $\mathcal{N}_{\mathrm{apo}}=\{\tilde Q:\text{no }\digamma_{\mathrm{ptc}}\in\mathbb{C}^{\times}\text{ makes }\digamma_{\mathrm{ptc}}\tilde Q\text{ nilpotent, idempotent or unipotent}\}$. The partition is

$$
\boxed{\ \mathbb{B}=\mathcal{N}_{\mathrm{apo}}\ \sqcup\ \mathcal{N}_{\mathrm{sid}}\ \sqcup\ \mathcal{N}_{\mathrm{suni}}\ \sqcup\ \mathcal{N}_{\mathrm{nil}},}
$$

with $\mathcal{N}_{\mathrm{apo}}=\Sigma_{11}$, $\mathcal{N}_{\mathrm{sid}}=\Sigma_{01}$, $\mathcal{N}_{\mathrm{suni}}=\Sigma_{10}$ and $\mathcal{N}_{\mathrm{nil}}=\Sigma_{00}$; the four quadrants of the vanishing of $N$ and $B^2$ are the table below.

**The potency table.**

| stratum | conditions | shape | potency |
|---|---|---|---|
| $\Sigma_{00}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2=0$ | nilpotent | every $\digamma_{\mathrm{ptc}}\in\mathbb{C}^\times$ |
| $\Sigma_{01}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2\neq0$ | idempotent | $\digamma_{\mathrm{ptc}}=1/(2Q_t)$, unique |
| $\Sigma_{10}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2=0$ | unipotent | $\digamma_{\mathrm{ptc}}=1/Q_t$, unique |
| $\Sigma_{11}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2\neq0$ | none | — |

**Remark (the same fact read on the spectrum).** The name is a statement about eigenvalues, and the statement is one line. The three shapes are coincidences of eigenvalues: $\{0,0\}$ for the nilpotent, $\{1,0\}$ for the non-trivial idempotent, $\{1,1\}$ for the unipotent — a repeated value, or a vanishing one, or both. The spectrum of $\digamma_{\mathrm{scl}}\tilde Q$ is $\{\digamma_{\mathrm{scl}}\lambda_+,\digamma_{\mathrm{scl}}\lambda_-\}$, and since $\digamma_{\mathrm{scl}}\neq0$ and $\lambda_+\neq\lambda_-$ the two values stay **distinct**, while their product $\digamma_{\mathrm{scl}}^2N\neq0$ keeps **neither** of them zero. So no scale produces a coincidence, and no scale produces a zero. Apotency is Radiality and invertibility read as a statement about the orbit $\mathbb{C}^\times\tilde Q$: the orbit misses all three shapes because the projective point $[\lambda_+:\lambda_-]$ is neither $[0:1]$, nor $[1:0]$, nor $[1:1]$.

**Remark (the name is exact only up to one potency).** On the two mixed strata the potency is single: one scalar and one only produces the shape. That scalar is exactly the normalisation the strata articles use, $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$ on $\Sigma_{01}$ and $u=\tilde Q/Q_t$ on $\Sigma_{10}$. The elements of those strata are therefore *of idempotent type* and *of unipotent type*, not idempotent and unipotent outright; the qualifier is carried by the potency $\digamma_{\mathrm{ptc}}$, and the stratum names abbreviate it. The coefficient is its reciprocal and is the scalar part: $\digamma_{\mathrm{scl}}=2Q_t$ on $\Sigma_{01}$ and $\digamma_{\mathrm{scl}}=Q_t$ on $\Sigma_{10}$. On $\Sigma_{00}$ the abbreviation costs nothing, since the stratum is the nilpotent cone entire, and the name is literal. Apotency is a scale-invariant property, so on $\Sigma_{11}$ there is nothing left to normalise.

**Remark (the two parts of the abbreviation, named).** The abbreviation can be spelled out, and then the qualification leaves the statement of the partition. Call a **scaled idempotent** a non-zero complex multiple of a non-trivial idempotent, and a **scaled unipotent** a non-zero complex multiple of a unipotent. Then

$$
\Sigma_{01}=\{\text{scaled idempotents}\},\qquad \Sigma_{10}=\{\text{scaled unipotents}\},
$$

and the partition reads: every element of $\mathbb{B}$ is apotent, a scaled idempotent, a scaled unipotent or a nilpotent (square-zero), with no qualifier left over. The word *non-trivial* is not a decoration. The scalar multiples $\digamma_{\mathrm{scl}}e_t$ are scaled idempotents and scaled unipotents at once, and they lie in $\Sigma_{10}$; $0$ is a multiple of every idempotent and lies in $\Sigma_{00}$. Admit the trivial idempotent and the three sets meet, and the partition fails. The nilpotent needs no such word, because its stratum is a cone and the shape fills the whole orbit: that is why only two of the four names carry the prefix. Each mixed stratum is a $\mathbb{C}^\times$-bundle over its shapes, $\tilde Q\mapsto\tilde Q/(2Q_t)$ and $\tilde Q\mapsto\tilde Q/Q_t$, both onto because $Q_t=\tfrac12$ on a non-trivial idempotent and $Q_t=1$ on a unipotent; the four names without the prefix are the names of the bases.

**Remark (where the trivial elements fall).** The two trivial idempotents sit in different strata, and neither in the scaled idempotent stratum: $0$ is in $\Sigma_{00}$, where it is the trivial nilpotent, and $e_t$ is in $\Sigma_{10}$, where it is the trivial unipotent. This is why the scaled idempotent stratum is the *non-trivial* idempotents up to scale, and why the Regular Non-Radial Stratum contains the scalar half of the group and not only the defective elements.

**Remark (the older descriptions).** Apotency is the same condition as *doubly regular* and as *regular semisimple unit*, read from the side of the shapes rather than from the side of the invariants: invertible with two distinct eigenvalues. The three names agree because all three say that neither cone is met. The advantage of the new one is that it names the stratum by the same grammar as the other three — the shape its elements refuse — and so completes the tetrad: nilpotent, idempotent, unipotent, apotent.

**Remark (why not *potent*, and why the privative is still right).** The name has an obvious rival and the rival fails twice. In semigroup theory **potent** means $a^{n+1}=a^{n}$ for some $n\ge1$, and in that sense every nilpotent, every idempotent and the identity are potent while a generic element of $\Sigma_{11}$ is never potent, since $\lambda^{n+1}=\lambda^{n}$ and $\mu^{n+1}=\mu^{n}$ with $\lambda,\mu\neq0$ and $\lambda\neq\mu$ is impossible. *Potent* is therefore the property the two cones share, which is exactly the meaning of the corpus's potent family, and it cannot name their complement. The weaker reading, *some power is idempotent*, names the elements with $\lambda/\mu$ a root of unity — $\lambda=i$, $\mu=-i$ gives $Q^{4}=e_t$ — so it cuts the stratum by an arithmetic condition rather than naming it. The privative is the honest form, and it follows the convention of *non-singular* and *non-degenerate*: the word names the generic case by what it is free of, and what is absent is a degeneracy of the power, not a capability.

**Remark (the potent family of the conventions, and this word).** The corpus already uses *potent* for a notation roster: "the potent family is the idempotents and the nilpotents together", the two kinds that carry the tags $\mathrm{id}$ and $\mathrm{nil}$, with the root standing outside it (§*The Potent Tag* of *Special Element and Peirce Conventions*). That family is a list of tagged glyphs at scale one. The property used here is the scaling question asked of an arbitrary element, and it takes in the unipotent, which carries no tag. The two agree on their common ground: a non-zero nilpotent and an idempotent are potent in both senses. They differ on two classes: the scaled idempotents $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}\neq1$, and the unipotents $Q_te_t+\vec\Pi_{\mathrm{nil}}$, which are potent in the sense of this section and outside the tagged family. Where the distinction is at risk of confusion the scalar is called the *potency* and the roster *the potent family*.

**The four names as a partition.** The dichotomy proved here is the two-way form of a four-way classification: every element of $\mathbb{B}$ is apotent, a non-zero multiple of a non-trivial idempotent, a non-zero multiple of a unipotent, or nilpotent, and the four classes are the four strata. The statement, the normal forms and the scales are *Potency, the N Norm and the Regular and Radial Strata*.

## Geometry

**Theorem (open dense, of full measure).** $\Sigma_{11}$ is open and dense in $\mathbb{B}$, of complex dimension $4$ and real dimension $8$. Its complement $\mathcal N\cup\mathcal S$ is a complex hypersurface, of complex dimension $3$ and real dimension $6$, hence of real codimension $2$ and Lebesgue measure zero.

*Proof.* The functions $\langle\tilde Q\rangle_{\natural}$ and $B^2$ are non-zero polynomials in four complex variables, so each zero locus is a complex hypersurface, and so is their union; the complement is open and dense. The dimension of the complement is $4-1=3$ over $\mathbb{C}$, that of the stratum $4$ over $\mathbb{C}$ and $8$ over $\mathbb{R}$. A complex hypersurface in $\mathbb{C}^4$ has real codimension $2$ and measure zero.

**Proposition (connected).** $\Sigma_{11}$ is connected.

*Proof.* By the eigenvalue parametrisation, $\Sigma_{11}$ is the image of the connected parameter space

$$
\{(\lambda_+,\lambda_-,e_+):\ \lambda_\pm\neq0,\ \lambda_+\neq\lambda_-,\ e_+\text{ a non-trivial idempotent}\}
$$

under the continuous map $(\lambda_+,\lambda_-,e_+)\mapsto\lambda_+e_++\lambda_-e_-$. The eigenvalue parameter space is $\mathbb{C}^2$ minus the diagonal and the two axes, three complex lines through the origin, and its complement is connected. The non-trivial idempotents are $e_+=(e_t+\tilde{Ζ})/2$ with $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}\neq\pm e_t$; the quadric $\tilde{Ζ}^2=e_t$ is a smooth connected complex surface, and deleting the two points $\pm e_t$ leaves it connected. A continuous image of a connected space is connected.

**Proposition (not simply connected).** $\Sigma_{11}$ has non-trivial fundamental group.

*Proof.* For $\varepsilon\neq0$ consider the loop

$$
\tilde Q(t)=e_t+\varepsilon e^{2\pi it}\vec e_x,\qquad 0\le t\le1.
$$

Its invariants are

$$
\langle\tilde Q(t\rangle_{\natural})=1+\varepsilon^2e^{4\pi it},\qquad B^2(\tilde Q(t))=\varepsilon^2e^{4\pi it},
$$

both non-zero, so the loop lies in $\Sigma_{11}$. The continuous map $\tilde Q\mapsto(\langle\tilde Q\rangle_{\natural},B^2(\tilde Q))$ sends $\Sigma_{11}$ to $\mathbb{C}^\times\times\mathbb{C}^\times$ and sends this loop to one whose two components wind twice around $1$ and around $0$ respectively. That image is not null-homotopic in the torus, so the loop is not null-homotopic in $\Sigma_{11}$.

**Remark (the identity is not generic).** $e_t$ has $B^2=0$, so it lies in $\Sigma_{10}$, not in $\Sigma_{11}$. The stratum is not a neighbourhood of the identity and not a subgroup; it is the part of the group of invertibles on which the discriminant does not vanish. Likewise the scalar line $\mathbb{C}^\times e_t$ is entirely outside the stratum.

**Remark (where $Q_t$ may vanish).** The stratum meets the hyperplane $Q_t=0$: the pure vectors with $B^2\neq0$, such as $\vec e_x+\vec e_y$, have $\langle\tilde Q\rangle_{\natural}=B^2\neq0$ and lie in $\Sigma_{11}$. For such an element the two eigenvalues are opposite, $\lambda_-=-\lambda_+$, and its square is a non-zero scalar. So the stratum is not characterised by a non-zero scalar part, only by the non-vanishing of both invariants.

## Parametrisation

**The coordinate form.** In the coordinates $(Q_t,\vec Q)\in\mathbb{C}\times\mathbb{C}^3$ the stratum is the complement of two complex hypersurfaces,

$$
\boxed{\ \Sigma_{11}=\{(Q_t,\vec Q)\in\mathbb{C}\times\mathbb{C}^3:\ Q_t^2+B^2\neq0,\ B^2\neq0\},\qquad B^2=Q_x^2+Q_y^2+Q_z^2,\ }
$$

the two being the null cone and the non-radial cone. It is open, dense, connected, of complex dimension $4$ and real dimension $8$, and its complement has real codimension $2$ and measure zero (§*Geometry*).

**Remark (not a cone).** The stratum is invariant under every non-zero complex scalar, since both conditions are homogeneous of degree two, but it is **not** a cone: the zero scalar sends every element to $0\notin\Sigma_{11}$, and there are no homogeneous equations whose common zero locus is the stratum — it is the *complement* of two cones, and complements of cones are not cones. It is a union of $\mathbb{C}^\times$-orbits: an open invariant set, not an algebraic cone. The other three strata are cones, with or without their apexes: $\Sigma_{00}$ is a cone through the origin, $\Sigma_{01}$ and $\Sigma_{10}$ are cones with the apex removed. Apotency is the one property of the arrangement that scaling can never produce, which is why its name has no shape.

**The spectral form.** Fix a square root $B$ of $B^2$ and write $\vec{Ζ}=-i\vec Q/B=\vec Q/(iB)$, so that $\vec{Ζ}^2=e_t$ and $\vec{Ζ}\neq\pm e_t$. Then

$$
\boxed{\ \tilde Q=\lambda_+\,\tfrac12\bigl(e_t+\vec{Ζ}\bigr)+\lambda_-\,\tfrac12\bigl(e_t-\vec{Ζ}\bigr),\qquad
\lambda_\pm\in\mathbb{C}^\times,\quad \lambda_+\neq\lambda_-,\quad \vec{Ζ}^2=e_t,\quad \vec{Ζ}\neq\pm e_t,\ }
$$

and the parameters are the ordered pair $(\lambda_+,\lambda_-)$ and the non-trivial root $\vec{Ζ}$; the two coefficients multiply the spectral idempotents $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm\vec{Ζ})$, the same pair written $e_\pm$ in §*The Elements* and constructed in §*The Root, the Idempotents, and the Eigenvalues*. The map is surjective and exactly two-to-one: the only identification is

$$
(\lambda_+,\lambda_-,\vec{Ζ})\sim(\lambda_-,\lambda_+,-\vec{Ζ}),
$$

the swap of the square root. So the stratum is the quotient of $\{(\lambda_+,\lambda_-)\in(\mathbb{C}^\times)^2:\lambda_+\neq\lambda_-\}\times\{\vec{Ζ}:\vec{Ζ}^2=e_t,\ \vec{Ζ}\neq\pm e_t\}$ by that free involution.

**Counting.** The pair $(\lambda_+,\lambda_-)$ ranges over $\mathbb{C}^2$ minus the diagonal and the two axes, of complex dimension $2$. The root variety is the affine quadric $\{\vec{Ζ}\in\mathbb{B}_{V}:\vec{Ζ}\cdot\vec{Ζ}=-1\}$, since a pure vector has $\vec{Ζ}^2=-(\vec{Ζ}\cdot\vec{Ζ})e_t$; it is a smooth affine surface of complex dimension $2$. The total is $2+2=4$ complex and $8$ real, and taking the quotient by the involution does not change the dimension.

**The component form.** Writing $\vec{Ζ}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$, the root condition $\vec{Ζ}\cdot\vec{Ζ}=-1$ is the pair of real equations

$$
|\vec\zeta'|^2=|\vec\zeta|^2+1,\qquad \vec\zeta\perp\vec\zeta',
$$

three real parameters for $\vec\zeta$ and one for $\vec\zeta'$ on the circle $\sqrt{|\vec\zeta|^2+1}\,S^1$ inside the plane $\vec\zeta^\perp$, so four real parameters as required, and

$$
\tilde Q=\lambda_+\,\tfrac12\bigl(e_t+\vec\zeta+i\vec\zeta'\bigr)+\lambda_-\,\tfrac12\bigl(e_t-\vec\zeta-i\vec\zeta'\bigr).
$$

**The normal slice.** The Hermitian case is $\vec\zeta=0$: then $\vec\zeta'\in S^2$ and the pair is the Hermitian pair $\tfrac12(e_t\pm i\vec u)$ with $\vec u=\vec\zeta'$, so $\vec U=-\vec u$ is real and $\tilde Q$ is a normal apotent element whose spectral projectors are orthogonal for the Hermitian form. Two real parameters from $\vec\zeta'$ and four from $(\lambda_+,\lambda_-)$, hence real dimension $6$: a codimension-two slice of the stratum. The slice drops the three parameters of $\vec\zeta$ and gains one, the circle of $\vec\zeta'$ opening to the sphere, a net loss of two.

**In a declared frame.** Fix a real unit axis $\vec u_{\mathrm r}$ with an orthonormal pair $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ perpendicular to it, and write $\vec Q=q_{\mathrm r}\vec u_{\mathrm r}+q_{\mathrm r2}\vec u_{\mathrm r2}+q_{\mathrm r3}\vec u_{\mathrm r3}$. The Peirce coordinates of *The Peirce Coordinates of the Vector Part* are then

$$
\tilde Q=(Q_t-iq_{\mathrm r})\tilde\Pi_{\mathrm{id},+}+(q_{\mathrm r2}-iq_{\mathrm r3})\vec\Pi_{\mathrm{nil},+}+(-q_{\mathrm r2}-iq_{\mathrm r3})\vec\Pi_{\mathrm{nil},-}+(Q_t+iq_{\mathrm r})\tilde\Pi_{\mathrm{id},-},
$$

and the two apotent conditions read

$$
N=Q_t^2+q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2\neq0,\qquad B^2=q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2\neq0 .
$$

So the apotent elements are exactly the elements whose four Peirce coordinates — $Q_{\mathrm{id},+}=Q_t-iq_{\mathrm r}$, $Q_{\mathrm{nil},+}=q_{\mathrm r2}-iq_{\mathrm r3}$, $Q_{\mathrm{nil},-}=-q_{\mathrm r2}-iq_{\mathrm r3}$, $Q_{\mathrm{id},-}=Q_t+iq_{\mathrm r}$ — avoid the two hypersurfaces: the null cone, on which the diagonal product $Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ cancels the mixed product $Q_{\mathrm{nil},+}Q_{\mathrm{nil},-}$, and the spectral cone, on which the mixed product vanishes. In the frame the second condition is the statement that $(q_{\mathrm r},q_{\mathrm r2},q_{\mathrm r3})$ is not the origin, and the first that the scalar part does not complete it to a complex isotropic triple.

## The Elements

Let $\tilde Q\in\Sigma_{11}$, with $\beta=iB$, $B$ a fixed square root of $B^2$, and eigenvalues $\lambda_\pm=Q_t\pm\beta$. The other square root replaces $\beta$ by $-\beta$ and exchanges the two eigenvalues.

**Spectrum and minimal polynomial.** The spectrum is $\{\lambda_+,\lambda_-\}$, with $\lambda_+\neq\lambda_-$ and $\lambda_+\lambda_-=N\neq0$. The characteristic and minimal polynomial is

$$
p(X)=X^2-2Q_tX+N,
$$

squarefree, with discriminant $-4B^2\neq0$. The element is semisimple, and regular semisimple: its centraliser has the minimal possible dimension among non-scalar elements.

**Centraliser.** Evaluation gives

$$
\mathbb{C}[\tilde Q]\cong\mathbb{C}[X]/(p)\cong\mathbb{C}\oplus\mathbb{C},
$$

of complex dimension $2$. Under the isomorphism $\mathbb{C}[\tilde Q]\cong\mathbb{C}\oplus\mathbb{C}$ the idempotents correspond to $(0,0)$, $(1,0)$, $(0,1)$ and $(1,1)$, so they are exactly $0$, $e_+$, $e_-$ and $e_t$.

**Spectral idempotents.** They are unique and given by the Lagrange formula

$$
e_\pm=\frac{\tilde Q-\lambda_\mp e_t}{\lambda_\pm-\lambda_\mp},
$$

with $e_\pm^2=e_\pm$, $e_+e_-=0$, $e_++e_-=e_t$, $\tilde Qe_\pm=\lambda_\pm e_\pm$. Each is a non-trivial idempotent, since $\lambda_+\neq\lambda_-$ and $\tilde Q$ is not a scalar.

**Adapted Peirce decomposition.** Relative to $(e_+,e_-)$ the Peirce form is diagonal with both diagonal entries non-zero:

$$
e_+\tilde Qe_+=\lambda_+e_+,\qquad
e_+\tilde Qe_-=0,\qquad
e_-\tilde Qe_+=0,\qquad
e_-\tilde Qe_-=\lambda_-e_-.
$$

This is the only stratum in which the Peirce decomposition relative to $\tilde Q$ has two non-zero coefficients and two non-trivial idempotents. In $\Sigma_{01}$ one coefficient vanishes; on the scalar line of $\Sigma_{10}$ the two coefficients coincide and the refinement is non-unique; in $\Sigma_{10}^{\mathrm{J}}$ and in $\Sigma_{00}\setminus\{0\}$ no Peirce decomposition relative to $\tilde Q$ exists.

**The spectral decomposition.** The two-term writing
$$
\tilde Q=\lambda_+e_++\lambda_-e_-,\qquad \lambda_\pm=Q_t\pm\beta,\quad \beta=iB,
$$
is the eigenvalue decomposition of $\tilde Q$. It exists because the minimal polynomial is split and squarefree, and it is unique: the eigenvalues are distinct, so the spectral idempotents are determined by $\tilde Q$. The eigenbasis construction — the eigenbasis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$ and the diagonalisation of $L_{\tilde Q}$ — is in §*The Eigenbasis, the Nilpotents, and the Peirce Corners*; the general construction is in *The Eigenbasis of a Radial Biquaternion*, §*The Eigenbasis*.

**Powers, inverse, and the eigenvalue map.** For every polynomial $f\in\mathbb{C}[X]$,
$$
f(\tilde Q)=f(\lambda_+)e_++f(\lambda_-)e_-,\qquad
\tilde Q^{-1}=\lambda_+^{-1}e_++\lambda_-^{-1}e_-,
$$
the second because $\lambda_+\lambda_-=N\neq0$; it agrees with $\tilde Q^{\natural}/N$, since $\lambda_-\tilde\Pi_{\mathrm{id},+}+\lambda_+\tilde\Pi_{\mathrm{id},-}=\tilde Q^{\natural}$. The eigenvalue map $\mathbb{B}^\times\to\mathbb{C}^\times\times\mathbb{C}^\times$, $\tilde Q\mapsto(\lambda_+,\lambda_-)$, is surjective, not injective and not a group homomorphism.

**Annihilators.** Since $\tilde Q$ is invertible,

$$
A(\tilde Q)=B(\tilde Q)=\{0\},
$$

and left and right multiplication are bijections of $\mathbb{B}\cong\mathbb{C}^4$, of complex rank $4$.

**Inverse.** $\tilde Q^{-1}=\tilde Q^{\natural}/N$, and

$$
\langle\tilde Q^{-1}\rangle_{\natural}=\frac{1}{\langle\tilde Q\rangle_{\natural}},\qquad
B^2(\tilde Q^{-1})=\frac{B^2(\tilde Q)}{\langle\tilde Q\rangle_{\natural}^2}\neq0,
$$

so the inverse lies in the stratum.

## The Eigenbasis, the Nilpotents, and the Peirce Corners

**Every $\tilde Q\in\Sigma_{11}$ has $B^2\neq0$. Its own root carries a Peirce pair, the two mixed corners carry a pair of nilpotents, and the four elements form a basis in which left multiplication by $\tilde Q$ is diagonal. The basis is a normalised Peirce eigenbasis of left multiplication; the two minimal left ideals are the eigenspaces of right multiplication, not of left multiplication.** This is the Q-dependent specialisation of the Peirce decomposition of *Peirce Decompositions of the Biquaternion Algebra*, §*The Peirce Decompositions*: the four corner lines are the same construction, read relative to the pair of $\tilde Q$'s own root. The general construction, its normalisation and the expansion of an arbitrary biquaternion are in *The Eigenbasis of a Radial Biquaternion*.

### The Root, the Idempotents, and the Eigenvalues

Let
$$
\tilde Q=Q_te_t+\vec Q,\qquad
\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad
B^2\neq0,
$$
and fix a square root $B$ of $B^2$, with $\beta=iB$. Define
$$
\vec U=\frac{\vec Q}{B},\qquad
\vec{Ζ}=-i\vec U=-\frac{i\vec Q}{B},\qquad
\tilde\Pi_{\mathrm{id},\pm}=\frac{e_t\pm\vec{Ζ}}{2},\qquad
\lambda_\pm=Q_t\pm \beta.
$$
Then
$$
\vec{Ζ}^2=e_t,\qquad
\tilde\Pi_{\mathrm{id},\pm}^2=\tilde\Pi_{\mathrm{id},\pm},\qquad
\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=\tilde\Pi_{\mathrm{id},-}\tilde\Pi_{\mathrm{id},+}=0,\qquad
\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t,
$$
and
$$
\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},+}+\lambda_-\tilde\Pi_{\mathrm{id},-}.
$$
The pair $\tilde\Pi_{\mathrm{id},\pm}$ is the pair denoted $e_\pm$ in §*The Elements*; the two notations are the same spectral idempotents.

**The pure unit and the copy of $\mathbb{C}$.** The root $\vec U=\vec Q/B$ is a pure vector with

$$
\vec U\cdot\vec U=\frac{B^2}{B^2}=1,\qquad
\vec U^2=-\bigl(\vec U\cdot\vec U\bigr)e_t=-e_t,
$$

so $\vec U$ is a **pure unit**, the vector analogue of $i$. In terms of it the element and its root of $+1$ are

$$
\boxed{\ \tilde Q=Q_t\,e_t+B\,\vec U,\qquad \vec U^2=-e_t,\qquad \vec{Ζ}=-i\vec U=\frac{\vec Q}{iB}\ }
$$

with $\vec{Ζ}^2=e_t$ as above. The two-dimensional span $\mathbb{C}[\vec U]=\{a\,e_t+b\,\vec U\}$ with $a,b\in\mathbb{C}$ is closed under multiplication, because $\vec U^2=-e_t$, so it is a subalgebra, and the dictionary $e_t\mapsto1$, $\vec U\mapsto i$ is an isomorphism

$$
\mathbb{C}[\vec U]\cong\mathbb{C},\qquad a\,e_t+b\,\vec U\longleftrightarrow a+ib .
$$

Under it the element is the complex number $Q_t+iB=\lambda_+$, its conjugate $\tilde Q^{\natural}=Q_te_t-B\vec U$ is $\lambda_-$, and the two spectral idempotents are the two projections of the copy, $\tfrac12(e_t\pm i\vec U)=\tfrac12(e_t\mp\vec{Ζ})$. This is why everything about $\tilde Q$ is two-dimensional: the element generates a copy of the complex numbers, and the spectrum is the image of $\tilde Q$ in that copy. The element is **normal** exactly when $\vec U$ is real, by the spectral theorem for a normal biquaternion of *The Biquaternion Eigenvalue Decomposition*, §*The Hermitian Case*; the Hermitian case is the further condition $Q_t\in\mathbb{R}$ and $\vec Q\in i\mathbb{R}^3$, and then $B\in i\mathbb{R}$ and the two eigenvalues $Q_t\pm iB$ are real. When $\vec U$ is not real the copy is still a copy of $\mathbb{C}$; only its identification inside $\mathbb{B}$ is skew, and the spectrum is a conjugate pair about $Q_t$ without being real.

The pair $(\tilde\Pi_{\mathrm{id},+},\tilde\Pi_{\mathrm{id},-})$ is attached to $\tilde Q$: it is the pair of the root $\vec{Ζ}$, not an arbitrary pair of idempotents. The signs are fixed by
$$
\vec{Ζ}\tilde\Pi_{\mathrm{id},\pm}=\tilde\Pi_{\mathrm{id},\pm}\vec{Ζ}=\pm\tilde\Pi_{\mathrm{id},\pm},\qquad
\tilde Q\tilde\Pi_{\mathrm{id},\pm}=\lambda_\pm\tilde\Pi_{\mathrm{id},\pm}.
$$
Choosing the negative square root sends $\vec{Ζ}$ to $-\vec{Ζ}$, exchanges $\tilde\Pi_{\mathrm{id},+}$ and $\tilde\Pi_{\mathrm{id},-}$, and exchanges $\lambda_+$ and $\lambda_-$; the unordered pair and the unordered spectrum are unchanged.

### The Peirce Corners and the Nilpotents

Define the four **Peirce corners**
$$
\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t},\qquad s,t\in\{+,-\}.
$$
Each is one complex line. The two diagonal corners are the lines of the idempotents, and the two mixed corners are square-zero: an element $x\in\mathbb{B}_{st}$ with $s\neq t$ has zero scalar part, because the trace of its image is zero, and its square is zero, because
$$
x^2\in\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}=0
\qquad(s\neq t).
$$

**Construction of the two nilpotents.** Choose a nonzero
$$
\vec\Pi_{\mathrm{nil},+}\in\mathbb{B}_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-}\mathbb{B}\tilde\Pi_{\mathrm{id},+}.
$$
Consider the map
$$
\mathbb{B}_{\mathrm{nil},+}\longrightarrow\mathbb{C}\tilde\Pi_{\mathrm{id},-},\qquad x\longmapsto\vec\Pi_{\mathrm{nil},+x}.
$$
It is linear between complex lines, and it is nonzero. Otherwise $\vec\Pi_{\mathrm{nil},+x}=0$ for every $x\in\mathbb{B}_{\mathrm{nil},+}$, hence $\vec\Pi_{\mathrm{nil},+}\tilde\Pi_{\mathrm{id},-}\mathbb{B}\tilde\Pi_{\mathrm{id},-}=0$, and then $\mathbb{B}\vec\Pi_{\mathrm{nil},+}\mathbb{B}\tilde\Pi_{\mathrm{id},-}=0$. But $\vec\Pi_{\mathrm{nil},+}\neq0$, so the two-sided ideal $\mathbb{B}\vec\Pi_{\mathrm{nil},+}\mathbb{B}$ is the whole simple algebra $\mathbb{B}$, and $\mathbb{B}\tilde\Pi_{\mathrm{id},-}\neq0$, a contradiction. A nonzero linear map between complex lines is an isomorphism. Hence there is a unique
$$
\vec\Pi_{\mathrm{nil},-}\in\mathbb{B}_{\mathrm{nil},+}
\qquad\text{with}\qquad
\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-}.
$$
The other product is then forced. It lies in $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$, say $\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\alpha\tilde\Pi_{\mathrm{id},+}$, and
$$
\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},-}\vec\Pi_{\mathrm{nil},+}=\vec\Pi_{\mathrm{nil},+}(\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+})=\alpha\vec\Pi_{\mathrm{nil},+}\tilde\Pi_{\mathrm{id},+}=\alpha\vec\Pi_{\mathrm{nil},+},
$$
so $\alpha=1$. Therefore
$$
\boxed{\ \vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-},\qquad
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+},\qquad
\vec\Pi_{\mathrm{nil},+}^2=\vec\Pi_{\mathrm{nil},-}^2=0.\ }
$$
**The two-line normalisation.** If one starts from arbitrary nonzero $u\in\mathbb{B}_{\mathrm{nil},-}$ and $v\in\mathbb{B}_{\mathrm{nil},+}$, then $uv=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id},-}$ for some $\digamma_{\mathrm{scl}}\neq0$. Choose $\alpha$ with $\alpha^2=\digamma_{\mathrm{scl}}$ and set $\vec\Pi_{\mathrm{nil},+}=u/\alpha$, $\vec\Pi_{\mathrm{nil},-}=v/\alpha$; the argument above applied to $u/\alpha$ and $v/\alpha$ gives $vu=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id},+}$, and the boxed identities hold. This is the same construction read from two arbitrary generators instead of one, and the residual freedom is the reciprocal rescaling of the pair.

The construction from $\vec\Pi_{\mathrm{nil},+}$ alone makes one choice, the nonzero element $\vec\Pi_{\mathrm{nil},+}$ of the line $\mathbb{B}_{\mathrm{nil},-}$. That choice determines $\vec\Pi_{\mathrm{nil},-}$ uniquely. In that construction no intermediate scalar and no square root enter. A square root appears when the pair is parametrised by two arbitrary generators, as in the two-line normalisation above, or by a transverse vector, as in the closed forms below.

The corners and their generators are collected in the table.

| Corner | Definition | Generator |
|---|---|---|
| $\mathbb{B}_{\mathrm{id},+}$ | $\tilde\Pi_{\mathrm{id},+}\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ | $\tilde\Pi_{\mathrm{id},+}$ |
| $\mathbb{B}_{\mathrm{nil},+}$ | $\tilde\Pi_{\mathrm{id},+}\mathbb{B}\tilde\Pi_{\mathrm{id},-}$ | $\vec\Pi_{\mathrm{nil},-}$ |
| $\mathbb{B}_{\mathrm{nil},-}$ | $\tilde\Pi_{\mathrm{id},-}\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ | $\vec\Pi_{\mathrm{nil},+}$ |
| $\mathbb{B}_{\mathrm{id},-}$ | $\tilde\Pi_{\mathrm{id},-}\mathbb{B}\tilde\Pi_{\mathrm{id},-}$ | $\tilde\Pi_{\mathrm{id},-}$ |

**The two signs.** The index is fixed by the left ideal, not by the corner: $\vec\Pi_{\mathrm{nil},+}$ lies in $\mathbb{B}_{\mathrm{nil},-}$ and, together with $\tilde\Pi_{\mathrm{id},+}$, generates $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$; $\vec\Pi_{\mathrm{nil},-}$ lies in $\mathbb{B}_{\mathrm{nil},+}$ and, together with $\tilde\Pi_{\mathrm{id},-}$, generates $S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},-}$. Thus
$$
S_+=\mathbb{C}\tilde\Pi_{\mathrm{id},+}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+},\qquad
S_-=\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},-}.
$$

**Uniqueness up to rescaling.** The pair is determined by the products and squares only up to
$$
\vec\Pi_{\mathrm{nil},+}\longmapsto\mu\,\vec\Pi_{\mathrm{nil},+},\qquad
\vec\Pi_{\mathrm{nil},-}\longmapsto\mu^{-1}\vec\Pi_{\mathrm{nil},-},\qquad
\mu\in\mathbb{C}^{\times},
$$
which preserves both products and both squares. Indeed, $\mu^{-1}\vec\Pi_{\mathrm{nil},-}$ is the unique element of $\mathbb{B}_{\mathrm{nil},+}$ whose product with $\mu\vec\Pi_{\mathrm{nil},+}$ is $\tilde\Pi_{\mathrm{id},-}$, so the construction forces $\vec\Pi_{\mathrm{nil},-}'=\mu^{-1}\vec\Pi_{\mathrm{nil},-}$. Conversely every pair with the same products and squares arises this way, because the mixed corners are lines. The construction therefore defines the pair up to this one rescaling, and no further choice enters.

**The corner, without a preferred axis.** For every pure biquaternion $\vec X$,
$$
\tilde\Pi_{\mathrm{id},-}\vec X\tilde\Pi_{\mathrm{id},+}=\frac12\left(\vec X_\perp+i\,\vec U\times\vec X\right)
=\frac12\left(\vec X-\frac{\vec X\cdot\vec Q}{B^2}\vec Q\right)+\frac{i}{4B}\,[\vec Q,\vec X],
$$
$$
\tilde\Pi_{\mathrm{id},+}\vec X\tilde\Pi_{\mathrm{id},-}=\frac12\left(\vec X_\perp-i\,\vec U\times\vec X\right)
=\frac12\left(\vec X-\frac{\vec X\cdot\vec Q}{B^2}\vec Q\right)-\frac{i}{4B}\,[\vec Q,\vec X],
$$
where $\vec X_\perp=\vec X-\dfrac{\vec X\cdot\vec Q}{B^2}\vec Q$. No axis is singled out. When $\vec X_\perp^2\neq0$ both projections are nonzero.

**The two nilpotents from a transverse vector.** Let $\vec X$ be a pure vector with $\vec X_\perp^2\neq0$, and put
$$
u_+=\tilde\Pi_{\mathrm{id},-}\vec X\tilde\Pi_{\mathrm{id},+},\qquad u_-=\tilde\Pi_{\mathrm{id},+}\vec X\tilde\Pi_{\mathrm{id},-}.
$$
Then
$$
u_+u_-=\vec X_\perp^2\,\tilde\Pi_{\mathrm{id},-},\qquad
u_-u_+=\vec X_\perp^2\,\tilde\Pi_{\mathrm{id},+},\qquad
u_\pm^2=0,
$$
as the expansion of the two projections shows: the cross terms cancel because $\vec X_\perp\cdot(\vec U\times\vec X_\perp)=0$. Then
$$
\vec\Pi_{\mathrm{nil},\pm}=\frac{u_\pm}{\sqrt{\vec X_\perp^2}}
$$
satisfy $\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-}$, $\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+}$, $\vec\Pi_{\mathrm{nil},\pm}^2=0$. Every admissible pair arises this way, and two choices of $\vec X$ give pairs differing by the reciprocal rescaling. The scalar is
$$
\vec X_\perp^2=\vec X^2+\frac{(\vec X\cdot\vec Q)^2}{B^2}.
$$

**The transverse unit vector.** If $\vec V$ is a pure unit vector with $\vec V\cdot\vec U=0$, then $\vec V\tilde\Pi_{\mathrm{id},+}\in\mathbb{B}_{\mathrm{nil},-}$ and $\vec V\tilde\Pi_{\mathrm{id},-}\in\mathbb{B}_{\mathrm{nil},+}$, and, up to the reciprocal rescaling,
$$
\vec\Pi_{\mathrm{nil},+}=i\,\vec V\tilde\Pi_{\mathrm{id},+},\qquad
\vec\Pi_{\mathrm{nil},-}=i\,\vec V\tilde\Pi_{\mathrm{id},-}.
$$
For $\vec V=\vec e_x$ and $\vec U=\vec e_z$ one has $\vec V\tilde\Pi_{\mathrm{id},+}=(\vec e_x+i\vec e_y)/2$ and $\vec V\tilde\Pi_{\mathrm{id},-}=(\vec e_x-i\vec e_y)/2$, and direct multiplication, using $\vec V^2=-e_t$, gives
$$
(\vec V\tilde\Pi_{\mathrm{id},+})(\vec V\tilde\Pi_{\mathrm{id},-})=-\tilde\Pi_{\mathrm{id},-},
\qquad
(\vec V\tilde\Pi_{\mathrm{id},-})(\vec V\tilde\Pi_{\mathrm{id},+})=-\tilde\Pi_{\mathrm{id},+}.
$$
A general transverse unit is $\vec V=\lambda\vec e_x+\mu\vec e_y$ with $\lambda^2+\mu^2=1$; the factor $\lambda-i\mu$ cancels in the normalised pair, so the same products hold. The factor $i$ on both generators restores the plus signs. This is the transverse-vector construction with $\vec X=\vec V$ and $\sqrt{\vec V_\perp^2}=i$.

**The symmetric closed form.** The vector $\vec w=\vec e_x+\vec e_y+\vec e_z$ is the only nonzero vector fixed by every permutation of the axes. Put $\Sigma=\vec w\cdot\vec Q=Q_x+Q_y+Q_z$. Then
$$
\vec w_\perp=\vec w-\frac{\Sigma}{B^2}\vec Q,\qquad
\vec w_\perp^2=\vec w^2+\frac{\Sigma^2}{B^2}=-3+\frac{\Sigma^2}{B^2}=\frac{\Sigma^2-3B^2}{B^2}.
$$
Therefore
$$
\boxed{\ \vec\Pi_{\mathrm{nil},\pm}=\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q\pm\dfrac{i}{2}\,[\vec Q,\vec w]}{2\sqrt{\Sigma^2-3B^2}}\ }
$$
with $\vec w=\vec e_x+\vec e_y+\vec e_z$ and $\Sigma=Q_x+Q_y+Q_z$. In full coordinates,
$$
\vec\Pi_{\mathrm{nil},\pm}=\frac{\Bigl(B-\dfrac{\Sigma Q_x}{B}\pm i(Q_y-Q_z)\Bigr)\vec e_x+\Bigl(B-\dfrac{\Sigma Q_y}{B}\pm i(Q_z-Q_x)\Bigr)\vec e_y+\Bigl(B-\dfrac{\Sigma Q_z}{B}\pm i(Q_x-Q_y)\Bigr)\vec e_z}{2\sqrt{\Sigma^2-3B^2}}.
$$
A permutation of the axes permutes the three components and leaves $B$ and $\Sigma$ unchanged, so the formula is symmetric in $x,y,z$. Expanding the brackets gives
$$
\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-},\qquad
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+},\qquad
\vec\Pi_{\mathrm{nil},\pm}^2=0,
$$
and the denominator is
$$
2\sqrt{\Sigma^2-3B^2}=2\sqrt{-\bigl((Q_x-Q_y)^2+(Q_y-Q_z)^2+(Q_z-Q_x)^2\bigr)}.
$$

**The exceptional cone and the chart.** The symmetric formula degenerates exactly on the cone
$$
\Sigma^2=3B^2,
\qquad\text{that is,}\qquad
(Q_x-Q_y)^2+(Q_y-Q_z)^2+(Q_z-Q_x)^2=0,
$$
which for real $\vec Q$ is the line $Q_x=Q_y=Q_z$. On that cone use the axis chart: for $\mu\in\{x,y,z\}$,
$$
\vec\Pi_{\mathrm{nil},\pm}=\frac{B\,\vec e_\mu-\dfrac{Q_\mu}{B}\,\vec Q\pm\dfrac{i}{2}\,[\vec Q,\vec e_\mu]}{2\sqrt{Q_\mu^2-B^2}},
$$
which is the transverse-vector construction with $\vec X=\vec e_\mu$. The chart with axis $\mu$ is defined when $Q_\mu^2\neq B^2$, that is, when $Q_\nu^2+Q_\rho^2\neq0$ for the two other coordinates. At least one of the three is defined whenever $B\neq0$: if all three failed, then $Q_x^2+Q_y^2=Q_y^2+Q_z^2=Q_z^2+Q_x^2=0$, hence $Q_x^2=Q_y^2=Q_z^2$ and $2Q_x^2=0$, so $B=0$. The charts are the one formula read with $\mu=x,y,z$, and the ones that are defined give pairs differing by the reciprocal rescaling. The symmetric formula off the cone and the axis charts on it cover every $\vec Q$ with $B\neq0$.

**The normalisation.** The symmetric formula off the exceptional cone, the axis chart on it and one fixed branch of the square root are the normalisation of *The Eigenbasis of a Radial Biquaternion*, §*The Transverse-Vector Construction*: they fix the scale of the pair, and with them the quadruple $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$ is unique. Without this choice the pair is determined only up to the reciprocal rescaling of the theorem above.

**Why no formula is axis-free everywhere.** A closed form with no auxiliary vector would be a map $F$ with $F(S\vec Q)=S\,F(\vec Q)$ for every rotation $S$, rational in $\vec Q$ and $B$. By invariant theory the only such maps are $F(\vec Q)=f(B^2)\vec Q$: the invariant tensors are $\delta_{ij}$ and $\epsilon_{ijk}$, and $\epsilon$ cannot build a vector from a single vector. But the corner is transverse to $\vec Q$, so $F$ would vanish. Every explicit generator therefore uses an auxiliary vector: the symmetric formula uses the permutation-invariant $\vec w$, the axis charts use $\vec e_x,\vec e_y,\vec e_z$. The corner line is a spinor line, and a spinor is not a function of $\vec Q$ alone.

**The standard pair.** For the opposite root, $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec e_z)$, the corner generators of *Peirce Decompositions of the Biquaternion Algebra*, §*The Biquaternion Case*, are
$$
\vec\Pi^{\mathrm{std}}_{\mathrm{nil},+}=\frac{i\vec e_x-\vec e_y}{2}\in\mathbb{B}_{\mathrm{nil},+},\qquad
\vec\Pi^{\mathrm{std}}_{\mathrm{nil},-}=\frac{i\vec e_x+\vec e_y}{2}\in\mathbb{B}_{\mathrm{nil},-},
$$
with $\vec\Pi^{\mathrm{std}}_{\mathrm{nil},+}\vec\Pi^{\mathrm{std}}_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},+}$ and $\vec\Pi^{\mathrm{std}}_{\mathrm{nil},-}\vec\Pi^{\mathrm{std}}_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},-}$. These are the $\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}$ of *Special Element and Peirce Conventions*, §*The Nilpotent Convention*, indexed by direction. The present root is $\vec{Ζ}=-i\vec e_z$ when $Q_z>0$ with the choice $B=Q_z$, which is the negative of that one; the two corner labels and the two idempotent labels are therefore exchanged. In the present indexing
$$
\vec\Pi_{\mathrm{nil},+}=\vec\Pi^{\mathrm{std}}_{\mathrm{nil},-},\qquad \vec\Pi_{\mathrm{nil},-}=\vec\Pi^{\mathrm{std}}_{\mathrm{nil},+},
$$
and the products are $\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-}$, $\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+}$, as required: $+$ first and $-$ second gives the $-$ rung here, which is the exchange and not a change of element.

### The Eigenbasis

The four elements
$$
\tilde\Pi_{\mathrm{id},+},\qquad \vec\Pi_{\mathrm{nil},-},\qquad \vec\Pi_{\mathrm{nil},+},\qquad \tilde\Pi_{\mathrm{id},-}
$$
form a $\mathbb{C}$-basis of $\mathbb{B}$. It is the **eigenbasis of $L_{\tilde Q}$**. In this basis the multiplication by $\tilde Q$ is diagonal:
$$
\tilde Q\tilde\Pi_{\mathrm{id},+}=\lambda_+\tilde\Pi_{\mathrm{id},+},\qquad
\tilde Q\vec\Pi_{\mathrm{nil},-}=\lambda_+\vec\Pi_{\mathrm{nil},-},\qquad
\tilde Q\vec\Pi_{\mathrm{nil},+}=\lambda_-\vec\Pi_{\mathrm{nil},+},\qquad
\tilde Q\tilde\Pi_{\mathrm{id},-}=\lambda_-\tilde\Pi_{\mathrm{id},-}.
$$
The diagonal values are
$$
\operatorname{diag}(\lambda_+,\lambda_+,\lambda_-,\lambda_-).
$$
The reason is the corner rule: an element of $\mathbb{B}_{st}$ has left sign $s$ and right sign $t$ under multiplication by the root $\vec{Ζ}$, and $\tilde Q=Q_te_t+\beta\,\vec{Ζ}$ acts on it on the left by $Q_t+i\,sB=\lambda_s$ and on the right by $Q_t+i\,tB=\lambda_t$. The four basis elements, their corners, and the two diagonal readings are collected in the table.

| Basis element | Corner | Left eigenvalue $L_{\tilde Q}$ | Right eigenvalue $R_{\tilde Q}$ |
|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},+}$ | $\mathbb{B}_{\mathrm{id},+}$ | $\lambda_+$ | $\lambda_+$ |
| $\vec\Pi_{\mathrm{nil},-}$ | $\mathbb{B}_{\mathrm{nil},+}$ | $\lambda_+$ | $\lambda_-$ |
| $\vec\Pi_{\mathrm{nil},+}$ | $\mathbb{B}_{\mathrm{nil},-}$ | $\lambda_-$ | $\lambda_+$ |
| $\tilde\Pi_{\mathrm{id},-}$ | $\mathbb{B}_{\mathrm{id},-}$ | $\lambda_-$ | $\lambda_-$ |

Thus the left action is diagonal with the values $\lambda_+,\lambda_+,\lambda_-,\lambda_-$, and the right action is diagonal with the values $\lambda_+,\lambda_-,\lambda_+,\lambda_-$, in the same basis.

### The Action of the Four Basis Elements

**In the eigenbasis $\mathcal{B}=(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$ the multiplication of the four basis elements is the table, and the left and right actions on the basis are read from it.**

The multiplication is the table.

| $PX$ | $\tilde\Pi_{\mathrm{id},+}$ | $\vec\Pi_{\mathrm{nil},-}$ | $\vec\Pi_{\mathrm{nil},+}$ | $\tilde\Pi_{\mathrm{id},-}$ |
|---|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},+}$ | $\tilde\Pi_{\mathrm{id},+}$ | $\vec\Pi_{\mathrm{nil},-}$ | $0$ | $0$ |
| $\vec\Pi_{\mathrm{nil},-}$ | $0$ | $0$ | $\tilde\Pi_{\mathrm{id},+}$ | $\vec\Pi_{\mathrm{nil},-}$ |
| $\vec\Pi_{\mathrm{nil},+}$ | $\vec\Pi_{\mathrm{nil},+}$ | $\tilde\Pi_{\mathrm{id},-}$ | $0$ | $0$ |
| $\tilde\Pi_{\mathrm{id},-}$ | $0$ | $0$ | $\vec\Pi_{\mathrm{nil},+}$ | $\tilde\Pi_{\mathrm{id},-}$ |

**The left action.** For $\tilde Q_2\in\mathbb{B}$ write $L_{\tilde Q_2}(X)=\tilde Q_2X$. Reading the table row by row,
$$
L_{\tilde\Pi_{\mathrm{id},+}}(\tilde\Pi_{\mathrm{id},+})=\tilde\Pi_{\mathrm{id},+},\quad
L_{\tilde\Pi_{\mathrm{id},+}}(\vec\Pi_{\mathrm{nil},-})=\vec\Pi_{\mathrm{nil},-},\quad
L_{\tilde\Pi_{\mathrm{id},+}}(\vec\Pi_{\mathrm{nil},+})=0,\quad
L_{\tilde\Pi_{\mathrm{id},+}}(\tilde\Pi_{\mathrm{id},-})=0,
$$
$$
L_{\vec\Pi_{\mathrm{nil},-}}(\tilde\Pi_{\mathrm{id},+})=0,\quad
L_{\vec\Pi_{\mathrm{nil},-}}(\vec\Pi_{\mathrm{nil},-})=0,\quad
L_{\vec\Pi_{\mathrm{nil},-}}(\vec\Pi_{\mathrm{nil},+})=\tilde\Pi_{\mathrm{id},+},\quad
L_{\vec\Pi_{\mathrm{nil},-}}(\tilde\Pi_{\mathrm{id},-})=\vec\Pi_{\mathrm{nil},-},
$$
$$
L_{\vec\Pi_{\mathrm{nil},+}}(\tilde\Pi_{\mathrm{id},+})=\vec\Pi_{\mathrm{nil},+},\quad
L_{\vec\Pi_{\mathrm{nil},+}}(\vec\Pi_{\mathrm{nil},-})=\tilde\Pi_{\mathrm{id},-},\quad
L_{\vec\Pi_{\mathrm{nil},+}}(\vec\Pi_{\mathrm{nil},+})=0,\quad
L_{\vec\Pi_{\mathrm{nil},+}}(\tilde\Pi_{\mathrm{id},-})=0,
$$
$$
L_{\tilde\Pi_{\mathrm{id},-}}(\tilde\Pi_{\mathrm{id},+})=0,\quad
L_{\tilde\Pi_{\mathrm{id},-}}(\vec\Pi_{\mathrm{nil},-})=0,\quad
L_{\tilde\Pi_{\mathrm{id},-}}(\vec\Pi_{\mathrm{nil},+})=\vec\Pi_{\mathrm{nil},+},\quad
L_{\tilde\Pi_{\mathrm{id},-}}(\tilde\Pi_{\mathrm{id},-})=\tilde\Pi_{\mathrm{id},-}.
$$
The four lists are the Peirce identities read as left multiplication: $\tilde\Pi_{\mathrm{id},+}$ keeps the two vectors of $S_+$ and kills $S_-$, $\tilde\Pi_{\mathrm{id},-}$ does the reverse, and the two nilpotents exchange the two spinor spaces in the two directions. In particular
$$
L_{\tilde\Pi_{\mathrm{id},+}}+L_{\tilde\Pi_{\mathrm{id},-}}=\mathrm{id},
\qquad
L_{\vec\Pi_{\mathrm{nil},+}}L_{\vec\Pi_{\mathrm{nil},-}}=L_{\tilde\Pi_{\mathrm{id},-}},
\qquad
L_{\vec\Pi_{\mathrm{nil},-}}L_{\vec\Pi_{\mathrm{nil},+}}=L_{\tilde\Pi_{\mathrm{id},+}},
\qquad
L_{\vec\Pi_{\mathrm{nil},\pm}}^2=0,
$$
which are $\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$, $\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-}$, $\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+}$ and $\vec\Pi_{\mathrm{nil},\pm}^2=0$.

For $\tilde Q$ itself the left action is diagonal,
$$
L_{\tilde Q}(\tilde\Pi_{\mathrm{id},+})=\lambda_+\tilde\Pi_{\mathrm{id},+},\quad
L_{\tilde Q}(\vec\Pi_{\mathrm{nil},-})=\lambda_+\vec\Pi_{\mathrm{nil},-},\quad
L_{\tilde Q}(\vec\Pi_{\mathrm{nil},+})=\lambda_-\vec\Pi_{\mathrm{nil},+},\quad
L_{\tilde Q}(\tilde\Pi_{\mathrm{id},-})=\lambda_-\tilde\Pi_{\mathrm{id},-},
$$
with the values $\lambda_+,\lambda_+,\lambda_-,\lambda_-$ on the four basis vectors in the order $\mathcal{B}$. This is the eigenbasis property of the stratum: each basis vector is an eigenvector of $L_{\tilde Q}$.

**The right action.** For $R_{\tilde Q_2}(X)=X\tilde Q_2$ the same table read column by column gives
$$
R_{\tilde\Pi_{\mathrm{id},+}}(\tilde\Pi_{\mathrm{id},+})=\tilde\Pi_{\mathrm{id},+},\quad
R_{\tilde\Pi_{\mathrm{id},+}}(\vec\Pi_{\mathrm{nil},-})=0,\quad
R_{\tilde\Pi_{\mathrm{id},+}}(\vec\Pi_{\mathrm{nil},+})=\vec\Pi_{\mathrm{nil},+},\quad
R_{\tilde\Pi_{\mathrm{id},+}}(\tilde\Pi_{\mathrm{id},-})=0,
$$
$$
R_{\vec\Pi_{\mathrm{nil},-}}(\tilde\Pi_{\mathrm{id},+})=\vec\Pi_{\mathrm{nil},-},\quad
R_{\vec\Pi_{\mathrm{nil},-}}(\vec\Pi_{\mathrm{nil},-})=0,\quad
R_{\vec\Pi_{\mathrm{nil},-}}(\vec\Pi_{\mathrm{nil},+})=\tilde\Pi_{\mathrm{id},-},\quad
R_{\vec\Pi_{\mathrm{nil},-}}(\tilde\Pi_{\mathrm{id},-})=0,
$$
$$
R_{\vec\Pi_{\mathrm{nil},+}}(\tilde\Pi_{\mathrm{id},+})=0,\quad
R_{\vec\Pi_{\mathrm{nil},+}}(\vec\Pi_{\mathrm{nil},-})=\tilde\Pi_{\mathrm{id},+},\quad
R_{\vec\Pi_{\mathrm{nil},+}}(\vec\Pi_{\mathrm{nil},+})=0,\quad
R_{\vec\Pi_{\mathrm{nil},+}}(\tilde\Pi_{\mathrm{id},-})=\vec\Pi_{\mathrm{nil},+},
$$
$$
R_{\tilde\Pi_{\mathrm{id},-}}(\tilde\Pi_{\mathrm{id},+})=0,\quad
R_{\tilde\Pi_{\mathrm{id},-}}(\vec\Pi_{\mathrm{nil},-})=\vec\Pi_{\mathrm{nil},-},\quad
R_{\tilde\Pi_{\mathrm{id},-}}(\vec\Pi_{\mathrm{nil},+})=0,\quad
R_{\tilde\Pi_{\mathrm{id},-}}(\tilde\Pi_{\mathrm{id},-})=\tilde\Pi_{\mathrm{id},-},
$$
and for $\tilde Q$
$$
R_{\tilde Q}(\tilde\Pi_{\mathrm{id},+})=\lambda_+\tilde\Pi_{\mathrm{id},+},\quad
R_{\tilde Q}(\vec\Pi_{\mathrm{nil},-})=\lambda_-\vec\Pi_{\mathrm{nil},-},\quad
R_{\tilde Q}(\vec\Pi_{\mathrm{nil},+})=\lambda_+\vec\Pi_{\mathrm{nil},+},\quad
R_{\tilde Q}(\tilde\Pi_{\mathrm{id},-})=\lambda_-\tilde\Pi_{\mathrm{id},-},
$$
with the values $\lambda_+,\lambda_-,\lambda_+,\lambda_-$. The left and right actions do not coincide: $R_{\tilde Q}$ and $L_{\tilde Q}$ agree on an element exactly when the element is central, that is, on $\mathbb{C}e_t$.

**A general element.** For $\tilde Q_2=Q_{2,11}\tilde\Pi_{\mathrm{id},+}+Q_{2,12}\vec\Pi_{\mathrm{nil},-}+Q_{2,21}\vec\Pi_{\mathrm{nil},+}+Q_{2,22}\tilde\Pi_{\mathrm{id},-}$ the left action on the basis is
$$
L_{\tilde Q_2}(\tilde\Pi_{\mathrm{id},+})=Q_{2,11}\tilde\Pi_{\mathrm{id},+}+Q_{2,21}\vec\Pi_{\mathrm{nil},+},\qquad
L_{\tilde Q_2}(\vec\Pi_{\mathrm{nil},-})=Q_{2,11}\vec\Pi_{\mathrm{nil},-}+Q_{2,21}\tilde\Pi_{\mathrm{id},-},
$$
$$
L_{\tilde Q_2}(\vec\Pi_{\mathrm{nil},+})=Q_{2,12}\tilde\Pi_{\mathrm{id},+}+Q_{2,22}\vec\Pi_{\mathrm{nil},+},\qquad
L_{\tilde Q_2}(\tilde\Pi_{\mathrm{id},-})=Q_{2,12}\vec\Pi_{\mathrm{nil},-}+Q_{2,22}\tilde\Pi_{\mathrm{id},-},
$$
and the right action is
$$
R_{\tilde Q_2}(\tilde\Pi_{\mathrm{id},+})=Q_{2,11}\tilde\Pi_{\mathrm{id},+}+Q_{2,12}\vec\Pi_{\mathrm{nil},-},\qquad
R_{\tilde Q_2}(\vec\Pi_{\mathrm{nil},-})=Q_{2,21}\tilde\Pi_{\mathrm{id},+}+Q_{2,22}\vec\Pi_{\mathrm{nil},-},
$$
$$
R_{\tilde Q_2}(\vec\Pi_{\mathrm{nil},+})=Q_{2,11}\vec\Pi_{\mathrm{nil},+}+Q_{2,12}\tilde\Pi_{\mathrm{id},-},\qquad
R_{\tilde Q_2}(\tilde\Pi_{\mathrm{id},-})=Q_{2,21}\vec\Pi_{\mathrm{nil},+}+Q_{2,22}\tilde\Pi_{\mathrm{id},-}.
$$
The two actions are diagonal exactly on the diagonal subalgebra $\mathbb{C}\tilde\Pi_{\mathrm{id},+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},-}$, of which $\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},+}+\lambda_-\tilde\Pi_{\mathrm{id},-}$ is the member with the prescribed eigenvalues. This is the precise sense in which the Peirce coordinates of $\tilde Q_2=\tilde Q$ are the eigenvalues: $Q_{2,12}=Q_{2,21}=0$ is the condition that both actions be diagonal, and $\tilde Q$ is the member with $Q_{2,11}=\lambda_+$ and $Q_{2,22}=\lambda_-$.

**The four elements of the fixed basis.** The coordinates of $e_t,\vec e_x,\vec e_y,\vec e_z$ in $\mathcal{B}$ are read from the expansions. In the standard case, $Q_x=Q_y=0$ with the standard root $i\vec e_z$, that is $B=-Q_z$ and $\lambda_\pm=Q_t\mp iQ_z$, the nilpotents are
$$
\vec\Pi_{\mathrm{nil},-}=\frac{i\vec e_x-\vec e_y}{2},\qquad
\vec\Pi_{\mathrm{nil},+}=\frac{i\vec e_x+\vec e_y}{2},
$$
and
$$
e_t=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-},\qquad
\vec e_x=-i(\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}),\qquad
\vec e_y=\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-},\qquad
\vec e_z=-i\tilde\Pi_{\mathrm{id},+}+i\tilde\Pi_{\mathrm{id},-}.
$$
Their coordinates are
$$
e_t=(1,0,0,1),\qquad
\vec e_x=(0,-i,-i,0),\qquad
\vec e_y=(0,-1,1,0),\qquad
\vec e_z=(-i,0,0,i),
$$
and the left action of the four on the basis is read from the table. In particular $\vec e_x,\vec e_y,\vec e_z$ satisfy $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$, as the fixed basis does, so the same identities hold for their left actions.

**A general pure element.** Off the axis the coordinates of $\vec e_x,\vec e_y,\vec e_z$ depend on $\vec Q$. For any pure $\vec X$,
$$
\vec X=i\,\frac{\vec X\cdot\vec Q}{B}\,(\tilde\Pi_{\mathrm{id},+}-\tilde\Pi_{\mathrm{id},-})+X_{12}\vec\Pi_{\mathrm{nil},-}+X_{21}\vec\Pi_{\mathrm{nil},+},
\qquad
X_{12}\tilde\Pi_{\mathrm{id},-}=\vec\Pi_{\mathrm{nil},+}\vec X\tilde\Pi_{\mathrm{id},-},
\qquad
X_{21}\tilde\Pi_{\mathrm{id},+}=\vec\Pi_{\mathrm{nil},-}\vec X\tilde\Pi_{\mathrm{id},+},
$$
so its coordinates in $\mathcal{B}$ are
$$
\vec X=\Bigl(i\,\frac{\vec X\cdot\vec Q}{B},\;X_{12},\;X_{21},\;-i\,\frac{\vec X\cdot\vec Q}{B}\Bigr).
$$
The standard case is $\vec Q=Q_z\vec e_z$, $B=-Q_z$.

### The Eigenbasis of Left Multiplication

**A basis of $\mathbb{B}$ is an eigenbasis of $L_{\tilde Q}$ if each of its vectors $b$ satisfies $\tilde Qb=\mu b$ for some scalar $\mu$. The basis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$ is one. It is the normalised Peirce representative: the two idempotents are the spectral idempotents and the two nilpotents are the corner generators whose scale is fixed by the normalisation. As an arbitrary eigenbasis it is not unique, because each eigenspace is two-dimensional; as this representative it is unique with the normalisation fixed.**

Write
$$
L_{\tilde Q}(\tilde Q_2)=\tilde Q\tilde Q_2,\qquad R_{\tilde Q}(\tilde Q_2)=\tilde Q_2\tilde Q.
$$
An eigenvector of $L_{\tilde Q}$ with eigenvalue $\mu$ is a nonzero element $\tilde Q_2$ with $\tilde Q\tilde Q_2=\mu\tilde Q_2$. The diagonal property of the eigenbasis reads
$$
\tilde Q\tilde\Pi_{\mathrm{id},+}=\lambda_+\tilde\Pi_{\mathrm{id},+},\qquad
\tilde Q\vec\Pi_{\mathrm{nil},-}=\lambda_+\vec\Pi_{\mathrm{nil},-},\qquad
\tilde Q\vec\Pi_{\mathrm{nil},+}=\lambda_-\vec\Pi_{\mathrm{nil},+},\qquad
\tilde Q\tilde\Pi_{\mathrm{id},-}=\lambda_-\tilde\Pi_{\mathrm{id},-},
$$
so the basis is an eigenbasis; the left action in it is diagonal with the values $\lambda_+,\lambda_+,\lambda_-,\lambda_-$.

**The two eigenspaces.** The eigenspaces are two-dimensional:
$$
\ker(L_{\tilde Q}-\lambda_+)=\tilde\Pi_{\mathrm{id},+}\mathbb{B}=\mathbb{C}\tilde\Pi_{\mathrm{id},+}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-},
\qquad
\ker(L_{\tilde Q}-\lambda_-)=\tilde\Pi_{\mathrm{id},-}\mathbb{B}=\mathbb{C}\vec\Pi_{\mathrm{nil},+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},-}.
$$
These are the two minimal **right** ideals. The basis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-})$ is a basis of the first, $(\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$ a basis of the second.

**Uniqueness.** An arbitrary eigenbasis of $L_{\tilde Q}$ is any pair of bases of these two eigenspaces, so it is not unique. The Peirce basis is the representative singled out by the spectral data: it orders each eigenspace as $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-})$ and $(\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$, the diagonal idempotent first, and the pair $(\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-})$ is determined up to the reciprocal rescaling before the normalisation, and the normalisation fixes the scale. This is the precise sense in which $\mathcal{B}(\tilde Q)$ is the eigenbasis of $\tilde Q$: it is the unique normalised Peirce basis, not the unique basis of eigenvectors.

**The left ideals are eigenspaces of right multiplication.** The two minimal left ideals
$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}=\mathbb{C}\tilde\Pi_{\mathrm{id},+}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+},
\qquad
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},-}=\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},-}
$$
are not eigenspaces of $L_{\tilde Q}$: each contains one eigenvector for $\lambda_+$ and one for $\lambda_-$. They are the eigenspaces of $R_{\tilde Q}$,
$$
\ker(R_{\tilde Q}-\lambda_+)=S_+,\qquad
\ker(R_{\tilde Q}-\lambda_-)=S_-,
$$
and the right action in the same basis is diagonal with the values $\lambda_+,\lambda_-,\lambda_+,\lambda_-$.
The reason is the side of the multiplication: $L_{\tilde Q}$ multiplies on the left and preserves each right ideal, $R_{\tilde Q}$ multiplies on the right and preserves each left ideal.

The two readings are compared in the table.

| Operator | Eigenvalue | Eigenspace | Dimension over $\mathbb{C}$ | Basis |
|---|---|---|---|---|
| $L_{\tilde Q}$ | $\lambda_+$ | $\tilde\Pi_{\mathrm{id},+}\mathbb{B}$ | $2$ | $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-})$ |
| $L_{\tilde Q}$ | $\lambda_-$ | $\tilde\Pi_{\mathrm{id},-}\mathbb{B}$ | $2$ | $(\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$ |
| $R_{\tilde Q}$ | $\lambda_+$ | $\mathbb{B}\tilde\Pi_{\mathrm{id},+}=S_+$ | $2$ | $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},+})$ |
| $R_{\tilde Q}$ | $\lambda_-$ | $\mathbb{B}\tilde\Pi_{\mathrm{id},-}=S_-$ | $2$ | $(\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-})$ |

**Restriction to one left ideal.** On $S_+$ the operator $L_{\tilde Q}$ has the two distinct eigenvalues $\lambda_+,\lambda_-$, with eigenbasis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},+})$; on $S_-$ it has the same two eigenvalues, with eigenbasis $(\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-})$. On each, the eigenvalues are distinct, so the eigenbasis is unique up to two independent scales.

**The eigenprojection and the projector.** The element $\tilde\Pi_{\mathrm{id},+}$ is the eigenprojection of the eigenvalue decomposition. The operator $L_{\tilde\Pi_{\mathrm{id},+}}$ is the spectral projector onto the $\lambda_+$-eigenspace of $L_{\tilde Q}$: it sends $\tilde Q_2$ to $\tilde\Pi_{\mathrm{id},+}\tilde Q_2$, the first Peirce component, and its image is the two-dimensional right ideal $\tilde\Pi_{\mathrm{id},+}\mathbb{B}$. The two objects must not be confused: $L_{\tilde\Pi_{\mathrm{id},+}}$ is an operator on the four-dimensional algebra, while the spectral projector of the multiplication map is defined on the algebra itself.

## Spinors and the Peirce Index

**A spinor space of $\mathbb{B}$ is a minimal nonzero left ideal. The two spinor spaces are $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ and $S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},-}$, each a complex plane, and the algebra is their direct sum.** This is the specialisation of §*Spinors and the Peirce Index* of *The Eigenbasis of a Radial Biquaternion*.

### The Two Spinor Spaces

The two spaces are
$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}=\mathbb{C}\tilde\Pi_{\mathrm{id},+}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+},
\qquad
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},-}=\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},-},
$$
each of complex dimension two, and
$$
\mathbb{B}=S_+\oplus S_-.
$$
A **spinor of the first Peirce copy** is an element of $S_+$; a **spinor of the second Peirce copy** is an element of $S_-$.

**The module structure.** Left multiplication makes $S_+$ and $S_-$ left $\mathbb{B}$-modules, and each is a complex plane: a spinor has two complex coordinates. The two are isomorphic as left modules: right multiplication by $\vec\Pi_{\mathrm{nil},-}$ maps $S_+$ onto $S_-$, with inverse right multiplication by $\vec\Pi_{\mathrm{nil},+}$, because
$$
\tilde\Pi_{\mathrm{id},+}\vec\Pi_{\mathrm{nil},-}=\vec\Pi_{\mathrm{nil},-},\qquad
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+},
\qquad
\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-},
\qquad
\tilde\Pi_{\mathrm{id},-}\vec\Pi_{\mathrm{nil},+}=\vec\Pi_{\mathrm{nil},+}.
$$
They are nevertheless distinct subspaces of $\mathbb{B}$, and the direct sum is the whole algebra.

### The Left Action and the Definition of the Peirce Index

In the eigenbasis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},+})$ of $S_+$, a spinor of the first Peirce copy is
$$
\zeta_+=Q_{2,11}\tilde\Pi_{\mathrm{id},+}+Q_{2,21}\vec\Pi_{\mathrm{nil},+},\qquad Q_{2,11},Q_{2,21}\in\mathbb{C},
$$
with the coordinate pair $(Q_{2,11},Q_{2,21})$, the first column of the matrix model of §*Matrices and the Column Correspondence*. Under left multiplication by $\tilde Q$,
$$
\tilde Q\zeta_+=\lambda_+Q_{2,11}\tilde\Pi_{\mathrm{id},+}+\lambda_-Q_{2,21}\vec\Pi_{\mathrm{nil},+},
$$
so the coordinate pair is sent to
$$
(Q_{2,11},Q_{2,21})\longmapsto(\lambda_+Q_{2,11},\;\lambda_-Q_{2,21}).
$$
A spinor of the second Peirce copy is an element of $S_-$,
$$
\zeta_-=Q_{2,12}\vec\Pi_{\mathrm{nil},-}+Q_{2,22}\tilde\Pi_{\mathrm{id},-},\qquad Q_{2,12},Q_{2,22}\in\mathbb{C}.
$$
The order of the coefficients follows the eigenbasis $(\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-})$ of $S_-$, in which the eigenvalues are $(\lambda_+,\lambda_-)$, so the coordinate pair is $(Q_{2,12},Q_{2,22})$, the second column of the matrix model of §*Matrices and the Column Correspondence*, and
$$
\tilde Q\zeta_-=\lambda_+Q_{2,12}\vec\Pi_{\mathrm{nil},-}\lambda_-Q_{2,22}\tilde\Pi_{\mathrm{id},-}
\longmapsto
(\lambda_+Q_{2,12},\;\lambda_-Q_{2,22}).
$$
**Left versus right multiplication.** The diagonal action displayed above is the action of $L_{\tilde Q}$ on each spinor space, and it carries both eigenvalues. The space $S_+$ is not an eigenspace of $L_{\tilde Q}$; it is the $\lambda_+$-eigenspace of the right multiplication $R_{\tilde Q}$, and $S_-$ is the $\lambda_-$-eigenspace. The distinction is the side on which $\tilde Q$ multiplies: $R_{\tilde Q}$ is scalar on each $S_\pm$, while $L_{\tilde Q}$ carries the two eigenvalues on each. This is the content of §*The Eigenbasis of Left Multiplication*.

The basis $(\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-})$ is part of the definition: writing the two vectors in the other order would exchange the two diagonal values.

The two spinor spaces and their coordinates are collected in the table.

| Spinor space | Eigenbasis | Spinor | Coordinates |
|---|---|---|---|
| $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ | $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},+})$ | $Q_{2,11}\tilde\Pi_{\mathrm{id},+}+Q_{2,21}\vec\Pi_{\mathrm{nil},+}$ | $(Q_{2,11},Q_{2,21})$, column $1$ |
| $S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},-}$ | $(\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-})$ | $Q_{2,12}\vec\Pi_{\mathrm{nil},-}+Q_{2,22}\tilde\Pi_{\mathrm{id},-}$ | $(Q_{2,12},Q_{2,22})$, column $2$ |

**A general element is a pair of spinors.** Every $\tilde Q_2\in\mathbb{B}$ splits as
$$
\tilde Q_2=\tilde Q_2\tilde\Pi_{\mathrm{id},+}+\tilde Q_2\tilde\Pi_{\mathrm{id},-},
$$
and the two summands are a spinor of the first Peirce copy and a spinor of the second Peirce copy. In the eigenbasis coordinates they are
$$
\tilde Q_2\longmapsto(Q_{2,11},Q_{2,12},Q_{2,21},Q_{2,22}),
\qquad
\tilde Q_2\tilde\Pi_{\mathrm{id},+}\longmapsto(Q_{2,11},Q_{2,21}),
\qquad
\tilde Q_2\tilde\Pi_{\mathrm{id},-}\longmapsto(Q_{2,12},Q_{2,22}).
$$
A general element is therefore not a spinor: it has one spinor component of each Peirce copy.

**Complex dimensions.** Each spinor has two complex components, hence four real parameters. The two spinor spaces have complex dimension two and real dimension four each, and their direct sum has the complex dimension four and the real dimension eight of $\mathbb{B}$. The label "first" versus "second" is fixed by the convention $\tilde\Pi_{\mathrm{id},+}=(e_t+\vec{Ζ})/2$; replacing the square root by its negative, or exchanging the two labels, exchanges the two Peirce copies.

### Matrices and the Column Correspondence

Fix the assignment
$$
\tilde\Pi_{\mathrm{id},+}\mapsto E_{11},\qquad
\vec\Pi_{\mathrm{nil},-}\mapsto E_{12},\qquad
\vec\Pi_{\mathrm{nil},+}\mapsto E_{21},\qquad
\tilde\Pi_{\mathrm{id},-}\mapsto E_{22},
$$
where $E_{ij}$ is the matrix unit with $1$ in row $i$ and column $j$. Then every $\tilde Q_2\in\mathbb{B}$ has the unique expansion
$$
\tilde Q_2=Q_{2,11}\tilde\Pi_{\mathrm{id},+}+Q_{2,12}\vec\Pi_{\mathrm{nil},-}+Q_{2,21}\vec\Pi_{\mathrm{nil},+}+Q_{2,22}\tilde\Pi_{\mathrm{id},-},
\qquad Q_{2,ij}\in\mathbb{C},
$$
and is represented by
$$
\mathsf M_2^{Q}(\tilde Q_2)=\begin{pmatrix}Q_{2,11}&Q_{2,12}\\Q_{2,21}&Q_{2,22}\end{pmatrix}.
$$
The element $\tilde Q_2=\tilde Q$ has $Q_{2,11}=\lambda_+$, $Q_{2,22}=\lambda_-$ and $Q_{2,12}=Q_{2,21}=0$, so
$$
\mathsf M_2^{Q}(\tilde Q)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}.
$$

The two columns are the two spinor spaces:
$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}\longleftrightarrow\operatorname{span}\{E_{11},E_{21}\}=\text{column }1,
\qquad
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},-}\longleftrightarrow\operatorname{span}\{E_{12},E_{22}\}=\text{column }2.
$$
The first column of $\mathsf M_2^{Q}(\tilde Q_2)$ is the coordinate vector of $\tilde Q_2\tilde\Pi_{\mathrm{id},+}$, the second is the coordinate vector of $\tilde Q_2\tilde\Pi_{\mathrm{id},-}$.

A spinor of the first Peirce copy
$$
\zeta_+=\alpha\tilde\Pi_{\mathrm{id},+}+\beta\vec\Pi_{\mathrm{nil},+}
\longleftrightarrow
\begin{pmatrix}\alpha\\\beta\end{pmatrix}
$$
is represented by the matrix
$$
\begin{pmatrix}\alpha&0\\\beta&0\end{pmatrix},
$$
whose first column is $\zeta_+$ and whose second column is zero. A spinor of the second Peirce copy
$$
\zeta_-=\gamma\vec\Pi_{\mathrm{nil},-}\delta\tilde\Pi_{\mathrm{id},-}
\longleftrightarrow
\begin{pmatrix}\gamma\\\delta\end{pmatrix}
$$
is represented by the matrix
$$
\begin{pmatrix}0&\gamma\\0&\delta\end{pmatrix},
$$
whose first column is zero and whose second column is $\zeta_-$. The order $(\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-})$ is the eigenbasis of $S_-$ used above; it is the order in which the diagonal values are $(\lambda_+,\lambda_-)$.

Multiplication by $\tilde Q$ acts on the first column by $\mathsf M_2^{Q}(\tilde Q)$,
$$
\tilde Q\zeta_+\longleftrightarrow
\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}
\begin{pmatrix}\alpha\\\beta\end{pmatrix}
=
\begin{pmatrix}\lambda_+\alpha\\\lambda_-\beta\end{pmatrix},
$$
and on the second column by the same matrix,
$$
\tilde Q\zeta_-\longleftrightarrow
\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}
\begin{pmatrix}\gamma\\\delta\end{pmatrix}
=
\begin{pmatrix}\lambda_+\gamma\\\lambda_-\delta\end{pmatrix}.
$$
This is the precise statement that the two spinor spaces are the two columns and that multiplication by $\tilde Q$ acts on both by the same diagonal matrix. A general element of $\mathbb{B}$ is not a spinor: its matrix has two nonzero columns, one in each spinor space.

## What Depends on $\tilde Q$ and What Does Not

The eigenbasis data depend on $\tilde Q$ through its root. The comparison is collected in the table.

| Object | Depends on $\tilde Q$? |
|---|---|
| Root $\vec{Ζ}$ and idempotents $\tilde\Pi_{\mathrm{id},\pm}$ | yes |
| Corner lines $\mathbb{B}_{\mathrm{nil},+},\mathbb{B}_{\mathrm{nil},-}$ as subspaces | yes |
| Left ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ and $S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},-}$ | yes |
| Pair $(\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-})$ | yes, through the root; the residual scale is removed by the normalisation |
| Diagonal values $(\lambda_+,\lambda_-)$ of $L_{\tilde Q}$ | yes |
| Peirce coordinates of a general element $\tilde Q_2$ | yes |

The eigenbasis is not the standard Peirce basis attached to the fixed root $i\vec e_z$. The two coincide, up to the reciprocal rescaling, exactly when $\vec Q$ is parallel to $\vec e_z$, that is, when $Q_x=Q_y=0$. In that case $\vec{Ζ}=\pm i\vec e_z$, the pair is the standard pair up to the exchange of its two members, and the nilpotents are $\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}$, in one order or the other, up to the reciprocal rescaling.

## The Eigenbasis Data

Given $\tilde Q$ with $B^2\neq0$, the following data are attached to $\tilde Q$:
$$
\vec{Ζ}=-\frac{i\vec Q}{B},\qquad
\tilde\Pi_{\mathrm{id},\pm}=\frac{e_t\pm\vec{Ζ}}{2},\qquad
\lambda_\pm=Q_t\pm \beta,
$$
$$
\vec\Pi_{\mathrm{nil},+}\in\mathbb{B}_{\mathrm{nil},-},\qquad
\vec\Pi_{\mathrm{nil},-}\in\mathbb{B}_{\mathrm{nil},+},\qquad
\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-},\qquad
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+},\qquad
\vec\Pi_{\mathrm{nil},\pm}^2=0,
$$
with the symmetric closed form
$$
\vec\Pi_{\mathrm{nil},\pm}=\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q\pm\dfrac{i}{2}\,[\vec Q,\vec w]}{2\sqrt{\Sigma^2-3B^2}},
\qquad
\vec w=\vec e_x+\vec e_y+\vec e_z,\quad \Sigma=Q_x+Q_y+Q_z,
$$
valid off the cone $\Sigma^2=3B^2$; on that cone the axis charts
$$
\vec\Pi_{\mathrm{nil},\pm}=\frac{B\,\vec e_\mu-\dfrac{Q_\mu}{B}\,\vec Q\pm\dfrac{i}{2}\,[\vec Q,\vec e_\mu]}{2\sqrt{Q_\mu^2-B^2}},
\qquad \mu=x,y,z,
$$
cover the pair, at least one of the three being defined, and the defined readings differ by the reciprocal rescaling.
$$
\mathbb{B}=\mathbb{C}\tilde\Pi_{\mathrm{id},+}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},-},
$$
$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}=\mathbb{C}\tilde\Pi_{\mathrm{id},+}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+},\qquad
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},-}=\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},-},
$$
and every $\tilde Q_2\in\mathbb{B}$ has the unique expansion
$$
\tilde Q_2=Q_{2,11}\tilde\Pi_{\mathrm{id},+}+Q_{2,12}\vec\Pi_{\mathrm{nil},-}+Q_{2,21}\vec\Pi_{\mathrm{nil},+}+Q_{2,22}\tilde\Pi_{\mathrm{id},-},
\qquad Q_{2,ij}\in\mathbb{C},
$$
with $\tilde Q_2=\tilde Q$ having $Q_{2,11}=\lambda_+$, $Q_{2,22}=\lambda_-$ and $Q_{2,12}=Q_{2,21}=0$.

**Diagonal property.**
$$
\tilde Q\tilde\Pi_{\mathrm{id},+}=\lambda_+\tilde\Pi_{\mathrm{id},+},\qquad
\tilde Q\vec\Pi_{\mathrm{nil},-}=\lambda_+\vec\Pi_{\mathrm{nil},-},\qquad
\tilde Q\vec\Pi_{\mathrm{nil},+}=\lambda_-\vec\Pi_{\mathrm{nil},+},\qquad
\tilde Q\tilde\Pi_{\mathrm{id},-}=\lambda_-\tilde\Pi_{\mathrm{id},-}.
$$
The eigenbasis of $L_{\tilde Q}$ has eigenvalues
$$
(\lambda_+,\lambda_+,\lambda_-,\lambda_-).
$$
The $\lambda_+$-eigenspace of $L_{\tilde Q}$ is the right ideal $\tilde\Pi_{\mathrm{id},+}\mathbb{B}$, with basis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-})$; the $\lambda_-$-eigenspace is $\tilde\Pi_{\mathrm{id},-}\mathbb{B}$, with basis $(\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$. The two left ideals $S_+,S_-$ are the eigenspaces of $R_{\tilde Q}$, with eigenvalues $\lambda_+,\lambda_-$ respectively. On each left ideal the restriction of $L_{\tilde Q}$ has the distinct eigenvalues $(\lambda_+,\lambda_-)$, so the eigenbasis of that restriction is unique up to two independent scales.

**Spinors.**
A spinor of the first Peirce copy is an element of $S_+$,
$$
\zeta_+=Q_{2,11}\tilde\Pi_{\mathrm{id},+}+Q_{2,21}\vec\Pi_{\mathrm{nil},+},
\qquad (Q_{2,11},Q_{2,21})\in\mathbb{C}^2,
$$
and under left multiplication
$$
\tilde Q\zeta_+=\lambda_+Q_{2,11}\tilde\Pi_{\mathrm{id},+}+\lambda_-Q_{2,21}\vec\Pi_{\mathrm{nil},+},
\qquad\text{that is,}\qquad
(Q_{2,11},Q_{2,21})\longmapsto(\lambda_+Q_{2,11},\;\lambda_-Q_{2,21}).
$$
A spinor of the second Peirce copy is an element of $S_-$,
$$
\zeta_-=Q_{2,12}\vec\Pi_{\mathrm{nil},-}+Q_{2,22}\tilde\Pi_{\mathrm{id},-},
\qquad (Q_{2,12},Q_{2,22})\in\mathbb{C}^2,
$$
and under left multiplication
$$
\tilde Q\zeta_-=\lambda_+Q_{2,12}\vec\Pi_{\mathrm{nil},-}\lambda_-Q_{2,22}\tilde\Pi_{\mathrm{id},-},
\qquad\text{that is,}\qquad
(Q_{2,12},Q_{2,22})\longmapsto(\lambda_+Q_{2,12},\;\lambda_-Q_{2,22}).
$$
The two spinor spaces are the two Peirce carriers, which here are the two minimal left ideals; under left multiplication each is a complex plane carrying the two eigenvalues $\lambda_+,\lambda_-$.

**Matrices.**
With
$$
\tilde\Pi_{\mathrm{id},+}\mapsto E_{11},\qquad
\vec\Pi_{\mathrm{nil},-}\mapsto E_{12},\qquad
\vec\Pi_{\mathrm{nil},+}\mapsto E_{21},\qquad
\tilde\Pi_{\mathrm{id},-}\mapsto E_{22},
$$
a general element has the matrix
$$
\mathsf M_2^{Q}(\tilde Q_2)=\begin{pmatrix}Q_{2,11}&Q_{2,12}\\Q_{2,21}&Q_{2,22}\end{pmatrix},
\qquad
\mathsf M_2^{Q}(\tilde Q)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}.
$$
The first column is $S_+$, the second is $S_-$, and multiplication by $\tilde Q$ acts on both by $\operatorname{diag}(\lambda_+,\lambda_-)$.

## Multiplication and Inversion

**Products stay in the group of invertibles.** The norm is multiplicative, so for $\tilde Q,\tilde Q_2\in\Sigma_{11}$,

$$
\langle\tilde Q_2\tilde Q\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}\neq0,
$$

and the product lies in $\mathbb{B}^\times=\Sigma_{10}\sqcup\Sigma_{11}$. Both outcomes occur.

**Theorem (both outcomes).**

$$
\Sigma_{11}\cdot\Sigma_{11}\subseteq\Sigma_{10}\cup\Sigma_{11},
$$

and the product of two elements of the stratum can lie in $\Sigma_{11}$ and can lie in $\Sigma_{10}$.

*Witnesses.* For the first, $\tilde Q=e_t+\vec e_x$ has $\langle\tilde Q\rangle_{\natural}=2$ and $B^2=1$, and

$$
\tilde Q^2=e_t+2\vec e_x+\vec e_x^2=2\vec e_x,
$$

with $\langle\tilde Q\rangle_{\natural}=4$ and $B^2=4$: it stays in the stratum. For the second, $\tilde Q_2=e_t+2\vec e_x$ and $\tilde Q=e_t-2\vec e_x$ both have $\langle\tilde Q\rangle_{\natural}=5$ and $B^2=4$, and

$$
\tilde Q_2\tilde Q=e_t-4\vec e_x^2=5e_t,
$$

with $B^2=0$ and $\langle\tilde Q\rangle_{\natural}=25$: the product lies on the scalar line, in $\Sigma_{10}^{\mathrm{s}}$.

**Squares.** The square of an element of the stratum has eigenvalues $\lambda_+^2,\lambda_-^2$ and

$$
B^2(\tilde Q^2)=4Q_t^2B^2(\tilde Q).
$$

Hence

$$
\tilde Q^2\in\Sigma_{11}\ \text{if }Q_t\neq0,\qquad
\tilde Q^2=-B^2(\tilde Q)\,e_t\in\Sigma_{10}^{\mathrm{s}}\ \text{if }Q_t=0.
$$

The second case is exactly $\lambda_-=-\lambda_+$; the pure vector $\vec e_x+\vec e_y$ is the standard witness,

$$
(\vec e_x+\vec e_y)^2=-2e_t.
$$

So squaring can leave the stratum, and it leaves it precisely through the vertex of the spectral cone.

**Inversion and closure.** The stratum is inverse-closed, because $\langle\tilde Q^{-1}\rangle_{\natural}\neq0$ and $B^2(\tilde Q^{-1})\neq0$; it is not product-closed, by the theorem. It is therefore a **symmetric subset** of the group of invertibles, not a subgroup. In fact it contains no subgroup at all, since every subgroup contains the identity and $e_t\notin\Sigma_{11}$.

**Caveat on the parametrisation.** Although $\lambda_+e_++\lambda_-e_-$ is unique, products do not add eigenvalues: the eigenvalues of $\tilde Q_2\tilde Q$ are not determined by those of $\tilde Q_2$ and $\tilde Q$ separately. Only their product is, through the norm.

## Relation to the Two Cones

**The stratum is the complement of both cones.** As point sets,

$$
\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S),\qquad
\mathbb{B}=\Sigma_{11}\sqcup\Sigma_{10}\sqcup\Sigma_{01}\sqcup\Sigma_{00}.
$$

It is the only stratum off both cones, and its closure is all of $\mathbb{B}$.

**The two cones are tangent exactly on the common stratum.** The defining functions satisfy the identity

$$
N-B^2=Q_t^2,
$$

so their gradients,

$$
\nabla N=2(Q_t,\vec Q),\qquad \nabla B^2=2(0,\vec Q),
$$

coincide whenever $Q_t=0$. At a common point of the two cones one has $Q_t=0$ and $B^2=0$, which is $\Sigma_{00}$; there the gradients are both $2(0,\vec Q)$, equal and non-zero off the origin. So the cones are tangent along $\Sigma_{00}\setminus\{0\}$ and both singular at the origin. On $\Sigma_{11}$ there is nothing to be tangent to: the stratum is disjoint from both cones.

**The stratum where the answers agree.** Every element of the stratum is invertible with distinct eigenvalues: both questions — is it invertible, and are its eigenvalues separated — receive the positive answer. This is the fourth corner of the $2\times2$ table and the reason the independence of the two problems is not vacuous: the doubly regular case exists, and it exists on a dense open set.

**Independence, restated.** $\Sigma_{01}$ and $\Sigma_{10}$ show that neither cone contains the other. $\Sigma_{11}$ shows that the two conditions are simultaneously satisfiable, and $\Sigma_{00}$ shows that they are simultaneously violable. The four strata together are the complete truth table of the pair of predicates $(N\neq0,\ B^2\neq0)$.

## Real Slices

On the quaternion slice $\mathbb{B}_H$, where all four coordinates $Q_t,Q_x,Q_y,Q_z$ are real, both invariants are sums of squares, $N=Q_t^2+B^2$ and $B^2=Q_x^2+Q_y^2+Q_z^2$, so both conditions are statements of non-vanishing:

$$
\boxed{\ \Sigma_{11}\cap\mathbb{B}_H=\{\tilde Q\neq0,\ \vec Q\neq0\}\ }
$$

The first condition excludes the origin alone; the second excludes the time axis $\mathbb{R}e_t$. The stratum is therefore the complement, in the four-dimensional real space, of a point and a line: it is $\mathbb{R}^4$ with the origin and the whole rest frame removed, and it is connected and open, as it must be.

**The distinguished real slice.** In the real slice of the algebra the scalar part is the frequency and the vector part the momentum, and the slice is $\mathbb{B}_\Psi$. The excluded line $\mathbb{R}e_t$ is the rest frame — non-zero frequency, zero momentum, the scalar line of the scaled unipotent stratum $\Sigma_{10}$ — and the excluded cone $Q_t^2=|\vec q'|^2$ is the lightlike case. What remains is the set of **massive states in motion**: a non-zero momentum, and a frequency not on the light cone. This is the regime of *The Region of Mass in Motion*, and it is exactly the set on which the spectral decomposition and the polar word are both available. On the quaternion slice the same reading is carried by the complement of a point and a line, the cone having collapsed to its apex.

**The indefinite slices.** On $\mathbb{B}_\Psi$, with $Q_t\in\mathbb{R}$ and $\vec Q=i\vec q'$, $\vec q'\in\mathbb{R}^3$, the invariants are $N=Q_t^2-|\vec q'|^2$ and $B^2=-|\vec q'|^2$, so the conditions are $|\vec q'|\neq0$ and $Q_t^2\neq|\vec q'|^2$: the stratum is the complement of the time axis and of the light cone, with both the timelike and the spacelike regions included. On $\mathbb{B}_\Phi$, with $Q_t=i\omega$ and $\vec Q=\vec q$ real, the two invariants exchange roles and the two excluded sets are the same two sets. On every real slice, therefore, the stratum is open and dense and its complement is the union of a line and a cone; only on $\mathbb{B}_H$ does the norm cone collapse to the single point $0$, while the spectral cone becomes the time axis $\mathbb{R}e_t$, because $N$ and $B^2$ are then sums of squares.

## Comparison with the Other three strata

| stratum | conditions | elements | spectrum | Peirce decomposition | product |
|---|---|---|---|---|---|
| **doubly regular** $\Sigma_{11}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2\neq0$ | $\lambda_+e_++\lambda_-e_-$, $\lambda_\pm$ distinct and non-zero | $\{\lambda_+,\lambda_-\}$, distinct and non-zero | exists, unique | stays in $\mathbb{B}^\times$; lands in $\Sigma_{11}$ or $\Sigma_{10}$ |
| **Non-Regular Radial** $\Sigma_{01}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2\neq0$ | $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$, $\digamma_{\mathrm{scl}}\neq0$, $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent; the scaled idempotents | $\{\digamma_{\mathrm{scl}},0\}$, $\digamma_{\mathrm{scl}}\neq0$ | exists, unique; one term vanishes | stays on $\mathcal N$; lands in $\Sigma_{01}$, $0$ or $\Sigma_{00}\setminus\{0\}$ |
| **Regular Non-Radial** $\Sigma_{10}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2=0$ | $Q_tu$, $u$ unipotent; the scaled unipotents | $\{Q_t\}$, repeated, $Q_t\neq0$ | fails on $\Sigma_{10}^{\mathrm{J}}$, one-term and non-unique on $\Sigma_{10}^{\mathrm{s}}$ | stays in $\mathbb{B}^\times$; lands in $\Sigma_{11}$ or $\Sigma_{10}$ |
| **doubly degenerate** $\Sigma_{00}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2=0$ | non-zero nilpotents of index two, plus the origin | $\{0\}$ | fails off the origin | lands in $0$ or $\Sigma_{01}$ |

The four strata are exhaustive and disjoint. $\Sigma_{11}$ is the unique stratum in which both predicates hold, $\Sigma_{00}$ the unique stratum in which both fail, and the two mixed strata are the remaining two rows of the truth table.

**Position among the four strata.** Stratum $11$ is the **distinct stratum**: two distinct non-zero eigenvalues, a unique two-term spectral decomposition, and no point of either cone. The finer split inside the other strata is by the minimal polynomial, not by the two predicates; it is recorded in *Relations between the N Norm and the Regular and Radial Strata*, §*The Chain of Invariants*. On this stratum the two classifications coincide, because the stratum is homogeneous: every element has two distinct non-zero eigenvalues and a unique Peirce decomposition relative to $\tilde Q$.

## Consequences

**Eigenbasis.** It exists. The genuine two-term spectral decomposition is

$$
\tilde Q=\lambda_+e_++\lambda_-e_-,\qquad
e_\pm=\frac{\tilde Q-\lambda_\mp e_t}{\lambda_\pm-\lambda_\mp}.
$$

It is unique. The Peirce eigenbasis $(e_+,\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},e_-)$ is unique with the normalisation fixed. Both eigenvalues are non-zero and distinct, and both idempotents are non-trivial. This is the only stratum in which all of these hold at once.

**The flow.** The element supplies the pure root $\vec U=\vec Q/B$ of $-1$, and $e^{\theta\tilde Q}=e^{\theta Q_t}W(-\theta,B/2\pi)$, with $W$ the Fourier kernel of *Biquaternion Continuous Harmonic Analysis*, §*The Fourier Kernel*. The Hermitian norm of the flow, $\langle\tilde X\rangle_*=\operatorname{Sc}(\tilde X\tilde X^*)$, is

$$
\langle e^{\theta\tilde Q}\rangle_*
=\lvert e^{\theta Q_t}\rvert^2
\left(\lvert\cos(B\theta)\rvert^2+\lvert\sin(B\theta)\rvert^2\,\lVert\vec U\rVert^2\right),
\qquad
\lVert\vec U\rVert^2\ge1,
$$

with equality exactly when $\vec U$ is real, that is, when the element is normal: $\tilde Q\tilde Q^*=\tilde Q^*\tilde Q$, with $\tilde X^*=\overline{\tilde X^\natural}$ (*The Biquaternion Eigenvalue Decomposition*, §*The Hermitian Case*). The eigenbasis is orthogonal for the Hermitian form exactly in that case. The flow is $*$-unitary for the Hermitian form exactly when $Q_t\in i\mathbb{R}$ and $\vec Q\in\mathbb{R}^3$, and self-adjoint for the Hermitian form exactly when $Q_t\in\mathbb{R}$ and $\vec Q\in i\mathbb{R}^3$; these are the material and Hermitian sub-strata, and normality implies neither. The generic element of $\Sigma_{11}$ has complex eigenvalues and a growing norm.

**Polar decomposition.** It exists and is finite: the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}=\sqrt{\lambda_+\lambda_-}\neq0$, so the modulus–unit polar decomposition of *The Complete Polar Decomposition of a Regular Biquaternion* applies. The stratum is the only one in which the polar word and the spectral decomposition are simultaneously available: in $\Sigma_{01}$ the polar word fails while the spectral decomposition survives, and in $\Sigma_{10}$ the spectral decomposition fails while the polar word survives.

**One-sided operators.** $L_{\tilde Q}$ and $R_{\tilde Q}$ are bijections of complex rank $4$ with zero kernel, and both annihilators vanish. Together with the eigenbasis, this is the full non-degenerate package.

**The generic case.** Every statement proved for a generic element of $\mathbb{B}$ — invertible, semisimple, with distinct eigenvalues, unique eigenprojectors and a finite polar word — holds on $\Sigma_{11}$ and fails somewhere on its complement. The stratum has full measure, and its complement is the arrangement of the two cones.

## The Generators, the Eigenvalues, and the Element

**The root and the two idempotents.**

$$
\boxed{\ \vec{Ζ}=-\frac{i}{B}\vec Q=-\frac{iQ_x}{B}\vec e_x-\frac{iQ_y}{B}\vec e_y-\frac{iQ_z}{B}\vec e_z,\qquad \vec{Ζ}^2=e_t\ }
$$

$$
\boxed{\ \tilde\Pi_{\mathrm{id},+}=\frac12\left(e_t-\frac{i}{B}\vec Q\right)=\frac12 e_t-\frac{iQ_x}{2B}\vec e_x-\frac{iQ_y}{2B}\vec e_y-\frac{iQ_z}{2B}\vec e_z\ }
$$

$$
\boxed{\ \tilde\Pi_{\mathrm{id},-}=\frac12\left(e_t+\frac{i}{B}\vec Q\right)=\frac12 e_t+\frac{iQ_x}{2B}\vec e_x+\frac{iQ_y}{2B}\vec e_y+\frac{iQ_z}{2B}\vec e_z\ }
$$

**The two nilpotents.** Put $\vec w=\vec e_x+\vec e_y+\vec e_z$ and $\Sigma=Q_x+Q_y+Q_z$. Away from the exceptional cone $\Sigma^2=3B^2$, they are

$$
\boxed{\ \vec\Pi_{\mathrm{nil},+}=\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q+\dfrac{i}{2}\,[\vec Q,\vec w]}{2\sqrt{\Sigma^2-3B^2}}\ }
$$

$$
\boxed{\ \vec\Pi_{\mathrm{nil},-}=\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q-\dfrac{i}{2}\,[\vec Q,\vec w]}{2\sqrt{\Sigma^2-3B^2}}\ }
$$

with the normalisation $\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-}$ and $\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+}$ for one fixed square root; on the exceptional cone the axis charts replace the symmetric formula.

**The two eigenvalues.**

$$
\boxed{\ \lambda_+=Q_t+iB\ }
$$

$$
\boxed{\ \lambda_-=Q_t-iB\ }
$$

with $\lambda_++\lambda_-=2Q_t$ and $\lambda_+\lambda_-=\langle\tilde Q\rangle_{\natural}$.

**The element.** In the eigenbasis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$,

$$
\boxed{\ \tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},+}+0\cdot\vec\Pi_{\mathrm{nil},-}+0\cdot\vec\Pi_{\mathrm{nil},+}+\lambda_-\tilde\Pi_{\mathrm{id},-}\ }
$$

$$
\boxed{\ \tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},+}+\lambda_-\tilde\Pi_{\mathrm{id},-}
=\frac{\lambda_++\lambda_-}{2}e_t+\frac{\lambda_+-\lambda_-}{2}\vec{Ζ}
=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\ }
$$

with $\vec{Ζ}=-i\vec Q/B$. The eigenvalues weight the operator, not the element: in this basis $L_{\tilde Q}$ has the diagonal values $\lambda_+,\lambda_+,\lambda_-,\lambda_-$, and $R_{\tilde Q}$ the values $\lambda_+,\lambda_-,\lambda_+,\lambda_-$. The sum weighted by them, $\lambda_+\tilde\Pi_{\mathrm{id},+}+\lambda_+\vec\Pi_{\mathrm{nil},-}+\lambda_-\vec\Pi_{\mathrm{nil},+}+\lambda_-\tilde\Pi_{\mathrm{id},-}$, is not $\tilde Q$.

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

In both spaces the vector square is, up to sign, a sum of three real squares, so $B^2\neq0$ is exactly the non-vanishing of the vector part. Multiplication by $i$ exchanges the two subspaces and negates both invariants, $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$, so it preserves every stratum and carries $\Sigma_{11}\cap\mathbb{B}_{\Psi}$ onto $\Sigma_{11}\cap\mathbb{B}_{\Phi}$; the inverse move is multiplication by $-i$.

### The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the conditions $B^2\neq0$ and $N\neq0$ read

$$
|\vec q'|\neq0,\qquad q_t^2\neq|\vec q'|^2.
$$

Hence

$$
\Sigma_{11}\cap\mathbb{B}_{\Psi}
=\{\tilde Q=q_te_t+i\vec q':\ \vec q'\neq0,\ q_t^2\neq|\vec q'|^2\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=q_te_t+iq\vec u,\qquad q_t\in\mathbb{R},\quad q>0,\quad \vec u\in S^2,\quad q_t\neq\pm q.\ }
$$

The parameters are one real number $q_t$, one positive real number $q$ and two real coordinates on the sphere $S^2$, so the intersection has real dimension $4$. The excluded sets are the time axis $q=0$ and the light cone $q_t^2=q^2$, so $\Sigma_{11}\cap\mathbb{B}_{\Psi}$ is the complement of a line and a cone in $\mathbb{R}^4$.

The characteristic polynomial is

$$
X^2-2q_tX+(q_t^2-q^2)=(X-q_t-q)(X-q_t+q),
$$

with the two real, distinct, non-zero eigenvalues $\lambda_\pm=q_t\pm q$. The element is Hermitian, and the spectral idempotents

$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u)
$$

are again Hermitian and orthogonal; explicitly

$$
\tilde Q=(q_t+q)\,\tfrac12(e_t+i\vec u)+(q_t-q)\,\tfrac12(e_t-i\vec u).
$$

Thus the Hermitian slice is the normal slice: it consists of the elements with real spectrum and an orthogonal eigenbasis for the Hermitian form.

### The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the conditions $B^2\neq0$ and $N\neq0$ read

$$
|\vec q|\neq0,\qquad q'_t{}^2\neq|\vec q|^2.
$$

Hence

$$
\Sigma_{11}\cap\mathbb{B}_{\Phi}
=\{\tilde Q=iq'_te_t+\vec q:\ \vec q\neq0,\ q'_t{}^2\neq|\vec q|^2\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=iq'_te_t+r\vec u,\qquad q'_t\in\mathbb{R},\quad r>0,\quad \vec u\in S^2,\quad q'_t\neq\pm r.\ }
$$

Again there are four real parameters. The characteristic polynomial is

$$
X^2-2iq'_tX+(r^2-q'_t{}^2)=\bigl(X-i(q'_t+r)\bigr)\bigl(X-i(q'_t-r)\bigr),
$$

with the two purely imaginary, distinct, non-zero eigenvalues $i(q'_t\pm r)$. The spectral idempotents are Hermitian,

$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\mp i\vec u),\qquad
\tilde Q=i(q'_t+r)\,\tfrac12(e_t-i\vec u)+i(q'_t-r)\,\tfrac12(e_t+i\vec u).
$$

## The Centre Subspace and the Vector Subspace

The two subspaces are the eigenspaces of the quaternion conjugation ${}^{\natural}$ for $+1$ and $-1$:

$$
\mathbb{B}_{C}=\{\tilde Q:\tilde Q^{\natural}=\tilde Q\}=\mathbb{C}e_t,\qquad
\mathbb{B}_{V}=\{\tilde Q:\tilde Q^{\natural}=-\tilde Q\}=\{\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\}.
$$

They are complementary, of real dimensions $2$ and $6$. On the centre $B^2=0$ and $N=Q_t^2$; on the vector subspace $Q_t=0$ and $N=B^2$.

### The Centre Subspace

On $\mathbb{B}_{C}$ the element is $\tilde Q=Q_te_t$ with $Q_t\in\mathbb{C}$, so $B^2=0$. The condition $B^2\neq0$ therefore fails everywhere, and

$$
\Sigma_{11}\cap\mathbb{B}_{C}=\varnothing.
$$

The centre meets only the two strata of the non-radial cone: $\Sigma_{10}\cap\mathbb{B}_{C}=\mathbb{C}^{\times}e_t$, the scalar line of the scaled unipotents, and $\Sigma_{00}\cap\mathbb{B}_{C}=\{0\}$. Its matrices are the scalar matrices $Q_t\mathrm I_4$ and $Q_t\mathrm I_2$.

### The Vector Subspace

On $\mathbb{B}_{V}$ the element is $\tilde Q=\vec Q$ with $\vec Q\in\mathbb{C}^3$, $Q_t=0$, so $N=B^2$. The two conditions reduce to the single condition $B^2=\vec Q\cdot\vec Q\neq0$, and

$$
\Sigma_{11}\cap\mathbb{B}_{V}=\{\vec Q\in\mathbb{C}^3:\ \vec Q\cdot\vec Q\neq0\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=B\,\vec U,\qquad B\in\mathbb{C}^{\times},\quad \vec U\in\mathbb{C}^3,\quad \vec U\cdot\vec U=1,\ }
$$

with the twofold redundancy $(B,\vec U)\sim(-B,-\vec U)$ removed by fixing one branch of the square root of $B^2$. Equivalently, writing $\vec Q=\vec\alpha+i\vec\beta$ with $\vec\alpha,\vec\beta\in\mathbb{R}^3$,

$$
B^2=\bigl(|\vec\alpha|^2-|\vec\beta|^2\bigr)+2i\,\vec\alpha\cdot\vec\beta\neq0,
$$

so the excluded set is the complex cone $\{|\vec\alpha|=|\vec\beta|,\ \vec\alpha\perp\vec\beta\}$ of real dimension $4$. The intersection has complex dimension $3$ and real dimension $6$: the vector subspace of real dimension $6$ minus the isotropic cone of real dimension $4$.

The characteristic polynomial is $X^2+B^2$, with the two distinct non-zero eigenvalues $\lambda_\pm=\pm iB$. The spectral idempotents are

$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\mp i\vec U),
$$

and $\tilde Q=B\vec U=\lambda_+\tilde\Pi_{\mathrm{id},+}+\lambda_-\tilde\Pi_{\mathrm{id},-}$.

## The Quaternion Subspace and the Anti-Quaternion Subspace

The two subspaces are the fixed and anti-fixed spaces of the coefficient conjugation $\bar{\cdot}$:

$$
\mathbb{B}_{H}=\{\tilde Q:\bar{\tilde Q}=\tilde Q\},\qquad
\mathbb{B}_{iH}=\{\tilde Q:\bar{\tilde Q}=-\tilde Q\}=i\mathbb{B}_{H}.
$$

Each has real dimension four. On $\mathbb{B}_{H}$ the coordinates $q_t,q_x,q_y,q_z$ are real, so $B^2=|\vec q|^2$ and $N=q_t^2+|\vec q|^2$; on $\mathbb{B}_{iH}$ the element is $i(r_te_t+\vec r)$ with real coordinates, so $B^2=-|\vec r|^2$ and $N=-(r_t^2+|\vec r|^2)$. In both spaces the two invariants are sums of squares, with a sign, so $B^2\neq0$ is the non-vanishing of the vector part and $N\neq0$ follows from it. Multiplication by $i$ exchanges the two subspaces and preserves every stratum.

### The Quaternion Subspace

In $\mathbb{B}_{H}$ the conditions $B^2\neq0$, $N\neq0$ read $|\vec q|^2\neq0$ and $q_t^2+|\vec q|^2\neq0$; the second is automatic from the first. Hence

$$
\Sigma_{11}\cap\mathbb{B}_{H}=\{\tilde Q=q_te_t+\vec q:\ q_t\in\mathbb{R},\ \vec q\in\mathbb{R}^3\setminus\{0\}\}=\mathbb{B}_{H}\setminus\mathbb{R}e_t.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=q_te_t+r\vec u,\qquad q_t\in\mathbb{R},\quad r>0,\quad \vec u\in S^2,\ }
$$

of real dimension $4$. The complement in $\mathbb{B}_{H}$ is the time axis $\mathbb{R}e_t$, which is $\Sigma_{10}\cap\mathbb{B}_{H}$: the rest frame. The characteristic polynomial is $X^2-2q_tX+(q_t^2+r^2)$, with the complex conjugate eigenvalues $q_t\pm ir$, distinct and non-zero.

### The Anti-Quaternion Subspace

In $\mathbb{B}_{iH}$ the conditions read $|\vec r|^2\neq0$ and $r_t^2+|\vec r|^2\neq0$, the second again automatic. Hence

$$
\Sigma_{11}\cap\mathbb{B}_{iH}=\{i(r_te_t+\vec r):\ r_t\in\mathbb{R},\ \vec r\in\mathbb{R}^3\setminus\{0\}\}=i\mathbb{B}_{H}\setminus i\mathbb{R}e_t.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=i(r_te_t+r\vec u),\qquad r_t\in\mathbb{R},\quad r>0,\quad \vec u\in S^2,\ }
$$

of real dimension $4$. The characteristic polynomial is $X^2-2ir_tX-(r_t^2+r^2)$, with the eigenvalues $ir_t\pm r$, distinct and non-zero. The complement in $i\mathbb{B}_{H}$ is $i\mathbb{R}e_t=\Sigma_{10}\cap\mathbb{B}_{iH}$.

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

For $\tilde Q\in\Sigma_{11}$ one has $N=Q_t^2+B^2\neq0$ and $B^2\neq0$. The characteristic polynomial is

$$
(X-\lambda_+)^2(X-\lambda_-)^2,\qquad \lambda_\pm=Q_t\pm iB,
$$

the trace is $4Q_t$, the determinant is $N^2=\lambda_+^2\lambda_-^2\neq0$, and the matrix has rank four. It is semisimple, with minimal polynomial $(X-\lambda_+)(X-\lambda_-)$, and it decomposes as

$$
L_{\mathrm{axf}}(\tilde Q)=\lambda_+L_{\mathrm{axf}}(\tilde\Pi_{\mathrm{id},+})+\lambda_-L_{\mathrm{axf}}(\tilde\Pi_{\mathrm{id},-}).
$$

The two spectral projectors $L_{\mathrm{axf}}(\tilde\Pi_{\mathrm{id},\pm})$ each have trace $2$, rank $2$, determinant $0$ and characteristic polynomial $X^2(X-1)^2$.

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

On $\Sigma_{11}$ the characteristic polynomial is

$$
X^2-2Q_tX+N=(X-\lambda_+)(X-\lambda_-),
$$

with the two distinct non-zero roots $\lambda_\pm=Q_t\pm iB$. The matrix is invertible, of rank two, semisimple, with minimal polynomial $(X-\lambda_+)(X-\lambda_-)$; it is diagonalisable, and its spectral projectors are

$$
P_\pm=\frac{A-\lambda_\mp\mathrm I_2}{\lambda_\pm-\lambda_\mp}=\mathsf M_2(\tilde\Pi_{\mathrm{id},\pm}),\qquad A=\lambda_+P_++\lambda_-P_-.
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

For $\tilde Q\in\Sigma_{11}$ its characteristic polynomial is $(X-\lambda_+)^2(X-\lambda_-)^2$, its determinant is $N^2\neq0$, its rank is four, and

$$
L(\tilde Q)=\lambda_+(\mathrm I_2\otimes P_+)+\lambda_-(\mathrm I_2\otimes P_-).
$$

The right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ has the same properties, with the eigenvalues $\lambda_\pm$ each of multiplicity two.

### The Matrix Forms in the Subspaces

Substituting the coordinates of the six subspaces into the displays above, with $\vec q'=(q'_x,q'_y,q'_z)$ and $\vec q=(q_x,q_y,q_z)$ real, gives the following forms. In every row $L(\tilde Q)=\mathrm I_2\otimes A$ and $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$; $R_{\mathrm{axf}}$ is obtained from $L_{\mathrm{axf}}$ by the transpose-and-signs identity of *$M_4(\mathbb{C})$ Axis-Free Representation*.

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

On $\Sigma_{11}$ one has $\vec q'\neq0$ and $q_t\neq\pm|\vec q'|$; the matrix $A$ is Hermitian with the real eigenvalues $q_t\pm|\vec q'|$.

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

On $\Sigma_{11}$ one has $\vec q\neq0$ and $q'_t\neq\pm|\vec q|$; the matrix $A$ is anti-Hermitian with the purely imaginary eigenvalues $i(q'_t\pm|\vec q|)$.

**Centre.** With $Q_t\in\mathbb{C}$ and $\vec Q=0$,

$$
L_{\mathrm{axf}}(\tilde Q)=Q_t\mathrm I_4,\qquad A=Q_t\mathrm I_2.
$$

The centre meets no point of $\Sigma_{11}$.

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

On $\Sigma_{11}$ one has $B^2\neq0$; both matrices are trace-free, with the eigenvalues $\pm iB$, and $\det L_{\mathrm{axf}}=B^4$, $\det A=B^2$.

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

On $\Sigma_{11}$ one has $\vec q\neq0$, and $A$ splits as $q_t\mathrm I_2$ plus an anti-Hermitian traceless matrix.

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

On $\Sigma_{11}$ one has $\vec r\neq0$, and $A$ splits as $ir_t\mathrm I_2$ plus a Hermitian traceless matrix.

## Summary

| question | answer |
|---|---|
| definition | $\Sigma_{11}=\{N\neq0,\ B^2\neq0\}$ |
| descriptions | $\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$; an invertible element with distinct eigenvalues; $\lambda_+e_++\lambda_-e_-$ with $\lambda_\pm$ distinct and non-zero; invertible with a non-trivial Peirce decomposition relative to $\tilde Q$ |
| normal form | $\tilde Q=Q_te_t+B\vec U$, $\vec U^2=-e_t$, $B^2\neq0$; equivalently $\lambda_+\tilde\Pi_{\mathrm{id},+}+\lambda_-\tilde\Pi_{\mathrm{id},-}$ |
| scale | **none**: no potency, no non-zero multiple nilpotent, idempotent or unipotent — the name |
| Peirce coordinates | $Q_{\mathrm{id},+}=Q_t-iq_{\mathrm r}$, $Q_{\mathrm{nil},+}=q_{\mathrm r2}-iq_{\mathrm r3}$, $Q_{\mathrm{nil},-}=-q_{\mathrm r2}-iq_{\mathrm r3}$, $Q_{\mathrm{id},-}=Q_t+iq_{\mathrm r}$; the conditions are $N\neq0$ and $B^2\neq0$ |
| subspaces | $\mathbb{B}_{\Psi}$: $q_te_t+iq\vec u$ with $q_t\neq\pm q$; $\mathbb{B}_{\Phi}$: $iq'_te_t+r\vec u$ with $q'_t\neq\pm r$; $\mathbb{B}_{C}$: empty; $\mathbb{B}_{V}$: $B\vec U$ with $B^2\neq0$; $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$: all elements with non-zero vector part |
| matrix models | $L_{\mathrm{axf}}$ and $L=\mathrm I_2\otimes A$ have eigenvalues $\lambda_\pm$ each twice, determinant $N^2$, rank $4$; $A$ has eigenvalues $\lambda_\pm$, determinant $N$, rank $2$; all are semisimple |
| geometry | open dense, of full measure; complex dimension $4$ and real dimension $8$; connected; complement the hypersurface $NB^2=0$ |
| elements | regular semisimple units; minimal polynomial $X^2-2Q_tX+N$, squarefree; centraliser $\mathbb{C}\oplus\mathbb{C}$ |
| Peirce decomposition | exists, unique, both coefficients non-zero |
| eigenbasis | normalised Peirce basis; unique with the normalisation fixed |
| annihilators | both zero; left and right multiplication bijective |
| inversion | closed: $\tilde Q^{-1}\in\Sigma_{11}$ |
| multiplication | $\Sigma_{11}\cdot\Sigma_{11}\subseteq\Sigma_{10}\cup\Sigma_{11}$, with both outcomes; not product-closed |
| squares | in $\Sigma_{11}$ when $Q_t\neq0$, on the scalar line when $Q_t=0$ |
| relation to the cones | off both cones; the cones are tangent along $\Sigma_{00}\setminus\{0\}$ |
| place in the arrangement | the distinct stratum: the one stratum where both answers are positive |

The stratum is the generic stratum. It is the set of invertibles with distinct non-zero eigenvalues, the complement of the union of the two cones, and the only stratum of the arrangement in which both questions — is the element invertible, and can its eigenvalues be told apart — receive the positive answer. It is what the algebra looks like when nothing degenerates. Its complement is the arrangement, and the three other strata are the three ways the doubly regular case can fail: by losing invertibility, by losing spectral separation, or by losing both.

**In one line.**

$$
\boxed{\ \Sigma_{11}=\{N\neq0,\ B^2\neq0\}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S)=\{Q_te_t+B\vec U:\ \vec U^2=-e_t,\ B^2\neq0\}\ }
$$

$$
\boxed{\ \tilde Q=\lambda_+\tfrac12\bigl(e_t+\vec{Ζ}\bigr)+\lambda_-\,\tfrac12\bigl(e_t-\vec{Ζ}\bigr),\qquad \lambda_\pm\in\mathbb{C}^\times,\ \lambda_+\neq\lambda_-,\ \vec{Ζ}^2=e_t,\ \vec{Ζ}\neq\pm e_t\ }
$$

An apotent element is invertible and Radial, semisimple with two distinct non-zero eigenvalues $\lambda_\pm=Q_t\pm iB$ and the unique spectral decomposition $\lambda_+\tilde\Pi_{\mathrm{id},+}+\lambda_-\tilde\Pi_{\mathrm{id},-}$, with $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm\vec{Ζ})$. No non-zero multiple is nilpotent, idempotent or unipotent, because scaling moves the pair of eigenvalues without ever making them equal or making either vanish: **the name is the name of a failure**. Parametrically the stratum is $\mathbb{C}^2$ of ordered eigenvalue pairs off the diagonal and the axes, times the non-trivial root quadric $\vec{Ζ}\cdot\vec{Ζ}=-1$ of complex dimension $2$, modulo the swap $(\lambda_+,\lambda_-,\vec{Ζ})\sim(\lambda_-,\lambda_+,-\vec{Ζ})$: complex dimension $4$, real dimension $8$, open, dense and connected in $\mathbb{B}$, and on the quaternion slice exactly the non-zero elements with non-zero vector part — the massive states in motion.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Sigma_{ij}$ | the stratum with $i=1$ iff $\langle\tilde Q\rangle_{\natural}\neq0$, $j=1$ iff $B^2\neq0$ |
| $\Sigma_{11}$ | the Regular Radial Stratum, this article |
| $\Sigma_{01}$ | the Non-Regular Radial Stratum, the scaled idempotent stratum |
| $\Sigma_{10}$ | the Regular Non-Radial Stratum, the scaled unipotent stratum |
| $\Sigma_{00}$ | the Non-Regular Non-Radial Stratum, the nilpotent stratum |
| $\mathcal N=\{N=0\}$ | the null cone of the quaternionic norm |
| $\mathcal S=\{B^2=0\}$ | the non-radial cone |
| $\mathbb{B}^\times=\{N\neq0\}$ | the group of invertibles |
| $\lambda_\pm=Q_t\pm\beta$, $\beta=iB$ | the two eigenvalues |
| $e_\pm=\tilde\Pi_{\mathrm{id},\pm}$ | the spectral idempotents, unique; the same pair in both notations |
| $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{N}$ | the modulus |
| $L_{\tilde Q}$, $R_{\tilde Q}$ | left and right multiplication, both bijective on the stratum |
| $\vec U=\vec Q/B$, $\vec U^2=-e_t$ | the pure unit of the element; $\mathbb{C}[\vec U]\cong\mathbb{C}$ with $\vec U\leftrightarrow i$ |
| $\vec{Ζ}=-i\vec U$ | the root of $+1$: $\vec{Ζ}^2=e_t$, $\vec{Ζ}\neq\pm e_t$; $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm\vec{Ζ})$ |
| $\vec\zeta,\vec\zeta'$ | the real and imaginary parts of the root, $\vec{Ζ}=\vec\zeta+i\vec\zeta'$, with $\lvert\vec\zeta'\rvert^2=\lvert\vec\zeta\rvert^2+1$, $\vec\zeta\perp\vec\zeta'$ |
| $q_{\mathrm r}$; $q_{\mathrm r2},q_{\mathrm r3}$ | the component of $\vec Q$ on a declared real unit axis and on an orthonormal pair perpendicular to it |
| $Q_{\mathrm{id},\pm},Q_{\mathrm{nil},\pm}$ | the four Peirce coordinates: $Q_{\mathrm{id},+}=Q_t-iq_{\mathrm r}$, $Q_{\mathrm{nil},+}=q_{\mathrm r2}-iq_{\mathrm r3}$, $Q_{\mathrm{nil},-}=-q_{\mathrm r2}-iq_{\mathrm r3}$, $Q_{\mathrm{id},-}=Q_t+iq_{\mathrm r}$ |
| $\mathbb{B}_H$, $\mathbb{B}_{iH}$; $\mathbb{B}_\Psi$, $\mathbb{B}_\Phi$; $\mathbb{B}_C$, $\mathbb{B}_V$ | the quaternion and anti-quaternion subspaces; the Hermitian and anti-Hermitian subspaces; the centre and vector subspaces |

## Further Reading

- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the construction in full generality, the normalisation, the expansion of an arbitrary biquaternion and the spinor reading.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for $\Sigma_{00}$, the nilpotents and the origin.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for $\Sigma_{01}$, the scaled idempotents.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for $\Sigma_{10}$, the unipotents and the scalar line.
- [Regularity and Non-Regularity in the Biquaternion Algebra](regularity-and-non-regularity-in-the-biquaternion-algebra.html), for the null cone, its strata and the group of invertibles.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the discriminant, the spectral criterion and the non-radial cone.
- [Relations between the N Norm and the Regular and Radial Strata](relations-between-the-n-norm-and-the-regular-and-radial-strata.html), for the four strata and the comparison of the two cones.
- [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html), for the two zero-divisor classes of the arrangement, their status table and the spectral split between them.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce corners and the minimal ideals.
- [The Complete Polar Decomposition of a Regular Biquaternion](the-complete-polar-decomposition-of-a-regular-biquaternion.html), for the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt N$ and the unit factor.
- [Relations between the Biquaternion Exponential and the Fourier Kernel](relations-between-the-biquaternion-exponential-and-the-fourier-kernel.html), for the exponential as a Fourier kernel, the root supplied by the element and the Hermitian norm of the flow.
- [Potency, the N Norm and the Regular and Radial Strata](potency-the-n-norm-and-the-regular-and-radial-strata.html), for the four-way classification and the disjointness of the four names.
