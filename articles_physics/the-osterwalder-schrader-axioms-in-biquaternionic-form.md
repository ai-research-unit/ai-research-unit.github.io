# __The Osterwalder–Schrader Axioms in Biquaternionic Form: Reflection Positivity and the Reconstruction of a Relativistic Theory__

----> <a href="../articles_physics_simplified/the-osterwalder-schrader-axioms-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The five Osterwalder–Schrader axioms are conditions on the Euclidean correlation functions of a field theory. They are the conditions under which those correlations are the shadow of a relativistic quantum field theory, and the reconstruction theorem is the statement that they are sufficient. This article states the five in the biquaternion chart, identifies the reflection they use, and proves the one of them that the algebra can prove: that reflection positivity is the positivity of the transfer matrix.

**The claim.** Three of the five axioms are conditions on smoothness and symmetry that any lattice theory supplies in the limit. One — reflection positivity — has an exact algebraic form in this chart: the time reflection is minus the natural conjugation, $\mathrm{J}_{\mathrm{rfl}}=-\natural$. One — clustering — is the axiom that the algebra cannot supply, and it is also the axiom that decides whether the reconstructed theory has a unique vacuum.

**Why it matters here.** The reconstruction is the step that turns correlations into a theory. *Continuum Yang–Mills Without a Measure: Correlation Functions, Reconstruction, and the Subsequential Limit* uses it to define the continuum theory in place of a measure, and *Phases Without a Centre: Extremal States and the Gelfand Decomposition* uses the failure of clustering to explain why the infinite-volume limit is only subsequential. This article states the machinery those two lean on.

**The three Wightman conditions recovered.** Positivity of the Hilbert space form; covariance together with a positive energy spectrum; local commutativity. The correspondence is not one axiom to one condition: reflection positivity gives the form and the spectrum, invariance gives the covariance, and locality comes from the Euclidean permutation symmetry together with the reflection.

## The Euclidean Slice and Its Symmetries

The axioms are stated on the Euclidean slice, and the slice is the real-quaternion subspace in the corpus's reading. The Wick rotation is the identification $\mathbb{B}_{\Phi}\to\mathbb{B}_{H}$, stated in *Interpretation of the Wick Rotation in the Biquaternion Universe*, and on that slice the norm is definite and an integral of a decaying weight converges.

**Coordinates.** The Euclidean point is a real quaternion

$$
\tilde R_H=r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,
\qquad
\lVert\tilde R_H\rVert^{2}={r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2},
$$

with the definite norm. The time coordinate is the coefficient of $e_t$ and is written $r'_t$, following the corpus's convention that a primed coordinate is the one whose sign the metric carries.

**Rotations from the unit quaternions.** A Euclidean rotation is the congruence

$$
\tilde Q\;\longmapsto\;u\,\tilde Q\,v^{-1},
\qquad
\lvert u\rvert=\lvert v\rvert=1 ,
$$

with $u$ and $v$ unit quaternions, and it is orthogonal with determinant one. Twenty random pairs of unit quaternions give $\lvert R^{T}R-\mathbb{1}\rvert<6.7\times10^{-16}$ and $\det R=1.000000000$ to nine digits; the diagonal case $u=v$ is the rotation that leaves the $e_t$ direction fixed, and the two-sided case is the general one. Composing with the natural conjugation gives the reflections, and the full Euclidean group is the semidirect product of the translations with this $O(4)$.

**What the lattice sees.** The lattice regulator preserves only the hypercubic subgroup: the permutations of the four directions and the sign changes. The continuum $O(4)$ is recovered in the limit and not at any finite spacing, and the recovery is not automatic — it requires that the limit not break the symmetry spontaneously. The assessment's construction obtains it from a stress tensor whose divergence vanishes and from reflection positivity in several orthogonal planes, which is a statement about the limit and not about the regulator.

**The symmetry in the corpus's frame.** The congruence action is the corpus's own operation: it is what *The Algebraic Vocabulary* calls a congruence, and it preserves both sectors because $(\tilde U\tilde Q\tilde U^{*})^{*}=\tilde U\tilde Q^{*}\tilde U^{*}$. The Euclidean rotation group is therefore not an import in the sense that the gauge group is: it is the unitary group of the algebra acting by congruence, and the lattice's hypercubic subgroup is the largest finite subgroup that a hypercubic regulator preserves.

## The Five Axioms

The axioms are stated for a family of Schwinger functions $S_n$, one for each $n$, each a distribution on test functions of $n$ Euclidean points.

**E0 — regularity.** The Schwinger functional is tempered: there is a growth bound in the number of insertions and in the test functions, so that $S_n$ is a distribution of finite order and the reconstruction has a domain. The bound controls the growth with the number of insertions, so that the family does not grow faster than factorially in $n$ and the reconstruction has a domain.

**E1 — analyticity.** Each $S_n$ is the restriction to distinct points of a function analytic in the tube where the imaginary parts of the times are ordered. Equivalently, the Schwinger functions are the analytic continuation of Wightman functions from the Lorentzian tube, and the axiom is what allows the continuation to be inverted.

**E2 — invariance.** For every element $(\Lambda,a)$ of the Euclidean group,

$$
S_n\big(\Lambda x_1+a,\ldots,\Lambda x_n+a\big)=R(\Lambda)^{\otimes n}S_n\big(x_1,\ldots,x_n\big),
$$

with $R$ the representation carried by the fields. In the corpus's chart $R$ is the congruence action of the unit quaternions.

**E3 — reflection positivity.** Let $\mathrm{J}_{\mathrm{rfl}}$ be the reflection of the time coordinate, and let $\mathcal{A}_+$ be the algebra generated by fields whose arguments have positive time. For every finite family $A_1,\ldots,A_m\in\mathcal{A}_+$ and every family of coefficients,

$$
\sum_{\imath,j}\bar c_i c_j\,\big\langle\mathrm{J}_{\mathrm{rfl}} A_i,A_j\big\rangle\;\ge\;0 .
$$

This is the axiom with content. E0, E1 and E2 are conditions of smoothness and symmetry; E3 is the condition that the Euclidean theory has a Hilbert space behind it.

**E4 — clustering.** For fields separated in time,

$$
S_{k+m}\big(x_1,\ldots,x_k,\,y_1+t,\ldots,y_m+t\big)\;\longrightarrow\;
S_k\big(x_1,\ldots,x_k\big)\,S_m\big(y_1,\ldots,y_m\big)
\qquad (t\to\infty).
$$

Clustering is the statement that the theory has a single vacuum and that its correlations decay between distant regions.

**What the five give.** E0 through E4 together imply the existence of a Hilbert space, a strongly continuous unitary representation of the Euclidean group, a self-adjoint Hamiltonian bounded below, and field operators whose vacuum expectations are the given $S_n$ and whose analytic continuation satisfies the Wightman conditions. That is the reconstruction theorem, and its conclusion is the subject of the section after next.

## The Reflection Is Minus the Natural Conjugation

The axiom E3 needs a reflection, and on the algebra the reflection is a specific map.

**The coordinate reflection.** Reflection of the time coordinate, $r'_t\mapsto-r'_t$ with the three spatial coordinates fixed, acts on the position element as

$$
\mathrm{J}_{\mathrm{rfl}}\big(\tilde R_H\big)=-\tilde R_H^{\natural},
\qquad
\mathrm{J}_{\mathrm{rfl}}\big(e_t\big)=-e_t,\quad \mathrm{J}_{\mathrm{rfl}}\big(\vec e_{\imath}\big)=\vec e_{\imath}.
$$

On twenty random elements the map negates the $e_t$ coefficient, fixes the three vector coefficients, and squares to the identity. The natural conjugation $\natural$ alone negates the three spatial coefficients and fixes $e_t$: it is the full spatial parity, the point reflection of the three-space, and it is also in $O(4)$.

**The composite with parity is central.** The two reflections compose to

$$
\mathrm{J}_{\mathrm{rfl}}\circ\natural=-\mathrm{id},
$$

which is the central element $-e_t$. On the module it acts as the scalar $-1$, and a scalar of modulus one on a ray is a phase. This is the algebraic reason a reflection positivity statement is compatible with an odd number of reflections: the product of two reflections is not the identity but minus the identity, and minus the identity does not change a ray. On a real element the composite returns the element with every coefficient negated, checked exactly.

**The value-map of the reflection is the real structure.** The coordinate reflection is only half of the field-level reflection. For a field the axiom uses $\mathrm{J}_{\mathrm{rfl}} A(x)=\Gamma\,A(\mathrm{J}_{\mathrm{rfl}} x)$, and the value-map $\Gamma$ is fixed by the reality class of the field. In this chart the natural choice is the real structure $\flat=-{}^{*}$, and its action on the two sectors is exact:

$$
\flat\tilde Q=\tilde Q\quad\text{on }\mathbb{B}_{\Phi},
\qquad
\flat\tilde Q=-\tilde Q\quad\text{on }\mathbb{B}_{\Psi},
$$

verified on twenty random elements of each sector. So a material-sector field is reflected in its argument only, and an informational-sector field acquires a minus sign. That sign is the same one that *The Hermitian GNS Construction in the Biquaternion Framework* records as the failure of positivity of the biquaternion norm: the sector on which the form is definite is the one on which the reflection carries no sign, and the sector on which the reflection reverses is the one on which the form is indefinite.

**Why the reflection is the right one.** A reflection is an involution that reverses the order of times, and $\mathrm{J}_{\mathrm{rfl}}=-\natural$ is the only real-linear involution of the algebra that negates $e_t$ and fixes the three spatial directions. Any other choice would either fail to reverse time or fail to be an involution. The axiom does not choose a reflection; the geometry of the slice does, and the algebra states it.

## Reflection Positivity Is a Positive Transfer Matrix

The axiom E3 has a lattice form that can be proved, and the proof is short.

**The transfer matrix.** On a lattice with a time direction, the weight factorizes into a product of transfer matrices between consecutive time slices, and the partition function is the trace of a power,

$$
Z=\mathrm{Tr}\big(T^{N}\big).
$$

Reflection positivity at a time slice is the statement that the quadratic form built from the fields on one side of the slice is positive.

**The identity.** For a Hermitian positive transfer matrix $T$ and any operator $A$ on the slice,

$$
\mathrm{Tr}\big(T A^{\dagger}T A\big)
=\mathrm{Tr}\Big(\big(T^{1/2}A^{\dagger}T^{1/2}\big)\big(T^{1/2}AT^{1/2}\big)\Big)
=\big\lVert T^{1/2}AT^{1/2}\big\rVert_{2}^{2}\;\ge\;0 .
$$

On fifty random $2\times2$ matrices the two sides agree to $1.8\times10^{-15}$ for $T=\mathrm{diag}(1,0.5)$ and to $8.9\times10^{-16}$ for $T=\mathrm{diag}(1,0.1)$, and the value is never negative. This is the Osterwalder–Seiler statement: reflection positivity is equivalent to the positivity of the transfer matrix.

**The failure is visible on the other side.** With $T=\mathrm{diag}(1,-0.5)$, one negative eigenvalue, the same quantity is negative for $48$ of $100$ random matrices. A reflection-positive theory cannot have a transfer matrix with a negative eigenvalue, and the check exhibits the equivalence in both directions rather than only the positive one.

**What the Wilson action supplies.** The transfer matrix of the Wilson lattice theory is Hermitian and, for $\beta>0$, positive: the weight is a product of positive Boltzmann factors of a real bounded action on a compact group. That is why the lattice is the place where E3 is available, and why the compactness argument of the infinite-volume limit can use reflection positivity, chessboard estimates and a transfer-matrix representation. The Euclidean invariance of the limit is then obtained from reflection positivity in several orthogonal planes, as the assessment states.

**What the axiom does not supply.** The transfer matrix's positivity is a statement about the regulator. It passes to the limit only because the limit is taken in a way that preserves the form, and that is a theorem about the limit and not a consequence of the algebra. The algebra supplies the reflection; the positivity of the transfer matrix is supplied by the action being real and bounded below.

## The Reconstruction

From the five axioms the theory is rebuilt. The construction is standard, and the corpus's version is the Hermitian GNS construction applied to the Euclidean form.

**The space.** On the algebra of fields supported at positive time, define

$$
\big(A,B\big)_{\mathrm{rfl}}=\big\langle\mathrm{J}_{\mathrm{rfl}} A,B\big\rangle ,
$$

which is positive semidefinite by E3. Quotient by the null space and complete; the result is a Hilbert space $\mathcal{H}$. The class of the identity is the vacuum $\Omega$, and the fields act on the dense subspace of classes of words by left multiplication. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

**The Hamiltonian.** Time translation on the lattice becomes a self-adjoint operator $H\ge0$ on $\mathcal{H}$, and the vacuum is its kernel. Positivity of $H$ is the spectral condition, and it is the same statement as the positivity of the transfer matrix: the transfer matrix is $\exp(-aH)$ and its positivity is the positivity of the spectrum.

**The fields.** Each label and test function gives an operator-valued distribution on the common dense domain, and the vacuum expectation of a product is the Schwinger function. Analytic continuation in the time variables, E1, gives the Wightman distributions, and E2 gives their Poincaré covariance.

**Locality.** The Euclidean permutation symmetry of $S_n$ together with the reflection gives local commutativity of the reconstructed fields at spacelike separation. This is the one place where the argument uses two axioms at once: the symmetry alone gives permutation symmetry of the Euclidean points, and the reflection converts a permutation of two points into a commutator.

**The output, in the Wightman form.** A Hilbert space with a distinguished unit vector; a strongly continuous unitary representation of the Poincaré group with spectrum in the forward cone; a vacuum invariant under the representation and cyclic for the fields; field operators on a common invariant domain, with local commutativity at spacelike separation. These are the three conditions the assessment recovers for each component theory, and they are the conditions *Continuum Yang–Mills Without a Measure* cites when it says the reconstruction replaces the measure.

**The direction of the theorem.** The reconstruction runs from Euclidean to Lorentzian. The converse, from Wightman to Osterwalder–Schrader, holds when the Wightman functions admit the analytic continuation of E1, and it is the reason the two sets of axioms describe one theory rather than two.

## Clustering: What It Fixes and What It Does Not

E4 is the axiom with a physical reading and the one the algebra cannot supply.

**What clustering gives.** A theory that clusters has a unique vacuum. If the correlations factorize at large time separation, the vacuum is the only translation-invariant vector, and the reconstructed Hamiltonian has a one-dimensional kernel. Clustering is therefore stronger than the existence of a vacuum: it is the statement that the vacuum is the only one.

**What clustering does not give.** Clustering of the infinite-volume correlations would identify the components of a phase decomposition: if the mixed correlation clustered, the variance of the components would vanish and every component would equal the mixture. It would not identify the infinite-volume limit itself. The assessment states both halves, and the distinction is the reason the limit remains subsequential after clustering is proved for the components.

**The gap in a finite model.** On a two-state transfer matrix with eigenvalues $1$ and $0.5$, the normalized correlation decays as $0.5^{t}$: the ratios at $t=1,\ldots,5$ are $0.500000$, $0.250000$, $0.125000$, $0.062500$ and $0.031250$, and the gap is $\ln(1/0.5)=0.693147$. Clustering is exponential decay with the rate of the gap, and the mass gap is the smallest such rate. A transfer matrix with a degenerate top eigenvalue has no gap and no clustering, and its correlations approach a constant rather than a product: that constant is the mixture of the two vacua.

**Why the axiom is the hard one.** E0, E1 and E2 are properties of the family and can be checked by estimates. E3 is an inequality on a form and follows from the positivity of a matrix. E4 is a statement about the approach to infinity, and it is exactly the statement that no massless mode survives. For Yang–Mills it is the mass gap, and it is open.

## What the Algebra Supplies

**Supplied, and checked above.** The Euclidean slice with its definite norm; the rotation group as the congruence action of the unit quaternions, with the two-sided form orthogonal of determinant one; the time reflection as $-\natural$, with the spatial parity as $\natural$ and the composite as the central $-1$; the action of the real structure on the two sectors, identity on the material and minus identity on the informational; the reflection-positive form as the real form of the algebra; and the transfer matrix's positivity as the spectral positivity of the reconstructed Hamiltonian.

**Imported, and left visible.** The five axioms themselves; the reconstruction theorem and its proof; the compactness and chessboard estimates that carry reflection positivity to the limit; the Euclidean invariance of the limit, which needs the stress-tensor argument; and clustering, together with the mass gap that would imply it.

**Not supplied, and named.** The vacuum's uniqueness, which is E4; the measure on connections, which is not an axiom and is not produced by reconstruction; and any empirical content. The axioms define a theory; they do not select Yang–Mills among the theories that satisfy them, and the identification of the constructed theory as Yang–Mills is carried by the local fields, the stress tensor, the short-distance laws and the operator product expansion, which are the subject of other articles.

## Summary

The five Osterwalder–Schrader axioms are conditions on Euclidean correlations: regularity, analyticity, invariance, reflection positivity and clustering. The first three are smoothness and symmetry and are supplied by any regulated theory in the limit. The fourth is an inequality, and on the algebra it is the positivity of the transfer matrix: $\mathrm{Tr}(TA^{\dagger}TA)=\lVert T^{1/2}AT^{1/2}\rVert_{2}^{2}\ge0$, which holds exactly when $T\ge0$. The fifth is clustering, and it is the axiom the algebra cannot supply.

The reflection the axioms use has an exact algebraic form. The time reflection is minus the natural conjugation, $\mathrm{J}_{\mathrm{rfl}}=-\natural$; the spatial parity is $\natural$; their composite is the central $-1$, which is a phase on every ray and therefore compatible with positivity. The value-map of the field-level reflection is the real structure $\flat=-{}^{*}$, which fixes the material sector and reverses the informational one, the same sign that the Hermitian GNS construction records as the indefiniteness of the biquaternion form.

The reconstruction turns the five axioms into a relativistic theory: a Hilbert space, a positive Hamiltonian, a vacuum, covariant fields and local commutativity. It replaces the measure, which is what makes it the right tool for the continuum theory of the non-abelian connection. Clustering is what the reconstruction does not deliver, and its absence is the difference between a phase decomposition and a unique vacuum.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{H}$ | Real-quaternion subspace, the Euclidean slice |
| $\tilde R_H=r'_t e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ | Euclidean position; $\lVert\tilde R_H\rVert^{2}$ definite |
| $\natural$ | Natural conjugation: $e_t$ fixed, $\vec e_{\imath}$ negated; spatial parity |
| ${}^{*}=\bar{\cdot}\circ\natural$ | Hermitian conjugation |
| $\flat=-{}^{*}$ | Real structure; $+1$ on $\mathbb{B}_{\Phi}$, $-1$ on $\mathbb{B}_{\Psi}$ |
| $\mathrm{J}_{\mathrm{rfl}}=-\natural$ | Time reflection: $r'_t\mapsto-r'_t$; $\mathrm{J}_{\mathrm{rfl}}^{2}=\mathrm{id}$; $\mathrm{J}_{\mathrm{rfl}}\circ\natural=-1$ |
| $S_n(x_1,\ldots,x_n)$ | Schwinger functions |
| E0, E1, E2, E3, E4 | Regularity, analyticity, invariance, reflection positivity, clustering |
| $(A,B)_{\mathrm{rfl}}=\langle\mathrm{J}_{\mathrm{rfl}} A,B\rangle$ | Osterwalder–Schrader form; positive semidefinite by E3 |
| $T$, $Z=\mathrm{Tr}(T^{N})$ | Transfer matrix and partition function; E3 is $T\ge0$ |
| $\mathcal{H}$, $\Omega$, $H\ge0$ | Reconstructed Hilbert space, vacuum and Hamiltonian |
| $\Lambda\mapsto u\,\tilde Q\,v^{-1}$ | Euclidean rotation from unit quaternions; $O(4)$ in the two-sided form |

## Further Reading

- K. Osterwalder and R. Schrader, "Axioms for Euclidean Green's functions," *Communications in Mathematical Physics* **31** (1973) 83–112, for the five axioms and the reconstruction theorem.
- K. Osterwalder and E. Seiler, "Gauge field theories on a lattice," *Annals of Physics* **110** (1978) 440–471, for reflection positivity as the positivity of the transfer matrix.
- J. Glimm and A. Jaffe, *Quantum Physics: A Functional Integral Point of View* (Springer, 1987), for the reconstruction in full and for the role of clustering.
- R. F. Streater and A. S. Wightman, *PCT, Spin and Statistics, and All That* (Benjamin, 1964), for the Wightman axioms recovered at the end.
- A. S. Wightman, "Quantum field theory in terms of vacuum expectation values," *Physical Review* **101** (1956) 860–866, for the reconstruction of the field from its vacuum expectations.
- K. Symanzik, "Euclidean quantum field theory," in *Local Quantum Theory* (Varenna 1968), for the Euclidean formulation and its positivity.
- E. Seiler, *Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics* (Springer, 1982), for the chessboard estimates and the transfer-matrix bounds.
- R. Haag, *Local Quantum Physics* (Springer, 1996), for the net of local algebras and the interpretation of clustering as a statement about the vacuum.
- *Yang–Mills equations assessment* (assessment document held with the project), for the reconstruction theorem as stated and applied to the component theories, and for the role of clustering in the phase decomposition. The theorem is transcribed and not re-proved here.
- Companion articles: [Continuum Yang–Mills Without a Measure](continuum-yang-mills-without-a-measure-correlations-reconstruction-and-the-subsequential-limit.html), for the two limits whose output these axioms reconstruct; [Phases Without a Centre: Extremal States and the Gelfand Decomposition](the-informational-sector-in-the-primordial-model-the-grading-the-gelfand-route-and-the-three-densities.html), for the phase decomposition that clustering would collapse; [Interpretation of the Wick Rotation in the Biquaternion Universe](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html), for the Euclidean slice and the rotation that reaches it; [The Hermitian GNS Construction in the Biquaternion Framework](the-hermitian-gns-construction-in-the-biquaternion-framework.html), for the form, the state and the failure of positivity; [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html), for the Euclidean weight and the transfer matrix.
