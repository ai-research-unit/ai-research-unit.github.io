# __The Mass Shell and the Scalar Part: What a Congruence Preserves (simplified)__

----> <a href="../articles_physics/the-mass-shell-and-the-scalar-part.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One quadratic form, $\mathcal{N}(\tilde Q)=\mathrm{Re}\sum_{\imath}q_{\imath}^{2}$ (the real part of the sum of the four squared coefficients $q_{\imath}$), is $-m^{2}$ on the material plane and $\tfrac14(1-\lvert\vec s\rvert^{2})$ on the informational plane, and a congruence — the map $\mathrm{Cg}_{\tilde U}:\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ (the frame action, with ${}^{*}$ the Hermitian conjugation) — preserves $\mathcal{N}$ and moves twice the scalar part $2\,\mathrm{Sc}$ in both sectors without exception; so in the material sector the definition and the group pin the same coordinate, while in the informational sector they pin different ones, and that asymmetry is the article's whole subject.

## The Load-Bearing Ideas

### 1. One form, two planes

Write the element as $\tilde Q=q_0e_t+q_1e_1+q_2e_2+q_3e_3$. The material plane is the anti-Hermitian one ($q_0$ imaginary, $\vec q$ real), the informational plane the Hermitian one ($q_0$ real, $\vec q$ imaginary). On the informational plane $q_0$ is real and $q_j=is_j/2$, so

$$
\mathcal{N}=\tfrac14-\tfrac14\lvert\vec s_{\Psi}\rvert^{2},
$$

which is the impurity: at most $\tfrac14$, and zero on the pure states. On the material plane $q_0=iE$ and $q_j=p_j$, so

$$
\mathcal{N}=-E^{2}+\lvert\vec p\rvert^{2}=-m^{2},
$$

minus the mass shell (with $E$ the energy, $\vec p$ the momentum, and $m$ the mass). There are not two definitions of one symbol but one polynomial evaluated on two linear subspaces of the complexification. The two ranges look unrelated — one bounded above by $\tfrac14$, the other unbounded below — and they are the same function of different arguments. The signs are inherited from the algebra, not conventional: the impurity is positive and bounded because a state has unit scalar part and a vector no longer than one, and the mass shell is negative because the Minkowski signature puts the time component in with the opposite sign.

### 2. In both sectors the congruence does exactly two things

| | Material, $\mathbb{B}_{\Phi}$ | Informational, $\mathbb{B}_{\Psi}$ |
|---|---|---|
| Plane | anti-Hermitian | Hermitian |
| $\mathcal{N}$ | $-m^{2}$ | $\tfrac14(1-\lvert\vec s\rvert^{2})$ |
| What the *definition* fixes | $\mathcal{N}=-m^{2}$ | $2\,\mathrm{Sc}=1$ |
| $\mathcal{N}$ under the congruence | fixed | fixed |
| $2\,\mathrm{Sc}$ under the congruence | runs, $2iE$ | runs |
| Does the group preserve the fixed coordinate? | yes | no |
| What the sector's own reading does | stays put | must project, then runs |

The numbers behind the table: over one hundred random (state, boost) pairs the worst deviation in $\mathcal{N}$ is $3.3\times10^{-16}$, while the change in $2\,\mathrm{Sc}$ from its value of one has median $0.165$, minimum $6.7\times10^{-5}$ and maximum $2.314$. The group is an isometry of the form and a shear of the slice.

Material. On shell at nine rapidities from $-2$ to $2$, the invariant $E^{2}-\lvert\vec p\rvert^{2}$ stays at $m^{2}$ to $1.8\times10^{-15}$ while $E$ runs from $1.000$ to $3.762$ and $\lvert\vec p\rvert$ to $3.627$: a boost carries an on-shell element to another on-shell element of the same mass, and the mass does not move.

Informational. At $\beta=0.5$ and $\lvert\vec h_{\Psi}\rvert=1.6$, so $\Theta=0.8$ (with $\beta=1/T$ the inverse temperature, a length, and $\Theta$ the rapidity read from the state's vector), a boost of rapidity $\theta_{\mathrm{bst}}=+0.4$, equivalently $\tanh\theta_{\mathrm{rap}}=\tanh0.4=0.3799$, along the axis sends $2\,\mathrm{Sc}$ from $1$ to $0.808317724032$, and a boost of $-0.3$ sends it to $1.247551186271$; both match $\cosh\theta_{\mathrm{bst}}-\tanh\Theta\sinh\theta_{\mathrm{bst}}$ to twelve digits. The image is a positive element off the slice.

### 3. The asymmetry: fixed twice versus fixed once

In the material sector the two mechanisms are one: mass is fixed by the definition of the object (a particle is on its mass shell) and fixed by the group, because the group preserves $\mathcal{N}$ — which is why *the frame cannot move the mass* is true twice over and a reader never has to ask which statement is meant. In the informational sector the mechanisms differ, and only one holds: the definition fixes $2\,\mathrm{Sc}=1$, because a state is a density operator and the trace of its $2\times2$ image is one, but the group does not preserve $2\,\mathrm{Sc}$, moving it by $\cosh\theta_{\mathrm{bst}}+s_{\parallel}\sinh\theta_{\mathrm{bst}}$ (with $s_{\parallel}$ the component along the boost).

That is not a defect. A state is a normalised object, so its normalisation is a convention that has to be restored after every group element; a four-momentum is not normalised, so there is nothing to restore. The asymmetry is the asymmetry between a *ray* and a *vector*, and it explains why the material articles never divide the element by anything while the informational ones all divide — and the division is the reason the impurity runs.

### 4. The running impurity is a consequence, not a second fact

Divide the image by its own $2\,\mathrm{Sc}$ and the radius obeys velocity addition. With $z=-\tanh\Theta$ and $t=\tanh\theta_{\mathrm{bst}}$,

$$
z'=\frac{z+t}{1+zt},
$$

verified to $2.2\times10^{-16}$ over twelve pairs, and the read modulus is $\tanh\lvert\Theta-\theta_{\mathrm{bst}}\rvert$ to the same accuracy; the impurity follows because it is a function of the radius alone. So the running is not an extra postulate about thermodynamics: it is what a normalised object does when a group that ignores its normalisation acts on it. The material sector has no analogue because it has no normalisation to spend.

Off the slice $\mathcal{N}$ has a scale, and the scale-free combination is the state's own. Doubling an element multiplies $\mathcal{N}$ by four and $\mathrm{Sc}$ by two, so $\mathcal{N}/(\mathrm{Sc}\,\tilde Q)^{2}$ is unchanged. Measured on one state under scales $0.5$, $2$ and $7.3$: $\mathcal{N}$ runs $0.018750$, $0.300000$ and $3.996750$, $2\,\mathrm{Sc}$ runs $0.5$, $2$ and $7.3$, and the ratio is $0.300000000000000$ in all four cases including the original. That is what makes the impurity a property of the state and not of the representative; the companions use the slice because the slice is conventional, and the ratio is what the conventional choice is protecting.

### 5. The two statements, and the two misreadings

The correct statement: the frame cannot move $\mathcal{N}$; it moves the slice, and the impurity read on the re-fixed slice therefore runs. The wrong statement: *a boost purifies a state*, or *a boost lowers its entropy*, without qualification. No boost purifies anything — $\mathcal{N}$ of the element is fixed, and the only route to a lower read impurity is a different frame, not a different state. The wrong statement is a category error: purity is a property of the cone and a boost is a symmetry of the cone, and symmetries do not change invariants. What a boost changes is which state an observer holds.

$\mathcal{N}=0$ is not masslessness on the informational plane. There $\mathcal{N}=0$ means pure: at $\lvert\vec s\rvert=1$ the form is $0$, at $0.999$ it is $4.9975\times10^{-4}$, at $0.5$ it is $0.1875$. On the material plane $\mathcal{N}=0$ means null, the light cone reached by $E^{2}=\lvert\vec p\rvert^{2}$. The two zero sets are different subsets of different planes written with the same equation; confusing them yields the false claims that a pure state is trivial or that a photon is a pure state. Nullness is nullness for this form and says nothing about zero energy, zero probability, or the Hermitian form, whose value on an idempotent is $\tfrac12$ (verified on a rank-one projector: $\tfrac12\operatorname{tr}\rho=0.5$ and $\rho^{2}=\rho$). The maximally mixed state has $\tfrac12\operatorname{tr}=0.5$ and $\mathcal{N}=\tfrac14$; the idempotents have $\tfrac12\operatorname{tr}=0.5$ and $\mathcal{N}=0$: the Hermitian form does not distinguish them, the quaternionic form does, and the second is the one the geometry is drawn with.

$\mathcal{N}$ needs the slice or the ratio. Off the slice, $\mathcal{N}$ alone is a form with a scale, not a property of a state. The remedy is one of two, both in use: place the element on the slice $2\,\mathrm{Sc}=1$ and read $\mathcal{N}$ there, or take the scale-free ratio $\mathcal{N}/(\mathrm{Sc})^{2}$; they agree on the slice, and only the second survives a rescaling.

## What Is Not Claimed

- It does not claim the two sectors are unrelated: they share the form, the group and the sign structure, and what differs is which coordinate the definition pins.
- It does not claim that mass runs in any frame: $\mathcal{N}$ is preserved by the congruence in both sectors, so there is no frame in which a particle's mass changes.
- It does not claim that entropy is an invariant: the entropy of the *element* is fixed and the entropy of the *read state* moves.
- It does not extend beyond one element: one particle, one state, no interaction; a multi-element object would need the tensor structure, which the article does not have.

## Object and Reading

The object is the element and its form $\mathcal{N}$; the reading is which coordinate the sector pins. The material reading pins $\mathcal{N}$ and lets $2\,\mathrm{Sc}$ run; the informational reading pins $2\,\mathrm{Sc}$ and must re-pin it after every group element, so its $\mathcal{N}$ appears to run. The article's point is that the run is a fact about the reading, not about the object.

## Five-Sentence Summary

1. One polynomial $\mathcal{N}=\mathrm{Re}\sum q_{\imath}^{2}$ reads as the impurity $\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$ on the Hermitian plane and as $-m^{2}$ on the anti-Hermitian one.
2. The congruence preserves $\mathcal{N}$ to $3.3\times10^{-16}$ over one hundred boosts and moves $2\,\mathrm{Sc}$ by a median of $0.165$ and at most $2.314$.
3. In the material sector definition and group agree, so $E$ runs from $1.000$ to $3.762$ at a mass fixed to $1.8\times10^{-15}$.
4. In the informational sector the group moves $2\,\mathrm{Sc}$ from $1$ to $0.808317724032$ at $\theta_{\mathrm{bst}}=+0.4$, $\Theta=0.8$, so the projection is forced and the radius then follows velocity addition to $2.2\times10^{-16}$.
5. What survives a rescaling is the ratio $\mathcal{N}/(\mathrm{Sc})^{2}$, unchanged at $0.300000000000000$ under scales $0.5$, $2$ and $7.3$, and $\mathcal{N}=0$ means pure in one sector and null in the other.

## One-Sentence Version

A congruence preserves the quadratic form and moves the scalar part in both sectors, so mass is fixed twice in the material sector — by definition and by the group — while normalisation is fixed only once in the informational sector, which forces the projection and makes the read impurity run while the scale-free ratio stands still.

## What This Simplification Omits

- The full derivation that $\mathcal{N}$ is one polynomial on two subspaces, and the detailed numerical survey of the hundred boosts.
- The inverted table presented as a warning, and the two-objections section on whether the asymmetry is bookkeeping.
- The treatment of the maximally mixed state and the idempotents as the two fixed points of the sector.
- The Summary of Notation and the Further Reading.

All numbers and tolerances are kept: $3.3\times10^{-16}$, median $0.165$, minimum $6.7\times10^{-5}$, maximum $2.314$, $1.8\times10^{-15}$, $1.000$ to $3.762$, $3.627$, $0.808317724032$, $1.247551186271$, $2.2\times10^{-16}$, $4.9975\times10^{-4}$, $0.1875$, the scale triple and the ratio $0.300000000000000$.
