# __Spin 1: The Vector Carrier, Its Action and Its Three States__

----> <a href="../articles_physics_simplified/spin-1-the-vector-carrier-its-action-and-its-three-states_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The spin-one carrier is the real vector part

$$
\mathfrak{k}=\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z,
$$

of dimension $3$, acted on by conjugation, and its closure is the material sector $\mathbb{B}_{\Phi}=\mathbb{R}(ie_t)\oplus\mathfrak{k}$, of dimension $4$. The carrier is canonical: no idempotent, no axis and no frame is needed to name it. The algebra's non-commutativity is located exactly on $\mathfrak{k}$: the commutator of two vector elements is a vector element, while the product of two is not, and the three failures are the three squares. The adjoint action of a rotor rotates $\mathfrak{k}$ with weights $+1$, $0$, $-1$, so the carrier has three states, and the third polarization of a massive vector is one of its dimensions rather than an extra ingredient.

**What the article does.** It states the carrier, its action, its closure, the non-commutativity, the adjoint weights and the three states. It keeps the carrier apart from its closure and states what the generic model fixes and what it leaves to a sector. It does not choose a group, a mass, an action or a coupling, and it does not classify particles. The group's acceptance is a separate filter, stated in [What a Group Can Accept](what-a-group-can-accept-a-carrier-must-transform-in-a-representation.html); the roster that fixes the three carriers is [The Carrier Roster](the-carrier-roster-three-spins-and-no-fourth.html); the order in which the three carriers are read is [Particle Spins in the Biquaternion Algebra](particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.html).

**The scope.** The article is at no rung and at no group. It states the carrier that every sector draws from, before any sector says whether it accepts a vector.

## The Carrier and Its Closure

The carrier and its closure are two different objects:

| object | set | real dimension | spin | action |
|---|---|---:|---:|---|
| the carrier | $\mathfrak{k}=\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z$ | $3$ | $1$ | conjugation, $\tilde Q\mapsto\tilde g\tilde Q\tilde g^{-1}$ |
| its closure | $\mathbb{B}_{\Phi}=\mathbb{R}(ie_t)\oplus\mathfrak{k}$ | $4$ | — | the material sector |

The dimension $3$ is the carrier's representation-space dimension, and it is the number that satisfies $2s+1=\dim_{\mathbb{R}}$ at $s=1$. The closure is the smallest real subspace containing $\mathfrak{k}$ that is stable under the whole Lorentz group, and it is not the carrier: $\mathbb{B}_{\Phi}$ carries the central direction $ie_t$ as well as the three vector directions, and the central direction is the temporal slot of the material sector, not a fourth vector state. A statement about the carrier and a statement about its closure are different statements, and the distinction is the one the roster's table preserves.

The action is conjugation, and it is not the action on the line or on the plane. The line has the trivial action; the plane has left multiplication by the circle about its own axis; the vector part has conjugation by the whole rotor. The three carriers are three different carriers because the actions are three different actions, not because the subspaces have three different dimensions. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## The Algebra Fails to Commute Exactly Here

Two vector units do not commute:

$$
[\vec e_x,\vec e_y]=2\vec e_z .
$$

The commutator of any two elements of $\mathfrak{k}$ is again an element of $\mathfrak{k}$; this is the statement that $\mathfrak{k}$ is a Lie algebra under the bracket. The product is not closed: the three squares

$$
\vec e_x^{2}=\vec e_y^{2}=\vec e_z^{2}=-e_t
$$

land on the Hermitian scalar and not on the vector part, while the six other products stay inside. So $\mathfrak{k}$ is a Lie algebra that is not an associative subalgebra, and the three failures are the three squares.

This is where the algebra's non-commutativity lives, and nowhere else. The centre commutes with everything, so $[q_t e_t,\tilde Q]=0$ for every element $\tilde Q$; no failure of commutativity is located there. An algebra with no vector part is the centre, commutative by definition and with nothing to rotate. The vector part is not a piece of the algebra that happens to be three-dimensional; it is the piece that makes the algebra non-commutative, and the non-commutativity is what the framework reads as a connection.

## The Adjoint Action and the Three States

**The transformation law.** A unit rotor $\tilde u=\cos\frac{\theta}{2}e_t+\sin\frac{\theta}{2}\vec u$ acts on the material sector by conjugation,

$$
\tilde R_{\Phi}\;\longmapsto\;\tilde u\,\tilde R_{\Phi}\,\tilde u^{*},
$$

and on the vector part this is a rotation. Three numbers fix that statement, all checked on the matrix of the map in the basis $(\vec e_x,\vec e_y,\vec e_z)$: the trace is $1+2\cos\theta$, the determinant is $1$, and the axis $\vec u$ is fixed. The spectrum is therefore $1$, $e^{i\theta}$, $e^{-i\theta}$ — weights $+1$, $0$, $-1$ — and the carrier is spin one with its three states.

The generators are the same three units. The inner derivation $\mathrm{ad}_{\vec e_z}(v)=[\vec e_z,v]$ acts on the complexified vector part with eigenvalues $-2i$ on $\vec e_x+i\vec e_y$, $+2i$ on $\vec e_x-i\vec e_y$ and $0$ on $\vec e_z$, so the one-parameter group it generates is the rotation above. The algebra does not need an imported representation of $\mathrm{SU}(2)$: it contains three elements whose brackets are the rotation algebra, and the factor of two in that bracket is exactly the half angle carried by the rotor.

**Nothing is chosen.** No idempotent, no axis, no basis and no frame enters the definition of $\mathfrak{k}$. Every rotor produces another rotation of the same subspace, and the subspace is the same subspace in each frame. That is the precise sense in which the vector part is canonical: it is $\mathfrak{k}$ in every frame, and a statement about it is a statement about the algebra.

**Why three matters.** The dimension is $2\cdot 1+1$. A massive vector has three independent polarization directions, and the corpus does not add the third by hand: it is the number of dimensions the carrier has. The companion article on the third polarization reads the same fact from the field strength, where the longitudinal mode is the one the self-dual split cannot reach. The third state is a dimension of the carrier, and a carrier that had two dimensions could not have it.

## What the Generic Model Fixes and What It Does Not

The generic model fixes the carrier, its dimension, its action, its closure and its three states. It does not fix four things:

- **The group.** A group may accept the vector or decline it; the acceptance is a representation-theoretic fact about the group, and the electromagnetic sector's roster is spin one alone for reasons of its group, not of the carrier.
- **The action.** A dimension-three carrier can be a Proca field, a Maxwell field or a connection; the carrier says *vector*, not *which vector action*.
- **The mass.** Whether the vector is massive is a question about which terms invariance admits, and the Proca mass is an input, not a carrier statement.
- **The coupling.** A carrier is a carrier whether or not it is gauged; the free vector action is the roster used without a group.

The absence of a fourth carrier is a statement about the roster, not about this article. The tensor products of the three carriers return the three carriers and, beyond them, only the symmetric square of the vector carrier, where a spin-two composite lives; spin $\tfrac32$ is not in the list. A composite is not a carrier, and the graviton's symmetric square is the count being used correctly rather than a counter-example.

## The Sector Reading

The vector carrier read as a field is the connection. In the Primordial Model the fifteen connections are the fill of this carrier at the group $\mathrm{SU}(4)$; above $M_{\mathrm{VR}}$ all fifteen are massless because the adjoint representation accepts the vector carrier. The model's specific counts, its mass matrix and its gauge self-couplings are the Primordial category's work; this article states only the carrier they fill.

The same carrier supplies the vector bosons of every other sector, and the same three states. The sector differences are in the group's acceptance and in the mass and coupling terms, not in the carrier's dimension or action.

## Summary

The spin-one carrier is the real vector part $\mathfrak{k}$, of dimension $3$, acted on by conjugation, with closure the material sector $\mathbb{B}_{\Phi}$, of dimension $4$. The algebra's non-commutativity is located exactly on $\mathfrak{k}$; the commutator closes and the product fails on the three squares. The adjoint action rotates $\mathfrak{k}$ with weights $+1$, $0$, $-1$, so the carrier has three states. The generic model fixes the carrier and not the group, the action, the mass or the coupling; a sector decides whether it accepts a vector.

## Further Reading

- [The Carrier Roster: Three Spins and No Fourth](the-carrier-roster-three-spins-and-no-fourth.html). The roster and the no-fourth argument.
- [Particle Spins in the Biquaternion Algebra: Three Carriers, Their Meaning and Their Order](particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.html). The order of the three carriers and the particle reading.
- [The Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html). The carrier's definition in *Biquaternion Universe Relativity*.
- [The Counts of the Fifteen](the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators.html) and [Construction of the AXF Matrices of the Fifteen Generators](construction-of-the-axf-matrices-of-the-fifteen-generators.html). The Primordial fill of the vector carrier.
- [The Covariant Derivative Pieces Above $M_{\mathrm{VR}}$](the-covariant-derivative-pieces-above-m-c-fifteen-a-xi-xi-and-one-hundred-and-twenty-aa-xi-xi.html) and [The Gauge Self-Couplings Above $M_{\mathrm{VR}}$](the-gauge-self-couplings-above-m-c-aaa-aaaa-and-the-eighty-brackets.html). The vector carrier in the Primordial density.
