# __Impurity in a Boosted Frame: The Invariant and the Read Value__

----> <a href="../articles_physics_simplified/impurity-in-a-boosted-frame_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A boost sends a state to an element that is not a state. The scalar part of the image is not one, so the image is a point of the cone and not of the slice, and the only way to read it as a state is to divide by that scalar. The operation is a projection, it is not invertible, and everything in this article follows from taking it seriously.

Two quantities have been called the impurity of a state, and they behave in opposite ways. The quaternionic norm $N$ of the element is invariant under the congruence, exactly as the mass squared is invariant under the Lorentz group. The impurity $N'$ of the projected state is not: it runs, and along the axis it runs as $\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$. **The first is the object's; the second is the observer's; and the thermodynamics is written with the second.**

Notation: the congruence is written with the full rapidity, $\tilde U=\cosh\theta_{\mathrm{rap}}\,e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, so every angle here is $\theta_{\mathrm{rap}}$; the rotor's half-angle form $\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$ is its square root and is not used below.

The findings are stated in advance.

1. The congruence does not preserve the slice. The scalar part of the image is $\cosh\theta_{\mathrm{rap}}+s_{\parallel}\sinh\theta_{\mathrm{rap}}$, verified to $1.3\times10^{-13}$ on four hundred draws; at $\lvert\vec v\rvert=0.799$ and $\lvert\vec s\rvert=0.640$ it is $1.646306301$. A state is a section, and the group moves points off it.
2. $N$ of the element is invariant. $\lvert N(\tilde U\tilde Q\tilde U^{*})-N(\tilde Q)\rvert\le4.1\times10^{-15}$ on five hundred pairs, and $1.4\times10^{-14}$ along a whole one-parameter path. This is the exact analogue of the invariance of $m^{2}$ and it is the only invariant of the pair.
3. The read impurity is $N'=N/t'{}^{2}$. Verified to $2.5\times10^{-16}$ on five hundred pairs, with no hypothesis on the state and none on the boost.
4. Along the axis it is a sech squared of the shifted rapidity. $N'=\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$, to $1.4\times10^{-15}$ over twenty-eight pairs spanning two decades of $\beta$.
5. It has a maximum, and the maximum is the centre. $N'\le\tfrac14$ for every state and every boost, with equality exactly when the image is the maximally mixed state, that is, when $\theta_{\mathrm{rap}}=\Theta$. The largest value found over four thousand random pairs is $0.249819912871$.
6. It runs because the state runs. The signed coordinate obeys the Möbius law $z'=(z+t)/(1+zt)$ exactly, so the rapidity subtracts and the impurity follows by arithmetic; off the axis $r'$ obeys no addition law, while $N'=N/t'{}^{2}$ still holds to $2.5\times10^{-16}$.
7. No boost purifies the object and every strong boost purifies the reading. $N$ is unchanged while $N'\to0$ as $\theta_{\mathrm{rap}}\to\infty$; the two statements are consistent because they are about different points of the cone.

The notation is that of the companions. The element is $\tilde Q=t\,e_t/2+i\vec s/2$ with $t=2\,\mathrm{Sc}\,\tilde Q$; a state is an element with $t=1$, written $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ with $\lvert\vec s_\Psi\rvert\le1$. The quaternionic norm is $N(\tilde Q)=\tfrac14\bigl(t^{2}-\lvert\vec s\rvert^{2}\bigr)$, which on the slice is the impurity $N=\tfrac14(1-\lvert\vec s\rvert^{2})$; the read impurity is $N'=N(\tilde Q)/t'{}^{2}$, which equals $\tfrac14(1-\lvert\vec s'\rvert^{2})$ for the projected vector. The congruence is $\mathrm{Cg}_{\tilde U}:\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$; $\tilde U_{\vec v}$ is the boost rotor of rapidity $\theta_{\mathrm{rap}}=\operatorname{artanh}\lvert\vec v\rvert$; $s_{\parallel}=\vec s\cdot\vec u$ is the component along the boost axis. The thermal rapidity is $\Theta=\beta\lvert\vec h_\Psi\rvert$, and the sample value of the Hamiltonian magnitude is $\lvert\vec h_\Psi\rvert=1.7$.

One convention fixes the signs. The boost is taken along $+\vec u$, the Gibbs state as in the companion is at $-\tanh\Theta\,\vec u$, so $s_{\parallel}=-\tanh\Theta$ and the rapidity law reads $\Theta'=\Theta-\theta_{\mathrm{rap}}$. Along the axis the read impurity is therefore $\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$, which is symmetric under $\theta_{\mathrm{rap}}\mapsto2\Theta-\theta_{\mathrm{rap}}$ and peaks at $\theta_{\mathrm{rap}}=\Theta$.

## The Slice Is Not Preserved

### What the congruence does to a state

The image of a state is an element whose scalar part is not one. For a boost of rapidity $\theta_{\mathrm{rap}}$ along $\vec u$,
$$
t'=2\,\mathrm{Sc}\bigl(\tilde U\tilde Q\tilde U^{*}\bigr)=\cosh\theta_{\mathrm{rap}}+s_{\parallel}\sinh\theta_{\mathrm{rap}} ,
$$
verified to $1.3\times10^{-13}$ on four hundred random states and boosts. The identity is the statement that the congruence acts on the four-vector $(\tfrac12 t,\tfrac12\vec s)$ as a Lorentz transformation, and the scalar part is its time component.

So $t'=1$ only on a measure-zero set of the group. It holds for the identity, for boosts orthogonal to $\vec s$, and for the one rapidity $\theta_{\mathrm{rap}}$ at which $\cosh\theta_{\mathrm{rap}}+s_{\parallel}\sinh\theta_{\mathrm{rap}}=1$; elsewhere the image is off the slice. Three draws make the size plain: at $\lvert\vec v\rvert=0.7990$ and $\lvert\vec s\rvert=0.6396$ the scalar part is $1.646306301$; at $0.4716$ and $0.2936$ it is $1.147065545$; at $0.4570$ and $0.3915$ it is $1.062890663$.

The consequence is that the congruence is not an action on the state space. It is an action on the cone, and the state space is a section of the cone. An action on the cone does not descend to an action on a section unless it preserves the section, and this one does not. Whatever a boosted observer is said to measure, it cannot be the congruence applied to the state and left there.

### The projection is the only reading

There is exactly one way to make a state out of the image, and it is forced. A state is an element with $t=1$ and with a vector of modulus at most one. Given the image with scalar part $t'>0$, the unique positive multiple with scalar part one is $\tilde Q/t'$, whose vector is $\vec s'=\vec s_{\Sigma}/t'$ where $\vec s_\Sigma$ is the vector part of the image. The projection is division by $t'=2\,\mathrm{Sc}$, it is a projection, and it discards the information in $t'$ — which is exactly the information that the congruence created.

The discarded information is not lost, because $t'$ is computable from the pair. That is the structure of the whole article: the group moves a state off the slice, the off-slice displacement is measured by $t'$, the state one reads is the projection, and every statement about what the observer loses or gains is a statement about what $t'$ does.

The projection is not a group action, and the companion's measurements say how far it is from one. Two projected boosts of rapidity $0.3$, one along $\vec e_x$ and one along $\vec e_y$, applied to $(0.35,0.35,0)$ in the two orders, give $(0.511462,0.546758,0)$ and $(0.546758,0.511462,0)$, a difference of $0.035296$. Along a single axis the same two boosts compose exactly, to $2.2\times10^{-16}$, and so do two rotations of the same angle; the affinity test of the companion is the same failure seen from the other side. A reader who wants a group action on states has to quotient, and the quotient is not a group.

## The Invariant

### $N$ of the element does not move

The quaternionic norm of the image equals the norm of the original. For five hundred random pairs,
$$
\bigl\lvert N\bigl(\tilde U\tilde Q\tilde U^{*}\bigr)-N(\tilde Q)\bigr\rvert\le4.1\times10^{-15},
$$
and along a one-parameter path of forty-nine rapidities the worst deviation is $1.4\times10^{-14}$. The reason is structural: the congruence preserves the quaternionic norm because $\lvert\tilde U\rvert=1$, and the norm is the Minkowski length of $(\tfrac12t,\tfrac12\vec s)$ up to a quarter.

This is the mirror of mass, and the mirror is exact. In the material sector the invariant of the Lorentz group is $m^{2}$, the norm of the momentum biquaternion; in the informational sector the invariant of the same group is $N$, the norm of the state biquaternion. Neither depends on the frame, both are quadratic, and both fix a hyperboloid: $N=\mathrm{const}$ is the statement that the state lies on a sphere of the ball, exactly as $m=\mathrm{const}$ is the statement that the momentum lies on a mass shell.

The consequence is a prohibition with content. $N\ge0$ for every state and $N=0$ exactly on the pure ones. Since $N$ is invariant, **no boost turns a mixed state into a pure one, and none turns a pure state into a mixed one**. The check at three rapidities returns $\lvert\vec s'\rvert=1.000000000000000$ for a pure state, with $N'$ at the level of $10^{-17}$ and of either sign, which is the arithmetic zero.

### What the invariance does not give

It does not give a reading. $N$ is a property of the element, and the element is not what an observer holds. An observer holds a state, because a state is what assigns probabilities, and the probabilities come from the slice condition $t=1$. So the invariant is not the thing the observer reports, and the article's second half is about what the observer reports instead.

It does not make the read impurity a monotone. The invariant is constant along the orbit and the read impurity is not even monotone in $\theta_{\mathrm{rap}}$: it rises to $\tfrac14$ at the centre and falls on the other side. Two quantities, two behaviours, one of them invariant.

## The Read Impurity

### The formula

The read impurity is the invariant divided by the square of the scalar part. For every state and every boost,
$$
N'=\frac{N}{t'{}^{2}}=\frac{N}{\bigl(\cosh\theta_{\mathrm{rap}}+s_{\parallel}\sinh\theta_{\mathrm{rap}}\bigr)^{2}},
$$
verified to $2.5\times10^{-16}$ on five hundred random pairs. The identity is one line: $N'=\tfrac14(1-\lvert\vec s_\Sigma\rvert^{2}/t'{}^{2})=\bigl(t'{}^{2}-\lvert\vec s_\Sigma\rvert^{2}\bigr)/(4t'{}^{2})=N/t'{}^{2}$, and it needs no hypothesis beyond $t'>0$.

The formula separates the object from the frame. $N$ is the numerator, and it is invariant. $t'$ is the denominator, and it is the frame. A boost changes only the denominator, so the read impurity is the invariant measured in units of the observer's scalar part. That is the precise sense in which the impurity is renormalised, and the word is not a metaphor: the object's number is divided by a frame-dependent factor.

### The closed form along the axis

Along the axis the denominator is a hyperbolic cosine of a difference. With $s_{\parallel}=-\tanh\Theta$,
$$
t'=\cosh\theta_{\mathrm{rap}}-\tanh\Theta\sinh\theta_{\mathrm{rap}}=\frac{\cosh(\Theta-\theta_{\mathrm{rap}})}{\cosh\Theta},
$$
and $N=\tfrac14\operatorname{sech}^{2}\Theta$, so
$$
N'=\tfrac14\operatorname{sech}^{2}\bigl(\Theta-\theta_{\mathrm{rap}}\bigr).
$$
The check over twenty-eight pairs, with $\beta$ from $0.1$ to $2$ and $\theta_{\mathrm{rap}}$ from $-1.5$ to $4$, has a worst deviation of $1.4\times10^{-15}$.

The closed form is the same function as the companion's heat capacity. There $C=\Theta^{2}\operatorname{sech}^{2}\Theta$; here $N'=\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$. Both are a sech squared of a rapidity, and the second is the first with the rapidity shifted by the boost and the prefactor replaced by $\tfrac14$. The read impurity of a boosted Gibbs state is the impurity of the Gibbs state at the shifted inverse temperature, which is the statement the whole construction was built to make.

### The maximum is the centre

$N'$ cannot exceed $\tfrac14$, and it reaches $\tfrac14$ at one rapidity. Since a state has $\lvert\vec s'\rvert\ge0$, $N'\le\tfrac14$; equality is $\lvert\vec s'\rvert=0$, that is, the maximally mixed state. Along the axis that is $\theta_{\mathrm{rap}}=\Theta$, and the numbers at three values of $\beta$ are $0.250000000000$ with $\lvert\vec s'\rvert$ at $6.3\times10^{-17}$, $2.0\times10^{-16}$ and $1.1\times10^{-15}$.

The maximum has a reading, and it is the striking one. The impurity an observer reports is largest when the observer's frame is the one in which the state has infinite temperature. A frame that is neither the state's rest frame nor far from it reports less; the two extremes report nothing at all, since $N'\to0$ at both ends. **The most mixed thing a boosted observer can be shown is the state's own infinite-temperature frame**, and no boost shows more.

The bound holds off the axis, where no closed form does. Over four thousand random (state, boost) pairs the largest read impurity is $0.249819912871$, and the algebraic test $(1-\lvert\vec s\rvert^{2})-t'{}^{2}\le0$ holds as an identity, which is $N'\le\tfrac14$ rearranged. Off the axis the maximum is approached but not attained, because the boost would have to be exactly the one that lands the state on the centre, and that boost exists only for the axis.

### The table

One state, six boosts. $\beta=0.7$, $\lvert\vec h_\Psi\rvert=1.7$, so $\Theta=1.19$; the object has $N=0.077534686$ and $\lvert\vec s\rvert=0.830578869$ throughout.

| $\theta_{\mathrm{rap}}$ | $t'$ | $N'$ | $\lvert\vec s'\rvert$ | reading |
| --- | --- | --- | --- | --- |
| $0.0$ | $1.000000000$ | $0.077534686$ | $0.830578869$ | the state's own frame |
| $0.3$ | $0.792410393$ | $0.123479740$ | $0.711393732$ | warmer, more mixed |
| $0.6$ | $0.656674206$ | $0.179802661$ | $0.529895608$ | warmer still |
| $1.0$ | $0.566983357$ | $0.241187841$ | $0.187746206$ | near infinite temperature |
| $1.19$ | $0.556901017$ | $0.250000000$ | $0$ | exactly the centre |
| $1.5$ | $0.583875095$ | $0.227434388$ | $0.300437097$ | inverted, cooling |
| $2.5$ | $1.107117487$ | $0.063257003$ | $0.864275413$ | deeply inverted, nearly pure |

Read the last column and then the third. The observer's state first becomes more mixed, passes through the centre, then becomes purer than it started, and tends to a pure state. The object's impurity did not move by $10^{-15}$. The table is the article: one row is a state, the column is a reading, and the two disagree because the reading divides by $t'$.

The approach to purity is exponential, at the same rate as the companion's. As $\theta_{\mathrm{rap}}\to\infty$, $t'\simeq\tfrac12(1+s_{\parallel})e^{\theta_{\mathrm{rap}}}$, so $N'\simeq4N e^{-2\theta_{\mathrm{rap}}}/(1+s_{\parallel})^{2}$; the measured ratios to that asymptote are $0.948512229$ at $\theta_{\mathrm{rap}}=3$ and $0.992789942$ at $\theta_{\mathrm{rap}}=4$. The exponent is two, which is the exponent of $1-r$ in the companion, because both are $\operatorname{sech}^{2}$ and both are functions of one rapidity difference.

## Velocity Addition Along the Axis

### The Möbius law for the signed coordinate

The signed coordinate along the axis obeys the addition law exactly. With $z=-\tanh\Theta$ and $t=\tanh\theta_{\mathrm{rap}}$,
$$
z'=\frac{z+t}{1+zt},
$$
verified to every printed digit on nine pairs spanning $\beta=0.2$ to $1.5$ and both signs of $\theta_{\mathrm{rap}}$; for example $\beta=0.7$, $\theta_{\mathrm{rap}}=+1.0$ gives $z'=-0.187746206$, and $(z+t)/(1+zt)=-0.187746206$.

This is the law of composition of velocities, and there is no second law. It is the same formula as the companion's $r_{1+2}=(r_1+r_2)/(1+r_1r_2)$, applied to the signed coordinate rather than the modulus, and it is the same formula as Einstein's addition. The reason is that a boost is a boost: the projected congruence is the Lorentz group acting on the ball, and the Lorentz group composes by that formula in every one of its models.

So the impurity runs by velocity addition because the state runs by velocity addition. $N'$ is a function of $\lvert z'\rvert$ alone along the axis, and $\lvert z'\rvert$ obeys the addition law, so $N'$ inherits it. The article makes no separate claim about the impurity; the impurity has no dynamics of its own.

### Off the axis the state has no addition law, and the impurity still has a formula

A tilted boost does not leave the family, and then $\lvert\vec s'\rvert$ obeys nothing simple. With $\beta=0.6$ and $\theta_{\mathrm{rap}}=0.9$ tilted by $30^\circ$, $60^\circ$ and $90^\circ$, the read radii are $0.522830462$, $0.788626159$ and $0.895363542$, against the axial prediction $0.119427299$; the departure is the same order as the tilt. The reason is the one the Wigner companion gives: non-collinear boosts do not commute and their composition carries a rotation, so there is no one-parameter family to have a law on.

The formula survives where the law does not. At the same three tilts $N'=N/t'{}^{2}$ holds to $2.5\times10^{-16}$ and the values are $0.181662077$, $0.094517195$ and $0.049581032$. **The renormalisation is general; the addition law is a property of the abelian case.** A reader who remembers only the addition law has remembered the special case.

## Objections

The objection is that the article makes entropy frame-dependent, and entropy is not. The objection has the right conclusion and the wrong scope. What the article makes frame-dependent is $N'$, the impurity of the state an observer holds, and that is not the same object as the invariant $N$. The second law constrains channels, and a change of frame is not a channel: it is a change of description, it is invertible, and the information about $t'$ is retained in the element. Nothing in the article says that a process can lower the read impurity; the companion's affinity test says a congruence that changes the radius is not a process at all.

A second objection is that projection is a choice, and another normalisation would give another answer. The choice is forced. A state must have scalar part one, because a density operator has unit matrix trace and the element's scalar part is half of it. Any other normalisation produces an element with a different scalar part, which is not a state and does not assign probabilities. The only freedom is an overall sign, and the sign is fixed by requiring the scalar part to be positive.

A third objection is that the infinite-boost limit makes every state pure, which is absurd. It is not absurd; it is the projective structure showing itself. $t'\to\infty$ means the observer's scalar part grows without bound, the projected vector $\vec s'=\vec s_\Sigma/t'$ is driven to zero, and the read impurity goes with it. The object's $N$ is untouched at $0.077535$ in the table's example, and $N'$ is $0.063257$ at $\theta_{\mathrm{rap}}=2.5$ and falls like $e^{-2\theta_{\mathrm{rap}}}$ thereafter. A statement about a limit of frames is not a statement about a state.

## What Is Not Claimed

It does not claim that a laboratory observer performs this reading. A boost of rapidity $2.5$ corresponds to $\lvert\vec v\rvert=0.9866$, and the limit $\theta_{\mathrm{rap}}\to\infty$ is unphysical. The article's subject is the algebraic structure of the reading, and every statement is exact for every $\theta_{\mathrm{rap}}$.

It does not resolve the moving-frame temperature. The companion computes $T/\gamma=T/\cosh\theta_{\mathrm{rap}}$ from the period of the thermal element; this article computes $N/t'{}^{2}$ from the projection. Both are exact; they are readings of different objects, and the article does not identify them.

It does not claim that $N'$ is a Shannon entropy. It is the linear impurity of the read state, which is a monotone function of the Rényi-2 entropy and not of the von Neumann one. The statements are about $N'$ and hold for $N'$.

It does not extend the closed form off the axis. $\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$ requires the boost to be along the state's axis; off the axis the formula $N/t'{}^{2}$ stands and the closed form does not.

## Summary

The congruence does not preserve the slice, so the image of a state is not a state. The scalar part of the image is $\cosh\theta_{\mathrm{rap}}+s_{\parallel}\sinh\theta_{\mathrm{rap}}$, verified to $1.3\times10^{-13}$; it equals one only exceptionally. The reading is the projection onto $t=1$, and **it is a projection and not an action**.

$N$ of the element is the invariant and $N'=N/t'{}^{2}$ is the reading. The first is unchanged to $4.1\times10^{-15}$ on five hundred pairs and is the exact mirror of the invariance of $m^{2}$; the second is exact to $2.5\times10^{-16}$ and is the invariant in units of the observer's scalar part.

Along the axis the reading is $\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$, to $1.4\times10^{-15}$ over twenty-eight pairs, maximised at $\theta_{\mathrm{rap}}=\Theta$ where it is $\tfrac14$ exactly. The most mixed state a boosted observer can be shown is the state's own infinite-temperature frame; both extremes give zero.

It runs by velocity addition because the state does. The signed coordinate obeys $z'=(z+t)/(1+zt)$ exactly; off the axis no addition law holds and the formula $N'=N/t'{}^{2}$ holds anyway.

**No boost purifies the object, and every strong boost purifies the reading.** $N$ is constant while $N'\simeq4Ne^{-2\theta_{\mathrm{rap}}}/(1+s_{\parallel})^{2}$ falls; the two statements are about a point of the cone and its projection, and neither contradicts the other.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tilde Q=\tfrac12\bigl(t\,e_t+i\vec s\bigr)$ | an element of the cone; a state has $t=1$ |
| $t'=2\,\mathrm{Sc}\bigl(\tilde U\tilde Q\tilde U^{*}\bigr)$ | the scalar part of the image |
| $N=\tfrac14\bigl(t^{2}-\lvert\vec s\rvert^{2}\bigr)$ | the quaternionic norm; on the slice, the impurity $\tfrac14(1-\lvert\vec s\rvert^{2})$ |
| $N'=N/t'{}^{2}$ | the read impurity |
| $\vec s'$ | the projected vector, $\vec s_\Sigma/t'$ |
| $s_{\parallel}=\vec s\cdot\vec u$ | the component along the boost axis |
| $\theta_{\mathrm{rap}}$ | the boost rapidity; $\Theta=\beta\lvert\vec h_\Psi\rvert$ the thermal rapidity |
| $z=-\tanh\Theta$, $z'=(z+t)/(1+zt)$ | the signed coordinate and its Möbius law |
| $m^{2}$ | the material mirror of $N$ |

## Further Reading

- A. A. Ungar, *Analytic Hyperbolic Geometry and Albert Einstein's Special Theory of Relativity*, World Scientific, 2008 — the Möbius law, the ball and the composition of the Lorentz group in it
- J. A. Rhodes and M. D. Semon, "Relativistic velocity space, Wigner rotation, and Thomas precession", *American Journal of Physics* 72 (2004) 943–960 — the non-collinear case and why the abelian law stops
- W. Rindler, *Relativity: Special, General and Cosmological*, 2nd ed., Oxford University Press, 2006 — the Lorentz transformation of a four-vector and the invariance of its length
- M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press, 2000 — the Bloch ball, the trace condition and the linear entropy
- A. Peres, *Quantum Theory: Concepts and Methods*, Kluwer, 1993 — the state as a positive operator of unit trace, and what a normalisation discards
- S. L. Adler, *Quaternionic Quantum Mechanics and Quantum Fields*, Oxford University Press, 1995 — the quaternionic norm and its indefiniteness
- *The Gibbs Path Is Not a Group Orbit* — the family as a diameter, the metrics and the affinity test
- *Inverse Temperature as a Rapidity: Translation, Addition and the Common Bound* — the shift law, the addition of rapidities and the composition of radii
- *The Lorentz Group on the Bloch Ball: Projective Action and Two Metrics* — the ball as the Klein model and $2\,\mathrm{Sc}$ as the running quantity
- *Bures Isometries of the Bloch Ball: Rotations, the Slice and the Conformal Boundary* — the polar split and $2\,\mathrm{Sc}$ as the dividing line
- *The Wigner Angle of Two Boosts* — the Wigner rotation that the off-axis case carries
