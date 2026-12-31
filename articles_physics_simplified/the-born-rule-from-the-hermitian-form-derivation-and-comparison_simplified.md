# __The Born Rule from the Hermitian Form — Derivation and Comparison (simplified)__

----> <a href="../articles_physics/the-born-rule-from-the-hermitian-form-derivation-and-comparison.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the informational sector $\mathbb{B}_\Psi$ the state and the observable are both Hermitian elements, and the Born weight is their normalised Hermitian pairing, $p=2\,\mathrm{Sc}(\tilde\varrho_\Psi\tilde H_\Psi)=h_t+\vec s_\Psi\cdot\vec h_\Psi$. Reality, positivity, normalisation and the spectral law follow from the positive cone, the form and the idempotents; the identification of the numbers with observed frequencies remains empirical.

**Symbols:** $\tilde\varrho_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ the state, $\lvert\vec s_\Psi\rvert\le1$; $\tilde H_\Psi=h_t e_t+i\vec h_\Psi$ the observable; $\widetilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u),\quad \widetilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u)$ the sharp idempotents; $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ the Hermitian form; $2\,\mathrm{Sc}$ the matrix trace in the $\mathsf M_2(\mathbb C)$ image.

## The Load-Bearing Ideas

### 1. One pairing for two elements

On $\mathbb B_\Psi$ the star is inert, so the Hermitian form becomes the Euclidean pairing $\mathrm{Sc}(\tilde A\tilde B)=a_tb_t+\vec a\cdot\vec b$. The state is normalised by $\mathrm{Sc}(\tilde\varrho_\Psi)=\tfrac12$, equivalently $\langle\tilde\varrho_\Psi,e_t\rangle_{*}=\tfrac12$. The positive functional is $2\,\mathrm{Sc}$; the quaternionic norm $N(\tilde Q)=\tilde Q\tilde Q^\natural$ is indefinite of inertia $(1,3)$ and is not the probability norm.

### 2. Why the weight takes the form it does

For an effect $0\le\tilde E_\Psi\le e_t$ the weight is
$$
p(\tilde E_\Psi)=\frac{\langle\tilde\varrho_\Psi,\tilde E_\Psi\rangle_{*}}{\langle\tilde\varrho_\Psi,e_t\rangle_{*}}
=2\,\mathrm{Sc}(\tilde\varrho_\Psi\tilde E_\Psi).
$$
It is real because the scalar part is cyclic on Hermitian elements; non-negative because $2\,\mathrm{Sc}$ is the matrix trace and both images are positive; normalised because $2\,\mathrm{Sc}(\tilde\varrho_\Psi)=1$; additive over a POVM because the scalar part is linear.

### 3. The spectral law

With $\vec u=\vec h_\Psi/\lvert\vec h_\Psi\rvert$ and $\eta_\pm=h_t\pm\lvert\vec h_\Psi\rvert$, the idempotents $\widetilde\Pi_{\mathrm{id},++}(\vec u),\quad \widetilde\Pi_{\mathrm{id},--}(\vec u)$ give
$$
p_+=2\,\mathrm{Sc}\bigl(\tilde\varrho_\Psi\widetilde\Pi_{\mathrm{id},++}(\vec u)\bigr)
=\tfrac12(1+\vec u\cdot\vec s_\Psi),
\qquad
p_+\eta_++p_-\eta_-=2\,\mathrm{Sc}(\tilde\varrho_\Psi\tilde H_\Psi).
,\qquad 
p_-=2\,\mathrm{Sc}\bigl(\tilde\varrho_\Psi\widetilde\Pi_{\mathrm{id},--}(\vec u)\bigr)
=\tfrac12(1-\vec u\cdot\vec s_\Psi),
\qquad
p_+\eta_++p_-\eta_-=2\,\mathrm{Sc}(\tilde\varrho_\Psi\tilde H_\Psi).
$$
For a pure state $\widetilde Q_{\Psi,\mathrm{id}}(\vec s)$ the pure-state overlap is $\tfrac12(1+\vec s\cdot\vec u)$; in the matrix image it is the squared modulus of the Hilbert-space overlap, with the overall phase cancelling between idempotents.

### 4. Comparison with the Hilbert-space rule

Under the $*$-isomorphism $\mathbb B\cong\mathsf M_2(\mathbb C)$ the formula is $\operatorname{tr}(\varrho E)$. The structural differences are that the state is an element rather than a vector ray, the observable is an element of the same sector, the pairing is the algebra's Hermitian form, and the central phase has already disappeared before the weight is formed. The empirical bridge from weights to frequencies is still a postulate, in both frameworks.

## Worked Check

For $\vec s_\Psi=(0.3,0,0.4)$ and a sharp measurement along $e_z$, $p_+=\tfrac12(1+0.4)=0.7$ and $p_-=0.3$. For $\tilde H_\Psi=\tfrac{\omega}{2}i e_z$ the spectral sum gives $0.7(\omega/2)+0.3(-\omega/2)=0.2\omega$, equal to $\vec s_\Psi\cdot\vec h_\Psi$.

## What the Article Does Not Claim

It does not derive the frequency interpretation, does not select a preferred observable or basis, and does not replace Gleason's theorem in higher dimensions. It does not claim that the Hermitian form alone determines a dynamical law. It states that the form of the assignment and the objects it relates are fixed by the algebra.

## The Probability Fluid and the Pilot Wave

The flow of the polar word states the same assignment in a second language: the pair of density and current, with the equivariance of the density along the flow. The identification of a weight with a typical initial beable is the same imported postulate and not a derivation. The reading is optional: The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach.

## Five-Sentence Summary

1. State and observable are Hermitian elements of one sector.
2. The Born weight is the normalised Hermitian pairing $2\,\mathrm{Sc}(\tilde\varrho_\Psi\tilde H_\Psi)$.
3. Reality, positivity, normalisation and the spectral law follow from the cone, trace and idempotents.
4. In the matrix image this is the ordinary trace rule, with the phase already removed from the state element.
5. The passage from computed weights to observed frequencies remains an empirical postulate.

## One-Sentence Version

The Born rule is the normalised Hermitian pairing of the state and the observable in $\mathbb B_\Psi$, whose algebraic properties reproduce the trace rule while leaving the frequency interpretation empirical.

## What This Simplification Omits

- The full comparison table, the detailed objections and the source table; the explicit derivation of reality, positivity and normalisation from the matrix image; the POVM discussion.
