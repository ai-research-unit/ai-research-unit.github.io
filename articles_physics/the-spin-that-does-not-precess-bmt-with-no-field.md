# __The Spin That Does Not Precess: BMT With No Field__

----> <a href="../articles_physics_simplified/the-spin-that-does-not-precess-bmt-with-no-field_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The slot this article belongs to is the force on a trajectory, and the trajectory's equation is
the guidance equation. With no field the trajectory is a straight line. What happens to the spin that the trajectory
carries? The Bargmann–Michel–Telegdi equation is the answer in the interacting case; here it has no right-hand side.

**The claim.** The BMT equation reduces to $dS/d\tau=0$ when the field strength vanishes. The corner's spin content
is one constant vector along a straight world line. Helicity is conserved exactly, and the precession the slot is
named for has nothing to act on.

**The answer.**

$$
\boxed{\;\frac{\mathrm dS^{\mu}}{\mathrm d\tau}
=\frac{e}{m}\left[\frac g2 F^{\mu\nu}S_\nu+\left(\frac g2-1\right)u^{\mu}
\left(S^{\nu\lambda}F_{\nu\lambda}\right)\right]=0
\quad\text{when}\ F=0.\;}
$$

**The four parts.** (1) The corner is $v\to0$; the coordinate is the carrier's speed along its trajectory, and
with no force the trajectory is straight at any speed. (2) The terms it exploits are the two structures of the BMT
equation, both proportional to $F^{\mu\nu}$; the term it deletes is the precession frequency
$(g/2)(eB/m)$. (3) The number it prints is $0$, exactly: the precession angle per unit proper time is zero. (4) What
it refuses is a measurement of $g-2$: the anomaly multiplies a frequency that is zero here.

**Standing.** The carrier is a Dirac field with mass $m_f$; the spin vector $S^{\mu}$ obeys $S\cdot u=0$ and has
three independent components. The magnetic moment is $(g/2)(e/m)$ with $g=2$ at tree level and with the muon's
anomaly $a=(g-2)/2=1.166\times10^{-3}$. The field strength is zero everywhere in the layer, so every term below is
evaluated at $F=0$.

## The Force on a Trajectory from the Guidance Equation

The trajectory equation is the first half of the slot, and with no field it is solved once and for all.

**The trajectory.** The Lorentz force is

$$
\frac{\mathrm dp^{\mu}}{\mathrm d\tau}=eF^{\mu\nu}u_\nu .
$$

At $F=0$ the right-hand side is zero, so $p^{\mu}$ is constant and $u^{\mu}=p^{\mu}/m$ is constant. The world line
is a straight line, $x^{\mu}(\tau)=x^{\mu}_{0}+u^{\mu}\tau$, and the proper time is the affine parameter. This is
[the force-free trajectory](../articles_physics/the-force-free-trajectory-the-guidance-equation-with-no-connection.html)
in its shortest form.

**The spin's transport.** The spin is transported along the same world line by the BMT equation. In the absence of a
field the equation is homogeneous and its solution is a constant:

$$
S^{\mu}(\tau)=S^{\mu}(0).
$$

The constancy is not an approximation. The equation has two structures, one multiplying $F^{\mu\nu}S_\nu$ and one
multiplying $u^{\mu}S^{\nu\lambda}F_{\nu\lambda}$, and both vanish identically when $F=0$.

**The constraint.** The spin is orthogonal to the four-velocity, $S\cdot u=0$. The constraint is preserved:

$$
\frac{\mathrm d}{\mathrm d\tau}(S\cdot u)=\frac{\mathrm dS}{\mathrm d\tau}\cdot u+S\cdot\frac{\mathrm du}{\mathrm d\tau}
=0+0=0,
$$

because both the spin and the velocity are constant. So the three independent components of $S$ are three constants,
and the fourth is fixed by the constraint.

**The angular momentum reading.** A constant spin vector along a straight line is the statement that the carrier's
rest frame does not rotate. The spin is not a gyroscope being carried around a bend; it is a label carried along a
straight line, and a label does not precess.

## The Solutions

The solutions of the free Dirac equation carry the spin, and the plane-wave basis makes the constancy explicit.

**The spinor solutions.** A positive-energy plane wave is $u_{p,s}e^{-ip\cdot x}$ with $p^{2}=m^{2}$. The spin label
$s$ is conserved: the free Hamiltonian commutes with the spin operator in the rest frame, and the little group of a
massive particle is the rotation group that leaves $p$ fixed. The label does not change as $x$ advances.

**Helicity.** Define $h=\mathbf S\cdot\mathbf p/|\mathbf p|$. Both factors are constant, so

$$
\frac{\mathrm dh}{\mathrm d\tau}=0 .
$$

The conservation is exact and does not need the massless limit. In the massless limit helicity becomes Lorentz
invariant; here it is conserved for a simpler reason, that nothing changes the momentum.

**The spin 4-vector's components.** In the rest frame $S^{\mu}=(0,\mathbf S)$ with $|\mathbf S|=\tfrac12$ for a
spin-$\tfrac12$ carrier. In a frame where the carrier moves, $S^{\mu}$ is the boost of that vector. The boost is
constant because the velocity is constant, so the lab-frame spin is constant as well.

**What the solutions do not show.** They do not show precession, nutation, depolarisation, or a spin echo. Each of
those is a response to a field, and the field is zero. The solutions show a label, conserved because nothing acts on
it.

## The Density and the Action from the Force

The BMT equation is not a row of the density; it is what the density's Dirac row implies for a trajectory. The
article has to say where it comes from, because a reader will ask.

**The origin.** The BMT equation follows from the Dirac equation in the semiclassical limit: one takes the
wave packet's centre, applies the Ehrenfest theorem to the position and the spin, and keeps the terms of order $\frac{1}{2\pi}$ in the spin's evolution. The result is an equation for the expectation value of the spin operator along the
trajectory, and its right-hand side is built from $F$.

**Why it vanishes here.** The derivation's right-hand side is the commutator of the spin with the interaction
Hamiltonian, and the interaction Hamiltonian is $e\bar\psi\gamma_\mu\psi A_\mu$, a vertex. With the vertex deleted,
the spin commutes with the free Hamiltonian, and a conserved operator's expectation value is constant. The BMT
equation is the display's statement of that commutator; here the commutator is zero.

**The coefficients.** The two structures carry $g/2$ and $g/2-1$. The first is the magnetic moment; the second is the
Thomas correction, which is the kinematic part. Both multiply $F$, so both vanish. That is why the value of $g$ is
irrelevant here: a coupling constant multiplying zero is zero for every $g$.

**The one place $g$ could enter.** A spin–orbit coupling in a bound state. The layer has no bound states with a
field, so the place does not exist. The free layer's only bound-state-like object is a wave packet, and a packet's
spin does not precess.

## The Applications

The applications are all counterfactuals, and the article states them because they are what the corner's zero
replaces.

**The magnetic moment.** In a field $B$ the precession frequency is

$$
\omega=\frac g2\frac{eB}{m}.
$$

For the electron at $B=1.16\times10^{-53}$ this is $2.38\times10^{-32}$. In the layer $B=0$, so $\omega=0$; the formula is
the number the corner deletes, and it is worth writing because it shows the deletion is a whole effect and not a
correction.

**The anomaly.** The muon's $g-2$ measurement precesses at

$$
\omega_a=a\frac{eB}{m},\qquad a=1.166\times10^{-3},
$$

which at $B=1.69\times10^{-53}$ is $4.05\times10^{-35}$. The measurement is a comparison of two frequencies, both of which
need a field. With no field there is no frequency to compare, and the anomaly is invisible.

**The spin–orbit coupling.** In an atom the spin–orbit term is the same BMT structure with the electric field of the
nucleus. It is the term that splits the $p_{1/2}$ and $p_{3/2}$ levels. The layer has no nucleus and no electric
field, so the splitting is zero and the levels are degenerate.

**The Thomas precession.** The $g/2-1$ structure is Thomas precession, and it needs an acceleration. The free
trajectory has none, so the structure is zero for a reason independent of $F$: it multiplies the acceleration, and
the acceleration is zero. [The Thomas article](../articles_physics/why-there-is-no-thomas-half-a-composite-corner-needs-an-acceleration.html)
is about the consequence for the corner count.

## The Field Equation

The BMT equation is a transport law, and a transport law with no curvature has one solution.

**The equation.** With $S^{\mu}$ the spin four-vector and $u^{\mu}$ the four-velocity,

$$
\frac{\mathrm dS^{\mu}}{\mathrm d\tau}
=\frac{e}{m}\left[\frac{g}{2}F^{\mu\nu}S_{\nu}
+\left(\frac{g}{2}-1\right)u^{\mu}\left(S_{\alpha}F^{\alpha\beta}u_{\beta}\right)\right],
$$

and every term on the right carries $F$. At $F=0$ the equation reads $\mathrm dS^{\mu}/\mathrm d\tau=0$, which is not
an approximation and not a leading order: it is the whole equation.

**The geometric reading.** A transport law of the form $\mathrm dS/\mathrm d\tau=\Omega\cdot S$ has a solution
$S(\tau)=\mathcal P\exp(\int\Omega)\,S(0)$, and the path-ordered exponential is the holonomy of the connection
$\Omega$ along the world line. In the layer the connection is flat — the frame is inertial and $F=0$ — so the
holonomy of every loop is the identity and the holonomy of every open path is the identity as well. This is the same
statement as [the eikonal article](../articles_physics/the-eikonal-phase-of-a-free-propagator-a-line-and-not-a-path-ordered-matrix.html)
makes about the phase: the path-ordering is vacuous because there is nothing to order.

**One connection, two representations.** The eikonal phase is the $\mathrm{U}(1)$ holonomy of a transport along
the world line, and the spin's rotation is the spin-one representation of the same transport. In the layer both are
trivial for one reason: the connection vanishes, so every representation of it is the identity. That is why this
article can cite the eikonal result without repeating its argument, and why the two statements are one statement in
different dimensions of representation.

**The frequency the corner would print.** Were $F$ present, the precession frequency would be an eigenvalue of
$\Omega$: at $g=2$ and $B=1.16\times10^{-53}$ it is $eB/m=2.38\times10^{-32}$, and with the anomaly it is $4.05\times10^{-35}$
at $1.69\times10^{-53}$. The corner prints zero, and the zero is not a small frequency: it is the absence of the operator
whose eigenvalue a frequency would be.

**The scale the layer cannot reach.** For a circular orbit of radius $r$ at speed $v$ the Thomas rate is
$\Omega_{\mathrm T}\approx\tfrac12 av$ with $a=v^{2}/r$; at $v=0.5$ and $r=2.47\times10^{34}$ this is
$\Omega_{\mathrm T}=\tfrac12(1.0\times10^{-35})(0.5)=2.5\times10^{-36}$. The
layer's value is zero, and the gap between $2.5\times10^{-36}$ and $0$ is the measure of what an accelerator supplies
and a free trajectory does not.

**What the equation refuses.** Precession as a phenomenon. A precessing spin needs a frame that rotates relative to
the spin, and in the layer every inertial frame sees a constant $S$. The precession the slot is named for has nothing
to act on, and the refusal is exact rather than approximate.

## Checks

1. The trajectory. $\mathrm dp^{\mu}/\mathrm d\tau=eF^{\mu\nu}u_\nu=0$, so $p^{\mu}$ and $u^{\mu}$ are constant and
   the world line is straight.
2. The spin. Both BMT structures carry $F$; at $F=0$, $\mathrm dS^{\mu}/\mathrm d\tau=0$.
3. The constraint. $S\cdot u=0$ at $\tau=0$ and $\mathrm d(S\cdot u)/\mathrm d\tau=0$, so it holds at every $\tau$.
4. The helicity. $h=\mathbf S\cdot\mathbf p/|\mathbf p|$ with both factors constant gives $\mathrm dh/\mathrm d\tau=0$.
5. The deleted frequency. $\omega=(g/2)(eB/m)=2.38\times10^{-32}$ at $B=1.16\times10^{-53}$; the corner's value is $0$.
6. The anomaly. $a=1.166\times10^{-3}$ and $\omega_a=a(eB/m)=4.05\times10^{-35}$ at $B=1.69\times10^{-53}$; the corner's
   value is $0$, so the measurement has no observable.

## Summary

The BMT equation has two structures, and both are proportional to the field strength. With no field the equation is
$dS/d\tau=0$, and the spin is a constant vector along a straight world line.

Helicity is conserved exactly, the spin–velocity constraint is preserved, and the spectrum is degenerate in the spin
label. The precession frequency, the anomaly's frequency and the Thomas frequency are all zero, not small.

The slot is named for a force on a trajectory and for the spin's response to it. The layer has the trajectory and
not the force, so the response is the identity: the spin that does not precess.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S^{\mu}$ | the spin four-vector |
| $u^{\mu}$ | the four-velocity |
| $F^{\mu\nu}$ | the field strength, zero in the layer |
| $g$ | the gyromagnetic ratio, $2$ at tree level |
| $a$ | $(g-2)/2=1.166\times10^{-3}$ for the muon |
| $\omega$ | the precession frequency |
| $\tau$ | the proper time along the world line |
| $\Omega_{\mathrm T}$ | the Thomas rate, $\tfrac12 av$ |
| $\mathcal P\exp$ | the path-ordered exponential, the identity here |

## Further Reading

- [The Classical Spinning Particle: The Bargmann–Michel–Telegdi Equation in Biquaternionic Form](../articles_internal/archives/Standard Model Approximations/the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form.html). The equation in full.
- [The Force-Free Trajectory: The Guidance Equation With No Connection](../articles_physics/the-force-free-trajectory-the-guidance-equation-with-no-connection.html). The straight line the spin is carried along.
- [Thomas Precession as a Biquaternion Rotor Effect](../articles_internal/archives/Standard Model Approximations/thomas-precession-as-a-biquaternion-rotor-effect.html). The $g/2-1$ structure and its kinematic origin.
- [Why There Is No Thomas Half: A Composite Corner Needs an Acceleration](../articles_physics/why-there-is-no-thomas-half-a-composite-corner-needs-an-acceleration.html). What the missing acceleration costs the corner count.
- [Helicity in Biquaternionic Form](../articles_physics/helicity-in-biquaternionic-form.html). The conserved quantity the free solutions carry.
- [The Force-Free Trajectory: The Guidance Equation With No Connection](../articles_physics/the-force-free-trajectory-the-guidance-equation-with-no-connection.html). The straight line the constant spin is carried along.
