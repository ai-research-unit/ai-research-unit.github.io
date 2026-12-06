# __Worked Cases for $\mathrm{U}(2)$ inside the Endomorphisms of the Biquaternion Algebra__

## Introduction

**Purpose.** *The Meaning of $\mathrm{U}(2)$ in the Endomorphisms of the Biquaternion Algebra* states the slice, the centre, the three copies and their dimensions. This note does the opposite. It takes one unitary element at a time, writes its arrays, and computes what it does to biquaternions. Every number below was produced by exact algebra on the sixteen Conway words and checked in floating point; the residuals are collected at the end.

**The carrier.** $\mathbb{B}$ has basis $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_x\vec e_y=\vec e_z$, cyclically, and $\vec e_k^{2}=-e_t$. An element is a column $\tilde Q=(Q_t,Q_x,Q_y,Q_z)$ of four complex numbers, the multiplicative norm is $\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, and the definite form is $\langle\tilde Q\rangle_{*}=|Q_t|^{2}+|Q_x|^{2}+|Q_y|^{2}+|Q_z|^{2}=\mathrm{Sc}(\tilde Q\tilde Q^{*})$.

**The group.** $\mathrm{U}(2)$ is the set of elements with $u^{*}u=e_t$, of the shape

$$
\tilde u=e^{i\alpha}\Bigl(\cos\tfrac{\theta_{\mathrm{axr}}}{2}\,e_t+\sin\tfrac{\theta_{\mathrm{axr}}}{2}\,\vec n\Bigr),\qquad \vec n\ \text{a real unit vector},\quad \alpha,\theta_{\mathrm{axr}}\in\mathbb{R},
$$

four real parameters. The phase $\alpha$ is central *at the element level*: it multiplies by a scalar and commutes with everything, but it is not a scalar of the algebra, so it does change the arrays. The group enters the operators at three addresses, as before: $L_{\tilde u}$, $R_{\tilde u}$, and $\mathrm{Ad}_{\tilde u}=L_{\tilde u}R_{\tilde u^{-1}}$.

**Four arrays, one element.** Every case below reads whichever of the four carries the information it needs.

| array | size | what it is |
|---|---|---|
| $L_{\mathrm{axf}}(\tilde u)$ | $4\times4$ complex | left multiplication in the coefficient basis, columns $\tilde u e_{\jmath}$ |
| $\mathrm{Ad}_{\tilde u}$ | $4\times4$ real | the conjugation, $\operatorname{diag}(1,R)$ with $R$ the rotation; it never sees the phase |
| $[\vec n]_{\times}$ | $3\times3$ real | the axial matrix inside $L$ |
| $\mathsf M_2(\tilde u)$ | $2\times2$ complex | the element as a matrix, $\mathsf M(e_t)=\mathrm I_2$, $\mathsf M(\vec e_k)=-i\sigma_k$ |

The Conway array is the fifth reading: the coefficients $c_{{\imath}{\jmath}}$ in $\mathrm{Ad}_{\tilde u}=\sum c_{{\imath}{\jmath}}e_{\imath}[\,]e_{\jmath}$, of rank the length $\ell$.

**The cases at a glance.**

| case | element | what it establishes |
|---|---|---|
| $0$ | $e^{i\alpha}e_t$ | the phase alone: four diagonal arrays, and a length-zero derivation |
| $1$ | $e^{i\alpha}(c\,e_t+s\,\vec n)$ | the general element: the phase multiplies both one-sided copies and cancels in the conjugation |
| $2$ | that element on given biquaternions | the three actions, row by row |
| $3$ | $e_t$, $iu$ | the kernels: $\{e_t\}$, $\{e_t\}$, $\mathrm{U}(1)$ |
| $4$ | the loop $\alpha:0\to2\pi$ | the four windings, and the sign as a point of the circle |
| $5$ | a general element | spectrum, trace, unitarity, determinant |
| $6$ | finite-order elements | the order of the element, of the display, of the rotation |
| $7$ | $i\vec e_k$ | the complex structures, the odd half, the Pauli displays |
| $8$ | any element in the Peirce frame | the two phases of the doublet |
| $9$ | the twenty-four real units | twenty-four displays, twelve conjugations, all of determinant one |
| $10$ | any element | what each copy preserves |
| $11$ | $\mathrm{ad}_{ie_t}$ | the zero of the length spectrum |
| $12$ | the Hermitian half | why unitarity is a slice and not a neighbourhood |
| $13$ | everything | what the fourth direction adds |

## 1. Case 0: The Phase Alone

**The element.** Take

$$
\alpha=\tfrac{\pi}{3},\qquad \tilde u=e^{i\pi/3}e_t=\bigl(\tfrac12+\tfrac{\sqrt3}{2}i\bigr)e_t .
$$

**The four arrays.** The phase commutes with every coefficient, so all three operators are scalar:

$$
L_{\tilde u}=R_{\tilde u}=e^{i\pi/3}\,\mathrm I_4,\qquad
\mathrm{Ad}_{\tilde u}=\mathrm I_4,\qquad
\mathsf M_2(\tilde u)=e^{i\pi/3}\,\mathrm I_2 .
$$

**The invariants.**

$$
\langle\tilde u\rangle_{\natural}=e^{2i\pi/3}=-\tfrac12+\tfrac{\sqrt3}{2}i,\qquad
\det L_{\tilde u}=e^{4i\pi/3}=-\tfrac12-\tfrac{\sqrt3}{2}i=\langle\tilde u\rangle_{\natural}^{2},
$$

both exact. So the display has determinant $e^{2i\alpha}$ and the left copy has determinant $e^{4i\alpha}$: on this element the two differ, which is the whole difference between one and two copies of the phase.

**The Conway arrays.** The left copy is one word and the conjugation is one word:

$$
c\bigl(L_{\tilde u}\bigr)=e^{i\pi/3}\,e_t e_t^{\mathsf T},\qquad
c\bigl(\mathrm{Ad}_{\tilde u}\bigr)=e_t e_t^{\mathsf T},\qquad
\ell=1,\ 1 .
$$

**The derivation.** The difference of the two one-sided words vanishes identically,

$$
\mathrm{ad}_{ie_t}=L_{ie_t}-R_{ie_t}=i\,\mathrm I_4-i\,\mathrm I_4=0,\qquad c\bigl(\mathrm{ad}_{ie_t}\bigr)=0,\qquad \ell=0 .
$$

**What the case establishes.** The phase is a direction of the group that acts on the algebra by a scalar and on the algebra's own operators by a scalar, and therefore acts **not at all** on the algebra by conjugation. It is the first element of the series with an address of length zero, and the address is the one that generates the rotations.

## 2. Case 1: A General Element, and the Phase in Front

**The element.** Take $\alpha=\tfrac{\pi}{4}$, $\theta_{\mathrm{axr}}=\tfrac{\pi}{3}$ and $\vec n=(1,1,0)/\sqrt2$:

$$
\tilde u=e^{i\pi/4}\Bigl(\cos\tfrac{\pi}{6}\,e_t+\sin\tfrac{\pi}{6}\,\tfrac{\vec e_x+\vec e_y}{\sqrt2}\Bigr)
=\bigl(\tfrac{\sqrt3}{2}+\tfrac{\sqrt3}{2}i\bigr)e_t+\bigl(\tfrac14+\tfrac14 i\bigr)\bigl(\vec e_x+\vec e_y\bigr),
$$

that is $\tilde u=(0.6124+0.6124i,\ 0.25+0.25i,\ 0.25+0.25i,\ 0)$.

**The left display.**

$$
L_{\mathrm{axf}}(\tilde u)=
\begin{pmatrix}
0.6124+0.6124i&-0.25-0.25i&-0.25-0.25i&0\\
0.25+0.25i&0.6124+0.6124i&0&-0.25-0.25i\\
0.25+0.25i&0&0.6124+0.6124i&0.25+0.25i\\
0&-0.25-0.25i&0.25+0.25i&0.6124+0.6124i
\end{pmatrix}.
$$

**The right display.** The same with the axial sign reversed in the off-diagonal of the vector block, as for $\mathrm{SU}(2)$:

$$
R_{\mathrm{axf}}(\tilde u)=
\begin{pmatrix}
0.6124+0.6124i&-0.25-0.25i&-0.25-0.25i&0\\
0.25+0.25i&0.6124+0.6124i&0&0.25+0.25i\\
0.25+0.25i&0&0.6124+0.6124i&-0.25-0.25i\\
0&0.25+0.25i&-0.25-0.25i&0.6124+0.6124i
\end{pmatrix}.
$$

**The factorisation.** Both displays are the rotor's display multiplied by the scalar:

$$
L_{\mathrm{axf}}(\tilde u)=e^{i\pi/4}L_{\mathrm{axf}}(\tilde q),\qquad
R_{\mathrm{axf}}(\tilde u)=e^{i\pi/4}R_{\mathrm{axf}}(\tilde q),
$$

exactly, entry by entry. **The phase does not change the shape of the one-sided arrays; it scales them.**

**The conjugation, and the cancellation.**

$$
\mathrm{Ad}_{\tilde u}=
\begin{pmatrix}
1&0&0&0\\
0&0.75&0.25&0.6124\\
0&0.25&0.75&-0.6124\\
0&-0.6124&0.6124&0.5
\end{pmatrix}
=\mathrm{Ad}_{\tilde q},
$$

real, with no trace of the phase: $\mathrm{Ad}_{\tilde u}=\mathrm{Ad}_{\tilde q}$ to $5.7\times10^{-16}$ for every $\alpha$ tried. The two scalar factors cancel between $L_{\tilde u}$ and $L_{\tilde u^{-1}}$.

**The invariants.**

$$
\operatorname{tr}L_{\mathrm{axf}}(\tilde u)=2.4495+2.4495i=4e^{i\pi/4}\cos\tfrac{\pi}{6},\qquad
\det L_{\mathrm{axf}}(\tilde u)=-1,\qquad
\det\mathsf M_2(\tilde u)=i=\langle\tilde u\rangle_{\natural},
$$

and $(-1)=i^{2}$: the determinant of the left copy is the square of the determinant of the display, and both are the norm or its square. Unitarity: $L^{\dagger}L-\mathrm I_4$ has norm $0$ exactly, and $\mathsf M_2^{\dagger}\mathsf M_2-\mathrm I_2$ likewise.

**The lesson.** One element, four arrays, and exactly one of them is blind to the phase. The phase is the only parameter that separates $L$ from $\mathrm{Ad}$.

## 3. Case 2: The Three Actions on Given Elements

**The element.** The $\tilde u$ of §2. The table gives $L\tilde Q$, $R\tilde Q$ and $\mathrm{Ad}\tilde Q$ in the coefficient order $(e_t,\vec e_x,\vec e_y,\vec e_z)$.

| $\tilde Q$ | $L\tilde Q$ | $R\tilde Q$ | $\mathrm{Ad}\tilde Q$ |
|---|---|---|---|
| $e_t$ | $(0.6124+0.6124i,\ 0.25+0.25i,\ 0.25+0.25i,\ 0)$ | same as $L$ | $(1,0,0,0)$ |
| $\vec e_x$ | $(-0.25-0.25i,\ 0.6124+0.6124i,\ 0,\ -0.25-0.25i)$ | $(-0.25-0.25i,\ 0.6124+0.6124i,\ 0,\ 0.25+0.25i)$ | $(0,\ 0.75,\ 0.25,\ -0.6124)$ |
| $i\vec e_x$ | $(0.25-0.25i,\ -0.6124+0.6124i,\ 0,\ 0.25-0.25i)$ | $(0.25-0.25i,\ -0.6124+0.6124i,\ 0,\ -0.25+0.25i)$ | $i\,(0,\ 0.75,\ 0.25,\ -0.6124)$ |
| $\tilde\Pi_{\mathrm{id},+}$ | $(0.3062+0.3062i,\ 0.25i,\ 0.25,\ -0.3062+0.3062i)$ | $(0.3062+0.3062i,\ 0.25,\ 0.25i,\ -0.3062+0.3062i)$ | $(0.5,\ 0.3062i,\ -0.3062i,\ 0.25i)$ |
| $e_t+i\vec e_z$ | $(0.6124+0.6124i,\ 0.5i,\ 0.5,\ -0.6124+0.6124i)$ | $(0.6124+0.6124i,\ 0.5,\ 0.5i,\ -0.6124+0.6124i)$ | $(1,\ 0.6124i,\ -0.6124i,\ 0.5i)$ |

**Reading the rows.**

*The unit.* $\mathrm{Ad}_{\tilde u}e_t=e_t$ for every element of the group, and $L_{\tilde u}e_t=R_{\tilde u}e_t=\tilde u$: the first column of each one-sided display is the element itself, phase included. So the conjugation fixes a line and the one-sided copies carry the element.

*The real vector.* Rows two and three: the left and right images of $\vec e_x$ agree except in the last coefficient, where the two differ by the sign of the axial term. Multiplying $\vec e_x$ by $i$ multiplies both one-sided images by $i$ and leaves the conjugated image's direction unchanged up to the same factor: **$L$ and $R$ are complex linear, $\mathrm{Ad}$ is real linear**.

*The idempotent.* Row four: the left and the right images differ again only in the axial slot, and the conjugated image is the projector of the rotated root, $\tfrac12(e_t+iR\vec e_z)$, exactly as in the $\mathrm{SU}(2)$ note: the phase cancels there.

*The null element.* Row five: $e_t+i\vec e_z$ has $\langle\cdot\rangle_{\natural}=0$; its three images keep norm zero, by multiplicativity for $L$ and $R$ and by the automorphism property for $\mathrm{Ad}$.

**What the case establishes.** Every entry of the two one-sided tables carries the phase $e^{i\alpha}$ as a common factor, which the table shows as the same complex multiplier $0.6124+0.6124i$; no entry of the third table does.

## 4. Case 3: The Kernels

**The three kernels.**

| address | kernel on $\mathrm{U}(2)$ | image | dimension of the image |
|---|---|---|---|
| $\tilde u\mapsto L_{\tilde u}$ | $\{e_t\}$ | a $4$-dimensional subgroup of $\mathrm{U}(4)$ | $4$ |
| $\tilde u\mapsto\mathsf M_2(\tilde u)$ | $\{e_t\}$ | $\mathrm{U}(2)$ itself | $4$ |
| $\tilde u\mapsto\mathrm{Ad}_{\tilde u}$ | $\mathrm{U}(1)=\{e^{i\alpha}e_t\}$ | $\mathrm{SO}(3)$ | $3$ |

**The count.** The group is four-dimensional, and the three images have dimensions $4,4,3$. Both one-sided addresses are faithful; the conjugation is a circle-to-one.

**The comparison with $\mathrm{SU}(2)$.** The same table for the rotor group had kernels $\{e_t\},\{e_t\},\{\pm e_t\}$ and image dimensions $3,3,3$. **Adding the phase changed exactly one row**, and it changed it from a two-point kernel to a circle: the determinant of the map $\mathrm{Ad}$ grew from $\{\pm e_t\}$ to $\mathrm{U}(1)$, and the quotient stayed $\mathrm{SO}(3)$.

**The fibre.** Over any rotation there is a circle of unitary elements, and the circle is the phase. Two of its points are the two preimages that $\mathrm{SU}(2)$ knew; the rest are new, and they are all invisible to the rotation. So "$\mathrm{U}(2)$ is a double cover of $\mathrm{SO}(3)$" is wrong in the precise sense and right in the coarse one: it is a circle bundle whose fibre contains the double cover's two points.

## 5. Case 4: The Loop, the Windings, and the Sign

**The loop.** Let $\alpha$ run from $0$ to $2\pi$ in $\tilde u(\alpha)=e^{i\alpha}e_t$ and read the loop through each address.

| address | value | winding |
|---|---|---|
| the element | $e^{i\alpha}e_t$ | $1$ |
| $\mathsf M_2$ | $e^{i\alpha}\mathrm I_2$ | $1$ |
| $\det\mathsf M_2$ | $e^{2i\alpha}$ | $2$ |
| $L_{\mathrm{axf}}$, $R_{\mathrm{axf}}$ | $e^{i\alpha}\mathrm I_4$ | $1$ |
| $\det L_{\mathrm{axf}}$ | $e^{4i\alpha}$ | $4$ |
| $\mathrm{Ad}$ | $\mathrm I_4$ | $0$ |

**The reading.** Six numbers for one loop. The element winds once, its display winds once, the determinant of the display winds twice, the display's own determinant winds four times, and the conjugation does not wind at all. **The winding of a determinant is the winding of the element multiplied by the dimension of the carrier**: twice for a $2\times2$ carrier, four times for a $4\times4$ one.

**The sign.** At $\alpha=\pi$ the loop passes through

$$
e^{i\pi}e_t=-e_t,
$$

which is the element that the $\mathrm{SU}(2)$ note calls "the full turn": the rotor path $\theta_{\mathrm{axr}}:0\to2\pi$ ends there. So **the endpoint of the rotor's full turn is a point of the phase circle**, and the loop that the rotor cannot close is closed by the phase. The rotor path is a path, the phase loop is a loop, and the second contains the endpoint of the first.

**What the case establishes.** The double-valuedness of $\mathrm{SU}(2)$ is not removed, it is **absorbed**: it becomes one point of a circle that $\mathrm{U}(2)$ carries, and the circle is the kernel of the conjugation. The price is that the loop does not contract, so the group is not simply connected; the rotor sphere inside it is.

## 6. Case 5: A General Element, Spectrum and Trace

**The claim.** For every $\alpha,\theta_{\mathrm{axr}}$ and real unit $\vec n$,

$$
L^{\dagger}L=\mathrm I_4,\qquad \det L=\langle\tilde u\rangle_{\natural}^{2}=e^{4i\alpha},\qquad
\operatorname{tr}L=4e^{i\alpha}\cos\tfrac{\theta_{\mathrm{axr}}}{2},
$$

$$
\operatorname{spec}L=\Bigl\{e^{i(\alpha-\theta_{\mathrm{axr}}/2)},\,e^{i(\alpha+\theta_{\mathrm{axr}}/2)}\Bigr\}\ \text{twice},\qquad
\operatorname{spec}\mathrm{Ad}=\Bigl\{1,\,1,\,e^{i\theta_{\mathrm{axr}}},\,e^{-i\theta_{\mathrm{axr}}}\Bigr\}.
$$

All checked on fifty random elements; the unitary residual is $4.4\times10^{-16}$, the trace residual $5.9\times10^{-16}$ and the determinant residual $6.7\times10^{-16}$.

**The table.** With $\vec n=(1,2,3)/\sqrt{14}$ and $\alpha=\tfrac{\pi}{4}$:

| $\theta_{\mathrm{axr}}$ | $\operatorname{tr}L$ | $\operatorname{spec}L$ | $\operatorname{spec}\mathrm{Ad}$ |
|---|---|---|---|
| $0$ | $4e^{i\pi/4}=2.828+2.828i$ | $e^{i\pi/4}$ four times | $1,1,1,1$ |
| $\tfrac{\pi}{3}$ | $3.464e^{i\pi/4}=2.449+2.449i$ | $e^{i(\pi/4\mp\pi/6)}$, twice each | $1,1,e^{\pm i\pi/3}$ |
| $\pi$ | $0$ | $e^{-i\pi/4},e^{-i\pi/4},e^{i3\pi/4},e^{i3\pi/4}$ | $1,1,-1,-1$ |
| $2\pi$ | $-4e^{i\pi/4}$ | $e^{i(\pi/4-\pi)}$ four times | $1,1,1,1$ |

**The reading.** The half angle and the whole angle behave as in the $\mathrm{SU}(2)$ case, and the phase moves the whole spectrum by a constant rotation. In the conjugation the phase is gone; in the one-sided copies it is a common factor. **One parameter, one factor, in two of the three addresses and in none of the third.**

**The parameter count.** $(\alpha,\theta_{\mathrm{axr}},\vec n)\mapsto\tilde u$ is four real dimensional, onto the unitary slice, and the chart has rank four. The four parameters are the four of $\mathfrak{u}(2)$; the group is a circle times a three-sphere with the sign identified.

## 7. Case 6: Finite Order, and Where It Lives

**The elements.** Take $\tilde w=\tfrac12(e_t+\vec e_x+\vec e_y+\vec e_z)$, the order-three rotor of the $\mathrm{SU}(2)$ note, and multiply it by phases.

| element | order of the element | order of $L$ | order of $\mathrm{Ad}$ | $\langle\cdot\rangle_{\natural}$ |
|---|---|---|---|---|
| $\tilde w$ | $6$ | $6$ | $3$ | $1$ |
| $i\tilde w$ | $12$ | $12$ | $3$ | $-1$ |
| $e^{i\pi/3}\tilde w$ | $3$ | $3$ | $3$ | $e^{2i\pi/3}$ |
| $e^{i\pi/6}\tilde w$ | $12$ | $12$ | $3$ | $e^{i\pi/3}$ |
| $e^{i\pi/3}e_t$ | $6$ | $6$ | $1$ | $e^{2i\pi/3}$ |
| $e^{i\pi/2}e_t=ie_t$ | $4$ | $4$ | $1$ | $-1$ |
| $i\vec e_z$ | $2$ | $2$ | $2$ | $-1$ |

**The reading.** Three different orders, and each of them says something.

*The element and its display have the same order.* $L$ is faithful, so nothing is lost: the order of an element is the order of its left multiplication. That is the statement "the display is not a covering" in its finite form.

*The phase changes the order of the element and not the order of the rotation.* $i\tilde w$ has order twelve where $\tilde w$ has order six, because $i$ contributes a factor four and $\tilde w$ a factor six, with two in common. The rotation stays at order three. **So the phase is not decoration: it moves the element inside its own fibre.**

*The pure phase has the order of its angle.* $e^{i\pi/3}e_t$ has order six, $ie_t$ order four, $e^{2i\pi/3}e_t$ order three: the circle is a circle of finite orders, and any order can be produced.

**What the case establishes.** In $\mathrm{SU}(2)$ the only finite datum of the centre was the sign, of order two. In $\mathrm{U}(2)$ the centre is a full circle, and a finite subgroup of it can have any order; multiplying a rotor by a root of unity raises its order accordingly, and never changes its rotation.

## 8. Case 7: The Complex Structures, and the Odd Half

**The elements.** With $\vec n=\vec e_k$ and $\alpha=\tfrac{\pi}{2}$,

$$
i\vec e_k\in\mathrm{U}(2),\qquad (i\vec e_k)^{2}=e_t,\qquad (i\vec e_k)^{*}=i\vec e_k,\qquad \langle i\vec e_k\rangle_{\natural}=-1,
$$

all exact: each is unitary, Hermitian, an involution, and of determinant minus one.

**The displays.**

$$
\mathsf M_2(i\vec e_x)=\sigma_1,\qquad \mathsf M_2(i\vec e_y)=\sigma_2,\qquad \mathsf M_2(i\vec e_z)=\sigma_3 .
$$

So **the Pauli matrices are the displays of three elements of $\mathrm{U}(2)$**, and those elements are not in $\mathrm{SU}(2)$, because their determinant is minus one. The corpus's refusal of the Pauli array is a refusal of a *basis*, not of an element: the three elements exist, the choice among them does not.

**The whole odd half.** The determinant is onto the circle, so the elements of determinant $-1$ are the slice $\alpha=\tfrac{\pi}{2}$:

$$
\{u:\ \langle u\rangle_{\natural}=-1\}=i\,\mathrm{SU}(2)=\{i\tilde q:\ \tilde q\ \text{a real rotor}\},
$$

a three-sphere, the other half of the group. The Hermitian ones among them are the complex structures:

$$
\{u\in\mathrm{U}(2):\ u=u^{*}\}=\{\pm e_t\}\ \cup\ \{i\vec n:\ |\vec n|=1\},
$$

two points and a two-sphere.

**Why the classification is exactly that.** Write a Hermitian element as $u=a\,e_t+i\vec v$ with $a$ real and $\vec v$ real. Then

$$
u^{2}=(a^{2}+|\vec v|^{2})\,e_t+2a\,i\vec v,
$$

so $u^{2}=e_t$ forces $2a\vec v=0$ and $a^{2}+|\vec v|^{2}=1$: either $\vec v=0$ and $a=\pm1$, or $a=0$ and $|\vec v|=1$. The two cases are the two displayed families, and there is no third.

**What the case establishes.** The determinant splits the group in half, and the odd half is where the complex structures live. A diagonal generator of the display is a choice of one of them, so the display's "preferred axis" is an element of the odd half — an object that $\mathrm{SU}(2)$ does not contain and $\mathrm{U}(2)$ does.

## 9. Case 8: The Peirce Frame, and the Two Phases of the Doublet

**The frame.** With the root $\vec\Xi=i\vec e_z$,

$$
\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec e_z),\quad
\vec\Pi_{\mathrm{nil},+}=\tfrac12(i\vec e_x+\vec e_y),\quad
\vec\Pi_{\mathrm{nil},-}=\tfrac12(i\vec e_x-\vec e_y),\quad
\tilde\Pi_{\mathrm{id},-}=\tfrac12(e_t-i\vec e_z).
$$

**The three displays.** For $\tilde u=e^{i\alpha}(c\,e_t+s\,\vec e_z)$,

$$
L_{\tilde u}\big|_{\text{Peirce}}=\operatorname{diag}\bigl(e^{i(\alpha-\theta_{\mathrm{axr}}/2)},\,e^{i(\alpha+\theta_{\mathrm{axr}}/2)},\,e^{i(\alpha-\theta_{\mathrm{axr}}/2)},\,e^{i(\alpha+\theta_{\mathrm{axr}}/2)}\bigr),
$$

$$
R_{\tilde u}\big|_{\text{Peirce}}=\operatorname{diag}\bigl(e^{i(\alpha-\theta_{\mathrm{axr}}/2)},\,e^{i(\alpha-\theta_{\mathrm{axr}}/2)},\,e^{i(\alpha+\theta_{\mathrm{axr}}/2)},\,e^{i(\alpha+\theta_{\mathrm{axr}}/2)}\bigr),
$$

$$
\mathrm{Ad}_{\tilde u}\big|_{\text{Peirce}}=\operatorname{diag}\bigl(1,\,e^{i\theta_{\mathrm{axr}}},\,e^{-i\theta_{\mathrm{axr}}},\,1\bigr),
$$

all exact at three parameter sets; at $\alpha=0.7$, $\theta_{\mathrm{axr}}=1.1$ the four entries of $L$ are $0.9888+0.1494i$, $0.3153+0.9490i$, and their repeats. **The conjugation is the rotor's diagonal, unchanged by the phase; the two one-sided copies are the rotor's diagonal with the phase added to every entry.**

**The doublet.** On the left ideal $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$, of dimension two,

$$
L_{\tilde u}\big|_{S_+}=\operatorname{diag}\bigl(e^{i(\alpha-\theta_{\mathrm{axr}}/2)},\,e^{i(\alpha+\theta_{\mathrm{axr}}/2)}\bigr),\qquad
\det=e^{2i\alpha}=\langle\tilde u\rangle_{\natural},\qquad \text{ratio}=e^{i\theta_{\mathrm{axr}}},
$$

exact. The two entries are the two phases of the doublet; their product is the determinant of the element and their ratio is the rotation.

**The reading.** A single complex number has one phase, and a pair has two. The pair's two phases are independent, and the group that produces them is four-dimensional: **one parameter for the sum and one for the difference, plus the two of the axis**, and the axis is what the difference needs in three dimensions. So

$$
\mathrm{U}(2)\ \text{on the doublet}=\bigl(\text{mean phase}\bigr)\times\bigl(\text{rotation}\bigr),
$$

and $\mathrm{SU}(2)$ is the part that fixes the mean. The one-parameter family that $\mathrm{SU}(2)$ was missing is the mean phase, and it is the direction that the conjugation cannot see, because a mean phase is a scalar and a scalar commutes.

**What the case establishes.** The fourth direction is not an extra rotation: it is the overall phase of the two-component carrier. It acts on the doublet by $e^{i\alpha}$ and on the triplet by $1$, and those two statements are one computation in two frames.

## 10. Case 9: The Twenty-Four Real Units, and the Circle They Sit On

**The elements.** The twenty-four real unit quaternions, all of them in $\mathrm{U}(2)$ because they are all in $\mathrm{SU}(2)$:

$$
\pm e_t,\quad \pm\vec e_k,\quad \tfrac12(\pm e_t\pm\vec e_x\pm\vec e_y\pm\vec e_z).
$$

**The count.** $24$ distinct left displays, $12$ distinct conjugations, all of determinant one, all with $\langle\cdot\rangle_{\natural}=1$. Verified exactly, as in the $\mathrm{SU}(2)$ note.

**The phase reading.** Since $-\tilde q=e^{i\pi}\tilde q$, the twenty-four units are **twelve elements read at two points of the phase circle**, $\alpha=0$ and $\alpha=\pi$. The double cover's two preimages of a rotation are the two ends of a diameter of the circle, and the other points of the diameter are the new unitary elements with the same rotation.

**The fibre, drawn.** Over each of the twelve tetrahedral rotations there is a circle $\{e^{i\alpha}\tilde q\}$; the two real units $\pm\tilde q$ sit at $\alpha=0$ and $\alpha=\pi$, and the whole circle conjugates by the same rotation. So the finite subgroup $2T$ of the rotor sphere is a subset of a four-dimensional group, and its image in $\mathrm{SO}(3)$ is $T$: the same two-to-one as before, embedded in a circle-to-one.

**What the case establishes.** The corpus's count of twenty-four remains a count of twenty-four displays and twelve rotations, and the phase adds a continuum between each pair, none of which changes the rotation and all of which changes the display.

## 11. Case 10: What Each Copy Preserves

**The table.** The $\tilde u$ of §2, the phase included.

| structure | $L_{\tilde u}$ | $R_{\tilde u}$ | $\mathrm{Ad}_{\tilde u}$ |
|---|---|---|---|
| the product | no ($L_{\tilde u}e_t=\tilde u\neq e_t$) | no | yes ($0$) |
| the norm $\langle\cdot\rangle_{\natural}$ | up to $e^{2i\alpha}$ | up to $e^{2i\alpha}$ | yes |
| the definite form $\langle\cdot\rangle_{*}$ | yes | yes | yes |
| the scalar part | no | no | yes |
| the centre $\mathbb{C}e_t$ | no | no | yes |
| the left ideals | yes | no | yes, permuted |
| the idempotents | no | no | yes, permuted |
| the null cone | yes | yes | yes |

**The one new row.** In the $\mathrm{SU}(2)$ note the norm was preserved **exactly** by the one-sided copies, because $N(\tilde u)=1$. Here the same multiplicative law gives

$$
\langle L_{\tilde u}\tilde Q\rangle_{\natural}=\langle\tilde u\rangle_{\natural}\langle\tilde Q\rangle_{\natural}=e^{2i\alpha}\langle\tilde Q\rangle_{\natural},
$$

so the norm is preserved up to a complex factor of modulus one, verified exactly: $N(\tilde u\tilde Q)=e^{2i\alpha}N(\tilde Q)$ and not $N(\tilde Q)$. **The phase is exactly the failure of the one-sided copies to preserve the norm**, and it is the only failure: the definite form, which is what unitarity is about, is preserved by all three addresses.

**The consequence.** A property stated with $N$ is preserved by the rotor and not by the phase, so a phase cannot be a symmetry of a statement written with the multiplicative norm. A property stated with $\langle\cdot\rangle_{*}$ is preserved by everything, so it cannot detect the phase either. What detects the phase is the module: a carrier acted on by $L$ or $R$ but not by scalars.

## 12. Case 11: The Zero of the Length Spectrum

**The addresses of the four directions.**

| generator | as a left word | as a right word | as a derivation |
|---|---|---|---|
| $i e_t$ | $i\,e_t[\,]e_t$ | $i\,e_t[\,]e_t$ | $0$ |
| $\vec e_k$ | $\vec e_k[\,]e_t$ | $e_t[\,]\vec e_k$ | $\vec e_k[\,]e_t-e_t[\,]\vec e_k$ |
| $\ell$ | $1$ | $1$ | $0$ for the first, $2$ for the others |

**The Conway arrays.** The derivation of the phase has the zero array,

$$
c\bigl(\mathrm{ad}_{ie_t}\bigr)=0_{4\times4},\qquad \ell=0,
$$

and the derivation of an axis has the two-word array

$$
c\bigl(\mathrm{ad}_{\vec e_x}\bigr)=
\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
\qquad \ell=2,
$$

both exact. So along the four directions of $\mathfrak{u}(2)$ the lengths of the derivations are $0,2,2,2$, and along the same four the lengths of the one-sided copies are $1,1,1,1$.

**The reading.** The length is a property of the address and not of the direction: the same direction has length one as a multiplication and length zero as a derivation. In $\mathrm{SU}(2)$ the two numbers were $1$ and $2$; here they are $1$ and $0$, and the difference is that the phase is central and the axes are not.

**What the case establishes.** The length spectrum of $\mathrm{U}(2)$ is $\{0,1,2\}$, and each value is attained: $0$ on the centre's derivation, $1$ on every group element and every one-sided generator, $2$ on the triple's derivations. The minimum is the kernel, which is the cleanest statement of what the centre is.

## 13. Case 12: The Compact Core, and the Half That Is Not In It

**The exponentials of the eight directions.** Four of the eight real directions exponentiate into the group and four do not:

$$
\exp(t\,i e_t)=e^{it}e_t,\qquad \exp(t\,\vec e_k)=\cos t\,e_t+\sin t\,\vec e_k,
$$

both unitary for every $t$, whereas

$$
\exp(t\,e_t)=e^{t}e_t,\qquad \exp(t\,i\vec e_x)=\cosh t\,e_t+i\sinh t\,\vec e_x,
$$

both Hermitian and neither unitary. At $t=1$: $\exp(e_t)=2.7183\,e_t$ with $\langle\cdot\rangle_{\natural}=7.389$ and $|u^{*}u-e_t|=6.389$; $\exp(i\vec e_x)=1.5431+1.1752i\,\vec e_x$ with $\langle\cdot\rangle_{\natural}=1$ and $|u^{*}u-e_t|=3.627$.

**The reading of the second pair.** The boost has **norm one and determinant one** and is still not in $\mathrm{U}(2)$:

$$
\langle\exp(t\,i\vec e_x)\rangle_{\natural}=\cosh^{2}t-\sinh^{2}t=1,\qquad u^{*}u=\cosh 2t+\sinh 2t\,i\vec e_x\neq e_t .
$$

So $\det=1$ is not unitarity, and the pair of conditions must be read as one condition on the Hermitian part and one on the absolute value of the determinant. **The boost is the element that separates the two**, exactly as in the $\mathrm{SU}(2)$ note, and here it separates them inside a group that already has a determinant circle: the circle is the *absolute* value of the determinant, and the boost is the element of determinant one that is not on it.

**The three strata, in one display.**

$$
\underbrace{\{u:\ \langle u\rangle_{\natural}=1\}}_{\text{rotor and boost}},\qquad \supset\qquad
\underbrace{\{u:\ u^{*}u=e_t\}}_{\mathrm{U}(2)},\qquad \supset\qquad
\underbrace{\{u:\ u^{*}u=e_t,\ \langle u\rangle_{\natural}=1\}}_{\mathrm{SU}(2)} .
$$

The first is the norm-one hypersurface, the second the compact slice, the third its intersection with the first; and the phase is the difference between the second and the third.

**The derivative of the determinant.** At the identity the two directions behave as the trace says they do:

$$
\det(\mathrm I_4+tL_X)=1+t\operatorname{tr}L_X+O(t^{2}),
$$

verified for $X=ie_t$ and $X=\vec e_x$ to the truncation order. Since $\operatorname{tr}L_X=4\,\mathrm{Sc}(X)$, the direction that changes the determinant is the direction with non-zero scalar part, and that is the central one: **the determinant is the exponential of the trace, and the trace is the phase.**

**What the case establishes.** Unitarity is a slice, not a neighbourhood: the group has no interior in the algebra, the four Hermitian directions leave it immediately, and one of them leaves it while keeping the determinant at one.

## 14. Case 13: What the Fourth Direction Adds

**The comparison, row by row.** The same table for the two groups, everything computed above.

| | $\mathrm{SU}(2)$ | $\mathrm{U}(2)$ |
|---|---|---|
| dimension | $3$ | $4$ |
| centre | $\{\pm e_t\}$ | $\mathrm{U}(1)$ |
| Killing form | negative definite | rank $3$, radical the phase |
| ambient trace form | $-\tfrac12\delta_{ab}$ on three | $-\tfrac12\delta_{ab}$ on four |
| $\dim L,\dim R,\dim\mathrm{ad}$ | $3,3,3$ | $4,4,3$ |
| $L\cap R$ | $0$ | $\mathbb{R}(i\mathrm I_4)$ |
| $L+R$ | $\mathfrak{so}(4)$, $\dim 6$ | $\dim 7$ |
| lengths | $1,1,2$ | $1,1,(0,2)$ |
| kernel of $\mathrm{Ad}$ | $\{\pm e_t\}$ | $\mathrm{U}(1)$ |
| determinant of the display | $1$ | $e^{2i\alpha}$ |
| spectrum of $L$ | $e^{\mp i\theta_{\mathrm{axr}}/2}$, twice | $e^{i(\alpha\mp\theta_{\mathrm{axr}}/2)}$, twice |
| on the doublet | ratio $e^{i\theta_{\mathrm{axr}}}$ only | product $e^{2i\alpha}$ and ratio $e^{i\theta_{\mathrm{axr}}}$ |
| complex structures in the group | no | yes, a two-sphere of them |

**The one sentence.** $\mathrm{SU}(2)$ is the rotor; $\mathrm{U}(2)$ is the rotor and the phase of the doublet; the phase is the one direction that no operation on the algebra can see, and therefore the one direction that only a carrier can.

**The check that decides.** Three numbers, and each of them is a test of the whole note: $\mathrm{Ad}_{e^{i\alpha}e_t}=\mathrm I_4$ for every $\alpha$; $\det\mathsf M_2(e^{i\alpha}e_t)=e^{2i\alpha}$ for every $\alpha$; $\mathrm{ad}_{ie_t}=0$. The first says the algebra is blind, the second says the display is not, the third says the blindness is exactly the kernel.

## Verification

All numbers above were computed on the sixteen Conway words in the coefficient basis, with $\mathsf M(\vec e_k)=-i\sigma_k$, symbolically where a formula is claimed and in floating point everywhere.

| check | residual |
|---|---|
| $u^{*}u=e_t$ on $200$ random elements; closure under the product | $4.4\times10^{-16}$; $6.7\times10^{-16}$ |
| every element is $e^{i\alpha}$ times a real rotor; the chart has rank $4$ | $2.0\times10^{-16}$; rank $4$ |
| $L_{\tilde u}=e^{i\alpha}L_{\tilde q}$, $R_{\tilde u}=e^{i\alpha}R_{\tilde q}$, entry by entry | $2.0\times10^{-16}$ |
| $\mathrm{Ad}_{\tilde u}=\mathrm{Ad}_{\tilde q}$, independent of the phase | $5.7\times10^{-16}$ |
| $L^{\dagger}L=\mathrm I_4$, $\det L=\langle u\rangle_{\natural}^{2}=e^{4i\alpha}$ | $4.4\times10^{-16}$; $6.7\times10^{-16}$ |
| $\operatorname{tr}L=4e^{i\alpha}\cos\tfrac{\theta_{\mathrm{axr}}}{2}$; $\operatorname{spec}L=\{e^{i(\alpha\mp\theta_{\mathrm{axr}}/2)}\}$ twice | $5.9\times10^{-16}$ |
| windings along the phase loop: element $1$, $\det\mathsf M_2$ $2$, $\det L$ $4$, $\mathrm{Ad}$ $0$ | $1,2,4,0$ |
| $\mathrm{ad}_{ie_t}=0$; $c(\mathrm{ad}_{ie_t})=0$; $c(\mathrm{ad}_{\vec e_x})$ of rank $2$ | exact |
| $\ell(L)=\ell(R)=\ell(\mathrm{Ad})=1$; $\ell(\mathrm{ad}_{ie_t})=0$; $\ell(\mathrm{ad}_{\vec e_k})=2$ | exact, $30$ draws |
| $L(\mathfrak{u}(2))\cap R(\mathfrak{u}(2))=\mathbb{R}(i\mathrm I_4)$; sum of dimension $7$ | one zero singular value |
| $24$ real units: $24$ displays, $12$ conjugations, all of determinant one | exact |
| $-\tilde q=e^{i\pi}\tilde q$ and $\mathrm{Ad}_{-\tilde q}=\mathrm{Ad}_{\tilde q}$ for all $24$ | exact |
| $(i\vec e_k)^{2}=e_t$, $(i\vec e_k)^{*}=i\vec e_k$, $\mathsf M_2(i\vec e_k)=\sigma_k$, $\det=-1$ | exact |
| $\mathrm{U}(2)\cap\{u=u^{*}\}=\{\pm e_t\}\cup\{i\vec n\}$ | classification and spot checks |
| Peirce frame: $L$, $R$, $\mathrm{Ad}$ diagonal with $e^{i(\alpha\mp\theta_{\mathrm{axr}}/2)}$ and $e^{\mp i\theta_{\mathrm{axr}}}$ | $1.1\times10^{-16}$ at three parameter sets |
| block determinant on $S_+$ equals $\langle u\rangle_{\natural}$ | $1.1\times10^{-16}$ |
| $\langle L_{\tilde u}\tilde Q\rangle_{\natural}=e^{2i\alpha}\langle\tilde Q\rangle_{\natural}$; $\langle\cdot\rangle_{*}$ preserved | $0$; $0$ |
| orders: $\tilde w$ $6$, $i\tilde w$ $12$, $e^{i\pi/3}\tilde w$ $3$, $ie_t$ $4$, $i\vec e_z$ $2$ | exact |
| $\exp(t\,ie_t)$, $\exp(t\vec e_k)$ unitary; $\exp(t e_t)$, $\exp(t i\vec e_x)$ not | $6.4$; $3.6$ at $t=1$ |
| $\langle\exp(t i\vec e_x)\rangle_{\natural}=1$ while $u^{*}u\neq e_t$ | exact |

## Summary of Notation

| symbol | meaning |
|---|---|
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the coefficient basis, $\vec e_x\vec e_y=\vec e_z$, $\vec e_k^{2}=-e_t$ |
| $\tilde u=e^{i\alpha}(c\,e_t+s\,\vec n)$ | a unitary element: phase $\alpha$, half angle $\theta_{\mathrm{axr}}/2$ |
| $L_{\tilde u}$, $R_{\tilde u}$, $L_{\mathrm{axf}}$, $R_{\mathrm{axf}}$ | the two multiplications, operator and array |
| $\mathrm{Ad}_{\tilde u}$ | the conjugation $L_{\tilde u}R_{\tilde u^{-1}}$, blind to the phase |
| $\mathsf M_2(\tilde Q)$ | the $2\times2$ display, $\mathsf M(e_t)=\mathrm I_2$, $\mathsf M(\vec e_k)=-i\sigma_k$ |
| $\langle\cdot\rangle_{\natural}$, $\langle\cdot\rangle_{*}$ | $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$; $\mathrm{Sc}(\tilde Q\tilde Q^{*})$ |
| $\mathrm{ad}_{\tilde Q}$ | $L_{\tilde Q}-R_{\tilde Q}$, of length $0$ at the phase and $2$ at the axes |
| $\tilde\Pi_{\mathrm{id},\pm}$, $\vec\Pi_{\mathrm{nil},\pm}$ | the Peirce frame of the root $i\vec e_z$ |
| $c(M)$, $\ell$ | the Conway array and its rank |
| ${}^{*}$, ${}^{\natural}$ | $\bar{\cdot}\circ{}^{\natural}$, and the quaternion conjugation |

## Further Reading

- *The Meaning of $\mathrm{U}(2)$ in the Endomorphisms of the Biquaternion Algebra*: the same content as statements rather than cases.
- *Worked Cases for $\mathrm{SU}(2)$ inside the Endomorphisms of the Biquaternion Algebra*: the same cases without the phase.
- *The Meaning of $\mathrm{SU}(2)$ in the Endomorphisms of the Biquaternion Algebra*: the chain $8\to4\to3$, the three copies, and the double cover.
- *The Spin-One Anti-Hermitian Subspace*: $\mathfrak{u}(2)$ as the closure of the spin-one subspace.
- *The Endomorphisms of the Biquaternion Algebra*: the derivations inner, and the kernel of $\mathrm{ad}$ at the centre.
- *Operators Acting on One Side*, *Operators Acting on Two Sides*: the words and the length.
- *The Carriers, the Representation, the Spin and the Closure*: the Peirce frame and the weights, here shifted by the phase.
- *The Four Forms and the Four Algebraic Norms over the Biquaternion Algebra*: why norm one and unitarity are different conditions.
