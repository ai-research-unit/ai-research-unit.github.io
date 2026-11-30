# __The Temporal Dimension: Why the Temporal Unit Is the Identity (simplified)__

----> <a href="../articles_physics/the-temporal-dimension-why-the-temporal-unit-is-the-identity.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the biquaternion framework the temporal direction is the scalar direction, and $e_t=1$ (the temporal basis unit, which is the algebra's identity) is the algebraic expression of that fact: time is the dimension along which the algebra multiplies an element without turning it, so on the material sector the temporal coefficient is imaginary ($i r'_t$) and time is measured but not touched, while on the informational sector it is real ($h_t$) and is read as the sector's storage direction.

The two halves of the article are of different standing: the algebraic facts — that $e_t$ is the identity, that the temporal direction is the centre, that the material coefficient is imaginary and the informational one real — are established and verified in the companion articles; the storage reading of $h_t$ is an interpretation offered here, subject to the standing hypothesis that the informational sector is physically realised.

## The Load-Bearing Ideas

### 1. One unit of the base is unlike the other three

The base is $e_t=1$, $\vec e_x$, $\vec e_y$, $\vec e_z$, with $\vec e_x^{2}=\vec e_y^{2}=\vec e_z^{2}=-e_t$, $\vec e_x\vec e_y=\vec e_z$ and cyclic companions. Three properties single out $e_t$.

- It is the identity. $e_t\tilde Q=\tilde Q e_t=\tilde Q$ for every element $\tilde Q$: multiplication by $e_t$ is the operation that does nothing, and every other unit is a departure from it.
- It is fixed by the conjugations. $e_t^{\natural}=\bar e_t=e_t^{*}=e_t$ (quaternion, complex and Hermitian conjugation), while each vector unit changes sign under the quaternion conjugation, $\vec e_{\imath}^{\natural}=-\vec e_{\imath}$. Only the anti-Hermitian conjugation $\flat=-{}^{*}$ negates $e_t$ while fixing the three vector units.
- It is the direction the rotations fix and the boosts move. The Lorentz action is rotor conjugation $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ for $\tilde U$ of norm one, $\langle\tilde U\rangle_{\natural}=e_t$. A rotation is a unit real quaternion $\tilde u$ (an element of $Sp(1)$), and it fixes $e_t$ because $e_t$ is central and $\tilde u^{*}=\tilde u^{\natural}=\tilde u^{-1}$. A pure boost of rapidity $\theta_{\mathrm{rpd}}$ along a unit real vector $\vec u$ is $B=\cosh\frac{\theta_{\mathrm{rpd}}}{2}+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u$, and

$$
B\,e_t\,B^{*}=\cosh\theta_{\mathrm{rpd}}\,e_t+i\sinh\theta_{\mathrm{rpd}}\,\vec u\in\mathbb{B}_{\Psi},
$$

which is Hermitian of unit biquaternion norm: the boost carries the unit out of the centre and into the informational sector. It does not exchange $e_t$ for a vector unit; it mixes the temporal direction with a spatial one, which is what makes the temporal direction a coordinate of the element rather than a parameter outside the algebra.

The three properties are one statement: $e_t$ spans the real line in the centre of the algebra, $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}=\{Q_t e_t: Q_t\in\mathbb{C}\}$ (the complex time sector), the set of elements commuting with the whole algebra. The temporal dimension is not one of four peers; it is the direction along which the element is a scalar, the direction every rotation fixes.

### 2. Four consequences for time

1. The scalar part of an element is its temporal coefficient. For $\tilde Q=Q_t e_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ the scalar part is $\mathrm{Sc}(\tilde Q)=Q_t$: asking for the time coordinate of a biquaternion and asking for its scalar part are the same question, and the three vector directions are exactly the non-scalar part.
2. The rotations fix the temporal axis and the boosts mix it. No other unit of the basis is fixed by the rotations, and both facts are read off the same element: $e_t$ is central, so a rotation cannot move it, and its complex coefficient is what a boost mixes.
3. The temporal coefficient is not invariant; the norm is. The Lorentz action preserves the biquaternion norm, $\langle\tilde U\tilde Q\tilde U^{*}\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}$, so a boost changes $Q_t$ by mixing it with the spatial coefficients, as a Lorentz transformation of a four-vector should; the interval built from the four coefficients is what stays.
4. The signs are carried by the coefficients and not by the invertibles. The norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ is a sum of four squares of the complex coefficients, with no modulus taken and no sign inserted; the temporal term enters as $Q_t^{2}$ and the spatial ones as $Q_{\imath}^{2}$, so the Lorentzian difference is carried entirely by the values of the coefficients.

The four statements are one: time is the scalar dimension — the direction of the identity, whose coefficient is the scalar part, fixed by rotations and mixed by boosts, with the action carrying the norm and the coefficients carrying the signs.

### 3. The material reading: time is imaginary

The material sector is the fixed space of the anti-Hermitian conjugation, $\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{\flat}=\tilde Q\}$, and its general element is the four-position $\tilde Q_-=i r'_t e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$, with $r'_t,r_x,r_y,r_z$ real: the temporal coefficient is purely imaginary and the three spatial coefficients real. Its norm is

$$
\langle\tilde Q_-\rangle_{\natural}=(i r'_t)^{2}+r_x^{2}+r_y^{2}+r_z^{2}=-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2},
$$

the Minkowski interval, with the minus not inserted into a metric but equal to $i^{2}$, the square of the coefficient the time direction carries. The material element is imaginary in its scalar coefficient and real in its three vector coefficients — the mirror, in this sector, of the statement that time is the scalar dimension: the sector condition forces the scalar coefficient imaginary and the vector coefficients real.

The interpretation, already recorded in *Four-Vectors and the Interval*: the three real coefficients are the directions in which a material object extends — it has a size in each, can be displaced along any, can be held, and one can move through it — while the one imaginary coefficient is the direction the object does not extend along: a body has a position in time but no size in it, it is *at* a time, not *in* time. Time is measured, by the change of the other coordinates and the rate at which things happen, but it is measured and not touched: it cannot be held, displaced along, or revisited. Measured but not touched is the material reading of the $i$ on $r'_t$. The mathematics beneath it is only the placement of one letter; whether the placement *explains* the difference between time and space is a further step, taken by the article that owns the interpretation.

### 4. The second temporal coefficient, and the mirror of the sectors

The centre carries one complex coordinate, $Q_t=q_t+i q'_t$, whose real part $q_t=h_t$ is the informational time and whose imaginary part $q'_t=r'_t$ is the material time; $h_t=ct$ with $c$ the speed of light in the medium, $c=1/\sqrt{\epsilon\mu}$. The informational sector is the fixed space of the Hermitian conjugation, $\mathbb{B}_{\Psi}=\{\tilde Q:\tilde Q^{*}=\tilde Q\}$, with element

$$
\tilde Q_+=h_t e_t+i\bigl(h'_{x}\vec e_x+h'_{y}\vec e_y+h'_{z}\vec e_z\bigr),
$$

the temporal coefficient real and the three spatial ones imaginary — exactly opposite to the material element.

| | Material $\mathbb{B}_{\Phi}$ | Informational $\mathbb{B}_{\Psi}$ |
|---|---|---|
| Temporal coefficient | $i r'_t$, imaginary | $h_t$, real |
| Spatial coefficients | $r_x,r_y,r_z$, real | $i h'_{x},i h'_{y},i h'_{z}$, imaginary |
| Biquaternion norm | $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$, inertia $(3,1)$ | $h_t^{2}-{h'_{x}}^{2}-{h'_{y}}^{2}-{h'_{z}}^{2}$, inertia $(1,3)$ |
| Hermitian form | real, $-$ the plain form | $h_t^{2}+{h'_{x}}^{2}+{h'_{y}}^{2}+{h'_{z}}^{2}$, positive definite |

The reversal of the inertia is the reversal of who carries the $i$. On the informational sector the two forms agree in sign on the temporal direction and disagree on the spatial ones, and the temporal direction is the one both forms make positive: $h_t$ is the single positive direction of the biquaternion norm and a positive direction of the Hermitian form $\langle\tilde Q_+,\tilde Q_+\rangle_{*}=\mathrm{Sc}(\tilde Q_+\tilde Q_+^{*})$.

### 5. The storage reading

The informational sector is the state space: its Hermitian elements are the observables, its positive elements normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$ are the states, the idempotents the pure states, and the normalised Hermitian form $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi}^{*})$ is the Born rule. A state is what an apparatus prepares and a measurement reads: in the plain sense, a record.

Reading: the real temporal coefficient $h_t$ is the sector's storage direction — the direction along which the record is held. The argument is the placement of the two signs. A quantity can be ordered and compared only if it is real; the operations by which information is held and read — the positive cone, the trace, the comparison of the weight of a record — are operations on a real scalar. $h_t$ is real, and its contribution to every form of the sector is positive: the one direction that can be added up without cancellation, the one the positive cone includes on the same side as the state. The material time is imaginary, and its contribution to the material norm is negative: the direction that subtracts. The framework therefore places the recoverable quantity on the real time and the irrecoverable one on the imaginary time. Read in the two hands of the clock, the quarter turn of the central imaginary carries the record to the elapsed side, where it can no longer be held, and the elapsed time to the record side, where it appears as the phase of a state.

The reading is a physical interpretation of the algebraic placement, not a derivation of memory from the algebra; it is the same kind of step as the material reading of the imaginary coefficient.

## What the Reading Does Not Claim

- It does not claim that the informational sector is observed; the physical realisation of $\mathbb{B}_{\Psi}$ is the standing hypothesis of *Introduction to the Biquaternion Universe*, and this article inherits it.
- It does not claim that a memory is a coordinate: no particular psychological or biological memory is identified with $h_t$, and no dynamics by which a record is written or read is offered.
- It does not claim an arrow of time: the exchange supplies a reference and a period, neither an arrow nor a rate, and the storage reading does not repair that.
- It does not claim that the material time is unreal: it is a coordinate of the algebra, it enters the interval, and the framework's physics is written on it; its being imaginary is a statement about algebraic character, not existence.

## Object and Reading

The invariant is the norm of the four coefficients; the reading is which coefficient is called time, and what its imaginary or real character is taken to mean. The article keeps the two apart: the algebra fixes where the real and imaginary coefficients sit, and the readings say what the placement is worth.

## Five-Sentence Summary

1. The temporal unit is the identity of the biquaternion algebra, fixed by the quaternion, complex and Hermitian conjugations and by every rotation, while the boosts carry it into the informational sector.
2. The temporal direction is therefore the scalar direction — the real line in the centre — so the scalar part of an element is its temporal coefficient, the norm is what the Lorentz action preserves, and the signs are carried by the coefficients.
3. On the material sector the temporal coefficient is $i r'_t$, and its square is the minus of the Minkowski interval, so time is measured but not touched.
4. On the informational sector the temporal coefficient is the real $h_t$, the single positive direction of that sector's norm and a positive direction of its probability form, and it is read as the sector's storage direction.
5. The storage reading inherits the informational-sector hypothesis, adds no dynamics, claims no arrow, and does not deny the reality of material time.

## One-Sentence Version

Because the temporal unit is the identity and therefore the scalar direction of the algebra, time appears as an imaginary coefficient on the material sector, where it is measured but not touched, and as a real coefficient on the informational sector, which the article reads as the direction in which records are held.

## What This Simplification Omits

- The detailed proofs that the conjugations fix $e_t$ and that rotations and boosts act on it as stated.
- The full algebra of the complex time sector and the six-subspace classification.
- The clock reading of the sector exchange (the quarter turn, the reference and the period) beyond its use in the storage argument.
- The three physical readings with their boundaries, the Summary of Notation and the Further Reading.

All quantitative claims are kept: the three properties, the two inertia patterns $(3,1)$ and $(1,3)$, the four-square norm, the positive-definite Hermitian form, and $h_t=ct$ with $c=1/\sqrt{\epsilon\mu}$.
