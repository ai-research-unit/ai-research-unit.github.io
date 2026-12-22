# __The Peirce Data of the Non-Regular Non-Radial Stratum__

## Introduction

This article records the Peirce data of the Non-Regular Non-Radial Stratum $\Sigma_{00}=\{N=0,\ B^2=0\}$, the nilpotents and the origin. The general construction is in [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), the non-radial basis in [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), and the comparison in [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html). The stratum itself is [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html).

## Off the Origin

Let $\tilde Q=\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}^2=0$ and $\vec Q_{\mathrm{nil}}\neq0$. Its centraliser is $\mathbb{C}[\tilde Q]=\{ae_t+b\vec Q_{\mathrm{nil}}\}$, whose only solutions of the idempotent equation are $0$ and $e_t$. Hence no non-trivial idempotent commutes with $\tilde Q$, and there is no Peirce decomposition relative to $\tilde Q$.

A non-zero nilpotent generates a minimal left ideal, so there is an idempotent $e$ with $\vec Q_{\mathrm{nil}}=e\vec Q_{\mathrm{nil}}(e_t-e)$. With $f=e_t-e$ the Peirce form is purely off-diagonal:
$$
e\tilde Qe=0,\qquad
e\tilde Qf=\vec Q_{\mathrm{nil}},\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=0.
$$
The element lies wholly in the mixed corner $\mathbb{B}_{+-}$ of that pair. No Peirce decomposition relative to $\tilde Q$ can exist, because such a decomposition would place $\tilde Q$ in the diagonal corners $\mathbb{B}_{++}\oplus\mathbb{B}_{--}$. In the corner coordinates fixed by $(e,\vec Q_{\mathrm{nil}})$ and $(f,\vec X)$, where $\vec X$ spans $f\mathbb{B}e$, the Peirce matrix is the nilpotent block
$$
\begin{pmatrix}0&1\\0&0\end{pmatrix}=J_2(0).
$$

There is no eigenbasis: $B=0$ and the root $\vec{Ζ}=-i\vec Q/B$ is undefined. The canonical Jordan basis of [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html) exists; what fails is the eigenbasis.

## The Origin

At $\tilde Q=0$ every idempotent commutes with $\tilde Q$. The spectral decomposition is the one-term writing $0=0\cdot e_t$, and the Peirce matrix is zero in every Peirce basis. The origin is the only element of the stratum for which a spectral decomposition exists, and the only diagonalisable element of the stratum.

## Summary

| object | value on $\Sigma_{00}$ |
|---|---|
| non-zero nilpotents | no idempotent commutes with $\tilde Q$; no Peirce decomposition relative to $\tilde Q$ |
| Peirce form | purely off-diagonal, relative to an idempotent splitting $\tilde Q$ |
| occupied corner | the mixed corner $\mathbb{B}_{+-}$ of that pair |
| Peirce matrix | $J_2(0)$ |
| eigenbasis | none; root undefined |
| origin | every idempotent commutes; Peirce matrix zero in every Peirce basis |

## Further Reading

- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the stratum.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the Jordan basis and the nilpotent case.
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the Jordan case.
- [The Peirce Data of the Regular Non-Radial Stratum](the-peirce-data-of-the-regular-non-radial-stratum.html), for the unipotent case.
- [The Companion Nilpotents of the Biquaternion Algebra](the-companion-nilpotents-of-the-biquaternion-algebra.html), for the normalisation of the nilpotent pair.
