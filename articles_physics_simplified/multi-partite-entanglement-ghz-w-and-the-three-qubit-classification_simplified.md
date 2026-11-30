# __Multi-Partite Entanglement: GHZ, W and the Three-Qubit Classification (simplified)__

----> <a href="../articles_physics/multi-partite-entanglement-ghz-w-and-the-three-qubit-classification.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The distinction between the GHZ and $W$ classes is the vanishing of the only three-factor quadratic invariant the canonical forms can produce — $\omega^{\otimes3}$ is alternating, so $\omega^{\otimes3}(\Xi_{\mathrm{wfn}},\Xi_{\mathrm{wfn}})=0$ identically — together with the survival of a quartic one, and the parity of the number of systems is what sets that degree: at two qubits the invariant is quadratic because two is even, at three it is quartic because three is odd.

**Symbols:** $\Xi_{\mathrm{wfn}}$ a pure three-qubit state; $\rho_A$ the reduction to qubit $A$, $C_{AB}$ and $C_{AC}$ the concurrences of the reductions to $AB$ and $AC$; $\tau=4\det\rho_A-C_{AB}^{2}-C_{AC}^{2}$ the three-tangle, clipped at zero; $\operatorname{Hdet}$ Cayley's hyperdeterminant of the $2\times2\times2$ coefficient array $a_{\imath\jmath\ell}$; $\omega$ the alternating form of $\mathbb C^{2}$; $B$ the bilinear form; $S^{\otimes3}=\mathbb C^{8}$ the three-qubit carrier; $\mathrm I$ the identity; $SL_2(\mathbb C)$ the local group.

## The Load-Bearing Ideas

### 1. Two inequivalent kinds

Two pure states of the same qubit number are in the same class when local invertible operations, $SL_2(\mathbb C)^{\times3}$, convert one into the other; for three qubits there are exactly six classes — the fully product states, three classes entangled across one cut and product across another, and two genuine classes. The two genuine classes are $\lvert\mathrm{GHZ}\rangle=\frac{1}{\sqrt2}(\lvert000\rangle+\lvert111\rangle)$ and $\lvert W\rangle=\frac{1}{\sqrt3}(\lvert001\rangle+\lvert010\rangle+\lvert100\rangle)$, separated by the degree-four hyperdeterminant. Operationally, in GHZ the loss of one qubit destroys all entanglement in the remainder, while in $W$ it does not.

### 2. The numbers

Every entry of the table is exact and was verified numerically to machine precision:

| quantity | GHZ | $W$ |
| --- | --- | --- |
| $\rho_A$ | $\frac12\mathrm I$ | $\operatorname{diag}(\frac13,\frac23)$ |
| $C_{AB}$ | $0$ | $\frac23$ |
| $C_{AC}$ | $0$ | $\frac23$ |
| $4\det\rho_A$ | $1$ | $\frac89$ |
| $\tau$ | $1$ | $0$ |
| $\operatorname{Hdet}$ | $\frac14$ | $0$ |

GHZ has maximal entanglement across every single-system cut and none across any two-system cut: $4\det\rho_A=1$ says its reduction to $A$ is maximally mixed, $C_{AB}=0$ that the reduction to $AB$ is a classical mixture; $W$ has less at the single cut, $\frac89$, all accounted for by the two pairwise concurrences of $\frac23$ each. The defining inequality $C_{AB}^{2}+C_{AC}^{2}\le4\det\rho_A$ is saturated by $W$ ($\frac89=\frac89$) and missed as far as possible by GHZ ($0\le1$), so the two classes sit at the ends of one inequality.

### 3. What entanglement costs when a qubit is lost

Tracing out $C$ from GHZ gives $\rho_{AB}=\frac12(\lvert00\rangle\langle00\rvert+\lvert11\rangle\langle11\rvert)$, a classical mixture of two product states with concurrence zero and entropy one bit: the entanglement of GHZ is not stored in any pair. Tracing out $C$ from $W$ gives $\rho_{AB}=\frac23\lvert00\rangle\langle00\rvert+\frac13\lvert01\rangle\langle01\rvert+\frac13\lvert10\rangle\langle10\rvert$, whose concurrence is $\frac23$, so $W$ keeps a definite amount of two-qubit entanglement in every pair, symmetrically. GHZ is a state whose entanglement is entirely tripartite and disappears when a part is removed; $W$ is a state whose entanglement survives the removal of any part, at the price of being less at the single cut.

### 4. The quartic obstruction

By the parity rule, $(\omega^{\otimes n})^{\mathsf T}=(-1)^{n}\omega^{\otimes n}$, so $\omega^{\otimes3}$ is alternating and $\omega^{\otimes3}(\Xi_{\mathrm{wfn}},\Xi_{\mathrm{wfn}})=0$ for every state — exact for GHZ, for $W$ and for every random three-fold product state tested. Hence any three-qubit invariant applying the canonical alternating form to all three factors at once vanishes identically: there is no degree-two analogue of the concurrence at three qubits, a theorem about alternating forms rather than a failure to find one. What is not forbidden is the quadratic norm $B^{\otimes3}$, of inertia $(4,0)$ in its own diagonal basis, which is a perfectly good invariant that simply does not measure three-way entanglement — it is isotropic, so a maximally three-way entangled state can have $B^{\otimes3}=0$. So the first available degree is four: an invariant alternating in each of three slots, tensored an even number of times, has degree four, and one symmetric and using the three factors at once must also be quartic.

### 5. The hyperdeterminant and the tangle are one number

Cayley's hyperdeterminant is the homogeneous quartic in the eight amplitudes, invariant under $SL_2(\mathbb C)$ in each index separately up to the three determinants; it is the three-way analogue of $\det$, which for a $2\times2$ array is $\omega$ applied to the two rows. Its values are $\operatorname{Hdet}(\mathrm{GHZ})=\frac14$ and $\operatorname{Hdet}(W)=0$, and on two hundred random normalized three-qubit states the identity $\tau=4\lvert\operatorname{Hdet}\rvert$ held to $1.4\times10^{-8}$ with $\tau$ clipped at zero — so the residual three-way entanglement and the hyperdeterminant are the same number up to the factor four, and the tangle's definition is a computation of the hyperdeterminant in another basis. The three bipartitions are one form, three ways: $C_{AB}$, $C_{AC}$ and $C_{BC}$ are each $2\lvert\omega\otimes\omega\rvert$ applied to the corresponding reduced pair, and the tangle singles out one system because $4\det\rho_A$ is defined with respect to it, though for a pure state all three choices give the same value. Not claimed: no new classification — the six classes are Dür, Vidal and Cirac's — and no new measure, since the tangle and the hyperdeterminant are standard and the proportionality is known, only exhibited numerically here; the framework supplies no biquaternion algebra of three qubits, no per-subsystem label and no element that is a state, so it does not classify three-qubit entanglement, it explains the degree and the origin of the pairwise measures as one canonical form read three times.

## Five-Sentence Summary

1. Three qubits have six local classes, two of them genuine: GHZ and $W$.
2. Their exact numbers separate them at the ends of one inequality, $W$ saturating $C_{AB}^{2}+C_{AC}^{2}\le4\det\rho_A$ and GHZ missing it maximally.
3. Losing a qubit destroys GHZ's entanglement but leaves $W$'s, at $\frac23$ concurrence in every pair.
4. $\omega^{\otimes3}$ vanishes identically because three is odd, so the first three-way invariant is quartic.
5. The quartic is the hyperdeterminant, equal to the tangle up to the factor four, verified to $1.4\times10^{-8}$.

## One-Sentence Version

GHZ and $W$ differ by the vanishing of the only three-factor quadratic invariant, which vanishes identically by parity, and by a quartic invariant — the hyperdeterminant — that equals a quarter of the three-tangle.

## What This Simplification Omits

- The introduction's framing; the classification's precise orbit statement; the "algebra's vocabulary and its limits" balance section in full; the notation table and the further-reading list.

Kept: the claim; the symbol list; the two kinds; the exact table and its readings; the lost-qubit reductions; the parity obstruction and the degree-four argument; the hyperdeterminant, the numerical identity and the bipartition reading.
