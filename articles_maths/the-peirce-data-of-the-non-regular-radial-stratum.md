# __The Peirce Data of the Non-Regular Radial Stratum__

## Introduction

This article records the Peirce data of the Non-Regular Radial Stratum $\Sigma_{01}=\{N=0,\ B^2\neq0\}$ of the scaled idempotents. The general construction is in [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), the radial eigenbasis in [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), and the comparison in [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html). The stratum itself is [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html).

## The Spectral Pair

Let $\tilde Q=\alpha\tilde Q_{\mathrm{id}}\in\Sigma_{01}$, with $\alpha=2Q_t\neq0$ and $\tilde Q_{\mathrm{id}}$ a non-trivial idempotent. Put $\tilde Q_{\mathrm{id}}'=e_t-\tilde Q_{\mathrm{id}}$. Then
$$
e_+=\tilde Q_{\mathrm{id}}=\frac{\tilde Q}{2Q_t},\qquad e_-=\tilde Q_{\mathrm{id}}'=e_t-\tilde Q_{\mathrm{id}},
$$
with $\tilde Qe_+=\alpha e_+$, $\tilde Qe_-=0$. The eigenvalues $\alpha$ and $0$ are distinct, so $\tilde Q$ is semisimple and the pair is unique.

## The Peirce Form and the Matrix

Relative to $(e_+,e_-)$ the Peirce form is diagonal:
$$
e_+\tilde Qe_+=\alpha e_+,\qquad
e_+\tilde Qe_-=0,\qquad
e_-\tilde Qe_+=0,\qquad
e_-\tilde Qe_-=0.
$$
In the Peirce basis $(\tilde Q_{\mathrm{id}},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde Q_{\mathrm{id}}')$, with $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde Q_{\mathrm{id}}'$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde Q_{\mathrm{id}}$, the $2\times2$ Peirce matrix on the two idempotents is
$$
\begin{pmatrix}\alpha&0\\0&0\end{pmatrix}.
$$
The decomposition is genuinely two-term: $e_-$ is present and non-trivial, and the zero coefficient is a value, not a missing idempotent. The zero coefficient is the only trace of the norm degeneracy in the Peirce data. Both mixed corners are non-zero, so both nilpotents exist. The element lies wholly in the $++$ corner of its own pair.

## The Eigenbasis

Since $B^2\neq0$, the root $\vec{Ζ}=-i\vec Q/B$ and the pair $(\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--})$ are defined. The pair is $\{\tilde Q_{\mathrm{id}},\tilde Q_{\mathrm{id}}'\}$, with the labels fixed by the chosen square root. With the branch $B=-iQ_t$, $\lambda_+=\alpha=2Q_t$, and the left action in the basis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ has diagonal values $(\alpha,\alpha,0,0)$. The other branch exchanges the labels and gives $(0,0,\alpha,\alpha)$.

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
The norm reads $N=Q_{++}Q_{--}-Q_{+-}Q_{-+}$, and the stratum is
$$
N=Q_t^2+q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2=0,\qquad B^2=q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2\neq0.
$$
In the frame of its own pair the form is purely diagonal with one vanishing coefficient.

## Summary

| object | value on $\Sigma_{01}$ |
|---|---|
| spectral pair | $(e_+,e_-)=(\tilde Q_{\mathrm{id}},\tilde Q_{\mathrm{id}}')$, both non-trivial |
| eigenvalues | $\alpha=2Q_t\neq0$ and $0$, distinct |
| Peirce form | diagonal, one coefficient zero |
| Peirce matrix | $\operatorname{diag}(\alpha,0)$ |
| occupied corner | the $++$ corner of its own pair |
| eigenbasis | exists since $B^2\neq0$; diagonal values $(\alpha,\alpha,0,0)$ |
| coordinates | $N=Q_{++}Q_{--}-Q_{+-}Q_{-+}=0$, $B^2\neq0$ |

## Further Reading

- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the stratum.
- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the eigenbasis.
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the diagonal case.
- [The Peirce Data of the Regular Radial Stratum](the-peirce-data-of-the-regular-radial-stratum.html), for the regular case.
- [The Companion Nilpotents of the Biquaternion Algebra](the-companion-nilpotents-of-the-biquaternion-algebra.html), for the normalisation of the nilpotent pair.
