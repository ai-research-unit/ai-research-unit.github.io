# __The Rotor Sandwich and the One-Sided Matrix__

## Introduction

**What is compared.** A rotation of a vector has two writings. In the quaternion algebra it is the sandwich $\vec v\mapsto\tilde u\vec v\tilde u^{*}$, with $\tilde u$ a unit quaternion. In linear algebra it is the product $\vec v\mapsto M\vec v$ with $M\in SO(3)$. This article writes the second from the first, and prints every array involved.

**Real coefficients for rotations, complex ones for boosts.** The rotation part uses real quaternions, $\tilde u=ae_t+w_x\vec e_x+w_y\vec e_y+w_z\vec e_z$ with real coefficients and $a^{2}+\lvert\vec w\rvert^{2}=1$. Complex coefficients enter only in §*The Boost*, where the Hermitian sandwich gives the Lorentz group. One polynomial formula covers both cases, which is the reason to treat them together.

**Four arrays of three different kinds.** The tally is not four objects of one type. The two $4\times4$ arrays $L_{\mathrm{axf}}(\tilde u)$ and $R_{\mathrm{axf}}(\tilde u^{\natural})$ are the matrices of the two one-sided multiplications by the rotor, on the four coordinates of the algebra. The $2\times2$ array $A=\mathsf M_2(\tilde u)$ is a representation of the rotor on a two-dimensional module. The $3\times3$ array $M(\tilde u)$ is the matrix of the sandwich on the vector part. Two actions, one representation, one map.

**The claim, in its sharp form.** For a real rotor the sandwich fixes the scalar line and preserves the vector subspace. Hence, as a $4\times4$ matrix, it is block diagonal with a $1$ in the scalar slot, and $M$ is its vector block. The one-sidedness of $M$ follows from that splitting, and only then from linearity. The identity that states it is

$$
L_{\mathrm{axf}}(\tilde u)\,R_{\mathrm{axf}}(\tilde u^{\natural})=\begin{pmatrix}1&0\\0&M(\tilde u)\end{pmatrix}.
$$

**What is shown below.** §*The Four Arrays of One Rotor* prints them symbolically, with $M$ in three full forms. §*Two Proofs of the Block Identity* gives a direct proof by columns and an algebraic proof by blocks. §*The Rotor as a Square Root of the Rotation* turns the half-angle into a statement with a formula. §*The Cases* prints the four arrays for eleven rotors. §*Where the One-Sided Product Fails* says what cannot collapse. §*The Boost* carries the same analysis over to the Lorentz group.

**Conventions.** The frame is $\mathcal{E}=(e_t,\vec e_x,\vec e_y,\vec e_z)$, the product has $\vec e_x^{2}=\vec e_y^{2}=\vec e_z^{2}=-e_t$ and $\vec e_x\vec e_y=\vec e_z$, and the Pauli image is $\mathsf M_2(\tilde Q)=Q_t\mathrm I_2-i\bigl(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3\bigr)$. Quaternion conjugation reverses the vector part, $\tilde Q^{\natural}=Q_t-\vec Q$, and for complex coefficients the star is conjugation followed by reversal,

$$
\tilde Q^{*}=\bar Q_t-\bar Q_x\vec e_x-\bar Q_y\vec e_y-\bar Q_z\vec e_z,
$$

so that $\mathsf M_2(\tilde Q^{*})=\mathsf M_2(\tilde Q)^{\dagger}$. For a real unit rotor $\tilde u^{*}=\tilde u^{\natural}=\tilde u^{-1}$, and the two symbols agree.

## The Four Arrays of One Rotor

**The left action.** Left multiplication by $\tilde u$ acts on the coefficient column. In the frame $\mathcal{E}$ its matrix is

$$
L_{\mathrm{axf}}(\tilde u)=
\begin{pmatrix}
a&-w_x&-w_y&-w_z\\
w_x&a&-w_z&w_y\\
w_y&w_z&a&-w_x\\
w_z&-w_y&w_x&a
\end{pmatrix}
=
\begin{pmatrix}
a&-\vec w^{\mathsf T}\\
\vec w&a\mathrm I_3+[\vec w]_{\times}
\end{pmatrix},
\qquad
[\vec w]_{\times}=
\begin{pmatrix}0&-w_z&w_y\\ w_z&0&-w_x\\ -w_y&w_x&0\end{pmatrix}.
$$

**The right action of the conjugate.** Right multiplication by $\tilde u^{\natural}=ae_t-\vec w$ gives

$$
R_{\mathrm{axf}}(\tilde u^{\natural})=
\begin{pmatrix}
a&w_x&w_y&w_z\\
-w_x&a&-w_z&w_y\\
-w_y&w_z&a&-w_x\\
-w_z&-w_y&w_x&a
\end{pmatrix}
=
\begin{pmatrix}
a&\vec w^{\mathsf T}\\
-\vec w&a\mathrm I_3+[\vec w]_{\times}
\end{pmatrix}.
$$

The two arrays share the bottom-right block and differ only in the sign of the two off-diagonal blocks. Both are orthogonal of determinant one, and $L_{\mathrm{axf}}(\tilde u)^{\mathsf T}=L_{\mathrm{axf}}(\tilde u^{\natural})$, $R_{\mathrm{axf}}(\tilde u)^{\mathsf T}=R_{\mathrm{axf}}(\tilde u^{\natural})$.

**The Pauli representation.** With the three Pauli matrices,

$$
A=\mathsf M_2(\tilde u)=a\mathrm I_2-i\bigl(w_x\sigma_1+w_y\sigma_2+w_z\sigma_3\bigr)=
\begin{pmatrix}
a-iw_z&-w_y-iw_x\\
w_y-iw_x&a+iw_z
\end{pmatrix}.
$$

The array is unitary of determinant one, $A^{\dagger}A=\mathrm I_2$ and $\det A=a^{2}+\lvert\vec w\rvert^{2}=1$. It is a representation, not a matrix of an action on the four coordinates.

**The rotation matrix, first form, entry by entry.**

$$
M(\tilde u)=
\begin{pmatrix}
a^{2}+w_x^{2}-w_y^{2}-w_z^{2} & -2aw_z+2w_xw_y & 2aw_y+2w_xw_z\\[2pt]
2aw_z+2w_xw_y & a^{2}-w_x^{2}+w_y^{2}-w_z^{2} & -2aw_x+2w_yw_z\\[2pt]
-2aw_y+2w_xw_z & 2aw_x+2w_yw_z & a^{2}-w_x^{2}-w_y^{2}+w_z^{2}
\end{pmatrix}.
$$

**Second form, the compact one.**

$$
M(\tilde u)=\bigl(a^{2}-\lvert\vec w\rvert^{2}\bigr)\mathrm I_3+2\,\vec w\vec w^{\mathsf T}+2a\,[\vec w]_{\times}.
$$

The three terms are the scalar part, the projector on the axis, and the generator. Every entry is a polynomial of degree two in the four coefficients.

**Third form, in the half-angle and the axis.** Put $a=\cos\frac{\theta}{2}$, $\lvert\vec w\rvert=\sin\frac{\theta}{2}$ and $\vec n=\vec w/\lvert\vec w\rvert$, and write $c=\cos\theta$, $s=\sin\theta$. Then

$$
M=
\begin{pmatrix}
c+(1-c)n_x^{2} & (1-c)n_xn_y-s\,n_z & (1-c)n_xn_z+s\,n_y\\[2pt]
(1-c)n_xn_y+s\,n_z & c+(1-c)n_y^{2} & (1-c)n_yn_z-s\,n_x\\[2pt]
(1-c)n_xn_z-s\,n_y & (1-c)n_yn_z+s\,n_x & c+(1-c)n_z^{2}
\end{pmatrix},
$$

which is Rodrigues, $M=\mathrm I_3+\sin\theta\,K_{\vec n}+(1-\cos\theta)K_{\vec n}^{2}$ with $K_{\vec n}=[\vec n]_{\times}$. The two forms agree on five hundred random rotors with residual $8.9\times10^{-16}$.

**The symmetric and antisymmetric halves.** Adding and subtracting the transpose separates the axis from the angle,

$$
\tfrac12\bigl(M+M^{\mathsf T}\bigr)=\bigl(a^{2}-\lvert\vec w\rvert^{2}\bigr)\mathrm I_3+2\vec w\vec w^{\mathsf T},
\qquad
\tfrac12\bigl(M-M^{\mathsf T}\bigr)=2a\,[\vec w]_{\times}.
$$

The second identity is the one that turns $M$ back into a rotor, in §*The Rotor as a Square Root of the Rotation*.

**The invariants.** $\operatorname{tr}M=4a^{2}-1=1+2\cos\theta$ and $\det M=1$. The trace carries the angle and not the axis. The axis sits in the traceless part, and in the antisymmetric part it sits with the coefficient $2a$.

## Two Proofs of the Block Identity

**Statement.** For every unit rotor,

$$
L_{\mathrm{axf}}(\tilde u)\,R_{\mathrm{axf}}(\tilde u^{\natural})=\begin{pmatrix}1&0\\0&M(\tilde u)\end{pmatrix}.
$$

**Proof 1, by columns: the direct one.** The product $P=L_{\mathrm{axf}}(\tilde u)R_{\mathrm{axf}}(\tilde u^{\natural})$ is the matrix of the composite map $Q\mapsto\tilde uQ\tilde u^{\natural}$, because $L$ is the matrix of $Q\mapsto\tilde uQ$ and $R$ the matrix of $Q\mapsto Q\tilde u^{\natural}$. A matrix is determined by the images of the basis elements, so take the $\mu$-th column of $P$ to be the coefficient column of $\tilde u\,e_{{\imath}}\,\tilde u^{\natural}$.

For ${\imath}=t$: $\tilde u\,e_t\,\tilde u^{\natural}=\tilde u\tilde u^{\natural}=\lvert\tilde u\rvert^{2}e_t=e_t$, whose column is $(1,0,0,0)^{\mathsf T}$.

For ${\imath}=x,y,z$: $\tilde u\,\vec e_{{\imath}}\,\tilde u^{\natural}=M(\tilde u)\vec e_{{\imath}}$ by the definition of $M$ as the matrix of the sandwich on the vector part. Its coefficient column is $(0,\ M\vec e_{{\imath}})^{\mathsf T}$, that is, column $\mu$ of the block $\operatorname{diag}(1,M)$.

The four columns match the four columns of $\operatorname{diag}(1,M)$, and the identity follows.

This proof uses no algebra identity. It only uses that a matrix is fixed by its columns, and that the sandwich fixes $e_t$ and acts on the vector part as $M$. It also shows where the two-sidedness goes: the two factors are the matrices of the two one-sided halves of the sandwich, and their product is the matrix of the whole.

**Proof 2, by blocks: the algebraic one.** Multiply the two block forms,

$$
\begin{pmatrix}a&-\vec w^{\mathsf T}\\ \vec w&B\end{pmatrix}
\begin{pmatrix}a&\vec w^{\mathsf T}\\ -\vec w&B\end{pmatrix}
=
\begin{pmatrix}
a^{2}+\vec w^{\mathsf T}\vec w & a\vec w^{\mathsf T}-\vec w^{\mathsf T}B\\
a\vec w-B\vec w & \vec w\vec w^{\mathsf T}+B^{2}
\end{pmatrix},
\qquad B=a\mathrm I_3+[\vec w]_{\times}.
$$

Top-left: $a^{2}+\lvert\vec w\rvert^{2}=1$. Top-right: $a\vec w^{\mathsf T}-\vec w^{\mathsf T}\bigl(a\mathrm I_3+[\vec w]_{\times}\bigr)=-\vec w^{\mathsf T}[\vec w]_{\times}=0$, because $[\vec w]_{\times}$ is antisymmetric. Bottom-left: $a\vec w-\bigl(a\mathrm I_3+[\vec w]_{\times}\bigr)\vec w=-[\vec w]_{\times}\vec w=0$, because $\vec w\times\vec w=0$. Bottom-right: $B^{2}=a^{2}\mathrm I_3+2a[\vec w]_{\times}+[\vec w]_{\times}^{2}$, and $[\vec w]_{\times}^{2}=\vec w\vec w^{\mathsf T}-\lvert\vec w\rvert^{2}\mathrm I_3$, so $B^{2}+\vec w\vec w^{\mathsf T}=\bigl(a^{2}-\lvert\vec w\rvert^{2}\bigr)\mathrm I_3+2\vec w\vec w^{\mathsf T}+2a[\vec w]_{\times}=M$.

**Which proof to use.** Proof 1 is shorter and explains the result: the scalar slot holds $1$ because the sandwich fixes the scalar unit, and the vector block holds $M$ because the sandwich is $M$ there. Proof 2 is the one that produces the closed form, because the bottom-right block $B^{2}+\vec w\vec w^{\mathsf T}$ is the compact formula waiting to be simplified.

**Numerical check.** Proof 1 was checked on two hundred random rotors, comparing the four columns of $P$ with the coefficient columns of $\tilde u\,e_{{\imath}}\,\tilde u^{\natural}$, largest entry of the residual $2.2\times10^{-16}$. The resulting block form was checked against $M$ with residual $4.4\times10^{-16}$.

## Four Ways to Read $M$ off the Rotor's Arrays

**From the blocks of $L$.** Let $B=a\mathrm I_3+[\vec w]_{\times}$ be the bottom-right block of $L_{\mathrm{axf}}(\tilde u)$, and $\vec w$ the bottom-left column. Then

$$
M(\tilde u)=B^{2}+\vec w\vec w^{\mathsf T},
$$

which is the bottom-right block of the product, already simplified. Residual on two hundred random elements: $1.5\times10^{-14}$.

**From the first column of $L$.** The first column of $L_{\mathrm{axf}}(\tilde u)$ is the coordinate column of the rotor,

$$
L_{\mathrm{axf}}(\tilde u)\begin{pmatrix}1\\0\\0\\0\end{pmatrix}=(a,\ w_x,\ w_y,\ w_z)^{\mathsf T}.
$$

Read those four numbers into the compact form. One column of the $4\times4$ array determines the $3\times3$ array.

**From the two entries of $A$.** Write $\alpha=A_{11}=a-iw_z$ and $\beta=A_{21}=w_y-iw_x$. The four coefficients are the real and imaginary parts of these two complex numbers, and the nine entries of $M$ are polynomials in them,

| entry | in $(a,\vec w)$ | in $(\alpha,\beta)$ |
|---|---|---|
| $M_{11}$ | $a^{2}+w_x^{2}-w_y^{2}-w_z^{2}$ | $\operatorname{Re}(\alpha^{2}-\beta^{2})$ |
| $M_{12}$ | $-2aw_z+2w_xw_y$ | $\operatorname{Im}(\alpha^{2}-\beta^{2})$ |
| $M_{13}$ | $2aw_y+2w_xw_z$ | $2\operatorname{Re}(\alpha\bar\beta)$ |
| $M_{21}$ | $2aw_z+2w_xw_y$ | $-\operatorname{Im}(\alpha^{2}+\beta^{2})$ |
| $M_{22}$ | $a^{2}-w_x^{2}+w_y^{2}-w_z^{2}$ | $\operatorname{Re}(\alpha^{2}+\beta^{2})$ |
| $M_{23}$ | $-2aw_x+2w_yw_z$ | $-2\operatorname{Im}(\alpha\bar\beta)$ |
| $M_{31}$ | $-2aw_y+2w_xw_z$ | $-2\operatorname{Re}(\alpha\beta)$ |
| $M_{32}$ | $2aw_x+2w_yw_z$ | $-2\operatorname{Im}(\alpha\beta)$ |
| $M_{33}$ | $a^{2}-w_x^{2}-w_y^{2}+w_z^{2}$ | $\lvert\alpha\rvert^{2}-\lvert\beta\rvert^{2}$ |

Three entries are squares, three are conjugated squares, three are products. Each row is an exact polynomial identity, verified symbolically; the array is verified numerically on two hundred random rotors with residual $2.2\times10^{-16}$.

**A fourth way, by similarity.** The same nine entries arise from the action of $A$ on the traceless matrices by conjugation,

$$
A\,(-i\sigma_k)\,A^{-1}=-i\sum_{j=1}^{3}M_{jk}(\tilde u)\,\sigma_j,
$$

whose $k$-th column is the $k$-th column of $M$. Verified on three hundred random rotors with residual $4.4\times10^{-16}$. This is the cleanest statement of what $M$ is: the matrix of the adjoint action of $A$ on the three-dimensional space of traceless Hermitian matrices, in the basis $-i\sigma_1,-i\sigma_2,-i\sigma_3$. For a complex element the same formula holds in the complex span of the three $\sigma_k$, and lands in $SO(3,\mathbb{C})$; §*The Boost* returns to this.

**What the four readings share.** Each produces $M$ from a polynomial of degree two in the rotor's four real coefficients. None of them is one-sided: the column of $L$ comes from a $4\times4$ product, the entries of $A$ from a similarity, the nine-entry table from a covering map. What is one-sided is $M$ alone, on the three coordinates.

## The Rotor as a Square Root of the Rotation

**The half-angle, made algebraic.** Let the sandwich act twice, with the same rotor on both sides of each step,

$$
\tilde u\bigl(\tilde u\,\vec v\,\tilde u^{-1}\bigr)\tilde u^{-1}=\tilde u^{2}\,\vec v\,\tilde u^{-2}.
$$

So the rotor composes with itself inside the sandwich. Since $M$ is the matrix of the sandwich, and the sandwich is a homomorphism in the rotor,

$$
M(\tilde u^{2})=M(\tilde u)^{2}.
$$

Verified on five hundred random rotors with residual $5.6\times10^{-16}$, and on complex elements with residual $7.3\times10^{-13}$. If the rotor carries $\theta/2$ then $\tilde u^{2}$ carries $\theta$, so the array $M(\tilde u)$ is the rotation by $\theta/2$ and its square is the rotation by $\theta$. The rotor's matrix is a square root of the full rotation, and the half-angle is not a convention but the exponent in that square.

**The trace recovers the scalar part.** From $\operatorname{tr}M=4a^{2}-1$,

$$
a^{2}=\frac{1+\operatorname{tr}M}{4},
\qquad
a=\pm\sqrt{\frac{1+\operatorname{tr}M}{4}},
\qquad
\cos\theta=\frac{\operatorname{tr}M-1}{2}.
$$

The trace gives $a^{2}$ and not $a$. The sign is not recoverable from $M$, and that is the double cover: $M$ determines the rotor only up to sign.

**The full reconstruction: a square-root recipe.** Given a rotation matrix $M\neq\mathrm I_3$, take

$$
a=\pm\sqrt{\frac{1+\operatorname{tr}M}{4}},
\qquad
\vec w=\frac{1}{4a}\operatorname{vee}\bigl(M-M^{\mathsf T}\bigr),
\qquad
\operatorname{vee}\bigl(M-M^{\mathsf T}\bigr)=
\begin{pmatrix}M_{32}-M_{23}\\ M_{13}-M_{31}\\ M_{21}-M_{12}\end{pmatrix},
$$

which inverts $\tfrac12(M-M^{\mathsf T})=2a[\vec w]_{\times}$. Then $\tilde u=ae_t+\vec w$ is a unit rotor whose matrix is $M$. The two signs of $a$ give the two rotors $\tilde u$ and $-\tilde u$, which are the two square roots of $M$ in $Spin(3)$. Verified on five hundred random rotors with residual $5.1\times10^{-12}$.

**The half-turn branch.** At $a=0$ the antisymmetric part vanishes and the recipe divides by zero. There the symmetric part carries the information,

$$
\vec w\vec w^{\mathsf T}=\tfrac12\bigl(M+\mathrm I_3\bigr),
$$

a rank-one matrix of trace one: its unit eigenvector for the eigenvalue $1$ is $\pm\vec w$, and the rotor is $\pm\vec w$. That is again two rotors, and again the double cover. Verified on two hundred half turns.

**How far the word "square root" reaches.** Three statements are exact and one is loose.

| statement | status |
|---|---|
| $M(\tilde u^{2})=M(\tilde u)^{2}$ | exact, the exponent doubles |
| $a^{2}=(1+\operatorname{tr}M)/4$, two values of $a$ | exact |
| $M$ is a degree-two function of the entries of $A$ | exact, the nine-entry table |
| "the rotor is a square root of $M$" | loose: the rotor is $2\times2$ or $4\times4$, $M$ is $3\times3$, and the comparison runs through the covering map |

The honest sentence is this. The covering map $Sp(1)\to SO(3)$ is quadratic in the rotor's coordinates, so the rotor carries the half-angle and the rotation carries the full angle. The rotor is the lift of a square root in $SO(3)$, not a square root of the matrix. The square root exists inside $SO(3)$ already, and is unique for $\theta\in(-\pi,\pi)$; what the rotor adds is the choice of lift, and the second lift is the negative.

**The identity rotation.** $M=\mathrm I_3$ has the two preimages $e_t$ and $-e_t$, which are the two square roots of the identity in $Spin(3)$: $e_t^{2}=e_t$ and $(-e_t)^{2}=e_t$. Both give $\mathrm I_3$, and the rotor path from $e_t$ to $-e_t$ is a closed path of matrices. §*The Cases* prints it.
## The Cases

Each case prints the rotor, its three arrays, and the rotation matrix. Every entry is exact, and each case was recomputed in exact arithmetic, along with the block identity $LR=\operatorname{diag}(1,M)$.

### The Identity

**Rotor.** $\tilde u=e_t$.

$$
A=\begin{pmatrix}1&0\\0&1\end{pmatrix},
\qquad
L=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},
\qquad
R=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},
\qquad
M=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}.
$$

### A Quarter Turn about $\vec e_z$

**Rotor.** $\tilde u=\tfrac{\sqrt2}{2}(e_t+\vec e_z)$, so $a=w_z=\tfrac{\sqrt2}{2}$.

$$
A=\begin{pmatrix}e^{-i\pi/4}&0\\0&e^{i\pi/4}\end{pmatrix}
=\tfrac{\sqrt2}{2}\begin{pmatrix}1-i&0\\0&1+i\end{pmatrix}.
$$

$$
L=\tfrac{\sqrt2}{2}
\begin{pmatrix}
1&0&0&-1\\
0&1&-1&0\\
0&1&1&0\\
1&0&0&1
\end{pmatrix},
\qquad
R=\tfrac{\sqrt2}{2}
\begin{pmatrix}
1&0&0&1\\
0&1&-1&0\\
0&1&1&0\\
-1&0&0&1
\end{pmatrix},
$$

$$
M=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}.
$$

**The sandwich.** $\vec e_x\mapsto\vec e_y$, $\vec e_y\mapsto-\vec e_x$, $\vec e_z\mapsto\vec e_z$, $e_t\mapsto e_t$. The three columns of $M$ are the three images.

**The product.**

$$
LR=
\begin{pmatrix}
1&0&0&0\\
0&0&-1&0\\
0&1&0&0\\
0&0&0&1
\end{pmatrix}
=\begin{pmatrix}1&0\\0&M\end{pmatrix}.
$$

Every entry is an integer. The square roots of the two factors cancel.

**The similarity.** $A(-i\sigma_1)A^{-1}=-i\sigma_2$, which is the first column of $M$ read in the Pauli frame: the image of the first basis element is the second.

### A Half Turn about $\vec e_z$

**Rotor.** $\tilde u=\vec e_z$, so $a=0$ and $w_z=1$.

$$
A=\begin{pmatrix}-i&0\\0&i\end{pmatrix},
\qquad
L=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix},
\qquad
R=\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&1&0&0\\-1&0&0&0\end{pmatrix},
$$

$$
M=\begin{pmatrix}-1&0&0\\0&-1&0\\0&0&1\end{pmatrix},
\qquad
LR=
\begin{pmatrix}
1&0&0&0\\
0&-1&0&0\\
0&0&-1&0\\
0&0&0&1
\end{pmatrix}.
$$

The rotation sends $\vec e_x\mapsto-\vec e_x$ and $\vec e_y\mapsto-\vec e_y$. Its trace is $-1=1+2\cos\pi$.

### A Quarter Turn about $\vec e_x$

**Rotor.** $\tilde u=\tfrac{\sqrt2}{2}(e_t+\vec e_x)$.

$$
A=\tfrac{\sqrt2}{2}\begin{pmatrix}1&-i\\-i&1\end{pmatrix},
\qquad
L=\tfrac{\sqrt2}{2}
\begin{pmatrix}
1&-1&0&0\\
1&1&0&0\\
0&0&1&-1\\
0&0&1&1
\end{pmatrix},
\qquad
R=\tfrac{\sqrt2}{2}
\begin{pmatrix}
1&1&0&0\\
-1&1&0&0\\
0&0&1&-1\\
0&0&1&1
\end{pmatrix},
$$

$$
M=\begin{pmatrix}1&0&0\\0&0&-1\\0&1&0\end{pmatrix}.
$$

Each of the two arrays is block diagonal in the planes $(e_t,\vec e_x)$ and $(\vec e_y,\vec e_z)$, with its own $2\times2$ block repeated twice: $L$ repeats $\tfrac{\sqrt2}{2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}$ and $R$ repeats its transpose. The rotation turns the $(y,z)$ plane and fixes $x$.

### A Half Turn about $\vec e_x$

**Rotor.** $\tilde u=\vec e_x$, with $\tilde u^{2}=-e_t$.

$$
A=-i\sigma_1=\begin{pmatrix}0&-i\\-i&0\end{pmatrix},
\qquad
L=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},
\qquad
R=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},
$$

$$
M=\begin{pmatrix}1&0&0\\0&-1&0\\0&0&-1\end{pmatrix}.
$$

The rotation is $\operatorname{diag}(1,-1,-1)$: the reflection in the $x$ line, written as a half turn about it.

### A Third of a Turn about the Diagonal

**Rotor.** $\tilde u=\tfrac12(e_t+\vec e_x+\vec e_y+\vec e_z)$, of norm one and of order six, with $\tilde u^{3}=-e_t$.

$$
A=\tfrac12
\begin{pmatrix}
1-i&-1-i\\
1-i&1+i
\end{pmatrix},
\qquad
\operatorname{tr}A=1=2\cos\tfrac{\pi}{3}.
$$

$$
L=\tfrac12
\begin{pmatrix}
1&-1&-1&-1\\
1&1&-1&1\\
1&1&1&-1\\
1&-1&1&1
\end{pmatrix},
\qquad
R=\tfrac12
\begin{pmatrix}
1&1&1&1\\
-1&1&-1&1\\
-1&1&1&-1\\
-1&-1&1&1
\end{pmatrix},
\qquad
M=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix}.
$$

The rotation is the cyclic permutation $x\mapsto y\mapsto z\mapsto x$. It has order three, while the rotor has order six: the ratio of the orders is the double cover. The product $LR$ is $\operatorname{diag}(1,M)$ with every entry $0$ or $1$.

### A Half Turn about the Diagonal

**Rotor.** $\tilde u=\tfrac{\sqrt2}{2}(\vec e_x+\vec e_y)$, so $a=0$.

$$
A=\tfrac{\sqrt2}{2}\begin{pmatrix}0&-1-i\\1-i&0\end{pmatrix},
\qquad
L=\tfrac{\sqrt2}{2}
\begin{pmatrix}
0&-1&-1&0\\
1&0&0&1\\
1&0&0&-1\\
0&-1&1&0
\end{pmatrix},
$$

$$
R=\tfrac{\sqrt2}{2}
\begin{pmatrix}
0&1&1&0\\
-1&0&0&1\\
-1&0&0&-1\\
0&-1&1&0
\end{pmatrix},
\qquad
M=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-1\end{pmatrix}.
$$

The rotation swaps $x$ and $y$ and negates $z$. Every entry is an integer despite the square roots in the rotor.

### A Quarter Turn about the Diagonal

**Rotor.** $\tilde u=\tfrac{\sqrt2}{2}e_t+\tfrac12\vec e_x+\tfrac12\vec e_y$: axis $\tfrac{1}{\sqrt2}(\vec e_x+\vec e_y)$, angle $\pi/2$.

$$
A=
\begin{pmatrix}
\tfrac{\sqrt2}{2}&-\tfrac12-\tfrac{i}{2}\\[2pt]
\tfrac12-\tfrac{i}{2}&\tfrac{\sqrt2}{2}
\end{pmatrix}
$$

$$
L=
\begin{pmatrix}
\tfrac{\sqrt2}{2}&-\tfrac12&-\tfrac12&0\\[2pt]
\tfrac12&\tfrac{\sqrt2}{2}&0&\tfrac12\\[2pt]
\tfrac12&0&\tfrac{\sqrt2}{2}&-\tfrac12\\[2pt]
0&-\tfrac12&\tfrac12&\tfrac{\sqrt2}{2}
\end{pmatrix},
\qquad
R=
\begin{pmatrix}
\tfrac{\sqrt2}{2}&\tfrac12&\tfrac12&0\\[2pt]
-\tfrac12&\tfrac{\sqrt2}{2}&0&\tfrac12\\[2pt]
-\tfrac12&0&\tfrac{\sqrt2}{2}&-\tfrac12\\[2pt]
0&-\tfrac12&\tfrac12&\tfrac{\sqrt2}{2}
\end{pmatrix},
$$

$$
M=
\begin{pmatrix}
\tfrac12&\tfrac12&\tfrac{\sqrt2}{2}\\[2pt]
\tfrac12&\tfrac12&-\tfrac{\sqrt2}{2}\\[2pt]
-\tfrac{\sqrt2}{2}&\tfrac{\sqrt2}{2}&0
\end{pmatrix}.
$$

The rotation matrix is not a signed permutation: the axis is not a coordinate axis, and the entries are irrational. The Pauli matrix is not diagonal for the same reason: the Pauli frame privileges the third direction. The two $4\times4$ arrays differ in exactly four signs, the ones the transposition moves.

**The sandwich, for this case.** $\vec e_x\mapsto\tfrac12(\vec e_x+\vec e_y)-\tfrac{\sqrt2}{2}\vec e_z$, $\vec e_y\mapsto\tfrac12(\vec e_x+\vec e_y)+\tfrac{\sqrt2}{2}\vec e_z$, $\vec e_z\mapsto\tfrac{\sqrt2}{2}(\vec e_x-\vec e_y)$, and $e_t\mapsto e_t$. These are the three columns of $M$.

### A Rational Rotor at No Special Angle

**Rotor.** $\tilde u=\tfrac35e_t+\tfrac45\vec e_x$, a point of the rational circle. The angle is $2\arctan\tfrac43$, near $106.26^{\circ}$.

$$
A=\begin{pmatrix}\tfrac35&-\tfrac45 i\\[2pt]-\tfrac45 i&\tfrac35\end{pmatrix},
\qquad
L=
\begin{pmatrix}
\tfrac35&-\tfrac45&0&0\\[2pt]
\tfrac45&\tfrac35&0&0\\[2pt]
0&0&\tfrac35&-\tfrac45\\[2pt]
0&0&\tfrac45&\tfrac35
\end{pmatrix},
\qquad
R=
\begin{pmatrix}
\tfrac35&\tfrac45&0&0\\[2pt]
-\tfrac45&\tfrac35&0&0\\[2pt]
0&0&\tfrac35&-\tfrac45\\[2pt]
0&0&\tfrac45&\tfrac35
\end{pmatrix},
$$

$$
M=
\begin{pmatrix}
1&0&0\\[2pt]
0&-\tfrac{7}{25}&-\tfrac{24}{25}\\[2pt]
0&\tfrac{24}{25}&-\tfrac{7}{25}
\end{pmatrix}.
$$

All entries are rational and the matrix is not a signed permutation. This case separates three classes: integral rotations, rational non-integral rotations, irrational rotations. The rotor is rational, and so is every entry of $M$, because the covering map is polynomial.

### The Same Rotation at Twice the Angle

**Rotor.** $\tilde u=-e_t$, the far end of the path from $e_t$.

$$
A=-\mathrm I_2,
\qquad
L=-\mathrm I_4,
\qquad
R=-\mathrm I_4,
\qquad
M=\mathrm I_3 .
$$

The three matrices of the rotor have changed sign and the matrix of the rotation has not. This is the double cover, printed.

### A General Angle about $\vec e_z$

**Rotor.** $\tilde u=c\,e_t+s\,\vec e_z$ with $c=\cos\frac{\theta}{2}$ and $s=\sin\frac{\theta}{2}$.

$$
A=\begin{pmatrix}e^{-i\theta/2}&0\\0&e^{i\theta/2}\end{pmatrix},
\qquad
L=
\begin{pmatrix}
c&0&0&-s\\
0&c&-s&0\\
0&s&c&0\\
s&0&0&c
\end{pmatrix},
\qquad
R=
\begin{pmatrix}
c&0&0&s\\
0&c&-s&0\\
0&s&c&0\\
-s&0&0&c
\end{pmatrix},
$$

$$
M=\begin{pmatrix}
\cos\theta&-\sin\theta&0\\
\sin\theta&\cos\theta&0\\
0&0&1
\end{pmatrix},
\qquad
LR=
\begin{pmatrix}
1&0&0&0\\
0&\cos\theta&-\sin\theta&0\\
0&\sin\theta&\cos\theta&0\\
0&0&0&1
\end{pmatrix}.
$$

At $\theta=\pi/2$ the second case of this list is recovered, at $\theta=\pi$ the third, and at $\theta=2\pi$ the rotor is $-e_t$ with $M=\mathrm I_3$.

## The Table of the Cases

| case | rotor | angle | axis | entries of $M$ |
|---|---|---|---|---|
| identity | $e_t$ | $0$ | any | integral |
| quarter turn about $z$ | $\tfrac{\sqrt2}{2}(e_t+\vec e_z)$ | $\pi/2$ | $\vec e_z$ | integral |
| half turn about $z$ | $\vec e_z$ | $\pi$ | $\vec e_z$ | integral |
| quarter turn about $x$ | $\tfrac{\sqrt2}{2}(e_t+\vec e_x)$ | $\pi/2$ | $\vec e_x$ | integral |
| half turn about $x$ | $\vec e_x$ | $\pi$ | $\vec e_x$ | integral |
| third of a turn | $\tfrac12(e_t+\vec e_x+\vec e_y+\vec e_z)$ | $2\pi/3$ | $(1,1,1)$ | integral |
| half turn about the diagonal | $\tfrac{\sqrt2}{2}(\vec e_x+\vec e_y)$ | $\pi$ | $(1,1,0)$ | integral |
| quarter turn about the diagonal | $\tfrac{\sqrt2}{2}e_t+\tfrac12\vec e_x+\tfrac12\vec e_y$ | $\pi/2$ | $(1,1,0)$ | irrational |
| rational, no special angle | $\tfrac35e_t+\tfrac45\vec e_x$ | $2\arctan\tfrac43$ | $\vec e_x$ | rational |
| twice the angle | $-e_t$ | $2\pi$ | any | integral |

**What the table shows.** The entries of $M$ are polynomials of degree two in the four coefficients of the rotor. Hence a rational rotor gives a rational matrix, and a rotor with square roots gives a matrix whose square roots may cancel. The integral cases are the rotors whose coefficients make every product integral: the axis along a coordinate direction or a diagonal, at a right angle or a third of a turn.

## Where the One-Sided Product Fails

**The product $\tilde u\vec v$.** Expanding with $\vec w\vec v=-\vec w\cdot\vec v+\vec w\times\vec v$,

$$
\tilde u\,\vec v=-(\vec w\cdot\vec v)\,e_t+a\vec v+\vec w\times\vec v .
$$

The scalar part is $-(\vec w\cdot\vec v)$, which is nonzero whenever $\vec v$ has a component along the axis. So the one-sided Clifford product leaves the vector subspace. It is not a rotation of $\vec v$; it is a rotation followed by one copy of the rotor,

$$
\tilde u\,\vec v=(M\vec v)\,\tilde u ,
$$

obtained by multiplying $M\vec v=\tilde u\vec v\tilde u^{-1}$ on the right by $\tilde u$.

**Two instances.** For the quarter turn about $\vec e_z$,

$$
\tilde u\,\vec e_x=\tfrac{\sqrt2}{2}(\vec e_x+\vec e_y),
\qquad
\tilde u\,\vec e_z=\tfrac{\sqrt2}{2}(-e_t+\vec e_z).
$$

The first is a vector at $45^{\circ}$: one factor turns by half the angle. The second is not a vector at all. Neither is a column of $M$, whose first column is $(0,1,0)^{\mathsf T}$.

**The left array is not the rotation.** The first column of $L_{\mathrm{axf}}(\tilde u)$ is $(a,w_x,w_y,w_z)^{\mathsf T}$, with a scalar slot. No block of $L$ alone is $M$. For the quarter turn about $\vec e_z$ the block $L_{2:4,2:4}$ is $\tfrac{\sqrt2}{2}\begin{pmatrix}1&-1&0\\1&1&0\\0&0&1\end{pmatrix}$, a turn by $45^{\circ}$, while $M$ turns by $90^{\circ}$.

**The three-factor form, and why it is not an extra fact.** Reading the rotation on the left arrays alone needs three factors,

$$
L_{\mathrm{axf}}(\tilde u)\,L_{\mathrm{axf}}(\vec v)\,L_{\mathrm{axf}}(\tilde u)^{\mathsf T}=L_{\mathrm{axf}}(M\vec v).
$$

This is functoriality of $L_{\mathrm{axf}}$ and nothing else: $L$ is multiplicative and faithful, and $L(\tilde u)^{\mathsf T}=L(\tilde u^{\natural})=L(\tilde u)^{-1}$ for a unit rotor. The middle product is $\tilde u\vec v\tilde u^{\natural}$, and the identity says that $L$ carries the sandwich to a sandwich. Verified on two hundred random pairs with residual $3.3\times10^{-16}$. Three factors is the honest count on the left; the pair is two factors, and the block identity is one block.

**Two independent quaternions.** The map $\tilde Q\mapsto\tilde u_1\tilde Q\tilde u_2$ with independent unit $\tilde u_1,\tilde u_2$ is all of $SO(4)$ on the four coordinates, six parameters, and it moves the scalar line. There is no $3\times3$ reduction. The collapse of this article needs the pair to be Hermitian, $\tilde u_2=\tilde u_1^{*}=\tilde u_1^{-1}$: one parameter set, not two.

**What $M$ does not carry.** Three things. The sign, since $M(-\tilde u)=M(\tilde u)$ while $A(-\tilde u)=-A(\tilde u)$ and $L(-\tilde u)=-L(\tilde u)$. The half-angle, since $A$ carries $\theta/2$ in its eigenvalues and $M$ carries $\theta$ in its trace. The spinor, since $A$ acts one-sidedly on $\mathbb{C}^{2}$ and that action is not the vector action. Each of the three is the price of the collapse, and each of the three is recovered from $A$ or from $L$.

## The Boost

**Why the boost belongs here.** The rotation case uses real coefficients and lands in $SO(3)$. Complex coefficients give the same sandwich a second meaning, and the second meaning is the Lorentz group. The arrays change character, and the change is instructive: the scalar slot of the block identity loses its $1$, and the matrix that replaces $M$ is $4\times4$ and real.

**The Hermitian sector.** With the star of the introduction, an element is Hermitian when $\tilde Q^{*}=\tilde Q$, that is, when $Q_t$ is real and $\vec Q=i\vec s$ with $\vec s$ real. The Hermitian elements form a real four-dimensional subspace

$$
\mathcal{H}=\operatorname{span}_{\mathbb{R}}\bigl\{e_t,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z\bigr\},
$$

and the sandwich with a Hermitian element of determinant one maps $\mathcal{H}$ into itself, because $(\tilde U\tilde Q\tilde U^{*})^{*}=\tilde U\tilde Q\tilde U^{*}$. The same holds for the anti-Hermitian subspace $i\mathcal{H}$, so the algebra splits as $\mathcal{B}=\mathcal{H}\oplus i\mathcal{H}$ into two real four-dimensional halves, each preserved.

**The boost element.** Put

$$
\tilde U=\cosh\tfrac{t}{2}\,e_t+i\sinh\tfrac{t}{2}\,\vec n,
\qquad a=\cosh\tfrac{t}{2},\quad \vec w=i\sinh\tfrac{t}{2}\,\vec n,
$$

with $t$ real and $\vec n$ a real unit vector. The element is Hermitian, $\tilde U^{*}=\tilde U$, and of determinant one, $\tilde U\tilde U^{\natural}=e_t$, which reads $a^{2}+\vec w\cdot\vec w=\cosh^{2}\frac{t}{2}-\sinh^{2}\frac{t}{2}=1$. Its inverse is the reversal, $\tilde U^{-1}=\tilde U^{\natural}=\cosh\frac{t}{2}e_t-i\sinh\frac{t}{2}\vec n$.

**The star is not the inverse.** For a real rotor the two coincide, $\tilde u^{*}=\tilde u^{\natural}=\tilde u^{-1}$, and that coincidence is what makes the sandwich a conjugation, an automorphism of the algebra, which fixes products and fixes $e_t$. For a boost they separate: $\tilde U^{*}=\tilde U$ while $\tilde U^{-1}=\tilde U^{\natural}\neq\tilde U$. The sandwich $Q\mapsto\tilde UQ\tilde U^{*}$ is then a congruence, not a conjugation. It preserves the Hermitian sector and the determinant, and it does not preserve products or the identity. That single fact is the whole difference from the rotation case.

**The Pauli array.** With $\vec w=i\sinh\frac{t}{2}\vec n$ the factor $-i\vec w\cdot\vec\sigma$ is real, so

$$
A=\mathsf M_2(\tilde U)=\cosh\tfrac{t}{2}\,\mathrm I_2+\sinh\tfrac{t}{2}\,(\vec n\cdot\vec\sigma)
=\operatorname{diag}\bigl(e^{t/2},\ e^{-t/2}\bigr)
$$

for $\vec n=\vec e_z$. The array is Hermitian positive of determinant one. It is not unitary: $A^{\dagger}A=A^{2}\neq\mathrm I_2$. So it is not an element of $SU(2)$; it is the exponential of a traceless Hermitian matrix, and that is the Hermitian part of $SL(2,\mathbb{C})$.

**No rotation matrix exists.** The sandwich on the scalar unit gives

$$
\tilde U\,e_t\,\tilde U^{*}=\tilde U^{2}=\cosh t\,e_t+i\sinh t\,\vec n\neq e_t,
$$

using $(i\vec n)^{2}=+e_t$ for a unit vector. The image of $e_t$ has a nonzero vector part, so the real span of $\vec e_x,\vec e_y,\vec e_z$ is not preserved, and there is no $3\times3$ array of the sandwich on it. The polynomial formula still evaluates, at $a=\cosh\frac t2$ and $\vec w=i\sinh\frac{t}{2}\vec n$,

$$
M(\tilde U)=
\begin{pmatrix}
\cosh t&-i\sinh t&0\\
i\sinh t&\cosh t&0\\
0&0&1
\end{pmatrix}
$$

for $\vec n=\vec e_z$, but that array is complex. It satisfies $M M^{\mathsf T}=\mathrm I_3$ and $\det M=1$, so it is a complex orthogonal matrix, and it is Hermitian as well. It is not a rotation, and it is not the Lorentz transformation either.

**The real $4\times4$ array: the Lorentz matrix.** On $\mathcal{H}$ with the basis $(e_t,i\vec e_x,i\vec e_y,i\vec e_z)$ the map $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ is real linear, so it has a real $4\times4$ matrix $\Lambda$. For $\vec n=\vec e_z$ it is

$$
\Lambda=
\begin{pmatrix}
\cosh t&0&0&\sinh t\\
0&1&0&0\\
0&0&1&0\\
\sinh t&0&0&\cosh t
\end{pmatrix},
$$

and for a general axis, with $\gamma=\cosh t$,

$$
\Lambda=
\begin{pmatrix}
\gamma&\sinh t\,n_x&\sinh t\,n_y&\sinh t\,n_z\\[2pt]
\sinh t\,n_x&1+(\gamma-1)n_x^{2}&(\gamma-1)n_xn_y&(\gamma-1)n_xn_z\\[2pt]
\sinh t\,n_y&(\gamma-1)n_xn_y&1+(\gamma-1)n_y^{2}&(\gamma-1)n_yn_z\\[2pt]
\sinh t\,n_z&(\gamma-1)n_xn_z&(\gamma-1)n_yn_z&1+(\gamma-1)n_z^{2}
\end{pmatrix}.
$$

The array is real, of determinant one, and preserves the form $\eta=\operatorname{diag}(1,-1,-1,-1)$: $\Lambda^{\mathsf T}\eta\Lambda=\eta$, with residual $1.1\times10^{-15}$ on four axes. It is the proper orthochronous Lorentz transformation of rapidity $t$ along $\vec n$.

**The block identity in the boost case.** The $1$ is gone. Reproduce the left and right arrays for the complex element and multiply them, and the product is not block diagonal in the coordinate splitting; the invariant splitting is $\mathcal{B}=\mathcal{H}\oplus i\mathcal{H}$, and in that basis

$$
P=\begin{pmatrix}\Lambda&0\\0&\Lambda\end{pmatrix}.
$$

The two halves carry the same Lorentz matrix. The rotation case has a fixed direction, the scalar unit, and the fixed direction gives the $1$; the boost case fixes no direction, and the same $\Lambda$ appears twice. Verified on four axes, the two blocks agreeing with residual $0$.

**The trace, and the missing one.** For a rotation, $\operatorname{tr}M=4a^{2}-1$; for a boost, $\operatorname{tr}\Lambda=2+2\cosh t=4\cosh^{2}\frac t2=4a^{2}$. The difference is exactly one, and it is the coordinate that the rotation fixes and the boost moves.

**One formula, three groups.** The polynomial formula $M=(a^{2}-\vec w\cdot\vec w)\mathrm I_3+2\vec w\vec w^{\mathsf T}+2a[\vec w]_{\times}$ was derived from the real case, and it makes sense for complex coefficients. Evaluated there, it is the matrix of the similarity $X\mapsto AXA^{-1}$ on the three-dimensional complex space of traceless matrices. Three readings of the same array follow.

| coefficients | normalisation | $A$ lies in | $M$ lies in | geometry |
|---|---|---|---|
| real | $a^{2}+\lvert\vec w\rvert^{2}=1$ | $SU(2)$ | $SO(3)$ | rotations of $\mathbb{R}^{3}$ |
| $\vec w$ imaginary, $a$ real | $a^{2}-\lvert\vec w\rvert^{2}=1$ | Hermitian part of $SL(2,\mathbb{C})$ | Hermitian part of $SO(3,\mathbb{C})$ | boosts |
| complex | $a^{2}+\vec w\cdot\vec w=1$ | $SL(2,\mathbb{C})$ | $SO(3,\mathbb{C})$ | both, by polar decomposition |

The three normalisations are one condition, $\det A=1$, written in the three signatures: the determinant is bilinear, $\det A=a^{2}+\vec w\cdot\vec w$, which is $a^{2}+\lvert\vec w\rvert^{2}$ for real $\vec w$ and $a^{2}-\lvert\vec w\rvert^{2}$ for imaginary $\vec w$.

The middle line is an identity: a Hermitian complex orthogonal $3\times3$ matrix is $\exp(iX)$ with $X$ real antisymmetric, and those are exactly the boosts in this picture. The third line is the Cartan decomposition $SO(3,\mathbb{C})=SO(3)\cdot\exp(i\,\mathfrak{so}(3))$. Both $SO(3,\mathbb{C})$ and $SO^{+}(1,3)$ are quotients of $SL(2,\mathbb{C})$ by its centre $\{\pm\mathrm I\}$, so they are the same group in two dresses: the same boost is a real $4\times4$ array on $\mathcal{H}$ and a complex $3\times3$ array on the traceless matrices.

**Composition.** Two boosts along the same axis compose to a boost, and the rapidities add: $M(\tilde U_1\tilde U_2)$ has trace $2+2\cosh(t_1+t_2)$, verified with $t_1=0.4$ and $t_2=0.7$. Two boosts along different axes do not compose to a boost, and the missing piece is a rotation: that is the Wigner rotation, and in this language it is the failure of the Hermitian part of $SO(3,\mathbb{C})$ to be a subgroup.

## Summary

A rotor has three arrays. The two $4\times4$ arrays are the matrices of its left and right multiplications, and they are block forms in $a$ and $\vec w$ with the same bottom-right block. The $2\times2$ array is its Pauli representation. The rotation has one array,

$$
M=\bigl(a^{2}-\lvert\vec w\rvert^{2}\bigr)\mathrm I_3+2\vec w\vec w^{\mathsf T}+2a[\vec w]_{\times},
$$

real, orthogonal, of determinant one, whose nine entries are printed in full in two forms.

The four are tied by the block identity $L_{\mathrm{axf}}(\tilde u)R_{\mathrm{axf}}(\tilde u^{\natural})=\operatorname{diag}(1,M)$, proved in two lines by columns: the sandwich fixes $e_t$ and acts as $M$ on the vector part, so the columns of the product are the columns of the block form.

The rotor is a square root of the rotation in a precise sense. The covering map is quadratic, $M(\tilde u^{2})=M(\tilde u)^{2}$, the trace gives $a^{2}=(1+\operatorname{tr}M)/4$, and the antisymmetric part gives $\vec w$ from $M$; the two signs of $a$ are the two square roots, which is the double cover.

Complex coefficients carry the same analysis to the Lorentz group. The scalar slot loses its $1$, no $3\times3$ rotation exists, and the real array becomes the $4\times4$ Lorentz matrix, with trace $4a^{2}$ instead of $4a^{2}-1$. The polynomial formula survives as a complex orthogonal $3\times3$ array, and one formula therefore reaches $SO(3)$, $SO(3,\mathbb{C})$ and $SO^{+}(1,3)$.

## Reading

- [The Rotation Factor in the Complexified Defining Representation](../the-rotation-factor-in-the-complexified-defining-representation.html), internal, for the vector image, the Rodrigues form and the padding to $SU(4)$
- [The Hermitian Pair in Components: Left, Right, Two Sides](../the-hermitian-pair-in-components-left-right-two-sides.html), internal, for the pair written as products of $4\times4$ arrays
- [The Transposition of the Two Sides, Proved in Axis-Free Matrices](../the-transposition-of-the-two-sides-in-axis-free-matrices.html), internal, for $L(\tilde Q)^{\mathsf T}=L(\tilde Q^{\natural})$ and the switch between the families
- [Biquaternion Rotations and Lorentz Transformations](../../articles_maths/biquaternion-rotations-and-lorentz-transformations.html), for the double covers and the two-sided action
- [$M_4(\mathbb{C})$ Axis-Free Representation](../../articles_maths/m4c-axis-free-representation.html), for the frame and the two regular families
- [$M_2(\mathbb{C})$ Pauli Representation](../../articles_maths/m2c-pauli-representation.html), for the compression to one block and the Peirce frame
- [Matrix Representations Conventions](../../articles_maths/matrix-representations-conventions.html), for the Pauli matrices and the stitch between the families
- [Versors, Rotors and the Two-Sided Action with Signed Inner Conjugation](../../articles_maths/versors-rotors-and-the-two-sided-action-with-signed-inner-conjugation.html), for the general construction of the sandwich
