# __Inverse Temperature as a Rapidity: Translation, Addition and the Common Bound (simplified)__

----> <a href="../articles_physics/inverse-temperature-as-a-rapidity.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A boost of rapidity $\theta_{\mathrm{rap}}$ along the axis of a Gibbs state sends the inverse temperature to $\beta-\theta_{\mathrm{rap}}/\lvert\vec h_{\Psi}\rvert$, so the quantity a boost translates is not the temperature but the dimensionless product $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ ($\beta$ the inverse temperature, $\lvert\vec h_{\Psi}\rvert$ the Hamiltonian magnitude), which is additive under composition of boosts and is the Klein-metric distance from the maximally mixed state — it is a rapidity, and so $T=0$ and $v=1$ turn out to be the same limit of the same parameter.

## The Load-Bearing Ideas

### 1. One family, three labels, only one of which composes

The thermal family has one degree of freedom and three natural labels: $\beta$ (dimensionful, over the whole line), the Bloch radius $r=\tanh(\beta\lvert\vec h_{\Psi}\rvert)$ (dimensionless with $0\le r<1$), and $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ (dimensionless, over the whole line). They are related by one monotone map, $\Theta=\beta\lvert\vec h_{\Psi}\rvert$, $r=\tanh\lvert\Theta\rvert$, $\beta=\Theta/\lvert\vec h_{\Psi}\rvert$, so the choice is a choice of coordinate, not of physics — but only one of them behaves well under composition.

| $\Theta$ | $\beta$ | $T=1/\beta$ | $r$ | $1-r$ | $S$ (bits) | $C$ |
|---|---|---|---|---|---|---|
| $0.200000$ | $0.117647059$ | $8.50000$ | $0.197375320225$ | $8.026\times10^{-1}$ | $0.971713090$ | $0.038441719$ |
| $0.500000$ | $0.294117647$ | $3.40000$ | $0.462117157260$ | $5.379\times10^{-1}$ | $0.839941538$ | $0.196611933$ |
| $1.000000$ | $0.588235294$ | $1.70000$ | $0.761594155956$ | $2.384\times10^{-1}$ | $0.527065341$ | $0.419974342$ |
| $1.199679$ | $0.705693318$ | $1.41705$ | $0.833556559522$ | $1.664\times10^{-1}$ | $0.413430615$ | $0.439228840$ |
| $1.700000$ | $1.000000000$ | $1.00000$ | $0.935409070603$ | $6.459\times10^{-2}$ | $0.205775994$ | $0.361278526$ |
| $3.000000$ | $1.764705882$ | $0.56667$ | $0.995054753687$ | $4.945\times10^{-3}$ | $0.024975106$ | $0.088794334$ |
| $5.000000$ | $2.941176471$ | $0.34000$ | $0.999909204263$ | $9.080\times10^{-5}$ | $0.000720450$ | $0.004539581$ |

Two rows read twice: at $\Theta=1$ the temperature equals the Hamiltonian magnitude, the thermal analogue of the unit of rapidity; at $\Theta=1.199679$ the heat capacity is at its maximum while the radius is still $0.834$ — the peak is not near the boundary. The $\Theta=1.7$ row is the worked example: with $\lvert\vec h_{\Psi}\rvert=1.7$ it is $\beta=1$ exactly and $r=0.935409070603$.

Why the rapidity is the one that composes: if temperature were additive, two contacts would give the sum of temperatures — they do not; the composition of two thermal displacements is a translation of $\beta$, and translations of $\beta$ add, so the additive coordinate is $\Theta$.

### 2. The orbit of the centre, and the translation law

A boost of rapidity $\Theta$ along $\vec u_{\Psi}$ applied to the maximally mixed state $\tfrac12e_t$ and projected gives the Gibbs state at $\beta=\Theta/\lvert\vec h_{\Psi}\rvert$; at $\Theta=0.3$, $0.9$, $1.7$, $3.0$ the radius reproduces $r=\tanh\Theta$ to twelve decimals. The orbit of the centre is the family and the family is the orbit — the one-parameter subgroup's orbit is a diameter, both halves of it (the full group's orbit is the whole ball, which is why a transitive action singles out no curve). There is no separate rule for negative temperature: $\Theta$ is signed, $z=-\tanh\Theta$ is monotone in it, and the whole line is one orbit traversed once.

$$
\Theta'=\Theta-\theta_{\mathrm{rap}}
$$

verified to $8.0\times10^{-16}$ on thirty pairs including $\beta=0$ and both signs; in radius $r'=\tanh(\Theta-\theta_{\mathrm{rap}})$, in temperature $1/T'=1/T-\theta_{\mathrm{rap}}/\lvert\vec h_{\Psi}\rvert$. It is a translation, not a scaling. The companion's moving frame computes $T_{\mathrm{obs}}=T/\gamma=T/\cosh\theta_{\mathrm{rap}}$, and the observer's period is $\beta_{\mathrm{obs}}=\beta\sinh\theta_{\mathrm{rap}}$ — a multiplication of the period by time dilation — a different function of $\theta$ which the article does not identify with this one; it claims the subtraction, which is the one that composes. A positive boost heats the state and passes it through infinite temperature into negative temperature.

The parameter that translates is the parameter that measures: the Klein distance from the centre is $\operatorname{artanh}r$, and $\operatorname{artanh}(\tanh\Theta)=\Theta$, checked at $0.5$, $1.7$, $3.0$ to twelve decimals — the thermal rapidity is the arc length travelled from the maximally mixed state.

### 3. Rapidities add, radii compose, temperatures add harmonically

$$
\bigl\lVert\mathrm{Rp}_{\theta_2}\mathrm{Rp}_{\theta_1}(\vec s)-\mathrm{Rp}_{\theta_1+\theta_2}(\vec s)\bigr\rVert=7.0\times10^{-15}
$$

on two hundred compositions ($\mathrm{Rp}$ the projected map), so $\theta\mapsto\mathrm{Rp}_{\theta}$ is a homomorphism from the additive line into the ball's isometries, injective on the family. Ten contacts of rapidity $1$ put the state at $\Theta=10$ — $\beta=5.882353$, $r=0.999999995878$ — and the bookkeeping needs a sum, not a composition law for temperatures.

The radius obeys Einstein addition,

$$
r_{1+2}=\frac{r_{1}+r_{2}}{1+r_{1}r_{2}},
$$

since $r=\tanh\Theta$ and $\tanh$ adds by that theorem: $\tanh0.9=0.716297870$ and $\tanh0.8=0.664036770$ compose to $0.935409070603=\tanh1.7$; $\tanh1.5$ and $\tanh0.2$ compose to the same; $\tanh0.7$ with $\tanh(-0.5)$ composes to $0.197375320=\tanh0.2$. The Bloch radius is a velocity — dimensionless with $0\le r<1$, relativistic composition, one in the role of the unit speed — and the identity is not metaphorical, both being the addition theorem of $\tanh$ read on the boost group.

In temperature the same law is harmonic:

$$
\frac{1}{T}=\frac{1}{T_1}+\frac{1}{T_2},\qquad T=\frac{T_1T_2}{T_1+T_2},
$$

two contacts at $T=3$ and $T=5$ giving $T=1.875=15/8$ (radii $0.512907058$ and $0.327477395$ composing to $0.719528511=\tanh(1.7/1.875)=\tanh0.906667$). The parallel-resistor law — a reciprocal of an additive quantity always composes so.

Why the collinear case has no gyration: one axis, and the group of boosts along a line is abelian. The tilt test: along the axis the law holds to $3.1\times10^{-16}$; tilted $15^\circ$ the radius departs by $0.117$, by $45^\circ$ by $0.448$, by $90^\circ$ by $0.662$, where the state is off the family and its axis has moved. "Along $\vec u_{\Psi}$" is the hypothesis, not a convenience.

### 4. One bound carries two names

No finite rapidity gives $\lvert z\rvert=1$, so no finite temperature is zero: $z=-\tanh\Theta$ is strictly inside $(-1,1)$ for every real $\Theta$, the boundary being approached only as $\lvert\Theta\rvert\to\infty$ — the pure state $\tilde Q_{\mathrm{id}}(-\vec u_{\Psi})$, $T=0$, $r=1$. The kinematic statement is the same sentence: $v=\tanh\theta_{\mathrm{rap}}$ is strictly below one for every finite $\theta$, so since $r$ and $v$ are the same function of their rapidities, the boundary of the ball is the light cone of the thermal family, and the third law and the speed limit are one statement about the range of a rapidity. Negative temperature is inside: a state past the centre has $\Theta<0$ and $\lvert z\rvert<1$ still.

The rate is exponential with no free parameter: $1-\tanh\Theta=2e^{-2\Theta}/(1+e^{-2\Theta})$, so

$$
1-r\simeq2e^{-2\Theta}\qquad(\Theta\gg1),
$$

with ratios $0.999954602$ at $\Theta=5$, $0.997527377$ at $3$, $0.999999168$ at $7$. In temperature language $T=\lvert\vec h_{\Psi}\rvert/\Theta$ falls like $1/\Theta$ while the distance to the boundary falls like $e^{-2\Theta}$ — the boundary is approached in the rapidity, not the temperature, which is a bystander that happens to vanish. The numerical floor is a diagnostic, not physics: double precision resolves $1-r$ to about $10^{-16}$, reached at $\Theta=18.767254$, beyond which $r$ is stored as exactly one; a computation reporting the pure state at finite temperature has hit the arithmetic's floor, not the ball's boundary.

No finite sequence reaches it: with $n$ contacts of rapidity $1$, $r=\tanh n$ — $0.761594$ at $n=1$, $0.999909$ at $5$, $0.999999996$ at $10$ — and neither the temperature (falling as $1/n$) nor the distance (as $2e^{-2n}$) reaches its limit at any finite $n$, both reaching it at the same one. That is the third law in rapidity form: not "zero temperature is unattainable" but "the rapidity is a sum of finite terms and the bound is at an infinite sum" — the same arithmetic that makes the unit speed unreachable.

| thermal | kinematic |
|---|---|
| $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ | rapidity $\theta_{\mathrm{rap}}$ of the boost; $\beta$ is the inverse temperature, a length |
| $r=\tanh\Theta$ | $v=\tanh\theta_{\mathrm{rap}}$ |
| $T=\lvert\vec h_{\Psi}\rvert/\Theta$ | the reciprocal of the rapidity; no kinematic image |
| the maximally mixed state | the rest frame |
| the pure state | the light-like value |
| $T=0$ | $v=1$ |
| a thermal contact | a boost |
| $1/T=1/T_1+1/T_2$ | $v=(v_1+v_2)/(1+v_1v_2)$ |
| $S$, $C$ functions of $\Theta$ alone | $\gamma=\cosh\theta_{\mathrm{rap}}$ a function of $\theta_{\mathrm{rap}}$ alone |
| $\Theta\to\infty$ | $\theta\to\infty$ |

The dictionary stops where the analogy stops: the thermal family has no second spatial direction, so no Wigner angle; the entries that are exact are exact, and the ones that are analogies name the two ends of one segment.

### 5. The thermodynamics is a function of the rapidity alone

With $Z=2\cosh\Theta$ (up to the shift $e^{\beta h_t}$),

$$
S=\log2+\log\cosh\Theta-\Theta\tanh\Theta,\qquad C=\Theta^{2}\operatorname{sech}^{2}\Theta ,
$$

so two systems with different Hamiltonians at temperatures chosen so that $\beta_1\lvert\vec h_{\Psi,1}\rvert=\beta_2\lvert\vec h_{\Psi,2}\rvert$ have identical thermodynamics — the rapidity is the only thing the equilibrium state knows. Check: at $\beta=1$, $\lvert\vec h_{\Psi}\rvert=1.7$, the two-level formula $(\beta\Delta)^{2}e^{\beta\Delta}/(1+e^{\beta\Delta})^{2}$ with $\Delta=2\lvert\vec h_{\Psi}\rvert$ gives $0.361278526$ and $\Theta^{2}\operatorname{sech}^{2}\Theta$ gives $0.361278526$; entropy in bits $0.205775994$; linear entropy $\tfrac14\operatorname{sech}^{2}1.7=0.031252468$. Limits: as $\Theta\to0$, $S\to\log2$ and $C\to0$; as $\Theta\to\infty$, $S\to0$ and $C\to0$ — the entropy is monotone in $\lvert\Theta\rvert$ and the heat capacity is not.

The Schottky peak is at a rapidity no parameter can move: $\tanh\Theta=1/\Theta$ gives

$$
\Theta^{*}=1.199678640,\qquad C_{\max}=0.439228840 ,
$$

values $0.419974342$ at $\Theta=1$ and $0.282603299$ at $\Theta=2$ (sharp on the high side, shallow on the low), with peak temperature $T=\lvert\vec h_{\Psi}\rvert/1.199679=1.41705$ for $\lvert\vec h_{\Psi}\rvert=1.7$. The number is universal and the temperature is not — the peak sits at the same rapidity for every two-level system, the temperature scaling with the gap, so a table of peak temperatures omitting the gap is a table of unit conversions. The peak marks an interior point: at $\Theta^{*}$ the radius is $0.833557$, a sixth of the way from one, so reading the Schottky peak as a boundary effect is the error the rapidity coordinate prevents.

## What the Article Does Not Claim

- It does not identify temperature with rapidity as quantities: $T$ has the dimensions of $\lvert\vec h_{\Psi}\rvert$ and is the reciprocal of $\Theta$; the rapidity is the dimensionless product.
- It does not claim the thermal family is a geodesic submanifold beyond the diameter: it is a diameter, one dimension, geodesic of both metrics.
- It does not settle the moving-frame temperature: $T/\gamma$ from the period and the translation of $\Theta$ from the state are readings of different objects, and their relation is left open.
- It does not extend the composition law off the axis: it needs both boosts along $\vec u_{\Psi}$.
- It does not claim $T/\gamma$ and $\Theta-\theta_{\mathrm{rap}}$ agree as functions of $\theta_{\mathrm{rap}}$: $\gamma_1\gamma_2\neq\gamma_{12}$, so $\beta\gamma$ is not a group coordinate, while $\Theta-\theta$ is.
- It does not claim the identification is empty relabelling: $\Theta$ is additive under the group action that exists, not under a reparametrisation chosen to make it so, and the law $\Theta'=\Theta-\theta$ is verified to $8.0\times10^{-16}$.

## Five-Sentence Summary

1. The thermal family has three labels, and only $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ translates under a boost, $\Theta'=\Theta-\theta$ to $8.0\times10^{-16}$, and equals the Klein distance from the centre.
2. From the centre a boost of rapidity $\Theta$ produces the Gibbs state at $\beta=\Theta/\lvert\vec h_{\Psi}\rvert$, so the family is the orbit of the centre, a diameter.
3. Rapidities add to $7.0\times10^{-15}$, radii compose by Einstein addition and temperatures harmonically — $T=15/8$ from $T=3$ and $5$ — and the law needs one axis, failing by $0.117$ at a $15^\circ$ tilt.
4. One bound carries two names, $r<1$ and $v<1$, approached as $1-r\simeq2e^{-2\Theta}$, with the arithmetic's floor at $\Theta=18.767254$ and no finite sequence reaching the end.
5. Entropy and heat capacity depend on $\beta$ and $\lvert\vec h_{\Psi}\rvert$ only through $\Theta$, with the universal Schottky peak at $\Theta^{*}=1.199678640$ and $C_{\max}=0.439228840$.

## One-Sentence Version

The dimensionless product $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ is the rapidity of the thermal family — translated by boosts, additive under composition, measured as Klein distance, bounded at infinity — so that $T=0$ and $v=1$ are one unreachable point of one parameter.

## What This Simplification Omits

- The introduction's numbered findings and notation, the discussions of why the rapidity is the one that composes and of the three labels in full prose, the objections section, and the summary, notation table and further reading.

Kept: the three-label discussion and the seven-row table; the orbit and translation law; the homomorphism bound; the radius-addition and harmonic-temperature laws with all quoted numbers; the tilt-test failures; the bound, its rate and the numerical floor; the ten-row dictionary; the entropy and heat-capacity formulas with the substitution check; and the universal Schottky peak.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the boost that the temperature parametrises, and the projection read is the rapidity.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
