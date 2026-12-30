# __The N-Null Cone Read Twice: The Speed Limit and the Third Law__

----> <a href="../articles_physics_simplified/the-n-null-cone-read-twice-the-speed-limit-and-the-third-law_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The material sector has a cone and a limit. Its N-null cone is the set on which the interval vanishes, the speed of light is the rate at which that set is approached, and the rapidity is the coordinate in which the approach is uniform. The informational sector has a cone too — the boundary of the ball, the locus of pure states. The question this article answers is what, if anything, plays there the part that the speed of light plays in the material sector.

The answer has two halves, and they point in opposite directions. **Geometrically the two sectors have the same configuration space.** The material configuration space — the set of velocities — and the informational one — the set of states — are one and the same hyperbolic three-space. Both carry the Beltrami–Klein metric, both have their absolute at the same place, and in both the geodesic distance from the origin is $\operatorname{artanh}$ of the Euclidean radius. The rapidity of the material sector and the thermal parameter $\Theta=\beta\lvert\vec h_\Psi\rvert$ of the informational sector are **the same coordinate on the same manifold**, and the identity $r=\tanh\Theta$ and the identity $v=\tanh\theta_{\mathrm{rap}}$ are one statement read twice. **Physically nothing plays the part of the speed of light.** What is bounded in the informational sector is purity, not speed; the quantity that diverges at the bound is an entropy, not an energy; and the number that fixes the bound is the trace normalisation, not a constant of nature. There is no informational speed of light, and there cannot be one, because there is no experiment whose outcome could measure it.

The difference is not decorative. The two sectors pay for proximity to the cone in different currencies, and the exchange rate between the currencies is the mass. Concretely, at one and the same geodesic distance $\Theta$ from the origin, a material system has energy $E=m\cosh\Theta$ and an informational system has linear entropy $S_{\mathrm{lin}}=\tfrac12\operatorname{sech}^2\Theta$, so that

$$
E\sqrt{S_{\mathrm{lin}}}=\frac{m}{\sqrt 2},
$$

independent of $\Theta$. The material quantity diverges and the informational one vanishes, the two rates are reciprocal, and the mass is what makes the product constant.

The findings are stated in advance.

1. The two configuration spaces are isometric. The velocity ball $\lvert\vec v\rvert<1$ with the Beltrami–Klein metric and the Bloch ball $r<1$ with the same metric are not two spaces with similar metrics but one hyperbolic three-space, of curvature $-1$ in both charts. In the Original Planck Units the velocity is dimensionless and bounded by one, so the two balls have the same radius in the same units and the two metrics are the same tensor.
2. The geodesic distance is the rapidity in both. The Klein radial line element is $d\varrho=dq/(1-q^2)$, so the distance from the origin to radius $q$ is $\operatorname{artanh}q$. For a velocity $q=\lvert\vec v\rvert$, a dimensionless fraction of the unit speed; for a state $q=r$; in both cases the distance is the rapidity, $\theta_{\mathrm{rap}}$ in the first and $\Theta=\beta\lvert\vec h_\Psi\rvert$ in the second. The inverse temperature is therefore an arc length per unit gap, which is the geometric content of the corpus's statement that $\beta$ is a length.
3. The Gibbs path is a geodesic. A diameter of a Klein ball is a geodesic, and the thermal path is the diameter, so the thermal evolution is free motion in the hyperbolic metric and its parameter is arc length.
4. The two prices are reciprocal and the mass is the exchange rate. $E=m\cosh\Theta$ against $S_{\mathrm{lin}}=\tfrac12\operatorname{sech}^2\Theta$, giving $E\sqrt{S_{\mathrm{lin}}}=m/\sqrt2$ exactly, and the asymptotics $\varepsilon^{-1/2}$ against $\varepsilon^{+1}$ in the Euclidean distance $\varepsilon=1-q$ to the absolute.
5. The bound is reached by no finite sequence on either side, and for the same reason: the rapidity is additive and unbounded, so the bound lies at an infinite sum. The third law and the speed limit are one statement.
6. The *reason* for the bound differs, and this is the load-bearing asymmetry. On the material side the rapidity is a parameter of a symmetry, its conjugate is the Noether charge $m^2$, and the bound is fixed by a constant of nature. On the informational side the rapidity is a parameter of a modular flow whose generator is the state itself, there is no state-independent charge conjugate to it, and the bound is fixed by the trace. The material bound is dynamical and measurable; the informational bound is kinematical and is a bookkeeping identity.
7. The bound is not a signal speed. The sector has no dynamics that propagates, and the map between the sectors reverses the product, so no operation composed on one side transports to the other. The cone bounds the radial family and nothing else; the compact family of the sector is periodic, and a period is not a bound.
8. The bound is attained only where the framework ends. Neither sector reaches its absolute at finite parameter, and the only place the absolute is reached is a horizon, where the width is $\beta=2\pi/\kappa$ and the temperature is $\kappa/(2\pi)^2$. The horizon is not an element of the algebra, which is why the temperature comes out of the geometry and not out of the algebra.

The conventions are those of [The Sector Map and Its Exact Parts](the-sector-map-and-its-exact-parts.html) for the slices and the sign of the norm, [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) for the state and its two forms, [Velocity Space as Hyperbolic Geometry in Biquaternionic Form](velocity-space-as-hyperbolic-geometry-in-biquaternionic-form.html) for the material hyperboloid, the Klein model and the rapidity as geodesic distance, [The Lorentz Group on the Bloch Ball: Projective Action and Two Metrics](the-lorentz-group-on-the-bloch-ball.html) for the two metrics of the ball and the projective action. The finite-dimensional Gibbs state, modular Hamiltonian and KMS period are those of [Gibbs States and the Modular Hamiltonian in Biquaternionic Form](gibbs-states-and-the-modular-hamiltonian-in-biquaternionic-form.html) and the mathematics primary [Biquaternion Thermality: Gibbs States, KMS and Thermal Time](../articles_maths/biquaternion-gibbs-states-and-the-modular-hamiltonian.html); the identification of the two bounds and the thermal path are derived below. Throughout, the Original Planck Units are in force, $h=1$, velocities are dimensionless fractions of the unit speed, and every quantity is dimensionless.

## One Cone, Two Sectors

The norm and its sign. On the material sector the quaternionic norm of the displacement is the interval, and on the informational sector the same norm of a state is half its linear entropy ([States, Observables and the Born Weight](states-observables-and-the-born-weight.html)). The two readings carry opposite signs, and the sign is the map:

$$
N(\tilde Q)=\langle\tilde Q\rangle_\natural=\tilde Q\tilde Q^\natural,
\qquad
N(\tilde{Ϛ}_\Psi)=\tfrac14\left(1-r^{2}\right)=\tfrac12S_{\mathrm{lin}},
\qquad
N(J\tilde Q_\Phi)=-N(\tilde Q_\Phi).
$$

The zero set is therefore one set. Multiplication by the scalar imaginary negates the norm and carries the material slice onto the informational one, so an N-null element of one slice has a null image in the other, and the cone of the algebra is the cone of both sectors. This is the exact part of the sector map: the *locus* is shared, and what is not shared is everything attached to the locus — the values, the group, the interpretation.

The two absolutes. Each sector's configuration space is the interior of one quadric, and the quadric differs. On the material side the four-velocity runs over

$$
\langle\tilde V_\Phi\rangle_\natural=-1,
$$

whose interior is the timelike future and whose asymptotic cone is the N-null cone. On the informational side the state runs over the positive cone normalised to unit trace, and the boundary of that set is the set of pure states,

$$
r=1,
\qquad
N(\tilde{Ϛ}_\Psi)=0 .
$$

One absolute quadric is a hyperboloid in four dimensions and its cone is asymptotic to it; the other is the boundary sphere of a three-ball. The reason they are the same object is the projection: a hyperboloid and the interior of its asymptotic cone are the same manifold written in two coordinate systems, and the map between the systems is the one the ball is named after.

## Velocity Space Is the Klein Ball

The projection. Take the future sheet $\langle\tilde V_\Phi\rangle_\natural=-1$ and cut it with the hyperplane $V_{0}=1$. Each point of the sheet projects to one point of the ball $\lvert\vec v\rvert<1$ by $\vec v=\vec V/V_{0}$, and the inverse is

$$
V_{0}=\frac{1}{\sqrt{1-q^{2}}},\qquad \vec V=\frac{\vec v}{\sqrt{1-q^{2}}},\qquad q=\lvert\vec v\rvert .
$$

That is the Klein chart, and the induced metric is the Beltrami–Klein metric. Computed directly from $(d\vec V)^{2}-(dV_{0})^{2}$,

$$
ds^{2}=\frac{\lvert d\vec v\rvert^{2}}{1-q^{2}}+\frac{\left(\vec v\cdot d\vec v\right)^{2}}{\left(1-q^{2}\right)^{2}},
\qquad q=\lvert\vec v\rvert,
$$

which is the standard Beltrami–Klein form. The general chart carries one constant in the numerator and the same constant in the denominator of the metric, and one in the radius; here all three are one, which is why no constant appears. The curvature is $-1$.

The distance is the rapidity. Along a radius the metric reduces to $ds=dq/(1-q^{2})$, so

$$
\varrho=\int_0^{q}\frac{dq'}{1-q'^{2}}=\operatorname{artanh}q,
\qquad
q=\tanh\varrho .
$$

$q=\tanh\varrho$ is therefore both the velocity and the tangent of the geodesic distance, so the geodesic distance from the rest frame to a velocity $\vec v$ is $\operatorname{artanh}q$, which is the rapidity, exactly and not approximately. The quadrature reproduces $\operatorname{artanh}$ to the accuracy of the sum: at $q=0.5$ the Riemann sum gives $0.5493057$ against $\operatorname{artanh}0.5=0.5493061$, the residual being the quadrature's own error, and the agreement sharpens as the mesh is refined.

What follows is the whole physics of velocity space, and each item is a corollary of the line above.

- A boost is a translation. The congruence by a rotor of rapidity $\theta$ moves the velocity ball by a hyperbolic translation, and distances are preserved. The composition of two boosts is the composition of two translations, which in a curved space is not the composition of the corresponding vectors: the velocity addition formula is the hyperbolic law of cosines.
- The non-commutativity is curvature. Two translations do not commute, and the deficit is a rotation of the frame by the hyperbolic area of the triangle they span. That is the Wigner rotation, and it is not a peculiarity of spin: it is the curvature of this space integrated over a loop.
- The absolute is at infinite distance. $\varrho\to\infty$ as $q\to1$, so the cone is infinitely far from every velocity while the velocity is bounded by one. The rapidity is unbounded where the velocity is bounded, and that is the geometric statement that no finite number of boosts reaches the N-null cone.

The price. The energy of the four-momentum at rapidity $\theta$ is $E=m\cosh\theta$, and it is the Noether charge of the translation. It diverges as the absolute is approached, and in terms of the Euclidean distance $\varepsilon=1-q$ to the absolute it diverges as $\varepsilon^{-1/2}$, since $\cosh\theta=1/\sqrt{1-q^{2}}$ and $1-q^{2}=(1-q)(1+q)\simeq 2\varepsilon$.

## The State Ball Is the Same Space

The same metric. The state is $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert=r\le1$, and the ball is literally the velocity ball:

$$
ds^{2}=\frac{\lvert d\vec s\rvert^{2}}{1-r^{2}}+\frac{\left(\vec s\cdot d\vec s\right)^{2}}{\left(1-r^{2}\right)^{2}},
$$

of curvature $-1$. The metric is the one the projective action of the Lorentz group preserves ([The Lorentz Group on the Bloch Ball](the-lorentz-group-on-the-bloch-ball.html), where the preservation was checked to $1.7\times10^{-15}$ over a hundred draws), and it is not the Bures metric. The identification is therefore not an analogy of formulas: the two configuration spaces are the same Riemannian manifold, and the isometry carries the velocity at $q$ to the state at $r=q$.

The distance is the thermal parameter. By the same integral,

$$
\Theta=\int_0^{r}\frac{dr'}{1-r'^{2}}=\operatorname{artanh}r,
\qquad
r=\tanh\Theta .
$$

That is exactly the corpus's relation $r=\tanh\Theta$ with $\Theta=\beta\lvert\vec h_\Psi\rvert$, and it is exactly the relation $r=\tanh\frac{\beta\omega}{2}$ of the thermal pair, the two agreeing because the gap of $\tilde H_{\Psi,\mathrm{ham}}=\vec h_\Psi\cdot\vec\sigma$ is $\omega=2\lvert\vec h_\Psi\rvert$. The finite-dimensional thermal conventions — the Gibbs state $\tilde\rho_\beta=e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}/Z$, the gap $\omega=2\lvert\vec h_\Psi\rvert$, the modular Hamiltonian $K=-\log\tilde\rho_\beta$ and the KMS period — are those of the mathematics corpus ([Biquaternion Thermality: Gibbs States, KMS and Thermal Time](../articles_maths/biquaternion-gibbs-states-and-the-modular-hamiltonian.html), [Thermality: The KMS Condition and the Modular Flow](../articles_maths/thermality-the-kms-condition-and-the-modular-flow.html)); this article reads the thermal path geometrically and does not redefine the Gibbs state or the modular flow; the field-level study of that path is Material Physics's [The Gibbs Path Is Not a Group Orbit](the-gibbs-path-is-not-a-group-orbit.html). **The inverse temperature is an arc length per unit gap.** The corpus states that $\beta$ is a length; here that statement is computed rather than postulated, and the length is measured in the only metric the sector's own group preserves.

The thermal path is free motion. A diameter of a Klein ball is a geodesic, and the Gibbs path is the diameter from the centre to the boundary point along the axis of $\tilde H_{\Psi,\mathrm{ham}}$. The thermal evolution is therefore a geodesic of the hyperbolic metric, traversed at unit speed in the arc-length parameter $\Theta$, and the two ends of the path are the two ends of the geodesic: the centre, which is the maximally mixed state, and the absolute, which is the pure state.

The price. The linear entropy is

$$
S_{\mathrm{lin}}=1-\operatorname{tr}\tilde{Ϛ}_\Psi^{2}=\tfrac12\left(1-r^{2}\right)=\tfrac12\operatorname{sech}^{2}\Theta,
$$

and it vanishes at the absolute. In terms of the same Euclidean distance $\varepsilon=1-r$, it vanishes as $\varepsilon^{+1}$, since $\tfrac12(1-r^{2})=\tfrac12(1-r)(1+r)\simeq\varepsilon$. The von Neumann entropy behaves in the same way and more slowly: $S_{\mathrm{vN}}=\ln2-\tfrac{\Theta}{2}\tanh\Theta+\ln\cosh\Theta$ tends to zero as $\Theta\to\infty$, and to $\ln2$ at the centre.

## The Two Prices at One Distance

One table, one coordinate. The two sectors are read at the same geodesic distance $\Theta$ from the origin, so the comparison is a comparison of the two price functions at one argument and not of two unrelated quantities.

| $\Theta$ | $q=r=\tanh\Theta$ | $E/m=\cosh\Theta$ | $S_{\mathrm{lin}}=\tfrac12\operatorname{sech}^{2}\Theta$ | $\varepsilon=1-q$ | $E\sqrt{S_{\mathrm{lin}}}/m$ |
| --- | --- | --- | --- | --- | --- |
| $0$ | $0$ | $1$ | $0.5$ | $1$ | $0.7071068$ |
| $0.5$ | $0.462117$ | $1.127626$ | $0.393224$ | $0.537883$ | $0.7071068$ |
| $1$ | $0.761594$ | $1.543081$ | $0.209987$ | $0.238406$ | $0.7071068$ |
| $2$ | $0.964028$ | $3.762196$ | $0.035325$ | $0.035972$ | $0.7071068$ |
| $3$ | $0.995055$ | $10.067662$ | $0.004933$ | $0.004945$ | $0.7071068$ |
| $5$ | $0.999909$ | $74.209949$ | $0.0000908$ | $0.0000908$ | $0.7071068$ |

The last column is constant. The identity behind it is one line: $\gamma=E/m=\cosh\Theta$ and $S_{\mathrm{lin}}=\tfrac12\operatorname{sech}^{2}\Theta$, so

$$
S_{\mathrm{lin}}=\frac{1}{2\gamma^{2}},
\qquad
E\sqrt{S_{\mathrm{lin}}}=\frac{m}{\sqrt 2}.
$$

**The material price and the informational price are reciprocal, and the mass is the exchange rate.** The identity is an identity and not a law of nature; its content is that the two sectors' budgets are not independent. A particle of mass $m$ at rapidity $\Theta$ and a state at the same $\Theta$ are locked to one another: choose one and the other is fixed, and the number that fixes it is the mass. Nothing in either sector alone provides such a lock, because within a sector $\Theta$ is free.

What is being exchanged, and why the currencies differ. The material price is a Noether charge: energy is the conserved quantity conjugate to the translation, and its divergence at the absolute is what makes the bound dynamical, since an infinite energy is required and no finite process supplies it. The informational price is a state function: entropy is a property of the state and not the charge of any flow, and its vanishing at the absolute costs nothing, because nothing has to be paid to move an ensemble. A quantity that diverges and a quantity that vanishes are not the same kind of obstruction, even when they are read at the same point of the same manifold, and the difference of kind is exactly the difference between a charge and a state function.

The asymptotics, stated in the one coordinate both sectors share. In the Euclidean distance $\varepsilon$ to the absolute, the material price is $\varepsilon^{-1/2}$ and the informational price is $\varepsilon^{+1}$. The exponents differ by the identity $1-q^{2}=(1-q)(1+q)$, which sends a square root into a linear factor and a linear factor into a square. The same identity, read twice, is why an energy diverges where an entropy vanishes; there is no further mechanism.

## Same Bound, Different Reason

Reached by no finite sequence, on either side. The rapidity is additive: $n$ boosts of rapidity $\theta$ compose to rapidity $n\theta$, and $n$ projected boosts along the thermal axis translate $\Theta$ by $n\Theta$ at fixed gap. Since $q=\tanh(n\theta)$ and $r=\tanh(n\Theta)$ approach one only as $n\to\infty$, the bound is at an infinite sum in both sectors, and the distance to it falls as $2e^{-2n\theta}$. The third law and the speed limit are therefore one statement about the range of a rapidity, which is the identification made above, and the arithmetic is the same arithmetic in both cases. The thermal path is a projective boost orbit, but that projected action is not a channel; the affine thermal semigroup is not a group.

The reason for the bound is not the same, and this is where the comparison stops being a translation. On the material side the rapidity parametrises a one-parameter group of isometries of the configuration space, the boost, and the space is acted on transitively: every velocity is carried to every other by an element of the group, the orbit is the whole hyperboloid, and the stabiliser of a velocity is the rotation group. The bound is a property of the group's orbits together with a constant of nature, which has a measured value in the older units, an uncertainty, and a role in every other equation of physics. On the informational side the group that acts unitarily is $U(2)$, which preserves the trace and acts on the ball by rotations only; the rest of the Lorentz group acts **projectively**, that is, by transforming and then renormalising, and that action is not a symmetry of the slice. The modular flow of a fixed state $\tilde{Ϛ}_\Psi$ is inner, generated by $-\log\tilde{Ϛ}_\Psi$ (up to the scalar that fixes the trace), as in the mathematics thermality article; it is not the thermal path, which changes $\Theta$ via a non-affine projected boost or an affine semigroup, not a channel group.

Three consequences follow, and they are the content of the asymmetry.

- **No conserved charge is conjugate to $\Theta$.** A Noether charge requires a symmetry of the space, and changing $\Theta$ is not generated by a one-parameter channel group: the congruence acts projectively and non-affinely, while the affine thermal semigroup is not a group. There is therefore no informational momentum, and no conservation law that would make the approach to the absolute cost something. Entropy, which is what changes along the path, is not a charge.
- **The bound's number is a convention and not a measurement.** The material absolute sits at the limit speed, whose value is a constant of nature; the informational absolute sits at $r=1$, where $1$ is the trace. Normalising the trace to two would move the absolute to $r=2$ and change every $r$ in this article by a factor of two, while the physics — the entropy, the purity, the geodesic distance — would be untouched, because $\Theta=\operatorname{artanh}(r)$ with the normalisation reinstated is invariant. Hence there is no experiment whose outcome is a measurement of the informational bound, and the quantity that would play the part of the limit speed has no error bar.
- **The informational bound is kinematical.** Positivity of the state plus normalisation of the trace is an inequality about a set of states, fixed before any dynamics. The material bound is dynamical: it is enforced by the fact that accelerating a mass costs energy, which is a statement about forces. The same inequality, $\langle\tilde Q\rangle_\natural\le0$ on one side and $\ge0$ on the other, is therefore a dynamical constraint in one sector and a definitional one in the other.

## What the Bound Is Not

Not a signal speed. There is no propagation in the informational sector: a state is not a field on a manifold, the sector has no characteristic cone, and the algebra's wave operator has the material N-null cone as its characteristic cone and not this one. A bound on a signal speed requires a hyperbolic equation and a cone of characteristics, and neither is present. The two sectors share the locus and not the propagation. The modular flow and the KMS condition at fixed $\beta$ are those of the mathematics corpus ([Biquaternion Thermality: Gibbs States, KMS and Thermal Time](../articles_maths/biquaternion-gibbs-states-and-the-modular-hamiltonian.html), [The Modular Group and the KMS Condition](../articles_maths/the-modular-group-and-the-kms-condition.html)); shifting $\beta$ along the Gibbs path is not that flow.

Nor does any operation transport. The map between the sectors carries the group action and reverses the product, so a composition of operations on one side is not a composition on the other, and a "speed" defined by composing operations would not be preserved by the map. The comparison of the two bounds is a comparison of two constraints on two different spaces; it is not a transport of a dynamical statement.

Not a limit on the compact flow either. The sector carries three parameter directions and only one of them is bounded. The radial direction is the Gibbs family: its unnormalised operators and the affine thermal channel form a semigroup, the normalised path is a projective boost orbit whose projected action is not a channel, and its coordinate $\Theta$ is unbounded and runs to infinity at the absolute, while the state radius $r=\tanh\lvert\Theta\rvert$ is bounded by one. The compact direction is the flow $e^{-i\tau\tilde H_{\Psi,\mathrm{ham}}}$, whose period $\tau_{\mathrm{per}}=2\pi/\omega$ is fixed by the gap; a period is not a bound, and the parameter of a periodic flow is not bounded but identified. The third direction is the boost, which is not in the group that acts on the slice at all. The bound therefore constrains one direction of three, and a statement such as "the informational sector has a limit speed" would be false for the compact direction and vacuous for the boost.

The sharp form of the statement is this. The informational sector has a **maximal purity** and a **minimal period**, and only the first is a bound. The material sector has a maximal speed and no period, because its flow is non-compact.

## Where the Bound Is Attained

Nowhere inside the algebra, on either side. The material cone is approached only in the limit, and the informational absolute likewise: the pure states are N-null elements and no finite path reaches one from a mixed state. The interior of each configuration space is open, and both sectors' physical states are interior points.

The one place the absolute is reached is a horizon. There the rapidity of the boost that generates the horizon grows without bound along the orbit, the imaginary-time direction must close for the Euclidean chart to be regular, and regularity fixes the width,

$$
\beta=\frac{2\pi}{\kappa},
\qquad
T=\frac{1}{2\pi\beta}=\frac{\kappa}{4\pi^{2}},
$$

with $\kappa$ the surface gravity. This is the joint between the two halves of the present article and the reason the temperature of the corpus is what it is. The bound is attained not by a state of the algebra but by a geometric locus that the algebra does not contain: the horizon has a metric, an area and a surface gravity, and none of the three is an element of $\mathbb{B}$ ([Horizons Without a Global Structure](horizons-without-a-global-structure.html)). The temperature comes out of the geometry because the absolute can only be reached there.

That is also the answer to the question with which the article opened. In the material sector the limit is reached nowhere and the limit speed is a constant; in the informational sector the limit is reached nowhere and the limit purity is a normalisation. The place where either bound is *touched* is the same place, the horizon, and it is outside both sectors. The speed limit and the third law are one bound, one geometry, and one unreachable absolute; they are not one physics.

## What Is Established, What Is Interpretation, What Is Open

Established. The isometry of the two configuration spaces, from the projection and the induced metric, with no free constant between them. The Klein radial line element and the arc length $\operatorname{artanh}q$, with the quadrature agreeing to the first six digits at $q=0.5$ and improving under refinement. The identification $\Theta=\operatorname{artanh}r=\beta\lvert\vec h_\Psi\rvert$, which makes the inverse temperature an arc length per unit gap. The two price functions, the identity $S_{\mathrm{lin}}=1/(2\gamma^{2})$, the product $E\sqrt{S_{\mathrm{lin}}}=m/\sqrt2$, and the two asymptotics $\varepsilon^{-1/2}$ and $\varepsilon^{+1}$ in the shared Euclidean coordinate. The additivity of the rapidity and the consequent unreachability on both sides. The group-theoretic difference: transitive isometric action with a state-independent charge on the material side, projective and inner action with no such charge on the informational side.

Interpretation. That the two prices should be called one budget, and that the mass should be called the exchange rate. The identities are exact; the language of exchange is a reading. That the inverse temperature should be called an arc length: the computation establishes the numerical identity between $\Theta$ and the geodesic distance, and the reading of $\beta$ as a length follows once the gap is factored out. That the isometry of the two balls should be called "the same space twice": it is an isometry of metric spaces, not an identity of the physics, and the group that acts differs.

Open. The residue. On the material side a closed loop of boosts produces a Wigner rotation whose angle is the hyperbolic area of the loop ([Velocity Space as Hyperbolic Geometry](velocity-space-as-hyperbolic-geometry-in-biquaternionic-form.html)). On the informational side the same curvature produces a phase under parallel transport of a state around a loop, and the two residues differ by a factor associated with the double cover. Whether the two factors are the same factor read through the spinor representation is not settled here, and it is left as a computation. The horizon state. Whether a state of $\mathbb{B}_\Psi$ exists whose von Neumann entropy is the horizon's area is the central open question of the horizon articles, and this article adds nothing to it except the observation that the bound's attainment and that question are the same question.

## Summary

The material and informational configuration spaces are one hyperbolic three-space: the velocity ball $\lvert\vec v\rvert<1$ with the Beltrami–Klein metric of curvature $-1$, and the Bloch ball $r<1$ with the same metric and the same curvature. Both metrics are one tensor, and in both the geodesic distance from the origin is $\operatorname{artanh}$ of the Euclidean radius: $\theta_{\mathrm{rap}}=\operatorname{artanh}q$ and $\Theta=\operatorname{artanh}r=\beta\lvert\vec h_\Psi\rvert$. The inverse temperature is therefore an arc length per unit gap, and the Gibbs path is a diameter, hence a geodesic.

The two sectors pay for proximity to the absolute in reciprocal currencies: energy $E=m\cosh\Theta$ and linear entropy $S_{\mathrm{lin}}=\tfrac12\operatorname{sech}^{2}\Theta$, locked by $S_{\mathrm{lin}}=1/(2\gamma^{2})$ so that $E\sqrt{S_{\mathrm{lin}}}=m/\sqrt2$ exactly, and with the asymptotics $\varepsilon^{-1/2}$ and $\varepsilon^{+1}$ in the shared Euclidean distance. Neither bound is reached by a finite sequence, for the same arithmetic reason, which is the identity of the speed limit and the third law.

The reason for the bound differs, and the difference is the load-bearing asymmetry: the material rapidity is a symmetry parameter with the Noether charge $m^{2}$ and a bound fixed by a constant of nature, while the informational rapidity is a modular parameter whose generator is the state, with no conjugate charge and a bound fixed by the trace. The material bound is dynamical and measurable; the informational one is kinematical, definitional and unmeasurable. The sector has a maximal purity and a minimal period, and only the first is a bound. The absolute is attained nowhere in the algebra and only at a horizon, where the width is $2\pi/\kappa$ and the temperature $\kappa/(2\pi)^{2}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ | the state, of Bloch radius $r=\lvert\vec s_\Psi\rvert\le1$ |
| $\vec v$, $q=\lvert\vec v\rvert$ | the velocity, a dimensionless fraction of the unit speed, and its magnitude |
| $\theta_{\mathrm{rap}}=\operatorname{artanh}q$ | the rapidity of a boost |
| $\Theta=\beta\lvert\vec h_\Psi\rvert=\operatorname{artanh}r$ | the thermal rapidity; the Klein arc length of the Gibbs path |
| $\beta$ | the inverse temperature, an arc length per unit gap |
| $\vec h_\Psi$, $\omega=2\lvert\vec h_\Psi\rvert$ | the Hamiltonian vector and the gap |
| $r=\tanh\Theta$ | the Bloch radius; the Klein radius of the state |
| $S_{\mathrm{lin}}=1-\operatorname{tr}\tilde{Ϛ}_\Psi^{2}=\tfrac12(1-r^{2})$ | the linear entropy; $-2N(\tilde{Ϛ}_\Psi)$ |
| $\gamma=E/m=\cosh\Theta$ | the Lorentz factor at the shared rapidity |
| $\varepsilon=1-q=1-r$ | the Euclidean distance to the absolute |
| $-1$ | the curvature of both balls |
| $\beta=2\pi/\kappa$, $T=\kappa/(2\pi)^{2}$ | the width and the temperature at the horizon |

## Further Reading

In *Biquaternion Universe Informational Quantum Physics*. [The Lorentz Group on the Bloch Ball: Projective Action and Two Metrics](the-lorentz-group-on-the-bloch-ball.html) is the informational half: the projective action, the Klein metric against the Bures metric, and why purity is not a velocity. [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) supplies the state, the norm as half the linear entropy, and the cone as the boundary of the ball. [Gibbs States and the Modular Hamiltonian in Biquaternionic Form](gibbs-states-and-the-modular-hamiltonian-in-biquaternionic-form.html) gives the Gibbs state and the modular flow. [The Exceptional Point of a Boosted State](the-exceptional-point-of-a-boosted-state.html) is the boundary as a limit of the ball. The material half is Relativity's [Velocity Space as Hyperbolic Geometry in Biquaternionic Form](velocity-space-as-hyperbolic-geometry-in-biquaternionic-form.html): the hyperboloid, the Klein model, the hyperbolic law of cosines and the Wigner rotation as curvature.

The two comparisons already in the corpus. [Two Readings of One Transformation: A Comparison](two-readings-of-one-transformation-a-comparison.html) compares the two *actions* of one element — isometries against channels — where this article compares the two *spaces* on which they act and the two prices of approaching the absolute. [The Sector Map and Its Exact Parts](the-sector-map-and-its-exact-parts.html) is the map between the slices and the proof that the cone is one cone.

The joint with the horizons. [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html) for the cone as a locus with no normalisation of its own; [Horizons Without a Global Structure](horizons-without-a-global-structure.html) for the layers a horizon belongs to; [Black Hole Thermodynamics in Biquaternionic Form](black-hole-thermodynamics-in-biquaternionic-form.html) and [Hawking Radiation in Biquaternionic Form](hawking-radiation-in-biquaternionic-form.html) for the width, the temperature and the entropy.

External. The Klein model of hyperbolic space and its isometry group, for which the maths article *Hyperbolic Geometry* is the corpus's reference. The hyperbolic geometry of velocity space is in Varićak and Sommerfeld, and in the modern account of Ungar; the account followed here is Barrett's conference paper on Minkowski space-time and hyperbolic geometry. The curvature interpretation of the Wigner rotation is Wigner's own, and the modern statement of it as the holonomy of the boost connection is in the references of the velocity-space article. The Bloch ball and its two metrics are standard; the Klein metric on the ball, as the one preserved by the projective action, is the identification made in the informational-sector article cited above.

*The synthesis.* [The N-Null Cones, the Idempotents and the Squaring Map](../articles_maths/synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html) compares the two cones, the idempotents and the squaring map.
