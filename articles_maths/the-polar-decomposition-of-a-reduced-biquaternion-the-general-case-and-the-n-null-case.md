# __The Polar Decomposition of a Reduced Biquaternion: the General Case and the N-Null Case__

## Introduction

For an invertible reduced biquaternion $\breve Q$ the modulus–unit polar decomposition writes $\breve Q=\breve M_{\mathrm{mod}}\,u$ with $\breve M_{\mathrm{mod}}$ the modulus and $u$ a unit (*Modulus–Unit Polar Decomposition of Reduced Biquaternions*). A general element of the reduced biquaternion algebra is invertible or lies on the $N$-null set $\{N(\breve Q)=0\}$, the union of the two idempotent lines. This article gives the **general two-factor polar decomposition**
$$
\breve Q=\breve Q_H\,\breve Q_0,
\qquad \breve Q_H=(\breve Q\bar{\breve Q})^{1/2}\ \text{(positive semidefinite)},\quad \breve Q_0\ \text{a partial isometry},
$$
for **every** element of $A=\mathbb B_{\mathrm{red}}$, including the $N$-null case, and its **Moore–Penrose inverse**. The algebra is $A=\mathbb C\oplus\mathbb C$ in the idempotent coordinates $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$, with the bar acting as the complex conjugation in each coordinate.

**The results.**
1. **The bar and the module.** With the bar $\bar{\breve Q}=\overline{Q_+}\Pi_{\mathrm{id},++}+\overline{Q_-}\Pi_{\mathrm{id},--}$: $\breve Q\bar{\breve Q}=|Q_+|^{2}\Pi_{\mathrm{id},++}+|Q_-|^{2}\Pi_{\mathrm{id},--}$; $\breve Q\bar{\breve Q}$ is positive semidefinite, $=0$ iff $\breve Q=0$, and $Q\bar{\breve Q}=\bar{\breve Q}\breve Q$ (the algebra is commutative).
2. **The modulus.** $\breve Q_H=(\breve Q\bar{\breve Q})^{1/2}=|Q_+|\Pi_{\mathrm{id},++}+|Q_-|\Pi_{\mathrm{id},--}$ is Hermitian and positive semidefinite (the principal semidefinite square root).
3. **The two-sided identity.** $\breve Q_H^{2}=\breve Q\bar{\breve Q}=\bar{\breve Q}\breve Q$, so also $(\bar{\breve Q}\breve Q)^{1/2}=\breve Q_H$: the modulus is the same on both sides (the algebra is commutative).
4. **The general polar decomposition.** There is a partial isometry $\breve Q_0$ with
$$
(\breve Q_0)_\pm=\begin{cases}Q_\pm/|Q_\pm|&\text{if }Q_\pm\neq0,\ 0&\text{if } Q_\pm=0,\end{cases}
$$
i.e. $\breve Q_0=\epsilon_+\Pi_{\mathrm{id},++}+\epsilon_-\Pi_{\mathrm{id},--}$ with $|\epsilon_\pm|=1$ on the support and $0$ off it; then $\breve Q=\breve Q_H\breve Q_0$ and $\bar{\breve Q_0}\breve Q_0=\breve Q_0\bar{\breve Q_0}=\mathbf 1_{\mathrm{sup}}$, where $\mathbf 1_{\mathrm{sup}}=\sum_{\pm:\,Q_\pm\neq0}\Pi_{\mathrm{id},\pm\pm}$ is the support projector (rank $2$, $1$ or $0$).
5. **The kernel condition.** $\operatorname{ker}\breve Q_0=\operatorname{ker}\breve Q$ and $\operatorname{im}\breve Q_0=\operatorname{im}\bar{\breve Q}$; the decomposition is **unique** among the pairs $(\breve Q_H,\breve Q_0)$ with $\breve Q_H\ge0$ Hermitian and $\breve Q_0$ a partial isometry with $\operatorname{ker}\breve Q_0=\operatorname{ker}\breve Q$.
6. **The four rank strata.** $\breve Q$ is invertible ($Q_\pm\neq0$ both): $\mathbf 1_{\mathrm{sup}}=1$, $\breve Q_0$ a unit — the invertible case; $Q_+=0$, $Q_-\neq0$: the **$N$-null sector of $\mathbb C\Pi_{\mathrm{id},--}$**, $\breve Q_H=|Q_-|\Pi_{\mathrm{id},--}$, $\breve Q_0=\epsilon_-\Pi_{\mathrm{id},--}$; $Q_-=0$, $Q_+\neq0$: the **$N$-null sector of $\mathbb C\Pi_{\mathrm{id},++}$**; $\breve Q=0$: $\breve Q_H=\breve Q_0=0$. The rank of the multiplication operator by $\breve Q$ is $2,1,1,0$.
7. **The $N$-null case.** On the punctured idempotent line $\mathbb C\Pi_{\mathrm{id},--}\setminus\{0\}$: $\breve Q=Q_-\Pi_{\mathrm{id},--}$, $\breve Q_H=|Q_-|\Pi_{\mathrm{id},--}$ (modulus), $\breve Q_0=e^{i\theta}\Pi_{\mathrm{id},--}$ (phase), $\Pi_{\mathrm{id},--}$ (the projector); the polar data of $\breve Q$ is the ordinary complex polar data of the single number $Q_-\in\mathbb C^{*}$ times the projector.
8. **The sectors.** The two $N$-null sectors $S_+=\{Q_-=0,\ Q_+\neq0\}$ and $S_-=\{Q_+=0,\ Q_-\neq0\}$ are the punctured idempotent lines; each has real dimension $2$; each carries a complex coordinate (the surviving $Q_\pm$) and the polar decomposition $|Q_\pm|e^{i\theta}\Pi_{\pm\pm}$; the two sectors meet only at $0$.
9. **The Moore–Penrose inverse.** $\breve Q^{+}=\bar{\breve Q_0}(\breve Q_H)^{+}$ in the idempotent coordinates: $(Q^{+})_\pm=1/Q_\pm$ if $Q_\pm\neq0$ and $0$ otherwise; it satisfies the four Moore–Penrose equations $\breve Q\breve Q^{+}\breve Q=\breve Q$, $\breve Q^{+}\breve Q\breve Q^{+}=\breve Q^{+}$, $\overline{\breve Q\breve Q^{+}}=\breve Q\breve Q^{+}$, $\overline{\breve Q^{+}\breve Q}=\breve Q^{+}\breve Q$; on the invertible part $\breve Q^{+}=\breve Q^{-1}$.
10. **The relation to the invertible modulus–unit and exponential decompositions.** When $Q_\pm\neq0$: $\breve Q_H=\breve M_{\mathrm{mod}}$ and $\breve Q_0=u$ is a unit, so the general decomposition specialises to the modulus–unit decomposition, and $\breve Q_0$ is written $\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}})$ by the exponential polar decomposition; on the $N$-null sectors the exponential factor of the surviving coordinate is present while the vanishing coordinate carries no phase.

**The warning.** The partial isometry $\breve Q_0$ is **not** unique without the kernel condition: on the kernel one may compose with any unitary (in the idempotent coordinates, on the corner where $Q_\pm=0$ the value of $\epsilon_\pm$ is arbitrary of modulus $\le1$ for a partial isometry); the uniqueness statement is the one of theorem 5. On the commutative algebra $A$ the two-sided forms $\breve Q=\breve Q_H\breve Q_0=\breve Q_0'\breve Q_H'$ coincide, and the left/right distinction of the matrix case is empty.

**The boundaries.** The invertible case: *Modulus–Unit Polar Decomposition of Reduced Biquaternions*, *Polar Decomposition of Reduced Biquaternions*; the bar and the forms: *The Forms of the Algebra of the Reduced Biquaternions*; the strata: *Radial and Non-Radial Splits in the Reduced Biquaternion Algebra*; the planes: *The Polar Decomposition and the Remarkable Subspaces of the Reduced Biquaternion Algebra*; the zero divisors: *Zero Divisors of the Algebra of the Reduced Biquaternions*.

**Notation.** $A=\mathbb B_{\mathrm{red}}$; $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$; $\bar{\breve Q}=\overline{Q_+}\Pi_{\mathrm{id},++}+\overline{Q_-}\Pi_{\mathrm{id},--}$; $\breve Q_H$ the modulus; $\breve Q_0$ the partial isometry; $\breve Q^{+}$ the Moore–Penrose inverse; $\mathbf 1_{\mathrm{sup}}$ the support projector; $S_\pm$ the two $N$-null sectors.

## The Star and the Modulus

**Theorem (the bar in the idempotent coordinates).** The bar of the algebra acts by $\bar{\breve Q}=\overline{Q_+}\Pi_{\mathrm{id},++}+\overline{Q_-}\Pi_{\mathrm{id},--}$: it fixes $\Pi_{\mathrm{id},\pm\pm}$ and conjugates the two complex coordinates.

*Proof.* The bar fixes $1$ and $i\vec u_{\mathrm r}$ and conjugates the complex coefficients; hence $\bar{\breve Q}=\overline{Q_+}\Pi_{\mathrm{id},++}+\overline{Q_-}\Pi_{\mathrm{id},--}$; the idempotents are fixed since $\overline{i\vec u_{\mathrm r}}=i\vec u_{\mathrm r}$.

**Theorem (the product $Q\bar{\breve Q}$).** $\breve Q\bar{\breve Q}=|Q_+|^{2}\Pi_{\mathrm{id},++}+|Q_-|^{2}\Pi_{\mathrm{id},--}$, of real coordinates; $\breve Q\bar{\breve Q}=0$ iff $\breve Q=0$; it is Hermitian and positive semidefinite ($\ge0$ in the Hermitian plane).

*Proof.* The idempotents are orthogonal, so the product is componentwise; $Q_\pm\overline{Q_\pm}=|Q_\pm|^{2}\ge0$.

**Theorem (the modulus).** $\breve Q_H=(\breve Q\bar{\breve Q})^{1/2}=|Q_+|\Pi_{\mathrm{id},++}+|Q_-|\Pi_{\mathrm{id},--}$ is the unique square root in the fixed plane $\mathbb R\{1,i\vec u_{\mathrm r}\}$ of the bar that is positive semidefinite: writing $\breve Q\bar{\breve Q}=x+i\vec u_{\mathrm r}y$ one has $x=(|Q_+|^{2}+|Q_-|^{2})/2$, $y=(|Q_+|^{2}-|Q_-|^{2})/2$, $x\ge|y|$ (the cone $\{x+i\vec u_{\mathrm r}y:x\ge|y|\}$, the closure of the cone $P$ of *Modulus–Unit Polar Decomposition of Reduced Biquaternions*), with $x=|y|$ exactly when one of the two coordinates vanishes; $\breve Q_H$ is fixed by the bar and $\breve Q_H^{2}=\breve Q\bar{\breve Q}$.

*Proof.* In the idempotent coordinates the square root is componentwise: the equation $r_\pm^{2}=|Q_\pm|^{2}$ has the unique nonnegative solution $r_\pm=|Q_\pm|$; the sum of the two terms is fixed by the bar since $\Pi_{\mathrm{id},\pm\pm}$ are fixed and the coefficients $|Q_\pm|$ are real; $(x,y)$ read from the idempotent coordinates give $x=\tfrac12(|Q_+|^{2}+|Q_-|^{2})\ge\tfrac12||Q_+|^{2}-|Q_-|^{2}|=|y|$.

**Corollary (the two-sided identity).** $\bar{\breve Q}\breve Q=\breve Q\bar{\breve Q}=|Q_+|^{2}\Pi_{\mathrm{id},++}+|Q_-|^{2}\Pi_{\mathrm{id},--}$, hence $(\bar{\breve Q}\breve Q)^{1/2}=\breve Q_H$: the modulus is the same on the left and on the right.

*Proof.* The algebra is commutative and the bar is an anti-involution: $\bar{\breve Q}\breve Q=|Q_+|^{2}\Pi_{++}+|Q_-|^{2}\Pi_{--}$ by the same computation.

## The General Polar Decomposition

**Definition (partial isometry).** An element $\breve Q_0\in A$ is a **partial isometry** when $\bar{\breve Q_0}\breve Q_0$ is a projector ($p^{2}=p$, $\bar p=p$).

**Theorem (the general decomposition).** For every $\breve Q\in A$ there is a partial isometry $\breve Q_0$ with $\breve Q=\breve Q_H\breve Q_0$ and $\bar{\breve Q_0}\breve Q_0=\breve Q_0\bar{\breve Q_0}=\mathbf 1_{\mathrm{sup}}=\sum_{\pm:\,Q_\pm\neq0}\Pi_{\mathrm{id},\pm\pm}$; explicitly $(\breve Q_0)_\pm=Q_\pm/|Q_\pm|$ if $Q_\pm\neq0$ and $0$ otherwise.

*Proof.* In the idempotent coordinates $\breve Q\breve Q_0=|Q_\pm|\cdot(Q_\pm/|Q_\pm|)=Q_\pm$ on the support and $0$ off it; $\bar{\breve Q_0}\breve Q_0$: the components are $|Q_\pm/|Q_\pm||^{2}=1$ on the support and $0$ off it, i.e. the projector $\mathbf 1_{\mathrm{sup}}$; the algebra being commutative, $\bar{\breve Q_0}\breve Q_0=\breve Q_0\bar{\breve Q_0}$.

**Theorem (the kernel condition).** $\operatorname{ker}\breve Q_0=\operatorname{ker}\breve Q$ and $\operatorname{im}\breve Q_0=\operatorname{im}\bar{\breve Q}$; moreover $\breve Q_0=\mathbf 1_{\mathrm{sup}}$ composed with the unit $\sum_{\pm:\,Q_\pm\neq0}e^{i\theta_\pm}\Pi_{\mathrm{id},\pm\pm}$ on the support.

*Proof.* On the corner where $Q_\pm\neq0$ the factor $\epsilon_\pm$ is unimodular; on the corner where $Q_\pm=0$ the value is $0$; the kernel of the multiplication by $\breve Q$ is the direct sum of the corners with $Q_\pm=0$, which is the kernel of $\breve Q_0$.

**Theorem (uniqueness).** If $\breve Q=\breve A\breve B$ with $\breve A$ Hermitian positive semidefinite and $\breve B$ a partial isometry with $\operatorname{ker}\breve B=\operatorname{ker}\breve Q$, then $\breve A=\breve Q_H$ and $\breve B=\breve Q_0$.

*Proof.* $\breve Q\bar{\breve Q}=\breve A\breve B\bar{\breve B}\breve A$; since $\breve B$ is a partial isometry with the kernel of $\breve Q$, $\breve B\bar{\breve B}$ is the support projector $\mathbf 1_{\mathrm{sup}}=\mathbf 1_{\mathrm{im}\breve Q}$; so $\breve Q\bar{\breve Q}=\breve A\mathbf 1_{\mathrm{sup}}\breve A=\breve A^{2}$ (the kernel condition puts $\breve A$ to vanish on the orthogonal complement); hence $\breve A=(\breve Q\bar{\breve Q})^{1/2}=\breve Q_H$ by the uniqueness of the positive semidefinite square root; then $\breve B=\breve Q_H^{+}\breve Q=\breve Q_0$.

**Theorem (the two-sided form).** $\breve Q=\breve Q_0'\breve Q_H$ with $\breve Q_0'$ the partial isometry $\sum_{\pm:Q_\pm\neq0}\epsilon_\pm\Pi_{\mathrm{id},\pm\pm}=\breve Q_0$: the right polar factor equals the left one (commutativity).

*Proof.* $\breve Q_0'\breve Q_H=\breve Q_H\breve Q_0$ by commutativity.

## The Four Rank Strata

**Theorem (the strata).** The following four cases exhaust the algebra:
$$
\begin{aligned}
&\text{(i)}\ Q_+\neq0,\ Q_-\neq0: && \mathbf 1_{\mathrm{sup}}=1,\quad \breve Q_0\ \text{unitary},\quad \operatorname{rank}L_{\breve Q}=2,\\
&\text{(ii)}\ Q_+=0,\ Q_-\neq0: && \mathbf 1_{\mathrm{sup}}=\Pi_{\mathrm{id},--},\quad \breve Q_0=\epsilon_-\Pi_{\mathrm{id},--},\quad \operatorname{rank}L_{\breve Q}=1,\\
&\text{(iii)}\ Q_-=0,\ Q_+\neq0: && \mathbf 1_{\mathrm{sup}}=\Pi_{\mathrm{id},++},\quad \breve Q_0=\epsilon_+\Pi_{\mathrm{id},++},\quad \operatorname{rank}L_{\breve Q}=1,\\
&\text{(iv)}\ \breve Q=0: && \mathbf 1_{\mathrm{sup}}=0,\quad \breve Q_0=0,\quad \operatorname{rank}L_{\breve Q}=0 .
\end{aligned}
$$
The strata (ii) and (iii) are the two punctured idempotent lines; (iv) is the origin; (i) is the group of invertibles.

*Proof.* The support projector is the sum of the idempotents of the nonvanishing coordinates; the rank of the multiplication operator is the number of nonvanishing coordinates; the cases coincide with the $N$-null stratification $\{N=Q_+Q_-=0\}$ and its complement.

## The N-Null Case

**Theorem (the $N$-null sector $S_-$).** On $S_-=\{Q_+=0,\ Q_-\neq0\}=\mathbb C\Pi_{\mathrm{id},--}\setminus\{0\}$: writing $Q_-=re^{i\theta}$, $r>0$,
$$
\breve Q=r\,e^{i\theta}\,\Pi_{\mathrm{id},--};
\qquad \breve Q_H=r\,\Pi_{\mathrm{id},--}\ (\text{modulus}),\quad \breve Q_0=e^{i\theta}\Pi_{\mathrm{id},--}\ (\text{phase}),\quad \Pi_{\mathrm{id},--}\ (\text{projector}),
$$
and $\bar{\breve Q_0}\breve Q_0=\Pi_{\mathrm{id},--}$; the polar data of $\breve Q$ is the ordinary polar data of $Q_-\in\mathbb C^{*}$ multiplied by the idempotent.

*Proof.* The idempotent coordinates: the component $Q_+$ vanishes so the formulas of the general case give $(\breve Q_H)_+=0$, $(\breve Q_0)_+=0$; the component $Q_-=re^{i\theta}$ gives $r$ and $e^{i\theta}$.

**Theorem (the sector $S_+$).** On $S_+=\{Q_-=0,\ Q_+\neq0\}=\mathbb C\Pi_{\mathrm{id},++}\setminus\{0\}$: the same with the roles exchanged: $\breve Q=re^{i\theta}\Pi_{\mathrm{id},++}$, $\breve Q_H=r\Pi_{\mathrm{id},++}$, $\breve Q_0=e^{i\theta}\Pi_{\mathrm{id},++}$.

*Proof.* The same computation.

**Theorem (the geometry of the sectors).** Each of $S_+$, $S_-$ is a punctured real plane (real dimension $2$); $S_+\cap S_-=\emptyset$; the closures meet at the origin; $S_+\cup S_-\cup\{0\}=\{N=0\}$ is the $N$-null cone; the polar decomposition on the sectors is the product of the polar coordinates $(r,\theta)$ with the projector.

*Proof.* The sectors are the two idempotent lines with the origin removed; the lines are planes of real dimension two; the null set $\{Q_+Q_-=0\}$ is their union.

**Corollary (the sectors and the strata of the algebra).** The strata (ii) and (iii) of the polar decomposition are exactly the $N$-null sectors; on them the modulus has rank one and the partial isometry is a phase times the projector; the boundary $\{0\}$ is the stratum (iv).

*Proof.* The support projectors computed above.

## The Moore–Penrose Inverse

**Definition (Moore–Penrose inverse).** The Moore–Penrose inverse $\breve Q^{+}$ is the unique element satisfying
$$
\breve Q\breve Q^{+}\breve Q=\breve Q,\quad \breve Q^{+}\breve Q\breve Q^{+}=\breve Q^{+},\quad \overline{\breve Q\breve Q^{+}}=\breve Q\breve Q^{+},\quad \overline{\breve Q^{+}\breve Q}=\breve Q^{+}\breve Q .
$$

**Theorem (the formula).** $(\breve Q^{+})_\pm=1/Q_\pm$ if $Q_\pm\neq0$ and $0$ otherwise; equivalently $\breve Q^{+}=\bar{\breve Q_0}\breve Q_H^{+}$ with $\breve Q_H^{+}$ the Moore–Penrose inverse of the modulus (the reciprocal of $|Q_\pm|$ on the support).

*Proof.* In the idempotent coordinates the four equations are the four equations for the scalar $Q_\pm$ on each corner; for $Q_\pm\neq0$ the Moore–Penrose inverse of the scalar is $1/Q_\pm$ (the four equations read $Q(1/Q)Q=Q$, $|Q/Q|$ real, $|Q(1/Q)|$ real); for $Q_\pm=0$ the second equation forces $0$.

**Corollary (the invertible part).** On the group of invertibles $\breve Q^{+}=\breve Q^{-1}$; on the $N$-null sectors $\breve Q\breve Q^{+}$ is the projector onto the surviving idempotent line: $\breve Q\breve Q^{+}=\Pi_{\mathrm{id},--}$ on $S_-$ and $\Pi_{\mathrm{id},++}$ on $S_+$; $\breve Q\breve Q^{+}=0$ at the origin.

*Proof.* $\breve Q\breve Q^{+}$ has the coordinates $|Q_\pm|^{2}/|Q_\pm|^{2}=1$ on the support and $0$ off it.

**Theorem (the relation with the modulus).** $\breve Q^{+}=\bar{\breve Q_0}(\breve Q_H)^{+}$: the components are $\overline{\epsilon_\pm}/|Q_\pm|=\overline{Q_\pm}/|Q_\pm|^{2}=1/Q_\pm$ on the support and $0$ off it; hence $\breve Q^{+}=\bar{\breve Q_0}(\breve Q_H)^{+}$ and $(\breve Q_H)^{+}=\breve Q_H^{+}$ is the reciprocal of the modulus on the support.

*Proof.* The components: $\bar{\breve Q_0}$ has the components $\overline{\epsilon_\pm}$; $\breve Q_H^{+}$ has the components $1/|Q_\pm|$ on the support; the product is $\overline{Q_\pm}/|Q_\pm|^{2}=1/Q_\pm$, i.e. the formula of the theorem above.

## The Relation to the Invertible Decompositions

**Theorem (the specialisation).** When $Q_\pm\neq0$ both: $\breve Q_H=\breve M_{\mathrm{mod}}=r_+\Pi_{\mathrm{id},++}+r_-\Pi_{\mathrm{id},--}$ with $r_\pm=|Q_\pm|>0$, and $\breve Q_0=u$ is a unit of $A$; the general decomposition is the modulus–unit decomposition $\breve Q=\breve M_{\mathrm{mod}}\,u$.

*Proof.* On the invertible part the support projector is $1$, and $\breve Q_0$ has the two unimodular coordinates $e^{i\theta_+}$, $e^{i\theta_-}$: a unit.

**Theorem (the exponential form).** For the invertible case $u=\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}})$ (*Polar Decomposition of Reduced Biquaternions*); on an $N$-null sector only the surviving coordinate carries a phase: $\breve Q_0=e^{i\theta_\pm}\Pi_{\mathrm{id},\pm\pm}$, the phase of the one complex number, and its exponential form is the ordinary one-dimensional exponential $e^{i\theta_\pm}$.

*Proof.* The invertible case is the exponential polar decomposition; on the sector the formula collapses to the scalar exponential of the surviving coordinate.

**Corollary (the comparison of the three decompositions).** On the invertible part the three decompositions (modulus–unit, exponential, general polar) agree; on the $N$-null sectors only the general polar decomposition exists, with modulus $r\Pi_{\mathrm{id},\pm\pm}$, partial isometry $e^{i\theta}\Pi_{\mathrm{id},\pm\pm}$ and projector $\Pi_{\mathrm{id},\pm\pm}$; at $0$ all the data vanish.

*Proof.* The specialisation theorems and the sector theorems.

## Summary

| object | value |
|---|---|
| bar | $\bar{\breve Q}=\overline{Q_+}\Pi_{++}+\overline{Q_-}\Pi_{--}$ |
| $\breve Q\bar{\breve Q}$ | $|Q_+|^{2}\Pi_{++}+|Q_-|^{2}\Pi_{--}$ |
| modulus | $\breve Q_H=|Q_+|\Pi_{++}+|Q_-|\Pi_{--}$ |
| partial isometry | $\epsilon_\pm=Q_\pm/|Q_\pm|$ on the support, $0$ off it |
| support projector | $\mathbf 1_{\mathrm{sup}}=\sum_{Q_\pm\neq0}\Pi_{\pm\pm}$; rank $2,1,1,0$ |
| uniqueness | unique with $\breve Q_H\ge0$ and $\operatorname{ker}\breve Q_0=\operatorname{ker}\breve Q$ |
| $N$-null sectors | $\mathbb C\Pi_{++}\setminus\{0\}$, $\mathbb C\Pi_{--}\setminus\{0\}$; real dim $2$ each |
| Moore–Penrose | $(Q^{+})_\pm=1/Q_\pm$; $=\breve Q^{-1}$ on the invertibles |
| invertible case | $\breve Q_H=\breve M_{\mathrm{mod}}$, $\breve Q_0=u$ unit |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\breve Q_H$ | the modulus $(\breve Q\bar{\breve Q})^{1/2}$ | this article |
| $\breve Q_0$ | the partial isometry | this article |
| $\breve Q^{+}$ | the Moore–Penrose inverse | this article |
| $\mathbf 1_{\mathrm{sup}}$ | the support projector | this article |
| $S_+,S_-$ | the two $N$-null sectors | this article |

## Further Reading

- Rajendra Bhatia, *Matrix Analysis* (Springer, 1997), for the matrix polar decomposition and the Moore–Penrose inverse.
- [Modulus–Unit Polar Decomposition of Reduced Biquaternions](modulus-unit-polar-decomposition-of-reduced-biquaternions.html), for the invertible case.
- [Polar Decomposition of Reduced Biquaternions](polar-decomposition-of-reduced-biquaternions.html), for the exponential form of the invertible case.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the bar.
- [Radial and Non-Radial Splits in the Reduced Biquaternion Algebra](radial-and-non-radial-splits-in-the-reduced-biquaternion-algebra.html), for the strata.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the $N$-null set.
- [The Polar Decomposition and the Remarkable Subspaces of the Reduced Biquaternion Algebra](the-polar-decomposition-and-the-remarkable-subspaces-of-the-reduced-biquaternion-algebra.html), for the polar data on the eight planes.
