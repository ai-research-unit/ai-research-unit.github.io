# __Bures Isometries of the Bloch Ball: Rotations, the Slice and the Conformal Boundary (simplified)__

----> <a href="../articles_physics/bures-isometries-of-the-bloch-ball.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A congruence $\mathrm{Cg}_{\tilde U}:\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ preserves the normalisation $2\,\mathrm{Sc}$ (twice the scalar part) — and therefore the state slice — if and only if it is a rotation, so the Bures metric, being the metric of trace-preserving maps, is invariant under the rotations alone and blind to every boost; what survives of the boost is only the conformal class of the pure-state boundary.

## The Load-Bearing Ideas

### 1. Every unit-norm element is a boost times a rotation, uniquely

Write $\tilde U=\tilde L\tilde R$ with $\tilde L$ Hermitian positive of unit norm (a boost rotor) and $\tilde R$ real of unit norm (a rotation rotor); in the defining representation this is the polar decomposition of a determinant-one matrix, and the determinant condition fixes each factor's scalar part to one — the Cartan decomposition of the group into its non-compact and compact halves. Verified on a hundred random products of one boost, one rotation and one boost: $\lvert\tilde U-\tilde L\tilde R\rvert\le4.5\times10^{-16}$, $\tilde L^{\dagger}=\tilde L$ and $N(\tilde L)=1$ to $5.1\times10^{-15}$, $\tilde R$ real with $N(\tilde R)=1$ to $5.0\times10^{-15}$. The congruence by $\tilde L$ is the Lorentz transformation of the previous article; the congruence by $\tilde R$ turns $\vec s_\Psi$ about $\vec u$.

### 2. The dividing line is the scalar part

For any $\tilde Q$ and any unit-norm $\tilde U$, cyclicity gives $2\,\mathrm{Sc}(\tilde U\tilde Q\tilde U^{*})=2\,\mathrm{Sc}(\tilde Q\tilde U^{*}\tilde U)$, which equals $2\,\mathrm{Sc}\,\tilde Q$ for every $\tilde Q$ if and only if $\tilde U^{*}\tilde U=1$ (unitarity); on the group, $\tilde U^{*}\tilde U=\tilde R^{*}\tilde L^{2}\tilde R$, so unitarity holds iff $\tilde L^{2}=1$, and $\tilde L$ positive gives $\tilde L=1$. Verified: a rotation leaves $2\,\mathrm{Sc}$ of a random Hermitian element fixed to $8.9\times10^{-16}$, a boost changes it by up to $10.09$. Three descriptions are therefore one condition — a congruence is a Bures isometry, a congruence preserves the state slice, a congruence is a rotation — and since the slice is the level set $2\,\mathrm{Sc}=1$, the state space is exactly what the rotations preserve. A boost acts on states only after dividing by the image's own doubled scalar part, $\cosh\theta_{\mathrm{rpd}}+s_\parallel\sinh\theta_{\mathrm{rpd}}$ (rapidity $\theta_{\mathrm{rpd}}$, $s_\parallel$ the state's component along the boost axis), which is one only at $\theta_{\mathrm{rpd}}=0$; so there are two maps and neither is a channel. The non-affinity is a number: mixing $\vec s_\Psi=(0.3,0,0)$ and $\vec s_\Psi'=(-0.35,0,0)$ with weight $\digamma_{\mathrm{mix}}=0.4$ and boosting along $\vec e_x$ at rapidity $1$, the image of the mixture has coordinate $0.721015$ while the mixture of the images has $0.682370$ — a difference of $0.038645$, against $1.1\times10^{-16}$ for a rotation of the same angle.

### 3. The Bures metric is the metric of the channel category

The linear congruence of a boost is completely positive and not trace-preserving (a subnormalised channel); the projected map is trace-preserving and not affine (not a channel at all). The Bures metric is monotone under completely positive trace-preserving maps (Petz's theorem) and is the smallest monotone metric, so every channel is a contraction and its isometries are the reversible — unitary — channels, which in this algebra are the rotations. So the metric does not miss the boost by accident: it was selected for a different purpose, and asking it to compare two frames is asking a ruler to weigh.

### 4. What the metric sees: latitude and relative angle

Lift the state to $\mathsf w(\vec s_\Psi)=(\sqrt{1-r^{2}},\vec s_\Psi)\in\mathbb{R}^{4}$, a unit vector of the round three-sphere, with $r=\lvert\vec s_\Psi\rvert=\sin\alpha$ and $\alpha\in[0,\pi/2]$ the latitude; then the Bures distance (angle convention $d_B=\arccos F$, $F$ the fidelity) is half the angle between the lifts,

$$
d_B=\tfrac12\arccos\langle\mathsf w_1,\mathsf w_2\rangle,\qquad d_B(\vec 0,\vec s_\Psi)=\tfrac12\arcsin r ,
$$

verified on a hundred random pairs to $9.7\times10^{-16}$ and against the fidelity formula on a hundred states to $6.5\times10^{-16}$. The linear entropy is the square of the height above the equator — $S_{\mathrm{lin}}=\frac12(1-r^{2})=\frac12\cos^{2}\alpha=\frac12\mathsf w_0^{2}$ — a function of the latitude alone, hence something the metric sees exactly. The distance depends on $r$, on $r'$ and on $\vec s_\Psi\cdot\vec s_\Psi'$ and on nothing else: the metric sees the shape of a configuration and not its placement, in agreement with the isometry group $O(3)$, dimension three against the six of the group.

### 5. Four consequences that run

The pole moves. The pole of the hemisphere is the maximally mixed state; a boost carries it to radius $\tanh\theta_{\mathrm{rpd}}$, latitude $\arcsin(\tanh\theta_{\mathrm{rpd}})$:

| $\theta_{\mathrm{rpd}}$ | radius of the image of the pole | its latitude $\alpha$ | its Bures distance from the pole |
|---|---|---|---|
| $0.5$ | $0.462117$ | $0.480381$ | $0.240191$ |
| $1.0$ | $0.761594$ | $0.865769$ | $0.432885$ |
| $2.0$ | $0.964028$ | $1.301760$ | $0.650880$ |
| $3.0$ | $0.995055$ | $1.471304$ | $0.735652$ |

The trivial state of one frame is not the trivial state of another, so "more mixed than" is a comparison requiring a frame, and the latitude is a coordinate of the frame rather than a property of the state.

The order by purity is not invariant. Boosting $\vec s_\Psi=(0.3,0,0)$ and $\vec s_\Psi'=(-0.35,0,0)$ along $\vec e_x$ at rapidity $1$: the first has the smaller radius before ($0.3000$ against $0.3500$) and the larger after ($0.8642$ against $0.5612$), their distances from the pole going from $0.152346$/$0.178786$ to $0.521733$/$0.297906$, and their mutual distance from $d_B=0.331132$ to $0.223827$. Purity is the distance from the maximally mixed state, which is frame-dependent, so any ordering built on it inherits the dependence; the invariant object is the biquaternion norm of the element, which does not move.

The third law cannot be read off the Bures metric. The pure boundary is at the finite distance $\pi/4=0.785398$ from the centre, and the diameter is $\pi/2$, attained by two orthogonal pure states; in the Klein metric the same boundary is at infinite distance. A path along an axis at radius $\tanh\theta_{\mathrm{rpd}}$ has $d_B=\frac12\arccos(\tanh\theta_{\mathrm{rpd}})\to e^{-\theta_{\mathrm{rpd}}}$ for large rapidity — $0.352513$ against $0.367879$ (ratio $0.958$) at $\theta=1$, $0.134518$ against $0.135335$ ($0.994$) at $2$, $0.049746$ against $0.049787$ ($0.999$) at $3$, $0.018314$ against $0.018316$ ($1.000$) at $4$, and $0.006738$ equal at $5$. Every finite rapidity leaves a finite gap that shrinks exponentially and never closes, so the third law is a statement about the unboundedness of the group parameter; if rapidity is the temperature parameter, the gap is $e^{-\beta\lvert\vec h_\Psi\rvert}$ and the third law says it does not vanish at finite $\beta$.

What survives is the conformal class of the boundary. The pure states form a sphere on which the group acts by Möbius transformations: a point-dependent scale factor, the same in every direction at a point (the two principal scale factors agreeing to $1.2\times10^{-6}$ on a hundred random points and boosts — the accuracy of the finite-difference probe, not a defect of the map), with lengths changing (two orthogonal pure states at $1.570796$ rad go to $0.952036$ rad after a boost of rapidity $1$). So any frame-independent sentence about pure states must be written in angles, cross ratios or circles, and any sentence using a length is tied to a frame; the complex structure, being conformal, also survives, while the flat interior metric does not.

## What the Article Does Not Claim

- It does not rank the two metrics. Each is the metric of a category; a ruler that cannot weigh is not a bad ruler.
- It does not say entropy is subjective: entropy is a function of the state's radius, and every observer agrees once the state is agreed; what runs under a boost is the radius of the *projected* image.
- It gives no dynamics: the channel category is where dynamics lives, and frame changes are outside it.
- It does not prove the isometry group is $O(3)$ — that is the companion article's result, cited and used; what is proved here is the equivalence of the three descriptions and its consequences.
- The three-description equivalence is a dictionary, not a tautology: unitarity supplies the isometry of two metrics, slice preservation the boundary of the state space, trace preservation the channel category and with it Bures monotonicity.

## Five-Sentence Summary

1. Every unit-norm element splits uniquely as $\tilde U=\tilde L\tilde R$ into a Hermitian boost and a real rotation, verified to $5.1\times10^{-15}$ on a hundred random elements.
2. A congruence preserves $2\,\mathrm{Sc}$ for every element exactly when it is unitary, and on the group that means $\tilde L=1$ — so preserving the Bures metric, preserving the state slice and being a rotation are one condition.
3. A boost therefore acts on states only after projection, its linear form being completely positive but not trace-preserving and its projected form trace-preserving but not affine (a non-affinity of $0.038645$ against $1.1\times10^{-16}$ for a rotation), so it lies outside the channel category whose metric the Bures metric is.
4. The metric sees latitude and relative angle — $d_B=\frac12\arccos\langle\mathsf w_1,\mathsf w_2\rangle$ on the lifts, $d_B=\frac12\arcsin r$ from the pole, $S_{\mathrm{lin}}=\frac12\mathsf w_0^{2}$ — and nothing about placement.
5. What the boost nevertheless changes is dramatic — the pole moves to latitude $\arcsin(\tanh\theta_{\mathrm{rpd}})$, two states of radius $0.30$ and $0.35$ exchange their order to $0.8642$ and $0.5612$, and the boundary sits at the finite distance $\pi/4$ with a gap closing as $e^{-\theta_{\mathrm{rpd}}}$ — while the conformal class of the boundary, with angles preserved and lengths changed from $1.570796$ to $0.952036$ rad, survives.

## One-Sentence Version

The Bures metric is preserved by the rotations and by nothing else because only a unitary congruence preserves $2\,\mathrm{Sc}$ and hence the state slice, so a boost lies outside the channel category and leaves behind nothing but the conformal class of the pure-state boundary.

## What This Simplification Omits

- The introduction's list of six companion articles, the summary of notation, the hemisphere derivation (taken as a coordinate system), the discussion of the three objections beyond the answers folded into the disclaimers, the summary, and the further reading.

Kept: the polar split with all its deviation figures and the Cartan reading; the scalar-part theorem with its cyclicity argument, the rotation and boost figures, the three-descriptions equivalence, the projection, the two non-channel maps and the non-affinity numbers; the channel interpretation with Petz's theorem and the ruler remark; the lift, the two distance formulas with their checks, the linear entropy as $\frac12\mathsf w_0^{2}$ and the shape-not-placement statement with $O(3)$; the pole table and its interpretation, the order-reversal table with both distances before and after, the third-law finiteness with $\pi/4$, the $e^{-\theta_{\mathrm{rpd}}}$ table and the thermal reading; the conformal boundary with the isotropy figure, the length change and the criterion for frame-independent sentences; and all five disclaimers.
