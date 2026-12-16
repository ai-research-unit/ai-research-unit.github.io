# __Unitarity from Centrality: The Biquaternion Norm-Preservation Theorem (simplified)__

----> <a href="../articles_physics/unitarity-from-centrality-the-biquaternion-norm-preservation-theorem.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A first-order flow with generator $ZH$, required to preserve the Hermitian norm for every Hermitian $H\in\mathbb B_\Psi$, forces $Z$ into the centre of $\mathbb B$; with $Z^2=-e_t$ this gives $Z=\pm i e_t$. The complex scalar field is selected by norm preservation, not postulated; a non-central unit works at most on its commutant.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong\mathsf M_2(\mathbb C)$; $*$ the Hermitian involution; $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ the positive definite Hermitian form; $Z(\mathbb B)=\mathbb C e_t$ the centre; $U^{*}U=e_t$ unitarity.

## The Load-Bearing Ideas

### 1. Norm preservation is anti-Hermiticity

$\exp(tA)$ preserves the Hermitian norm for all $t$ and all elements if and only if $A^{*}=-A$. With $A=ZH$ and $H$ Hermitian, $A^{*}=HZ^{*}$, so the demand for every $H$ is
$$
HZ^{*}=-ZH\qquad\text{for all }H\in\mathbb B_\Psi.
$$

### 2. The two-step forcing

Taking $H=e_t$ gives $Z^{*}=-Z$. Substituting back gives $HZ=ZH$ for every Hermitian $H$. Hermitian elements span $\mathbb B$ over $\mathbb C$, so $Z$ commutes with everything and lies in the centre $\mathbb C e_t$. Together with $Z^{*}=-Z$ this gives $Z=i r e_t$; imposing $Z^2=-e_t$ leaves $r=\pm1$, so $Z=\pm i e_t$.

### 3. Converse and non-central counterexample

For $Z=\pm i e_t$ central and $H$ Hermitian, $(ZH)^{*}=-ZH$, so $\exp(\pm itH)$ is $*$-unitary for every $H$. By contrast, $Z=\vec e_z$ is a root of $-e_t$, but with $H=i\vec e_x$ the generator is $-i\vec e_y$, which is Hermitian and whose exponential grows the norm. A non-central root can work only on the Hermitian elements commuting with it, not uniformly.

### 4. The group and the matrix image

The $*$-unitary group is $\mathrm U(\mathbb B)\cong\mathrm U(2)$; the central phase acts trivially on states and the physical action on the Bloch ball is rotations $\mathrm U(2)/\mathrm U(1)\cong\mathrm SO(3)$. In the matrix image the flow is ordinary unitary evolution, and every unitary is $\exp(iH)$ for a Hermitian $H$.

## What the Article Does Not Claim

It does not derive the Schrödinger equation, the Hamiltonian, the clock or the first-order form of the law; those are physical inputs. It does not claim all physical processes are unitary (measurements and channels are not), does not exclude non-central structures as such, and does not break empirical equivalence with ordinary quantum mechanics. The theorem concerns a uniform norm-preserving flow on the full Hermitian sector.

## Five-Sentence Summary

1. A flow preserves the Hermitian norm iff its generator is anti-Hermitian.
2. Requiring this for every Hermitian generator $H$ forces $ZH$ to be anti-Hermitian for every $H$.
3. That forces $Z$ anti-Hermitian and central, hence $Z=\pm i e_t$ after normalisation.
4. A non-central root fails on the complementary Hermitian elements, as the $\vec e_z$ example shows.
5. The complex scalar field is therefore selected by uniform norm preservation, while dynamics and time remain imported.

## One-Sentence Version

Uniform preservation of the Hermitian norm forces the unit of a first-order biquaternionic dynamics into the centre, so the scalar field is $\mathbb C$ and the non-central roots are excluded as norm-preserving units.

## What This Simplification Omits

- The full derivations and discussion of the matrix image, the unitary group's structure, the restricted commutant subtheory, the objections and the source table; the continuity-equation reading.
