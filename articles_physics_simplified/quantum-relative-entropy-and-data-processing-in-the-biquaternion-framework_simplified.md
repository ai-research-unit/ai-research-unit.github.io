# __Quantum Relative Entropy and Data Processing in the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/quantum-relative-entropy-and-data-processing-in-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On $\mathbb{B}_{\Psi}$ the relative entropy is $D(\tilde\rho_\Psi\|\tilde\sigma_\Psi)=2\mathrm{Sc}(\tilde\rho_\Psi(\log\tilde\rho_\Psi-\log\tilde\sigma_\Psi))$; it is non-negative, vanishes iff the states coincide, and is non-increasing under CPTP maps; the mutual information is the relative entropy of a composite from its product of marginals.

**Symbols:** $\tilde\rho_\Psi,\tilde\sigma_\Psi$ states in $\mathbb{B}_\Psi$ with $2\mathrm{Sc}=1$; $\mathrm{Sc}$ the scalar part; $S$ the von Neumann entropy; $D$ the relative entropy.

## The Load-Bearing Ideas

### 1. The definition is the standard one with twice the scalar part

The logarithms are spectral in the algebra and $2\mathrm{Sc}$ is the matrix trace: $D$ is the Umegaki relative entropy, $\operatorname{tr}\rho(\log\rho-\log\sigma)$, transcribed to the biquaternion letters.

### 2. Non-negativity and equality

Klein's inequality gives $D\ge0$ with equality iff $\tilde\rho_\Psi=\tilde\sigma_\Psi$. In the two-level example $\tilde\rho_\Psi=\frac12(e_t+\epsilon i e_z)$, $\tilde\sigma_\Psi=\frac12 e_t$, $D=\frac{1+\epsilon}{2}\log(1+\epsilon)+\frac{1-\epsilon}{2}\log(1-\epsilon)$ in nats, equal to $\log2$ at $\epsilon=1$ (one bit).

### 3. Data processing and its applications

For every CPTP $\Phi$, $D(\Phi\rho\|\Phi\sigma)\le D(\rho\|\sigma)$; a measurement cannot increase distinguishability. The Holevo bound and the mutual information of two subsystems are its applications.

### 4. Conditional entropy and mutual information

$S(A|B)=S(AB)-S(B)$ and $I(A:B)=D(\tilde\rho_{AB}\|\tilde\rho_A\otimes\tilde\rho_B)=S(A)+S(B)-S(AB)$. In the diagonal Peirce basis these are the Shannon quantities; the mutual information splits as $I=J+\delta$ with $\delta$ the discord.

## What the Article Does Not Claim

It does not prove the theorems (they are standard finite-dimensional quantum information) and makes no new prediction. It does not treat infinite dimension, where the definition needs a support condition.

## Five-Sentence Summary

1. The relative entropy is the Umegaki one with $2\mathrm{Sc}$ replacing the trace.
2. It is non-negative and vanishes only on equal states.
3. It is non-increasing under CPTP maps.
4. Conditional entropy and mutual information follow as specialisations.
5. The diagonal case is Shannon's; the mutual information is the discord's upper term.

## One-Sentence Version

The biquaternion relative entropy is the standard Umegaki expression transcribed with the scalar part, with the standard non-negativity, equality and data-processing theorems.

## What This Simplification Omits

- The full derivation of Klein's inequality and of data processing; the complete two-level computation; the notation table.
