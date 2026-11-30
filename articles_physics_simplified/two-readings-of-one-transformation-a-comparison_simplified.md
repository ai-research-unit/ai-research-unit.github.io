# __Two Readings of One Transformation: A Comparison (simplified)__

----> <a href="../articles_physics/two-readings-of-one-transformation-a-comparison.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One unit-norm biquaternion acts on the material slice and the informational slice by the same congruence $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$, and everything in the comparison follows from three dimensions: the rotors that preserve the interval form a six-dimensional group, the $*$-unitary elements that preserve the trace form a four-dimensional group $U(2)$, and the two intersect exactly in the rotations, of dimension three, where and only where one element is an isometry of both readings.

## The Load-Bearing Ideas

### 1. One element, one formula, two slices

A frame change is one unit-norm biquaternion; it acts as $\tilde P_\Phi\mapsto\tilde U\tilde P_\Phi\tilde U^{*}$ on a four-momentum (anti-Hermitian, of norm $-m^{2}c^{2}$) and as $\tilde{Ϛ}_\Psi\mapsto\tilde U\tilde{Ϛ}_\Psi\tilde U^{*}$ on a state (Hermitian, of trace one). The formula does not know the difference: the group acts on the whole algebra, and the two slices are invariant subspaces because the star commutes with the congruence — $(\tilde U\tilde Q\tilde U^{*})^{*}=\tilde U\tilde Q\tilde U^{*}$ for Hermitian $\tilde Q$, and the same computation with two sign changes gives an anti-Hermitian element for anti-Hermitian $\tilde Q$. The invariants are not the same invariant: the material action preserves the biquaternion norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$, the informational action preserves $\mathrm{Sc}\,\tilde Q$ and the doubled scalar part, and for a general element neither is preserved.

### 2. The three isometry statements carry the whole comparison

A boost is in the rotor group and not in $U(2)$ — it preserves the interval, because $\tilde U\tilde P_\Phi\tilde U^{*}$ has the same natural norm by multiplicativity with a norm-one rotor, not by a cancellation, and it moves the trace, so it is not a channel and moves the state off the slice. A phase $\tilde U=e^{i\theta}e_t$ is in $U(2)$ and not in the rotors: being central, it gives $\tilde U\tilde{Ϛ}_\Psi\tilde U^{*}=e^{i\theta}e^{-i\theta}\tilde{Ϛ}_\Psi=\tilde{Ϛ}_\Psi$, so it is a channel that fixes every state and carries no information — the exact sense in which the centre of $U(2)$ acts trivially on the ball — while it changes the natural norm by $e^{2i\theta}$. A rotation is in both, and only there. Each reading is blind to what the other sees, and the blindness is a group-theoretic fact, not a limitation of a calculation.

### 3. The catalogue

| | material reading | informational reading |
|---|---|---|
| the object acted on | a four-vector $\tilde P_\Phi$, anti-Hermitian | a state $\tilde{Ϛ}_\Psi$, Hermitian of trace one |
| the space | Minkowski space, inertia $(3,1)$ | the Bloch ball, radius below one |
| the invariant | $\langle\tilde Q\rangle_{\natural}$, the interval | $2\,\mathrm{Sc}$, the trace, and the radius |
| the isometry group | the rotors, unit-norm, dimension six | the $*$-unitary elements, dimension four |
| the intersection | the rotations, real unit quaternions, dimension three | the same |
| a boost | an isometry | not a channel; moves the slice |
| a phase $e^{i\theta}$ | not an isometry | a channel; fixes every state |
| the compact part | $SU(2)$, a double cover of $SO(3)$ | $SU(2)$, acting by the same matrices |
| what a measurement reads | an interval, an energy, a momentum | a weight, a probability, a distance |
| the physical name of the group | the Lorentz group | the same group, acting on states |

Every row is one of the three isometry statements above or a consequence of one.

### 4. What the sector map carries exactly

With $J(\tilde Q)=i\tilde Q$, centrality of $i$ and its being fixed by the star give $J(\tilde U\tilde Q\tilde U^{*})=\tilde U(i\tilde Q)\tilde U^{*}$, so any statement about the orbits of the group on one slice is a statement about the orbits on the other, and the two orbit spaces are the same set — the strongest exact statement available, and a statement about actions rather than about algebras. The Hermitian form is carried, $H(J\tilde Q)=H(\tilde Q)$, but the natural norm is negated, $\langle J\tilde Q\rangle_{\natural}=-\langle\tilde Q\rangle_{\natural}$: an amplitude on one side is a weight on the other, and an interval becomes the negative of itself, which is why the material interval is indefinite and the informational weight definite — one number and its negative, read at two points of one map. The compact part acts identically because for a real unit quaternion $\tilde u^{*}=\tilde u^{\natural}=\tilde u^{-1}$, so congruence by $\tilde u$ is simultaneously an isometry of both forms; this is why the rotation subgroup is the bridge, why the gyration of a boost pair is the one piece a frame change that both readings can see, and why $SU(2)$ appears on both rows of the table with the same matrices.

### 5. Where the readings diverge

On composition, and the divergence is a sign: the sector map reverses the product, $J(\tilde Q\tilde Q')=-J(\tilde Q)J(\tilde Q')$, so a composite computed on one side and carried over arrives with a sign per factor; the corpus's rule is therefore to compare invariants and never to compose across the map. On what a measurement is: the material reading measures an interval, the informational reading a weight, different functionals of the same element, and no experiment measures both on one object — an interval from a clock and a ruler, a weight from a counting statistic. On the exceptional locus: the material degeneration (the Jordan part) needs a complex momentum and is unreachable on the real slice, while the informational one is the centre of the ball, real, semi-simple and present in every frame — one sector's degenerate point is a calculation and the other's is a place.

## What the Comparison Does Not Claim

- It does not claim a duality of theories. A duality would carry every statement including composition; the sector map fails on composition, so no duality follows.
- It does not claim a state is a four-vector. The map carries elements, not interpretations: the image of a four-momentum is an element, not a state, and is never written as one.
- It does not claim the two readings are two physical effects. A single experiment is read in one vocabulary; the comparison is a statement about the algebra, and its physical content is exactly the three-group structure.
- It does not claim the comparison is itself a result of physics; it compares two mathematical readings whose physical vocabularies are fixed elsewhere.

## Five-Sentence Summary

1. One unit-norm biquaternion acts by one congruence on both slices, and each slice is invariant because the star commutes with the congruence.
2. The material action preserves the biquaternion norm, the informational action preserves the trace, and the corresponding isometry groups have dimensions six and four and intersect in the three-dimensional rotations.
3. A boost is an isometry and not a channel, a phase is a channel and not an isometry, and a rotation is both — and that exhausts the comparison.
4. The sector map carries the action and the Hermitian form, negates the natural norm and reverses the product, which is why one compares invariants and never composes across it.
5. The readings diverge on composition, on what a measurement is, and on the exceptional locus, where the material point is a calculation requiring complex momentum and the informational point is a real place in the ball.

## One-Sentence Version

The two readings of a frame change are two actions of one group on two invariant slices, and every agreement and divergence between them follows from the dimensions six, four and three of the rotor group, the $*$-unitary group and their intersection.

## What This Simplification Omits

- The list of four companion articles, the summary of notation, the summary paragraph, and the further reading.

Kept: the one-element two-actions setup with both invariance computations and both invariants; the three isometry statements with the derivations of the boost's norm preservation and the phase's trivial action and $e^{2i\theta}$ scaling; the full ten-row catalogue table; the sector map's action, form, norm-negation and compact-part identities; all three divergences with the composition sign; and all four disclaimers.
