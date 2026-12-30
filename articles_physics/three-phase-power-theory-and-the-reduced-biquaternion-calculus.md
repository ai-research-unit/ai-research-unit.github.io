# __Three-Phase Power Theory and the Reduced-Biquaternion Calculus__

----> <a href="../articles_physics_simplified/three-phase-power-theory-and-the-reduced-biquaternion-calculus_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A three-phase system is three voltages and three currents, and the question of power theory is what number to attach to a time sample of them. The scalar answer, the instantaneous active power $p = \sum_k v_k i_k$, is one real number. The **instantaneous power theory** of Akagi, Kanazawa and Nabae attaches two: the active power $p$ and the reactive power $q$, obtained from the Clarke components of the two sets. The **Clifford algebra power theory** makes the pair into one object: the geometric product of the voltage and current multivectors in $\mathrm{Cl}_3$, whose scalar part is $p$, whose bivector part is the reactive power with the sign of the rotation of the space vector, and whose vector part carries the zero sequence.

This article develops the two formulations and the display of the pair $(p,q)$ in the **reduced biquaternion algebra** $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ of the corpus. The display is an isomorphism on the two-dimensional sector that carries the complex power, not on the whole Clifford algebra: $\mathbb{B}_{\mathrm{red}}$ is commutative and $\mathrm{Cl}_3$ is not. The article states which part of the Clifford product the display carries and which part it drops.

The Clifford algebra $\mathrm{Cl}_3$, its basis, the grade decomposition and the pseudoscalar are from *Clifford Algebras in Finite Dimensions* and *The Geometric Product and the Grade Decomposition*; the Clarke transformation and the instantaneous $p$–$q$ theory are from the power-electronics literature and are cited. The reduced biquaternion algebra, its idempotents and its norm are those of *Introduction to the Algebra of the Reduced Biquaternions* and *Norm and Invertibility in the Algebra of the Reduced Biquaternions*.

## The Three-Phase Quantities

### The Clarke Components

**Definition (the power-invariant Clarke transformation).** For a triple $(x_a,x_b,x_c)$ the **zero-sequence component**, the **$\alpha$ component** and the **$\beta$ component** are

$$
x_0 = \frac{1}{\sqrt3}(x_a+x_b+x_c),\qquad
x_\alpha = \sqrt{\frac{2}{3}}\Bigl(x_a-\frac{x_b}{2}-\frac{x_c}{2}\Bigr),\qquad
x_\beta = \sqrt{\frac{2}{3}}\,\frac{\sqrt3}{2}(x_b-x_c) .
$$

**Proposition (the power invariance).** For the two triples $v$ and $i$,

$$
v_a i_a + v_b i_b + v_c i_c = v_0 i_0 + v_\alpha i_\alpha + v_\beta i_\beta .
$$

*Proof.* The matrix of the transformation is orthogonal with the scaling $\sqrt{2/3}$ on the $\alpha\beta$ block and $1/\sqrt3$ on the zero-sequence line: its columns are orthonormal in $\mathbb{R}^3$, so it preserves the inner product.

### The Voltage and Current Multivectors

**Definition.** The **voltage multivector** is $v = v_0 + \vec v$ with $\vec v = v_\alpha e_1 + v_\beta e_2$, the scalar $v_0$ being the zero-sequence component and the vector the $\alpha\beta$ space vector; the **current multivector** is $i = i_0 + \vec i$ with $\vec i = i_\alpha e_1 + i_\beta e_2$.

**Theorem (the Clifford product).** With $e_1^2=e_2^2=1$ and $e_1e_2=-e_2e_1$,

$$
vi = p + \bigl(v_0\vec i + i_0\vec v\bigr) - q\,e_1e_2,\qquad
p = v_0i_0 + v_\alpha i_\alpha + v_\beta i_\beta,\qquad q = v_\beta i_\alpha - v_\alpha i_\beta .
$$

*Proof.* Expand $(v_0+\vec v)(i_0+\vec i)$: the scalar part is $v_0i_0+\vec v\cdot\vec i$; the vector part is $v_0\vec i + i_0\vec v$; the bivector part is the wedge $\vec v\wedge\vec i = (v_\alpha i_\beta - v_\beta i_\alpha)e_1e_2 = -q\,e_1e_2$.

**Definition.** The scalar part $p$ is the **instantaneous active power**, the coefficient $q$ is the **instantaneous reactive power**, and the pair is carried by the **power multivector** $S = vi$.

**Remark (the reading of the three parts).** The active power is the Euclidean inner product of the Clarke vectors, hence invariant by the proposition; the reactive power is the signed area of the pair $(v,i)$ in the $\alpha\beta$ plane, positive for a lagging current with the sign convention $q=v_\beta i_\alpha-v_\alpha i_\beta$; the vector part vanishes exactly when $v_0\vec i + i_0\vec v = 0$, which holds for a balanced system and, more generally, whenever the zero sequence is absent or one of the two zero-sequence components vanishes with the other's vector. The vector part is a **distortion** term and has no place in the two-component theory. The classical $p$–$q$ formulas $p=v_\alpha i_\alpha+v_\beta i_\beta$, $q=v_\beta i_\alpha-v_\alpha i_\beta$ of the $\alpha\beta$ frame are recovered from the Clifford product exactly when $v_0=i_0=0$: then the scalar part is $p$, the bivector coefficient is $q$ and the vector part vanishes.

## The Balanced Sinusoidal Case

**Proposition.** Let $v_a = \sqrt2\,V\cos\omega t$, $v_b = \sqrt2\,V\cos(\omega t-2\pi/3)$, $v_c = \sqrt2\,V\cos(\omega t+2\pi/3)$ and let $i$ be the same triple with the phase lag $\theta_{\mathrm{lag}}$ and the amplitude $\sqrt2\,I$. Then

$$
v_0 = i_0 = 0,\qquad v_\alpha = \sqrt3\,V\cos\omega t,\quad v_\beta = \sqrt3\,V\sin\omega t,
$$
$$
i_\alpha = \sqrt3\,I\cos(\omega t-\theta_{\mathrm{lag}}),\quad i_\beta = \sqrt3\,I\sin(\omega t-\theta_{\mathrm{lag}}),
$$
and the Clifford product is constant:

$$
\boxed{\;S = vi = P + Q\,J,\qquad J = -e_1e_2,\quad J^2 = -1,\qquad P = 3VI\cos\theta_{\mathrm{lag}},\quad Q = 3VI\sin\theta_{\mathrm{lag}}\;}.
$$

*Proof.* For the balanced triple $v_a+v_b+v_c=0$, so $v_\alpha = \sqrt{3/2}\,v_a$ and $v_\beta = \frac{1}{\sqrt2}(v_b-v_c)$; the two give the displayed components. Then $p = v_\alpha i_\alpha + v_\beta i_\beta = 3VI\cos\theta_{\mathrm{lag}}$ and $-q = v_\alpha i_\beta - v_\beta i_\alpha = -3VI\sin\theta_{\mathrm{lag}}$, by the addition formula for the cosine and the sine. The vector part vanishes because $v_0=i_0=0$, and $(vi)^2 = P^2 - Q^2 + 2PQJ$; the norm squared $P^2+Q^2 = 9V^2I^2$ is the square of the apparent power $3VI$.

**Remark (the power plane).** In the balanced case $S$ lies in the two-dimensional real algebra $\mathbb{R}\oplus\mathbb{R}J$ with $J^2=-1$, which is $\mathbb{C}$; $P$ is the active power, $Q$ the reactive power, $|S|=3VI$ the apparent power, and $P/|S|=\cos\theta_{\mathrm{lag}}$ the power factor. The plane is the complex plane of the complex power $3VI e^{J\theta_{\mathrm{lag}}}$ with $J$ in the place of the scalar imaginary.

## The Reduced-Biquaternion Display

### The Algebra

**Definition.** The **reduced biquaternion algebra** is $\mathbb{B}_{\mathrm{red}} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$, with basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$, the relations

$$
i^2 = -1,\qquad \vec u_{\mathrm r}^2 = -1,\qquad i\,\vec u_{\mathrm r} = \vec u_{\mathrm r}\,i,
$$

and the two idempotents $\Pi_{\mathrm{id},+} = \tfrac12(1+i\vec u_{\mathrm r})$, $\Pi_{\mathrm{id},-} = \tfrac12(1-i\vec u_{\mathrm r})$. A general element is $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ with $Q_t,Q_r\in\mathbb{C}$, and its idempotent coordinates are $Q_\pm = Q_t\mp i\,Q_r$.

### The Display Map

**Definition.** The **display** of the reactive-active plane is the linear isomorphism

$$
\mathcal{D}: \mathbb{R}\oplus\mathbb{R}J \longrightarrow \mathbb{R}\oplus\mathbb{R}\vec u_{\mathrm r},\qquad
\mathcal{D}(p + qJ) = p + q\,\vec u_{\mathrm r},\qquad J = -e_1e_2 .
$$

It is an isomorphism of algebras on this plane, because both imaginary units square to $-1$ and are inverted by the map.

**Theorem (the display of the balanced powers).** The balanced power multivector $S = P+QJ$ is displayed as

$$
\breve S = \mathcal{D}(S) = P + Q\,\vec u_{\mathrm r} = (P - iQ)\,\Pi_{\mathrm{id},+} + (P + iQ)\,\Pi_{\mathrm{id},-} .
$$

The two idempotent coordinates are the complex power and its conjugate: $S_+ = P-iQ$ and $S_- = P+iQ$. The reduced norm is

$$
\langle\breve S\rangle_{\mathrm{ts}} = P^2 + Q^2 = |S|^2 = (3VI)^2 ,
$$

the square of the apparent power, and the power factor is $P/\sqrt{\langle\breve S\rangle_{\mathrm{ts}}}$.

*Proof.* The idempotent coordinates of $Q_t + Q_r\vec u_{\mathrm r}$ are $Q_t\mp i Q_r$, which with $Q_t=P$, $Q_r=Q$ gives the two displayed complex numbers. The norm is $Q_t^2+Q_r^2 = P^2+Q^2$ by *Norm and Invertibility in the Algebra of the Reduced Biquaternions*.

**Remark (the zero-divisor guard).** The reduced biquaternion algebra has the two punctured idempotent lines as its zero divisors; the element $\breve S = P+Q\vec u_{\mathrm r}$ with real $P,Q$ is a zero divisor exactly when $P=Q=0$, the origin of the power plane. In the general complex case the two zero-divisor lines are $Q_+=Q_t-iQ_r=0$ and $Q_-=Q_t+iQ_r=0$; the reduced norm $P^2+Q^2$ decides before any division, and an element of the display is invertible exactly when the apparent power is non-zero.

### The Display of the Space Vectors

**Definition.** The **display of the space vector** $\vec v = v_\alpha e_1 + v_\beta e_2$ is $\breve v = v_\alpha + v_\beta\vec u_{\mathrm r}$, and the **starred conjugate** of a display is $\breve Q^\star = Q_t - Q_r\vec u_{\mathrm r}$ (the sign of the axis unit reversed, the scalar imaginary unchanged).

**Proposition.** With $\breve v = v_\alpha + v_\beta\vec u_{\mathrm r}$ and $\breve i = i_\alpha + i_\beta\vec u_{\mathrm r}$,

$$
\breve v\,\breve i^\star = p + q\,\vec u_{\mathrm r},
$$

where $p = v_\alpha i_\alpha + v_\beta i_\beta$ and $q = v_\beta i_\alpha - v_\alpha i_\beta$ are the active and reactive powers of the $\alpha\beta$ sector.

*Proof.* Multiply: $(v_\alpha+v_\beta\vec u_{\mathrm r})(i_\alpha-i_\beta\vec u_{\mathrm r}) = v_\alpha i_\alpha + v_\beta i_\beta + (v_\beta i_\alpha - v_\alpha i_\beta)\vec u_{\mathrm r}$ since $\vec u_{\mathrm r}^2=-1$.

**Remark (what the display drops).** The display is an isomorphism on the two-dimensional plane $\mathbb{R}\oplus\mathbb{R}J$ and a linear dictionary on the space vectors; it does not extend to an algebra isomorphism of the whole Clifford algebra, because $\mathbb{B}_{\mathrm{red}}$ is commutative and $\mathrm{Cl}_3$ is not. The zero-sequence scalar $v_0$ and the distortion vector $v_0\vec i+i_0\vec v$ have no place in the display: the scalar and the bivector of the Clifford product are the displayed pair, and the vector part is the part the display omits. A four-wire system with a zero sequence is therefore a Clifford object with a displayed $\alpha\beta$ part, and the zero-sequence power $p_0=v_0i_0$ is added to the scalar separately.

## The Calculus of the Display

**Proposition (linearity and products).** The display is linear, and for two elements of the plane $\mathcal{D}$ is multiplicative: $\mathcal{D}(S_1S_2) = \mathcal{D}(S_1)\mathcal{D}(S_2)$.

*Proof.* Both sides are bilinear in the coefficients and agree on the basis $1,J$ with $J^2=-1$ and $1,\vec u_{\mathrm r}$ with $\vec u_{\mathrm r}^2=-1$.

**Proposition (the average powers).** For periodic signals of period $T$, the averages of the displayed powers are the averages of the idempotent coordinates,

$$
\langle\breve S\rangle = \frac{1}{T}\int_0^T \breve S(t)\,\mathrm dt = \langle P\rangle + \langle Q\rangle\,\vec u_{\mathrm r},
$$

and the average apparent power is $\sqrt{\langle P\rangle^2+\langle Q\rangle^2}$ only when $P$ and $Q$ are constant; in general it is the average of the instantaneous $\sqrt{\langle\breve S\rangle_{\mathrm{ts}}}$, which is not the reduced norm of the average.

**Proposition (the compensating current).** In the $\alpha\beta$ plane, the current that carries the same instantaneous active power $p$ with zero reactive power and minimum norm is

$$
i_\alpha^\ast = \frac{v_\alpha p}{v_\alpha^2+v_\beta^2},\qquad i_\beta^\ast = \frac{v_\beta p}{v_\alpha^2+v_\beta^2},
$$

which is the unique solution of $v_\alpha i_\alpha^\ast + v_\beta i_\beta^\ast = p$, $v_\beta i_\alpha^\ast - v_\alpha i_\beta^\ast = 0$; in the display $\breve i^\ast = v^{-2}\,p\,\breve v$ with $v^2 = v_\alpha^2+v_\beta^2 = \langle\breve v\rangle_{\mathrm{ts}}$.

*Proof.* The two equations are the active and reactive powers; the matrix of the system is $\begin{pmatrix}v_\alpha & v_\beta\\ v_\beta & -v_\alpha\end{pmatrix}$ with determinant $-(v_\alpha^2+v_\beta^2)$; solving gives the displayed pair, and the reduced norm $\langle\breve v\rangle_{\mathrm{ts}}=v_\alpha^2+v_\beta^2$ is the determinant in absolute value. The division is the only division in the construction, and the zero-divisor criterion $v_\alpha^2+v_\beta^2\neq0$ is the condition that the voltage space vector is non-zero.

## The Arithmetic of the Display

The display of a pair $(p,q)$ is four real numbers, $P_t,Q_r$ in the scalar and axis coordinates or the two complex idempotent coordinates; the pair itself is two real numbers, so **the display is a dictionary, not a compression**: it stores the pair twice, once in each idempotent coordinate, and the conjugate in the two coordinates is the redundancy. The product $\breve v\breve i^\star$ costs four real multiplications and two additions in the basis $1,\vec u_{\mathrm r}$ — the product of two complex numbers with $\vec u_{\mathrm r}$ in the place of the imaginary unit — against the four real multiplications and two additions of the pair $(p,q)$ computed directly, and the Clifford product of the two multivectors costs the same in the $\alpha\beta$ sector plus the zero-sequence terms. **The display adds no arithmetic and no storage; it adds the algebra in which the pair is one element with a norm, an inverse and two idempotent coordinates.**

## Verification

The formulas were recomputed in floating point at four instants $\omega t = 0^\circ,30^\circ,60^\circ,90^\circ$ on a balanced system with the rms phase voltage $V=230$ V, the rms current $I=10$ A and the lag $\theta_{\mathrm{lag}}=30^\circ$ (peak voltage $325.2691193458119$ V, peak current $14.142135623730951$ A). The instantaneous active power was $5975.5752861126275$, $5975.5752861126275$, $5975.5752861126275$, $5975.575286112628$ W and the instantaneous reactive power $3449.9999999999995$, $3450.0000000000005$, $3449.9999999999986$, $3449.9999999999995$ var; the closed forms $3VI\cos\theta_{\mathrm{lag}} = 5975.5752861126275$ W and $3VI\sin\theta_{\mathrm{lag}} = 3450.0$ var; the apparent power $\sqrt{P^2+Q^2}=6900$ VA and the power factor $P/S = 0.8660254$. The zero-sequence components were at roundoff ($v_0\le 9.8\times10^{-14}$ V, $i_0\le 3.1\times10^{-15}$ A) and the vector part of $vi$ at most $2.8\times10^{-12}$.

For the unbalanced case the phase-$c$ current was opened: $i_a$, $i_b$ at $10$ A rms with the lag $30^\circ$, $i_c=0$. Then $i_0$ has the peak $8.164965809277263$ A and the rms $5.77350269189626$ A at the phase $-90^\circ$, the instantaneous active power is $5975.58$, $3983.72$, $1991.86$, $1991.86$ W at the four instants, the average active power is $3983.716857408418$ W, the reactive power rises to $4600$ var at $\omega t=30^\circ$ and the vector part of $vi$ reaches the magnitude $3252.69119345812$ at $\omega t=90^\circ$: the distortion term is not zero and the display carries the scalar and the bivector only.

## Summary

A three-phase system is the lattice of the Clarke transform: the scalar zero sequence $v_0$ and the space vector $\vec v = v_\alpha e_1+v_\beta e_2$ in $\mathrm{Cl}_3$. The Clifford product $vi$ has the scalar part $p=v_0i_0+v_\alpha i_\alpha+v_\beta i_\beta$ (the instantaneous active power), the bivector part $-q\,e_1e_2$ with $q=v_\beta i_\alpha-v_\alpha i_\beta$ (the instantaneous reactive power) and the vector part $v_0\vec i+i_0\vec v$ (the distortion). For a balanced sinusoidal system $v_0=i_0=0$ and $S=vi=P+QJ$ with $J=-e_1e_2$, $J^2=-1$, $P=3VI\cos\theta_{\mathrm{lag}}$, $Q=3VI\sin\theta_{\mathrm{lag}}$, $|S|=3VI$. The reduced-biquaternion display maps $J\mapsto\vec u_{\mathrm r}$ on this plane: $\breve S = P+Q\vec u_{\mathrm r}$, with idempotent coordinates $P\mp iQ$ and reduced norm $P^2+Q^2=|S|^2$. The space vectors display as $\breve v=v_\alpha+v_\beta\vec u_{\mathrm r}$ with $\breve v\breve i^\star=p+q\vec u_{\mathrm r}$. The display is an isomorphism of the power plane and a dictionary on the space vectors; it does not absorb the zero sequence or the distortion vector and it saves nothing in arithmetic or storage.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $v_0,v_\alpha,v_\beta$; $i_0,i_\alpha,i_\beta$ | The Clarke components of the voltage and current |
| $v=v_0+\vec v$, $i=i_0+\vec i$ | The voltage and current multivectors in $\mathrm{Cl}_3$ |
| $p=v_0i_0+v_\alpha i_\alpha+v_\beta i_\beta$ | The instantaneous active power |
| $q=v_\beta i_\alpha-v_\alpha i_\beta$ | The instantaneous reactive power |
| $J=-e_1e_2$ | The imaginary unit of the power plane, $J^2=-1$ |
| $\breve S=P+Q\vec u_{\mathrm r}$ | The reduced-biquaternion display of the balanced power |
| $S_\pm=P\mp iQ$ | The idempotent coordinates of the display |
| $\langle\breve S\rangle_{\mathrm{ts}}=P^2+Q^2$ | The reduced norm, the squared apparent power |

## Further Reading

- H. Akagi, E. H. Watanabe and M. Aredes, *Instantaneous Power Theory and Applications to Power Conditioning*, Wiley–IEEE Press, 2007. The $p$–$q$ theory and the Clarke components.
- H. Akagi, Y. Kanazawa and A. Nabae, "Instantaneous reactive power compensators comprising switching devices without energy storage components", *IEEE Transactions on Industry Applications* **IA-20** (1984) 625–630. The original instantaneous $p$–$q$ theory.
- T. Menti, Th. Zacharias and J. Milias-Argitis, "Geometric algebra description of the instantaneous power in three-phase systems", *IEEE Transactions on Circuits and Systems I* **56** (2009) 2749–2758. The Clifford-algebra power multivector.
- S.-C. Pei, J.-H. Chang, J.-J. Ding and M.-Y. Chen, "Eigenvalues and singular value decompositions of reduced quaternion matrices", *IEEE Transactions on Circuits and Systems I* **55** (2008) 2673–2685. The reduced biquaternion algebra and the two idempotent coordinates.
- A. M. D. Fernandes and J. B. M. Almeida, "The Clifford algebra of the power in three-phase systems", *Mathematical Problems in Engineering* (2012) 1–18. The power multivector and the zero-sequence terms.
- S. Chattopadhyay, M. Mitra and S. Sengupta, *Electric Power Quality*, Springer, 2011. The power factor and the apparent power conventions used here.
