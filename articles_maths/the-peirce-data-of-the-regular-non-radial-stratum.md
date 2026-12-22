# __The Peirce Data of the Regular Non-Radial Stratum__

## Introduction

This article records the Peirce data of the Regular Non-Radial Stratum $\Sigma_{10}=\{N\neq0,\ B^2=0\}$ relative to a complete orthogonal pair. The general construction is in [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), the non-radial basis in [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), and the comparison of the two spectral bases in [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html). The stratum itself is [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html).

## The Two Behaviours

The stratum contains two Peirce behaviours, separated by $\vec Q=0$:

$$
\Sigma_{10}=\Sigma_{10}\cap\{\vec Q=0\}\sqcup\Sigma_{10}\cap\{\vec Q\neq0\}.
$$

On the central line every idempotent commutes with $\tilde Q$ and the Peirce matrix is $Q_tI$. On the non-scalar part no non-trivial idempotent commutes with $\tilde Q$, and the Peirce matrix relative to a nilpotent-generated idempotent is the single Jordan block $J_2(Q_t)$.

## The Central Line

Let $\tilde Q=Q_te_t$ with $Q_t\neq0$. Every idempotent commutes with $\tilde Q$, so every complete pair $(e,f)$ is a Peirce pair relative to $\tilde Q$. Relative to any such pair,
$$
e\tilde Qe=Q_te,\qquad
e\tilde Qf=0,\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf,
$$
and the Peirce matrix is $Q_tI$ in every Peirce basis. The spectral decomposition has one term, $\tilde Q=Q_te_t$; the refinement $Q_t\tilde\Pi_{\mathrm{id},++}+Q_t\tilde\Pi_{\mathrm{id},--}$ exists for every orthogonal pair summing to $e_t$ and is not determined by $\tilde Q$. The Peirce data see a repeated eigenvalue as a repeated diagonal entry and the freedom of the refinement as the freedom of the pair.

## The Non-Scalar Part

Let $\tilde Q=Q_te_t+\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}^2=0$, $\vec Q_{\mathrm{nil}}\neq0$ and $Q_t\neq0$. Its centraliser is $\mathbb{C}[\tilde Q]=\{ae_t+b\vec Q_{\mathrm{nil}}\}$, the dual numbers, whose only solutions of the idempotent equation are $0$ and $e_t$. Hence no non-trivial idempotent commutes with $\tilde Q$, and there is no non-trivial Peirce decomposition attached to $\tilde Q$.

A non-zero nilpotent generates a minimal left ideal, so there is an idempotent $e$ with $\vec Q_{\mathrm{nil}}=e\vec Q_{\mathrm{nil}}(e_t-e)$. With $f=e_t-e$ the Peirce form is
$$
e\tilde Qe=Q_te,\qquad
e\tilde Qf=\vec Q_{\mathrm{nil}},\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf.
$$
The semisimple part is diagonal and the nilpotent part lies in one mixed corner. In the corner coordinates fixed by $(e,\vec Q_{\mathrm{nil}})$ and $(f,\vec X)$, where $\vec X$ spans $f\mathbb{B}e$, the Peirce matrix of $\tilde Q$ is
$$
\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}=J_2(Q_t).
$$
There is no eigenbasis: $B=0$ and the root $\vec{Ζ}=-i\vec Q/B$ is undefined. The canonical Jordan basis exists; what fails is the eigenbasis.

## The Peirce Coordinates

At the standard frame $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec e_z)$, $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z)$, $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\vec e_x+i\vec e_y)$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(-\vec e_x+i\vec e_y)$, every element is
$$
\tilde Q=X_{11}\tilde\Pi_{\mathrm{id},++}+X_{12}\vec\Pi_{\mathrm{nil},+-}+X_{21}\vec\Pi_{\mathrm{nil},-+}+X_{22}\tilde\Pi_{\mathrm{id},--}.
$$
Writing
$$
X_{11}=Q_t-i\alpha,\qquad X_{22}=Q_t+i\alpha,\qquad X_{12}=\beta-i\gamma,\qquad X_{21}=-\beta-i\gamma,
$$
the stratum is the isotropic cone
$$
B^2=\alpha^2+\beta^2+\gamma^2=0,\qquad Q_t\neq0,
$$
in the transverse coordinates crossed with the punctured scalar line. The diagonal entries are $Q_t\mp i\alpha$ and the mixed ones are $\beta-i\gamma$ and $-\beta-i\gamma$.

## Summary

| object | value on $\Sigma_{10}$ |
|---|---|
| central line | every pair is a Peirce pair; Peirce matrix $Q_tI$ |
| non-scalar part | no idempotent commutes with $\tilde Q$; adapted pair from a nilpotent |
| Peirce form | diagonal plus one mixed entry, or purely off the diagonal in the adapted pair |
| Peirce matrix | $J_2(Q_t)$ in the adapted pair; $Q_tI$ on the central line |
| eigenbasis | none on the non-scalar part; root undefined |
| coordinates | transverse isotropic cone $\alpha^2+\beta^2+\gamma^2=0$ |

## Further Reading

- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the stratum.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the Jordan basis.
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the diagonal and Jordan cases.
- [The Peirce Data of the Non-Regular Non-Radial Stratum](the-peirce-data-of-the-non-regular-non-radial-stratum.html), for the nilpotent stratum.
- [The Companion Nilpotents of the Biquaternion Algebra](the-companion-nilpotents-of-the-biquaternion-algebra.html), for the normalisation of the nilpotent pair.
