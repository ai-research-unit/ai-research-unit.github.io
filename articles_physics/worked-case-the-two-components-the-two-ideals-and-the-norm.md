# __Worked Case: The Two Components, the Two Ideals and the Norm__

## Introduction

This worked case answers one question with arithmetic: when an article writes $\tilde\Xi_L$ or $\tilde\Xi_R$, what element of $\mathbb{B}$ is meant, what are its four complex coefficients, and how does one check that a given four-tuple is one of them.

The answer needs a warning first, because the corpus uses the two letters in two ways and both are correct in their place.

**Use one, the value.** $\tilde\Xi_L$ is an element whose value is $L$ and $\tilde\Xi_R$ an element whose value is $R$, the value being read by the frame's third direction, $\tilde X\vec e_z=-i\tilde X$ for $L$ and $\tilde X\vec e_z=+i\tilde X$ for $R$. The test is one right multiplication by one element — equivalently the sign of the involution $iR_{\vec e_z}$ — so it names the axis and no basis of $\mathbb{B}$, and it returns the same two subspaces whatever coordinates are used to print them. Here each letter names a two-complex-dimensional subspace of $\mathbb{B}$, and every example below can be checked by one multiplication.

**Use two, the component.** In the chiral pair of *The Free Dirac Equation in Biquaternionic Form* the letters name the two *components* of a factorised system, fixed before any frame is chosen, and they carry no value: the gradient multiplies on the left and therefore keeps the value, so a pair whose two lines equated a value-$L$ part with a value-$R$ part would have only the zero solution. §*The Letters Without a Value* is that use, with examples.

Everything below is computed in one frame, one family and one basis — the coefficient basis $e_t,\vec e_x,\vec e_y,\vec e_z$, which is not Hermitian element by element — declared once in §*The Frame*. The four-tuples are coordinates in that basis, and a reader who re-expands in another basis gets different four-tuples for the same elements and the same two values. All numbers were recomputed in the coefficient basis over $\mathbb{C}$, with the units represented by $2\times2$ matrices and left and right multiplication built as $4\times4$ matrices; the residuals are printed in §*Checks*.

## The Frame

The units are the coefficient basis $e_t,\vec e_x,\vec e_y,\vec e_z$ of *Algebra and Element Conventions*, with the central $i$ and the product of the quaternion units. One frame is declared, and its third direction is $\vec e_z$. One family of idempotents is declared with it:

$$
\tilde\Pi_{\mathrm{id},++}=\frac{e_t+i\vec e_z}{2},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{e_t-i\vec e_z}{2}.
$$

The family is complete, orthogonal and idempotent, and it is one point of a four-real-parameter family (*Peirce Decompositions of the Biquaternion Algebra*, §*Example: The Standard Family*). The Peirce basis is completed by one element in each mixed line,

$$
\vec\Pi_{\mathrm{nil},+-}=\frac{i\vec e_x-\vec e_y}{2}\in\mathbb{B}_{+-},\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac{i\vec e_x+\vec e_y}{2}\in\mathbb{B}_{-+},
$$

normalized so that the two products return the idempotents. The products that every example uses are

$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}^{2}=\vec\Pi_{\mathrm{nil},-+}^{2}=0,
$$

and the mixed elements are nilpotent. The four elements are the four $2\times2$ matrix units and they are the whole Peirce basis.

**The two columns.** The spinor spaces are the two Peirce columns,

$$
S_+=\mathbb{B}_{++}\oplus\mathbb{B}_{-+}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{B}_{-+},\qquad
S_-=\mathbb{B}_{+-}\oplus\mathbb{B}_{--}=\mathbb{B}_{+-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--},
$$

each of complex dimension two, and $\mathbb{B}=S_+\oplus S_-$ as a left module. In the adapted bases $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ of $S_+$ and $(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$ of $S_-$ a spinor has two coordinates and no more.

**The coefficient table.** Every example is a four-tuple $(Q_t,Q_x,Q_y,Q_z)$ of the display $\tilde X=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The four basis elements of the frame are

| element | $Q_t$ | $Q_x$ | $Q_y$ | $Q_z$ |
|---|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\tfrac12$ | $0$ | $0$ | $\tfrac{i}{2}$ |
| $\vec\Pi_{\mathrm{nil},-+}$ | $0$ | $\tfrac{i}{2}$ | $\tfrac12$ | $0$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $0$ | $\tfrac{i}{2}$ | $-\tfrac12$ | $0$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $\tfrac12$ | $0$ | $0$ | $-\tfrac{i}{2}$ |

## The Two Tests

**One multiplication.** The value of an element is read by multiplying it on the right by $\vec e_z$:

$$
\tilde X\vec e_z=-i\tilde X\ \Longrightarrow\ \text{value }L,\qquad
\tilde X\vec e_z=+i\tilde X\ \Longrightarrow\ \text{value }R .
$$

Expanding the multiplication of the units, $e_t\vec e_z=\vec e_z$, $\vec e_x\vec e_z=-\vec e_y$, $\vec e_y\vec e_z=\vec e_x$, $\vec e_z\vec e_z=-e_t$, the test becomes two scalar conditions on the four coefficients,

$$
\text{value }L:\quad Q_z=iQ_t\quad\text{and}\quad Q_y=-iQ_x,
$$

$$
\text{value }R:\quad Q_z=-iQ_t\quad\text{and}\quad Q_y=+iQ_x .
$$

**Why two conditions.** Each is one complex equation, so each cuts the four-dimensional algebra down to two complex dimensions. That is the whole content of "a minimal left ideal": two of the four coefficients are free, and the other two are determined by them up to the choice of value. An element that satisfies neither is neither, and is the sum of one part of each value.

**The tests are frame-dependent.** The conditions use $\vec e_z$ and the pair $(\vec e_x,\vec e_y)$ together, so they are read in the declared frame. Move the frame and the same element changes value; nothing about the element has changed. This is why the corpus declares a frame once and never again.

## The General Form of Each Letter

**Value $L$.** Every element of $S_+$ is

$$
\tilde\Xi_L=a\,\tilde\Pi_{\mathrm{id},++}+c\,\vec\Pi_{\mathrm{nil},-+}\,,\qquad a,c\in\mathbb{C},
$$

and in coefficients,

$$
\tilde\Xi_L=\frac{a}{2}e_t+\frac{ic}{2}\vec e_x+\frac{c}{2}\vec e_y+\frac{ia}{2}\vec e_z
=\Bigl(\tfrac{a}{2},\ \tfrac{ic}{2},\ \tfrac{c}{2},\ \tfrac{ia}{2}\Bigr).
$$

**Value $R$.** Every element of $S_-$ is

$$
\tilde\Xi_R=b\,\vec\Pi_{\mathrm{nil},+-}+d\,\tilde\Pi_{\mathrm{id},--}\,,\qquad b,d\in\mathbb{C},
$$

and in coefficients,

$$
\tilde\Xi_R=\frac{d}{2}e_t+\frac{ib}{2}\vec e_x-\frac{b}{2}\vec e_y-\frac{id}{2}\vec e_z
=\Bigl(\tfrac{d}{2},\ \tfrac{ib}{2},\ -\tfrac{b}{2},\ -\tfrac{id}{2}\Bigr).
$$

**Reading the coordinates back.** For an element already known to be of value $L$, the two Peirce coordinates are $a=2Q_t$ and $c=2Q_y$, and the other two coefficients are then forced; for an element of value $R$, $d=2Q_t$ and $b=-2Q_y$. Nothing else is needed. The diagonal coordinate ($a$ or $d$) is intrinsic to the spinor and the mixed coordinate ($c$ or $b$) is a coordinate in the mixed line, so it moves under the frame group while the element does not (*The Polarized Module of the Biquaternion Algebra*, §*The Indefinite Form*).

**The four parameters, counted twice.** Four complex numbers are the whole element. Read as one value and its complement, they are $2+2$; read as the pair $(a,c)$ of one value, they are two. Both counts are correct and they answer different questions.

## Examples of $\tilde\Xi_L$

Eight elements of $S_+$, each with its two Peirce coordinates, its coefficients, and the two tests. The last column is the value test applied to the element itself; the vanishing of the $R$ test is the statement that the element is not in the other value.

| $a$ | $c$ | $\tilde\Xi_L$ in units | $(Q_t,Q_x,Q_y,Q_z)$ | $L$ | $R$ |
|---|---|---|---|---|---|
| $1$ | $0$ | $\tilde\Pi_{\mathrm{id},++}$ | $(\tfrac12,0,0,\tfrac{i}{2})$ | yes | no |
| $0$ | $1$ | $\vec\Pi_{\mathrm{nil},-+}$ | $(0,\tfrac{i}{2},\tfrac12,0)$ | yes | no |
| $1$ | $1$ | $\tfrac{e_t+i\vec e_x+\vec e_y+i\vec e_z}{2}$ | $(\tfrac12,\tfrac{i}{2},\tfrac12,\tfrac{i}{2})$ | yes | no |
| $2$ | $3i$ | $e_t-\tfrac{3}{2}\vec e_x+\tfrac{3i}{2}\vec e_y+i\vec e_z$ | $(1,-\tfrac32,\tfrac{3i}{2},i)$ | yes | no |
| $2$ | $2i$ | $e_t-\vec e_x+i\vec e_y+i\vec e_z$ | $(1,-1,i,i)$ | yes | no |
| $i$ | $-1$ | $\tfrac{i}{2}e_t-\tfrac{i}{2}\vec e_x-\tfrac12\vec e_y-\tfrac12\vec e_z$ | $(\tfrac{i}{2},-\tfrac{i}{2},-\tfrac12,-\tfrac12)$ | yes | no |
| $1-i$ | $2+i$ | $\tfrac{1-i}{2}e_t+\tfrac{-1+2i}{2}\vec e_x+\tfrac{2+i}{2}\vec e_y+\tfrac{1+i}{2}\vec e_z$ | $(\tfrac{1-i}{2},\tfrac{-1+2i}{2},\tfrac{2+i}{2},\tfrac{1+i}{2})$ | yes | no |
| $0$ | $0$ | $0$ | $(0,0,0,0)$ | yes | yes |

**What the table shows.** The first two rows are the two basis elements of $S_+$: the diagonal projector and the nilpotent of the mixed line. The third row is their sum, and it is still of value $L$, because a value is a subspace and the sum of two of its elements is in it. The fourth and fifth rows differ only in the scale of the mixed coordinate, $3i$ against $2i$, and their difference is $i\vec\Pi_{\mathrm{nil},-+}$, a nilpotent; both are of value $L$ because a nilpotent of the same value added to a spinor stays in the column. The sixth row has a purely imaginary diagonal coordinate, which is allowed: nothing forces $a$ real. The seventh is a generic element with both coordinates complex. The eighth row is the zero element, which passes both tests because it is in both subspaces; the intersection $S_+\cap S_-$ is zero, so the zero is the only element with two values.

**A remark on the shape.** The four-tuples of this table all have the same shape: $Q_z=iQ_t$ and $Q_y=-iQ_x$. Read in pairs, the value $\tilde X\tilde\Pi_{\mathrm{id},++}=\tilde X,\quad \tilde X\tilde\Pi_{\mathrm{id},--}=\tilde X$ says that the $(t,z)$ coefficients are those of a complex number times $e_t$, and the $(x,y)$ coefficients are those of a complex number times $i\vec e_x+\vec e_y$. Nothing constrains the two complex numbers, which is why there are two of them. An author who checks only $Q_z=iQ_t$ and finds it satisfied has checked half the condition.

## Examples of $\tilde\Xi_R$

The mirror, with the same construction and the opposite signs.

| $b$ | $d$ | $\tilde\Xi_R$ in units | $(Q_t,Q_x,Q_y,Q_z)$ | $R$ | $L$ |
|---|---|---|---|---|---|
| $1$ | $0$ | $\vec\Pi_{\mathrm{nil},+-}$ | $(0,\tfrac{i}{2},-\tfrac12,0)$ | yes | no |
| $0$ | $1$ | $\tilde\Pi_{\mathrm{id},--}$ | $(\tfrac12,0,0,-\tfrac{i}{2})$ | yes | no |
| $1$ | $1$ | $\tfrac{e_t+i\vec e_x-\vec e_y-i\vec e_z}{2}$ | $(\tfrac12,\tfrac{i}{2},-\tfrac12,-\tfrac{i}{2})$ | yes | no |
| $2i$ | $2$ | $e_t-\vec e_x-i\vec e_y-i\vec e_z$ | $(1,-1,-i,-i)$ | yes | no |
| $0$ | $2$ | $e_t-i\vec e_z$ | $(1,0,0,-i)$ | yes | no |
| $1-i$ | $3i$ | $\tfrac{3i}{2}e_t+\tfrac{1+i}{2}\vec e_x+\tfrac{-1+i}{2}\vec e_y+\tfrac32\vec e_z$ | $(\tfrac{3i}{2},\tfrac{1+i}{2},\tfrac{-1+i}{2},\tfrac32)$ | yes | no |

**The mirror of a row.** The fourth row of this table, $(1,-1,-i,-i)$, and the fifth row of the previous table, $(1,-1,i,i)$, differ by the coefficient conjugation and by nothing else: conjugating each coefficient sends $i\mapsto-i$ and carries the value $L$ to the value $R$. The conjugation is the only one that does this, and §*The Three Conjugations* shows the calculation. Row five is the projector $\tilde\Pi_{\mathrm{id},--}$ doubled, and it is the diagonal element of this value as $\tilde\Pi_{\mathrm{id},++}$ is of the other.

## Reading an Element Back, and What Is Not One of the Two

Given a four-tuple, one multiplication decides. The table lists the elements an author is most likely to write by accident, with the verdict.

| element | $(Q_t,Q_x,Q_y,Q_z)$ | verdict | why |
|---|---|---|---|
| $e_t$ | $(1,0,0,0)$ | neither | $Q_z=0$ but $iQ_t=i$; fails both |
| $\vec e_x$ | $(0,1,0,0)$ | neither | $Q_y=0$ but $\pm iQ_x=\pm i$; fails both |
| $i\vec e_x$ | $(0,i,0,0)$ | neither | same failure as $\vec e_x$ |
| $e_t+\vec e_z$ | $(1,0,0,1)$ | neither | $Q_z=1\ne\pm i$ |
| $e_t+i\vec e_z$ | $(1,0,0,i)$ | $L$ | $=2\tilde\Pi_{\mathrm{id},++}$, with $a=2$, $c=0$ |
| $i\vec e_x+\vec e_y$ | $(0,i,1,0)$ | $L$ | $=2\vec\Pi_{\mathrm{nil},-+}$, with $a=0$, $c=2$ |
| $i\vec e_x-\vec e_y$ | $(0,i,-1,0)$ | $R$ | $=2\vec\Pi_{\mathrm{nil},+-}$, with $b=2$, $d=0$ |
| $\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}$ | $(\tfrac12,\tfrac{i}{2},-\tfrac12,\tfrac{i}{2})$ | neither | one part of each value |

**The rule the table teaches.** A single unit is never of definite value, and a real linear combination of $e_t$ and $\vec e_z$ never is either. The value $\tilde X\tilde\Pi_{\mathrm{id},++}=\tilde X,\quad \tilde X\tilde\Pi_{\mathrm{id},--}=\tilde X$ is a complex proportionality, so it forces the $i$ that mixes the two members of each pair: $e_t$ with $\vec e_z$, and $\vec e_x$ with $\vec e_y$. An author who writes $\vec e_x$ and expects a spinor has written half of one.

**The unique decomposition.** For any element, the two parts are

$$
\tilde\Xi_L=\tilde\Xi\,\tilde\Pi_{\mathrm{id},++},\qquad \tilde\Xi_R=\tilde\Xi\,\tilde\Pi_{\mathrm{id},--},
$$

two right multiplications and no more, and they add back to $\tilde\Xi$. For $\tilde\Xi=3e_t+(1+i)\vec e_x-2\vec e_y+i\vec e_z$,

$$
\tilde\Xi_L=2e_t+\tfrac{1-i}{2}\vec e_x-\tfrac{1+i}{2}\vec e_y+2i\vec e_z,\qquad
\tilde\Xi_R=e_t+\tfrac{1+3i}{2}\vec e_x+\tfrac{-3+i}{2}\vec e_y-i\vec e_z,
$$

with Peirce coordinates $a=4$, $c=-1-i$ and $b=3-i$, $d=2$, and the sum is the element.

## The Ladder and the Two Projections

The two mixed units act on a spinor by left multiplication and they read one coordinate each. For $\tilde\Xi_L=2\tilde\Pi_{\mathrm{id},++}+3i\vec\Pi_{\mathrm{nil},-+}$,  **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

$$
\vec\Pi_{\mathrm{nil},+-}\tilde\Xi_L=c\,\tilde\Pi_{\mathrm{id},++}=3i\,\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\tilde\Xi_L=a\,\vec\Pi_{\mathrm{nil},-+}=2\,\vec\Pi_{\mathrm{nil},-+},
$$

which is the ladder of *The Polarized Module of the Biquaternion Algebra*: the first mixed unit kills the diagonal coordinate and keeps the mixed one, the second does the reverse. In coefficients the two results are $\bigl(\tfrac{3i}{2},0,0,-\tfrac32\bigr)$ and $(0,i,1,0)$.

The two idempotents project without moving anything:

$$
\tilde\Pi_{\mathrm{id},++}\tilde\Xi_L=a\,\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}\tilde\Xi_L=c\,\vec\Pi_{\mathrm{nil},-+},
$$

the first returning the diagonal line and the second the mixed line. The pair of these is the identity on $S_+$, and neither is the identity alone.

**The ladder is a coordinate reading and not an invariant.** Under the frame group the mixed coordinate of the spinor is scaled and the other is fixed, and the ladder's two outputs scale reciprocally. The spinor does not move.

## The Three Conjugations

Three involutions act on an element, and they behave differently on the value. Take $\tilde\Xi_L=2\tilde\Pi_{\mathrm{id},++}+3i\vec\Pi_{\mathrm{nil},-+}$, whose coefficients are $(1,-\tfrac32,\tfrac{3i}{2},i)$.

| map | action on the units | image | value of the image |
|---|---|---|---|
| $\natural$ | $e_t\mapsto e_t$, $\vec e_\mu\mapsto-\vec e_\mu$ | $(1,\tfrac32,-\tfrac{3i}{2},-i)$ | neither |
| $\bar{\ }$ | units fixed, $i\mapsto-i$ | $(1,-\tfrac32,-\tfrac{3i}{2},-i)$ | $R$ |
| ${}^{*}$ | $\vec e_\mu\mapsto-\vec e_\mu$, $i\mapsto-i$ | $(1,\tfrac32,\tfrac{3i}{2},i)$ | neither |

**Only one conjugation reverses the value, and it is the coefficient one.** The reason is that the value is the corner $\tilde X\tilde\Pi_{\mathrm{id},++}=\tilde X,\quad \tilde X\tilde\Pi_{\mathrm{id},--}=\tilde X$, whose pair form is $Q_z=iQ_t$ **and** $Q_y=-iQ_x$, so what it tests is the placement of the central $i$; the map that moves the $i$ and leaves the units alone is the one that reverses. The quaternion conjugation $\natural$ negates $\vec e_z$ and produces a four-tuple whose $(t,z)$ pair reads $R$ and whose $(x,y)$ pair reads $L$; it is of no value, and this is the one place where the notation is easy to get wrong. The Hermitian conjugation ${}^{*}$ is the composite of the two and returns no value either.

**The value reverses under two right multiplications and no left one.**

$$
\tilde\Xi_L\vec e_x=\Bigl(\tfrac32,1,i,-\tfrac{3i}{2}\Bigr)\in S_-,\qquad
\tilde\Xi_L\vec e_y=\Bigl(-\tfrac{3i}{2},-i,1,-\tfrac32\Bigr)\in S_-,\qquad
\tilde\Xi_L\vec e_z=-i\,\tilde\Xi_L\in S_+,
$$

and $\tilde\Xi_L\vec e_t=\tilde\Xi_L$. Left multiplication by any element keeps the value, which is the associativity $\tilde a(\tilde X\vec e_z)=(\tilde a\tilde X)\vec e_z$, and it is why the gradient of the free equation cannot cross from one value to the other.

**One consequence worth naming.** Right multiplication by $\vec e_x$ is an invertible map from $S_+$ onto $S_-$ and back, since $R_{\vec e_x}^{2}=-I$ is invertible. It is the simplest crossing operator the algebra has, and it is the reason the two-sided operator $\mathcal D$ of the action form can relate the two values at all: its two terms both carry a right multiplication by $\vec e_x$ or $\vec e_y$.

## The Same Element in Another Family

The family is not canonical, and the same element reads differently in another one. Take the idempotent of the second family

$$
\tilde Q_{\mathrm{id}}'=\frac{e_t+i\vec e_x}{2},\qquad \tilde Q_{\mathrm{id}}'^{2}=\tilde Q_{\mathrm{id}}',\qquad \tilde Q_{\mathrm{id}}'+\tilde Q_{--}'=e_t,\quad \tilde Q_{--}'=\frac{e_t-i\vec e_x}{2},
$$

whose third direction is $\vec e_x$ and not $\vec e_z$. Its column is $S'=\mathbb{B}\tilde Q_{\mathrm{id}}'$, of complex dimension two and spanned by $\tilde Q_{\mathrm{id}}'=(\tfrac12,\tfrac{i}{2},0,0)$ and $\vec e_y\tilde Q_{\mathrm{id}}'=(0,0,\tfrac12,-\tfrac{i}{2})$, and the element

$$
\tilde Q_{\mathrm{id}}'+\vec e_y\tilde Q_{\mathrm{id}}'=\Bigl(\tfrac12,\tfrac{i}{2},\tfrac12,-\tfrac{i}{2}\Bigr)
$$

is a spinor of that family, with coordinates $(1,1)$ in that spanning set. It satisfies $\tilde\Xi\tilde Q_{\mathrm{id}}'=\tilde\Xi$, which is the statement that it lies in the column.

**The value test is silent on it.** Both tests fail, because the tests are made with $\vec e_z$ and this element's frame is $\vec e_x$. In the frame of this article the element is neither $L$ nor $R$; in its own frame it is a perfectly ordinary spinor. The algebra has not changed and the element has not changed.

**What this example settles.** "$\tilde\Xi_L$ is an element of a minimal left ideal" is a statement about a pair — an element and a declared direction. The element alone carries no letter. Every minimal left ideal is $\mathbb{B}\tilde Q_{\mathrm{id}}$ for a primitive idempotent, the family of them is a projective line, and the standard family is one point of it.

## Examples From the Equation

The examples that matter for the physics are the ones the equation produces. Take the action form of *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, evaluated in the frame aligned with the momentum, $\vec p=p\,\vec e_z$, so that $\vec u_p=\vec e_z$ and the helicity operator is $\mathcal H=i\vec e_z$.

**The four elements are the four Peirce basis elements.** With $E=2$, $p=1.2$ and $m=\sqrt{E^2-p^2}=1.6$, the helicity elements are exactly

$$
\tilde\zeta_{R+}=\vec\Pi_{\mathrm{nil},+-},\qquad
\tilde\zeta_{R-}=\tilde\Pi_{\mathrm{id},--},
$$

each normalized, $2\,\mathrm{Sc}(\tilde\zeta^{*}\tilde\zeta)=1$, and each an eigenvector of $\mathcal H$ with eigenvalue $+1$ and $-1$ respectively. The images are exactly the two basis elements of the other column:

$$
\tilde\zeta_{L+}=\frac{\mathcal D\tilde\zeta_{R+}}{E-p}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\zeta_{L-}=\frac{\mathcal D\tilde\zeta_{R-}}{E+p}=\vec\Pi_{\mathrm{nil},-+},
$$

with the numerically checked laws $\mathcal D\tilde\zeta_{R+}=(E-p)\tilde\zeta_{L+}$, $\mathcal D\tilde\zeta_{R-}=(E+p)\tilde\zeta_{L-}$, and $\mathcal D\tilde\zeta_{L\pm}=(E\pm p)\tilde\zeta_{R\pm}$. So in the aligned frame the Peirce basis of the frame *is* the helicity basis of the solutions, and the two columns are the two values.

**A solution, assembled.** The positive-frequency solution of helicity $+1$ is

$$
\tilde w_+=a_+\tilde\zeta_{R+}+b_+\tilde\zeta_{L+},\qquad
a_+^{2}=E+p=3.2,\quad b_+^{2}=E-p=0.8,\quad a_+b_+=1.6=m,
$$

that is $\tilde w_+=\sqrt{3.2}\,\vec\Pi_{\mathrm{nil},+-}+\sqrt{0.8}\,\tilde\Pi_{\mathrm{id},++}$, an element of $\mathbb B$ with one part of each value and unequal amplitudes. The helicity $-1$ solution exchanges the letters and the amplitudes with them, $\tilde w_-=\sqrt{0.8}\,\tilde\zeta_{R-}+\sqrt{3.2}\,\tilde\zeta_{L-}$. $\mathcal D\tilde w_+=m\tilde w_+$ holds because each line of the pair holds separately.

**The massless limit, on the same elements.** At $E=p$ the coefficient $E-p$ vanishes, so $\tilde\zeta_{L+}$ does not exist; the second line of the pair has collapsed. The kernel of $\mathcal D$ inside the $R$ value is one-dimensional and spanned by $\vec\Pi_{\mathrm{nil},+-}$, and inside the $L$ value one-dimensional and spanned by $\vec\Pi_{\mathrm{nil},-+}$. One value, one helicity, and the two values carry opposite ones.

**What the example says about the letters.** In this reading $\tilde\Xi_L$ and $\tilde\Xi_R$ are the two *values*, and the two letters are their names. That is the first use of the Introduction, and it is available because the operator $\mathcal D$ multiplies on the right and can cross.

## The Letters Without a Value

In the gradient form the letters are components and not values, and the reason is one line of the calculus. The gradient is a left multiplication by an element, and left multiplication keeps the value, so

$$
\tilde\nabla_\Phi\tilde\Xi\ \text{carries the value of}\ \tilde\Xi .
$$

Take the simplest example: the projector $\tilde\Pi_{\mathrm{id},--}$ is of value $R$, and the gradient of a plane wave of momentum $(E,p\,\vec e_z)$ multiplies it by the symbol $\tilde\upsilon_\Phi=-2\pi(Ee_t-ip\vec e_z)$, so

$$
\tilde\upsilon_\Phi\tilde\Pi_{\mathrm{id},--}=-2\pi(E+p)\,\tilde\Pi_{\mathrm{id},--},
$$

a multiple of $\tilde\Pi_{\mathrm{id},--}$ and therefore of value $R$. The first line of the chiral pair then reads

$$
\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L,
$$

and the left side is $R$-valued while the field part named $L$ sits on the right. Two readings are available. The gradient form needs the second; the action form, whose operator multiplies on the right, can afford the first.

**Reading one: the letters are the values.** Then the equation is impossible unless both sides vanish, and it is the wrong reading. Two components of definite value, one of each, satisfy both lines only at zero.

**Reading two: the letters are the components.** The equation *defines* the second component as the gradient of the first, $\tilde\Xi_L=\tilde\nabla_\Phi\tilde\Xi_R/(2\pi\nu_m)$, and since the gradient keeps the value, both components lie in the same value. The letter $L$ names the second line and imposes nothing on the value of the element.

**What this is not.** It is not a defect of the notation and not a choice the reader may make arbitrarily: the corpus states the rule once, in the Introduction of the free article, and every later use in that article is the second reading. The action form uses the first reading, and it can, because its operator is not a left multiplication. The two readings are two operators, not two opinions.

**The example to keep in mind.** Write $\tilde\Xi_R=\vec\Pi_{\mathrm{nil},+-}$ and compute both sides in the gradient form. The left side is a multiple of $\vec\Pi_{\mathrm{nil},+-}$, because a left multiplication keeps the value and the symbol is a single element:

$$
\tilde\upsilon_\Phi\vec\Pi_{\mathrm{nil},+-}=-2\pi(E-p)\,\vec\Pi_{\mathrm{nil},+-},
\qquad
\tilde\upsilon_\Phi\tilde\Pi_{\mathrm{id},--}=-2\pi(E+p)\,\tilde\Pi_{\mathrm{id},--},
$$

the two signs differing because $L_{\vec e_z}$ is the eigenvalue $-i$ on the mixed element of this value and $+i$ on its diagonal. The right side is $2\pi\nu_m$ times $\tilde\Xi_L$. So whatever the letter means, the element it names must be of value $R$: the first line of the pair, taken with $\tilde\Xi_R$ of value $R$, cannot be satisfied by an element of value $L$ unless both sides vanish. The letter $L$ names a line of the pair and not a value.

**Which line carries which value is a separate question, and the article does not use the answer.** The free article answers it in the frame aligned with the momentum and on the light cone, where the symbol collapses to a single idempotent and the solution space of the member written $R$ is one right ideal; that identification is a statement about the massless limit and about the sign of the plane-wave exponent, and no example above depends on it. What every example above does depend on is the one line of the calculus: a left multiplication keeps the value.

## What Every Example Shares

Four statements hold for every element above, and they are the ones to check first when an example looks wrong.

**The value is a subspace.** The sum of two elements of one value is of that value, a scalar multiple is of that value, and the zero is of both. The intersection $S_+\cap S_-$ is zero, so the zero is the only element that carries two values at once.

**The letter is not a coordinate.** The two Peirce coordinates are free complex numbers; the value is a constraint on how the four coefficients are related, not a value of any one of them. $Q_t$ alone never decides.

**Left keeps, right crosses, conjugation reverses.** Left multiplication keeps the value; right multiplication by the plane of $\vec e_x$ and $\vec e_y$ reverses it and by $\vec e_t$ and $\vec e_z$ keeps it; the coefficient conjugation reverses it; $\natural$ and ${}^{*}$ do neither.

**The frame is declared once.** Every test above uses $\vec e_z$ and the pair $(\vec e_x,\vec e_y)$. An element with no frame has no value, and an article that changes frame mid-computation changes the letters.

## Checks

All coefficients in the tables were recomputed in the coefficient basis over $\mathbb C$, with the units represented in $M_2(\mathbb C)$ by $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ and left and right multiplication built as $4\times4$ matrices. The residuals are Euclidean maxima.

| statement | sample | residual |
|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ | the family | $0$ |
| $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ | the basis | $0$ |
| $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ | both | $0$ |
| $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=0$, $\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},+-}=0$ | both | $0$ |
| the $L$ test on all eight $L$ examples | $8$ tuples | $0$ |
| the $R$ test on all six $R$ examples | $6$ tuples | $0$ |
| the decomposition $\tilde\Xi_L+\tilde\Xi_R-\tilde\Xi$ | the generic element | $0$ |
| $\vec\Pi_{\mathrm{nil},+-}\tilde\Xi_L=c\tilde\Pi_{\mathrm{id},++}$ | $a=2,c=3i$ | $0$ |
| $2\,\mathrm{Sc}(\tilde\Xi_L^{*}\tilde\Xi_L)=\tfrac12(\lvert a\rvert^{2}+\lvert c\rvert^{2})$ | four examples | $1.1\times10^{-15}$ |
| $\bar{\tilde\Xi_L}$ of value $R$ | $a=2$, $c=3i$ | exact |
| $\natural\tilde\Xi_L$ of no value | the same | exact |
| $\mathcal D^{2}=p^{2}$ and the two laws on $\tilde\zeta_{R\pm}$ | $E=2$, $p=1.2$ | $1.8\times10^{-15}$ |
| $\tilde\upsilon_\Phi\tilde\Pi_{\mathrm{id},--}\propto\tilde\Pi_{\mathrm{id},--}$ | $E=2$, $p=1.2$ | $0$ |

## Summary

An element of $\mathbb B$ is four complex numbers and nothing else. The letter $L$ or $R$ attached to it is one of two things.

As a **value**, it is the answer to one right multiplication by the frame's $\vec e_z$: $-i$ gives $L$, $+i$ gives $R$, and the two conditions are $Q_z=iQ_t$, $Q_y=-iQ_x$ and their mirrors. Each cuts the algebra to two complex dimensions, so an element of value $L$ is $a\tilde\Pi_{\mathrm{id},++}+c\vec\Pi_{\mathrm{nil},-+}$ with two free complex parameters, and an element of value $R$ is $b\vec\Pi_{\mathrm{nil},+-}+d\tilde\Pi_{\mathrm{id},--}$. A single unit, or a real combination of units, is of no value; the condition forces the central $i$ that pairs $e_t$ with $\vec e_z$ and $\vec e_x$ with $\vec e_y$.

As a **component**, in the gradient form of the free equation, the letter names one of the two lines of a factorised system and imposes nothing on the value, because the gradient is a left multiplication and cannot cross. The pair defines the second component as the gradient of the first, and both components then sit in one value.

The three maps that act on an element do not agree: the coefficient conjugation reverses the value, right multiplication by $\vec e_x$ or $\vec e_y$ reverses it, and the quaternion conjugation and the Hermitian conjugation return no value at all. In the aligned frame the four helicity elements of the solutions are exactly the four Peirce basis elements of the frame, the two columns are the two values, and at $E=p$ one of the four disappears.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the coefficient basis of $\mathbb B$, with central $i$ |
| $(Q_t,Q_x,Q_y,Q_z)$ | the four coefficients, $\tilde X=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | $\tfrac12(e_t\pm i\vec e_z)$, the standard family |
| $\mathbb B_{st}$ | the Peirce line $\tilde\Pi_{\mathrm{id},s}\mathbb B\tilde\Pi_{\mathrm{id},t}$, of complex dimension one |
| $\vec\Pi_{\mathrm{nil},+-}$ | $\tfrac12(i\vec e_x-\vec e_y)$, the mixed unit of $\mathbb B_{+-}$ |
| $\vec\Pi_{\mathrm{nil},-+}$ | $\tfrac12(i\vec e_x+\vec e_y)$, the mixed unit of $\mathbb B_{-+}$ |
| $S_\pm$ | the Peirce columns $\mathbb B\tilde\Pi_{\mathrm{id},++},\quad \mathbb B\tilde\Pi_{\mathrm{id},--}$, the two minimal left ideals |
| $a,c$ | the Peirce coordinates of a value-$L$ element |
| $b,d$ | the Peirce coordinates of a value-$R$ element |
| value | the letter returned by $\tilde X\vec e_z=-i\tilde X$ or $+i\tilde X$ |
| $\natural$, $\bar{\ }$, ${}^{*}$ | quaternion conjugation, coefficient conjugation, Hermitian conjugation |
| $\mathcal D$ | the action form $E\gamma_0-\sum p_{\imath}\gamma_{\imath}=iER_{\vec e_x}-i\sum p_{\imath}L_{\vec e_{\imath}}R_{\vec e_y}$ |
| $\tilde\zeta_{R\pm},\tilde\zeta_{L\pm}$ | the helicity elements of the two values, $2\,\mathrm{Sc}(\tilde\zeta^{*}\tilde\zeta)=1$ |

## Further Reading

- [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), for the chiral pair, the value as a rule, and the carrier.
- [The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit](the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit.html), for the action form, the helicity elements and the normalization used in §*Examples From the Equation*.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the family, the four lines and the standard example.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](../articles_maths/the-peirce-basis-of-the-biquaternion-algebra.html), for the normalization of the mixed units and the frame group.
- [The Polarized Module of the Biquaternion Algebra](../articles_maths/the-polarized-module-of-the-biquaternion-algebra.html), for the coordinates $a,c,b,d$, the ladder and the Hermitian norm.
- [Algebra and Element Conventions](algebra-and-element-conventions.html), for the units and the three conjugations.
- [Operator Chirality on the Biquaternion Algebra](../articles_maths/operator-chirality-on-the-biquaternion-algebra.html), for the side of an operator, which is not the value of an element.
- [The Dirac Transition: From the Gamma Matrices to the Free Biquaternionic Equation](the-dirac-transition-from-the-gamma-matrices-to-the-free-biquaternionic-equation.html), for the passage that produces the pair these examples solve.
- [The Spin-Half Spaces](the-spin-half-spaces.html), for why a spin-half field's values sit in a left ideal.
