# __Worked Cases for $\mathrm{SU}(2)$ inside the Endomorphisms of the Biquaternion Algebra__

## Introduction

**Purpose.** *The Meaning of $\mathrm{SU}(2)$ in the Endomorphisms of the Biquaternion Algebra* states the three copies, proves the brackets and the lengths, and identifies the group with the rotor of a spatial dimension. This note does the opposite. It takes one rotor at a time, writes its arrays, and computes what it does to biquaternions. Every number below was produced by exact algebra on the sixteen Conway words and checked in floating point; the residuals are collected at the end.

**The carrier.** $\mathbb{B}$ has basis $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_x\vec e_y=\vec e_z$, $\vec e_y\vec e_z=\vec e_x$, $\vec e_z\vec e_x=\vec e_y$ and $\vec e_k^{2}=-e_t$. An element is a column $\tilde Q=(Q_t,Q_x,Q_y,Q_z)$ of four complex numbers. The multiplicative norm is $N(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=\det M(\tilde Q)$, of signature $(2,2)$; the definite form is $\langle\tilde Q\rangle_{*}=|Q_t|^{2}+|Q_x|^{2}+|Q_y|^{2}+|Q_z|^{2}=\mathrm{Sc}(\tilde Q\tilde Q^{*})$.

**The group.** Here $\mathrm{SU}(2)$ is the set of elements with $u^{*}u=e_t$, of the shape

$$
\tilde u=\cos\tfrac{\theta_{\mathrm{axr}}}{2}\,e_t+\sin\tfrac{\theta_{\mathrm{axr}}}{2}\,\vec n,\qquad \vec n\ \text{a real unit vector},\quad \theta_{\mathrm{axr}}\in\mathbb{R},
$$

and it enters the operators at three addresses: the left multiplication $L_{\tilde u}$, the right multiplication $R_{\tilde u}$, and the conjugation $\mathrm{Ad}_{\tilde u}=L_{\tilde u}R_{\tilde u^{-1}}$. The three are one group and three operators.

**Four arrays, one element.** Every case below reads whichever of the four carries the information it needs.

| array | size | what it is |
|---|---|---|
| $L_{\mathrm{axf}}(\tilde u)$ | $4\times4$ complex | left multiplication in the coefficient basis, columns $\tilde u e_{\jmath}$ |
| $\mathrm{Ad}_{\tilde u}$ | $4\times4$ real | the conjugation, $\operatorname{diag}(1,R)$ with $R$ the rotation |
| $\mathsf A(\vec n)=[\vec n]_{\times}$ | $3\times3$ real | the **axial matrix** of the axis, the only non-scalar block of $L$ |
| $M_2(\tilde u)$ | $2\times2$ complex | the element as a matrix, with $M(e_t)=\mathrm I_2$, $M(\vec e_k)=-i\sigma_k$ |

The Conway array is the fifth reading: the coefficients $c_{{\imath}{\jmath}}$ in $\mathrm{Ad}_{\tilde u}=\sum c_{{\imath}{\jmath}}e_{\imath}[\,]e_{\jmath}$, of rank the length $\ell$. The first two arrays are different matrices of related operators; the third is the block that makes the rotation; the fourth is the element itself. **A matrix carries no tilde**: the array is $L_{\mathrm{axf}}(\tilde u)$, the operator is $L_{\tilde u}$.

**The cases at a glance.**

| case | element | what it establishes |
|---|---|---|
| $0$ | $u=\tfrac{1}{\sqrt2}(e_t+\vec e_z)$ | the four arrays of one element, and one length |
| 1 | a general $\tilde u$ | the axial matrix is the whole of the rotor's display |
| 2 | any $\tilde u$ on a general $\tilde Q$ | the left, the right and the conjugated action |
| 3 | $e_t$, $-e_t$, $iu$ | the kernels of the three addresses |
| 4 | $\vec e_x,\vec e_y,\vec e_z$ | half-turns, length one, and the multiplication table |
| 5 | $\cos\tfrac{\theta_{\mathrm{axr}}}{2}+\sin\tfrac{\theta_{\mathrm{axr}}}{2}\vec n$ | Rodrigues, and the two angles $\tfrac{\theta_{\mathrm{axr}}}{2}$ and $\theta_{\mathrm{axr}}$ |
| 6 | $\theta_{\mathrm{axr}}=2\pi$, $\theta_{\mathrm{axr}}=4\pi$ | the full turn, seen as a minus sign on $L$ |
| 7 | $\tfrac12(e_t+\vec e_x+\vec e_y+\vec e_z)$ | an order-three rotation and an order-six display |
| 8 | the twenty-four unit quaternions | twenty-four displays, twelve conjugations |
| 9 | any $\tilde u$ in the Peirce frame | the half angle is diagonal there, and $M_2$ is the left copy |
| 10 | particular biquaternions | what the three actions do, row by row |
| 11 | any $\tilde u$ | which structures each copy preserves |
| 12 | $b=\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}+i\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}\vec e_x$ | norm one is not unitarity |
| 13 | $L^{\mathsf T}$, $L^{\dagger}$ | transpose and adjoint are the two conjugations |
| 14 | lengths of elements | everything here has length one |

## 1. The Four Arrays of One Element

**The example.** Take the quarter-turn in the group,

$$
\theta=\tfrac{\pi}{2},\qquad \tilde u=\cos\tfrac{\pi}{4}\,e_t+\sin\tfrac{\pi}{4}\,\vec e_z=\tfrac{1}{\sqrt2}\bigl(e_t+\vec e_z\bigr).
$$

**The axis-free display.** The columns are the four products $\tilde u e_{\jmath}$:

$$
L_{\mathrm{axf}}(\tilde u)=\tfrac{1}{\sqrt2}
\begin{pmatrix}
1&0&0&-1\\
0&1&-1&0\\
0&1&1&0\\
1&0&0&1
\end{pmatrix}.
$$

Checks: $L^{\mathsf T}L=\mathrm I_4$ to $1.0\times10^{-17}$, $\det L=1$, $\operatorname{tr}L=2\sqrt2=4\cos\tfrac{\pi}{4}$, and the eigenvalues are $e^{\pm i\pi/4}$, each twice. The matrix is real orthogonal, of determinant one: for a real unit $\tilde u$, $L_{\mathrm{axf}}(\tilde u)$ lies in $SO(4)$.

**The right display.** The same element on the other side, columns $\vec e_{\jmath}\tilde u$:

$$
R_{\mathrm{axf}}(\tilde u)=\tfrac{1}{\sqrt2}
\begin{pmatrix}
1&0&0&-1\\
0&1&1&0\\
0&-1&1&0\\
1&0&0&1
\end{pmatrix}.
$$

The two arrays agree in the first and last columns and differ by one sign in the middle block. That sign is the whole difference, and §2 names it.

**The conjugation.** The product $L_{\mathrm{axf}}(\tilde u)R_{\mathrm{axf}}(\tilde u^{-1})$ is real:

$$
\mathrm{Ad}_{\tilde u}=
\begin{pmatrix}1&0&0&0\\0&0&-1&0\\0&1&0&0\\0&0&0&1\end{pmatrix},
$$

a quarter-turn of the $(\vec e_x,\vec e_y)$ plane with $e_t$ and $\vec e_z$ fixed. This is the display of §1 of the $\mathrm{SU}(3)$ note, and here it is *every* element: the whole of $\mathrm{SU}(2)$ acts this way on the vector part.

**The axial matrix.** The block of $L$ that is not a multiple of the identity is built from

$$
\mathsf A(\vec e_z)=[\vec e_z]_{\times}=
\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix},
$$

the matrix of $\vec v\mapsto\vec e_z\times\vec v$. Its square is $\vec e_z\vec e_z^{\mathsf T}-\mathrm I_3$, its cube is $-\mathsf A$, its eigenvalues are $0,\pm i$, and its determinant is zero.

**The element itself.** With $M(e_t)=\mathrm I_2$ and $M(\vec e_k)=-i\sigma_k$,

$$
M_2(\tilde u)=\cos\tfrac{\pi}{4}\,\mathrm I_2-i\sin\tfrac{\pi}{4}\,\sigma_3
=\operatorname{diag}\bigl(e^{-i\pi/4},\,e^{i\pi/4}\bigr),
$$

unitary of determinant one: the matrix of the element, and not of an operator on it.

**The Conway array.** Solving $\mathrm{Ad}_{\tilde u}=\sum c_{{\imath}{\jmath}}e_{\imath}[\,]e_{\jmath}$ over the sixteen words gives four non-zero entries, $c_{{\imath}{\jmath}}=u_{\imath} u^{\natural}_{{\jmath}}$ with $u^{\natural}=\tfrac{1}{\sqrt2}(1,0,0,-1)$:

$$
c=\tfrac12
\begin{pmatrix}1&0&0&-1\\0&0&0&0\\0&0&0&0\\1&0&0&-1\end{pmatrix},
\qquad\text{that is}\qquad
\mathrm{Ad}_{\tilde u}=\tfrac12\bigl(e_t[\,]e_t-e_t[\,]e_z+e_z[\,]e_t-e_z[\,]e_z\bigr),
$$

of rank one. The conjugation by a unit is one word, $\mathrm{Sd}_{\tilde u}=L_{\tilde u}R_{\tilde u^{\natural}}$, and its length is one. The left copy is one word as well, the trivial one, $L_{\tilde u}=\tilde u[\,]e_t$, with Conway array $c_{{\imath}{\jmath}}=u_{\imath}\delta_{{\jmath} 0}$: a single non-zero column.

**The lesson.** One element, four arrays of sizes $4\times4$, $4\times4$, $3\times3$ and $2\times2$, and every one of them has length one. Nothing in this note ever leaves the length-one stratum, and that is the structural difference from the $\mathrm{SU}(3)$ note, where only a three-dimensional subgroup did.

## 2. Case 1: The Axial Matrix, and the Two Sides of One Rotor

**The element.** Let $c=\cos\tfrac{\theta_{\mathrm{axr}}}{2}$ and $s=\sin\tfrac{\theta_{\mathrm{axr}}}{2}$, and let $\vec n$ be a real unit vector. The rotor is $\tilde u=c\,e_t+s\,\vec n$.

**The displays.** Writing $\vec n=(n_1,n_2,n_3)^{\mathsf T}$ and $\mathsf A=\mathsf A(\vec n)$,

$$
L_{\mathrm{axf}}(\tilde u)=
\begin{pmatrix}
c&-s\,\vec n^{\mathsf T}\\
s\,\vec n&c\,\mathrm I_3+s\,\mathsf A
\end{pmatrix},
\qquad
R_{\mathrm{axf}}(\tilde u)=
\begin{pmatrix}
c&-s\,\vec n^{\mathsf T}\\
s\,\vec n&c\,\mathrm I_3-s\,\mathsf A
\end{pmatrix}.
$$

Verified symbolically for independent $c,s,n_1,n_2,n_3$: the two identities are exact entry by entry, and with $c^{2}+s^{2}=1$ and $\vec n\cdot\vec n=1$ both displays are orthogonal of determinant one. **The two one-sided copies of one rotor differ in one sign, and the sign sits on the axial matrix.** Written out at $\vec n=\vec e_z$ the identity is the pair of arrays of §1.

**The properties of the block.** For a real unit $\vec n$,

$$
\mathsf A^{2}=\vec n\vec n^{\mathsf T}-\mathrm I_3,\qquad \mathsf A^{3}=-\mathsf A,\qquad \operatorname{spec}\mathsf A=\{0,\,i,\,-i\},
$$

each checked to $10^{-16}$ on $\vec n=(1,2,3)/\sqrt{14}$. Hence

$$
\det\bigl(c\,\mathrm I_3+s\,\mathsf A\bigr)=c\,(c+is)(c-is)=c=\cos\tfrac{\theta_{\mathrm{axr}}}{2},
$$

while $\det L=\bigl(c^{2}+s^{2}\bigr)^{2}=1$. **The block has determinant $\cos\frac{\theta_{\mathrm{axr}}}{2}$ and the display has determinant one**; the difference is carried by the scalar row and column, and it is the reason the 3×3 corner is not orthogonal on its own. The orthogonality of $L$ is a property of the coupling, not of the block: at $c=0$ the block is $s\mathsf A$, singular, and the display is still invertible.

**The conjugation.** Multiplying the two displays with $\tilde u^{-1}=c\,e_t-s\,\vec n$ leaves the scalar coordinate alone and gives the Rodrigues block,

$$
\mathrm{Ad}_{\tilde u}=
\begin{pmatrix}
1&0\\0&R
\end{pmatrix},
\qquad
R=\cos\theta_{\mathrm{axr}}\,\mathrm I_3+\sin\theta_{\mathrm{axr}}\,\mathsf A(\vec n)+\bigl(1-\cos\theta_{\mathrm{axr}}\bigr)\vec n\vec n^{\mathsf T}.
$$

Verified symbolically, and numerically on $100$ random rotors to $10^{-12}$. The angle in the block is $\theta_{\mathrm{axr}}$; the angle in the element is $\tfrac{\theta_{\mathrm{axr}}}{2}$; the axial matrix appears in both with the coefficient $\sin$ of *its own* angle. This is the sense in which the rotor is the square root of the rotation, written as a matrix identity.

**The two $\frac{\theta_{\mathrm{axr}}}{2}$'s, one of them invisible.** The half angle is visible in two places only: the eigenvalues $e^{\pm i\theta_{\mathrm{axr}}/2}$ of $L$, and the entries $c,s$ of the axial block. It is invisible in $\mathrm{Ad}$, where only $\theta_{\mathrm{axr}}$ occurs. So the same element has a display of period $4\pi$ (in $\theta_{\mathrm{axr}}$) and a conjugation of period $2\pi$, and the difference is a single sign, computed in §7.

## 3. Case 2: The Action on a General Biquaternion

**The element and the argument.** Keep $\tilde u=c\,e_t+s\,\vec n$ and take the general $\tilde Q=Q_t\,e_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$.

**The left action.** Multiplying out the four products,

$$
\tilde u\tilde Q=\bigl(cQ_t-s\,\vec n\cdot\vec Q\bigr)e_t+c\,\vec Q+sQ_t\,\vec n+s\,\vec n\times\vec Q,
$$

which in columns is the array of §2 acting on the column:

$$
\begin{pmatrix}Q_t\\ Q_x\\ Q_y\\ Q_z\end{pmatrix}\longmapsto
\begin{pmatrix}
c&-s\,\vec n^{\mathsf T}\\
s\,\vec n&c\,\mathrm I_3+s\,\mathsf A(\vec n)
\end{pmatrix}
\begin{pmatrix}Q_t\\ Q_x\\ Q_y\\ Q_z\end{pmatrix}.
$$

Verified on a random $\tilde Q$ to $0$ exactly (the identity is algebraic, and the floating-point residual was $1.1\times10^{-16}$).

**What the case says.** The scalar coordinate moves: it becomes $cQ_t-s\vec n\cdot\vec Q$, a mix of the old scalar and the old vector. The vector coordinate moves into both. **The left copy is not an automorphism of the algebra and it does not preserve the scalar part**; it preserves the left ideals, which is a different statement, made in §11.

**The conjugated action.** Conjugating instead,

$$
\tilde u\,\tilde Q\,\tilde u^{-1}=Q_t\,e_t+R\vec Q,
$$

with $R$ the Rodrigues block of §2. In columns the map is $\operatorname{diag}(1,R)$: the scalar coefficient is untouched and the vector coefficients are rotated. Verified on a random $\tilde Q$ to $1.1\times10^{-16}$, and the scalar coefficient is unchanged exactly.

**The asymmetry, in one line.** The left copy *mixes* the two parts of $\tilde Q$; the conjugation *separates* them. The same element, two arrays, and one of them is a rotation of three coordinates while the other is not.

## 4. Case 3: The Unit, Its Negative, and the Three Kernels

**The unit.** Conjugation by $e_t$ is the identity operator and left multiplication by $e_t$ is the identity array:

$$
\mathrm{Ad}_{e_t}=\mathrm I_4,\qquad L_{e_t}=\mathrm I_4,\qquad c=\mathrm I_4\ \text{(entry }1\text{ at }e_t[\,]e_t\text{)},\qquad \ell=1 .
$$

**The negative.** Left multiplication by $-e_t$ is minus the identity, while the conjugation is unchanged:

$$
L_{-\tilde u}=-L_{\tilde u},\qquad \mathrm{Ad}_{-\tilde u}=\mathrm{Ad}_{\tilde u},
$$

the first exactly on all twenty-four unit quaternions, the second to $2.3\times10^{-16}$ on a random element of the group. The minus signs of $(-\tilde u)\tilde X(-\tilde u)^{-1}$ cancel in the conjugation and survive in the multiplication.

**The phase.** For a complex scalar $\lambda$ of modulus one,

$$
L_{\lambda\tilde u}=\lambda L_{\tilde u},\qquad \mathrm{Ad}_{\lambda\tilde u}=\mathrm{Ad}_{\tilde u},
$$

exactly as arrays. So $iu$ and $e^{i\alpha}u$ have different left displays and the same conjugation: the conjugation cannot see the phase of the element, and the left copy sees nothing else.

**The three kernels.** On the unit elements,

| address | kernel | images of the twenty-four units |
|---|---|---|
| $\tilde u\mapsto L_{\tilde u}$ | $\{e_t\}$ | $24$ |
| $\tilde u\mapsto M_2(\tilde u)$ | $\{e_t\}$ | $24$ |
| $\tilde u\mapsto\mathrm{Ad}_{\tilde u}$ | $\{\pm e_t\}=\mathbb{Z}_2$ | $12$ |

The left copy and the $2\times2$ display are faithful; the conjugation is two-to-one, and the quotient is the rotation group. The three rows are the three addresses of the meaning note, counted.

## 5. Case 4: The Three Half-Turns

**The arrays.** At $\vec n=\vec e_k$ and $\theta_{\mathrm{axr}}=\pi$ the rotor is the unit itself, and the left displays are signed permutations:

$$
L(\vec e_x)=
\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},
\qquad
L(\vec e_y)=
\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},
\qquad
L(\vec e_z)=
\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix}.
$$

**The properties.** Each is real orthogonal of determinant one, each is antisymmetric, and each squares to minus the identity:

$$
L(\vec e_k)^{\mathsf T}=-L(\vec e_k),\qquad L(\vec e_k)^{2}=-\mathrm I_4,
$$

exactly. They multiply as the units do, $L(\vec e_x)L(\vec e_y)=L(\vec e_z)$ and cyclically, so the eight units $\pm e_t,\pm\vec e_k$ give eight signed permutation matrices forming a copy of the quaternion group $Q_8$ inside $SO(4)$ — the left regular representation of the group, seen as a matrix group.

**The conjugations.** Each half-turn reverses the two axes orthogonal to its own, since $\vec e_k^{-1}=-\vec e_k$:

$$
\mathrm{Ad}_{\vec e_x}=\operatorname{diag}(1,1,-1,-1),\qquad
\mathrm{Ad}_{\vec e_y}=\operatorname{diag}(1,-1,1,-1),\qquad
\mathrm{Ad}_{\vec e_z}=\operatorname{diag}(1,-1,-1,1),
$$

in the coefficient order $(e_t,\vec e_x,\vec e_y,\vec e_z)$, each verified exactly: the unit coordinate keeps $+1$, the axis keeps $+1$, and the two orthogonal coordinates get $-1$. Each has determinant one and square one. **These are the three half-turns of $\mathbb{R}^3$**, and together with the identity they form a group of order four, not eight: two half-turns compose to a half-turn, and the three generate nothing further.

**The lesson.** At the half-turns $\pm\vec e_k$ the left display is antisymmetric and the conjugation is diagonal. Both statements are exact, and both fail away from them: the antisymmetry of $L$ holds at $c=0$ and nowhere else, and away from the axes the conjugation has off-diagonal entries.

## 6. Case 5: A Rotor, Rodrigues, and the Two Angles

**The claim.** For every real unit $\vec n$ and real $\theta_{\mathrm{axr}}$,

$$
L_{\mathrm{axf}}(\tilde u)^{\mathsf T}L_{\mathrm{axf}}(\tilde u)=\mathrm I_4,\qquad
\det L_{\mathrm{axf}}(\tilde u)=1,\qquad
\operatorname{tr}L_{\mathrm{axf}}(\tilde u)=4\cos\tfrac{\theta_{\mathrm{axr}}}{2},
$$

$$
\operatorname{spec}L_{\mathrm{axf}}(\tilde u)=\Bigl\{e^{i\theta_{\mathrm{axr}}/2},\,e^{-i\theta_{\mathrm{axr}}/2}\Bigr\}\ \text{twice},\qquad
\operatorname{spec}\mathrm{Ad}_{\tilde u}=\Bigl\{1,\,1,\,e^{i\theta_{\mathrm{axr}}},\,e^{-i\theta_{\mathrm{axr}}}\Bigr\}.
$$

All checked on $100$ random rotors to $10^{-12}$, and symbolically in $c,s,\vec n$.

**The table.** With $\vec n=(1,2,3)/\sqrt{14}$:

| $\theta_{\mathrm{axr}}$ | $\operatorname{tr}L$ | $\operatorname{spec}L$ | $\operatorname{spec}\mathrm{Ad}$ |
|---|---|---|---|
| $0$ | $4$ | $1,1,1,1$ | $1,1,1,1$ |
| $\tfrac{\pi}{3}$ | $2\sqrt3=3.4641$ | $e^{\pm i\pi/6}$, twice | $1,1,e^{\pm i\pi/3}$ |
| $\pi$ | $0$ | $i,i,-i,-i$ | $1,1,-1,-1$ |
| $2\pi$ | $-4$ | $-1,-1,-1,-1$ | $1,1,1,1$ |
| $4\pi$ | $4$ | $1,1,1,1$ | $1,1,1,1$ |

**The two angles.** The element carries $\tfrac{\theta_{\mathrm{axr}}}{2}$ and the rotation carries $\theta_{\mathrm{axr}}$. The pair $(c,s)=\bigl(\cos\tfrac{\theta_{\mathrm{axr}}}{2},\sin\tfrac{\theta_{\mathrm{axr}}}{2}\bigr)$ appears in the display, and the pair $\bigl(\cos\theta_{\mathrm{axr}},\sin\theta_{\mathrm{axr}}\bigr)=\bigl(c^{2}-s^{2},2cs\bigr)$ appears in the conjugation. **The doubling is a squaring of the angle, and it is the whole content of the two-to-one map**; writing $L$ in terms of $\cos\theta_{\mathrm{axr}}$ is impossible without a square root.

**The parameter count.** $(\vec n,\theta_{\mathrm{axr}})\mapsto\tilde u$ is three real dimensional, onto the unit sphere, and two-to-one because $\theta_{\mathrm{axr}}$ and $\theta_{\mathrm{axr}}+2\pi$ give $\pm\tilde u$. The three real parameters are the three of $\mathfrak{su}(2)$; the group is a three-sphere and the rotation group a projective space's worth of it.

## 7. Case 6: A Full Turn

**The element.** At $\theta_{\mathrm{axr}}=2\pi$,

$$
\tilde u=\cos\pi\,e_t+\sin\pi\,\vec n=-e_t .
$$

**The arrays.**

$$
L_{-e_t}=-\mathrm I_4,\qquad M_2(-e_t)=-\mathrm I_2,\qquad \mathrm{Ad}_{-e_t}=\mathrm I_4,
$$

the first and second exact, the third to $2.4\times10^{-16}$: $\mathrm{Ad}_{-e_t}=L_{-e_t}R_{(-e_t)^{-1}}=(-\mathrm I_4)(-\mathrm I_4)$.

**What the case says.** A full turn of the rotor is a minus sign on every display that carries the element, and the identity on the conjugation. At $\theta_{\mathrm{axr}}=4\pi$ all three arrays are the identity. **The sign is invisible to the rotation and visible to the two one-sided copies.** That is the exact sense in which $\mathrm{SU}(2)$ is a double cover: the two elements $\pm\tilde u$ have one conjugation and two displays, so the display distinguishes the two preimages of the identity rotation and the conjugation does not.

**The same fact in the Peirce frame.** In the frame of §10 the display at $\theta_{\mathrm{axr}}=2\pi$ is $\operatorname{diag}(-1,-1,-1,-1)$ and the conjugation is the identity: a phase $-1$ on each of the two ideals, which is what "the spinor changes sign" means concretely.

## 8. Case 7: An Order-Three Element

**The element.** Take

$$
\tilde u=\tfrac12\bigl(e_t+\vec e_x+\vec e_y+\vec e_z\bigr),\qquad \tilde u^{\natural}=\tfrac12\bigl(e_t-\vec e_x-\vec e_y-\vec e_z\bigr),
$$

a unit, with $\tilde u^{3}=\pm e_t$: it is the rotor of the rotation by $\tfrac{2\pi}{3}$ about the diagonal.

**The display.**

$$
L_{\mathrm{axf}}(\tilde u)=\tfrac12
\begin{pmatrix}
1&-1&-1&-1\\
1&1&-1&1\\
1&1&1&-1\\
1&-1&1&1
\end{pmatrix},
\qquad
L^{2}=\tfrac12
\begin{pmatrix}
-1&-1&-1&-1\\
1&-1&-1&1\\
1&1&-1&-1\\
1&-1&1&-1
\end{pmatrix},
\qquad
L^{3}=-\mathrm I_4 .
$$

So $L$ has order six and eigenvalues $e^{\pm i\pi/3}$, each twice, while $\tilde u$ has order three up to sign. **The display doubles the order of the element**, exactly as the full turn of §7 doubles a sign.

**The conjugation.**

$$
\mathrm{Ad}_{\tilde u}=
\begin{pmatrix}1&0&0&0\\0&0&0&1\\0&1&0&0\\0&0&1&0\end{pmatrix},
\qquad
\mathrm{Ad}_{\tilde u}^{\,2}=
\begin{pmatrix}1&0&0&0\\0&0&1&0\\0&0&0&1\\0&1&0&0\end{pmatrix},
$$

with the cube the identity to $7\times10^{-16}$: the cycle $\vec e_x\mapsto\vec e_y\mapsto\vec e_z\mapsto\vec e_x$, of order three, eigenvalues $1,1,\omega,\omega^{2}$ with $\omega=e^{2\pi i/3}$.

**The Conway array.** Since $\mathrm{Ad}_{\tilde u}=L_{\tilde u}R_{\tilde u^{\natural}}$ and $\tilde u^{\natural}$ has the three vector signs reversed, $c_{{\imath}{\jmath}}=\pm\tfrac14$ and all sixteen entries are non-zero:

$$
c=\tfrac14
\begin{pmatrix}
1&-1&-1&-1\\
1&-1&-1&-1\\
1&-1&-1&-1\\
1&-1&-1&-1
\end{pmatrix},
$$

of rank one. **Sixteen non-zero words, one word needed**: sparsity and length are different questions, and this element separates them in the length-one stratum.

**What it does to the generators.** Conjugating the operators as operators,

$$
\mathrm{ad}_{\vec e_x}\mapsto\mathrm{ad}_{\vec e_y}\mapsto\mathrm{ad}_{\vec e_z}\mapsto\mathrm{ad}_{\vec e_x},
$$

with coefficient exactly one and no signs, because the map is an automorphism of the Lie algebra and the triple is cycled. This is the case that forbids naming an axis: the automorphism group of the algebra acts as the full symmetric group on the triple, and this element is one of its rotations.

## 9. Case 8: The Twenty-Four Unit Quaternions

**The elements.** The unit quaternions are $\pm e_t$, $\pm\vec e_k$, and the sixteen $\tfrac12(\pm e_t\pm\vec e_x\pm\vec e_y\pm\vec e_z)$.

**The displays.** Computing $L_{\mathrm{axf}}$ for all twenty-four gives **twenty-four distinct arrays**, because the left copy is faithful. Every one is real orthogonal of determinant one, hence in $SO(4)$. The eight units $\pm e_t,\pm\vec e_k$ give signed permutation matrices; the sixteen others give matrices whose entries are all $\pm\tfrac12$. Verified: $24$ distinct, all orthogonal to $10^{-12}$, all of determinant one to $10^{-12}$, $8$ monomial.

**The conjugations.** Computing $\mathrm{Ad}$ for all twenty-four gives **twelve** distinct rotations, because $\mathrm{Ad}_{-\tilde u}=\mathrm{Ad}_{\tilde u}$. Each is of the form $\operatorname{diag}(1,\Pi)$ with $\Pi$ a signed permutation in $SO(3)$.

**The reading.** One group of order twenty-four has three images: a subgroup of $SO(4)$ of order twenty-four, a subgroup of $SO(3)$ of order twelve, and itself. The two copies differ by the centre: the binary tetrahedral group $2T$ maps onto the tetrahedral rotation group $T$, and the fibre is $\{\pm e_t\}$. The count of twenty-four unit quaternions in the corpus becomes a count of twenty-four operators and twelve rotations, and the factor two is the kernel of §4.

## 10. Case 9: The Peirce Frame, Where the Half Angle Is Diagonal

**The frame.** With the root $\vec\Xi=i\vec e_z$ and $\vec\Xi^{2}=e_t$, the Peirce frame is

$$
\tilde\Pi_{\mathrm{id},+}=\tfrac12\bigl(e_t+i\vec e_z\bigr),\quad
\vec\Pi_{\mathrm{nil},+}=\tfrac12\bigl(i\vec e_x+\vec e_y\bigr),\quad
\vec\Pi_{\mathrm{nil},-}=\tfrac12\bigl(i\vec e_x-\vec e_y\bigr),\quad
\tilde\Pi_{\mathrm{id},-}=\tfrac12\bigl(e_t-i\vec e_z\bigr).
$$

Each frame vector is a null element, $N=0$, and each is an eigenvector of the left multiplication by $\vec e_z$:

$$
L_{\vec e_z}\tilde\Pi_{\mathrm{id},+}=-i\tilde\Pi_{\mathrm{id},+},\qquad
L_{\vec e_z}\vec\Pi_{\mathrm{nil},+}=+i\vec\Pi_{\mathrm{nil},+},\qquad
L_{\vec e_z}\vec\Pi_{\mathrm{nil},-}=-i\vec\Pi_{\mathrm{nil},-},\qquad
L_{\vec e_z}\tilde\Pi_{\mathrm{id},-}=+i\tilde\Pi_{\mathrm{id},-},
$$

all exact.

**The left copy.** Hence for the rotor $\tilde u=c\,e_t+s\,\vec e_z$,

$$
L_{\tilde u}\big|_{\text{Peirce}}=\operatorname{diag}\bigl(e^{-i\theta_{\mathrm{axr}}/2},\,e^{+i\theta_{\mathrm{axr}}/2},\,e^{-i\theta_{\mathrm{axr}}/2},\,e^{+i\theta_{\mathrm{axr}}/2}\bigr),
$$

and the right copy, computed the same way,

$$
R_{\tilde u}\big|_{\text{Peirce}}=\operatorname{diag}\bigl(e^{-i\theta_{\mathrm{axr}}/2},\,e^{-i\theta_{\mathrm{axr}}/2},\,e^{+i\theta_{\mathrm{axr}}/2},\,e^{+i\theta_{\mathrm{axr}}/2}\bigr),
$$

and the conjugation

$$
\mathrm{Ad}_{\tilde u}\big|_{\text{Peirce}}=\operatorname{diag}\bigl(1,\,e^{i\theta_{\mathrm{axr}}},\,e^{-i\theta_{\mathrm{axr}}},\,1\bigr).
$$

Verified to $0$ exactly at $\theta_{\mathrm{axr}}=\tfrac{\pi}{3}$, $0.9$ and $2\pi$. **In this frame both one-sided copies are diagonal and the half angle is the whole of the spectrum**; in the coefficient frame the same operators look like rotations by $\tfrac{\theta_{\mathrm{axr}}}{2}$ of two planes. The two descriptions are one operator, and the frame decides which of the two is visible. The diagonal shapes are the tensor displays: $L$ is $\mathrm I_2\otimes$ and $R$ is $\otimes\,\mathrm I_2$, the two Kronecker factors of the corpus.

**The $2\times2$ display is the left copy on one ideal.** For general $\vec n$,

$$
M_2(\tilde u)=
\begin{pmatrix}
c-isn_z&-s\,(n_y+in_x)\\
s\,(n_y-in_x)&c+isn_z
\end{pmatrix},
$$

unitary of determinant one to $1.1\times10^{-16}$, and for $\vec n=\vec e_z$ the left copy on the ideal $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ is the scalar $c-is$: the eigenvalue $-i$ of $L_{\vec e_z}$ on $\tilde\Pi_{\mathrm{id},+}$ is the entry $-i$ of $M_2(\vec e_z)$. **That is the isomorphism** between the unit elements and $\mathrm{SU}(2)$, read as the left copy on one ideal: the same three parameters, the same product, the same unimodularity. And it is why the left copy can be faithful while the conjugation is two-to-one — the ideal is a half of the algebra, and the phase that the conjugation discards is exactly the phase that acts on the ideal.

## 11. Case 10: Particular Biquaternions

Take the rotor at $\theta_{\mathrm{axr}}=\tfrac{\pi}{3}$ about $\vec n=(1,1,0)/\sqrt2$,

$$
\tilde u=\cos\tfrac{\pi}{6}\,e_t+\sin\tfrac{\pi}{6}\,\vec n=\tfrac{\sqrt3}{2}e_t+\tfrac{\sqrt2}{4}\bigl(\vec e_x+\vec e_y\bigr),
$$

whose conjugation block is

$$
\mathrm{Ad}_{\tilde u}=
\begin{pmatrix}
1&0&0&0\\
0&\tfrac34&\tfrac14&\tfrac{\sqrt6}{4}\\
0&\tfrac14&\tfrac34&-\tfrac{\sqrt6}{4}\\
0&-\tfrac{\sqrt6}{4}&\tfrac{\sqrt6}{4}&\tfrac12
\end{pmatrix},
$$

numerically the rotation by $\tfrac{\pi}{3}$ about $\vec n$.

| $\tilde Q$ | $L\tilde Q$ | $R\tilde Q$ | $\mathrm{Ad}\tilde Q$ |
|---|---|---|---|
| $e_t$ | $(0.8660,\;0.3536,\;0.3536,\;0)$ | $(0.8660,\;0.3536,\;0.3536,\;0)$ | $(1,\;0,\;0,\;0)$ |
| $\vec e_x$ | $(-0.3536,\;0.8660,\;0,\;-0.3536)$ | $(-0.3536,\;0.8660,\;0,\;0.3536)$ | $(0,\;0.75,\;0.25,\;-0.6124)$ |
| $i\vec e_x$ | $i\,(-0.3536,\;0.8660,\;0,\;-0.3536)$ | $i\,(-0.3536,\;0.8660,\;0,\;0.3536)$ | $i\,(0,\;0.75,\;0.25,\;-0.6124)$ |
| $\tilde\Pi_{\mathrm{id},+}$ | $(0.4330,\;0.1768+0.1768i,\;0.1768-0.1768i,\;0.4330i)$ | $(0.4330,\;0.1768-0.1768i,\;0.1768+0.1768i,\;0.4330i)$ | $(0.5,\;0.3062i,\;-0.3062i,\;0.25i)$ |
| $\tilde\Pi_{\mathrm{id},-}$ | $(0.4330,\;0.1768-0.1768i,\;0.1768+0.1768i,\;-0.4330i)$ | $(0.4330,\;0.1768+0.1768i,\;0.1768-0.1768i,\;-0.4330i)$ | $(0.5,\;-0.3062i,\;0.3062i,\;-0.25i)$ |
| $e_t+i\vec e_z$ | $(0.8660,\;0.3536+0.3536i,\;0.3536-0.3536i,\;0.8660i)$ | $(0.8660,\;0.3536-0.3536i,\;0.3536+0.3536i,\;0.8660i)$ | $(1,\;0.6124i,\;-0.6124i,\;0.5i)$ |
| $\vec e_x+\vec e_y$ | $(-0.7071,\;0.8660,\;0.8660,\;0)$ | $(-0.7071,\;0.8660,\;0.8660,\;0)$ | $(0,\;1,\;1,\;0)$ |

**Reading the rows.**

*The unit is fixed by the conjugation and carried by the multiplications.* Row one: $\mathrm{Ad}_{\tilde u}e_t=e_t$ exactly, for every element; and $L_{\tilde u}e_t=\tilde u$ and $R_{\tilde u}e_t=\tilde u$, the element itself in both cases. The first column of the left display is the element.

*The two sides differ by the axial sign, and only where the vector is not parallel to the axis.* Rows two and three: $\vec e_x$ goes to the same coefficients on both sides except in the last slot, $(\mp0.3536)$, which is the image of the axial term $s\,\vec n\times\vec e_x$. Last row: $\vec e_x+\vec e_y$ is parallel to $\vec n$, the cross product vanishes, and the two sides agree exactly. **The whole difference between the left and the right copy of a rotor is the cross product with the axis**, which is the coefficient of $\mathsf A$.

*The ideal survives the left copy; the idempotent does not.* Rows four and five: $L_{\tilde u}\tilde\Pi_{\mathrm{id},+}$ stays in the left ideal, $(\tilde u\tilde\Pi_{\mathrm{id},+})\tilde\Pi_{\mathrm{id},+}=\tilde u\tilde\Pi_{\mathrm{id},+}$ to $0$ exactly, but

$$
\bigl(\tilde u\tilde\Pi_{\mathrm{id},+}\bigr)^{2}-\tilde u\tilde\Pi_{\mathrm{id},+}\ \text{has norm}\ 0.0580\ne0,
$$

so the image of a projector is not a projector. The left copy preserves the linear structure of the ideal and destroys the multiplicative structure inside it.

*The conjugation carries an idempotent to an idempotent.* Row four, last column:

$$
\mathrm{Ad}_{\tilde u}\tilde\Pi_{\mathrm{id},+}=\tfrac12\bigl(e_t+iR\vec e_z\bigr),\qquad R\vec e_z=(0.6124,\,-0.6124,\,0.5),
$$

to $3\times10^{-18}$: the projector of the rotated root. Because $\mathrm{Ad}$ is an automorphism, it permutes the idempotents and moves the null cone to itself — the opposite of what the left copy does, and the two statements are about the same element.

*The null elements.* Row six: $e_t+i\vec e_z$ has $N=0$. Its image under $L$ has $N=0$ as well, since $N(\tilde u\tilde Q)=N(\tilde u)N(\tilde Q)$ and $N(\tilde u)=1$; its image under $\mathrm{Ad}$ has $N=0$ too, since $\mathrm{Ad}$ preserves the product. The null cone is stable under all three, and the reason differs: multiplicativity of $N$ for the one-sided copies, automorphism for the conjugation. In the $\mathrm{SU}(3)$ note the same cone was *not* stable, and that is the sharpest contrast between the two groups.

## 12. Case 11: What Each Copy Preserves

**The three lists.**

| structure | $L_{\tilde u}$ | $R_{\tilde u}$ | $\mathrm{Ad}_{\tilde u}$ |
|---|---|---|---|
| the product | no ($1.0$) | no | yes ($0$) |
| the norm $N$ | yes, if $N(\tilde u)=1$ | yes, if $N(\tilde u)=1$ | yes |
| the form $\langle\cdot\rangle_{*}$ | yes | yes | yes |
| the scalar part of $\tilde Q$ | no | no | yes |
| the left ideals | yes | no | yes, permuted |
| the idempotents | no | no | yes, permuted |
| the null cone | yes | yes | yes |

**The product.** With $X=\vec e_x$, $Y=\vec e_y$ and $\tilde u$ the rotor of §11,

$$
L_{\tilde u}(XY)\ne L_{\tilde u}(X)\,L_{\tilde u}(Y),\qquad\text{residual }1.0,
$$

whereas

$$
\mathrm{Ad}_{\tilde u}(XY)=\mathrm{Ad}_{\tilde u}(X)\,\mathrm{Ad}_{\tilde u}(Y)
$$

to $0$ exactly. **The left copy is a linear isomorphism of the carrier and not an algebra map**; only the conjugation is an automorphism. This is the operator-level form of "$L$ and $R$ are not $\mathbb{B}$-linear".

**The norm.** $N(L_{\tilde u}\tilde Q)=N(\tilde u)N(\tilde Q)$, and $\det L_{\mathrm{axf}}(\tilde Q)=N(\tilde Q)^{2}$, verified on a general complex element to $10^{-14}$. So the display carries the norm as its determinant up to a square, and the norm is preserved exactly when the element is a unit. And $\langle\tilde Q\rangle_{*}$ is preserved by every $L$ and $R$ of a unit, because those displays are orthogonal, and by every conjugation, because a rotation is.

**The scalar part.** The left copy sends $Q_t$ to $cQ_t-s\vec n\cdot\vec Q$: the scalar part is not preserved, and the failure is exactly the axial coupling. The conjugation leaves it alone. So the statement "the group acts on the vector part" is true of the conjugation and false of the one-sided copies, and the two statements are both in the corpus.

## 13. Case 12: A Hermitian Element, and Why Unitarity Is the Condition

**The element.** The boost of the spin articles is Hermitian and of norm one:

$$
b=\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}\,e_t+i\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}\,\vec e_x,\qquad b^{*}=b,\qquad N(b)=\cosh^{2}\tfrac{\theta_{\mathrm{rpd}}}{2}-\sinh^{2}\tfrac{\theta_{\mathrm{rpd}}}{2}=1,\qquad b^{-1}=b^{\natural}.
$$

**The left display.** With $\theta_{\mathrm{rpd}}=0.8$, so that $\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}=1.0811$ and $\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}=0.4108$,

$$
L_b=
\begin{pmatrix}
1.0811&-0.4108i&0&0\\
0.4108i&1.0811&0&0\\
0&0&1.0811&-0.4108i\\
0&0&0.4108i&1.0811
\end{pmatrix},
$$

which is **not** unitary: $L_b^{\mathsf T}L_b-\mathrm I_4$ has norm $0.8881$, and $L_b^{\mathsf T}=L_{b^{\natural}}\ne L_b^{-1}$. It is of determinant one to $10^{-16}$, because $\det L=N(b)^{2}$.

**The conjugation.**

$$
\mathrm{Ad}_b=
\begin{pmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&\cosh\theta_{\mathrm{rpd}}&-i\sinh\theta_{\mathrm{rpd}}\\
0&0&i\sinh\theta_{\mathrm{rpd}}&\cosh\theta_{\mathrm{rpd}}
\end{pmatrix},
$$

with eigenvalues $1,1,e^{\theta_{\mathrm{rpd}}},e^{-\theta_{\mathrm{rpd}}}=1,1,2.2255,0.4493$: real, not unimodular. It is not a rotation and not unitary; it preserves the product, hence the bilinear form, $A^{\mathsf T}DA=D$ to $4\times10^{-16}$ with $D=\operatorname{diag}(1,-1,-1,-1)$, and it preserves $N$ to $4\times10^{-16}$.

**The reading.** The same corner of $M_4(\mathbb{C})$ contains both the compact and the non-compact picture: a unit element of the algebra always conjugates, always gives an automorphism, and always preserves $N$, but the display is unitary only for the unit elements in the $*$-sense, $u^{*}u=e_t$. **The condition that selects $\mathrm{SU}(2)$ is $u^{*}u=e_t$ and not $N(u)=1$**, and the boost is the element that separates the two conditions. The pair of conditions is the one the meaning note states; here it is a pair of matrices.

## 14. Case 13: Transpose, Adjoint, Inverse

**The identities.** For every element, not only the units,

$$
L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}=L_{\mathrm{axf}}\bigl(\tilde Q^{\natural}\bigr),\qquad
R_{\mathrm{axf}}(\tilde Q)^{\mathsf T}=R_{\mathrm{axf}}\bigl(\tilde Q^{\natural}\bigr),
$$

$$
L_{\mathrm{axf}}(\tilde Q)^{\dagger}=L_{\mathrm{axf}}\bigl(\tilde Q^{*}\bigr),\qquad
R_{\mathrm{axf}}(\tilde Q)^{\dagger}=R_{\mathrm{axf}}\bigl(\tilde Q^{*}\bigr),
$$

both pairs exact on a random complex element, and the stitch

$$
R_{\mathrm{axf}}(\tilde Q)=D\,L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}D,\qquad D=\operatorname{diag}(1,-1,-1,-1),
$$

exact too: the right display is the transpose of the left one conjugated by the Gram matrix of $\beta(\tilde X,\tilde Y)=\operatorname{Sc}(\tilde X\tilde Y)$.

**The consequences for a unit.** Since $\tilde u^{*}=\tilde u^{-1}$ and $\tilde u^{\natural}=\tilde u^{-1}$ for a real unit,

$$
L^{\dagger}=L^{-1}=L^{\mathsf T},\qquad \mathrm{Ad}^{\mathsf T}=\mathrm{Ad}^{-1},
$$

the first to $2.2\times10^{-16}$, the second to $1.1\times10^{-16}$. So the display of a rotor is orthogonal, its inverse is its transpose, and the conjugation is orthogonal as well. **Transpose is the quaternion conjugation and dagger is the $*$-conjugation**: the two involutions of the algebra are the two involutions of the array, and for a real unit they coincide.

## 15. Case 14: Lengths of Elements

The length is the rank of the Conway array.

| element | length | why |
|---|---|---|
| $L_{\tilde u}$, any $\tilde u$ | $1$ | $L_{\tilde u}=\tilde u[\,]e_t$, one word |
| $R_{\tilde u}$, any $\tilde u$ | $1$ | $R_{\tilde u}=e_t[\,]\tilde u$, one word |
| $\mathrm{Ad}_{\tilde u}$, any unit | $1$ | $\mathrm{Sd}_{\tilde u}=L_{\tilde u}R_{\tilde u^{\natural}}$ |
| $L$ of a general complex element | $1$ | the same trivial word |
| $\mathrm{Ad}$ of a general complex element $a$ | $1$ | $a[\,]a^{\natural}/N(a)$ |
| $\mathrm{ad}_{\vec e_k}$ | $2$ | $L_{\vec e_k}-R_{\vec e_k}$, two words with opposite signs |

**The one fact to keep.** The length-one stratum is the **whole** of this note: every one-sided multiplication is a single word by construction, and every conjugation by a unit is a single word because the unit is its own inverse up to the natural conjugation. In the $\mathrm{SU}(3)$ note the length-one stratum was a three-dimensional subgroup of an eight-dimensional group; here there is nothing outside it. The reason is structural: $\mathrm{SU}(2)$ is the group *of the algebra's own units*, so its operators are words, whereas five of the eight $\mathrm{SU}(3)$ directions have no biquaternion behind them and are the ones of length four.

**The one length that is not one.** The derivations are two words: $\mathrm{ad}_{\vec e_k}=L_{\vec e_k}-R_{\vec e_k}$ has Conway array $c_{{\imath}{\jmath}}=\delta_{{\imath} k}\delta_{{\jmath} 0}-\delta_{{\imath} 0}\delta_{{\jmath} k}$, of rank two. Conjugating that operator by a rotor keeps the length at two, because an automorphism permutes the sixteen words and cannot change a rank: verified on the rotor of §11, whose conjugate of $\mathrm{ad}_{\vec e_z}$ has Conway array of rank two.

## 16. What the Cases Establish

**The pattern.** Reading the cases together:

1. Every element of $\mathrm{SU}(2)$ has three operator addresses, and the three are one group of matrices of orders $4$, $4$ and $4$: the left display, the right display, and the conjugation, all real orthogonal of determinant one. The element itself has a $2\times2$ display, unitary of determinant one.
2. The left and the right copy of one rotor differ by the sign of the axial matrix $\mathsf A(\vec n)$, and the conjugation has no axial sign left because the two cancel. The axial matrix is the whole off-scalar content of the display: every other entry of $L_{\mathrm{axf}}(\tilde u)$ is a scalar multiple of a coordinate.
3. The half angle $\tfrac{\theta_{\mathrm{axr}}}{2}$ lives in the element and in the one-sided displays; the angle $\theta_{\mathrm{axr}}$ lives in the conjugation. The squaring of the angle is the squaring of $c+is$ into $c^{2}-s^{2}+2ics$, and it is the reason $\mathrm{SU}(2)$ is a double cover.
4. The conjugation is faithful only up to sign: $24$ units give $24$ left displays and $12$ conjugations, and the kernel is $\{\pm e_t\}$.
5. The left copy is a linear isomorphism and not an algebra map; the conjugation is the algebra map. Everything that the group preserves as an algebra — products, idempotents, the null cone, the scalar part — is preserved by $\mathrm{Ad}$ and destroyed by $L$ and $R$; everything it preserves as a metric — the norm $N$, the definite form, orthogonality — is preserved by all three on the group.
6. Every element of the group has length one, in all three addresses, and the derivations are the only objects of length two.

**The boundary, in one matrix.** The left display of a rotor is a $4\times4$ real orthogonal matrix whose block is $c\,\mathrm I_3+s\mathsf A(\vec n)$: three parameters, one of them the angle and two the axis, with the axial matrix carrying the axis. The conjugation is the same three parameters in the Rodrigues block, and the sign that tells them apart is one. **One element, one axis, one angle, four arrays, and a single sign between the two sides** — that is the whole content of $\mathrm{SU}(2)$ inside the endomorphisms, computed case by case.

## Verification

All numbers above were computed on the sixteen Conway words in the coefficient basis with $M(\vec e_k)=-i\sigma_k$, symbolically where a formula is claimed and in floating point everywhere.

| check | residual |
|---|---|
| $L^{\mathsf T}L=\mathrm I_4$, $\det L=1$, $\operatorname{tr}L=4\cos\tfrac{\theta_{\mathrm{axr}}}{2}$ on $100$ random rotors | $10^{-12}$; exact |
| the block form of $L$ and $R$ in $c,s,\vec n$ | exact (symbolic) |
| $\mathsf A^{2}=\vec n\vec n^{\mathsf T}-\mathrm I_3$, $\mathsf A^{3}=-\mathsf A$, $\det(c\mathrm I+s\mathsf A)=c$ | $10^{-16}$; exact |
| Rodrigues block of $\mathrm{Ad}_{\tilde u}$ | $5.6\times10^{-16}$ (symbolic too) |
| left action on a general $\tilde Q$ equals the block times the column | $1.1\times10^{-16}$ |
| conjugation leaves the scalar coefficient and rotates the vector | $1.1\times10^{-16}$ |
| $L_{-\tilde u}=-L_{\tilde u}$, $\mathrm{Ad}_{-\tilde u}=\mathrm{Ad}_{\tilde u}$ | exact; $2\times10^{-16}$ |
| $L_{\lambda\tilde u}=\lambda L_{\tilde u}$, $\mathrm{Ad}_{\lambda\tilde u}=\mathrm{Ad}_{\tilde u}$ | exact |
| $24$ units: $24$ distinct $L$, $12$ distinct $\mathrm{Ad}$, all orthogonal of determinant one | exact; $10^{-12}$ |
| $L(\vec e_k)^{\mathsf T}=-L(\vec e_k)$, $L(\vec e_k)^{2}=-\mathrm I_4$ | exact |
| $L^{3}=-\mathrm I_4$ for the order-three element; three $3$-cycles with unit coefficients | $7\times10^{-16}$ |
| Peirce frame: $L$, $R$, $\mathrm{Ad}$ diagonal with $e^{\mp i\theta_{\mathrm{axr}}/2}$, $e^{\mp i\theta_{\mathrm{axr}}}$ | $0$ at three angles |
| $M_2(\tilde u)$ unitary, $\det=1$ | $1.1\times10^{-16}$ |
| $(L\tilde\Pi_{\mathrm{id},+})\tilde\Pi_{\mathrm{id},+}=L\tilde\Pi_{\mathrm{id},+}$; $(\tilde u\tilde\Pi_{\mathrm{id},+})^{2}\ne\tilde u\tilde\Pi_{\mathrm{id},+}$ | $0$; $0.0580$ |
| $\mathrm{Ad}_{\tilde u}\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+iR\vec e_z)$ | $3\times10^{-18}$ |
| $L_{\tilde u}(XY)\ne L_{\tilde u}(X)L_{\tilde u}(Y)$; $\mathrm{Ad}$ preserves the product | $1.0$; $0$ |
| $\det L=N^{2}$ on a general complex element | $10^{-14}$ |
| boost: $L_b$ not unitary; $\mathrm{Ad}_b$ has $e^{\pm\theta_{\mathrm{rpd}}}$ and preserves $\beta$ | $0.8881$; $10^{-16}$ |
| $L^{\mathsf T}=L_{\natural}$, $L^{\dagger}=L_{*}$, $R=DL^{\mathsf T}D$ | exact |
| lengths: $1,1,1$ for the three addresses; $2$ for $\mathrm{ad}_{\vec e_k}$, $2$ after conjugation | exact |

## Summary of Notation

| symbol | meaning |
|---|---|
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the coefficient basis, $\vec e_x\vec e_y=\vec e_z$, $\vec e_k^{2}=-e_t$ |
| $\tilde u=c\,e_t+s\,\vec n$ | a rotor: $c=\cos\tfrac{\theta_{\mathrm{axr}}}{2}$, $s=\sin\tfrac{\theta_{\mathrm{axr}}}{2}$, $\vec n$ real unit |
| $L_{\tilde u}$, $R_{\tilde u}$, $L_{\mathrm{axf}}(\tilde u)$, $R_{\mathrm{axf}}(\tilde u)$ | left and right multiplication, the operator and its axis-free array |
| $\mathrm{Ad}_{\tilde u}$ | the conjugation $L_{\tilde u}R_{\tilde u^{-1}}$, the rotor proper |
| $\mathsf A(\vec n)=[\vec n]_{\times}$ | the axial matrix, $\vec v\mapsto\vec n\times\vec v$ |
| $\mathrm{ad}_{\vec e_k}=L_{\vec e_k}-R_{\vec e_k}$ | the derivation of the unit, of length two |
| $M_2(\tilde Q)$ | the $2\times2$ display, $M(e_t)=\mathrm I_2$, $M(\vec e_k)=-i\sigma_k$ |
| $\tilde\Pi_{\mathrm{id},\pm}$, $\vec\Pi_{\mathrm{nil},\pm}$ | the Peirce frame of the root $i\vec e_z$ |
| $N$, $\langle\cdot\rangle_{*}$, $\beta$ | $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$; $\mathrm{Sc}(\tilde Q\tilde Q^{*})$; $\operatorname{Sc}(\tilde X\tilde Y)$ with Gram $D$ |
| $\natural$, $*$ | the quaternion conjugation $\tilde Q_0-\vec Q$; the composite $\bar{\ }\,\circ\,\natural$ |
| $c(M)$, $\ell$ | the Conway array and its rank, the length |

## Further Reading

- *The Meaning of $\mathrm{SU}(2)$ in the Endomorphisms of the Biquaternion Algebra*: the three copies, the brackets, the lengths, the rotor as the group of a spatial dimension.
- *Worked Cases for $\mathrm{SU}(3)$ inside the Endomorphisms of the Biquaternion Algebra*: the same exercise for the group of the vector part, where five of the eight directions have no biquaternion.
- *The $M_1\oplus M_3$ Corner of $M_4(\mathbb{C})$*, *Introduction to the Operators of the Biquaternion Algebra*, *Operators Acting on One Side*, *Operators Acting on Two Sides*: $L$, $R$, the words, the length.
- *Adjoint Pair of $L$ and $R$ Operators*, *The Hermitian Pair of Operators Acting on One Side*: the dagger, $\mathrm{Sd}_a$, and the natural conjugation.
- *The Four Forms and the Four Algebraic Norms over the Biquaternion Algebra*: the signatures $(8,0)$ and $(2,2)$ that §12 and §13 separate.
- *The Carriers, the Representation, the Spin and the Closure*: the Peirce frame, the weights, and the half angle read as a spectrum.
