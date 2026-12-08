# __Why Complexify Spacetime? (simplified)__

----> <a href="../articles_physics/why-complexify-spacetime.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The fundamental arena is not real Minkowski space $\mathbb{R}^{3,1}$ but a complexified space whose coordinates are biquaternions; the real slice is a projection, and the complex structure — the imaginary time coordinate $i r'_t$ — is what is being projected, so the Lorentzian sign pattern is an output of the complex structure rather than an axiom.

The article's motivations are structural hints, not proofs: reasons to suspect that the real slice is a projection of something larger, and that the complex structure is doing work the real formalism hides.

## The Load-Bearing Ideas

### 1. Minkowski wrote the interval with an imaginary time

The standard mostly-plus interval is $ds^{2}=-d{r'_{t}}^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$, with the minus sign sitting explicitly in the metric. That is a later convention, clean and generalisable to curved spacetime. Minkowski himself, and most physicists before 1960, wrote

$$
ds^{2}=(i\,dr'_t)^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2},
$$

with $i$ the imaginary unit ($i^{2}=-1$), $r'_t$ the temporal coordinate, and $r_x,r_y,r_z$ the spatial coordinates. In that writing the metric is Euclidean — all plus signs — and the Lorentzian structure is not in the metric but in the coordinate. The $i r'_t$ convention says space and time are unified not by a metric with mixed signs but by a complex structure; the imaginary unit is the algebraic expression of the fact that time is not simply another spatial dimension. Minkowski's 1908 lecture *Space and Time* is the source.

### 2. What $i r'_t$ does

With the substitution $Q_t=i q'_t$ (the time coefficient of the biquaternion frame, with $q'_t$ real) and $Q_x=x$, $Q_y=y$, $Q_z=z$, the interval becomes $ds^{2}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, the ordinary Euclidean quadratic form in four coordinates. Three consequences follow.

1. Lorentz transformations look like rotations: a boost is a rotation in a plane mixing time and space, but with an imaginary angle. The identities $\cos i\theta=\cosh\theta$ and $\sin i\theta=i\sinh\theta$ turn a rotation by $i\theta$ into a boost of rapidity $\theta$, so the hyperbolic form of the boost and the velocity-addition theorem as the tangent addition formula are consequences. The Lorentz group $SO(3,1)$ is a real form of the complex rotation group $SO(4,\mathbb{C})$, acting through the complex rotations that preserve the Euclidean form.
2. The wave equation becomes the Laplacian. The d'Alembertian $\Box_{\Phi}=-\frac{1}{c_0^{2}}\frac{\partial^{2}}{\partial {r'_{t}}^{2}}+\Delta_{\Phi}$, with $c_0$ the vacuum speed of light and $\Delta_{\Phi}$ the spatial Laplacian, becomes $\Box_{\Phi}=\sum_{\imath}\partial^{2}/\partial R_{\imath}^{2}$, the ordinary Euclidean Laplacian in four dimensions, with $R_{\imath}$ the four coordinates. Maxwell's equations and the wave equation take their simplest form.
3. The sign pattern is algebraic, not postulated: the minus in the time–time component arises from $i^{2}=-1$.

### 3. What was lost is technical, not physical

The switch away from $i r'_t$ happened for good technical reasons, and the article states them:

- Curved spacetime: in general relativity the metric $g_{\imath\jmath}$ is a dynamical field, and no global coordinate transformation makes it Euclidean the way $Q_t=i q'_t$ does for flat spacetime. The $i r'_t$ convention is tied to a global inertial frame.
- Quantum field theory: the Wick rotation $r'_t\to-i\tau$ connects Lorentzian QFT to Euclidean statistical mechanics. In the modern formulation it is a deformation of the metric, not a change of coordinates; writing $i r'_t$ makes it look like a coordinate change and obscures the change of causal structure.
- Spinors and the Dirac equation: the Dirac equation is naturally written with a Lorentzian metric, and spinors transform in a way that depends on the sign pattern.
- Vectors and one-forms: in differential geometry tangent and cotangent vectors are different objects, and the Euclidean-looking metric lets one avoid distinguishing them.

These are real problems, but they are technical, not physical. The physical content — that time is structurally different from space, and that the difference is encoded in a sign or an imaginary unit — is the same in both conventions. The article takes the view that the technical problems belong to the global convention, not to the underlying insight, and it records the exchange rather than hiding it: the defence goes back to Sommerfeld's 1909 treatment, and one claim in that defence is sharper than the rest — that $i r'_t$ does not hide the non-compactness of the Lorentz group but reveals it, since $\cosh$ and $\sinh$ are precisely where the unboundedness enters.

### 4. The complex structure should be local

As usually written, the convention uses the vacuum speed of light $c_0$, which makes the complex structure global. But in a medium with permittivity $\epsilon$ and permeability $\mu$ the speed of light is $c=1/\sqrt{\epsilon\mu}$, which is the vacuum value $1$ only when $\epsilon$ and $\mu$ are one. If the complex structure is determined by the local electromagnetic properties, the correct time coefficient is the local one, and the $i r'_t$ convention becomes the vacuum limit of a more general local structure — just as special relativity is the local limit of general relativity.

The wave operator supports this: in a medium with speed $c$, $\Box_{\Phi}=-\frac{\partial^{2}}{\partial {r'_{t}}^{2}}+\Delta_{\Phi}$ becomes the Euclidean Laplacian in four dimensions when written in terms of the local complex coordinate, so the Euclidean form is preserved in any medium, not only in vacuum. The structure repeats: in the metric convention the sign pattern is an input and the global $i r'_t$ convention makes the complex structure an input; in the local version both are derived from the local electromagnetic properties.

### 5. Two further motivations, both analogies

- Wick rotation: the continuation $r'_t\to-i\tau$ computes the finite-temperature partition function with periodic boundary conditions, the period being the inverse temperature. Imaginary time is thermodynamic time — temperature, entropy and statistical weight live in the imaginary direction — so it is natural to ask whether the imaginary directions of a full complexified spacetime might carry informational meaning. This is a question, not a claim.
- Holography: in AdS/CFT and related frameworks the bulk radial direction is a renormalization scale, along which moving corresponds to integrating out degrees of freedom, so geometry and information are dual descriptions. If extra dimensions can be informational in holography, one may ask whether the imaginary directions could play an analogous role — not extra space in the ordinary sense, but directions carrying informational content. A structural analogy, not a derivation.

The programme is one of several that decline to take Minkowski geometry as given. The source survey (Kassandrov) separates them by first principle: one family keeps canonical Minkowski space and deforms it through an inserted parameter or an enlarged arena (Kadyshevsky, Pestov, Hestenes and Pavšič, Urusovskii); a second family derives the geometry from something more primitive (Kulakov, Vladimirov, Yefremov, Bogoslovsky, Pavlov, Rylov, Kassandrov). The complexification programme belongs to the second family in its aim, and the list is a family resemblance: the source's own caution is that these approaches "differ essentially one from another in the character of the first principle". In Kassandrov's algebrodynamical programme the non-trivial solutions take their values on the null divisors, and the argument is that such fields can exist only on a manifold of indefinite metric — the sharpest form of "the sign pattern is derived" — but that claim belongs to that programme, rests on its nonlinear primary equation, and is no derivation inside the corpus's linear framework.

## The Two Conventions Side by Side

| | Metric convention | $i r'_t$ convention |
|---|---|---|
| Interval | $-d{r'_{t}}^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$ | $(i\,dr'_t)^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$ |
| Metric | Lorentzian, mixed signs | Euclidean, all plus signs |
| Where the minus lives | in the metric | in the coordinate, from $i^{2}=-1$ |
| A boost | a hyperbolic transformation | a rotation by an imaginary angle |
| Wave operator | $-\frac{1}{c_0^{2}}\partial^{2}/\partial {r'_{t}}^{2}+\Delta_{\Phi}$ | the four-dimensional Euclidean Laplacian |
| Status of the sign | postulated | derived |

## What This Program Does Not Claim

- It does not claim that real spacetime is wrong: the real slice reproduces ordinary Minkowski space, and all the successes of standard physics are preserved.
- It does not claim that the imaginary directions are observable in the ordinary sense; their effects would be indirect.
- It does not claim a complete theory: the dynamics of the coupling between the material and informational sectors is not specified, and the empirical predictions are not worked out.
- It does not claim that complexification is the only way forward; its virtue is that it connects to existing structures — the $i r'_t$ convention, the Wick rotation, holography — rather than standing alone.
- It does not claim that the $i r'_t$ convention should be used in practice; it claims only that the substitution is not an inelegance to be discarded and that the structure it exposes is a fact about the geometry rather than a trick of notation.

## Object and Reading

The complex structure is the object; the metric convention is a reading that keeps every result and drops the reason the factors of $i$ were there. Read backwards, the complexification recovers Minkowski's device and makes the sign pattern an output. Read forwards, it makes the complex structure local: the algebra is one object, the speed $c$ is the scale of its embedding in physical spacetime, and a change of the embedding moves the interval and the composition while the probability form and the zero-divisor cone stay. The two readings point in opposite directions, and the article offers both.

## Five-Sentence Summary

1. The real Minkowski slice is a projection of a complexified biquaternion space, and the complex structure is what is being projected.
2. Minkowski's own $i r'_t$ convention carries a Euclidean metric with the Lorentzian minus in the coordinate, and it makes a boost a rotation by an imaginary angle, the wave operator a four-dimensional Euclidean Laplacian, and the sign a consequence of $i^{2}=-1$.
3. The convention was abandoned for technical reasons — curved spacetime, the Wick rotation as a metric deformation, spinors, vectors against one-forms — which the article treats as problems of the global convention and not of the underlying insight.
4. The complex structure should be local, with the time coefficient set by $c=1/\sqrt{\epsilon\mu}$, so the Euclidean form of the wave operator survives in any medium and the $i r'_t$ convention is the vacuum limit of a local structure.
5. The Wick rotation and holography are structural analogies that make the programme worth taking seriously, not derivations; and the programme does not claim that real spacetime is wrong, that the imaginary directions are observable, or completeness.

## One-Sentence Version

Reinstating Minkowski's imaginary time makes the Lorentzian sign pattern a consequence of the complex structure rather than an axiom, turns boosts into imaginary-angle rotations and the wave operator into a Euclidean Laplacian, and — made local through $c=1/\sqrt{\epsilon\mu}$ — presents the real slice as a projection whose motivations are structural analogies, not proofs.

## What This Simplification Omits

- The detailed history of the $i r'_t$ debate, including the 2013 informal thread by I. Guzmán de Rojas that the article cites as an instance and not as authority.
- The full survey of neighbouring programmes by first principle, and the account of Kassandrov's null-divisor argument.
- The two documented technical objections to complexification in more detail, and the full reply to the second.
- The physical readings: the complexified event carrying a spinor, the sign-pattern-as-square interpretation and the local-complex-structure interpretation with their boundaries.
- The Summary of Notation and the Further Reading.

The numbers and qualifications that bear on the retained argument are kept above. What the reader does not get is the historical exchange, the survey of rival programmes and the interpretive boundaries.
