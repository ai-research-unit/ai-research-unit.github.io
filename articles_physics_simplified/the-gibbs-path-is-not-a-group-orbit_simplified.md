# __The Gibbs Path Is Not a Group Orbit (simplified)__

----> <a href="../articles_physics/the-gibbs-path-is-not-a-group-orbit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Gibbs family over $\beta$ is a diameter of the Bloch ball, and although the congruence group acts on it transitively — a boost along its axis translating $\beta$ exactly by $\theta/\lvert\vec h_{\Psi}\rvert$ — no group element that changes the temperature is affine, hence none that changes it is a channel, and the channel that does change it is affine but not a group element; each category supplies exactly one half of what a thermal change needs, so the thermal path is not an orbit in the category where orbits mean something.

## The Load-Bearing Ideas

### 1. The path is a geodesic of both metrics, and the two rulers disagree at the boundary

The state is $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$, the Gibbs state $\vec s_{\Psi}(\beta)=-\tanh(\beta\lvert\vec h_{\Psi}\rvert)\vec u_{\Psi}$, the radius $r=\lvert\vec s_{\Psi}\rvert=\tanh(\beta\lvert\vec h_{\Psi}\rvert)$, the linear entropy $N=\tfrac14(1-r^{2})=\tfrac14\operatorname{sech}^{2}(\beta\lvert\vec h_{\Psi}\rvert)$; the projected map $\mathrm{Rp}_{\tilde U}$ is the congruence followed by normalisation by $2\,\mathrm{Sc}$ (twice the scalar part).

| $\beta$ | $r$ | $N$ | $S_{\mathrm{vN}}$ | $d_{K}$ from the centre | $d_{B}$ from the centre | Bures density |
|---|---|---|---|---|---|---|
| $0.0$ | $0.000000000$ | $0.250000000$ | $1.000000000$ | $0.000000000$ | $0.000000000$ | $0.850000000$ |
| $0.2$ | $0.327477395$ | $0.223189639$ | $0.921196015$ | $0.340000000$ | $0.166816257$ | $0.803130162$ |
| $0.5$ | $0.691069470$ | $0.130605747$ | $0.620902735$ | $0.850000000$ | $0.381483826$ | $0.614370091$ |
| $1.0$ | $0.935409071$ | $0.031252468$ | $0.205775994$ | $1.700000000$ | $0.604707140$ | $0.300532247$ |
| $2.0$ | $0.997774928$ | $0.001111298$ | $0.012520285$ | $3.400000000$ | $0.752037275$ | $0.056671440$ |
| $4.0$ | $0.999997519$ | $0.000001240$ | $0.000026129$ | $6.800000000$ | $0.784284389$ | $0.001893415$ |

Read the two distance columns against each other: the Klein distance grows without bound and is exactly the thermal parameter times the Hamiltonian; the Bures distance converges — at $\beta=4$ it is already $0.784284$, and the limit is $\pi/4=0.785398$. The same path, one ruler saying the end is infinitely far and the other a quarter of a radian away.

$$
d_{K}\bigl(\vec s(\beta_1),\vec s(\beta_2)\bigr)=\lvert\vec h_{\Psi}\rvert\,\lvert\beta_2-\beta_1\rvert ,
$$

exactly, with no case split, because $z=-\tanh(\beta\lvert\vec h_{\Psi}\rvert)$ and $\operatorname{artanh}z=-\beta\lvert\vec h_{\Psi}\rvert$ for both signs: from $\beta=0.2$ to $0.9$ it is $1.190000000$ against $1.190000000$, and across the centre from $-1$ to $2.5$ both give $5.950000000$. The Bures distance is bounded and also exact:

$$
d_{B}\bigl(\vec s(\beta_1),\vec s(\beta_2)\bigr)=\tfrac12\bigl\lvert\arcsin(\tanh\beta_2\lvert\vec h_{\Psi}\rvert)-\arcsin(\tanh\beta_1\lvert\vec h_{\Psi}\rvert)\bigr\rvert ,
$$

the path geodesic here too: from $\beta=-1$ to $2.5$ the direct distance $1.375842036883$ equals the route through any of six intermediate points to $2.2\times10^{-16}$, and the ends $\beta=\mp40$ are at $1.570796326795=\pi/2$, so the family is a geodesic of length $\pi/2$, the half-family $\pi/4$.

The difference is the density of arc length:

$$
\frac{d d_{K}}{d\beta}=\lvert\vec h_{\Psi}\rvert,\qquad \frac{d d_{B}}{d\beta}=\tfrac12\lvert\vec h_{\Psi}\rvert\operatorname{sech}\bigl(\beta\lvert\vec h_{\Psi}\rvert\bigr).
$$

The first is constant; the second decays like $e^{-\beta\lvert\vec h_{\Psi}\rvert}$ and integrates over the half-line to $\tfrac12\arcsin1=\pi/4$. This is the third law in one line: a ruler of constant density puts the pure boundary at infinity, one of integrable density at a finite distance no finite parameter reaches — the boundary is unreachable because the parameter must be infinite, not because the distance is infinite; the distance is $\pi/4$.

The sign of $\beta$ is not a distance: the radius is even in $\beta$, both metrics are functions of the radius, so neither can tell cooling from heating; $\beta$ and $-\beta$ are antipodal points of equal radius, $d_{B}(\beta,-\beta)=0.878632$ at $\beta=0.6$ (the distance across the centre), and the Klein distance between them is $2\lvert\beta\rvert\lvert\vec h_{\Psi}\rvert$. The arrow is in the parameter and in the channel that drives it, not in the geometry.

### 2. The group does act, genuinely and transitively — and that is worthless

$$
\lVert\mathrm{Rp}_{\tilde U_2}\mathrm{Rp}_{\tilde U_1}(\vec s)-\mathrm{Rp}_{\tilde U_2\tilde U_1}(\vec s)\rVert=4.3\times10^{-16}\ \text{(boosts)},\qquad 1.0\times10^{-16}\ \text{(rotations)},
$$

normalisation being a quotient by a positive scalar, so a quotient of a linear action is a well-defined action. The action is transitive: from $-\tfrac12\vec e_z$ the projected boosts reach radii from $0.100949$ to $0.997636$ on four hundred random draws, and rotations rotate the directions continuously, so every interior state is in the orbit of every other. A transitive action has one orbit, the whole ball, so the word cannot distinguish the thermal path from any other curve — being an orbit is not a property a curve can fail to have.

What the group does on the axis is exact: for a boost of rapidity $\theta$ along $\vec u_{\Psi}$,

$$
\beta'=\beta-\frac{\theta}{\lvert\vec h_{\Psi}\rvert},
$$

verified to $4.6\times10^{-16}$ on two hundred random pairs, i.e. $r'=\tanh(\theta-\operatorname{artanh}r)$. The translation passes through both ends: at $\beta=0.5$, $\theta=0.85=\beta\lvert\vec h_{\Psi}\rvert$ lands on the centre (infinite temperature), and $\theta=0.935$ gives $\beta'=-0.05$ with inverted populations. That is why the group looks like a thermal machine and is not one — no congruence that is not a rotation preserves $2\,\mathrm{Sc}$ on the whole slice, so the translation moves mixtures as no physical process could.

The orbit picture supplies only the negative result: if the thermal path were an orbit of a group of *channels*, a temperature change would be reversible, entropy conserved, and the second law would have nothing to say; the orbit picture is available only because the group is larger than the channel group, and the excess is exactly the part that moves the radius.

### 3. The affine test: affine exactly on the rotations

A map on the ball is affine when it preserves mixtures, and the congruence passes exactly when it is a rotation. Over two hundred random mixtures the deviation

$$
\bigl\lVert \mathrm{Rp}_{\tilde U}\bigl(\digamma_{\mathrm{mix}}\vec a+(1-\digamma_{\mathrm{mix}})\vec b\bigr)-\bigl(\digamma_{\mathrm{mix}}\,\mathrm{Rp}_{\tilde U}\vec a+(1-\digamma_{\mathrm{mix}})\mathrm{Rp}_{\tilde U}\vec b\bigr)\bigr\rVert
$$

is $3.0\times10^{-16}$ for a $40^\circ$ rotation and $2.9\times10^{-16}$ for $120^\circ$; for a boost it is $0.101822$ at rapidity $0.3$, $0.141042$ at $1$ and $0.070345$ at $2$.

The proof is the scalar part: the congruence is linear and normalisation divides by $2\,\mathrm{Sc}$, so the map is affine exactly when the divisor is one on the whole slice; under the congruence $2\,\mathrm{Sc}$ becomes $\cosh\theta_{\mathrm{rpd}}+s_{\parallel}\sinh\theta_{\mathrm{rpd}}$ ($s_{\parallel}$ the component along the axis), constant in $\vec s$ only when $\sinh\theta_{\mathrm{rpd}}=0$. The consequence is a prohibition: an affine group element is a rotation, a rotation preserves the radius, the radius is $\tanh(\beta\lvert\vec h_{\Psi}\rvert)$ — no group element that is a channel changes a temperature. A thermal operation must move the radius and preserve mixtures, and the maps satisfying both are the affine contractions of the ball toward a fixed point, which are not congruences.

### 4. The semigroup that does the work, and its fixed point

The simplest channel is the mixture with the identity, with exact biquaternion form for $\digamma_{\mathrm{mix}}\in[0,1]$:

$$
\mathcal E_{\imath}(\tilde Q)=(1-\digamma_{\mathrm{mix}})\tilde Q+\digamma_{\mathrm{mix}}\,\mathrm{Sc}(\tilde Q)\,e_t ,
$$

i.e. $\vec s\mapsto(1-\digamma_{\mathrm{mix}})\vec s$ on the slice — affine by construction, preserving $2\,\mathrm{Sc}$, fixing the centre. Its semigroup law is exact: the parameters compose as $(1-\digamma_{\mathrm{mix},1})(1-\digamma_{\mathrm{mix},2})=1-(\digamma_{\mathrm{mix},1}+\digamma_{\mathrm{mix},2}-\digamma_{\mathrm{mix},1}\digamma_{\mathrm{mix},2})$ with numerical check returning $0.0$, an algebraic identity.

Its effect on the thermal parameter is a contraction, not a translation:

$$
\tanh\bigl(\beta'\lvert\vec h_{\Psi}\rvert\bigr)=(1-\digamma_{\mathrm{mix}})\tanh\bigl(\beta\lvert\vec h_{\Psi}\rvert\bigr),
$$

so $\beta'$ is defined for every $\beta$ and $\digamma_{\mathrm{mix}}$ and is closer to zero; for $\lvert\vec h_{\Psi}\rvert=1.7$, $\beta=1.2$, $\digamma_{\mathrm{mix}}=0.5$ gives $\beta'=0.310222$ ($\tanh(1.2\cdot1.7)=0.966747$ becoming $0.483374$), and $\digamma_{\mathrm{mix}}=0.8$ gives $0.115185$ from $0.193349$. It never crosses the centre and has the centre as limit. The group translates and the channel contracts; only the second is a physical operation on a state an observer holds.

The generator is not a derivation: differentiating at $\digamma_{\mathrm{mix}}=0$ with rate $\gamma$,

$$
\frac{d\vec s}{dt}=-\gamma\,\vec s ,
$$

residual $1.8\times10^{-11}$ at $\Delta t=10^{-6}$; in the algebra $\dot{\tilde Q}=-\gamma(\tilde Q-\mathrm{Sc}(\tilde Q)e_t)$. A commutator generator would leave the radius constant and the purity $\tfrac12(1+r^{2})$ conserved (a rotation of $0.9$ rad changes the radius by $0.0$); the thermal generator gives

$$
\frac{d}{dt}\tfrac12(1+r^{2})=-2\gamma\bigl(P-\tfrac12\bigr),
$$

measured $-0.379999810$ against $-0.380000000$ at $\gamma=1$, $r^{2}=0.38$. The purity decreases, so the flow is toward infinite temperature: the depolarising channel is a heating channel with the centre as fixed point.

Which state a channel fixes is the channel's property: the depolarising member fixes the centre; a damping member

$$
\vec s\mapsto\sqrt{1-p}\,\vec s_{\perp}+(1-p)s_{\parallel}\vec e_z+p\,\vec e_z
$$

fixes the pole $+\vec e_z$, the ground state of the Hamiltonian along $-\vec e_z$, affine to $1.1\times10^{-16}$; a prescribed fixed point $\vec s_{*}=-r_{*}\vec e_z$ gives

$$
\vec s\mapsto\sqrt{1-p}\,\vec s_{\perp}+\bigl((1-p)s_{\parallel}-p\,r_{*}\bigr)\vec e_z ,
$$

returning $-r_{*}\vec e_z$ for every $p$, verified at $r_{*}=0.3$ and $0.7$ (complete positivity narrows admissible $p$; the fixed point does not depend on the choice). A thermodynamics of states needs two data: the family, which is geometry, and the fixed point, which is the bath.

### 5. The two categories side by side, and the transversal

| | the congruence group | the channels |
|---|---|---|
| $2\,\mathrm{Sc}$ | moved by a boost | preserved |
| the map on the ball | projective, non-affine | affine |
| the affine members | the rotations, exactly | all |
| the orbit of a state | the whole ball | the sphere of constant radius |
| the action on $\beta$ | a translation, $\beta-\theta/\lvert\vec h_{\Psi}\rvert$ | a contraction toward the fixed point |
| the purity | constant, on any orbit | monotone |
| what it can do to a temperature | change it, not as an operation | change it, as an operation |
| the fixed point | none | the state of the bath |

Each column is complete on one axis and empty on the other: the group has the exact action and no physical operation, the channels the operation and no group parameter. The unitary orbits are the spheres of constant radius, and the thermal path is a diameter, meeting each sphere in a pair of antipodal points — once per value of $\lvert\beta\rvert$. The path is therefore a transversal to the orbit foliation of the reversible group, and the Klein metric makes it a geodesic meeting every orbit orthogonally. That is the precise sense in which it is not an orbit: a reversible operation stays on a sphere, and a thermal change is a motion between spheres.

## What the Article Does Not Claim

- It does not say the boost is unphysical: as a change of frame it is exact and useful; it is not an operation an observer performs on a system.
- It does not give a master equation: $\dot{\vec s}=-\gamma\vec s$ is the simplest exactly solvable member; deriving a bath's $\gamma$ and fixed point is outside the article.
- It does not claim the thermal family is unique: any one-parameter family with a fixed axis has the same geometry; the claim is about the temperature and the two categories.
- It does not prove no other group element acts affinely: it proves the equivalence with $2\,\mathrm{Sc}$ and quotes the computation of $\cosh\theta_{\mathrm{rpd}}+s_{\parallel}\sinh\theta_{\mathrm{rpd}}$ — the equivalence is the proof.
- It does not identify the translation with the relativistic $T/\gamma$: that is read from the period of the thermal element along imaginary time, while the translation is a property of the projected congruence of one state, with no period entering.

## Five-Sentence Summary

1. The Gibbs family is a diameter, a geodesic of both metrics, with Klein distance $\beta\lvert\vec h_{\Psi}\rvert$ and Bures distance $\tfrac12\arcsin(\tanh\beta\lvert\vec h_{\Psi}\rvert)$, both exact.
2. The arc-length densities are $\lvert\vec h_{\Psi}\rvert$ and $\tfrac12\lvert\vec h_{\Psi}\rvert\operatorname{sech}(\beta\lvert\vec h_{\Psi}\rvert)$, putting the boundary at infinity for one ruler and at $\pi/4$ for the other — the third law.
3. The congruence group acts genuinely (composition to $4.3\times10^{-16}$) and transitively (radii $0.100949$ to $0.997636$), and translates $\beta$ exactly to $4.6\times10^{-16}$, so orbit language says nothing.
4. No group element changing the temperature is affine — non-affinity $0.101822$ at rapidity $0.3$, $0.141042$ at $1$, $0.070345$ at $2$, against $3.0\times10^{-16}$ for a rotation — hence none is a channel.
5. The channel is the mixture with the identity, contracting $\tanh\beta\lvert\vec h_{\Psi}\rvert$, lowering the purity at $-2\gamma(P-\tfrac12)$ ($-0.379999810$ measured), with the fixed point set by the bath.

## One-Sentence Version

The Gibbs path is a diameter that the congruence group translates exactly but only non-affinely, while the affine maps that could be channels only contract toward a fixed point — so no single category both changes the temperature and respects mixtures, and the path is the transversal to the reversible orbits rather than one of them.

## What This Simplification Omits

- The introduction's numbered findings and notation, the objection section in full, the "what an affine map would have to do" paragraph, and the summary, notation table and further reading.

Kept: the six-row table with both distance columns; both distance formulas and the density pair with the $\pi/4$ integral; the sign of $\beta$; the composition bounds and transitivity range; the translation law with its two ends; the affine test with the scalar-part proof and three non-affinity values; the channel with semigroup law, contraction values, generator, purity rate and three fixed points; and the eight-row two-category table.
