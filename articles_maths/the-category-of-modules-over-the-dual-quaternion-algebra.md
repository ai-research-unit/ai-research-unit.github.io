# __The Category of Modules over the Dual-Quaternion Algebra__

## Introduction

The category of modules over $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is an abelian category with a reduction functor to the category of $\mathbb{H}$-modules. This article records the projectives and injectives, the exact sequences and the properties of the reduction functor.

## The Abelian Category

**Definition.** $\mathbb{C}_{\mathrm{dln}}\mathbb{H}\text{-}\mathrm{Mod}$ is the category of all left $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-modules with $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-linear maps.

**Proposition.** $\mathbb{C}_{\mathrm{dln}}\mathbb{H}\text{-}\mathrm{Mod}$ is an abelian category with all limits and colimits; kernels, cokernels and images are computed as ordinary vector-space operations.

*Proof.* It is a module category over a ring; module categories are abelian and complete and cocomplete.

## Projectives and Injectives

**Proposition.** The finitely generated projective $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-modules are exactly the free modules $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^n$; the ring $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is projective as a module over itself.

*Proof.* Kaplansky's theorem over the local ring $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$; $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is free of rank one.

**Proposition.** The ring $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is self-injective: the regular module $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is injective, and the finite-dimensional injective $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-modules are the free modules.

*Proof.* $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}[\varepsilon]/(\varepsilon^2)$ with $\mathbb{H}$ a finite-dimensional semisimple algebra; $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is a Frobenius ring, hence self-injective. For a finite-dimensional algebra, self-injective is equivalent to projective and injective modules coinciding, and the finitely generated projectives are free.

**Corollary.** The finite-dimensional injective modules are direct summands of finite sums of copies of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$; for finite-dimensional modules this gives the free modules.

*Proof.* The algebra is finite-dimensional over $\mathbb{R}$, and finite-dimensional injectives are summands of finite sums of the regular module.

## Exact Sequences and the Reduction Functor

**Definition.** The reduction functor is
$$
\mathcal{R}:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\text{-}\mathrm{Mod}\longrightarrow\mathbb{H}\text{-}\mathrm{Mod},\qquad M\longmapsto M/\varepsilon M.
$$

**Proposition.** $\mathcal{R}$ is right exact and preserves direct sums and colimits; it is not left exact.

*Proof.* $\mathcal{R}(M)\cong (\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon)\otimes_{\mathbb{C}_{\mathrm{dln}}\mathbb{H}} M$; tensor products are right exact and preserve colimits. For the failure of left exactness, tensor $0\to\varepsilon \mathbb{C}_{\mathrm{dln}}\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\to0$ with $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon$: the left term becomes $\varepsilon \mathbb{C}_{\mathrm{dln}}\mathbb{H}\otimes_{\mathbb{C}_{\mathrm{dln}}\mathbb{H}} \mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\cong\varepsilon \mathbb{C}_{\mathrm{dln}}\mathbb{H}\neq0$, so exactness fails.

**Proposition.** The kernel functor
$$
\mathcal{S}:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\text{-}\mathrm{Mod}\longrightarrow\mathbb{H}\text{-}\mathrm{Mod},\qquad M\longmapsto \operatorname{Hom}_{\mathbb{C}_{\mathrm{dln}}\mathbb{H}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon,M)=\{m\in M:\varepsilon m=0\}
$$
is left exact; the image of $\varepsilon$ on $M$ is contained in $\mathcal{S}(M)$.

*Proof.* $\operatorname{Hom}_{\mathbb{C}_{\mathrm{dln}}\mathbb{H}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon,-)$ is left exact; the annihilator of $\varepsilon$ is the kernel of multiplication by $\varepsilon$, and $\varepsilon M$ is annihilated by $\varepsilon$.

## Summary

$\mathbb{C}_{\mathrm{dln}}\mathbb{H}\text{-}\mathrm{Mod}$ is abelian; the finitely generated projectives are the free modules, and $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is self-injective so the finite-dimensional injectives are also free. The reduction functor $M\mapsto M/\varepsilon M$ is right exact but not left exact, and the kernel functor $M\mapsto\operatorname{Hom}_{\mathbb{C}_{\mathrm{dln}}\mathbb{H}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon,M)$ is left exact.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}\text{-}\mathrm{Mod}$ | Module category |
| $\mathcal{R}(M)=M/\varepsilon M$ | Reduction functor |
| $\mathcal{S}(M)=\operatorname{Hom}_{\mathbb{C}_{\mathrm{dln}}\mathbb{H}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon,M)$ | Kernel functor |

## Further Reading

- Charles W. Curtis and Irving Reiner, *Representation Theory of Finite Groups and Associative Algebras* (Wiley, 1962).
- Irving Kaplansky, *Projective Modules and Integral Extensions* (1958).
