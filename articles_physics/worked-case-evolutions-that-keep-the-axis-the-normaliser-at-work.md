# __Worked Case: Evolutions That Keep the Axis — the Normaliser at Work__

## Introduction

**The question.** A $*$-unitary $\tilde U$ carries the declared context $\mathbb{A}_{\vec u}$ to another context by conjugation, $\tilde U\mathbb{A}_{\vec u}\tilde U^{*}=\mathbb{A}_{R\vec u}$. Which $\tilde U$ leave the axis in place?

**The answer.** The ones whose induced rotation maps $\vec u$ to $\pm\vec u$: the rotors about $\vec u$ itself (the diagonal phases on the two projectors) and the rotors about an axis perpendicular to $\vec u$ by the angle $\pi$ (the exchange of the two projectors). Four examples show the two that belong and the two that leave.

**The numbers.** Every case uses the axis

$$
\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z,\qquad \vec u^{2}=-e_t ,
$$

so all coordinates are the 3–4–5 triple and the rotations below are diagonal angles $\pi/2$ and $\pi$ or a Pythagorean rotor $\tfrac35e_t+\tfrac45\vec w$.

**The conventions.** A rotor is $\tilde U=c\,e_t+s\,\vec w$ with $\vec w$ a unit pure quaternion and $c^{2}+s^{2}=1$; ${}^{*}$ negates the vectors, so $\tilde U^{*}=c\,e_t-s\,\vec w$ and $\tilde U\tilde U^{*}=(c^{2}+s^{2})e_t=e_t$. The conjugation sends $i\vec u\mapsto i\,R_{\vec w}(\theta)\vec u$ with $\theta$ the angle of the rotor, $c=\cos(\theta/2)$, $s=\sin(\theta/2)$, and

$$
R_{\vec w}(\theta)\vec u=\vec u\cos\theta+(\vec w\times\vec u)\sin\theta+\vec w(\vec w\cdot\vec u)(1-\cos\theta).
$$

The conventions are those of *Algebra and Element Conventions* and of the subcategory *A Chosen Axis*; the normaliser statement is that of [The Normaliser of a Declared Context](the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis.html).

## 1. The Rotor and Its Conjugation

For a rotor $\tilde U=c\,e_t+s\vec w$,

$$
\tilde U(i\vec u)\tilde U^{*}=i\,(c\,e_t+s\vec w)\,\vec u\,(c\,e_t-s\vec w)=i\,R_{\vec w}(\theta)\vec u .
$$

The scalar $i$ is central and passes through. The two $e_t$ terms give $c^{2}\vec u$; the two cross terms give $cs(\vec w\vec u-\vec u\vec w)=2cs\,\vec w\times\vec u=\vec w\times\vec u\sin\theta$; the last term gives $-s^{2}\vec w\vec u\vec w=\vec w(\vec w\cdot\vec u)-s^{2}\vec u$ — collecting with $c^{2}-s^{2}=\cos\theta$ and $s^{2}=\tfrac12(1-\cos\theta)$ gives the formula above.

**The context is carried along.** Since $\tilde\Pi_\pm(\vec u)=\tfrac12(e_t\pm i\vec u)$, the same line gives

$$
\tilde U\,\tilde\Pi_\pm(\vec u)\,\tilde U^{*}=\tilde\Pi_\pm\bigl(R\vec u\bigr),
$$

so the two eigenvalues travel with the axis and only the direction moves. **The context itself is not invariant; the family of contexts is.**

## 2. Four Unitaries and What Each Does to the Axis

| $\tilde U$ | rotor angle and axis | $R\vec u$ | context after | verdict |
| --- | --- | --- | --- | --- |
| $\tfrac35e_t+\tfrac45\vec u$ | $\theta=2\arcsin\tfrac45$ about $\vec u$ | $\vec u$ | $\mathbb{A}_{\vec u}$ | kept (diagonal phase) |
| $\tfrac{\sqrt2}{2}(e_t+\vec e_x)$ | $\pi/2$ about $\vec e_x$ | $0.6\vec e_x-0.8\vec e_y$ | $\mathbb{A}_{0.6\vec e_x-0.8\vec e_y}$ | not kept |
| $\vec e_y$ | $\pi$ about $\vec e_y$ | $-\vec u$ | $\mathbb{A}_{-\vec u}=\mathbb{A}_{\vec u}$ | kept (exchange) |
| $\tfrac{\sqrt2}{2}(e_t+\vec e_y)$ | $\pi/2$ about $\vec e_y$ | $0.8\vec e_x-0.6\vec e_z$ | $\mathbb{A}_{0.8\vec e_x-0.6\vec e_z}$ | not kept |

**First, the rotor about the axis itself.** $\vec w=\vec u$ is parallel to $\vec u$, so $\vec w\times\vec u=0$ and $\vec w\cdot\vec u=1$: $R\vec u=\vec u$ at every angle. In the coefficients the rotor is a combination of $e_t$ and $\vec u$, that is an element of $\mathbb{A}_{\vec u}$ itself, so it commutes with $i\vec u$ and the conjugation is the identity on the whole context.

**Second, a quarter turn about $\vec e_x$.** $\theta=\pi/2$, $\vec w=\vec e_x$: $\vec w\cdot\vec u=0.6$, $\vec w\times\vec u=\vec e_x\times(0.6\vec e_x+0.8\vec e_z)=-0.8\vec e_y$. So

$$
R\vec u=0+(-0.8\vec e_y)+0.6\vec e_x=(0.6,-0.8,0).
$$

Check on the components: $\vec e_x$ stays and $\vec e_z\mapsto-\vec e_y$, so $0.6\vec e_x+0.8\vec e_z\mapsto0.6\vec e_x-0.8\vec e_y$. The context after is a different subalgebra; its intersection with the original one is $\mathbb{C}e_t$.

**Third, $\tilde U=\vec e_y$: the exchange.** $\theta=\pi$, $\vec w=\vec e_y$: $\cos\pi=-1$, $\sin\pi=0$, $\vec w\cdot\vec u=0$, so $R\vec u=-\vec u$. And

$$
\tilde U\,\tilde\Pi_+(\vec u)\,\tilde U^{*}=\tilde\Pi_+(-\vec u)=\tfrac12(e_t-i\vec u)=\tilde\Pi_-(\vec u),
$$

so the exchange swaps the two projectors and the two weights and leaves the algebra $\mathbb{A}_{-\vec u}=\mathbb{A}_{\vec u}$ alone. **The context is kept; its labels are swapped.** This is the discrete $\mathbb{Z}_2$ of the normaliser.

**Fourth, a quarter turn about $\vec e_y$.** $\vec e_x\mapsto-\vec e_z$, $\vec e_z\mapsto\vec e_x$, so $\vec u\mapsto0.8\vec e_x-0.6\vec e_z$: another context, not the original one.

## 3. The Diagonal Torus: Phases on the Projectors

The general element of the normaliser that fixes each projector is

$$
\tilde U=d_+\tilde\Pi_+(\vec u)+d_-\tilde\Pi_-(\vec u),\qquad \lvert d_+\rvert=\lvert d_-\rvert=1 .
$$

**A concrete element.** Take $d_+=i$, $d_-=1$:

$$
\tilde U=i\tilde\Pi_++\tilde\Pi_-=\tfrac{1+i}{2}e_t-\tfrac{1+i}{2}\vec u
=\Bigl(\tfrac12+\tfrac i2,\ -\tfrac3{10}-\tfrac{3i}{10},\ 0,\ -\tfrac25-\tfrac{2i}{5}\Bigr).
$$

Its unitarity is exact: with $\alpha=\tfrac{1+i}{2}$, $\lvert\alpha\rvert^{2}=\tfrac12$ and

$$
\tilde U\tilde U^{*}=\lvert\alpha\rvert^{2}(e_t-\vec u)(e_t+\vec u)=\tfrac12\bigl(e_t-\vec u^{2}\bigr)=\tfrac12(2e_t)=e_t .
$$

**What it fixes.** Since both terms are multiples of projectors, $\tilde U\,\tilde\Pi_\pm\tilde U^{*}=\tilde\Pi_\pm$: both projectors fixed, the context pointwise fixed.

**What it moves.** The nilpotents. Take the ordered transverse pair

$$
\vec u_2=-\tfrac45\vec e_x+\tfrac35\vec e_z,\qquad \vec u_3=-\vec e_y,\qquad \vec u_2\times\vec u_3=\vec u_2\vec u_3=\vec u ,
$$

and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\vec u_2+i\vec u_3)$ and $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(-\vec u_2+i\vec u_3)$: the first is in the corner $(+-)$, $\tilde\Pi_+\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_-=\vec\Pi_{\mathrm{nil},+-}$, and both are $N$-null. Under the conjugation,

$$
\tilde U\,\vec\Pi_{\mathrm{nil},+-}\,\tilde U^{*}=d_+\bar d_-\,\vec\Pi_{\mathrm{nil},+-}=i\,\vec\Pi_{\mathrm{nil},+-} :
$$

the nilpotent picks up the relative phase. **The torus fixes the record and rotates the coherence's phase**: the two projectors are the diagonal coordinates, the two nilpotents are the off-diagonal ones.

## 4. The Exchange as a Normaliser Element

$\tilde U=\vec e_y$ is $\tilde U\tilde U^{*}=\vec e_y(-\vec e_y)=-\vec e_y^{2}=e_t$: unitary. It belongs to the normaliser and not to the torus:

| object | image | reading |
| --- | --- | --- |
| $\tilde\Pi_+(\vec u)$ | $\tilde\Pi_-(\vec u)$ | the two labels swapped |
| $\tilde\Pi_-(\vec u)$ | $\tilde\Pi_+(\vec u)$ | idem |
| $\vec\Pi_{\mathrm{nil},+-}$ | $\vec\Pi_{\mathrm{nil},-+}$ | the corner orientation reversed |
| the pair $(p_+,p_-)$ | $(p_-,p_+)$ | the record read backwards |

**What the exchange is not.** It is not the orientation reversal of the nilpotents: that one fixes the two projectors and swaps the two nilpotents, and costs the orientation bit. The exchange swaps the projectors and leaves the algebra. The two actions are different, and both are in the normaliser.

## 5. The Hamiltonian Condition

A Hermitian generator $\tilde H$ commutes with $i\vec u$ iff it lies in the centraliser $\mathbb{A}_{\vec u}$: iff $\tilde H=h_0e_t+h_1\,i\vec u$ with $h_0,h_1\in\mathbb{R}$ — block-diagonal in the Peirce basis, $\tilde H=h_{++}\tilde\Pi_++h_{--}\tilde\Pi_-$ with $h_{\pm\pm}=h_0\pm h_1$.

**The commutator of two roots.** For two unit axes,

$$
[i\vec u,i\vec v]=-[\vec u,\vec v]=-2\,\vec u\times\vec v .
$$

At $\vec v=\vec e_x$: $\vec u\times\vec e_x=\tfrac45\vec e_y$, so

$$
[i\vec u,i\vec e_x]=-\tfrac85\vec e_y\neq0 :
$$

the transverse root does not commute with the declared one, and the flow it generates moves the axis. The commutator is nonzero exactly for non-parallel axes — the same condition that makes the two projectors non-commuting ([Worked Case: One Qubit, One Chosen Axis](worked-case-one-qubit-one-chosen-axis-the-bit-the-dephasing-and-the-transverse-part.html), §7).

**What the condition concerns.** It concerns the generator, not the state: it states when an evolution preserves the declared context. It is not a claim that an apparatus produces such a generator.

## Checks

| check | expression | value |
| --- | --- | --- |
| rotor unitary, first | $\tilde U\tilde U^{*}$ for $\tfrac35e_t+\tfrac45\vec u$ | $e_t$ |
| axis fixed by the rotor about $\vec u$ | $R\vec u-\vec u$ | $0$ |
| axis after a quarter turn about $\vec e_x$ | $R\vec u$ | $0.6\vec e_x-0.8\vec e_y$ |
| axis after $\tilde U=\vec e_y$ | $R\vec u+\vec u$ | $0$ |
| projectors swapped by $\vec e_y$ | $\vec e_y\tilde\Pi_+(\vec u)(-\vec e_y)-\tilde\Pi_-(\vec u)$ | $0$ |
| diagonal-phase unitary | $\tilde U\tilde U^{*}$ for $d_+=i$, $d_-=1$ | $e_t$ |
| projectors fixed by the torus | $\tilde U\tilde\Pi_\pm\tilde U^{*}-\tilde\Pi_\pm$ | $0$ |
| nilpotent relative phase | $\tilde U\vec\Pi_{\mathrm{nil},+-}\tilde U^{*}-i\vec\Pi_{\mathrm{nil},+-}$ | $0$ |
| nilpotents are null | $N(\vec\Pi_{\mathrm{nil},+-})$, $N(\vec\Pi_{\mathrm{nil},-+})$ | $0,\ 0$ |
| nilpotent map under the exchange | $\vec e_y\vec\Pi_{\mathrm{nil},+-}(-\vec e_y)-\vec\Pi_{\mathrm{nil},-+}$ | $0$ |
| corner | $\tilde\Pi_+\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_--\vec\Pi_{\mathrm{nil},+-}$ | $0$ |
| commutator of the roots | $[i\vec u,i\vec e_x]$ | $-\tfrac85\vec e_y$ |

The residuals are exact; the arithmetic was checked in the $2\times2$ representation $\vec e_{\imath}\mapsto-i\sigma_{\imath}$, $i\vec u\mapsto\vec u\cdot\vec\sigma$.

## Summary

- Conjugation by a rotor $\tilde U=c\,e_t+s\vec w$ maps $\mathbb{A}_{\vec u}$ to $\mathbb{A}_{R\vec u}$, with $R$ the rotation by $\theta=2\arcsin s$ about $\vec w$.
- The axis is kept iff $R\vec u=\pm\vec u$: the rotations about $\vec u$ (the diagonal torus $\mathbb{T}^{2}$) and the half turns about an axis orthogonal to $\vec u$ (the exchange $\mathbb{Z}_2$).
- The torus fixes both projectors and multiplies the nilpotents by the relative phase $d_+\bar d_-$; at $d_+=i$, $d_-=1$ that phase is $i$.
- The exchange $\tilde U=\vec e_y$ swaps the two projectors and reads the pair $(p_+,p_-)$ backwards.
- A Hermitian generator preserves the context iff it commutes with $i\vec u$, that is iff it lies in $\mathbb{A}_{\vec u}$: $[i\vec u,i\vec v]=-2\vec u\times\vec v$, here $-\tfrac85\vec e_y$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tilde U$ | the $*$-unitary, a rotor $c\,e_t+s\vec w$ |
| $R_{\vec w}(\theta)$ | the rotation induced on the Hermitian directions |
| $\mathbb{T}^{2}$ | the diagonal phases $d_+\tilde\Pi_++d_-\tilde\Pi_-$ |
| $\mathbb{Z}_{2}$ | the exchange of the two projectors, here $\vec e_y$ |
| $\vec u_2,\vec u_3$ | the ordered transverse pair, $-\tfrac45\vec e_x+\tfrac35\vec e_z$, $-\vec e_y$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $\tfrac12(\vec u_2+i\vec u_3)$, the nilpotent in the corner $(+-)$ |

## Further Reading

- [The Normaliser of a Declared Context: Which Evolutions Keep the Axis](the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis.html)
- [The Chosen Axis: One Direction, One Involution, One Bit](the-chosen-axis-one-direction-one-involution-one-bit.html)
- [The Glue of the Two Carriers: The Morita Context of a Chosen Axis](the-glue-of-the-two-carriers-the-morita-context-of-a-chosen-axis.html)
- [Worked Case: One Qubit, One Chosen Axis](worked-case-one-qubit-one-chosen-axis-the-bit-the-dephasing-and-the-transverse-part.html), for the projectors, the weights and the commutator used here.
