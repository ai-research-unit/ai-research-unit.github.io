# __Impurity in a Boosted Frame: The Invariant and the Read Value (simplified)__

----> <a href="../articles_physics/impurity-in-a-boosted-frame.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A boost sends a state to an element that is not a state — its scalar part is not one, so the image lies on the cone and not on the slice — and reading it as a state requires dividing by that scalar; the quaternionic norm $N$ of the element is invariant under the congruence, exactly as $m^{2}$ is invariant under the Lorentz group, while the impurity $N'=N/t'^{2}$ of the projected state runs, along the axis as $\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$ — the first is the object's, the second is the observer's, and the thermodynamics is written with the second.

## The Load-Bearing Ideas

### 1. The congruence does not preserve the slice

The element is $\tilde Q=t\,e_t/2+i\vec s/2$ with $t=2\,\mathrm{Sc}\,\tilde Q$ (twice the scalar part); a state has $t=1$, written $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ with $\lvert\vec s_{\Psi}\rvert\le1$; the quaternionic norm is $N(\tilde Q)=\tfrac14(t^{2}-\lvert\vec s\rvert^{2})$, which on the slice is the impurity $N=\tfrac14(1-\lvert\vec s\rvert^{2})$. The congruence is $\mathrm{Cg}_{\tilde U}:\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ with $\tilde U_{\vec v}$ the boost rotor of rapidity $\theta_{\mathrm{rap}}=\operatorname{artanh}\lvert\vec v\rvert$, and $s_{\parallel}=\vec s\cdot\vec u$ the component along the boost axis $\vec u$.

For a boost of rapidity $\theta_{\mathrm{rap}}$ along $\vec u$,

$$
t'=2\,\mathrm{Sc}\bigl(\tilde U\tilde Q\tilde U^{*}\bigr)=\cosh\theta_{\mathrm{rap}}+s_{\parallel}\sinh\theta_{\mathrm{rap}} ,
$$

verified to $1.3\times10^{-13}$ on four hundred random states and boosts — the congruence acting on $(\tfrac12t,\tfrac12\vec s)$ as a Lorentz transformation, with $t'$ its time component. So $t'=1$ only on a measure-zero set: the identity, boosts orthogonal to $\vec s$, and the one rapidity solving $\cosh\theta_{\mathrm{rap}}+s_{\parallel}\sinh\theta_{\mathrm{rap}}=1$. Three draws: at $\lvert\vec v\rvert=0.7990$ and $\lvert\vec s\rvert=0.6396$, $t'=1.646306301$; at $0.4716$ and $0.2936$, $1.147065545$; at $0.4570$ and $0.3915$, $1.062890663$.

The congruence is not an action on the state space — it acts on the cone, and the state space is a section of the cone; an action on the cone descends to a section only if it preserves it, and this one does not.

### 2. The projection is forced, and it is not a group action

Given the image with $t'>0$, the unique positive multiple with scalar part one is $\tilde Q/t'$, whose vector is $\vec s'=\vec s_{\Sigma}/t'$ ($\vec s_{\Sigma}$ the image's vector part). The projection is division by $t'$, and it discards exactly the information the congruence created — which is not lost, since $t'$ is computable from the pair. The projection is not a group action: two projected boosts of rapidity $0.3$, along $\vec e_x$ and $\vec e_y$, applied to $(0.35,0.35,0)$ in the two orders, give $(0.511462,0.546758,0)$ and $(0.546758,0.511462,0)$, a difference of $0.035296$; along a single axis the same two boosts compose exactly, to $2.2\times10^{-16}$, as do two rotations of the same angle. A reader who wants a group action on states has to quotient, and the quotient is not a group.

### 3. $N$ of the element does not move

$$
\bigl\lvert N\bigl(\tilde U\tilde Q\tilde U^{*}\bigr)-N(\tilde Q)\bigr\rvert\le4.1\times10^{-15}
$$

on five hundred random pairs, and $1.4\times10^{-14}$ along a one-parameter path of forty-nine rapidities. Structural: the congruence preserves $N$ because $\lvert\tilde U\rvert=1$, and $N$ is the Minkowski length of $(\tfrac12t,\tfrac12\vec s)$ up to a quarter. The mirror of mass is exact: in the material sector the Lorentz invariant is $m^{2}$, the momentum biquaternion's norm; in the informational sector it is $N$, the state biquaternion's norm — neither frame-dependent, both quadratic, both fixing a hyperboloid, $N=\mathrm{const}$ saying the state lies on a sphere of the ball as $m=\mathrm{const}$ says the momentum lies on a mass shell.

The prohibition has content: $N\ge0$ for every state and $N=0$ exactly on the pure ones, so no boost turns a mixed state into a pure one, or a pure one into a mixed one; at three rapidities a pure state gives $\lvert\vec s'\rvert=1.000000000000000$ with $N'$ at the $10^{-17}$ level and of either sign, the arithmetic zero.

What the invariance does not give: a reading — an observer holds a state, because a state is what assigns probabilities, and the probabilities come from $t=1$ — and it does not make the read impurity monotone, since $N'$ rises to $\tfrac14$ at the centre and falls on the other side.

### 4. The read impurity is the invariant divided by the observer's scalar part

$$
N'=\frac{N}{t'^{2}}=\frac{N}{\bigl(\cosh\theta_{\mathrm{rap}}+s_{\parallel}\sinh\theta_{\mathrm{rap}}\bigr)^{2}},
$$

verified to $2.5\times10^{-16}$ on five hundred random pairs, needing no hypothesis beyond $t'>0$. The formula separates object from frame: $N$ is the numerator and invariant, $t'$ the denominator and the frame, so a boost changes only the denominator — the read impurity is the invariant measured in units of the observer's scalar part, and "renormalised" is not a metaphor: the object's number is divided by a frame-dependent factor.

Along the axis, with $s_{\parallel}=-\tanh\Theta$ (the Gibbs state at $-\tanh\Theta\,\vec u$, the thermal rapidity $\Theta=\beta\lvert\vec h_{\Psi}\rvert$),

$$
t'=\cosh\theta_{\mathrm{rap}}-\tanh\Theta\sinh\theta_{\mathrm{rap}}=\frac{\cosh(\Theta-\theta_{\mathrm{rap}})}{\cosh\Theta},\qquad N=\tfrac14\operatorname{sech}^{2}\Theta,\qquad N'=\tfrac14\operatorname{sech}^{2}\bigl(\Theta-\theta_{\mathrm{rap}}\bigr),
$$

worst deviation $1.4\times10^{-15}$ over twenty-eight pairs with $\beta$ from $0.1$ to $2$ and $\theta_{\mathrm{rap}}$ from $-1.5$ to $4$. The closed form is the companion's heat capacity shifted: there $C=\Theta^{2}\operatorname{sech}^{2}\Theta$, here $N'=\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$ — the read impurity of a boosted Gibbs state is the impurity of the Gibbs state at the shifted inverse temperature.

### 5. The maximum is the centre

$N'\le\tfrac14$ for every state and boost, since $\lvert\vec s'\rvert\ge0$; equality is $\lvert\vec s'\rvert=0$, the maximally mixed state, which along the axis is $\theta_{\mathrm{rap}}=\Theta$ — at three values of $\beta$, $N'=0.250000000000$ with $\lvert\vec s'\rvert$ at $6.3\times10^{-17}$, $2.0\times10^{-16}$ and $1.1\times10^{-15}$. The reading is striking: the impurity an observer reports is largest when the observer's frame is the one in which the state has infinite temperature — the most mixed thing a boosted observer can be shown is the state's own infinite-temperature frame, and no boost shows more; both extremes report nothing, $N'\to0$ at both ends. Off the axis no closed form, but the bound holds: over four thousand random pairs the largest read impurity is $0.249819912871$, and the algebraic test $(1-\lvert\vec s\rvert^{2})-t'^{2}\le0$ holds as an identity (which is $N'\le\tfrac14$ rearranged); off the axis the maximum is approached, not attained, because the boost landing the state on the centre exists only for the axis.

| $\theta_{\mathrm{rap}}$ | $t'$ | $N'$ | $\lvert\vec s'\rvert$ | reading |
|---|---|---|---|---|
| $0.0$ | $1.000000000$ | $0.077534686$ | $0.830578869$ | the state's own frame |
| $0.3$ | $0.792410393$ | $0.123479740$ | $0.711393732$ | warmer, more mixed |
| $0.6$ | $0.656674206$ | $0.179802661$ | $0.529895608$ | warmer still |
| $1.0$ | $0.566983357$ | $0.241187841$ | $0.187746206$ | near infinite temperature |
| $1.19$ | $0.556901017$ | $0.250000000$ | $0$ | exactly the centre |
| $1.5$ | $0.583875095$ | $0.227434388$ | $0.300437097$ | inverted, cooling |
| $2.5$ | $1.107117487$ | $0.063257003$ | $0.864275413$ | deeply inverted, nearly pure |

One state throughout ($\beta=0.7$, $\lvert\vec h_{\Psi}\rvert=1.7$, so $\Theta=1.19$; $N=0.077534686$, $\lvert\vec s\rvert=0.830578869$). The observer's state first becomes more mixed, passes the centre, then becomes purer than it started, tending to a pure state — and the object's impurity did not move by $10^{-15}$; one row is a state, the column is a reading, and they disagree because the reading divides by $t'$. The approach to purity is exponential: as $\theta_{\mathrm{rap}}\to\infty$, $t'\simeq\tfrac12(1+s_{\parallel})e^{\theta_{\mathrm{rap}}}$, so $N'\simeq4Ne^{-2\theta_{\mathrm{rap}}}/(1+s_{\parallel})^{2}$, with measured ratios to that asymptote $0.948512229$ at $\theta_{\mathrm{rap}}=3$ and $0.992789942$ at $\theta_{\mathrm{rap}}=4$; the exponent is two, as in the companion, because both are $\operatorname{sech}^{2}$ of one rapidity difference.

### 6. It runs by velocity addition because the state does

With $z=-\tanh\Theta$ and $t=\tanh\theta_{\mathrm{rap}}$, the signed coordinate obeys

$$
z'=\frac{z+t}{1+zt},
$$

verified to every printed digit on nine pairs spanning $\beta=0.2$ to $1.5$ and both signs of $\theta_{\mathrm{rap}}$ (e.g. $\beta=0.7$, $\theta_{\mathrm{rap}}=+1.0$ gives $z'=-0.187746206$). This is Einstein's velocity-addition law, the same formula as the companion's $r_{1+2}=(r_{1}+r_{2})/(1+r_{1}r_{2})$ applied to the signed coordinate, because the projected congruence is the Lorentz group acting on the ball. $N'$ is a function of $\lvert z'\rvert$ alone along the axis, so it inherits the law — the impurity has no dynamics of its own.

Off the axis the state has no addition law and the formula still holds. With $\beta=0.6$ and $\theta_{\mathrm{rap}}=0.9$ tilted by $30^\circ$, $60^\circ$, $90^\circ$, the read radii are $0.522830462$, $0.788626159$, $0.895363542$ against the axial prediction $0.119427299$ — the departure of the order of the tilt, because non-collinear boosts do not commute and their composition carries a rotation. At the same three tilts $N'=N/t'^{2}$ holds to $2.5\times10^{-16}$, with values $0.181662077$, $0.094517195$, $0.049581032$. The renormalisation is general; the addition law is a property of the abelian case.

## What the Article Does Not Claim

- It does not claim a laboratory observer performs this reading: rapidity $2.5$ is $\lvert\vec v\rvert=0.9866$ and $\theta_{\mathrm{rap}}\to\infty$ is unphysical; the subject is the algebraic structure, exact for every $\theta_{\mathrm{rap}}$.
- It does not resolve the moving-frame temperature: the companion computes $T/\gamma=T/\cosh\theta_{\mathrm{rap}}$ from the thermal element's period, this article $N/t'^{2}$ from the projection — both exact, readings of different objects, not identified.
- It does not claim $N'$ is a Shannon entropy: it is the linear impurity of the read state, a monotone function of the Rényi-2 entropy and not of the von Neumann one.
- It does not extend the closed form off the axis: $\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$ requires the boost along the state's axis.
- It does not say a process can lower the read impurity: a change of frame is not a channel (it is invertible and retains $t'$), and a congruence that changes the radius is not a process at all.
- It does not leave the projection a choice: a density operator has unit trace, so the scalar part must be one; the only freedom is an overall sign, fixed by positivity.

## Five-Sentence Summary

1. The congruence moves a state off the slice, its scalar part becoming $\cosh\theta_{\mathrm{rap}}+s_{\parallel}\sinh\theta_{\mathrm{rap}}$, verified to $1.3\times10^{-13}$.
2. The only reading is the projection dividing by $t'$, which is not a group action — two $0.3$ boosts in different orders differ by $0.035296$.
3. $N$ of the element is invariant to $4.1\times10^{-15}$, the exact mirror of $m^{2}$, so no boost purifies or mixes the object.
4. The read impurity $N'=N/t'^{2}$ is exact to $2.5\times10^{-16}$, equals $\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$ along the axis to $1.4\times10^{-15}$, and peaks at $\tfrac14$ when $\theta_{\mathrm{rap}}=\Theta$, the state's infinite-temperature frame.
5. It runs by the Möbius addition law because the state does, and off the axis the law fails while the formula holds.

## One-Sentence Version

A boost carries a state off the slice, so what an observer reads is the projection whose impurity is the invariant $N$ divided by the frame's scalar part — a reading that runs, peaks at the state's infinite-temperature frame, and never changes the object.

## What This Simplification Omits

- The introduction's numbered findings list and notation paragraph, the objections section in full, and the summary, notation table and further reading.

Kept: the scalar-part law with three draws; the forced projection with the non-commutation numbers; the invariant bound and the pure-state check; the read-impurity formula and the sech-squared closed form; the maximum with its off-axis value; the seven-row table; the exponential approach; the Möbius law with the off-axis values; and every qualification.
