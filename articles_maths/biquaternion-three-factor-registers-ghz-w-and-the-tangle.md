# __Biquaternion Three-Factor Registers: GHZ, W and the Tangle__

## Introduction

The three-factor register of biquaternion systems is
$$
\mathbb B^{\otimes_{\mathbb C}3}\cong M_8(\mathbb C),
\qquad
S^{\otimes3}=(\mathbb C^2)^{\otimes3}\cong\mathbb C^8,
$$
with the Hermitian slice of real dimension $64$ and the trace normalization $8\,\mathrm{Sc}(\rho)=1$ on states. This article is the biquaternion specialisation of [Three-Factor Entanglement: The Hyperdeterminant, the Tangle and the Two Classes](three-factor-entanglement-the-hyperdeterminant-the-tangle-and-the-two-classes.html); the general definitions, the parity no-go, the hyperdeterminant and the two-class theorem are proved there and not repeated here. What is recorded here is the identification of the two representative states of [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html) with the GHZ and W states, the numerical invariants of the table, and the structural facts from [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html) and [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html) that hold at $n=3$.

The reader should keep three warnings: $\mathbb B^{\otimes3}$ is not a biquaternion algebra (its degree is $8$, not $2$); the three-factor state is an element of the Hermitian slice $M_8(\mathbb C)_\Psi$, not a triple of biquaternions; and the tangle is an invariant of the pure state, not a von Neumann entropy and not a spectral point. The two-factor layer is [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html).

## The Two Representative States

Let $v_{000},\dots,v_{111}$ be the computational basis of $(\mathbb C^2)^{\otimes3}$. A pure state is a rank-one Hermitian idempotent in the Hermitian slice; it is written $\tilde Q_{\mathrm{id}}$ with the computational coefficient representative of its amplitudes.

**Balanced two-term state (GHZ).** Define the unit vector representative $w_{\mathrm{bal}}=\frac1{\sqrt2}(v_{000}+v_{111})$ and the rank-one Hermitian idempotent
$$
\tilde Q_{\mathrm{bal},3}=w_{\mathrm{bal}}w_{\mathrm{bal}}^*.
$$
It is the balanced two-term pure three-factor state of [Biquaternion Entropy Inequalities](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html).

**Three-term one-excitation state (W).** Define the unit vector representative $w_{\mathrm{exc}}=\frac1{\sqrt3}(v_{001}+v_{010}+v_{100})$ and the rank-one Hermitian idempotent
$$
\tilde Q_{\mathrm{exc},3}=w_{\mathrm{exc}}w_{\mathrm{exc}}^*.
$$
It is the three-term one-excitation pure three-factor state of the same article.

**Normalization.** With the algebra trace $8\,\mathrm{Sc}$ on $M_8(\mathbb C)$, both idempotents satisfy $8\,\mathrm{Sc}(\tilde Q)=1$; their rank is one, so they are pure states.

## The Invariants

The invariants below are those of [Three-Factor Entanglement](three-factor-entanglement-the-hyperdeterminant-the-tangle-and-the-two-classes.html), computed on the two representatives.

| invariant | $\tilde Q_{\mathrm{bal},3}$ (GHZ) | $\tilde Q_{\mathrm{exc},3}$ (W) |
|---|---:|---:|
| one-qubit marginal eigenvalues | $(1/2,1/2)$ | $(2/3,1/3)$ |
| pair concurrence $C_{AB}$ (each pair) | $0$ | $2/3$ |
| $4\det\rho_A$ (one-tangle squared) | $1$ | $8/9$ |
| three-tangle $\tau=4\lvert\operatorname{Hdet}\rvert$ | $1$ | $0$ |
| hyperdeterminant $\operatorname{Hdet}$ | $1/4$ | $0$ |
| entanglement entropy $S(\rho_A)$ (nats) | $\ln2$ | $h_{\mathrm{nat}}(2/3)\approx0.636514$ |

**Checks.**
1. On the balanced two-term state the coefficients are $a_{000}=a_{111}=1/\sqrt2$, so the hyperdeterminant is $a_{000}^2a_{111}^2=1/4$ and $\tau=1$. The one-qubit marginal is $\tfrac12\mathrm I_2$, so $\det\rho_A=1/4$, $4\det\rho_A=1$; the pair reduction is the classical mixture $\tfrac12(v_{00}v_{00}^*+v_{11}v_{11}^*)$ with $v_{00}=v_0\otimes v_0$, $v_{11}=v_1\otimes v_1$ and concurrence $0$.
2. On the three-term one-excitation state the only nonzero coefficients are $a_{001}=a_{010}=a_{100}=1/\sqrt3$; every term of the hyperdeterminant vanishes, so $\tau=0$. The one-qubit marginal has eigenvalues $(2/3,1/3)$, so $\det\rho_A=2/9$ and $4\det\rho_A=8/9$. The pair reduction has spectrum $(2/3,1/3,0,0)$ and matrix entries $\rho_{01,10}=1/3$, $\rho_{00,00}=1/3$, $\rho_{11,11}=0$, so Wootters concurrence $C_{AB}=2/3$. The one-tangle relation $8/9=8/9-4/9-4/9$ holds, with zero residual tangle.
3. The entropies in the last row coincide with the reductions of [Biquaternion Entropy Inequalities](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html): $S(\rho_A)=\ln2$ on the balanced two-term state, $h_{\mathrm{nat}}(2/3)$ on the one-excitation state. In bits they are $1$ and $0.918296\ldots$.

## The Two Classes

By [Three-Factor Entanglement](three-factor-entanglement-the-hyperdeterminant-the-tangle-and-the-two-classes.html), the pure three-qubit states have two genuinely entangled SLOCC classes: the GHZ class, characterized by $\operatorname{Hdet}\ne0$, and the W class, characterized by $\operatorname{Hdet}=0$ with the state not biseparable. The balanced two-term state is the GHZ representative; the three-term one-excitation state is the W representative. The pair concurrences separate them operationally: tracing out one factor of the balanced two-term state leaves a classical mixture with no coherence, while tracing out one factor of the one-excitation state leaves a pair with concurrence $2/3$.

**What the biquaternion reading does not add.** The local unitary group of the three factors is $SU(2)^3$ on the module $(\mathbb C^2)^{\otimes3}$; the biquaternion star is the total star of the matrix model and supplies no extra invariant beyond the Hermitian structure of $M_8(\mathbb C)$. The hyperdeterminant is a polynomial invariant of the complexified local group $SL_2(\mathbb C)^3$, not a polynomial in the biquaternion units as such.

## Structural Facts at Three Factors

**Algebra.** $\mathbb B^{\otimes_{\mathbb C}3}\cong M_8(\mathbb C)$ is simple, central and of complex dimension $64$; it is not a biquaternion algebra. The real tensor product $\mathbb B^{\otimes_{\mathbb R}3}$ is a direct sum of $2^{2}=4$ copies of $M_8(\mathbb C)$ as real algebras; the complex tensor product is one summand.

**Star.** Only the total star descends; the partial star on one factor does not. The two-factor non-descent computation of [Biquaternion Registers](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html) extends to three factors verbatim: the quotient relation $i\otimes e_t=e_t\otimes i$ identifies the central scalars and sends any partial star to a non-multiple of the relation. There is no per-factor sector label on $\mathbb B^{\otimes3}$.

**Corners.** The $2^3$ corner sign patterns collapse to the two eigenspaces of the total star: the Hermitian and anti-Hermitian parts of $M_8(\mathbb C)$, each of real dimension $64$. The surviving distinction is the parity of the number of material factors.

**Central involution.** In the real tensor product the pair involutions such as $J_{12}=i\otimes i\otimes e_t$ satisfy $J_{12}^2=e_t^{\otimes3}$; on the complex tensor product $J_{12}=-e_t^{\otimes3}$. The element $i^{\otimes3}$ is central with $(i^{\otimes3})^2=(-1)^3e_t^{\otimes3}=-e_t^{\otimes3}$; it is not an involution, and on the complex quotient it takes the value $i^3=-i$. The precise statement is in [Biquaternion Multi-Factor Registers: The Chain, the Central Involution and the Cut Bound](biquaternion-multi-factor-registers-the-chain-the-central-involution-and-the-cut-bound.html).

## Summary

| object | value / statement |
|---|---|
| register algebra | $\mathbb B^{\otimes_{\mathbb C}3}\cong M_8(\mathbb C)$ |
| state normalization | $8\,\mathrm{Sc}(\rho)=1$ |
| GHZ representative | $\tilde Q_{\mathrm{bal},3}$; $C_{AB}=0$, $4\det\rho_A=1$, $\tau=1$, $\operatorname{Hdet}=1/4$ |
| W representative | $\tilde Q_{\mathrm{exc},3}$; $C_{AB}=2/3$, $4\det\rho_A=8/9$, $\tau=0$, $\operatorname{Hdet}=0$ |
| two SLOCC classes | GHZ ($\operatorname{Hdet}\ne0$) and W ($\operatorname{Hdet}=0$, not biseparable) |
| partial star | does not descend; only the total star survives |
| corner collapse | $2^3$ corner patterns collapse to the Hermitian and anti-Hermitian parts of $M_8(\mathbb C)$ |

## Further Reading

- [Three-Factor Entanglement: The Hyperdeterminant, the Tangle and the Two Classes](three-factor-entanglement-the-hyperdeterminant-the-tangle-and-the-two-classes.html). The general statement and the proofs.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The two-factor biquaternion states and the Bell idempotents.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The worked three-factor examples and the entropy values.
- [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html). The general obstructions and counts.
- [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html). The three-factor structural facts.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The physical reading.
