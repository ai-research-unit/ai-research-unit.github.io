# __The Absence of a Thermal Circle: Signature and Positive Cone__

----> <a href="../articles_physics_simplified/the-absence-of-a-thermal-circle-signature-and-positive-cone_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

This article states the obstruction to a thermal circle on the material sector in the correct order. The primary chain is algebraic: the positive cone of the algebra lies in the informational sector and meets the material sector only at $0$; hence there is no positive cone on $A^{-}$, no state, no KMS condition, no imaginary-time circle and no discrete Matsubara ladder. In the biquaternion instance the norm on the material sector is indefinite of signature $(3,1)$, which independently forbids a positive-definite order there; but the signature is a biquaternion-specific strengthening, not the general reason. In the quaternion algebra the material sector has a positive-definite norm and still has no positive cone, so the primary obstruction cannot be the signature alone.

## The Chain in Its Correct Order

Let
$$
C_{+}=\left\{\sum_{j}a_j\sigma(a_j):a_j\in A\right\}\subseteq A^{+}
$$
be the positive cone of sums of $\sigma$-squares. The obstruction has five steps, in this order:

1. **The positive cone is informational.** $C_{+}\subseteq A^{+}$, and $C_{+}\cap A^{-}=\{0\}$.
2. **No positive cone on the material sector.** A cone of squares in $A^{-}$ would have to lie in $A^{+}\cap A^{-}=\{0\}$; hence $A^{-}$ carries no positive cone and no order unit.
3. **No state on the material sector.** A state is a positive normalized linear functional; without a positive cone there is no positivity and no state.
4. **No KMS condition in the material sector.** The KMS condition is an analytic condition on a state; without a state there is no modular flow and no KMS strip.
5. **No thermal circle and no Matsubara ladder.** The circle of circumference $\beta$ and the frequencies $\omega_n=2\pi n/\beta$ are consequences of the KMS/Gibbs structure.

For $x\in A^{-}$,
$$
x^{2}=-x\sigma(x)\in -C_{+},
$$
so material squares point into the negative of the informational cone. The non-compactness of the hyperbolic orbit and the absence of a real period are corollaries of the same structure, not separate obstructions.

## The Biquaternion Signature

In the biquaternion algebra $A^{-}=\mathbb B_{\Phi}$ and
$$
N(ie_t)=-\lvert ie_t\rvert^{2}=-1,\qquad N(\vec q)=\lvert\vec q\rvert^{2},
$$
so $N$ has signature $(3,1)$ on the material sector. The indefinite norm forbids a positive-definite order and reinforces the obstruction; it is not the primary algebraic reason, because the cone $C_{+}$ lies in $A^{+}$ in every finite-dimensional complex $\mathrm{C}^{*}$-algebra.

## What a Thermal Circle Would Require

A thermal circle of circumference $\beta$ requires a state $\rho_\beta=e^{-\beta H}/Z$, a positive cone to form it, a trace to normalize it, a KMS condition with a strip of width $\beta$, and a discrete Fourier spectrum on $\mathbb R/\beta\mathbb Z$. The material sector has none of these objects. Internal elliptic rotations are compact, but compactness of a flow is not a thermal circle: the internal parameter is a real rotation angle, not an inverse temperature, and there is no state, no KMS condition and no entropy.

## Boundary

No state, positive cone, Gibbs state, partition function or entropy is constructed. The obstruction is structural: the cone is in $A^{+}$, the boost generator is in $A^{+}_{\mathrm{tr}}$, and the internal compact flows carry no state.

## Further Reading

- Mathematics source: [The Absence of a Thermal Circle: Signature and Positive Cone](../articles_maths/the-absence-of-a-thermal-circle-signature-and-positive-cone.html).
- [The Internal Lie Algebra of the Material Sector Is Compact](the-internal-lie-algebra-of-the-material-sector-is-compact.html).
- [The Imaginary-Time Direction and the Heat Semigroup](the-imaginary-time-direction-and-the-heat-semigroup.html).
