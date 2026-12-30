# __Quaternion Attitude Determination for Spacecraft with Star Trackers__

----> <a href="../articles_physics_simplified/quaternion-attitude-determination-for-spacecraft-with-star-trackers_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A star tracker photographs a patch of sky and returns the directions of the bright stars it sees in the frame of the spacecraft. A star catalogue supplies the corresponding directions in an inertial frame. The **attitude determination** problem is to find the rotation that carries the inertial directions to the measured ones, with the measurements noisy and the stars free of labelling errors. Wahba posed it in 1965 as a weighted least-squares problem on the sphere: minimize

$$
L(R) = \frac12\sum_{i=1}^{m} w_i\,\lVert b_i - R r_i\rVert^2 ,
$$

over the rotations $R\in SO(3)$, with $r_i$ the inertial unit vectors, $b_i$ the measured body unit vectors and $w_i>0$ the weights.

In this article the rotation is written as a **unit quaternion** $\tilde q = q_0 + \vec q\in\mathbb{H}$. The cost becomes a quadratic form $\tilde q^{\mathsf T} K \tilde q$ with $K$ a symmetric $4\times4$ matrix assembled from the data (Davenport's $K$-matrix), and the best rotation is the eigenvector of $K$ with the largest eigenvalue (Davenport's $\tilde q$-method). The five-parameter iteration of the quaternion form is the **QUEST** algorithm, and the closed form for two vectors is **TRIAD**. The rotation carrier is the quaternion algebra $\mathbb{H}$, not the biquaternion algebra $\mathbb{B}$, not the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}$ and not the dual quaternion algebra; the quaternion is a division algebra, so the eigenvector problem has no zero-divisor exception.

The attitude estimation by a gyroscope and an accelerometer is a different problem, that of *Quaternion Attitude Estimation and Strapdown Inertial Navigation*: there the attitude is propagated from the angular rate and corrected by an aiding sensor. Here the star tracker supplies the absolute attitude at an epoch and the gyroscope is an input to a filter that fuses the two, not the object of this article. The mathematics of the quaternion rotation and its double cover is from *Quaternion Rotations and Reflections* and *Biquaternion Rotations and Lorentz Transformations*.

## The Wahba Problem and Its Quaternion Form

### The Cost and the Attitude-Profile Matrix

**Definition.** The **attitude-profile matrix** of the measurements is

$$
B = \sum_{i=1}^{m} w_i\, b_i r_i^{\mathsf T}\in\mathbb{R}^{3\times3},\qquad \sigma = \operatorname{tr} B=\sum_{i=1}^{m}w_i\, b_i\cdot r_i .
$$

**Proposition (the cost in terms of the profile matrix).** For every rotation $R$,

$$
L(R) = \sum_{i=1}^{m} w_i - \operatorname{tr}(R B) ,
$$

so the minimizer of the Wahba cost is the maximizer of $\operatorname{tr}(RB)$ over $SO(3)$.

*Proof.* Expand $\lVert b_i - Rr_i\rVert^2 = 2 - 2\, b_i^{\mathsf T} R r_i$ because both vectors are unit: $\lVert b_i - R r_i\rVert^2 = \lVert b_i\rVert^2 + \lVert R r_i\rVert^2 - 2 b_i^{\mathsf T}R r_i = 2 - 2 b_i^{\mathsf T} R r_i$. Then $\sum w_i b_i^{\mathsf T} R r_i = \operatorname{tr}(R \sum w_i b_i r_i^{\mathsf T}) = \operatorname{tr}(R B)$.

### The Quaternion Quadratic Form

**Definition.** For the unit quaternion $\tilde q=q_0+q_1\vec e_x+q_2\vec e_y+q_3\vec e_z$ of the rotation $R$, the **Davenport matrix** is the symmetric $4\times4$ matrix

$$
K = \begin{pmatrix} \sigma & z^{\mathsf T}\\ z & B + B^{\mathsf T} - \sigma\mathrm I \end{pmatrix},\qquad z = \sum_{i=1}^{m} w_i\,(r_i\times b_i),
$$

with $\sigma=\operatorname{tr} B$ and $B+B^{\mathsf T}$ the symmetric part of the profile matrix.

**Theorem (the quaternion form of the Wahba problem).** For every unit quaternion $\tilde q$,

$$
\operatorname{tr}\bigl(R(\tilde q) B\bigr) = \tilde q^{\mathsf T} K \tilde q ,
$$

and therefore the optimal rotation is the rotation of the unit eigenvector of $K$ with the largest eigenvalue $\eta_{\max}$; the optimal value is $\eta_{\max}$, and $L(R_{\mathrm{opt}}) = \sum_i w_i - \eta_{\max}$.

*Proof.* Write $R(\tilde q)$ in the quadratic form $R_{ij}(\tilde q) = (q_0^2 - \vec q\cdot\vec q)\delta_{ij} + 2q_iq_j + 2q_0\digamma_{\mathrm{lev},ikj}q_k$ in the quaternion basis and collect the terms of $\operatorname{tr}(R(\tilde q)B) = \sum_{ij} R_{ij}(\tilde q) B_{ji}$. The terms even in $\tilde q$ give $\sigma q_0^2 + 2q_0\,\vec q\cdot z + \vec q^{\mathsf T}(B+B^{\mathsf T}-\sigma\mathrm I)\vec q$, and the odd terms are the antisymmetric part of $B$, which cancels in the trace against the symmetric indices; the sum is $\tilde q^{\mathsf T}K\tilde q$. On the sphere $\lVert \tilde q\rVert=1$, the quadratic form is bounded by its largest eigenvalue and is attained at the eigenvector.

**Remark (the value at the exact solution).** If the measurements are exact, $b_i = R r_i$ with $R=R(\tilde q_{\mathrm{true}})$, then $\tilde q_{\mathrm{true}}^{\mathsf T}K\tilde q_{\mathrm{true}} = \operatorname{tr}(B B^{\mathsf T})$... more simply, $\operatorname{tr}(R(\tilde q_{\mathrm{true}})B) = \sum_i w_i\, (Rr_i)\cdot(R r_i)$-type count gives $\sum_i w_i$. Hence $\eta_{\max} = \sum_i w_i$ and $L=0$: the largest eigenvalue is the total weight.

## The Two Algorithms

### Davenport's Eigenmethod

**Proposition.** Let $K$ be the Davenport matrix. Its largest eigenvalue $\eta_{\max}$ and a unit eigenvector $\tilde q$ of it solve the Wahba problem; the four eigenvalues are the roots of the quartic characteristic polynomial of $K$, and for exact data the largest is $\sum_i w_i$.

*Algorithm.* Assemble $B$, $\sigma$, $z$ and $K$ in $9$ multiplications per star plus the cross products; diagonalize the symmetric $4\times4$ matrix $K$; take the eigenvector of the largest eigenvalue; normalize and read the rotation from the quaternion. The sign $\pm \tilde q$ is the double cover and is fixed by the convention $q_0\ge0$.

### QUEST

**Proposition (the secular iteration).** With $S = B + B^{\mathsf T}$, the characteristic polynomial of $K$ is

$$
\det(\eta\mathrm I - K) = \eta^4 - \bigl(|z|^2 + \operatorname{tr}B^2 + \operatorname{tr}B^{\mathsf T}B\bigr)\eta^2 - \bigl(\det S + z^{\mathsf T}S z\bigr)\eta + \det K .
$$

The eigenvalues of $K$ are the roots of this quartic; the largest root is computed by Newton iteration (or by a bracketing secant), and the eigenvector is recovered from the adjugate of $K - \eta_{\max}\mathrm I$, without a full diagonalization.

*Proof.* Expand the determinant by the block structure of $K=\begin{pmatrix}\sigma & z^{\mathsf T}\\ z & A\end{pmatrix}$ with $A = S-\sigma\mathrm I$: the coefficient of $\eta^4$ is $1$; the coefficient of $\eta^3$ is $-\operatorname{tr}K = -(\sigma+\operatorname{tr}A) = 0$; the coefficient of $\eta^2$ is the sum of the principal $2\times2$ minors, $\sigma\operatorname{tr}A - |z|^2 + \bigl((\operatorname{tr}A)^2-\operatorname{tr}A^2\bigr)/2$, which with $\operatorname{tr}A=-\sigma$ and $\operatorname{tr}A^2 = \operatorname{tr}S^2-\sigma^2$ reduces to $-(|z|^2+\operatorname{tr}S^2/2) = -( |z|^2+\operatorname{tr}B^2+\operatorname{tr}B^{\mathsf T}B)$; the coefficient of $\eta$ is minus the sum of the principal $3\times3$ minors, which equals $-\bigl(\det S + z^{\mathsf T}S z\bigr)$; the constant term is $\det K$.

**Remark (the scope of QUEST).** The iteration replaces the symmetric eigenproblem by a scalar root-finding; the three coefficients displayed above cost a fixed number of multiplications of the entries of $B$ and $z$ and do not depend on the number of stars. **QUEST is the same estimator as Davenport's method, with a cheaper extraction of the eigenvector**; the information content is that of the Wahba problem.

### TRIAD

**Proposition (two vectors).** For two non-collinear pairs $(r_1,b_1)$ and $(r_2,b_2)$ the unique rotation is built from the orthonormal triads

$$
t_1 = r_1,\quad t_3 = \frac{r_1\times r_2}{\lVert r_1\times r_2\rVert},\quad t_2 = t_3\times t_1 ;
\qquad
s_1 = b_1,\quad s_3 = \frac{b_1\times b_2}{\lVert b_1\times b_2\rVert},\quad s_2 = s_3\times s_1 ,
$$

by the matrix $R = s_1 t_1^{\mathsf T} + s_2 t_2^{\mathsf T} + s_3 t_3^{\mathsf T}$; the quaternion is read from $R$ by

$$
q_0 = \tfrac12\sqrt{1+\operatorname{tr}R},\qquad
q_1 = \frac{R_{32}-R_{23}}{4q_0},\quad q_2 = \frac{R_{13}-R_{31}}{4q_0},\quad q_3 = \frac{R_{21}-R_{12}}{4q_0}.
$$

The construction is singular when $r_1$ and $r_2$ are collinear, where the cross-product direction is undefined; the two-vector solution has no redundancy and no residual to check.

*Proof.* Both triads are orthonormal frames; the matrix $R = \sum s_k t_k^{\mathsf T}$ maps $t_k$ to $s_k$ and is a rotation because both frames have the same handedness; the quaternion relations are the standard extraction from a rotation matrix.

## The Accuracy and the Arithmetics

### The Information Matrix

**Proposition (the small-angle covariance).** Let each measured direction carry the independent isotropic tangent noise of variance $\varsigma^2$, $b_i = R r_i + \digamma_{\mathrm{noi},i}$ with $\digamma_{\mathrm{noi},i}\perp b_i$. For a small attitude error $\delta\omega$ in the body frame the first-order measurement is $\delta b_i = \delta\omega\times b_i$, and the Fisher information of the three components is

$$
J = \sum_{i=1}^{m} w_i\bigl(\mathrm I - b_i b_i^{\mathsf T}\bigr),
$$

with the attitude covariance $P = \varsigma^2 J^{-1}$ on the tangent space. In particular, the variance of the rotation vector is $\varsigma^2\operatorname{tr}(J^{-1})$ and the redundancy of the star configuration is the spread of the measured directions: directions sharing a line do not constrain the rotation about it.

*Proof.* The measurement model linearised gives $\delta b_i = \delta\omega\times b_i = -[b_i]_\times\delta\omega$; the block of the Fisher information for one direction is $[b_i]_\times^{\mathsf T}[b_i]_\times = \lVert b_i\rVert^2\mathrm I - b_i b_i^{\mathsf T} = \mathrm I - b_i b_i^{\mathsf T}$; the sum is $J$.

### The Arithmetic Against the SVD Baseline

The baseline is the attitude-profile matrix $B = \sum w_i b_i r_i^{\mathsf T}$ (nine multiplications per star), followed by the singular value decomposition $B = U\Sigma V^{\mathsf T}$ and the rotation $R = U\operatorname{diag}(1,1,\det U\det V)V^{\mathsf T}$ (Kabsch/Umeyama), or the polar decomposition of $B$. Counts are of fixed-size objects independent of $m$:

| step | Davenport/QUEST | profile matrix + SVD |
|---|---|---|
| assembly | $9$ mults per star for $B$, plus $3$ per star for $z$ | $9$ mults per star for $B$ |
| fixed-size problem | symmetric $4\times4$ eigenproblem (or a quartic root plus a $3\times3$ solve) | $3\times3$ SVD (or polar decomposition) |
| output | eigenvector = the quaternion, $4$ numbers | $R=U\operatorname{diag}(1,1,\det U\det V)V^{\mathsf T}$, $9$ numbers |
| reflection handling | none: the eigenvector defines a rotation | the determinant correction |

Davenport's method composes $12$ multiplications per star against $9$ for the profile matrix; the fixed-size problem is a symmetric eigenproblem of order four against an SVD of order three. **Neither form changes the information of the Wahba problem**, and neither has an asymptotic advantage in the number of stars. The quaternion form gives the rotation directly as a unit vector, without the determinant correction, and it is the carrier on which the filter of the attitude propagates the error (a quaternion error state).

## The Worked Example

**The data.** The inertial directions are

$$
r_1=(1,0,0),\quad r_2=(0,1,0),\quad r_3=(0,0,1),\quad r_4=\frac{(1,2,3)}{\sqrt{14}},
$$

with unit weights $w_i=1$; the true attitude is the rotation by $60^\circ$ about $(1,1,1)/\sqrt3$,

$$
\tilde q_{\mathrm{true}} = \cos 30^\circ + \sin 30^\circ\,\frac{\vec e_x+\vec e_y+\vec e_z}{\sqrt3}
= \bigl(0.8660254037844387,\;0.28867513459481287,\;0.28867513459481287,\;0.28867513459481287\bigr),
$$

and the measured body directions are $b_i = R_{\mathrm{true}}r_i$.

**The eigenmethod.** The Davenport matrix has the eigenvalues $4$, $0$, $-2$, $-2$. The largest eigenvalue is $\eta_{\max}=4=\sum_i w_i$, as the exact-data statement requires; the unit eigenvector is

$$
\tilde q_{\mathrm{est}} = \bigl(0.8660254037844385,\;0.2886751345948128,\;0.28867513459481287,\;0.28867513459481303\bigr),
$$

whose components differ from $\tilde q_{\mathrm{true}}$ by at most $2.2\times10^{-16}$; the reconstructed rotation satisfies $\max_i\lVert R(\tilde q_{\mathrm{est}})r_i-b_i\rVert = 6.1\times10^{-16}$.

**TRIAD.** On the pair $(r_1,r_2)$ and its image, the triad construction gives

$$
q_{\mathrm{TRIAD}} = \bigl(0.8660254037844386,\;0.2886751345948129,\;0.2886751345948129,\;0.2886751345948129\bigr),
$$

differing from $\tilde q_{\mathrm{true}}$ by at most $1.1\times10^{-16}$; it ignores the third and fourth stars.

**The information matrix.** For this four-star configuration $J = 4\mathrm I - \sum_i b_i b_i^{\mathsf T}$ has the eigenvalues $2$, $3$, $3$ and $\operatorname{tr}(J^{-1}) = \tfrac72 = 1.1666666666666667$. With a star-tracker noise of one arcsecond per direction, $\varsigma = 4.8481\times10^{-6}$ rad, the predicted rms attitude error is $\sqrt{7/6}\,\varsigma = 5.24\times10^{-6}$ rad, that is $1.08$ arcsec.

## What the Quaternion Form Buys and What It Does Not

**The claim.** The quaternion parametrizes $SO(3)$ without a chart and without the determinant correction of the matrix route; the Wahba cost is a single quadratic form on the unit sphere $S^3$, so the estimator is one symmetric eigenproblem of order four and the double cover is the only ambiguity, resolved by the sign convention. The unit quaternion is a division-algebra object: no zero divisor and no exceptional surface appears in the solve. The same unit quaternion is the state of an error filter, so the determination and the subsequent propagation share one carrier.

**The non-claims.** The quaternion form does not change the Wahba cost: Davenport's method, QUEST and the SVD route estimate the same rotation from the same data, and their estimates agree to the roundoff shown above. It does not remove the need for at least two non-collinear directions: the information matrix is singular along a direction shared by all the stars. It does not make the estimator robust: a mislabelled star or an outlier enters $B$, $\sigma$ and $z$ linearly and moves the eigenvector without a residual check. It does not compute an uncertainty by itself: the covariance is the information matrix of the measurement model, not a property of the quaternion algebra. And the quaternion is $\mathbb{H}$: the biquaternion $\mathbb{B}$, the reduced biquaternion $\mathbb{B}_{\mathrm{red}}$ and the dual quaternion are different algebras and are not used here.

## Summary

The Wahba problem minimizes $L(R)=\sum_i w_i-\operatorname{tr}(RB)$ over $SO(3)$ with $B=\sum_i w_i b_i r_i^{\mathsf T}$, $\sigma=\operatorname{tr}B$ and $z=\sum_i w_i(r_i\times b_i)$. In the unit quaternion $\tilde q$ the cost is $\tilde q^{\mathsf T}K\tilde q$ with the Davenport matrix $K=\begin{pmatrix}\sigma & z^{\mathsf T}\\ z & B+B^{\mathsf T}-\sigma\mathrm I\end{pmatrix}$; the optimal rotation is the eigenvector of the largest eigenvalue, and for exact data that eigenvalue is $\sum_i w_i$. QUEST replaces the eigenproblem by a quartic root and an adjugate extraction; TRIAD solves two vectors in closed form with two orthonormal triads. The covariance is $\varsigma^2J^{-1}$ with $J=\sum_i w_i(\mathrm I-b_i b_i^{\mathsf T})$. The four-star example with the rotation of $60^\circ$ about $(1,1,1)/\sqrt3$ returns $\tilde q_{\mathrm{est}}$ to $2.2\times10^{-16}$, the rotation residual $6.1\times10^{-16}$, the TRIAD quaternion to $1.1\times10^{-16}$, the eigenvalues of $K$ equal to $4,0,-2,-2$, and $\operatorname{tr}(J^{-1})=7/6$ with the rms error $1.08$ arcsec at one arcsecond per star.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $r_i,b_i,w_i$ | Inertial direction, measured body direction, weight of star $i$ |
| $R\in SO(3)$ | The rotation from the inertial to the body frame |
| $B=\sum_i w_i b_i r_i^{\mathsf T}$ | The attitude-profile matrix |
| $\sigma=\operatorname{tr}B$, $z=\sum_i w_i(r_i\times b_i)$ | The scalar and vector invariants |
| $K$ | The symmetric Davenport matrix |
| $\tilde q=q_0+\vec q$ | The unit quaternion of the rotation |
| $\eta_{\max}$ | The largest eigenvalue of $K$ |
| $J=\sum_i w_i(\mathrm I-b_i b_i^{\mathsf T})$ | The information matrix of the attitude |
| $\varsigma$ | The per-direction tangent angle noise |

## Further Reading

- G. Wahba, "A least squares estimate of satellite attitude", *SIAM Review* **7** (1965) 409. The problem statement.
- P. Davenport, "A vector approach to the algebra of rotations with applications", NASA TN D-4696, 1968. The $K$-matrix and the quaternion eigenmethod.
- M. D. Shuster and S. D. Oh, "Three-axis attitude determination from vector observations", *Journal of Guidance and Control* **4** (1981) 70–77. QUEST and the TRIAD closed form.
- M. L. Psiaki, "Attitude-determination filtering via extended quaternion estimation", *Journal of Guidance, Control, and Dynamics* **23** (2000) 206–214. The quaternion error state and its filter.
- J. L. Crassidis and J. L. Junkins, *Optimal Estimation of Dynamic Systems*, 2nd ed., CRC Press, 2012. The Wahba problem, the covariance and the aiding filters.
- F. L. Markley and J. L. Crassidis, *Fundamentals of Spacecraft Attitude Determination and Control*, Springer, 2014. The star tracker model, the information matrix and the star catalogue conventions.
