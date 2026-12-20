# __Introduction to the Remarkable Subspaces__

## Introduction

The reduced biquaternion algebra carries four conjugations and a multiplication by $i\vec u_{\mathrm r}$, and the subspaces these maps single out are its **remarkable subspaces**. There are eight of them, all of real dimension two: the fixed and the anti-fixed space of each of the three involutions $\bar{\cdot}$, ${}_{\mathrm{ts}}$ and ${}^{*}$ — six spaces — and the two **idempotent lines** $\mathbb{C}\Pi_{\mathrm{id},+}$ and $\mathbb{C}\Pi_{\mathrm{id},-}$ selected by the multiplication by $i\vec u_{\mathrm r}$. This article names them, gives for each a defining equation, a basis and a dimension, and states the two readings that organise the list: the six involutive spaces are the **coordinate planes** of the real basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$, and the two idempotent lines are the **diagonal planes** cut out by the multiplication by $i\vec u_{\mathrm r}$.

**The results.** The six spaces of the involutions are the three pairs given by the involutions of *The Two Involutions and the Group of Involutions of the Reduced Biquaternions*:

| involution | fixed space | anti-fixed space |
|---|---|---|
| bar $\bar{\cdot}$ | $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$, the real subalgebra | $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$, the imaginary space |
| tessarine sign ${}_{\mathrm{ts}}$ | $\mathbb{C}=\mathbb{R}\{1,i\}$, the scalar line | $\mathbb{C}\vec u_{\mathrm r}=\mathbb{R}\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$, the axis line |
| star ${}^{*}$ | $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$, the Hermitian subspace | $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$, the anti-Hermitian subspace |

The bar and the tessarine sign are the two generators, and the star is their composite; each of the three splits the real four-dimensional space into a plane and its complement, and each plane is $\mathbb{C}$-linear or not according to the involution. Because each of the six spaces is the real span of a **pair of the four real basis elements**, the three involutions act on all six; and the four real lines $\mathbb{R}$, $\mathbb{R}i$, $\mathbb{R}i\vec u_{\mathrm r}$, $\mathbb{R}(-\vec u_{\mathrm r})$ carry the **characters** $(\varepsilon_{\bar{}},\varepsilon_{\mathrm{ts}},\varepsilon_{*})$ of the three involutions, four of the eight possible signs, with $\varepsilon_{*}=\varepsilon_{\bar{}}\varepsilon_{\mathrm{ts}}$. The two idempotent lines are the eigenlines of the multiplication by $i\vec u_{\mathrm r}$ and lie on neither list of coordinates; they are the line of $\Pi_{\mathrm{id},+}$ and the line of $\Pi_{\mathrm{id},-}$, with $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$, and they are the two minimal ideals of *Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions*.

**The character of each space.** The six spaces are the sums of the pairs of real lines, and the fourth *character* relation organises them: a space defined by one involution is the sum of the two lines on which that involution has the same sign, and the **Hermitian** subspace is the one fixed by the star while the **anti-Hermitian** is the one negated. On the Hermitian subspace the algebraic norm is positive, $N=a^{2}+b^{2}$, and on the anti-Hermitian it is negative, $N=-(a^{2}+b^{2})$; on the idempotent lines the norm vanishes, and the lines are the zero divisors.

## The Three Involutions and Their Spaces

### The Fixed and Anti-Fixed Space of an Involution

**An involution of the algebra splits the real space into the fixed and the anti-fixed space, and the two are complementary.**

**Definition.** For an involution $\sigma$ of $\mathbb{B}_{\mathrm{red}}$ the **fixed space** is $\{\breve Q:\sigma(\breve Q)=\breve Q\}$ and the **anti-fixed space** is $\{\breve Q:\sigma(\breve Q)=-\breve Q\}$.

**Proposition.** For an involution $\sigma$ the fixed and the anti-fixed space are real subspaces, they meet in $\{0\}$, and their sum is the whole space; over $\mathbb{R}$ they are the eigenspaces of $\sigma$ for the eigenvalues $+1$ and $-1$, and the projections onto them are
$$
P_{+}=\tfrac12(\mathrm{id}+\sigma),\qquad P_{-}=\tfrac12(\mathrm{id}-\sigma).
$$

*Proof.* The two sets are the eigenspaces of the real-linear involution $\sigma$ and its eigenvalues are $\pm1$ since $\sigma^{2}=\mathrm{id}$; the projections are the standard ones, $P_{+}^{2}=P_{+}$, $P_{-}^{2}=P_{-}$, $P_{+}P_{-}=0$, $P_{+}+P_{-}=\mathrm{id}$.

### The Six Spaces

**The fixed and the anti-fixed spaces of the bar, the tessarine sign and the star are the six coordinate planes.**

**Theorem (the six spaces).** The involutions split the real space as follows, each space having real dimension two:

| involution | fixed space | anti-fixed space |
|---|---|---|
| bar $\bar{\cdot}$ | $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ | $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$ |
| tessarine sign ${}_{\mathrm{ts}}$ | $\mathbb{C}=\mathbb{R}\{1,i\}$ | $\mathbb{C}\vec u_{\mathrm r}=\mathbb{R}\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$ |
| star ${}^{*}$ | $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ | $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ |

Each space is the real span of a pair of the four basis elements $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$.

*Proof.* The action on the basis is $\bar{\cdot}:(1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r})\mapsto(1,-i,i\vec u_{\mathrm r},+\vec u_{\mathrm r})$, ${}_{\mathrm{ts}}:(1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r})\mapsto(1,i,-i\vec u_{\mathrm r},+\vec u_{\mathrm r})$ and ${}^{*}:(1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r})\mapsto(1,-i,-i\vec u_{\mathrm r},-\vec u_{\mathrm r})$ (*The Two Involutions and the Group of Involutions of the Reduced Biquaternions*). A basis element is fixed or negated by each involution, so each fixed space is the span of the fixed basis elements and each anti-fixed space the span of the negated ones.

### The Characters and the Four Lines

**Each real line $\mathbb{R}$, $\mathbb{R}i$, $\mathbb{R}i\vec u_{\mathrm r}$, $\mathbb{R}(-\vec u_{\mathrm r})$ carries a character of the Klein group, and the six coordinate planes are the sums of the lines on which two of the three characters agree.**

**Definition.** For a basis line $L$ the **character** of $L$ is the triple $\varepsilon(L)=(\varepsilon_{\bar{}},\varepsilon_{\mathrm{ts}},\varepsilon_{*})$ with $\sigma$ acting on $L$ by $\varepsilon_{\sigma}\,\mathrm{id}$.

**Theorem (the character table).** The four lines have the characters

| line | $\varepsilon_{\bar{}}$ | $\varepsilon_{\mathrm{ts}}$ | $\varepsilon_{*}$ |
|---|---|---|---|
| $\mathbb{R}$ | $+$ | $+$ | $+$ |
| $\mathbb{R}i$ | $-$ | $+$ | $-$ |
| $\mathbb{R}i\vec u_{\mathrm r}$ | $+$ | $-$ | $-$ |
| $\mathbb{R}(-\vec u_{\mathrm r})$ | $-$ | $-$ | $+$ |

and they satisfy $\varepsilon_{*}=\varepsilon_{\bar{}}\varepsilon_{\mathrm{ts}}$ at every line. The six planes of §*The Six Spaces* are the sums of the pairs of lines on which the corresponding involutions have matching signs:
$$
\mathbb{R}\{1,i\vec u_{\mathrm r}\}=\mathbb{R}\oplus\mathbb{R}i\vec u_{\mathrm r},\quad \mathbb{R}\{i,-\vec u_{\mathrm r}\}=\mathbb{R}i\oplus\mathbb{R}(-\vec u_{\mathrm r}),\quad \mathbb{C}=\mathbb{R}\oplus\mathbb{R}i,
$$
$$
\boxed{\; \mathbb{C}\vec u_{\mathrm r}=\mathbb{R}i\vec u_{\mathrm r}\oplus\mathbb{R}(-\vec u_{\mathrm r}),\quad \mathbb{R}\{1,-\vec u_{\mathrm r}\}=\mathbb{R}\oplus\mathbb{R}(-\vec u_{\mathrm r}),\quad \mathbb{R}\{i,i\vec u_{\mathrm r}\}=\mathbb{R}i\oplus\mathbb{R}i\vec u_{\mathrm r} \;}.
$$

*Proof.* Read the characters from the basis action: $1$ is fixed by all three; $i$ is negated by the bar and the star and fixed by the tessarine sign; $i\vec u_{\mathrm r}$ is negated by the tessarine sign and the star and fixed by the bar; $-\vec u_{\mathrm r}$ is negated by the bar and the tessarine sign and fixed by the star. The relation $\varepsilon_{*}=\varepsilon_{\bar{}}\varepsilon_{\mathrm{ts}}$ is ${}^{*}=\bar{\cdot}\circ{}_{\mathrm{ts}}$, and the identifications of the planes are read from the table.

**Remark (three pairs, one structure).** The six planes are three complementary pairs, one per involution: the pair $\{\mathbb{C},\mathbb{C}\vec u_{\mathrm r}\}$ of the tessarine sign, the pair $\{\mathbb{R}\{1,i\vec u_{\mathrm r}\},\mathbb{R}\{i,-\vec u_{\mathrm r}\}\}$ of the bar, and the pair $\{\mathbb{R}\{1,-\vec u_{\mathrm r}\},\mathbb{R}\{i,i\vec u_{\mathrm r}\}\}$ of the star. Each pair sums to the whole real space and meets in $\{0\}$; the pairs are not the same decompositions, and their comparison is *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*.

## The Hermitian and Anti-Hermitian Subspaces

**The Hermitian subspace is the fixed plane of the star and the anti-Hermitian subspace its anti-fixed plane; the two are the real and the imaginary part of the star.**

**Definition.** An element is **Hermitian** when $\breve Q^{*}=\breve Q$ and **anti-Hermitian** when $\breve Q^{*}=-\breve Q$; the **Hermitian subspace** is $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ and the **anti-Hermitian subspace** is $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$.

**Proposition.** Every element decomposes uniquely as the sum of a Hermitian and an anti-Hermitian part,
$$
\breve Q=P_+\breve Q+P_-\breve Q,
$$
and the two parts are the projections of §*The Fixed and Anti-Fixed Space of an Involution* for $\sigma={}^{*}$.

*Proof.* This is the projection statement for the star, with $\tfrac12(\mathrm{id}+{}^{*})$ and $\tfrac12(\mathrm{id}-{}^{*})$; the directness is the vanishing of the intersection of the two planes.

**Corollary (the norms on the two planes).** On the Hermitian subspace the algebraic norm is $\langle a+b(-\vec u_{\mathrm r})\rangle_{\mathrm{ts}}=a^{2}+b^{2}>0$ for a nonzero element, so every nonzero Hermitian element is invertible; on the anti-Hermitian subspace the norm is $\langle ai+bi\vec u_{\mathrm r}\rangle_{\mathrm{ts}}=-a^{2}-b^{2}<0$. The star plane is the copy $\mathbb{R}\{1,-\vec u_{\mathrm r}\}\cong\mathbb{C}$ of the complex field inside the algebra, the element $-\vec u_{\mathrm r}$ playing the role of the imaginary unit, since $\vec u_{\mathrm r}^{2}=i^{2}(i\vec u_{\mathrm r})^{2}=(-1)(+1)=-1$.

**Remark (Hermitian is not positive).** The name refers to the star and not to a sign of a form: the general plain sesquilinear form has the value $\langle \breve Q\rangle_{*}=\lvert Q_{\mathrm{sc}}\rvert^{2}-\lvert Q_{\mathrm{vect}}\rvert^{2}=a^{2}-b^{2}$ on a Hermitian element $\breve Q=a+b(-\vec u_{\mathrm r})$, which is indefinite in $a,b$. The definite form of the algebra is the general tessarine sesquilinear form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$, and the positivity of $\langle\cdot\rangle_{\mathrm{ts}}$ on the Hermitian subspace is the positivity of the diagonal of a bilinear form, not of $\langle\cdot,\cdot\rangle_{*}$. The forms are *The Forms of the Algebra of the Reduced Biquaternions*.

## The Idempotent Lines

**The two idempotent lines are the eigenlines of the multiplication by $i\vec u_{\mathrm r}$, and they are diagonal planes, not coordinate planes.**

**Theorem (the idempotent lines).** The multiplication by $i\vec u_{\mathrm r}$ has the two eigenvalues $+1$ and $-1$ and the two eigenlines
$$
\boxed{\; \mathbb{C}\Pi_{\mathrm{id},+}=\mathbb{R}\{\Pi_{\mathrm{id},+},i\Pi_{\mathrm{id},+}\}=\{\breve Q:i\vec u_{\mathrm r}\breve Q=\breve Q\},\qquad \mathbb{C}\Pi_{\mathrm{id},-}=\{\breve Q:i\vec u_{\mathrm r}\breve Q=-\breve Q\} \;},
$$
each of real dimension two, with $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$.

*Proof.* The element $i\vec u_{\mathrm r}$ satisfies $(i\vec u_{\mathrm r})^{2}=1$, so its minimal polynomial $\lambda^{2}-1$ has the two linear factors $\lambda\mp1$ and the eigenline of the eigenvalue $+1$ is the line of the idempotent $\tfrac12(1+i\vec u_{\mathrm r})=\Pi_{\mathrm{id},+}$, the eigenline of $-1$ that of $\Pi_{\mathrm{id},-}$. Each is a complex line, of real dimension two, and the two are independent and complementary.

**Corollary (the diagonal).** In the real basis the two idempotent lines are the graphs
$$
\Pi_{\mathrm{id},+}=\tfrac12(1+i\vec u_{\mathrm r})=\tfrac12(\mathbf 1+\mathbf i\vec u_{\mathrm r}),\qquad \Pi_{\mathrm{id},-}=\tfrac12(\mathbf 1-\mathbf i\vec u_{\mathrm r}),
$$
where $\mathbf 1,\mathbf i\vec u_{\mathrm r}$ are the coordinate vectors; the lines are spanned by the vectors $\tfrac12(1,0,1,0)$ and $\tfrac12(0,1,0,1)$ for $\mathbb{C}\Pi_{\mathrm{id},+}$ and $\tfrac12(1,0,-1,0)$, $\tfrac12(0,1,0,-1)$ for $\mathbb{C}\Pi_{\mathrm{id},-}$. They are not the spans of pairs of basis elements, and in the matrix model of *The Algebra in the $2\times2$ Matrix Element Representation of the Reduced Biquaternions* they are the two coordinate lines of the diagonal algebra.

**Remark (the involutions on the idempotent lines).** The bar fixes each idempotent, $\overline{\Pi_{\mathrm{id},+}}=\Pi_{\mathrm{id},+}$ and $\overline{\Pi_{\mathrm{id},-}}=\Pi_{\mathrm{id},-}$, while the tessarine sign and the star exchange them, $(\Pi_{\mathrm{id},+})_{\mathrm{ts}}=\Pi_{\mathrm{id},+}^{*}=\Pi_{\mathrm{id},-}$, so the two lines are exchanged by ${}_{\mathrm{ts}}$ and ${}^{*}$ and fixed by the bar. This is the behaviour of *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*, and it is the reason the idempotent lines are not among the fixed spaces of the three involutions.

## The Relations between the Spaces

### Inclusions and Intersections

**The six coordinate planes meet two by two in a real line or in $\{0\}$, and the pairs summing to the whole space are the three decompositions.**

**Theorem (the intersections).** The real dimensions $\dim(L\cap M)$ of the six coordinate planes are

| | $\mathbb{C}$ | $\mathbb{C}\vec u_{\mathrm r}$ | $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ | $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$ | $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ | $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ |
|---|---|---|---|---|---|---|
| $\mathbb{C}$ | $2$ | $0$ | $1$ | $1$ | $1$ | $1$ |
| $\mathbb{C}\vec u_{\mathrm r}$ | $0$ | $2$ | $1$ | $1$ | $1$ | $1$ |
| $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ | $1$ | $1$ | $2$ | $0$ | $1$ | $1$ |
| $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$ | $1$ | $1$ | $0$ | $2$ | $1$ | $1$ |
| $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ | $1$ | $1$ | $1$ | $1$ | $2$ | $0$ |
| $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ | $1$ | $1$ | $1$ | $1$ | $0$ | $2$ |

and for every pair $\dim(L+M)=\dim L+\dim M-\dim(L\cap M)=4-\dim(L\cap M)$.

*Proof.* Each plane is the span of two of the four real lines, so the intersection of two planes is the span of the common lines and its dimension is $0$, $1$ or $2$ by the character table; the displayed entries are read off the four-line table, and the dimension formula is the standard one for two subspaces.

**Corollary (the three complementary pairs).** Exactly three pairs of distinct planes sum to the whole real space, namely the three pairs of one involution:
$$
\boxed{\; \mathbb{C}\oplus\mathbb{C}\vec u_{\mathrm r},\qquad \mathbb{R}\{1,i\vec u_{\mathrm r}\}\oplus\mathbb{R}\{i,-\vec u_{\mathrm r}\},\qquad \mathbb{R}\{1,-\vec u_{\mathrm r}\}\oplus\mathbb{R}\{i,i\vec u_{\mathrm r}\}=\mathbb{B}_{\mathrm{red}} \;}.
$$
All the other pairs sum to a real three-dimensional space, since their intersection is a line.

**Corollary (the idempotent lines).** The idempotent lines meet the whole space as $\mathbb{C}\Pi_{\mathrm{id},+}\oplus\mathbb{C}\Pi_{\mathrm{id},-}=\mathbb{B}_{\mathrm{red}}$ and $\mathbb{C}\Pi_{\mathrm{id},+}\cap\mathbb{C}\Pi_{\mathrm{id},-}=0$; each idempotent line meets a coordinate plane either in a real line or in $\{0\}$, since it is diagonal and the coordinate planes are not.

### The Norm on the Spaces

**On the six coordinate planes the norm is either positive definite, negative definite or split, and on the idempotent lines it vanishes identically.**

**Theorem (the norms).** The algebraic norm $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}$ restricted to the spaces is

| space | parametrisation | $\langle \breve Q\rangle_{\mathrm{ts}}$ | sign |
|---|---|---|---|
| $\mathbb{C}$ | $Q_{\mathrm{sc}}$ | $Q_{\mathrm{sc}}^{2}$ | complex |
| $\mathbb{C}\vec u_{\mathrm r}$ | $Q_{\mathrm{vect}}i\vec u_{\mathrm r}$ | $-Q_{\mathrm{vect}}^{2}$ | complex |
| $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ | $a+bi\vec u_{\mathrm r}$ | $a^{2}-b^{2}$ | split |
| $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$ | $i(a+bi\vec u_{\mathrm r})$ | $-(a^{2}-b^{2})$ | split |
| $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ | $a+b(-\vec u_{\mathrm r})$ | $a^{2}+b^{2}$ | positive definite |
| $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ | $ai+bi\vec u_{\mathrm r}$ | $-(a^{2}+b^{2})$ | negative definite |
| $\mathbb{C}\Pi_{\mathrm{id},+},\mathbb{C}\Pi_{\mathrm{id},-}$ | $x\Pi_{\mathrm{id},\pm}$ | $0$ | zero |

with $a,b\in\mathbb{R}$.

*Proof.* Substitute each parametrisation into $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}$: for $\breve Q=a+bi\vec u_{\mathrm r}$ the coordinates are $Q_{\mathrm{sc}}=a$, $Q_{\mathrm{vect}}=b$, so $N=a^{2}-b^{2}$; for $\breve Q=a+b(-\vec u_{\mathrm r})$ they are $Q_{\mathrm{sc}}=a$, $Q_{\mathrm{vect}}=ib$, so $N=a^{2}-(ib)^{2}=a^{2}+b^{2}$; for $\breve Q=ai+bi\vec u_{\mathrm r}$ they are $Q_{\mathrm{sc}}=ai$, $Q_{\mathrm{vect}}=b$, so $N=(ai)^{2}-b^{2}=-(a^{2}+b^{2})$; and for $\breve Q=x\Pi_{\mathrm{id},+}$ or $\breve Q=x\Pi_{\mathrm{id},-}$ the coordinates have $Q_{\mathrm{sc}}\pm Q_{\mathrm{vect}}=0$, so $N=0$. The complex cases are the two complex lines and the two split planes.

**Corollary (the zero divisors).** The two idempotent lines are exactly the null set of the norm, and their nonzero elements are the zero divisors of *Zero Divisors of the Algebra of the Reduced Biquaternions*; the Hermitian and anti-Hermitian subspaces are the two kinds of element on which the norm has a definite sign, and the real subalgebra and its $i$-multiple are the two split planes.

## Summary

The remarkable subspaces of the reduced biquaternion algebra are eight planes of real dimension two: the fixed and the anti-fixed space of each of the three involutions — the bar giving the real subalgebra $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ and the imaginary space $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$, the tessarine sign giving the scalar line $\mathbb{C}=\mathbb{R}\{1,i\}$ and the axis line $\mathbb{C}\vec u_{\mathrm r}$, the star giving the Hermitian subspace $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ and the anti-Hermitian subspace $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ — and the two idempotent lines $\mathbb{C}\Pi_{\mathrm{id},+}$ and $\mathbb{C}\Pi_{\mathrm{id},-}$. The six involutive spaces are the coordinate planes, each spanned by a pair of the four real basis elements, and they are spanned by the four real lines $\mathbb{R}$, $\mathbb{R}i$, $\mathbb{R}i\vec u_{\mathrm r}$, $\mathbb{R}(-\vec u_{\mathrm r})$, whose characters $(\varepsilon_{\bar{}},\varepsilon_{\mathrm{ts}},\varepsilon_{*})$ are $+++$, $-+-$, $+--$ and $--+$ and satisfy $\varepsilon_{*}=\varepsilon_{\bar{}}\varepsilon_{\mathrm{ts}}$. The two idempotent lines are the eigenlines of the multiplication by $i\vec u_{\mathrm r}$, diagonal planes spanned by $\Pi_{\mathrm{id},+}$ and by $\Pi_{\mathrm{id},-}$ and exchanged by the tessarine sign and the star while fixed by the bar. The six coordinate planes form three complementary pairs, one per involution, and any two of them meet in a real line or in $\{0\}$. The norm is positive definite on the Hermitian subspace, negative definite on the anti-Hermitian subspace, split on the real subalgebra and its $i$-multiple, complex on the two complex lines, and identically zero on the two idempotent lines, which are the null set and the zero divisors.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\bar{\cdot},\ {}_{\mathrm{ts}},\ {}^{*}$ | the bar, the tessarine sign and the star, the three involutions |
| $\mathbb{C}=\mathbb{R}\{1,i\}$ | the scalar line, the fixed space of the tessarine sign |
| $\mathbb{C}\vec u_{\mathrm r}=\mathbb{R}\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$ | the axis line, the anti-fixed space of the tessarine sign |
| $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ | the real subalgebra, the fixed space of the bar |
| $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$ | the imaginary space, the anti-fixed space of the bar |
| $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ | the Hermitian subspace, the fixed space of the star |
| $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ | the anti-Hermitian subspace, the anti-fixed space of the star |
| $\mathbb{C}\Pi_{\mathrm{id},+},\ \mathbb{C}\Pi_{\mathrm{id},-}$ | the idempotent lines, the eigenlines of the multiplication by $i\vec u_{\mathrm r}$ |
| $\varepsilon(L)=(\varepsilon_{\bar{}},\varepsilon_{\mathrm{ts}},\varepsilon_{*})$ | the character of a real line |
| $N=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}$ | the algebraic norm read on each space |

## Further Reading

- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), for the involutions and their fixed spaces.
- [Reduced Biquaternions as a Vector Space over $\mathbb{R}$ and $\mathbb{C}$](reduced-biquaternions-as-a-vector-space-over-r-and-c.html), for the bases and the two scalar systems.
- [Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions](square-roots-of-one-and-the-idempotents-of-the-algebra-of-the-reduced-biquaternions.html), for the idempotents and the two lines.
- [Decompositions Along the Remarkable Subspaces](decompositions-along-the-remarkable-subspaces.html), for the decompositions the spaces carry.
- [Comparison of the Remarkable Subspaces](comparison-of-the-remarkable-subspaces.html), for the spaces at a glance.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the forms the star carries.
