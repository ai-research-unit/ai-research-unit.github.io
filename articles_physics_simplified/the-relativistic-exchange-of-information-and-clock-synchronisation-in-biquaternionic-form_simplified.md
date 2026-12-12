# __The Relativistic Exchange of Information and Clock Synchronisation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-relativistic-exchange-of-information-and-clock-synchronisation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The exchange of information and the synchronisation of clocks are built from the same two objects — the null displacements of the material sector, which are the zero divisors of $\mathbb{B}$ (the biquaternion algebra), and the biquaternion norm integrated along a worldline — so that a signal is a null displacement, a clock is an integral of the norm, and Einstein synchronisation is the round trip of a light signal, whose one-way split is a convention while its two-way value is measured.

## The Load-Bearing Ideas

### 1. Signals are null displacements

With an emitter at $\tilde{Q}_A=i r'_{t,A}e_t+x_A\vec e_x+y_A\vec e_y+z_A\vec e_z$ and a receiver at $\tilde{Q}_B$ similarly, the displacement is

$$
\tilde{Q}_{BA}=\tilde{Q}_B-\tilde{Q}_A=ic\,\delta r'_t\,e_t+\delta(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z),
$$

with norm $\langle\tilde{Q}_{BA}\rangle_{\natural}=-1(\delta r'_t)^{2}+\lvert\delta(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)\rvert^{2}$; a light signal covers the separation at the light speed, so

$$
\lvert\delta(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)\rvert=\delta r'_t,\qquad \langle\tilde{Q}_{BA}\rangle_{\natural}=0 .
$$

An exchange of information between two events along a light signal is possible exactly when their displacement is null, and because a null displacement is a zero divisor, the channel through which signals pass *is* the algebra's degenerate locus: the cone forbids the spacelike separations and carries the null ones. Writing the propagation direction as the real unit vector $\vec u_{\mathrm s}$,

$$
\delta(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)=\pm\delta r'_t\,\vec u_{\mathrm s},
$$

the sign selecting the direction and being the time orientation: with $\delta r'_t>0$ the displacement is future-directed, and the two solutions are the two sheets of the local cone.

The two directions are packaged into the retarded and advanced coordinates

$$
r'_{\mathrm{ret},t}=r'_t-\vec u_{\mathrm s}\cdot(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z),\qquad r'_{\mathrm{adv},t}=r'_t+\vec u_{\mathrm s}\cdot(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z),
$$

of which $r'_{\mathrm{ret},t}$ is constant along an outgoing ray and $r'_{\mathrm{adv},t}$ along an incoming one; along a displacement collinear with $\vec u_{\mathrm s}$ the norm factorises, $\langle\tilde{Q}_{BA}\rangle_{\natural}=-1\delta r'_{\mathrm{ret},t}\,\delta r'_{t,\mathrm{adv}}$, so a signal satisfies $\delta r'_{\mathrm{ret},t}=0$ or $\delta r'_{t,\mathrm{adv}}=0$. A null plane wave of four-wavevector $\tilde P_\Phi=i\omega\,e_t+2\pi\vec\nu_\Phi$ propagating along $\vec u_\Phi$ has phase $\Xi=\mathrm{Sc}(\tilde P_\Phi\tilde Q^{\natural})=-\omega r'_{\mathrm{ret},t}$ — the retarded coordinate multiplied by the frequency — so an exchange is labelled by a single null coordinate, and that coordinate is what the signal carries from emitter to receiver.

A relay adds the displacements: $\tilde{Q}_{BA}+\tilde{Q}_{CB}$ is future-directed nonspacelike, and strictly timelike unless the two legs are collinear and in the same direction, so a bent light path through $B$ no longer covers its ends at the light speed. Superposition is linear, $\tilde P_\Phi\mapsto\tilde U\tilde P_\Phi\tilde U^{*}$, so a superposition of two wavevectors transforms componentwise and each component carries its own Doppler factor.

### 2. Clocks read proper time

If the worldline is $\tilde R_\Phi$, the proper time is defined by

$$
d\tau=\sqrt{-\langle d\tilde R_\Phi\rangle_{\natural}}=\sqrt{d{r'_t}^{2}-(dr_x^{2}+dr_y^{2}+dr_z^{2})},
$$

the positive root taken because $d\tilde R_\Phi$ is timelike along a physical worldline, so $\langle d\tilde R_\Phi\rangle_{\natural}<0$; factoring the coordinate time,

$$
d\tau=\sqrt{1-\vec v^{2}}\,dr'_t=\frac{dr'_t}{\gamma}=\operatorname{sech}\theta_{\mathrm{rap}}\,dr'_t,\qquad \vec v=\frac{d(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)}{dr'_t}=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},\qquad \gamma=\Bigl(1-\vec v^{2}\Bigr)^{-1/2}=\cosh\theta_{\mathrm{rap}},
$$

which is the standard time-dilation relation, the clock's reading between two events being $\delta\tau=\int_{A}^{B}\sqrt{-\langle d\tilde R_\Phi\rangle_{\natural}}=\int_{r'_{t,A}}^{r'_{t,B}}\sqrt{1-\vec v(r'_t)^{2}}\,dr'_t$.

The biquaternion form has one structural advantage: the integrand is the norm of the displacement, so the invariance of $\delta\tau$ under a change of frame is the invariance of $\langle\cdot\rangle_{\natural}$ under the rotor conjugation — no separate transformation law for the clock is needed. Differentiating with respect to proper time gives the four-velocity

$$
\tilde{V}_\Phi=\frac{d\tilde R_\Phi}{d\tau}=\gamma\bigl(i\,e_t+\vec v\bigr),\qquad \langle\tilde{V}_\Phi\rangle_{\natural}=\gamma^{2}\bigl(-1+\vec v^{2}\bigr)=-1 :
$$

every clock, whatever its motion, carries a four-velocity of the same norm, which is the algebraic statement that proper time is the parameter with respect to which the four-velocity is a unit vector; a clock at rest has $\tilde{V}_\Phi=i\,e_t$.

### 3. Einstein synchronisation is the round trip, and the one-way split is conventional

A signal leaves a clock at $A$ at $r'_{t,1}$, is reflected at $B$ at $r'_{t,2}$, and returns at $r'_{t,3}$; both legs are null, both have the same spatial separation $L$, so $(r'_{t,2}-r'_{t,1})^{2}=L^{2}$ and $(r'_{t,3}-r'_{t,2})^{2}=L^{2}$, and taking positive roots gives

$$
r'_{t,2}=\frac{r'_{t,1}+r'_{t,3}}{2},\qquad L=\frac{r'_{t,3}-r'_{t,1}}{2} :
$$

the reflection event is assigned the *mid-time*, and this assignment is the *Einstein synchronisation* of the clock at $B$ with that at $A$ — a definition of simultaneity at a distance built entirely from the null displacements the algebra selects.

The Reichenbach parametrisation makes the freedom explicit: $r'_{t,2}=r'_{t,1}+\varepsilon(r'_{t,3}-r'_{t,1})$ with $\varepsilon\in(0,1)$, the Einstein choice being $\varepsilon=\tfrac12$. Every $\varepsilon$ reproduces the same round-trip time and hence the same measurable two-way speed; only the split between the outgoing and incoming one-way speeds changes, with $c_+=1/(2\varepsilon)$ and $c_-=1/(2(1-\varepsilon))$ for $\varepsilon\neq\tfrac12$ ($c_+=c_-$ at $\varepsilon=\tfrac12$), whose harmonic combination is $1$ because

$$
\frac{L}{c_+}+\frac{L}{c_-}=2L\varepsilon+2L(1-\varepsilon)=2L,
$$

independent of $\varepsilon$. So the one-way speed of light is conventional and fixed by the synchronisation convention, while the two-way speed is not conventional and equals $1$: an exchange of signals determines only the round-trip data, and a convention converts those data into a statement about distant simultaneity.

### 4. The k-factor is the exchange ratio

For two observers receding at relative speed $v_b$, with emission interval $\delta\tau_A$ and reception interval $\delta\tau_B$, Bondi's *k-factor* is $k=\delta\tau_B/\delta\tau_A$ — the complete description of the exchange, since from $k$ and the direction both the relative speed and the relative clock rate are recovered. The receding observer receives $\omega_{\mathrm{rec}}=\gamma\omega_0(1-\tanh\theta_{\mathrm{rap}})$ with $\tanh\theta_{\mathrm{rap}}=v_b$, so

$$
k=\frac{1}{\gamma(1-\tanh\theta_{\mathrm{rap}})}=e^{\theta_{\mathrm{rap}}},
$$

using $\gamma(1-\tanh\theta_{\mathrm{rap}})=e^{-\theta_{\mathrm{rap}}}$; an approaching observer receives at the reciprocal $k^{-1}=e^{-\theta_{\mathrm{rap}}}$, and the two are the two signs of the exchange, their product unity. The velocity follows from $k$ alone, $\tanh\theta_{\mathrm{rap}}=(k^{2}-1)/(k^{2}+1)$, so a train of pulses measures the relative velocity with no rigid rods and no transported clocks; a round trip gives $k^{2}$, which is what the radar method measures, the square root needing the synchronisation convention.

Factors multiply under composition: for collinear legs, $2\pi\nu_{AC}=2\pi\nu_{AB}k_{BC}=k_1k_2$, because each leg multiplies the interval by its own factor. This is equivalent to the velocity-addition law — $\tanh\theta_{\mathrm{rap}}=(\tanh\theta_{\mathrm{rap},1}+\tanh\theta_{\mathrm{rap},2})/(1+\tanh\theta_{\mathrm{rap},1}\tanh\theta_{\mathrm{rap},2})$ — and as a check $k(0.5)k(0.6)=3.4641016\ldots=k(0.8461538\ldots)$, with $0.8461538\ldots=(0.5+0.6)/(1+0.5\cdot0.6)$. In rapidities the multiplication is addition, since $k=\exp(\theta_{\mathrm{rap}})$: the exchange of signals composes the same abelian group as the boosts, and no $\lvert\tanh\theta_{\mathrm{rap},i}\rvert<1$ reaches a composed speed of $1$. The k-factor is a Lorentz scalar in a limited sense — a ratio of two proper-time intervals, hence independent of any coordinate system, though dependent on the pair of observers — so it is the invariant content of the exchange, the datum the two observers can agree on without synchronising their clocks.

### 5. Simultaneity is frame-dependent

Let frame $S_2$ move with $\vec v_b=v_b\vec u_x$ relative to $S$, each synchronising by the Einstein rule, the boost biquaternion being $\tilde U=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_x$ with $\tanh\theta_{\mathrm{rap}}=v_b$. For a displacement $i a\,e_t+\vec A$ with $a=\delta r'_t$, the scalar component transforms as

$$
a=\gamma\bigl(a_2+\tanh\theta_{\mathrm{rap}} A_{2,\parallel}\bigr),\qquad A_{2,\parallel}=\vec u_x\cdot\vec A_2,
$$

the inverse of $a_2=\gamma(a-\tanh\theta_{\mathrm{rap}} A_\parallel)$, $A_{2,\parallel}=\gamma(A_\parallel-\tanh\theta_{\mathrm{rap}} a)$. For two events simultaneous in $S_2$ and separated along the boost by $\delta x_2$, one has $a_2=0$ and $A_{2,\parallel}=\delta x_2$, so

$$
\delta r'_t=\gamma\tanh\theta_{\mathrm{rap}}\,\delta x_2=\sinh\theta_{\mathrm{rap}}\,\delta x_2 :
$$

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

the events are not simultaneous in $S$, their time separation being proportional to their spatial separation in $S_2$. A direct rotor computation reproduces this for $\tanh\theta_{\mathrm{rap}}=0.3,0.6,-0.8$ and both signs of $\delta x_2$; two clocks $2.4683\times10^{34}$ apart in a frame moving at $\tanh\theta_{\mathrm{rap}}=0.6$ are desynchronised, as seen from the rest frame, by $\gamma v_b\,L\approx1.8500\times10^{34}$.

This is the quantitative *relativity of simultaneity*: the set of events $S_2$ calls simultaneous — a surface of constant $r'_{t,2}$ — is tilted with respect to the surfaces of constant $r'_t$ by an amount proportional to the separation along the motion, so a grid of clocks synchronised by the radar method in $S_2$ is not a grid of synchronised clocks as judged by $S$, the difference being first order in $v_b$ and linear in the separation. The invariant statement that survives is that the round-trip time between two clocks is the same in every frame, and so is the proper time along a given worldline; the relativity of simultaneity is the price of converting these invariants into a global time coordinate, and the conversion is a convention.

### 6. Transport, the twin effect, and the failure of transitivity

Synchronising by *transporting* a clock costs the proper time of its own worldline:

$$
\delta\tau=\int_{A}^{B}\sqrt{1-\vec v(r'_t)^{2}}\,dr'_t\leq\int_{A}^{B}dr'_t=r'_{t,B}-r'_{t,A},
$$

the integrand being at most unity, with equality only for a clock at rest in the frame. A clock carried from $A$ to $B$ and back reads less than one that stayed, the deficit being

$$
r'_{t,B}-r'_{t,A}-\delta\tau=\int\Bigl(1-\sqrt{1-\vec v^{2}}\Bigr)dr'_t\approx\int\frac{\vec v^{2}}{2}\,dr'_t
$$

for a slow journey. For $v(r'_t)=0.8\sin(2\pi\,r'_t/T)$ over $T=10$, which carries the clock away and back, a direct quadrature gives $\delta\tau\approx8.125496$ against the staying clock's $T=10$: the travelled clock reads about $1.87$ units less, and since the clocks meet again the deficit needs no synchronisation convention. This is the *twin effect*, a statement about worldlines and not about frames: the two clocks are not symmetric, since only one has a worldline that is not a single inertial straight line, and the inertial worldline between two timelike-separated events *maximizes* the proper time. Transport gives a synchronisation depending on the clock's history, so it is not by itself a definition of distant simultaneity; in the limit of arbitrarily slow transport the accumulated dilation vanishes, an amount of order $vL$ over a distance $L$ at speed $v$, and the two conventions coincide — the standard *slow clock transport* result. The radar convention is preferred not because transport is wrong, but because the radar rule is defined directly in terms of the null exchanges the algebra supplies, while transport introduces an additional dynamical assumption about the clock's response to acceleration.

In an inertial frame the radar method is transitive; on a rotating platform it fails, and the failure is the *Sagnac effect*. For light around a circular loop of radius $R$ on a platform rotating at angular velocity $\Omega$, the platform moves while the beams propagate, so to first order in $\Omega R$

$$
r'_{t,+}=\frac{2\pi\,R}{1-\Omega R},\qquad r'_{t,-}=\frac{2\pi\,R}{1+\Omega R},
$$

and

$$
\delta r'_t=r'_{t,+}-r'_{t,-}=4\pi\,R^{2}\Omega\Bigl(1+O\Bigl(\Omega^{2}R^{2}\Bigr)\Bigr)=4\vec\Omega\cdot\vec A,
$$

with $\vec A=\pi\,R^{2}\vec u_{\mathrm s}$ the vector area of the loop. For $R=2.4683\times10^{34}$ and $\Omega=1.3514\times10^{-43}$ direct evaluation gives $\delta r'_t\approx1.0345\times10^{27}$, an optical phase $2\pi\,\delta r'_t/\lambda\approx0.416$ at $\lambda=1.5619\times10^{28}$, the first-order formula reproducing the exact round-trip difference to better than one part in $10^{7}$, the residual being floating-point cancellation. Synchronising each neighbouring pair of clocks around the loop in one direction, the closure disagrees with the initial clock by $\delta r'_t$, and the opposite direction gives the opposite disagreement: no assignment is Einstein-synchronised around both directions at once, so Einstein synchronisation on a rotating platform is not transitive, and the failure is physical rather than merely conventional because the two directions are distinguishable by the interference of the beams.

The moral: an exchange of information requires only the null displacements, which are local, directed, and always available inside the cone; a global common time requires in addition that the exchange be integrated into a single-valued coordinate, and that integration succeeds globally only when the round-trip data are reciprocal — inertially they are, on a rotating platform they are not.

## What the Article Does Not Claim

- The exchange treated here is the classical exchange of signals, not the operator-theoretic content of the Hermitian sector $\mathbb{B}_\Psi$; the information in question is carried by null displacements of $\mathbb{B}_\Phi$ (the material sector).
- The one-way speed of light is not measured: only the two-way speed is, and the one-way split is fixed by convention.
- The relativity of simultaneity is not an imperfection of the radar method: it is the statement that the method is frame-relative.
- Transport synchronisation is not wrong, only history-dependent; it agrees with the Einstein convention in the slow-transport limit.
- The Sagnac failure is not a failure of the exchange: every individual exchange remains well defined.

## Five-Sentence Summary

1. A signal between two events exists exactly when their displacement is null, which makes the algebra's zero-divisor cone both the barrier and the channel, with the retarded coordinate labelling the exchange and the wave phase proportional to it.
2. A clock reads the integral of $\sqrt{-\langle d\tilde R_\Phi\rangle_{\natural}}$, so its four-velocity has fixed norm $-1$ and the invariance of elapsed proper time is the invariance of the biquaternion norm.
3. Einstein synchronisation assigns the reflection event the mid-time and fixes the one-way speed of light by convention, while the round trip alone is measured and equals $2L$.
4. The k-factor $k=e^{\theta_{\mathrm{rap}}}$ is the invariant exchange ratio, recovering $\tanh\theta_{\mathrm{rap}}=(k^{2}-1)/(k^{2}+1)$ and multiplying under composition as rapidities add, reproducing the velocity-addition law.
5. Simultaneity is frame-dependent through $\delta r'_t=\gamma v_b\,\delta x_2$, a transported clock reads less than a staying one by the twin effect, and on a rotating platform the Sagnac difference $4\vec\Omega\cdot\vec A$ makes synchronisation non-transitive.

## One-Sentence Version

Because signals are exactly the null displacements and clocks are integrals of the biquaternion norm, the exchange of information fixes the round-trip data — the k-factor and the proper time — while every global time coordinate, including the one-way speed of light, is a convention laid on top of them.

## What This Simplification Omits

- The list of companion articles and conventions, the full retarded/advanced verification algebra, the detailed superposition numerical check, the Reichenbach derivation in full, and the Summary of Notation and Further Reading.

Kept: the displacement and its norm with both component expressions; the null condition in modulus and vector forms with the sign and time orientation; both retarded and advanced coordinates with their constancy and the factorised norm; the wave phase $\Xi=-\omega r'_{\mathrm{ret},t}$; the relay transitivity and collinearity caveat; the componentwise superposition; the proper-time definition in both forms with the positive-root justification; the time-dilation relation with $\gamma$ and $\vec v$; the frame-invariance argument; the four-velocity with its fixed norm $-1$ and the rest case; the radar null conditions with $r'_{t,2}$, $L$ and the mid-time; the Reichenbach $\varepsilon$ with $c_+$, $c_-$ and the harmonic identity; the convention/measurement split; the k-factor with the Doppler relation, both directions, $\tanh\theta_{\mathrm{rap}}=(k^{2}-1)/(k^{2}+1)$, the round-trip $k^{2}$; the product law with $3.4641016\ldots$ and $0.8461538\ldots$; the rapidity reading and the speed bound; the limited-scalar statement; the boost biquaternion and the scalar transformation; $\delta r'_t=\gamma v_b\delta x_2$ with the $\tanh\theta_{\mathrm{rap}}$ checks and $1.8500\times10^{34}$; the tilt reading and the surviving invariants; the proper-time inequality with equality, the deficit integral and its slow-journey form; the $8.125496$ and $1.87$ twin numbers; the maximum-proper-time statement; the slow-transport $vL$ and the preference for radar; the Sagnac times, $4\pi\,R^{2}\Omega$, $4\vec\Omega\cdot\vec A$, $1.0345\times10^{27}$, $0.416$, $1.5619\times10^{28}$ and the one-part-in-$10^{7}$ agreement; the non-transitivity conclusion; the closing moral; and all five disclaimers.
