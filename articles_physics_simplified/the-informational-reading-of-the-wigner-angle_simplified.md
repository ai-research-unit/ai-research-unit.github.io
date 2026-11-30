# __The Informational Reading of the Wigner Angle (simplified)__

----> <a href="../articles_physics/the-informational-reading-of-the-wigner-angle.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The product of two boosts is a boost times a rotation; the boost part is not a channel because it takes a state off the normalised slice, while the rotation part — the Wigner gyration, whose rotor is a real unit quaternion so that its congruence is also its adjoint — is a unitary channel, and it is the one piece of a frame change that a measurement can see as a reversible operation.

## The Load-Bearing Ideas

### 1. A boost is not a channel, and the doubled scalar part is the test

A state is $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ with $\vec s_\Psi$ real and $\lvert\vec s_\Psi\rvert<1$, and its doubled scalar part is one. Under a congruence $\mathrm{Cg}_{\tilde U}:\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ by a boost of rapidity $\theta_{\mathrm{rpd}}$ whose axis makes the projection $s_\parallel$ with $\vec s_\Psi$,

$$
2\,\mathrm{Sc}\bigl(\mathrm{Cg}_{\tilde U_{\mathrm b}}\tilde{Ϛ}_\Psi\bigr)=\cosh\theta_{\mathrm{rpd}}+s_\parallel\sinh\theta_{\mathrm{rpd}},
$$

which is one only at $\theta_{\mathrm{rpd}}=0$; every other boost moves the state off the slice, and a map that does not preserve the slice is not a map of the state space at all — its linear form is not trace-preserving and the image is not a state. The reading of that failure is not that boosts are unphysical: a boost is a change of frame, and a change of frame is not something an experimenter does to a system; the group of frame changes contains elements that are not operations, and a boost is one of them. The projective repair exists and is still not a channel: acting on the ball and renormalising gives a Möbius flow, which is not affine and does not preserve the Bures distance — the correct description of what an observer in another frame assigns, and not an operation any laboratory performs. The distinction between *what another frame assigns* and *what an operation does* is what the article keeps.

### 2. The gyration is a channel, because its rotor is real

For $\tilde U_{\mathrm{gyr}}$ a real unit quaternion, $\tilde U_{\mathrm{gyr}}^{*}=\tilde U_{\mathrm{gyr}}^{\natural}=\tilde U_{\mathrm{gyr}}^{-1}$, so the congruence and the adjoint coincide on it and the doubled scalar part is preserved identically:

$$
2\,\mathrm{Sc}\bigl(\mathrm{Cg}_{\tilde U_{\mathrm{gyr}}}\tilde{Ϛ}_\Psi\bigr)=2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1 .
$$

Verified on fifty random states to $8.9\times10^{-16}$; on the same sample the map induced on the ball equals the matrix $\operatorname{gyr}[\vec u,\vec v]$ to $3.3\times10^{-16}$, and the Bures distance of every pair is preserved to $5.8\times10^{-16}$. So the gyration is affine on the ball, preserves the slice, is invertible with an inverse of the same kind, and is isometric for the metric the congruence supplies: a rotation of the Bloch ball realised by a unitary of the algebra, with no environment and no entropy production. It preserves both the Cayley–Klein distance (being an element of the group) and the Euclidean radius (being orthogonal); no boost has both, and the double preservation is the signature of the compact part of the group acting on the state space.

### 3. The same matrix acts on the velocity ball and on the Bloch ball

For the pair $\vec u=0.6\vec e_x$, $\vec v=0.6\vec e_y$, the congruence by $\tilde U_{\mathrm{gyr}}$ sends a state of vector $\vec s_\Psi$ to the state of vector $\operatorname{gyr}[\vec u,\vec v]\vec s_\Psi$, verified to $3.3\times10^{-16}$: the two sectors share the matrix, not merely the angle. The reason is the coincidence of adjoint and congruence: they differ by the inverse, and for a real unit quaternion the inverse is the star, so on the compact part of the group the two actions are one action. This is the only place in the group where that happens, and the gyration is the only element of a frame change that sits there.

| | the material reading | the informational reading |
|---|---|---|
| the object | a rotation of the velocity ball | a rotation of the Bloch ball |
| the matrix | $\operatorname{gyr}[\vec u,\vec v]$ | $\operatorname{gyr}[\vec u,\vec v]$ |
| the metric preserved | Klein and Euclidean | Klein and Bures |
| $2\,\mathrm{Sc}$ | not applicable | preserved |
| the category | a motion of the ball | a unitary channel |
| what registers it | a closed path of boosts | a comparison of two states |

What each sector can measure differs, and the angle does not: the material sector watches a velocity return rotated after a closed path, the informational sector watches a state rotate, which needs two states or one state before and after — a difference of observables, not of the angle.

### 4. What a measurement can see is the gyration, and only the gyration

A single boost is invisible to every metric of the state space, because it is not in the category those metrics measure; a pair of boosts is not invisible, since it imprints a rotation, and a rotation is a measurement-visible reversible operation. The observational content of a frame change is therefore positive and narrow. The relational character follows: no single state registers the gyration, because a rotation about a line fixes the line and the centre, and what registers it is a comparison of two states; no single velocity registers it either, because a gyration is a function of a pair — the angle is a property of a relation between two frames, and both sectors say so.

## What the Article Does Not Claim

- It does not give dynamics: the gyration is kinematic, and Thomas precession needs an orbit and an acceleration.
- It does not give a second physical effect: the two readings are one matrix read through two families of observables, and counting them as two results is double-counting.
- It does not make a frame change into a channel: the product of a non-channel and a channel is not a channel, and the split into factors is the Cartan split, not a succession of operations performed one after the other.
- It does not claim boosts are unphysical, only that a frame change is not an operation on a system.
- It does not claim the renormalised Möbius flow is a channel; that flow is what another frame assigns, not what a laboratory does.

## Five-Sentence Summary

1. The product of two boosts is a boost times a gyration, and the doubled scalar part $\cosh\theta_{\mathrm{rpd}}+s_\parallel\sinh\theta_{\mathrm{rpd}}$ equals one only at $\theta_{\mathrm{rpd}}=0$, so the boost part takes a state off the normalised slice and is not a channel.
2. The projective repair is a Möbius flow — not affine, not Bures-isometric — so it describes what another frame assigns and not an operation.
3. The gyration rotor is a real unit quaternion, so its congruence is its adjoint and the doubled scalar part is preserved identically, verified to $8.9\times10^{-16}$ on fifty random states with the matrix equality to $3.3\times10^{-16}$ and Bures distances to $5.8\times10^{-16}$.
4. The same matrix $\operatorname{gyr}[\vec u,\vec v]$ rotates the velocity ball and the Bloch ball, because on the compact part of the group the two actions coincide, and it preserves both the Klein and the Euclidean (or Bures) metrics.
5. A measurement can see the gyration and only the gyration, and only relationally — no single state and no single velocity registers it — so the observational content of a frame change is positive and narrow.

## One-Sentence Version

Of the two factors of a composed frame change, only the Wigner gyration is a channel — a real rotor makes congruence and adjoint coincide, preserving the slice, both metrics and the Bures distance — and it is the sole measurement-visible, relational residue of a boost.

## What This Simplification Omits

- The list of companion articles used for the angle, the coincidence theorem and the ball, the summary of notation, the fuller discussion of the projective repair, and the further reading.

Kept: the doubled-scalar-part test with its formula and the single vanishing point, the not-a-channel reading and the frame-change-versus-operation distinction, the Möbius repair and its two failures; the real-rotor coincidence, the preservation identity and all three numerical tolerances, the channel properties, the double metric preservation; the shared matrix with both vectors and its tolerance, the coincidence-theorem reason and its uniqueness; the full two-column comparison table and the difference of observables; the measurement section with its invisibility, relational character and narrowness; and all five disclaimers.
