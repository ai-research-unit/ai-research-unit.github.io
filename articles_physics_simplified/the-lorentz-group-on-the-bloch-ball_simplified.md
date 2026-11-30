# __The Lorentz Group on the Bloch Ball: Projective Action and Two Metrics (simplified)__

----> <a href="../articles_physics/the-lorentz-group-on-the-bloch-ball.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One group acts on both sectors of the algebra because the norm $N(\tilde Q)=\tilde Q\tilde Q^{\natural}$ (the biquaternion norm — unchanged by any congruence) changes sign under multiplication by $i$ and a form shares its automorphisms with its negative — so the congruence is a Lorentz transformation on states exactly as on four-momenta, but it moves the normalisation $2\,\mathrm{Sc}$ (twice the scalar part) and therefore acts on the Bloch ball only projectively, preserving the Klein metric and not the Bures metric.

## The Load-Bearing Ideas

### 1. One form, two signs, one group

On the Hermitian sector an element is $\tilde Q=h_te_t+i\vec h$ (real weight plus imaginary vector) with

$$
N(\tilde Q)=h_t^{2}-\lvert\vec h\rvert^{2}\quad\text{signature }(1,3);
$$

on the anti-Hermitian material sector an element is $\tilde P_\Phi=(iE/c)e_t+\vec p$ with $N(\tilde P_\Phi)=-E^{2}/c^{2}+\lvert\vec p\rvert^{2}$, signature $(3,1)$. Multiplication by $i$ is a real-linear bijection carrying one plane to the other, and $N(i\tilde Q)=i^{2}\tilde Q\tilde Q^{\natural}=-N(\tilde Q)$ (verified on a hundred random Hermitian elements, worst deviation $0$) because the natural conjugation commutes with multiplication by $i$. A form and its negative have the same automorphisms, so $O(1,3)$ and $O(3,1)$ are literally one group — that one line is the entire reason the word Lorentz appears on both sides, and everything else is about the spaces.

### 2. The state is a four-vector, exactly

The map $\mathsf X:\tilde Q=h_te_t+i\vec h\mapsto(h_t,\vec h)\in\mathbb{R}^{1,3}$ is a real-linear bijection satisfying $N(\tilde Q)=t^{2}-\lvert\vec x\rvert^{2}$ at $\mathsf X(\tilde Q)=(t,\vec x)$: a linear isometry of $(\mathbb{B}_\Psi,N)$ onto Minkowski space, verified on a hundred random elements to $8.9\times10^{-16}$. A state is $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert<1$, so

$$
\mathsf X(\tilde{Ϛ}_\Psi)=\tfrac12\bigl(1,\vec s_\Psi\bigr),\qquad N(\tilde{Ϛ}_\Psi)=\tfrac14\bigl(1-\lvert\vec s_\Psi\rvert^{2}\bigr),
$$

verified on a hundred states to $2.8\times10^{-17}$: the impurity is a quarter of the squared Minkowski length of the state's four-vector. The state space is a *section*: $N>0$ cuts the cone's interior, $h_t>0$ selects its future half, $h_t=\frac12$ cuts that half by a hyperplane, and the result is the open ball $\lvert\vec s_\Psi\rvert<1$ whose centre is the maximally mixed state and whose boundary — not part of the ball, never reached — is the null cone where $N=0$ (the pure states). Two states differ by their direction and by nothing else; a four-momentum is a different object, with imaginary temporal component and fixed negative norm $-m^{2}c^{2}$.

### 3. The congruence is a Lorentz transformation and does not preserve the slice

For $\tilde U=\cosh(\theta_{\mathrm{rpd}}/2)e_t+i\sinh(\theta_{\mathrm{rpd}}/2)\vec u$ (rapidity $\theta_{\mathrm{rpd}}$, real unit axis $\vec u$) and $\tilde Q=h_te_t+i\vec h$, splitting $\vec h$ into $h_\parallel=\vec h\cdot\vec u$ and $\vec h_\perp$:

$$
\mathrm{Cg}_{\tilde U}(\tilde Q)=\bigl(h_t\cosh\theta_{\mathrm{rpd}}+h_\parallel\sinh\theta_{\mathrm{rpd}}\bigr)e_t+i\bigl(h_\parallel\cosh\theta_{\mathrm{rpd}}+h_t\sinh\theta_{\mathrm{rpd}}\bigr)\vec u+i\vec h_\perp ,
$$

which is the Lorentz transformation of $(h_t,\vec h)$ along $\vec u$ — a computation, not an analogy — verified on a hundred random boosts and states to $1.8\times10^{-15}$. On a state the doubled scalar part of the image is

$$
2\,\mathrm{Sc}\,\mathrm{Cg}_{\tilde U}(\tilde{Ϛ}_\Psi)=\cosh\theta_{\mathrm{rpd}}+s_\parallel\sinh\theta_{\mathrm{rpd}},
$$

equal to one only at $\theta_{\mathrm{rpd}}=0$: the image is not a normalised state, and the representative must be chosen again — that is what "projective" means here, and it is the definition of the Klein model, whose points are rays of the cone. The radius is therefore a coordinate the group discards and not one it preserves; after projection it moves by velocity addition, $r'=(r+\tanh\theta_{\mathrm{rpd}})/(1+r\tanh\theta_{\mathrm{rpd}})$. The invariance sits in $N$, and everything beside it runs:

| $\theta_{\mathrm{rpd}}$ | $2\,\mathrm{Sc}$ of image | $N$ of image | radius after projection | $N$ of projected state | its entropy |
|---|---|---|---|---|---|
| $0$ | $1.000000$ | $0.250000$ | $0.000000$ | $0.250000$ | $0.693147$ |
| $0.5$ | $1.127626$ | $0.250000$ | $0.462117$ | $0.196612$ | $0.582203$ |
| $1.0$ | $1.543081$ | $0.250000$ | $0.761594$ | $0.104994$ | $0.365334$ |
| $1.5$ | $2.352410$ | $0.250000$ | $0.905148$ | $0.045177$ | $0.190865$ |
| $2.5$ | $6.132289$ | $0.250000$ | $0.986614$ | $0.006648$ | $0.040180$ |
| $4.0$ | $27.308233$ | $0.250000$ | $0.999329$ | $0.000335$ | $0.003018$ |

It is not that the norm runs in the informational sector and stays fixed in the material one: the norm never runs, and the coordinates beside it do. Nothing here says entropy is subjective — the entropy of a state on its own slice is a fact about that state, and every observer agrees once the slice is agreed; what the congruence shows is that the slice is an extra structure carried by the normalisation, so two observers who boost differently describe two different states, correctly. For the velocity state $\vec s_\Psi=-\vec v/c$ the projected image is exactly the Lorentz-transformed velocity, to $3.3\times10^{-16}$ over a hundred draws; at $\vec v=0.5c$ and a frame boost of $0.6c$ the image has norm $0.1875=\frac14(1-0.25)$ — the original's norm — and after dividing by its own $2\,\mathrm{Sc}$ it is the state of radius $0.142857$ and norm $0.244898$, with velocity addition giving $v'=(0.5-0.6)/(1-0.3)=-0.142857$.

### 4. Two metrics, and only one belongs to the group

The Klein distance is the Cayley–Klein distance of the ball,

$$
d_K(\vec s_\Psi,\vec s_\Psi')=\operatorname{arccosh}\frac{1-\vec s_\Psi\cdot\vec s_\Psi'}{\sqrt{(1-\lvert\vec s_\Psi\rvert^{2})(1-\lvert\vec s_\Psi'\rvert^{2})}},
$$

and the congruence preserves it exactly (verified on a hundred random pairs and boosts, worst deviation $1.7\times10^{-15}$); its geodesics are the chords, and a boost orbit is a hypercycle — at constant Klein distance from the axis (constant to nine decimals; $0.392638191$ at every rapidity from $0$ to $3$ for the state $(0.35,0.35,0)$ and axis $\vec e_x$), departing from the chord joining its ends by $0.083$ and ending at radius $0.998$. The Bures distance, $d_B=\arccos F$ with fidelity $F=\sqrt{\frac12(1+\vec s_\Psi\cdot\vec s_\Psi'+\sqrt{(1-\lvert\vec s_\Psi\rvert^{2})(1-\lvert\vec s_\Psi'\rvert^{2})})}$ ($F=0.948683$ for radius $0.6$ against the centre), is the metric of distinguishability: invariant under the rotation subgroup and under no boost. On $\vec s_\Psi=(0.3,0,0)$, $\vec s_\Psi'=(0.85,0,0)$ the two read $d_K=0.946633$ and $d_B=0.355646$, and after a boost of rapidity $1.2$ along $\vec e_x$ the Klein distance is still $0.946633$ while the Bures distance is $0.131964$. The polar split $\tilde U=\tilde L\tilde R$ ($\tilde R$ unitary, $\tilde L$ Hermitian positive) explains it: $\tilde R$ acts as a rotation and is a Bures isometry to $1.7\times10^{-15}$ over a hundred draws, $\tilde L$ acts as a boost and is not, changing by up to $0.431$ rad on the same draws. So a statement about frames must be written in the Klein metric and a statement about measurement in the Bures metric; a theory with only the first has no measurement, one with only the second has no Lorentz action.

### 5. The Wigner angle is one number read twice

The product of two boosts is a boost times a rotation, and the rotation has axis $\pm\vec u_1\times\vec u_2$ with

$$
\tan\frac{\Omega}{2}=\frac{\sinh\frac{\theta_1}{2}\sinh\frac{\theta_2}{2}\sin\xi_{\mathrm{pot}}}{\cosh\frac{\theta_1}{2}\cosh\frac{\theta_2}{2}+\sinh\frac{\theta_1}{2}\sinh\frac{\theta_2}{2}\cos\xi_{\mathrm{pot}}},
$$

$\xi_{\mathrm{pot}}$ the angle between the axes, verified on a hundred random pairs to $1.2\times10^{-15}$; at $\theta_1=1.5$, $\theta_2=1.2$ it is $0.000000$ at $\xi_{\mathrm{pot}}=0$, $0.261814$ at $\pi/6$, $0.494407$ at $\pi/3$ and $0.657460$ at $\pi/2$ — zero for parallel axes and growing with the angle between them, the signature of a curvature (in velocity space, the defect of a geodesic triangle). The same $\Omega$ is the rotation of the ball, because the two sectors share the group and the group element is one element; the angle is relational, since a rotation fixes the centre and no single state registers it — what registers it is a comparison of two states or of one state before and after. Thomas precession is the differential of this angle along a path: the same result, two names.

## What the Article Does Not Claim

- The shared group does not make the two sectors one theory. The two balls agree on group, metric and shape but disagree on the invariant, on the sign of the form and on what a point means: the material ball is filled by $\vec v/c$ (an anti-Hermitian element of norm $-c^{2}$, needing no projection), the informational one by $\vec s_\Psi$ (a Hermitian element of norm $\frac14(1-\lvert\vec s_\Psi\rvert^{2})$, needing one).
- A boost is not a change of state, and entropy is not subjective; the slice is extra structure carried by the normalisation.
- The velocity identification $\vec s_\Psi=-\vec v/c$ does not extend to a general state: a thermal state has radius $\tanh(\beta\lvert\vec h_\Psi\rvert)$, and that rapidity belongs to the Hamiltonian and temperature, not to a frame; equality in the special case is not an identity.
- No dynamics: a congruence is reversible and preserves the norm, and no orbit of the group is a thermalisation.
- No scale: mass enters as the value of the norm $-m^{2}c^{2}$ and temperature as the modulus of the Hamiltonian's vector part, both imported.
- The two metrics are both natural and answer different questions; confusing them produces the table that puts a running quantity on the norm.

## Five-Sentence Summary

1. The norm is one polynomial up to sign on the two sectors, $h_t^{2}-\lvert\vec h\rvert^{2}$ of signature $(1,3)$ and $-E^{2}/c^{2}+\lvert\vec p\rvert^{2}$ of signature $(3,1)$, and because multiplication by $i$ negates it the two sectors have literally the same automorphism group.
2. A state is a four-vector, $\frac12(1,\vec s_\Psi)$ with $N=\frac14(1-\lvert\vec s_\Psi\rvert^{2})$, living in the open ball cut from the future cone by the hyperplane $2\,\mathrm{Sc}=1$.
3. The congruence is a Lorentz transformation — the temporal component mixes with the parallel one and the perpendicular one is untouched — but it sends $2\,\mathrm{Sc}$ to $\cosh\theta_{\mathrm{rpd}}+s_\parallel\sinh\theta_{\mathrm{rpd}}$, so it moves the state off its slice and acts only projectively, leaving the radius to change by velocity addition.
4. The ball carries two metrics: the Klein metric, preserved exactly to $1.7\times10^{-15}$ and matching the velocity-space metric of the material sector, and the Bures metric, changed by a boost (from $0.355646$ to $0.131964$ on the sample pair), which the polar split explains since $\tilde R$ isometry and $\tilde L$ is not.
5. The Wigner angle is one number read twice — the rotational part of a product of boosts and the residual rotation of the ball — and it is relational, registering only in a comparison, with Thomas precession as its differential.

## One-Sentence Version

Because a form and its negative share their automorphisms, one Lorentz group acts on four-momenta and on states alike; but it preserves the norm rather than the normalisation, so on the Bloch ball it acts only projectively and preserves the Klein metric while the Bures metric runs.

## What This Simplification Omits

- The introduction's full list of companion articles and the summary of notation, the rotation subgroup discussion beyond one clause, the detailed shape of boost orbits, the discussion of the two objections beyond their answers, the summary, and the further reading.

Kept: the two planes with their norms, signatures, distinguished directions and the $N(i\tilde Q)=-N(\tilde Q)$ computation with its zero deviation, the shared-automorphism argument; the isometry $\mathsf X$ with its deviations, the state line and impurity identity, the cone–slice construction with the ball, centre and null boundary, the state/four-momentum contrast; the component boost formula with its deviation, the running $2\,\mathrm{Sc}$, the projective reading and Klein-model identification, the radius law; both metric formulas with all their numerical checks, the hypercycle data, the polar split figures and the frame-versus-measurement rule; the Wigner formula, its four tabulated values, the relational reading and the precession remark; the velocity-state check with its estimate and the $0.5c$/$0.6c$ worked case; and all six disclaimers.
