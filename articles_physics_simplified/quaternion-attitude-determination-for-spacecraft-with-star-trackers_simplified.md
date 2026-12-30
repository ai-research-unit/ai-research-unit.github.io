# __Quaternion Attitude Determination for Spacecraft with Star Trackers (simplified)__

----> <a href="../articles_physics/quaternion-attitude-determination-for-spacecraft-with-star-trackers.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Wahba problem of finding the rotation that carries the catalogue star directions $r_i$ to the measured body directions $b_i$ is solved by one unit quaternion: the cost is $\sum_i w_i - \tilde q^{\mathsf T}K\tilde q$ with a symmetric $4\times4$ Davenport matrix $K$ built from the attitude-profile matrix $B=\sum_i w_i b_ir_i^{\mathsf T}$, and the optimal rotation is the unit eigenvector of the largest eigenvalue of $K$; QUEST replaces the eigenproblem by a quartic root, TRIAD solves two vectors in closed form, and the accuracy is $\sigma^2J^{-1}$ with the information matrix $J=\sum_i w_i(\mathrm I-b_ib_i^{\mathsf T})$.

**Symbols:** $r_i$, $b_i$ the unit inertial and measured body directions, $w_i>0$ the weights, $m$ the number of stars; $R\in SO(3)$ the rotation; $B=\sum_i w_i b_ir_i^{\mathsf T}$ the attitude-profile matrix; $\sigma=\operatorname{tr}B$; $S=B+B^{\mathsf T}$; $z=\sum_i w_i(r_i\times b_i)$; $K=\begin{pmatrix}\sigma & z^{\mathsf T}\\ z & S-\sigma\mathrm I\end{pmatrix}$ the Davenport matrix; $\tilde q=q_0+\vec q$ the unit quaternion; $\eta_{\max}$ the largest eigenvalue of $K$; $J$ the information matrix; $\sigma_h$ the per-direction noise (avoiding the clash with $\sigma=\operatorname{tr}B$).

## The Load-Bearing Ideas

### 1. Wahba's cost is a linear function of the profile matrix

With unit vectors, $\lVert b_i-Rr_i\rVert^2=2-2b_i^{\mathsf T}Rr_i$, so $L(R)=\sum_i w_i-\operatorname{tr}(RB)$ and the minimiser maximises $\operatorname{tr}(RB)$. The estimator sees the stars only through the nine numbers of $B$ and the three of $z$; the data enter through $B$, not through the quaternion.

### 2. The quaternion form is a symmetric $4\times4$ eigenproblem

For the unit quaternion $\tilde q$ of $R$, $\operatorname{tr}(R(\tilde q)B)=\tilde q^{\mathsf T}K\tilde q$; on the unit sphere the maximum is the largest eigenvalue $\eta_{\max}$ and the eigenvector is the attitude. For exact data $\eta_{\max}=\sum_i w_i$ and $L=0$. The characteristic polynomial of $K$ is $\det(\eta\mathrm I-K)=\eta^4-(|z|^2+\operatorname{tr}B^2+\operatorname{tr}B^{\mathsf T}B)\eta^2-(\det S+z^{\mathsf T}Sz)\eta+\det K$; QUEST finds its largest root by Newton iteration and extracts the eigenvector from the adjugate of $K-\eta_{\max}\mathrm I$. The sign $\pm \tilde q$ is the double cover, fixed by $q_0\ge0$.

### 3. TRIAD and its limit

For two non-collinear pairs, $t_1=r_1$, $t_3=(r_1\times r_2)/\lVert r_1\times r_2\rVert$, $t_2=t_3\times t_1$, and $s_1=b_1$, $s_3=(b_1\times b_2)/\lVert b_1\times b_2\rVert$, $s_2=s_3\times s_1$, give $R=s_1t_1^{\mathsf T}+s_2t_2^{\mathsf T}+s_3t_3^{\mathsf T}$ and the quaternion from the matrix; it is singular for collinear stars and has no residual to check.

### 4. The accuracy is the information matrix, not the algebra

For isotropic tangent noise of variance $\sigma_h^2$ per direction, $\delta b_i=\delta\omega\times b_i$, the information for the three components of the rotation error is $J=\sum_i w_i(\mathrm I-b_ib_i^{\mathsf T})$ and $P=\sigma_h^2J^{-1}$. Directions sharing a line do not constrain the rotation about it; the estimator is only as informative as the spread of the stars.

### 5. The arithmetic and the baseline

Assembly costs $9$ multiplications per star for $B$ and $3$ for $z$; the fixed-size problem is a symmetric $4\times4$ eigenproblem (or a quartic root and an adjugate) against the $3\times3$ SVD of $B$ with the determinant correction $R=U\operatorname{diag}(1,1,\det U\det V)V^{\mathsf T}$. Neither form changes the information; the quaternion form gives the rotation directly as a unit vector and is the carrier of the error state.

### 6. The worked example

With $r_1=(1,0,0)$, $r_2=(0,1,0)$, $r_3=(0,0,1)$, $r_4=(1,2,3)/\sqrt{14}$, unit weights and the true rotation of $60^\circ$ about $(1,1,1)/\sqrt3$, $\tilde q_{\mathrm{true}}=(0.8660254037844387,\,0.28867513459481287,\,0.28867513459481287,\,0.28867513459481287)$. The Davenport matrix has the eigenvalues $4$, $0$, $-2$, $-2$, the largest equal to $\sum_iw_i=4$; the eigenvector is $(0.8660254037844385,\,0.2886751345948128,\,0.28867513459481287,\,0.28867513459481303)$, differing from $\tilde q_{\mathrm{true}}$ by at most $2.2\times10^{-16}$, and the rotation residual is $6.1\times10^{-16}$. TRIAD on the first two stars gives a quaternion differing by at most $1.1\times10^{-16}$. The information matrix $J=4\mathrm I-\sum_i b_ib_i^{\mathsf T}$ has the eigenvalues $2,3,3$, $\operatorname{tr}(J^{-1})=7/6=1.1666666666666667$; at one arcsecond per star $\sigma_h=4.8481\times10^{-6}$ rad, the predicted rms attitude error is $5.24\times10^{-6}$ rad, $1.08$ arcsec.

## What the Article Does Not Claim

It does not claim the quaternion form changes the Wahba cost: Davenport, QUEST and the SVD route estimate the same rotation, and their estimates agree to the numbers above. It does not claim one star suffices or that collinear stars constrain the rotation about their line: the information matrix decides. It does not claim the estimator is robust: an outlier enters $B$, $\sigma$, $z$ linearly with no residual check. It does not claim the covariance is a property of the quaternion algebra: it is the information matrix of the measurement model. It does not claim the quaternion is a biquaternion, a reduced biquaternion or a dual quaternion: the carrier is $\mathbb{H}$.

## Five-Sentence Summary

1. Wahba's problem is $L(R)=\sum_iw_i-\operatorname{tr}(RB)$ with $B=\sum_iw_ib_ir_i^{\mathsf T}$, $\sigma=\operatorname{tr}B$ and $z=\sum_iw_i(r_i\times b_i)$.
2. In the unit quaternion the cost is $\tilde q^{\mathsf T}K\tilde q$ with the symmetric $4\times4$ Davenport matrix $K$; the optimum is the eigenvector of the largest eigenvalue, which for exact data equals $\sum_iw_i$.
3. QUEST finds the largest root of the quartic characteristic polynomial and extracts the eigenvector from the adjugate; TRIAD solves two non-collinear vectors in closed form.
4. The accuracy is $\sigma_h^2J^{-1}$ with $J=\sum_iw_i(\mathrm I-b_ib_i^{\mathsf T})$; for the four-star example $\operatorname{tr}(J^{-1})=7/6$ and the error is $1.08$ arcsec at one arcsecond per star.
5. The quaternion form buys the direct unit-vector rotation and the error-state carrier, and nothing in the information of the problem.

## One-Sentence Version

The Wahba attitude from star trackers is the eigenvector of the largest eigenvalue of the symmetric $4\times4$ Davenport matrix built from $B=\sum_iw_ib_ir_i^{\mathsf T}$, with QUEST the quartic and TRIAD the two-vector case, and the accuracy is the information matrix $J=\sum_iw_i(\mathrm I-b_ib_i^{\mathsf T})$.

## What This Simplification Omits

- The proofs of the cost identity, of the quadratic form, of the characteristic polynomial, of the covariance and of the TRIAD construction; the notation table and the further reading; the discussion of the filter fusing the tracker with the gyroscope.

Kept: the claim; the symbol list; the four algorithms' statements; every verification number: $\tilde q_{\mathrm{true}}$, the eigenvalue $4$, $0$, $-2$, $-2$, the component differences $2.2\times10^{-16}$ and $1.1\times10^{-16}$, the residual $6.1\times10^{-16}$, the $J$ eigenvalues $2,3,3$, $\operatorname{tr}(J^{-1})=7/6=1.1666666666666667$, $\sigma_h=4.8481\times10^{-6}$ rad, $5.24\times10^{-6}$ rad, $1.08$ arcsec.
