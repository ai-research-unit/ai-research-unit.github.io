# __Examples and Computed Tables for Declared Contexts__

## Introduction

This article is the closing exercise of the section: the tables at the standard axes, at the axis $\tfrac35\vec e_x+\tfrac45\vec e_z$, and in the three worked cases — one axis with a general state, two non-parallel axes in both orders, and the copy of the reduced algebra carrying a state and a projection. Every number is obtained from the displayed formulas of the articles cited, and every check is a comparison of two routes to the same number.

**Question.** Do the formulas of the section agree, and what do the numbers look like?

**Answer.** Yes; the tables below give the numbers.

## The Standard Axes

**The three pairs.** With the frame $\vec e_x,\vec e_y,\vec e_z$ and the cyclic completions $(\vec e_y,\vec e_z)$ at $\vec e_x$, $(\vec e_z,\vec e_x)$ at $\vec e_y$ and $(\vec e_x,\vec e_y)$ at $\vec e_z$,

| axis | involutions $S_k$ | projectors | nilpotent units |
|---|---|---|---|
| $\vec e_x$ | $i\vec e_x$ | $\tfrac12(e_t\pm i\vec e_x)$ | $\tfrac12(\vec e_y\pm i\vec e_z)$, $\tfrac12(-\vec e_y+i\vec e_z)$ |
| $\vec e_y$ | $i\vec e_y$ | $\tfrac12(e_t\pm i\vec e_y)$ | $\tfrac12(\vec e_z\pm i\vec e_x)$, $\tfrac12(-\vec e_z+i\vec e_x)$ |
| $\vec e_z$ | $i\vec e_z$ | $\tfrac12(e_t\pm i\vec e_z)$ | $\tfrac12(\vec e_x\pm i\vec e_y)$, $\tfrac12(-\vec e_x+i\vec e_y)$ |

**The weights of a state $\vec s=(0.3,-0.5,0.8)$ at the three axes.** By [States and the Born Weight on a Declared Context](states-and-the-born-weight-on-a-declared-context.html), $p^{(k)}_\pm=\tfrac12(1\pm s_k)$:

| axis | $\vec u\cdot\vec s$ | $p_+$ | $p_-$ |
|---|---:|---:|---:|
| $\vec e_x$ | $0.3$ | $0.65$ | $0.35$ |
| $\vec e_y$ | $-0.5$ | $0.25$ | $0.75$ |
| $\vec e_z$ | $0.8$ | $0.90$ | $0.10$ |

**The frame's cross numbers.** The cross weight of the $+$ projector of one axis in the $+$ projector of another is $\tfrac12$ for every ordered pair of different axes; the commutator of two of them is $-\tfrac12\vec e_l$ with the cyclic index; and the triple product has trace $\tfrac14(1+i)$.

## The Axis $\tfrac35\vec e_x+\tfrac45\vec e_z$

**The datum and a completion.** Put $\vec u_{\mathrm r}=\tfrac35\vec e_x+\tfrac45\vec e_z=(0.6,0,0.8)$, and complete it by
$$
\vec u_2=\tfrac45\vec e_x-\tfrac35\vec e_z=(0.8,0,-0.6),\qquad \vec u_3=\vec u_{\mathrm r}\vec u_2=\vec e_y=(0,1,0),
$$
which satisfies $\vec u_2\vec u_3=\vec u_{\mathrm r}$, so the completion is admissible by [The Nilpotent Pair](the-nilpotent-pair-and-the-orientation-bit.html). Then
$$
S=\tfrac35 i\vec e_x+\tfrac45 i\vec e_z,\qquad \tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12\Bigl(e_t\pm S\Bigr),
$$
and the nilpotent units are $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\vec u_2+i\vec u_3)$ and $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(-\vec u_2+i\vec u_3)$.

**The state $\vec s=(0.3,-0.5,0.8)$ at this axis.**
$$
\vec u_{\mathrm r}\cdot\vec s=0.6\cdot0.3+0.8\cdot0.8=0.82,\qquad p_+=\tfrac12(1+0.82)=0.91,\qquad p_-=0.09 .
$$
The transverse part is $\vec s_\perp=\vec s-0.82\,\vec u_{\mathrm r}=(-0.192,-0.5,0.144)$ with $|\vec s_\perp|=0.55462$; its frame coordinates are $a=\vec s_\perp\cdot\vec u_2=-0.24$ and $b=\vec s_\perp\cdot\vec u_3=-0.5$, so
$$
\alpha=\tfrac12(b+ia)=-0.25-0.12\,i,\qquad |\alpha|=0.27731=\tfrac12|\vec s_\perp| .
$$

**The checks.**

| quantity | first route | second route |
|---|---|---|
| purity of the projection | $\tfrac12(1+0.82^{2})=0.8362$ | $p_+^{2}+p_-^{2}=0.8281+0.0081=0.8362$ |
| determinant of the projection | $\tfrac14(1-0.82^{2})=0.0819$ | $p_+p_-=0.91\cdot0.09=0.0819$ |
| purity before | $\tfrac12(1+|\vec s|^{2})=0.99$ | $p_+^{2}+p_-^{2}+2|\alpha|^{2}=0.8362+0.1538=0.99$ |
| reconstruction | $\vec\rho=p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--}+\alpha\vec\Pi_{\mathrm{nil},+-}+\bar\alpha\vec\Pi_{\mathrm{nil},-+}$ | the state $\tfrac12(e_t+i\vec s)$ |

## Case A: One Axis, One State

**The data.** The axis $\vec u_{\mathrm r}=\vec e_z$, the completion $\vec u_2=\vec e_x$, $\vec u_3=\vec e_y$, the state
$$
\tilde\rho=\tfrac12(e_t+i\vec s),\qquad \vec s=(0.3,-0.5,0.8),\qquad |\vec s|=0.98995 .
$$

**The projections and the weights.** By [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html),
$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec e_z),\qquad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z),
$$
and by [States and the Born Weight on a Declared Context](states-and-the-born-weight-on-a-declared-context.html),
$$
p_+=\tfrac12(1+0.8)=0.9,\qquad p_-=\tfrac12(1-0.8)=0.1 .
$$

**The Peirce coordinates.** With $\vec s_\parallel=(0,0,0.8)$ and $\vec s_\perp=(0.3,-0.5,0)$, the coordinate theorem of [The Diagonal Projection](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html) gives
$$
\alpha=\tfrac12\bigl(b+ia\bigr)=\tfrac12\bigl(-0.5+0.3\,i\bigr)=-0.25+0.15\,i,\qquad |\alpha|=0.29155=\tfrac12|\vec s_\perp| .
$$
The check is the reconstruction
$$
\tilde\rho=0.9\,\tilde\Pi_{\mathrm{id},++}+0.1\,\tilde\Pi_{\mathrm{id},--}+\alpha\,\vec\Pi_{\mathrm{nil},+-}+\bar\alpha\,\vec\Pi_{\mathrm{nil},-+},
$$
with $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\vec e_x+i\vec e_y)$ and $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(-\vec e_x+i\vec e_y)$.

**The diagonal map.** By the Bloch action of [The Diagonal Projection](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html),
$$
\Xi_{\vec u_{\mathrm r}}(\tilde\rho)=p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--},\qquad \vec s'=(0,0,0.8) .
$$

**The checks.** Two routes to the same numbers:

| quantity | first route | second route |
|---|---|---|
| purity of the image | $\tfrac12(1+0.8^{2})=0.82$ | $p_+^{2}+p_-^{2}=0.81+0.01=0.82$ |
| determinant of the image | $\tfrac14(1-0.8^{2})=0.09$ | $p_+p_-=0.9\cdot0.1=0.09$ |
| purity before | $\tfrac12(1+|\vec s|^{2})=0.99$ | $p_+^{2}+p_-^{2}+2|\alpha|^{2}=0.82+0.17=0.99$ |
| reconstruction | expansion in the four corners | the state itself |

The purity before is $\tfrac12(1+|\vec s|^{2})$ with $|\vec s|^{2}=0.98$; the image's purity $0.82$ is smaller, the difference being $\tfrac12|\vec s_\perp|^{2}=\tfrac12\cdot0.34=0.17$, which is the coherence term $2|\alpha|^{2}$.

## Case B: Two Axes in Both Orders

**The data.** The two axes
$$
\vec u_{\mathrm r}=\vec e_z,\qquad \vec v_{\mathrm r}=\tfrac35\vec e_x+\tfrac45\vec e_z=0.6\,\vec e_x+0.8\,\vec e_z,
$$
again the state $\tilde\rho=\tfrac12(e_t+i(0.3,-0.5,0.8))$.

**The two orders.** Applying the projection at $\vec v_{\mathrm r}$ and then at $\vec u_{\mathrm r}$:
$$
\vec s\longmapsto(\vec v_{\mathrm r}\cdot\vec s)\vec v_{\mathrm r}=0.82\,\vec v_{\mathrm r}=(0.492,0,0.656)\longmapsto(0,0,0.656).
$$
Applying the projection at $\vec u_{\mathrm r}$ and then at $\vec v_{\mathrm r}$:
$$
\vec s\longmapsto(0,0,0.8)\longmapsto 0.64\,\vec v_{\mathrm r}=(0.384,0,0.512).
$$
The two results differ: $(0,0,0.656)$ against $(0.384,0,0.512)$. The matrices of the two composed maps differ by the commutator of the projectors, which is $-\tfrac12\vec u_{\mathrm r}\times\vec v_{\mathrm r}=(0,-0.3,0)$ by the commutator theorem of [The Diagonal Projection](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html).

**The diagonal in the two bases.** At $\vec u_{\mathrm r}$ the weights of the image are $(0.828,0.172)$ after the order $v$ then $u$, and $(0.756,0.244)$ after $u$ then $v$; in both cases the diagonal is read from the Bloch vector by $p_\pm=\tfrac12(1\pm s_z)$, and the second image carries an off-diagonal component $s_x=0.384$ which is a coherence at $\vec u_{\mathrm r}$.

**The check.** The first order leaves a state diagonal in the $\vec u_{\mathrm r}$ basis (it is inside the segment of the axis $\vec u_{\mathrm r}$); the second order leaves a state which is diagonal in the $\vec v_{\mathrm r}$ basis, and its diagonal at $\vec u_{\mathrm r}$ is not the diagonal the first order gives.

## Case C: The Copy and the Numbers of the Layer

**The copy.** With $\vec u_{\mathrm r}=\vec e_z$, the copy is $\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb C e_t\oplus\mathbb C(i\vec e_z)$ and the state of the segment is
$$
\tilde\rho=\tfrac12(e_t+i s\vec e_z),\qquad s=0.6:\quad p_+=\tfrac12(1+s)=0.8,\quad p_-=0.2 .
$$
Its idempotent coordinates are $(0.8,0.2)$, its determinant is $p_+p_-=0.16$, its purity is $p_+^{2}+p_-^{2}=0.68$, and its image under the isomorphism $\phi$ of [The Centraliser of a Hermitian Root](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html) is the reduced element $0.8\,\Pi_{\mathrm{id},++}+0.2\,\Pi_{\mathrm{id},--}$.

**The projection is not a homomorphism.** With $\vec\Pi_{\mathrm{nil},\pm\mp}$ as in case A,
$$
\Xi_{\vec u_{\mathrm r}}\bigl(\vec\Pi_{\mathrm{nil},+-}\bigr)=0,\qquad \Xi_{\vec u_{\mathrm r}}\bigl(\vec\Pi_{\mathrm{nil},-+}\bigr)=0,\qquad
\Xi_{\vec u_{\mathrm r}}\bigl(\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\bigr)=\tilde\Pi_{\mathrm{id},++}\neq0 .
$$

**The triple weight is not real.** For the frame of [The Boolean Algebra of $n$ Declared Axes](the-boolean-algebra-of-n-declared-axes.html),
$$
\tau\bigl(\tilde\Pi_{\mathrm{id},++}^{(1)}\tilde\Pi_{\mathrm{id},++}^{(2)}\tilde\Pi_{\mathrm{id},++}^{(3)}\bigr)=\tfrac14(1+i),
$$
neither real nor a probability; the pairwise weights are $\tfrac12$.

## Summary

- Case A: $p_+=(0.9,0.1)$, $\alpha=-0.25+0.15i$, $|\alpha|=0.29155$; the projection gives the Bloch vector $(0,0,0.8)$, purity $0.82$, determinant $0.09$.
- Case B: the two orders give $(0,0,0.656)$ and $(0.384,0,0.512)$; the difference is the commutator $-\tfrac12\vec u_{\mathrm r}\times\vec v_{\mathrm r}$.
- Case C: the segment point $s=0.6$ has $p_\pm=(0.8,0.2)$, determinant $0.16$, purity $0.68$; the projection kills the mixed units and does not commute with the product; the triple weight is $\tfrac14(1+i)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec s=(0.3,-0.5,0.8)$ | the state of the cases |
| $\vec u_{\mathrm r}=\vec e_z$ | the first axis |
| $\vec v_{\mathrm r}=0.6\vec e_x+0.8\vec e_z$ | the second axis |
| $0.656$ and $0.512$ | the two results of the two orders |
| $0.82,0.09,0.16,0.68$ | the purity and determinant checks |

## Further Reading

- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html), for the worked channel computations in the corpus.
- [The Conditional Expectation Operator](the-conditional-expectation-operator.html), for the same computation in the general setting.
- [Examples and Computed Tables for the Two Sectors](examples-and-computed-tables-for-the-two-sectors.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
