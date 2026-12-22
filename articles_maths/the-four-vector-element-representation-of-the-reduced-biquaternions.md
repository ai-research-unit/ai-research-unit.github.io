# __The Four-Vector Element Representation of the Reduced Biquaternions__

## Introduction

The **four-vector element representation** reads the reduced biquaternion $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ as a quadruple of real numbers, $\breve Q = (q_t, q'_t, q_r, q'_r)$, and at the same time as a pair of complex numbers, $\breve Q = (Q_t, Q_r)$, with $Q_t = q_t + iq'_t$ and $Q_r = q_r + iq'_r$. The axis part carries one complex coordinate, hence two real ones, so the reading is a real quadruple and a complex pair of the same element. The algebra carries one declared vector axis, the real line $\mathbb{R}\vec u_{\mathrm r}$; the name *four-vector* refers to the quadruple of real coordinates, not to a four-direction vector part of the algebra. This article writes the two, the multiplication in each, the four conjugations in coordinates, the remarkable subspaces as coordinate planes, and the four algebraic norms as formulas on the quadruple. The multiplication is **commutative**, which makes the row reading of the element equal to the column one, and it **has zero divisors**, which the unit criterion records.

## The Coefficient Space

**The element is a real quadruple on the real basis and a complex pair on the complex basis, the two readings carrying the same four real coordinates.**

**Definition.** The **real four-vector** of $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ is the quadruple $(q_t, q'_t, q_r, q'_r)$ of *Reduced Biquaternions as a Vector Space over $\mathbb{R}$ and $\mathbb{C}$*, read on the real basis in the order
$$
\breve Q = q_t \cdot 1 + q'_t \cdot i + q_r \cdot \vec u_{\mathrm r} + q'_r \cdot i\vec u_{\mathrm r},
$$
and the **complex pair** is $(Q_t, Q_r)$, read on the complex basis $1,\vec u_{\mathrm r}$ over the scalar field $\mathbb{C}$,
$$
\breve Q = Q_t \cdot 1 + Q_r \cdot \vec u_{\mathrm r},  \qquad Q_t = q_t + iq'_t,  \quad Q_r = q_r + iq'_r.
$$

**Proposition (the two readings carry the same data).** The map $\breve Q \mapsto (q_t, q'_t, q_r, q'_r)$ is an isomorphism of real vector spaces onto $\mathbb{R}^{4}$, and the map $\breve Q \mapsto (Q_t, Q_r)$ is an isomorphism of complex vector spaces onto $\mathbb{C}^{2}$; the two are the same map read through $Q_t = q_t + iq'_t$ and $Q_r = q_r + iq'_r$, so the real quadruple and the complex pair are two alphabets of one set of four real coordinates.

*Proof.* The four basis elements are linearly independent over $\mathbb{R}$ and every element is a real linear combination of them, which is the first isomorphism; the two elements $1,\vec u_{\mathrm r}$ are linearly independent over $\mathbb{C}$ and every element is a complex combination, which is the second. The passage $Q_t = q_t + iq'_t$, $Q_r = q_r + iq'_r$ rewrites the two complex coordinates as the four real ones and back, with no loss.

### Real and Imaginary Parts of the Coordinates

**Each complex coordinate splits into a real part and an imaginary part, and the prime marks the second.**

The real part of $Q_t$ is $q_t$ and its imaginary part is $q'_t$; the real part of $Q_r$ is $q_r$ and its imaginary part is $q'_r$. The two parts share the letter of the coordinate, the imaginary part carrying the prime, by *Algebra and Element Conventions*, §*The Elements and their Coefficients*. The reader must not confuse the prime of a coefficient with a derivative: no function is being differentiated in this article. The element is written either as $\breve Q = q_t + q_r\vec u_{\mathrm r} + iq'_t + iq'_r\vec u_{\mathrm r}$ or as $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$, and the choice of alphabet is a choice of the representation, not of the element.

## The Column and the Row

**The element is a column and a row, and because the multiplication is commutative the row reading is the column reading.**

**Definition.** The **column** of $\breve Q$ is the complex vector $\binom{Q_t}{Q_r}$ on the basis $1,\vec u_{\mathrm r}$, and the real column is $(q_t, q'_t, q_r, q'_r)^{\mathsf T}$ on the basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$. The **row** is the transposed quadruple. The left multiplication by $\breve Q$ acts on the column, $\breve Q_{2}\mapsto \breve Q \breve Q_{2}$, and the right multiplication acts on the row, $\breve Q_{2}\mapsto \breve Q_{2}\breve Q$.

**Proposition (the row equals the column).** The matrix of the left multiplication $L_{\breve Q}$ and the matrix of the right multiplication $R_{\breve Q}$ on the complex basis $1,\vec u_{\mathrm r}$ coincide, both being
$$
L_{\breve Q}=R_{\breve Q}=\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix},
$$
so that $\breve Q_{1}\breve Q_{2}=\breve Q_{2}\breve Q_{1}$ in the representation is the commutativity of the multiplication read as the equality of the two operators.

*Proof.* On the basis, $L_{\breve Q}(1) = \breve Q = Q_t + Q_r\vec u_{\mathrm r}$ and $L_{\breve Q}(i\vec u_{\mathrm r}) = i\breve Q\vec u_{\mathrm r} = -iQ_r + iQ_t\vec u_{\mathrm r}$, giving the columns $\binom{Q_t}{Q_r}$ and $\binom{Q_r}{Q_t}$, hence the displayed matrix; and $R_{\breve Q}(1)=\breve Q$, $R_{\breve Q}(i\vec u_{\mathrm r}) = i\breve Q\vec u_{\mathrm r} = -iQ_r + iQ_t\vec u_{\mathrm r}$ give the same two columns, so $R_{\breve Q}=L_{\breve Q}$. The equality $L_{\breve Q}=R_{\breve Q}$ is the statement that every element commutes with $\breve Q$, which is the commutativity of the algebra; in the non-commutative companion the two matrices differ.

## Multiplication in Four-Vector Form

**The multiplication is a real $4\times4$ matrix on the quadruple and a complex $2\times2$ matrix on the pair, and the two are the real and complex forms of the same operator.**

**Theorem (the real four-vector matrix).** For $\breve Q = q_t + q_r\vec u_{\mathrm r} + iq'_t + iq'_r\vec u_{\mathrm r}$, the left multiplication $\breve Q_{2}\mapsto \breve Q \breve Q_{2}$ on the real basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ has the matrix
$$
\boxed{\;L_{\breve Q}=\begin{pmatrix}
q_t&-q'_t&-q_r&q'_r\\
q'_t&q_t&-q'_r&-q_r\\
q_r&-q'_r&q_t&-q'_t\\
q'_r&q_r&q'_t&q_t
\end{pmatrix}
=\begin{pmatrix}A_t&-A_r\\ A_r&A_t\end{pmatrix},
\qquad
A_t=\begin{pmatrix}q_t&-q'_t\\ q'_t&q_t\end{pmatrix},\quad A_r=\begin{pmatrix}q_r&-q'_r\\ q'_r&q_r\end{pmatrix}\;
},
$$
where $A_t$ and $A_r$ are the real $2\times2$ matrices of the multiplication by the complex numbers $Q_t$ and $Q_r$.

*Proof.* Apply $L_{\breve Q}$ to the four basis elements and read the columns: on $1$, $\breve Q$ gives $(q_t,q'_t,q_r,q'_r)$; on $i$, $i\breve Q=(-q'_t+iq_t)+(-q'_r+iq_r)\vec u_{\mathrm r}$ gives $(-q'_t,q_t,-q'_r,q_r)$; on $\vec u_{\mathrm r}$, $\breve Q\vec u_{\mathrm r}=-Q_r+Q_t\vec u_{\mathrm r}$ gives $(-q_r,-q'_r,q_t,q'_t)$; on $i\vec u_{\mathrm r}$, $i\breve Q\vec u_{\mathrm r}=-iQ_r+iQ_t\vec u_{\mathrm r}$ gives $(q'_r,-q_r,-q'_t,q_t)$. The block form follows: the diagonal blocks are $A_t$ and the off-diagonal blocks are $\mp A_r$, since right multiplication by $Q_r$ is represented by $A_r$.

**Corollary (the trace and the determinant).** The real matrix has trace $4q_t = 2\operatorname{Re}(Q_+ + Q_-)$ and determinant
$$
\boxed{ \; \det L_{\breve Q} = \bigl|Q_t^{2} + Q_r^{2}\bigr|^{2} = \lvert \langle \breve Q\rangle_{\mathrm{ts}}\rvert^{2} = \lvert Q_+\rvert^{2}\lvert Q_-\rvert^{2} \; }, 
$$
so the element is invertible exactly when the real matrix of its multiplication is invertible, and the zero divisors are exactly the non-zero elements whose matrix is singular. The complex matrix $\begin{smallmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{smallmatrix}$ has trace $2Q_t$ and determinant $\langle \breve Q\rangle_{\mathrm{ts}}=Q_+Q_-$.

*Proof.* The trace is the sum of the four diagonal entries $4q_t$. The real matrix is the realification of the complex matrix $\begin{smallmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{smallmatrix}$, so its determinant is the squared modulus, $\lvert Q_t^{2}+Q_r^{2}\rvert^{2}=\lvert Q_+\rvert^{2}\lvert Q_-\rvert^{2}$. The complex matrix has trace $2Q_t$ and determinant $Q_t^{2} + Q_r^{2} = \langle \breve Q\rangle_{\mathrm{ts}} = Q_+Q_-$. The unit and zero-divisor readings are the criterion $\langle \breve Q\rangle_{\mathrm{ts}}\neq0$ of *Norm and Invertibility in the Algebra of the Reduced Biquaternions*.

**Corollary (multiplicativity).** The four-vector matrices multiply, $L_{\breve Q_{1}}L_{\breve Q_{2}}=L_{\breve Q_{1}\breve Q_{2}}$, so the map $\breve Q\mapsto L_{\breve Q}$ is a faithful representation of the algebra by real $4\times4$ matrices with the block structure $\begin{smallmatrix}A_t&-A_r\\ A_r&A_t\end{smallmatrix}$; the map $\breve Q\mapsto\begin{smallmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{smallmatrix}$ is the same representation over $\mathbb{C}$.

*Proof.* $L_{\breve Q_{1}}L_{\breve Q_{2}}=L_{\breve Q_{1}\breve Q_{2}}$ is the associativity of the multiplication, and the injectivity is the theorem of *Introduction to Reduced Biquaternion Element Representations*.

### The Multiplication Table of the Basis

**The products of the four basis elements are the table below.**

| $\cdot$ | $1$ | $i$ | $\vec u_{\mathrm r}$ | $i\vec u_{\mathrm r}$ |
|---|---|---|---|---|
| $1$ | $1$ | $i$ | $\vec u_{\mathrm r}$ | $i\vec u_{\mathrm r}$ |
| $i$ | $i$ | $-1$ | $i\vec u_{\mathrm r}$ | $-\vec u_{\mathrm r}$ |
| $\vec u_{\mathrm r}$ | $\vec u_{\mathrm r}$ | $i\vec u_{\mathrm r}$ | $-1$ | $-i$ |
| $i\vec u_{\mathrm r}$ | $i\vec u_{\mathrm r}$ | $-\vec u_{\mathrm r}$ | $-i$ | $1$ |

**Theorem (the table).** The table is symmetric, the multiplication being commutative, and its diagonal is $1,-1,-1,+1$, the three entries past the corner being $i^{2}=-1$, $\vec u_{\mathrm r}^{2}=-1$ and $(i\vec u_{\mathrm r})^{2}=+1$, the two products $i\cdot\vec u_{\mathrm r}=i\vec u_{\mathrm r}$ and $i\cdot i\vec u_{\mathrm r}=-\vec u_{\mathrm r}$ following from $(i\vec u_{\mathrm r})^{2}=+1$ and $i^{2}=-1$.

*Proof.* Each entry is the product of two basis elements computed from the relations; the symmetry is the commutativity $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$ and the equalities read in the table, and the three diagonal entries are the displayed squares.

## The Conjugations in Coordinates

**The three conjugations act on the quadruple by independent sign flips, and the flat is the negative of the star.**

**Theorem (the coordinates of the conjugations).** For $\breve Q = q_t + q_r\vec u_{\mathrm r} + iq'_t + iq'_r\vec u_{\mathrm r}$,
$$
\bar{\breve Q} = q_t - q_r\vec u_{\mathrm r} - iq'_t + iq'_r\vec u_{\mathrm r} = (q_t, -q'_t, -q_r, q'_r),
$$
$$
\breve Q_{\mathrm{ts}} = q_t - q_r\vec u_{\mathrm r} + iq'_t - iq'_r\vec u_{\mathrm r} = (q_t, q'_t, -q_r, -q'_r),
$$
$$
\breve Q^{*} = q_t + q_r\vec u_{\mathrm r} - iq'_t - iq'_r\vec u_{\mathrm r} = (q_t, -q'_t, q_r, -q'_r),
$$
and $\breve Q^{\flat} = -\breve Q^{*} = (-q_t, q'_t, -q_r, q'_r)$.

*Proof.* The bar conjugates the central $i$ and fixes $i\vec u_{\mathrm r}$, so $\bar{\breve Q}=\bar Q_t-\bar Q_r\vec u_{\mathrm r}$; the tessarine sign sends $Q_t + Q_r\vec u_{\mathrm r}$ to $Q_t - Q_r\vec u_{\mathrm r}$, negating $Q_r$; the star is the composite ${}^{*}=\bar{\cdot}\circ{}_{\mathrm{ts}}$, so $\breve Q^{*}=\bar Q_t+\bar Q_r\vec u_{\mathrm r}$; the flat is the negative of the star. Reading on the basis gives the quadruples.

**Corollary (the three flips).** The bar flips the second and the third coordinates, the tessarine sign the third and the fourth, and the star the second and the fourth; the three flips are the three ways of choosing a pair of the three non-scalar coordinates, and their product is the identity on the scalar coordinate. This is the coordinate form of the Klein group of *The Two Involutions and the Group of Involutions*.

*Proof.* Read the three displays: the first coordinate $q_t$ is fixed by all three, and each of the three remaining coordinates is negated by exactly two of the three maps, the pairs being those displayed.

## The Remarkable Subspaces

**The coordinate planes of the four-vector representation are the remarkable subspaces.**

The fixed and anti-fixed spaces of the three conjugations are the coordinate planes of the real basis: the complex line $\mathbb{C}=\mathbb{R}\{1,i\}$ and its companion $\mathbb{C}\vec u_{\mathrm r}=\mathbb{R}\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$ of the tessarine sign, the planes $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ and $\mathbb{R}\{i,\vec u_{\mathrm r}\}$ of the bar, and the planes $\mathbb{R}\{1,\vec u_{\mathrm r}\}$ and $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ of the star. Their defining equations, bases, dimensions and closure under the multiplication are the tables of *Introduction to the Remarkable Subspaces of the Reduced Biquaternions* and *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*, and the four lines $\mathbb{R}$, $\mathbb{R}i$, $\mathbb{R}\vec u_{\mathrm r}$ and $\mathbb{R}i\vec u_{\mathrm r}$ are the **atoms** of the quadruple, the common eigenlines of the two involutions.

## The Algebraic Norms in Coordinates

**The four algebraic norms are the four quadratic forms of the quadruple below.**

**Theorem (the norms on the quadruple).** For $\breve Q = Q_t + Q_r\vec u_{\mathrm r} = q_t + q_r\vec u_{\mathrm r} + iq'_t + iq'_r\vec u_{\mathrm r}$,
$$
\langle \breve Q\rangle = Q_t^{2} - Q_r^{2} = \bigl(q_t^{2} - q'_t{}^{2} + q'_r{}^{2} - q_r^{2}\bigr) + 2i\bigl(q_tq'_t - q'_rq_r\bigr), 
$$
$$
\langle \breve Q\rangle_{\mathrm{ts}} = Q_t^{2} + Q_r^{2} = \bigl(q_t^{2} - q'_t{}^{2} - q'_r{}^{2} + q_r^{2}\bigr) + 2i\bigl(q_tq'_t + q'_rq_r\bigr), 
$$
$$
\langle \breve Q\rangle_* = \lvert Q_t\rvert^{2} - \lvert Q_r\rvert^{2} = q_t^{2} + q'_t{}^{2} - q'_r{}^{2} - q_r^{2}, 
$$
$$
\langle \breve Q\rangle_{\mathrm{ts}*} = \lvert Q_t\rvert^{2} + \lvert Q_r\rvert^{2} = q_t^{2} + q'_t{}^{2} + q'_r{}^{2} + q_r^{2}.
$$

*Proof.* Expand $Q_t^{2} = (q_t + iq'_t)^{2} = q_t^{2} - q'_t{}^{2} + 2iq_tq'_t$ and $-Q_r^{2} = (q'_r - iq_r)^{2} = q'_r{}^{2} - q_r^{2} - 2iq'_rq_r$; their sum is $\langle \breve Q\rangle$ and their difference is $\langle \breve Q\rangle_{\mathrm{ts}}$. The two sesquilinear norms are the sums of the squared real coordinates with the signs of the two complex coordinates, $\langle\cdot\rangle_{*}$ subtracting the $Q_r$-block and $\langle\cdot\rangle_{\mathrm{ts}*}$ adding it.

**Corollary (the multiplicative one).** Only $\langle\cdot\rangle_{\mathrm{ts}}$ is multiplicative, $\langle \breve Q_{1}\breve Q_{2}\rangle_{\mathrm{ts}}=\langle \breve Q_{1}\rangle_{\mathrm{ts}}\langle \breve Q_{2}\rangle_{\mathrm{ts}}$, and its vanishing set is the set of zero divisors; the two coordinates $Q_+ = Q_t - iQ_r$ and $Q_- = Q_t + iQ_r$ give the factored form
$$
\langle \breve Q\rangle_{\mathrm{ts}} = Q_+Q_-,  \qquad \lvert Q_+\rvert^{2} = (q_t + q'_r)^{2} + (q'_t - q_r)^{2},  \qquad \lvert Q_-\rvert^{2} = (q_t - q'_r)^{2} + (q'_t + q_r)^{2}.
$$
The complex-valued $\langle\cdot\rangle$ and $\langle\cdot\rangle_{\mathrm{ts}}$ are the bilinear pair, the real-valued $\langle\cdot\rangle_{*}$ and $\langle\cdot\rangle_{\mathrm{ts}*}$ the sesquilinear pair; $\langle\cdot\rangle_{\mathrm{ts}*}$ is the sum of the four squared coordinates, and $\langle\cdot\rangle_{*}$ is the same sum with the last two negated. The metrical reading of $\langle\cdot\rangle_{\mathrm{ts}*}$ — its square root as the Euclidean norm and the metric it defines — belongs to *Topology and Metric for Each of the Operations* and *The Euclidean Topology of the Reduced Biquaternion Algebra*, and is not taken here.

*Proof.* The multiplicativity $\langle \breve Q_{1}\breve Q_{2}\rangle_{\mathrm{ts}}=\langle \breve Q_{1}\rangle_{\mathrm{ts}}\langle \breve Q_{2}\rangle_{\mathrm{ts}}$ is *The Four Products, Their Forms and Their Algebraic Norms*; $\langle \breve Q\rangle_{\mathrm{ts}} = Q_t^{2} + Q_r^{2} = (Q_t - iQ_r)(Q_t + iQ_r) = Q_+Q_-$; and the two moduli are the sums of the two squared coordinates of $Q_+$ and of $Q_-$. The vanishing of $\langle\cdot\rangle_{\mathrm{ts}}$ with $\breve Q\neq0$ is the zero-divisor condition of *Zero Divisors of the Algebra of the Reduced Biquaternions*.

### The Invertibility Criterion in Coordinates

**The element is invertible exactly when both idempotent coordinates are non-zero, and the two conditions are read on the quadruple.**

**Theorem (the invertibility criterion).** $\breve Q$ is invertible if and only if $\langle \breve Q\rangle_{\mathrm{ts}}=Q_+Q_-\neq0$, equivalently
$$
(q_t + q'_r, q'_t - q_r) \neq (0, 0) \quad \text{and} \quad (q_t - q'_r, q'_t + q_r) \neq (0, 0), 
$$
that is $\lvert Q_+\rvert^{2}\neq0$ and $\lvert Q_-\rvert^{2}\neq0$; the two failure conditions are the two idempotent lines, $\lvert Q_+\rvert^{2}=0$ and $\lvert Q_-\rvert^{2}=0$, whose union is the zero-divisor set. The inverse in coordinates is
$$
\boxed{ \; \breve Q^{-1} = \frac{Q_t - Q_r\vec u_{\mathrm r}}{\langle \breve Q\rangle_{\mathrm{ts}}} = Q_+^{-1}\Pi_{\mathrm{id},++} + Q_-^{-1}\Pi_{\mathrm{id},--} \; }, 
$$
with $Q_+^{-1}$ and $Q_-^{-1}$ the complex inverses.

*Proof.* The criterion $Q_+Q_-\neq0$ is that of *Norm and Invertibility in the Algebra of the Reduced Biquaternions*; the two factors are $Q_+ = Q_t - iQ_r = (q_t + q'_r) + (iq'_t - iq_r)$ and $Q_- = Q_t + iQ_r = (q_t - q'_r) + (iq'_t + iq_r)$, whose moduli are the displayed sums of two squares, and a complex number vanishes exactly when its two real coordinates do. The inverse is the idempotent inverse of *The Group of Invertibles of the Algebra of the Reduced Biquaternions*, read in the two coordinates.

## Summary

The reduced biquaternion element is a real quadruple $\breve Q = (q_t, q'_t, q_r, q'_r)$ on the basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ and a complex pair $\breve Q = (Q_t, Q_r)$ on the basis $1,\vec u_{\mathrm r}$, with $Q_t = q_t + iq'_t$ and $Q_r = q_r + iq'_r$. The left multiplication is the real $4\times4$ matrix with the $\begin{smallmatrix}A_t&-A_r\\ A_r&A_t\end{smallmatrix}$ block structure and the complex $2\times2$ matrix $\begin{smallmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{smallmatrix}$; the **multiplication is commutative**, so the row and the column readings coincide, and the trace and determinant of the matrix are $4q_t$ and $\lvert \langle \breve Q\rangle_{\mathrm{ts}}\rvert^{2}$ in the real model, $2Q_t$ and $\langle \breve Q\rangle_{\mathrm{ts}}$ in the complex one. The basis table is symmetric, with the squares $-1,-1,+1$ on the diagonal. The bar flips the second and third coordinates, the tessarine sign the third and fourth, and the star the second and fourth. The remarkable subspaces are the coordinate planes, and the four algebraic norms on the quadruple are $\langle \breve Q\rangle = \bigl(q_t^{2} - q'_t{}^{2} + q'_r{}^{2} - q_r^{2}\bigr) + 2i(q_tq'_t - q'_rq_r)$, $\langle \breve Q\rangle_{\mathrm{ts}} = \bigl(q_t^{2} - q'_t{}^{2} - q'_r{}^{2} + q_r^{2}\bigr) + 2i(q_tq'_t + q'_rq_r)$, $\langle \breve Q\rangle_* = q_t^{2} + q'_t{}^{2} - q'_r{}^{2} - q_r^{2}$ and $\langle \breve Q\rangle_{\mathrm{ts}*} = q_t^{2} + q'_t{}^{2} + q'_r{}^{2} + q_r^{2}$. The element is invertible exactly when both idempotent coordinates $Q_+ = Q_t - iQ_r$ and $Q_- = Q_t + iQ_r$ are non-zero; the multiplication **has zero divisors**, the two idempotent lines, and is **not a division algebra**.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $(q_t, q'_t, q_r, q'_r)$ | the real four-vector of $\breve Q$ on the basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ |
| $(Q_t, Q_r)$ | the complex pair of $\breve Q$ on the basis $1,\vec u_{\mathrm r}$, $Q_t = q_t + iq'_t$, $Q_r = q_r + iq'_r$ |
| $A_t,A_r$ | the real $2\times2$ matrices of the multiplication by $Q_t$ and by $Q_r$ |
| $L_{\breve Q}=\begin{smallmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{smallmatrix}$ | the matrix of the multiplication, complex form |
| $Q_+ = Q_t - iQ_r$, $Q_- = Q_t + iQ_r$ | the idempotent coordinates |
| $\langle \breve Q\rangle, \langle \breve Q\rangle_{\mathrm{ts}}, \langle \breve Q\rangle_{*}, \langle \breve Q\rangle_{\mathrm{ts}*}$ | the four algebraic norms on the quadruple |

## Further Reading

- [Reduced Biquaternions as a Vector Space over $\mathbb{R}$ and $\mathbb{C}$](reduced-biquaternions-as-a-vector-space-over-r-and-c.html), for the two scalar systems and the two coordinate readings.
- [Reduced Biquaternion Space](reduced-biquaternion-space.html), for the multiplication table in the abstract.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), for the conjugations and their fixed spaces.
- [The Four Products, Their Forms and Their Algebraic Norms](the-four-products-their-forms-and-their-algebraic-norms.html), for the four products and the norms.
- [Introduction to the Remarkable Subspaces](introduction-to-the-remarkable-subspaces.html), for the coordinate planes.
