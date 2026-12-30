# __Modules over the Dual-Quaternion Algebra__

## Introduction

The dual-quaternion algebra $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is a local ring with maximal ideal $\varepsilon\mathbb{H}$ and residue division ring $\mathbb{H}$. This article describes free modules, rank, submodules and the reduction by $\varepsilon$, and reads a $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-module as an $\mathbb{H}$-module with a square-zero operator.

## Free Modules and Rank

**Definition.** For an integer $n\ge0$, the free $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-module $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^n$ has the standard basis $e_1,\dots,e_n$.

**Theorem (rank).** Over the local ring $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$, every finitely generated projective $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-module is free; the rank is the dimension of $M/\varepsilon M$ over $\mathbb{H}$.

*Proof.* The ring $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is local with maximal ideal $\mathfrak{m}=\varepsilon\mathbb{H}$; Kaplansky's theorem gives that finitely generated projectives over a local ring are free. The quotient $M/\varepsilon M$ is an $\mathbb{H}$-vector space whose dimension is the rank.

**Proposition.** $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^n$ has real dimension $8n$ and quaternion dimension $2n$ as a right $\mathbb{H}$-module; it is free of rank $n$ over $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$.

*Proof.* $\mathbb{C}_{\mathrm{dln}}\mathbb{H}\cong\mathbb{H}\oplus\varepsilon\mathbb{H}$ as a quaternion vector space; $n$ copies give the dimension count.

## The Filtration and the Quotient

**Proposition.** For every $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-module $M$, the set $\varepsilon M$ is a $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-submodule contained in $\mathfrak{m}M$, and there is an exact sequence of $\mathbb{H}$-modules
$$
0\longrightarrow \varepsilon M\longrightarrow M\longrightarrow M/\varepsilon M\longrightarrow 0.
$$
Both $\varepsilon M$ and $M/\varepsilon M$ are annihilated by $\varepsilon$, hence are $\mathbb{H}$-modules.

*Proof.* Multiplication by $\varepsilon$ is $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-linear and has square zero; image and quotient are annihilated by $\varepsilon$. Since $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/(\varepsilon)\cong\mathbb{H}$, they are $\mathbb{H}$-modules.

**Proposition.** For $M=\mathbb{C}_{\mathrm{dln}}\mathbb{H}^n$, the sequence splits as $\mathbb{H}$-modules and $\varepsilon M\cong\mathbb{H}^n$; $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^n$ is the trivial extension of those two $\mathbb{H}$-modules.

*Proof.* $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^n=\mathbb{H}^n\oplus\varepsilon\mathbb{H}^n$, and multiplication by $\varepsilon$ maps the first summand isomorphically onto the second; the natural splitting gives the result.

**Proposition.** An arbitrary $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-module need not split: it is an $\mathbb{H}$-module $M/\varepsilon M$ together with the $\mathbb{H}$-linear map induced by $\varepsilon$ and an extension class in $\operatorname{Ext}^1_{\mathbb{H}}(M/\varepsilon M,\varepsilon M)$.

*Proof.* The exact sequence determines $M$ by its extension class; the action of $\varepsilon$ vanishes on $\varepsilon M$ and induces the connecting map.

## Modules over $\mathbb{H}[\varepsilon]$

**Definition.** $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is $\mathbb{H}[\varepsilon]/(\varepsilon^2)$; a $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-module is a pair $(M,T)$ with $M$ an $\mathbb{H}$-module and $T\in\operatorname{End}_{\mathbb{H}}(M)$ satisfying $T^2=0$.

**Proposition.** The functor $(M,T)\mapsto(\ker T,\operatorname{im}T)$ identifies $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-modules with $\mathbb{H}$-modules equipped with a square-zero endomorphism; the free module $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^n$ is $(V\oplus V,\begin{pmatrix}0&0\\1&0\end{pmatrix})$ with $V=\mathbb{H}^n$.

*Proof.* The action of $\varepsilon$ is $T$; the relation $\varepsilon^2=0$ is $T^2=0$. For $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^n$, writing $q_0+\varepsilon q_1$, the operator $T$ sends $(q_0,q_1)$ to $(0,q_0)$.

## Summary

$\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is local with maximal ideal $\varepsilon\mathbb{H}$ and residue $\mathbb{H}$; finitely generated projectives are free and have rank. Every $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-module has the exact sequence $0\to\varepsilon M\to M\to M/\varepsilon M\to0$ with $\mathbb{H}$-modules, split for free modules, and is equivalently an $\mathbb{H}$-module with a square-zero endomorphism $T$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ | Dual quaternion algebra |
| $\mathfrak{m}=\varepsilon\mathbb{H}$ | Maximal ideal |
| $M/\varepsilon M$ | Residue module over $\mathbb{H}$ |
| $T^2=0$ | Action of $\varepsilon$ |

## Further Reading

- Irving Kaplansky, *Projective Modules and Integral Extensions* (1958).
- Charles W. Curtis and Irving Reiner, *Representation Theory of Finite Groups and Associative Algebras* (Wiley, 1962).
