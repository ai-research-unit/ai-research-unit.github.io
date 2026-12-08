# __The Chain of the Case With No Force: Three Gaussians and One Yukawa Determinant__

----> <a href="../articles_physics_simplified/the-chain-of-the-case-with-no-force_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The generating functional of the parent collects every carrier into one integral. What does that integral become at $g_{4}=0$?

**The answer.**

$$
\boxed{\;Z=\bigl[Z_{\mathrm{conn}}\bigr]^{15}\;Z_{\mathrm{ghost}}^{15}\int\mathcal D\Xi\;e^{\,i\!\int\mathcal L_{\Xi}}\;\det M(\Xi),\qquad M(\Xi)=\mathbf{D}_{\partial}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1 .\;}
$$

**Two statements.** The kernel is block diagonal, because no admissible two-point structure pairs two different carriers, so each Gaussian integrates out separately and leaves a constant or a determinant. And the gauge sector leaves *only* a constant: the connection determinant is transverse-field normalisation and the ghost determinant is $\det\Box$, both field-independent, so neither contributes a functional of $\Xi$.

**The scope.** Above $M_{\mathrm{VR}}$, at $g_{4}=0$, with sources for the quartet, the eight and the fifteen. The parent's construction is [the generating-functional article](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html)'s; this article performs the three Gaussian integrals and states what survives.

**Position.** The chain stage of *Biquaternion Universe Primordial Model Force-Free*, after the promotion. It produces the object the regulator and the effective theory regulate and Legendre-transform.

## The Block-Diagonal Kernel

The quadratic part of the action is a sum over carriers, and no term mixes two of them.

| block | quadratic object | integrates to |
| --- | --- | --- |
| fifteen connections | $\tfrac14\sum_{a}F_{a}^{2}$ plus the fixing | $[Z_{\mathrm{conn}}]^{15}$, a constant |
| fifteen ghosts | $\sum_{a}\bar c_{a}\Box c_{a}$ | $\det(\Box)^{15}$, a constant |
| eight Weyl fields | $\bar\xi\,\mathbf{D}_{\partial}xi+\bar\xi\,\mathbb M(\Xi)\xi$ | $\det M(\Xi)$ |
| scalar | $\tfrac12\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}(\partial_{\imath}\Xi)^{2}-V(\Xi)$ | kept as an integral |

**Why the kernel is block diagonal.** A two-point structure pairs two fields, and the census admits no structure that pairs a connection with a fermion, a connection with a scalar, or a fermion with a scalar at two points. The mixing terms that a broken phase would carry — the $A$–$\Xi$ mixing that gives a vector its mass, for instance — are absent, and their absence is the same fact as the no-Proca result read at the level of the quadratic form rather than at the level of a mass term.

**The consequence.** Three Gaussian integrals can be done independently, and two of them produce no functional dependence at all.

## The Gauge Sector Leaves a Constant

The connection integral is the free transverse-field Gaussian.

$$
Z_{\mathrm{conn}}=\int\mathcal DA\;e^{\,i\!\int\bigl(\tfrac14\sum_{a}F_{a}^{2}-\tfrac{1}{2\zeta}(\partial\!\cdot\!A_{a})^{2}\bigr)}
=\bigl[\det{}^{1/2}(-\Box)\bigr]^{-2}_{\text{transverse}}\times\text{(gauge volume)} .
$$

**What it depends on.** Nothing that the case's later articles integrate over. It is a number — formally divergent, and that divergence is the vacuum energy's, treated in the regulator article — and it multiplies every correlator by the same factor.

**The gauge volume.** The fixing's orbit integral is a constant and cancels in normalised quantities; $\zeta$ drops out of the transverse determinant's physical part. The ghost determinant $\det(\Box)^{15}$ cancels the longitudinal overcount, and the two together leave the transverse count of thirty modes with no dependence on the case's fields.

**The honest statement.** The gauge sector's contribution to $Z$ is a constant times the measure's normalisation, and one should not say it "does nothing" — it does the bookkeeping, and the bookkeeping is what makes the thirty-mode count right. What it does *not* do is contribute a functional of $\Xi$ or $\xi$.

## The Yukawa Determinant

The fermion integral is exact, because the fermions appear only quadratically.

$$
\int\mathcal D\xi\,\mathcal D\bar\xi\;e^{\,i\!\int\bar\xi\,M(\Xi)\xi}=\det M(\Xi),
\qquad M(\Xi)=\mathbf{D}_{\partial}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1 .
$$

**Four properties of $M(\Xi)$, and each is a statement about the case.**

- **It is linear in $\Xi$** and has no constant part. There is no bare mass, so $M$ vanishes at $\Xi=0$ and the fermions are massless in the vacuum.
- **It splits $15+1$ exactly**, because $\Xi=\Xi_{0}+\tfrac14(\operatorname{tr}\Xi)\mathbb{1}$ and the two Yukawa structures are one on the traceless part and one on the trace. That split is why the block carries two constants and not one.
- **It closes only for constant backgrounds.** A background $\Xi(x)$ makes $M$ a differential operator whose determinant is not the exponential of a local functional without the derivative expansion; the exact statement is the fermion determinant as a whole.
- **Its $\gamma$-trace structure is the corpus's**, and the $\mathbf{D}_{\partial}$ part contributes the free Weyl determinant that the case's fermion sector would have had with $y=y'=0$.

**Why this is the one object the chain does not reduce.** Every other carrier's integral has produced a constant. The Yukawa determinant cannot: it depends on $\Xi$, and it is the whole of the coupling between the fermions and the scalar. It is the case's only nontrivial functional and the subject of the next three articles.

**The exactness claim, and its limit.** The fermion integral is exact *for a prescribed $\Xi$*. It is not a solution of the coupled problem: the $\Xi$ integral that remains has the determinant as its weight, and integrating $\Xi$ exactly is not possible. What is exact is the reduction, not the answer.

## What the Functional Is

$$
Z[J_{\Xi},J_{\xi}]=\bigl[Z_{\mathrm{conn}}\bigr]^{15}\det(\Box)^{15}\int\mathcal D\Xi\;e^{\,i\!\int\bigl(\mathcal L_{\Xi}+J_{\Xi}\Xi\bigr)}\;\det M(\Xi)\,e^{\,i\!\int J_{\xi}\xi} .
$$

**The sources.** The fifteen connection sources do not reach the other two carriers, because their Gaussian has already been done; only the scalar and fermion sources survive in the integral. That is the parent's source structure read at the value, and it is why the case's functional has two source arguments and not three.

**The three Gaussians and the one determinant.** The title's count is the article's result: three quadratic integrals done (connections, ghosts, fermions), one left as an integral (the scalar), and one determinant that is the case's physics (the Yukawa).

**What the chain does not contain.** No gauge loop, because the gauge Gaussian is a constant. No fermion loop beyond $\det M$, because the fermions are quadratic — this is exact and not a one-loop truncation of the fermion sector. And no mixed diagram, because nothing mixes the carriers.

## The Boundary

**This is a chain, not a solution.** The functional is written; it is not evaluated. The evaluation is the effective theory's, and it is a loop expansion in the matter sector with the gauge sector already integrated out exactly.

**The determinant is where the case's difficulty lives.** A reader who expects the case to be "easy because the gauge sector is gone" will find that the difficulty has moved, not vanished: the Yukawa determinant of a sixteen-component matrix-valued mass is the case's one hard object, and it is hard for exactly the reason the parent's is.

**What the chain refuses.** It refuses to call the gauge sector "integrated out to nothing": the constant is a normalisation and the normalisation is needed. And it refuses to present $\det M(\Xi)$ as a one-loop object: for the fermions it is exact, and calling it one-loop would understate what has been done.

## The Sources, Carrier by Carrier

The functional's sources are worth listing, because their number is itself a result.

| carrier | source | what it couples to | what it does at the value |
| --- | --- | --- | --- |
| fifteen connections | $J_{a,\imath}$ | the current, which is zero here | yes, and probes nothing |
| fifteen ghosts | $\bar\eta_{a},\eta_{a}$ | the ghost number | yes, and the Gaussian is a constant |
| eight Weyl fields | $\bar\zeta_{i},\zeta_{i}$ | the fermion bilinear | yes, and it is the article's content |
| scalar matrix | $J_{\Xi}$ | the sixteen real components | yes, and it is the remaining integral |

**Why the connection source does not reach the rest.** The connection's Gaussian is done first, and a source that couples only to $A_{a,\imath}$ produces a completed square whose remainder is $\tfrac12 J\,G\,J$ with $G$ the free propagator. That remainder is a functional of $J$ alone and of no other carrier, so the connection source decouples from the scalar and fermion integrals. A reader who expects a three-source functional at the value has counted the carriers and not the coupling.

**Why the ghost source is kept.** Because the measure's normalisation is a statement about correlation functions of ghosts, and a reader who deletes the source deletes the bookkeeping that says the longitudinal modes are removed. It is the same reason the ghosts are kept at all.

## The Determinant as a Heat-Kernel Series

The Yukawa determinant is an object, and the article's later uses of it are best read against its expansion.

$$
\ln\det M(\Xi)=-\int_{0}^{\infty}\frac{ds}{s}\,\operatorname{Tr}\,e^{-sM^{\dagger}M},
$$

and the proper-time integral's divergences sit in the small-$s$ behaviour of the trace, which is the heat kernel's Seeley–DeWitt series:

$$
\operatorname{Tr}e^{-sM^{\dagger}M}\sim\frac{1}{(4\pi s)^{2}}\sum_{n\ge0}s^{n}\,a_{n}(\Xi).
$$

**The two coefficients that matter.** $a_{0}$ is the volume times the multiplicity — sixteen, the number of fermion states — and it produces the quartic divergence that is the vacuum energy. $a_{2}$ contains the field-dependent terms, and for a fermion mass matrix linear in $\Xi$ it is where the $\rho^{4}\ln(\rho^{2}/\mu^{2})$ term of the effective potential comes from. So the regulator's two objects are not two computations: they are $a_{0}$ and $a_{2}$ of one expansion.

**The odd coefficients vanish.** For a Dirac-type operator the series has only even powers when the background is constant, because $M^{\dagger}M$ is a second-order operator with no first-order term. That is why the case's one-loop potential has one logarithm and not a series of them.

**What the expansion is not.** It is not exact. For a varying $\Xi$ the series is asymptotic, and $\ln\det M$ is not the integral of a local density. The exact statement is the determinant; the series is how its divergences and its leading field dependence are read. The article states the determinant exactly and the series as the reading, and keeps the two apart.

## The Three Limits of the Determinant

The determinant behaves differently in three regimes, and the article's later sections use all three.

**The vacuum, $\Xi=0$.** $M(0)=\mathbf{D}_{\partial}$, so $\det M(0)$ is the free Weyl determinant for sixteen states. This is the limit in which the fermions are massless and the case has no Yukawa physics at all: the determinant is a constant times the free one.

**A constant background, $\Xi=\Xi_{0}$.** $M$ is a constant matrix plus $\mathbf{D}_{\partial}$, and the determinant is computable by the constant-field methods — the eigenvalues of $M$ give the masses. This is the limit the effective potential uses, and it is exact for the potential because the potential is defined on constant backgrounds.

**A slowly varying background.** The derivative expansion applies, the leading term is the constant-background result, and the corrections are the Seeley–DeWitt coefficients with derivatives. This is the limit in which the effective action's tower above dimension four appears.

**What the three limits share.** All three are the same determinant, and none of them is an approximation of the others: the vacuum and the constant background are exact evaluations, and the derivative expansion is a truncation of the third. A reader who takes the potential for the whole determinant has confused the second limit with the object.

## What the Chain Does Not Integrate

**The scalar integral.** $\int\mathcal D\Xi\,e^{i\int\mathcal L_{\Xi}}\det M(\Xi)$ is not done, and cannot be done in closed form. The chain's work is to reduce the four carrier integrals to one, and the one it leaves is the theory's actual problem.

**Why the reduction is still worth having.** Because it isolates the difficulty. Before the reduction, four integrals and their couplings; after it, one integral with one weight, and the weight is a determinant whose properties are known. A reader who wants to compute something in the case — the effective potential, the decay rate, the running — needs exactly this form of the problem and not the four-integral form.

**What would be needed to go further.** A saddle-point evaluation of the $\Xi$ integral, which is legitimate where $\mathcal L_{\Xi}$ is large compared with the determinant's variation, and which is the mean-field corner the particular-cases article reads. The case does not take that step here, because the step is an approximation and the chain is exact.

## Checks

1. The kernel is block diagonal; no admissible two-point structure pairs two carriers.
2. The connection Gaussian is a constant, and the ghost determinant is $\det(\Box)^{15}$.
3. The gauge volume cancels; $\zeta$ drops out of physical quantities.
4. The fermion integral is exact for prescribed $\Xi$ and gives $\det M(\Xi)$.
5. $M(\Xi)$ is linear, vanishes at $\Xi=0$, and splits $15+1$.
6. $M$ closes as a local functional only for constant backgrounds.
7. Only the scalar and fermion sources survive in the remaining integral.
8. Three Gaussians are done and one integral remains.
9. No gauge loop and no mixed diagram appear.
10. The fermion determinant is exact and is not a one-loop truncation.
11. The connection source's remainder is a functional of that source alone, so it decouples from the other integrals.
12. The vacuum energy and the one-loop potential are $a_{0}$ and $a_{2}$ of one heat-kernel expansion.
13. Only even Seeley–DeWitt coefficients appear for a constant background.
14. The determinant's three limits — vacuum, constant background, derivative expansion — are one object, two of them exact.
15. The scalar integral is not done, and the article says so.

## Summary

The chain of the case is three Gaussians and one determinant. The connections and the ghosts integrate out to constants — the transverse normalisation, the gauge volume, $\det\Box$ — and the fermions integrate out exactly to $\det M(\Xi)$, the case's only nontrivial functional. The scalar integral remains, weighted by that determinant, and the functional's sources reduce to the scalar's and the fermion's because the connection sources have nowhere to go. The gauge sector is a normalisation and not a physics; the Yukawa determinant is the physics and not a normalisation, and it is the case's one hard object. Its divergences are read from one heat-kernel expansion — $a_{0}$ for the vacuum energy, $a_{2}$ for the potential — and its three limits, the vacuum, the constant background and the derivative expansion, are one determinant seen three ways, two of them exactly.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Z_{\mathrm{conn}}$ | the transverse connection Gaussian, a constant |
| $M(\Xi)$ | $\mathbf{D}_{\partial}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1$, the fermion operator |
| $\det M(\Xi)$ | the exact fermion determinant for prescribed $\Xi$ |
| $J_{\Xi},J_{\xi}$ | the surviving sources |

## Further Reading

- [The Generating Functional of the Primordial Model](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html). The construction this article reduces.
- [The Promotion of the Case With No Force](the-promotion-of-the-case-with-no-force.html). The measures and determinants used here.
- [The Effective Theory of the Case With No Force](the-effective-theory-of-the-case-with-no-force.html). What is done with the determinant.
- [Biquaternion Universe Primordial Model Force-Free](../physics.html). The category.
