# __The Bracket from the Green Functions: Peierls on Three Carriers__

----> <a href="../articles_physics_simplified/the-bracket-from-the-green-functions-peierls-on-three-carriers_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The classical bracket of the model is constructed from the **Green functions**: it is the difference between the retarded and the advanced solutions of the linearised field equation, and for a conjugate pair it equals a delta function at equal times. This construction — Peierls's — is the one the corpus uses, and it is the last object in the category that is *derived* rather than imported.

**Why not the Poisson bracket.** The Poisson bracket is defined from a Legendre transform, and 1.3 showed that two of the three carriers have singular transforms. A construction that requires an invertible transform cannot be the model's bracket. The Peierls bracket requires only that the field equation have retarded and advanced Green functions, and all three carriers have them.

**Why derive the bracket at all.** Because the promotion of 2.3 needs something to promote. The substitution $\{\,,\,\}\to\frac{1}{i\hbar}[\,,\,]$ is a map from a classical bracket to a commutator, and the bracket it maps must be the model's bracket. If the bracket were imported from the Poisson structure of a different theory, the promotion would be promoting the wrong object.

**What the construction is not.** It is not a derivation of quantum mechanics. It produces a classical bracket, and the bracket's relation to a commutator is an empirical input that 2.3 states as a postulate. This article stops at the bracket.

**Standing.** The linearised field equations around a fixed background, with the corpus's retarded and advanced boundary conditions. The three carriers' Green functions are taken from the corpus's free-field articles; what this article adds is the bracket built from them.

## The Construction

**The defining property.** For a field equation $\mathcal{E}[\phi]=0$, the retarded Green function $G_R$ and the advanced Green function $G_A$ satisfy

$$
\mathcal{E}[G_R]=\delta^{(4)}(r-r'),\qquad G_R=0\ \text{for }t<t' ,
$$
$$
\mathcal{E}[G_A]=\delta^{(4)}(r-r'),\qquad G_A=0\ \text{for }t>t' .
$$

**The Peierls bracket.** For two functionals $F,G$ of the field,

$$
\{F,G\}=\int\mathrm{d}^{4}r\,\mathrm{d}^{4}r'\;\frac{\delta F}{\delta\phi(r)}\,G(r,r')\,\frac{\delta G}{\delta\phi(r')},
\qquad G\equiv G_R-G_A ,
$$

where $G$ is the **commutator function** — the difference of the two Green functions. The bracket is antisymmetric because $G$ is, and it satisfies the Jacobi identity because $G$ does.

**Why the difference and not either one.** $G_R$ alone is not antisymmetric; $G_A$ is its transpose on the retarded/advanced swap. The difference is the antisymmetric combination, and it is the combination that vanishes for spacelike separations — which is the statement that the bracket is local in the classical sense.

**The equal-time limit.** For a conjugate pair $(\phi,\pi)$ the bracket reduces to

$$
\{\phi(t,\vec r),\pi(t,\vec r')\}=\delta^{(3)}(\vec r-\vec r') ,
$$

which is the statement that $G$'s time derivative at equal times is a delta function. That limit is the bridge between the covariant construction and the canonical bracket 1.3 computed.

## The Scalar, Worked

**The equation.** $(\Box+4\pi^{2}\nu_0^{2})\,\tilde\Xi=0$. Its commutator function is the standard one:

$$
\Delta(r-r')=\int\frac{\mathrm{d}^{3}k}{(2\pi)^{3}}\frac{1}{2\omega_k}\Bigl(e^{-ik\cdot(r-r')}-e^{+ik\cdot(r-r')}\Bigr)\Big|_{\text{on shell}},
$$

with $\omega_k=\sqrt{\vec k^{2}+4\pi^2\nu_0^2}\,c$.

**The equal-time bracket.** Using $\partial_t\Delta|_{t=t'}=\delta^{(3)}$, one gets

$$
\{\tilde\Xi(t,\vec r),\dot{\tilde\Xi}^{\natural}(t,\vec r')\}=\delta^{(3)}(\vec r-\vec r'),
$$

which is the canonical bracket the scalar's regular Legendre transform would have given. The two constructions agree, and that agreement is the scalar's check.

**Why the check matters.** It shows that the Peierls bracket is not a different bracket from the canonical one where the canonical one exists. It is an extension of it to the cases where the canonical one does not exist, and the scalar is the case where both exist and must agree.

## The Photon

**The equation and the gauge.** $\Box\tilde A-\tilde\nabla(\tilde\nabla^{\natural}\tilde A)=0$. The Green function is gauge-dependent: it depends on the choice of $\xi$, and the dependence is a pure gauge term. The bracket, however, is gauge-independent, because the gauge term's contribution to $G_R-G_A$ is a gradient of a delta function that the conservation of the currents kills.

**The bracket on the physical fields.** On the transverse components,

$$
\{A_i(t,\vec r),E_j(t,\vec r')\}=\delta_{ij}^{\perp}\,\delta^{(3)}(\vec r-\vec r'),
$$

with $\delta^{\perp}$ the transverse projector. The longitudinal part is absent, because it is a gauge orbit, and the bracket's transversality is the covariant statement of 1.3's constraint count.

**Why the photon's bracket exists at all.** Because the retarded and advanced Green functions exist for the wave operator even though the Legendre transform is singular. The singularity of the transform is a statement about the *canonical* construction; the Green functions do not need the transform, and that is exactly why the Peierls construction is the right one for this carrier.

## The Fermion

**The equation.** $(i\slashed\partial-m_{1/2}c)\psi=0$. The Green function is $S(r-r')=(i\slashed\partial+m_{1/2}c)\Delta(r-r')$, the Dirac propagator built from the scalar commutator function.

**The bracket.** For the fermion the Peierls construction produces an *anticommutator's* classical shadow only if the Dirac bracket of 2.2 has already replaced the Poisson bracket; the raw Peierls bracket of two Grassmann fields is symmetric rather than antisymmetric, and its sign is the sign of the second-class matrix. So the fermion's bracket is not the Peierls bracket alone: it is the Peierls bracket composed with the Dirac projection.

**Why the composition is needed.** The Peierls construction assumes an invertible linearised equation. The fermion's first-order equation is not invertible in the canonical sense — its "momenta" are the fields themselves — and the composition with the Dirac bracket is what restores a consistent bracket. 2.2 does the composition; this article records that the Green functions it needs are the Dirac propagator's.

**What survives.** The covariant structure survives: the fermion's bracket is built from $S(r-r')$, and the equal-time limit is a delta function times $\gamma^{0}$. The sign is the only thing the Dirac bracket adds, and it is the whole difference between the two statistics.

## What the Bracket Is Good For

**The algebra of observables.** The bracket is the classical algebra: it gives the Poisson structure that the promotion deforms. Every statement about conserved charges, about the algebra of the currents, and about the classical $r$-matrix is a statement about this bracket.

**The canonical bracket as a special case.** Where the Legendre transform is invertible, the Peierls bracket equals the canonical one — the scalar's worked example is the proof. Where it is not, the Peierls bracket is defined and the canonical one is not, which is the photon's and the fermion's situation.

**What the bracket does not give.** It does not give the Hilbert space, the operators, or the vacuum. It gives the algebra that promotion will represent, and the representation is a separate step. 2.4's ledger is explicit about that separation.

## The Derivation, Step by Step

**Step one: define the Peierls bracket.** For two observables $F$ and $G$, the bracket is the change in $G$ caused by a source coupled to $F$, evaluated at the source's switched-off limit, minus the change caused by an advanced source. The definition is covariant, because it uses the retarded and advanced Green functions and no equal-time surface.

**Step two: compute the Green functions.** The photon's retarded Green function is the inverse of the wave operator with retarded boundary conditions; the fermion's is the inverse of the Dirac operator; the scalar's is the inverse of the Klein–Gordon operator. Each is a distribution supported inside the light cone.

**Step three: form the bracket.** The bracket is the difference of the retarded and advanced responses, which is the *commutator* Green function — the Pauli–Jordan function. The bracket's value is that function smeared against the two observables' supports.

**Step four: check the equal-time limit.** Setting the two times equal gives the canonical bracket of 2.1, and the check is the statement that the covariant bracket reduces to the canonical one. The reduction is the article's consistency condition.

**Step五: check the constraints.** On the constrained carriers the Peierls bracket's equal-time limit is the Dirac bracket, because the retarded and advanced responses must respect the constraints. The covariant bracket and the constrained bracket agree, and 2.2's construction is the canonical face of the same object.

**Step six: note the advantages.** The Peierls bracket needs no gauge fixing, no equal-time surface and no constraint analysis. It is the covariant definition, and the canonical constructions are its special cases.

**Why the article is placed before the Dirac bracket.** Because the covariant bracket is the general object and the Dirac bracket is its constrained special case. A reader who has the Peierls bracket has the reason the Dirac bracket's construction is not arbitrary: it is what the covariant bracket becomes when the constraints are imposed.

## Objections

**"Why not just use the canonical bracket?"** Because the canonical bracket needs a preferred time and a gauge choice, and neither is intrinsic. The Peierls bracket is the intrinsic object, and the canonical one is a coordinate expression of it.

**"Does the Peierls bracket know about the constraints?"** Yes, through the Green functions' boundary conditions on the constraint surface. The bracket's definition is constraint-aware, and the Dirac bracket's projector is the canonical form of that awareness.

**"Is the bracket's covariance a physical statement?"** It is the statement that the bracket is defined without a frame. A frame-dependent bracket would make the theory's symmetry obscure; the covariant one makes it manifest.

**"What about the fermion's anticommutator?"** The Peierls bracket of two Grassmann observables is symmetric, and its promotion is the anticommutator. The covariance does not change the statistics; the Grassmann nature does, and 2.2's chain is the same chain.

**"Why are the Green functions the right objects?"** Because they are the inverses of the equations of motion, and the equations of motion are what the bracket is a bracket *on*. The Green functions encode the dynamics, and the bracket is the dynamics' antisymmetric part.

## Against the Display

**The display's brackets.** The Standard Model's canonical brackets are the same constructions applied to more fields, and the covariant (Peierls) bracket is standard in the algebraic quantum field theory literature. The model's contribution is not the bracket but its *application* to three carriers with one charge.

**What the display adds.** The non-abelian constraint algebra, the ghosts and the BRST cohomology. The model's abelian bracket needs none of them, and the absence is the simplification that makes the three-carrier computation tractable.

**Why the comparison matters.** Because it locates the model's difficulty: not the bracket, which is standard, but the constraint structure's interaction with the promotion. The article's next step (2.2) is where the model's own content begins.

## Summary

The bracket is the retarded-minus-advanced Green function. It exists for all three carriers, it agrees with the canonical bracket where the canonical bracket exists, and it is the object 2.3 promotes. The photon's bracket is transverse, the fermion's needs the Dirac composition, and the scalar's is the calibration that shows the construction is the right extension.

## Summary of Notation

| symbol | meaning |
|---|---|
| $G_R$, $G_A$ | retarded and advanced Green functions |
| $G=G_R-G_A$ | the commutator function, the Peierls kernel |
| $\Delta$ | the scalar commutator function |
| $S$ | the Dirac propagator |
| $\delta^{\perp}_{ij}$ | the transverse projector |
| $\{\,,\,\}$ | the Peierls bracket |

## Further Reading

- *The Dirac Bracket on the Constrained Carriers: What the Constraint Removes*, the composition the fermion needs.
- *The Promotion: One Substitution, Two Statistics*, what happens to the bracket next.
- *The Propagator Table and the Gauge Parameter*, the Green functions in their own article.
- *The Constraints of the Three Carriers*, why the canonical construction fails and this one does not.
