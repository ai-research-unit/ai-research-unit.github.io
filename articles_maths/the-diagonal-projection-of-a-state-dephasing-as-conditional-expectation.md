# __The Diagonal Projection of a State: Dephasing as Conditional Expectation__

## Introduction

One axis gives a map on the whole algebra: keep the two diagonal corners, delete the two mixed ones. This article defines that map, proves that it is a unital idempotent trace-preserving positive map of Kraus rank two, computes its action on the Bloch vector, states the four Peirce coordinates of a state with the modulus of the off-diagonal one, and proves that two non-parallel axes do not commute.

**Question.** What does the diagonal map at one axis do, what is it as a channel, and what does it delete?

**Answer.** $\Xi_{\vec u_{\mathrm r}}(X)=\tilde\Pi_{\mathrm{id},++}X\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}X\tilde\Pi_{\mathrm{id},--}$ is the conditional expectation onto $\mathbb{A}_{\vec u_{\mathrm r}}$: linear, unital, idempotent, positive, trace preserving, of Kraus rank two, with the two projectors as Kraus operators. On a state it maps $\vec s$ to $(\vec u_{\mathrm r}\cdot\vec s)\vec u_{\mathrm r}$; it is the projection of the Bloch vector onto the axis. Its image is $\mathbb{A}_{\vec u_{\mathrm r}}$ and its kernel on the Hermitian slice is the mixed part of the state. Two non-parallel axes give non-commuting maps.

## The Map

**Definition.** The **diagonal projection** at the declared axis $\vec u_{\mathrm r}$ is the linear map
$$
\Xi_{\vec u_{\mathrm r}}:\mathbb{B}\longrightarrow\mathbb{B},\qquad
\Xi_{\vec u_{\mathrm r}}(X):=\tilde\Pi_{\mathrm{id},++}X\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}X\tilde\Pi_{\mathrm{id},--}.
$$

**Theorem (it is the canonical projection onto the declared context).** The map $\Xi_{\vec u_{\mathrm r}}$ is linear, its image is $\mathbb{A}_{\vec u_{\mathrm r}}$, it fixes $\mathbb{A}_{\vec u_{\mathrm r}}$ pointwise, and
$$
\Xi_{\vec u_{\mathrm r}}^{2}=\Xi_{\vec u_{\mathrm r}},\qquad \Xi_{\vec u_{\mathrm r}}(e_t)=e_t,\qquad \tau(\Xi_{\vec u_{\mathrm r}}(X))=\tau(X).
$$
*Proof.* Linearity is the linearity of the products. The image: $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}X\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ lies in the corner $A_{\varsigma\varsigma}$, which is the line $\mathbb{C}\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$; the two terms lie in the two lines of $\mathbb{A}_{\vec u_{\mathrm r}}$. Fixed points: if $X\in\mathbb{A}_{\vec u_{\mathrm r}}$ then $X$ commutes with the projectors, so $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}X\tilde\Pi_{\mathrm{id},\varsigma\varsigma}=\tilde\Pi_{\mathrm{id},\varsigma\varsigma}X$ and the sum is $(e_t)X=X$. Idempotence: the image is in $\mathbb{A}$ and the map fixes $\mathbb{A}$. Unitality and the trace: $\Xi(e_t)=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ and $\tau(\Xi(X))=\tau\bigl((\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})X\bigr)=\tau(X)$ by cyclicity.

**Theorem (completely positive, Kraus rank two).** $\Xi_{\vec u_{\mathrm r}}$ is completely positive and trace preserving, with Kraus operators the two projectors:
$$
\Xi_{\vec u_{\mathrm r}}(X)=\sum_{\varsigma}\tilde\Pi_{\mathrm{id},\varsigma\varsigma}X\tilde\Pi_{\mathrm{id},\varsigma\varsigma},\qquad
\sum_{\varsigma}\tilde\Pi_{\mathrm{id},\varsigma\varsigma}^{*}\tilde\Pi_{\mathrm{id},\varsigma\varsigma}=e_t .
$$
Its Kraus rank is two. On a positive element $\tilde X^{*}\tilde X$ it reads $\Xi_{\vec u_{\mathrm r}}(\tilde X^{*}\tilde X)=\sum_\varsigma(\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\tilde X)^{*}(\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\tilde X)$, a sum of two positive elements.
*Proof.* The displayed Kraus form is the definition, the completeness is the completeness of the projectors, and a sum of squares of the displayed form is positive. The rank is two because the two Kraus operators are linearly independent: on $A_{++}$ the first acts by the identity and the second by zero.

**Theorem (the conditional expectation).** $\Xi_{\vec u_{\mathrm r}}$ is the orthogonal projection, for the trace inner product $\langle X,Y\rangle=\tau(X^{*}Y)$, onto the subalgebra $\mathbb{A}_{\vec u_{\mathrm r}}$, and it satisfies the module property
$$
\Xi_{\vec u_{\mathrm r}}(AXB)=A\,\Xi_{\vec u_{\mathrm r}}(X)\,B\qquad(A,B\in\mathbb{A}_{\vec u_{\mathrm r}},\ X\in\mathbb{B}).
$$
*Proof.* For $\varsigma\neq\varsigma'$ the product $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}$ is zero, so the mixed corners lie in the kernel and the diagonal ones are fixed. The kernel is then the mixed part, and it is the orthogonal complement of $\mathbb{A}$ for the trace inner product because $\tau(\tilde\Pi_{\mathrm{id},\varsigma\varsigma}X\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}\,A)=0$ for $A\in\mathbb{A}$ and $\varsigma\neq\varsigma'$, one of the two projectors being killed by $A$. For the module property write $A=\sum a_\varsigma\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ and $B=\sum b_{\varsigma'}\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}$, expand $AXB$ in the corners, and apply $\Xi$: the mixed terms vanish and the diagonal ones give $\sum_\varsigma a_\varsigma b_\varsigma\tilde\Pi_{\mathrm{id},\varsigma\varsigma}X\tilde\Pi_{\mathrm{id},\varsigma\varsigma}=A\Xi(X)B$.

## The Action on the State

**Theorem (the Bloch action).** For a state $\tilde\rho$,
$$
\Xi_{\vec u_{\mathrm r}}(\tilde\rho)=p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--}
=\tfrac12\Bigl(e_t+i(\vec u_{\mathrm r}\cdot\vec s)\vec u_{\mathrm r}\Bigr),
$$
where $p_\pm=\tfrac12(1\pm\vec u_{\mathrm r}\cdot\vec s)$ are the weights of [States and the Born Weight on a Declared Context](states-and-the-born-weight-on-a-declared-context.html).
*Proof.* Each summand lies in a corner, which is a line: $\tilde\Pi_{\mathrm{id},++}\tilde\rho\tilde\Pi_{\mathrm{id},++}=\alpha_+\tilde\Pi_{\mathrm{id},++}$ with $\alpha_+=\tau(\tilde\Pi_{\mathrm{id},++}\tilde\rho)=p_+$ by the corner computation of [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html) and the cyclicity of the trace; the same for the second. The sum is $p_+\tfrac12(e_t+S)+p_-\tfrac12(e_t-S)=\tfrac12(e_t+(p_+-p_-)S)$ and $p_+-p_-=\vec u_{\mathrm r}\cdot\vec s$.

**Corollary (the Bloch vector is projected onto the axis).** The image state has Bloch vector $\vec s'=(\vec u_{\mathrm r}\cdot\vec s)\vec u_{\mathrm r}$: the component of $\vec s$ in the plane orthogonal to the axis is deleted and the component along the axis is kept. The trace is preserved, the purity decreases to $\tfrac12(1+(\vec u_{\mathrm r}\cdot\vec s)^{2})$, and the image lies in the segment of [States and the Born Weight on a Declared Context](states-and-the-born-weight-on-a-declared-context.html).
*Proof.* The Bloch vector is read from the display: $\tfrac12(e_t+i\vec s')$ with $\vec s'=(\vec u_{\mathrm r}\cdot\vec s)\vec u_{\mathrm r}$. The purity is the purity formula of the same article.

**Corollary (the map is idempotent on states and on the algebra).** $\Xi^{2}=\Xi$ as maps; on states, applying the map twice is applying it once, and its image is exactly the segment.
*Proof.* The first is the theorem above. The image of a state is a state of the context, and $\Xi$ fixes the context; every state of the context is the image of itself.

**The kernel.** On the Hermitian slice the kernel of $\Xi_{\vec u_{\mathrm r}}$ is the set of the Hermitian elements whose diagonal corners vanish, that is, the mixed part $A_{+-}\oplus A_{-+}$ intersected with the slice. For a state the mixed part is $\tfrac12 i\vec s_\perp$ with $\vec s_\perp$ the component of $\vec s$ orthogonal to the axis; it is the coherence, and the map deletes it.

## The Four Peirce Coordinates of a State

**Theorem (the coordinates).** Let $\tilde\rho=\tfrac12(e_t+i\vec s)$ be a state, let $\vec s_\parallel=(\vec u_{\mathrm r}\cdot\vec s)\vec u_{\mathrm r}$ and $\vec s_\perp=\vec s-\vec s_\parallel$, and let $\vec u_2,\vec u_3$ be a completion of the axis. Then
$$
\tilde\rho=p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--}+\alpha\,\vec\Pi_{\mathrm{nil},+-}+\bar\alpha\,\vec\Pi_{\mathrm{nil},-+},
$$
with $p_\pm=\tfrac12(1\pm\vec u_{\mathrm r}\cdot\vec s)$, $\alpha=\tfrac12\bigl(b+ia\bigr)$ for $\vec s_\perp=a\vec u_2+b\vec u_3$, and
$$
|\alpha|=\tfrac12|\vec s_\perp| .
$$
*Proof.* Write $\vec s=\vec s_\parallel+\vec s_\perp$; then $\tfrac12(e_t+i\vec s_\parallel)\in\mathbb{A}_{\vec u_{\mathrm r}}$ is the diagonal part and $\tfrac12 i\vec s_\perp$ is the mixed part. Express $\tfrac12 i(a\vec u_2+b\vec u_3)$ in the basis $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\vec u_2+i\vec u_3)$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(-\vec u_2+i\vec u_3)$: comparing the coefficients of $\vec u_2$ and $\vec u_3$ gives $\alpha-\bar\alpha=ia$ and $\alpha+\bar\alpha=b$, so $\alpha=\tfrac12(b+ia)$ and $|\alpha|^{2}=\tfrac14(a^{2}+b^{2})$. The star sends $\vec\Pi_{\mathrm{nil},+-}$ to $\vec\Pi_{\mathrm{nil},-+}$ and conjugates the coefficient, so the Hermitian condition on the state is the pair $\alpha$ and $\bar\alpha$.

**The names.** $p_+$ and $p_-$ are the **diagonal coordinates**, real, non-negative and summing to one. $\alpha$ is the **off-diagonal coordinate**: its modulus is half the transverse length of the Bloch vector, and its argument is the azimuth of the transverse component in the frame $(\vec u_2,\vec u_3)$. Under a rotation of the completion by $\theta$ the coefficient $\alpha$ picks up the phase $e^{i\theta}$, so the modulus is canonical and the argument is frame-dependent.

**The image and the deleted part.** $\Xi_{\vec u_{\mathrm r}}$ keeps $p_\pm$ and deletes $\alpha$: the display shows the projection as the deletion of the off-diagonal coordinate.

## Two Axes: Non-Commutation

**Theorem (the commutator of two projectors).** For two axes $\vec u_{\mathrm r},\vec v_{\mathrm r}$,
$$
\bigl[\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),\tilde\Pi_{\mathrm{id},++}(\vec v_{\mathrm r})\bigr]
=-\tfrac12\,\vec u_{\mathrm r}\times\vec v_{\mathrm r},
$$
and the two pairs of projectors commute exactly when the axes are parallel or antiparallel.
*Proof.* $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u_{\mathrm r})$, so the commutator is $\tfrac14[i\vec u_{\mathrm r},i\vec v_{\mathrm r}]=-\tfrac14[\vec u_{\mathrm r},\vec v_{\mathrm r}]=-\tfrac12\vec u_{\mathrm r}\times\vec v_{\mathrm r}$, using the vector commutator of [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html). The cross product vanishes exactly when the axes are parallel.

**Corollary (the maps do not commute).** For two non-parallel axes the two maps $\Xi_{\vec u_{\mathrm r}},\Xi_{\vec v_{\mathrm r}}$ do not commute, and the order of the two deletions changes the state.
*Proof.* The commutators of the two pairs of projectors are non-zero: $\Xi_{\vec u_{\mathrm r}}\Xi_{\vec v_{\mathrm r}}$ and $\Xi_{\vec v_{\mathrm r}}\Xi_{\vec u_{\mathrm r}}$ differ on the algebra because their defining sums of products differ by the commutators of the projectors.

**Corollary (a recorded diagonal is a coherence in another basis).** A state of the segment of $\vec v_{\mathrm r}$ has off-diagonal coordinate $\alpha=\tfrac12|\vec s_\perp|$ at the axis $\vec u_{\mathrm r}$ with $\vec s_\perp$ the component of $\vec s$ orthogonal to $\vec u_{\mathrm r}$; for non-parallel axes that component is non-zero, so a state diagonal in one declared context is coherent in the other.
*Proof.* The state of the segment has $\vec s=s\vec v_{\mathrm r}$; its component orthogonal to $\vec u_{\mathrm r}$ is $s(\vec v_{\mathrm r}-(\vec u_{\mathrm r}\cdot\vec v_{\mathrm r})\vec u_{\mathrm r})$, which vanishes only for parallel axes; the modulus formula is the coordinate theorem.

## Summary

- $\Xi_{\vec u_{\mathrm r}}(X)=\tilde\Pi_{\mathrm{id},++}X\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}X\tilde\Pi_{\mathrm{id},--}$ is the canonical projection onto $\mathbb{A}_{\vec u_{\mathrm r}}$: linear, unital, idempotent, positive, trace preserving, Kraus rank two.
- On a state it gives $p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--}$ with Bloch vector $(\vec u_{\mathrm r}\cdot\vec s)\vec u_{\mathrm r}$; it is the orthogonal projection of the Bloch vector onto the axis.
- The Peirce coordinates of a state are the two weights and the off-diagonal $\alpha$ with $|\alpha|=\tfrac12|\vec s_\perp|$.
- $\Xi_{\vec u_{\mathrm r}}$ keeps the weights and deletes $\alpha$.
- Two non-parallel axes give projectors whose commutator is $-\tfrac12\vec u_{\mathrm r}\times\vec v_{\mathrm r}$ and maps that do not commute; a state diagonal in one context is coherent in the other.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Xi_{\vec u_{\mathrm r}}$ | the diagonal projection at the axis |
| $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ | the projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ |
| $p_\pm$ | the weights $\tfrac12(1\pm\vec u_{\mathrm r}\cdot\vec s)$ |
| $\vec s_\parallel,\vec s_\perp$ | the components of $\vec s$ along and across the axis |
| $\alpha=\tfrac12(b+ia)$ | the off-diagonal Peirce coordinate |
| $|\alpha|=\tfrac12|\vec s_\perp|$ | the modulus of the coherence |

## Further Reading

- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html), where the pinching at a pair of projectors is a worked example among the channels.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html), for the Lüders channel and its identification with the pinching.
- [Channels, Completely Positive Maps, Kraus, Choi and Stinespring](channels-completely-positive-maps-kraus-choi-and-stinespring.html), the general theory of the Kraus form.
- [The Conditional Expectation Operator](the-conditional-expectation-operator.html), the operator form of the conditional expectation in the probability theory of the corpus.
- [The Four Strata in the Informational Sector of the Reduced Biquaternions](the-four-strata-in-the-informational-sector-of-the-reduced-biquaternions.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
