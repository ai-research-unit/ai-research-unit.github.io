# __The Peirce Data of the N-Regular Radial Stratum__

## Introduction

This article records the Peirce data of the N-Regular Radial Stratum $\Sigma_{11}=\{N\neq0,\ B^2\neq0\}$ relative to the spectral pair of each element. The general construction is in [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), the construction of the pair and the eigenbasis in [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), and the normalisation of the nilpotent pair in [The Companion Nilpotents of the Biquaternion Algebra](the-companion-nilpotents-of-the-biquaternion-algebra.html). The stratum itself is [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html).

## The Spectral Pair

Let $\tilde Q\in\Sigma_{11}$, with $\beta=iB$ and a fixed square root $B$ of $B^2$. Define
$$
\vec{Ζ}=-\frac{i\vec Q}{B},\qquad
\tilde\Pi_{\mathrm{id},\pm}=\frac{e_t\pm\vec{Ζ}}{2},\qquad
\lambda_\pm=Q_t\pm\beta.
$$
Then $\vec{Ζ}^2=e_t$ and
$$
\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,
$$
and $\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$. Both $\lambda_\pm$ are non-zero and distinct, and both idempotents are non-trivial. The pair is unique up to the exchange of its two members by the choice of the square root.

## The Peirce Form and the Matrix

The four corners $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$ are complex lines, and relative to the spectral pair the Peirce form of $\tilde Q$ is diagonal:
$$
\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},++}=\lambda_+\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}=0,\qquad
\tilde\Pi_{\mathrm{id},--}\tilde Q\tilde\Pi_{\mathrm{id},++}=0,\qquad
\tilde\Pi_{\mathrm{id},--}\tilde Q\tilde\Pi_{\mathrm{id},--}=\lambda_-\tilde\Pi_{\mathrm{id},--}.
$$
In the Peirce basis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ the $2\times2$ Peirce matrix on the two idempotents is
$$
\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}.
$$
The element is diagonal in its own Peirce basis: $\tilde Q$ acts on the left by $\lambda_\pm$ on the $\pm$ corner rows, so the eigenbasis of $L_{\tilde Q}$ is the Peirce basis with diagonal values $(\lambda_+,\lambda_+,\lambda_-,\lambda_-)$. This is the only stratum in which the Peirce matrix has two non-zero diagonal entries and both idempotents are non-trivial.

## The Corners and the Nilpotents

Both mixed corners are non-zero, so both companion nilpotents exist and are determined up to the reciprocal rescaling. With
$$
\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+},\qquad
\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-},
$$
normalised so that
$$
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}^2=\vec\Pi_{\mathrm{nil},+-}^2=0,
$$
the four elements form a basis of $\mathbb{B}$. The diagonal corners are the lines of the idempotents. The explicit generators are in [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html).

## The Peirce Coordinates

Fix a real unit axis $\vec u_{\mathrm r}$ with an orthonormal pair $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ perpendicular to it, and write $\vec Q=q_{\mathrm r}\vec u_{\mathrm r}+q_{\mathrm r2}\vec u_{\mathrm r2}+q_{\mathrm r3}\vec u_{\mathrm r3}$. Then
$$
\tilde Q=Q_{++}\tilde\Pi_{\mathrm{id},++}+Q_{+-}\vec\Pi_{\mathrm{nil},+-}+Q_{-+}\vec\Pi_{\mathrm{nil},-+}+Q_{--}\tilde\Pi_{\mathrm{id},--},
$$
with
$$
Q_{++}=Q_t-iq_{\mathrm r},\qquad
Q_{+-}=q_{\mathrm r2}-iq_{\mathrm r3},\qquad
Q_{-+}=-q_{\mathrm r2}-iq_{\mathrm r3},\qquad
Q_{--}=Q_t+iq_{\mathrm r}.
$$
The apotent conditions are
$$
N=Q_{++}Q_{--}-Q_{+-}Q_{-+}\neq0,\qquad
B^2=q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2\neq0.
$$
In these coordinates the stratum is the complement of the two hypersurfaces: the N-null cone, on which the diagonal product cancels the mixed product, and the spectral cone, on which the mixed product vanishes.

## Summary

| object | value on $\Sigma_{11}$ |
|---|---|
| spectral pair | $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm\vec{Ζ})$, $\vec{Ζ}=-i\vec Q/B$, both non-trivial |
| eigenvalues | $\lambda_\pm=Q_t\pm iB$, distinct and non-zero |
| Peirce form | diagonal, both diagonal entries non-zero |
| Peirce matrix | $\operatorname{diag}(\lambda_+,\lambda_-)$ |
| mixed corners | both non-zero; both nilpotents exist |
| Peirce basis | the eigenbasis of $L_{\tilde Q}$, diagonal values $(\lambda_+,\lambda_+,\lambda_-,\lambda_-)$ |
| exceptions | none: unique spectral pair with both coefficients non-zero |

## Further Reading

- [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html), for the stratum.
- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the pair and the eigenbasis in full generality.
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the comparison of the spectral and Jordan bases.
- [The Peirce Data of the N-Regular Non-Radial Stratum](the-peirce-data-of-the-n-regular-non-radial-stratum.html), for the neighbouring stratum.
- [The Reduction at a Chosen Axis: An Introduction](the-reduction-at-a-chosen-axis-an-introduction.html), the diagonal plane of the pair as an algebra, with its radiality and its four strata.
