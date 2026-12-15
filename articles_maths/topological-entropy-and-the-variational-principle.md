# __Topological Entropy and the Variational Principle__

## Introduction

Topological entropy measures the exponential growth rate of the number of orbit segments distinguishable at a fixed resolution. It is the dynamical invariant of a continuous map of a compact space, defined by open covers and equivalently by Bowen's separated and spanning sets, and it is related to measure-theoretic entropy by the variational principle. The orbit, recurrence and minimality theory of the map remains in *Topological Dynamics*; this article isolates the topological entropy section for use in thermodynamic formalism and information theory.

Throughout, $X$ is a compact metric space and $T:X\to X$ is continuous; logarithms are natural.

## Topological Entropy

### The Definition by Covers

**Definition.** Let $X$ be compact and $T:X\to X$ continuous. For a finite open cover $\mathcal U$ of $X$ let $N(\mathcal U)$ be the least cardinality of a subcover, put $H(\mathcal U)=\log N(\mathcal U)$, and for $\mathcal U,\mathcal V$ let $\mathcal U\vee\mathcal V=\{Ζ\cap V:Ζ \in\mathcal U,\ V \in\mathcal V\}$; define $\mathcal U^n=\bigvee_{i=0}^{n-1}T^{-i}\mathcal U$. Then

$$
\boxed{\;h(T,\mathcal U)=\lim_{n\to\infty}\frac1nH(\mathcal U^n)=\inf_{n\ge1}\frac1nH(\mathcal U^n),
\qquad
h_{\mathrm{tpl}}(T)=\sup_{\mathcal U}h(T,\mathcal U)\;},
$$

the **topological entropy** of $T$; the limit exists because $H(\mathcal U^{m+n})\le H(\mathcal U^m)+H(\mathcal U^n)$, so the sequence is subadditive.

**Theorem (Bowen's definition).** Let $X$ be a compact metric space and $T:X\to X$ continuous. For $n \in \mathbb{N}$ and $\epsilon>0$ call a set $E \subseteq X$ **$(n,\epsilon)$-separated** if for all distinct $x,y \in E$ there is $0\le k<n$ with $d(T^kx,T^ky)>\epsilon$, and let $s_n(\epsilon)$ be the largest cardinality of such a set; call $F$ **$(n,\epsilon)$-spanning** if the balls $B_{n,\epsilon}(x)=\{y:\max_{0\le k<n}d(T^kx,T^ky)<\epsilon\}$ with $x \in F$ cover $X$, and let $r_n(\epsilon)$ be the least cardinality of such a set. Then

$$
\boxed{\;h_{\mathrm{tpl}}(T)=\lim_{\epsilon\to0}\limsup_{n\to\infty}\frac1n\log s_n(\epsilon)=\lim_{\epsilon\to0}\limsup_{n\to\infty}\frac1n\log r_n(\epsilon)\;},
$$

and the two limits agree with the definition by covers.

*Proof (sketch).* The Bowen balls are the atoms of the cover $\mathcal U^n$ for a cover by $\epsilon$-balls, so a subcover of the latter of least cardinality is an $(n,\epsilon)$-spanning set and a separated set injects into a subcover; this gives the comparison of $N(\mathcal U^n)$ with $r_n(\epsilon)$ and $s_n(\epsilon)$ up to the constants that disappear under $\frac1n\log$ and the limit $\epsilon\to0$.

### Properties and Computations

**Theorem (properties of entropy).** Let $X,Y$ be compact metric spaces and $T,S$ continuous maps.

(i) If $(X,T)$ and $(Y,S)$ are topologically conjugate, then $h_{\mathrm{tpl}}(T)=h_{\mathrm{tpl}}(S)$; the entropy is a conjugacy invariant.

(ii) $h_{\mathrm{tpl}}(T^k)=k\,h_{\mathrm{tpl}}(T)$ for $k \ge1$, and $h_{\mathrm{tpl}}(T^{-1})=h_{\mathrm{tpl}}(T)$ for a homeomorphism.

(iii) $h_{\mathrm{tpl}}(T\times S)=h_{\mathrm{tpl}}(T)+h_{\mathrm{tpl}}(S)$ for the product system; for a factor map the entropy does not increase, $h_{\mathrm{tpl}}(S)\le h_{\mathrm{tpl}}(T)$.

(iv) $h_{\mathrm{tpl}}$ is neither continuous nor upper semicontinuous in the $C^0$ topology: a horseshoe supported in a disc of radius $\epsilon$ and extended by the identity outside that disc is a homeomorphism whose entropy is at least $\log2$, and as $\epsilon\to0$ these converge uniformly to the identity, whose entropy is $0$. Upper semicontinuity does hold on the space of $C^\infty$ maps, by the theorems of Yomdin and Newhouse. An expansive system has finite entropy: a finite cover by balls of radius less than the expansivity constant is a generator, the atoms of its unlimited refinement are single points, and $h_{\mathrm{tpl}}(T)=h(T,\mathcal U)\le\log N(\mathcal U)$.

*Proof (sketch).* (i) and (ii) are immediate from the definition by covers, using $T^{k}$ and the natural covers; (iii) follows from the multiplicativity of the number of subcovers in the product, with the logarithm converting the product into a sum; (iv) the failure of upper semicontinuity is exhibited by the horseshoe in a disc of radius $\epsilon$, whose entropy $\log2$ does not depend on $\epsilon$, while the limit is the identity of entropy $0$; the finiteness for an expansive system is the generator argument above.

**Example (rotation and shift).** (i) If $T$ is an isometry of a compact metric space, then $h_{\mathrm{tpl}}(T)=0$: a cover by balls of radius $\epsilon/2$ is carried to covers by balls of the same radius, and $H(\mathcal U^n)\le H(\mathcal U)$, so the entropy vanishes. In particular every rotation of the circle and every translation of the torus has entropy zero.

(ii) The full shift on $d$ symbols has $h_{\mathrm{tpl}}(\sigma)=\log d$; the counting of the $n$-blocks gives $d^n$ and the logarithm divided by $n$ tends to $\log d$. The entropy of a subshift is computed by the growth of its language, and the entropy of a subshift of finite type is the logarithm of the spectral radius of its transition matrix; these computations belong to *Symbolic Dynamics*.

(iii) The doubling map $x\mapsto2x\bmod1$ has entropy $\log2$, by the conjugacy with the full two-shift modulo the countable set of dyadic rationals; the entropy is finite and positive, and it is the topological measure of the exponential growth of the number of orbits distinguishable at resolution $\epsilon$.

**Theorem (variational principle).** Let $X$ be a compact metric space and $T:X\to X$ continuous. Then

$$
\boxed{\;h_{\mathrm{tpl}}(T)=\sup_{\mu}h_\mu(T)\;},
$$

the supremum being over the $T$-invariant Borel probability measures and $h_\mu$ the measure-theoretic entropy; the supremum is attained for every expansive system. The measure-theoretic entropy, the ergodic decomposition and the existence of measures of maximal entropy are the subject of *Ergodic Theory*, and the variational principle is quoted there from the standard theory.


## Summary

Topological entropy is the asymptotic growth rate of the number of distinguishable orbit segments; it is a conjugacy invariant, is additive under products and vanishes for isometries. Bowen's formulation by $(n,\epsilon)$-separated and spanning sets agrees with the cover definition. The variational principle identifies the topological entropy with the supremum of the measure-theoretic entropies of invariant measures.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal U$ | Finite open cover |
| $N(\mathcal U)$ | Least cardinality of a subcover |
| $\mathcal U^n$ | Join $\bigvee_{i=0}^{n-1}T^{-i}\mathcal U$ |
| $h(T,\mathcal U)$ | Entropy with respect to the cover |
| $h_{\mathrm{tpl}}(T)$ | Topological entropy |
| $s_n(\epsilon)$, $r_n(\epsilon)$ | $(n,\epsilon)$-separated and spanning numbers |
| variational principle | $h_{\mathrm{tpl}}(T)=\sup_\mu h_\mu(T)$ |

## Further Reading

- Peter Walters, *An Introduction to Ergodic Theory* (Springer, 1982), for topological entropy and the variational principle.
- Rufus Bowen, "Entropy for group endomorphisms and homogeneous spaces", *Transactions of the American Mathematical Society* 153 (1971), 401–414.
- Mike Hurley, "Variational principles for topological entropies", *Ergodic Theory and Dynamical Systems* 15 (1995), 617–642.
