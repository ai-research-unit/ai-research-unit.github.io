# __Worked Case: One Qubit, One Chosen Axis — the Bit, the Dephasing and the Transverse Part__

## Introduction

**The question.** One qubit, one chosen axis. What does the declared context compute exactly, and what does it throw away?

**The numbers.** The state is $\tilde\varpi=\tfrac12(e_t+i\vec s)$ with $\vec s=\vec e_x$, so the Bloch radius is $\lvert\vec s\rvert=1$ and the state is pure. The axis is

$$
\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z,\qquad \vec u^{2}=-e_t,\qquad \vec u\cdot\vec s=\tfrac35 .
$$

The 3–4–5 triple makes every number rational: $\vec u\cdot\vec s=0.6$, the transverse radius of the state is $0.8$, the two weights are $0.8$ and $0.2$.

**What is asked.** Five questions.

1. The two projectors, and whether they are idempotent, orthogonal and complete.
2. The two Born weights.
3. The dephased state and its place on the state segment.
4. What the channel forgot: the transverse vector, the coherence, the purity.
5. The same state along three axes, and the commutator of two of them.

**The answers.** $\tilde\Pi_{\pm}=\tfrac12(e_t\pm i\vec u)=\tfrac12e_t\pm\tfrac3{10}i\vec e_x\pm\tfrac25i\vec e_z$ are idempotent, orthogonal and sum to $e_t$; $p_+=0.8$, $p_-=0.2$; $\Xi_{\vec u}(\tilde\varpi)=\tfrac12(e_t+0.6\,i\vec u)=\tfrac12(e_t+i\vec s')$ with $\vec s'=0.6\vec u$, of radius $0.6$; the channel forgot $\vec s_{\perp}=(0.64,0,-0.48)$ of length $0.8$, and the linear entropy rose from $0$ to $0.32$; the record along $\vec u$ is $(0.8,0.2)$, along $\vec e_z$ it is $(0.5,0.5)$, along $\vec e_x$ it is $(1,0)$; and $[\tilde\Pi_+(\vec u),\tilde\Pi_+(\vec e_x)]=-\tfrac12\vec u\times\vec e_x=-\tfrac25\vec e_y$.

**The conventions.** The algebra is that of *Algebra and Element Conventions*: $\vec e_x\vec e_y=\vec e_z$, $\vec e_{\imath}^{\,2}=-e_t$, $i$ central. The state is the Hermitian element $\tilde\varpi=\tfrac12(e_t+i\vec s)$, $2\,\mathrm{Sc}\,\tilde\varpi=1$, $\lvert\vec s\rvert\le1$. The projectors, the Peirce corners and the channel are those of the subcategory *A Chosen Axis*; the Born weight is $p=2\,\mathrm{Sc}(\tilde\Pi\tilde\varpi)$. The axis is chosen by the reader, for this one reading, and by nothing in the algebra.

## 1. The State and the Axis

In coefficient form,

$$
\tilde\varpi=\tfrac12e_t+\tfrac12 i\vec e_x,\qquad
\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z .
$$

Both are read off one line: the state's four coefficients are $\bigl(\tfrac12,\tfrac12i,0,0\bigr)$ in the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$; the axis is a unit pure quaternion, $\vec u^{2}=-e_t$, and has no $y$-component. **No datum of the algebra prefers this line**: the statement that the reader declares it is the whole content of the word *chosen*.

**The two projections of the state's vector.** Write $\vec s$ in the frame the axis names:

$$
\vec s_{\parallel}=(\vec u\cdot\vec s)\vec u=0.6\vec u=(0.36,0,0.48),\qquad
\vec s_{\perp}=\vec s-\vec s_{\parallel}=(0.64,0,-0.48),
$$
with $\lvert\vec s_{\parallel}\rvert=0.6$, $\lvert\vec s_{\perp}\rvert=0.8$, and $0.36+0.64=1$. The first number is what the context reads; the second is what it does not.

## 2. The Two Projectors

$$
\tilde\Pi_{\pm}=\tfrac12(e_t\pm i\vec u)=\tfrac12e_t\pm\tfrac3{10}i\vec e_x\pm\tfrac25i\vec e_z .
$$

**Idempotence.** $(i\vec u)^{2}=i^{2}\vec u^{2}=(-1)(-e_t)=+e_t$, so

$$
\tilde\Pi_+^{2}=\tfrac14\bigl(e_t+2i\vec u+(i\vec u)^{2}\bigr)=\tfrac14\bigl(e_t+2i\vec u+e_t\bigr)=\tilde\Pi_+ ,
$$

and the same for $\tilde\Pi_-$.

**Orthogonality and completeness.** $\tilde\Pi_+\tilde\Pi_-=\tfrac14\bigl(e_t-(i\vec u)^{2}\bigr)=0$ and $\tilde\Pi_++\tilde\Pi_-=e_t$.

**Hermiticity.** ${}^{*}$ conjugates the coefficient and negates the vectors: $(i\vec u)^{*}=\bar i\,(-\vec u)=i\vec u$. So both projectors are Hermitian.

**Why the $i$.** The pure quaternion $\vec u$ has square $-e_t$ and no real eigenvalue; the Hermitian element is $i\vec u$, of square $+e_t$, and its spectral projectors are the two above. The root, not the direction, is the operator; the direction is the label. This is the first link of the chain, and it is the only place the reader's choice enters.

## 3. The Two Born Weights

$$
p_{\pm}=2\,\mathrm{Sc}(\tilde\Pi_{\pm}\tilde\varpi)=\tfrac12\bigl(1\pm\vec u\cdot\vec s\bigr).
$$

**By hand, for $+$.** Expand

$$
\tilde\Pi_+\tilde\varpi=\tfrac14(e_t+i\vec u)(e_t+i\vec s)
=\tfrac14\bigl(e_t+i(\vec u+\vec s)-\vec u\vec s\bigr),
$$

and use the quaternion product $\vec u\vec s=-\vec u\cdot\vec s+\vec u\times\vec s$. Here

$$
\vec u\cdot\vec s=0.6,\qquad
\vec u\times\vec s=(\tfrac35,0,\tfrac45)\times(1,0,0)=(0,\tfrac45,0),
$$

so $\tilde\Pi_+\tilde\varpi=\tfrac14\bigl(1.6+i(\vec u+\vec s)-0.8\vec e_y\bigr)$: scalar part $0.4$, hence $p_+=0.8$.

**For $-$.**
$\tilde\Pi_-\tilde\varpi=\tfrac14(e_t-i\vec u)(e_t+i\vec s)=\tfrac14\bigl(e_t+i(\vec s-\vec u)+\vec u\vec s\bigr)=\tfrac14\bigl(0.4+i(\vec s-\vec u)+0.8\vec e_y\bigr)$: scalar part $0.1$, hence $p_-=0.2$.

**The sum.** $p_++p_-=\tfrac12(1+\vec u\cdot\vec s)+\tfrac12(1-\vec u\cdot\vec s)=1$.

**The reading.** The pair is the projection of the Bloch vector on the axis, halved and shifted: $(p_+,p_-)=(0.8,0.2)$. The state has three numbers; the record has two of the only kind the context can hold — the projection on $\vec u$ and its complement.

## 4. The Dephasing Channel

$$
\Xi_{\vec u}(\tilde\varpi)=\tilde\Pi_+\tilde\varpi\tilde\Pi_++\tilde\Pi_-\tilde\varpi\tilde\Pi_- .
$$

**Closed form.** Expanding with $\tilde\Pi_\pm=\tfrac12(e_t\pm i\vec u)$ and using $(i\vec u)^{2}=e_t$,

$$
\Xi_{\vec u}(\tilde\varpi)=\tfrac12\bigl(e_t+(\vec u\cdot\vec s)\,i\vec u\bigr)=\tfrac12(e_t+0.6\,i\vec u).
$$

**In coefficients.**

$$
\Xi_{\vec u}(\tilde\varpi)=\tfrac12e_t+0.18\,i\vec e_x+0.24\,i\vec e_z .
$$

**As a state.** It is $\tfrac12(e_t+i\vec s')$ with

$$
\vec s'=(\vec u\cdot\vec s)\vec u=0.6\vec u=(0.36,0,0.48),\qquad \lvert\vec s'\rvert=0.6 .
$$

**As a point of the context.** $\Xi_{\vec u}(\tilde\varpi)=0.8\,\tilde\Pi_++0.2\,\tilde\Pi_-$: the diagonal expansion in the two projectors, with the weights as coefficients. It is the point $(0.8,0.2)$ of the segment $\{p\,\tilde\Pi_++(1-p)\tilde\Pi_-:p\in[0,1]\}$ — the state space of the declared context.

**The channel is idempotent.** $\vec u\cdot\vec s'=0.6$ again, so $\Xi_{\vec u}(\tilde\varpi')=\tilde\varpi'$. The channel is a projection and not a flow: it has no time parameter.

## 5. What the Channel Forgot

- **The transverse vector.** $\vec s_{\perp}=(0.64,0,-0.48)$, of length $0.8=\sqrt{1-0.36}$. It is the azimuth and the radius of the state in the plane orthogonal to $\vec u$.
- **The Peirce coherence.** $\lvert Q_{+-}\rvert=\tfrac12\lvert\vec s_{\perp}\rvert=0.4$. The phase of $Q_{+-}$ is the azimuth in the oriented transverse plane, so it needs the ordered transverse pair $\vec u_2,\vec u_3$ and the orientation bit; its modulus is fixed by $\vec u$ alone.
- **The purity.** $2\,\mathrm{Sc}(\tilde\varpi^{2})=\tfrac12(1+\lvert\vec s\rvert^{2})$: from $1$ (pure) to $\tfrac12(1+0.36)=0.68$. The linear entropy $1-2\,\mathrm{Sc}\,\tilde\varpi^{2}$ goes from $0$ to $0.32$.

**What is not forgotten.** The two weights. They are unchanged by the channel, and they are what a record of the chosen axis is.

## 6. The Same State Along Three Axes

The state is one thing; the record is a function of the axis. With $\vec s=\vec e_x$:

| axis | $\vec u\cdot\vec s$ | record $(p_+,p_-)$ | reading |
| --- | --- | --- | --- |
| $\vec e_x$ | $1$ | $(1,0)$ | definite $+$ |
| $\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z$ | $0.6$ | $(0.8,0.2)$ | biased |
| $\vec e_z$ | $0$ | $(0.5,0.5)$ | uniform |

Three axes, three records, one state. The record is not a property of the state: it is the diagonal of a chosen basis, and the diagonal is a different pair for each basis. **Which pair is a record is what the declaration decides.**

## 7. Complementarity of Two Axes: the Commutator

**The identity.** For two unit axes $\vec u,\vec v$,

$$
\tilde\Pi_+(\vec u)\tilde\Pi_+(\vec v)-\tilde\Pi_+(\vec v)\tilde\Pi_+(\vec u)=-\tfrac12\,\vec u\times\vec v .
$$

*Proof.* The products are $\tfrac14(e_t+i\vec u+i\vec v-\vec u\vec v)$ and its reverse $\tfrac14(e_t+i\vec v+i\vec u-\vec v\vec u)$; subtracting and writing $\vec u\vec v=-\vec u\cdot\vec v+\vec u\times\vec v$ gives $\tfrac14(-\vec u\vec v+\vec v\vec u)=-\tfrac12\vec u\times\vec v$. $\square$

**Numbers.** $\vec u\times\vec e_x=(0,\tfrac45,0)$, so

$$
[\tilde\Pi_+(\vec u),\tilde\Pi_+(\vec e_x)]=-\tfrac12\bigl(0,\tfrac45,0\bigr)=-\tfrac25\vec e_y ,
$$

a pure vector with a real coefficient, hence anti-Hermitian as a commutator must be. It is nonzero: the two projectors do not commute.

**When the two contexts agree.** The commutator vanishes iff $\vec u\times\vec v=0$, that is iff $\vec u=\pm\vec v$ — and $\vec v=-\vec u$ gives the same pair of projectors with the labels exchanged, so the same context. **Two declared contexts have a common Boolean refinement exactly when the axes are parallel.**

**The intersection.** $\mathbb{A}_{\vec u}\cap\mathbb{A}_{\vec v}=\mathbb{C}e_t$ for non-parallel axes. *Proof:* $a\,e_t+b\,i\vec u=c\,e_t+d\,i\vec v$ forces $b\vec u=d\vec v$; two non-parallel vectors are linearly independent, so $b=d=0$. The only common element is the scalar.

**The Hermitian-root form.** With $i\vec u=2\tilde\Pi_+(\vec u)-e_t$, the same identity reads $[i\vec u,i\vec v]=-2\,\vec u\times\vec v$; at $\vec v=\vec e_x$ this is $-\tfrac{8}{5}\vec e_y$.

## Checks

| check | expression | value |
| --- | --- | --- |
| $\tilde\Pi_{\pm}$ idempotent | $\tilde\Pi_\pm^{2}-\tilde\Pi_\pm$ | $0$ |
| orthogonal | $\tilde\Pi_+\tilde\Pi_-$ | $0$ |
| complete | $\tilde\Pi_++\tilde\Pi_-$ | $e_t$ |
| Hermitian | $(\tilde\Pi_\pm)^{*}-\tilde\Pi_\pm$ | $0$ |
| weights | $p_+,p_-$ | $0.8,\ 0.2$ |
| weights sum | $p_++p_-$ | $1$ |
| dephased state | $\Xi_{\vec u}(\tilde\varpi)-\tfrac12(e_t+0.6\,i\vec u)$ | $0$ |
| segment coordinates | $\Xi_{\vec u}(\tilde\varpi)-(0.8\tilde\Pi_++0.2\tilde\Pi_-)$ | $0$ |
| channel idempotent | $\Xi_{\vec u}(\tilde\varpi')-\tilde\varpi'$ | $0$ |
| purity before, after | $2\,\mathrm{Sc}(\tilde\varpi^{2})$, $2\,\mathrm{Sc}(\tilde\varpi'^{2})$ | $1,\ 0.68$ |
| transverse vector | $\vec s-\vec s_{\parallel}$ | $(0.64,0,-0.48)$ |
| commutation | $[\tilde\Pi_+(\vec u),\tilde\Pi_+(\vec e_x)]$ | $-\tfrac25\vec e_y$ |

The residuals are algebraic: every entry is an identity of exact rational numbers, and the arithmetic was checked in the $2\times2$ representation $\vec e_{\imath}\mapsto-i\sigma_{\imath}$, $i\vec s\mapsto\vec s\cdot\vec\sigma$, where $\tilde\varpi\mapsto\tfrac12(I+\sigma_1)$ and the weights are $\operatorname{tr}(\tilde\Pi_\pm\tilde\varpi)$.

## Summary

- One axis $\vec u$ gives the two projectors $\tilde\Pi_\pm=\tfrac12(e_t\pm i\vec u)$; the record is the pair $(p_+,p_-)=\tfrac12(1\pm\vec u\cdot\vec s)$, here $(0.8,0.2)$.
- The channel $\Xi_{\vec u}(\tilde\varpi)=\tfrac12(e_t+(\vec u\cdot\vec s)i\vec u)$ projects onto the diagonal copy: $\vec s'=0.6\vec u$, a point of the segment.
- The channel forgets the transverse vector $(0.64,0,-0.48)$, the coherence of modulus $0.4$, and the purity above $0.68$; the linear entropy goes $0\to0.32$.
- The same state read along $\vec e_x,\vec u,\vec e_z$ gives $(1,0)$, $(0.8,0.2)$, $(0.5,0.5)$: the axis is what declares which pair is the record.
- Two contexts share a refinement iff the axes are parallel; the commutator is $-\tfrac12\vec u\times\vec v$, here $-\tfrac25\vec e_y$; for non-parallel axes the intersection is $\mathbb{C}e_t$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\vec u$ | the chosen axis, $\tfrac35\vec e_x+\tfrac45\vec e_z$ |
| $\tilde\Pi_\pm$ | $\tfrac12(e_t\pm i\vec u)$, the two projectors |
| $\tilde\varpi$ | the state $\tfrac12(e_t+i\vec s)$, $\vec s=\vec e_x$ |
| $p_\pm$ | the Born weights $2\,\mathrm{Sc}(\tilde\Pi_\pm\tilde\varpi)$ |
| $\Xi_{\vec u}$ | the dephasing channel, projection onto the diagonal copy |
| $\vec s_{\parallel},\vec s_{\perp}$ | $0.6\vec u$ and $(0.64,0,-0.48)$ |
| $Q_{+-}$ | the off-diagonal Peirce coordinate, modulus $0.4$ |

## Further Reading

- [The Chosen Axis: One Direction, One Involution, One Bit](the-chosen-axis-one-direction-one-involution-one-bit.html)
- [The Peirce Coordinates of a State: The Record on the Diagonal and the Coherence off It](the-peirce-coordinates-of-a-state-the-record-on-the-diagonal-and-the-coherence-off-it.html)
- [The Calculus of a Declared Context: What the Reduced Layer Supplies](the-calculus-of-a-declared-context-what-the-reduced-layer-supplies.html)
- [Decoherence as Idempotent Projection](decoherence-as-idempotent-projection.html)
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html)
- [Worked Case: Evolutions That Keep the Axis](worked-case-evolutions-that-keep-the-axis-the-normaliser-at-work.html), for the unitaries that keep this axis and the ones that move it.
