# __Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone__

## Introduction

A **measurement** of the reduced biquaternion algebra $A=\mathbb C\oplus\mathbb C$ is an assignment of a probability to each outcome, affine in the state, of the Born form $\rho\mapsto\tau(\rho e)$ with $e$ an **effect**, i.e. an element of the cone with $1-e$ in the cone. This article develops the effects, the two-outcome and the $n$-outcome POVMs, the Born weights, the outcome distributions and the comparison of the cone with the coordinatewise cone.

**The results.**
1. **The effects.** $E=\{e\in C_+:1-e\in C_+\}=\{0\le q_\pm\le1\}$: the **unit square** in the coordinates $(q_+,q_-)$, i.e. the order interval $[0,1]$; its extreme points are $0,\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--},1$.
2. **The Born weights.** For the state $\rho(p)$ and the effect $e=(e_+,e_-)$: $\tau(\rho e)=pe_++(1-p)e_-\in[0,1]$; the map $(p,e)\mapsto\tau(\rho e)$ is bilinear in $(p,e)$ and is a probability.
3. **The POVMs.** A **POVM** is a finite family $(e_j)$ of effects with $\sum_je_j=1$; in the coordinates it is a family of pairs $(e_{j+},e_{j-})\in[0,1]^{2}$ with $\sum_je_{j+}=1=\sum_je_{j-}$: a pair of probability vectors; the outcome probabilities are $p_j=pe_{j+}+(1-p)e_{j-}$.
4. **The two-outcome measurements.** A POVM $(e,1-e)$: the outcome distribution $(pe_++(1-p)e_-,\ p(1-e_+)+(1-p)(1-e_-))$, a pair of two stochastic affine functions of $p$; the distributions range over the set of pairs of affine maps of the segment.
5. **The outcome distribution.** For a POVM $(e_j)$: $p_j=pe_{j+}+(1-p)e_{j-}$, $\sum_jp_j=1$; the map $p\mapsto(p_j)$ is an affine map from the segment into the simplex of $n$ outcomes; its image is the segment with endpoints $(e_{j+})_j$ and $(e_{j-})_j$ (the two "pure outcomes").
6. **The projective measurements.** The projective (sharp) two-outcome measurement: $e=\Pi_{\mathrm{id},++}=e^{2}$: the distribution $(p,1-p)$; the only sharp effects are $0$, $\Pi_{++}$, $\Pi_{--}$, $1$ (the idempotents of the algebra).
7. **The cone against the coordinatewise cone.** The effect square in the idempotent coordinates is the coordinatewise box $[0,1]^{2}$; in the real coordinates $(q_t,q'_r)$ the effects are the parallelogram $\{0\le q_t\pm q'_r\le1\}$ inside the light cone; a coordinatewise condition $0\le q_t,q'_r\le1$ would give only a quarter of that parallelogram: the algebraic order is strictly larger than the coordinatewise order in the real basis.
8. **The informationally complete measurements.** A POVM is **informationally complete** iff the map $p\mapsto(p_j)$ is injective: iff at least two outcomes with different $e_{j+}-e_{j-}$; the minimal informationally complete POVM has two outcomes with $e_+-e_-=$ nonzero, i.e. a two-outcome sharp measurement.
9. **The non-disturbing measurements.** A measurement is **non-disturbing** on a state iff it leaves the state: the only non-disturbing sharp measurement is the projective measurement on the two idempotents, under which every state of the segment is diagonal; the statistics are the classical Bernoulli statistics.

**The warning.** The cone of the effects is the orthant in the idempotent coordinates; the coordinatewise order in the real basis $(1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r})$ is strictly smaller, and a coordinatewise condition would exclude the idempotents $\Pi_{\mathrm{id},\pm\pm}$ (which have a negative real coordinate) while they are the extreme effects.

**The boundaries.** The informational sector: *The Informational Sector of the Reduced Biquaternions*; the channels: *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*; the states and entropy: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the general theory: *Finite-Dimensional Informational Theory: States, Channels and Entropy*.

**Notation.** $e=(e_+,e_-)$ an effect; $\tau(\rho e)$ the Born weight; $\rho(p)$ the state; $E=[0,1]^{2}$ the effect square; $u=\tfrac12$.

## The Effects

**Definition (effect).** An **effect** is an element $e\in A$ with $e\in C_+$ and $1-e\in C_+$.

**Theorem (the effect square).** $E=\{e:0\le e_+\le1,\ 0\le e_-\le1\}$: a closed convex square with vertices $0,\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--},1$; it is the order interval $[0,1]$ of the algebra order; its interior is $\{0<e_\pm<1\}$.

*Proof.* $e\in C_+$ is $e_\pm\ge0$; $1-e\in C_+$ is $1-e_\pm\ge0$; the vertices.

**Theorem (the sharp effects).** The **sharp** effects, $e^{2}=e$, are the four vertices $0,\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--},1$.

*Proof.* $e^{2}=e$ in the coordinates is $e_\pm^{2}=e_\pm$, i.e. $e_\pm\in\{0,1\}$.

**Theorem (the Born weight).** $\tau(\rho(p)e)=pe_++(1-p)e_-\in[0,1]$; it is affine in $p$, affine in $e$, and equals $1$ at $e=1$ for every state.

*Proof.* $\rho e$ has the coordinates $pe_\pm$, $(1-p)e_\pm$; the trace is the sum; the bounds from $0\le e_\pm\le1$.

## The POVMs

**Definition (POVM).** A **POVM** is a finite family $(e_1,\dots,e_n)$ of effects with $\sum_je_j=1$.

**Theorem (the coordinate form).** A POVM is a family of pairs $(e_{j+},e_{j-})\in[0,1]^{2}$ with $\sum_je_{j+}=1$ and $\sum_je_{j-}=1$: **two probability vectors** indexed by the outcomes; the outcome probability of the state $\rho(p)$ is $p_j=pe_{j+}+(1-p)e_{j-}$, a convex combination of the two probability vectors with weights $p,1-p$.

*Proof.* The sum condition $\sum_je_j=1$ in the coordinates is $\sum_je_{j\pm}=1$; the Born weight formula.

**Corollary (the outcome distribution).** The map $p\mapsto(p_1,\dots,p_n)$ is affine from the segment into the standard $(n-1)$-simplex; its image is the segment with endpoints the two probability vectors $(e_{j+})_j$, $(e_{j-})_j$; the distribution is a mixture of two probability vectors with weights $p$ and $1-p$.

*Proof.* $p_j=pe_{j+}+(1-p)e_{j-}$; the endpoints at $p=1,0$.

**Theorem (the two-outcome measurements).** For $n=2$: $e_1=e$, $e_2=1-e$, and the distribution is $(pe_++(1-p)e_-,\ 1-pe_+-(1-p)e_-)$; the set of two-outcome measurements is the effect square $E$; the sharp ones are the two projective measurements $\{\Pi_{++},\Pi_{--}\}$ and the trivial ones $\{0,1\}$.

*Proof.* The complement $e_2=1-e_1$; the sharpness above.

## The Projective Measurements

**Theorem (the projective measurement).** The projective measurement in the idempotent basis is the pair $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$; on the state $\rho(p)$ it gives the distribution $(p,1-p)$: the classical Bernoulli statistics of the state.

*Proof.* $\tau(\rho\Pi_{\mathrm{id},++})=p\cdot1+(1-p)\cdot0=p$; similarly $1-p$.

**Theorem (the non-disturbing property).** Every state is diagonal in the idempotent basis: $\rho=p\Pi_{++}+(1-p)\Pi_{--}$; the projective measurement leaves every state invariant and is the unique sharp measurement with that property among the sharp two-outcome POVMs (the trivial measurement $(1,0)$ leaves no state invariant except the pure ones — it leaves every state invariant only in the trivial sense).

*Proof.* The state's coordinates; the only sharp effects are the four vertices; the projective one is the only sharp pair summing to $1$ with both factors nontrivial.

## The Cone against the Coordinatewise Cone

**Theorem (the effect square in the two coordinate systems).** In the idempotent coordinates the effects are the square $[0,1]^{2}$; in the real coordinates $(q_t,q'_r)$ the effects are the parallelogram $\{0\le q_t+q'_r\le1,\ 0\le q_t-q'_r\le1\}=\{|q'_r|\le\min(q_t,1-q_t)\}$: the intersection of the light cone with its reflection about the line $q_t=\tfrac12$; the coordinatewise square $\{0\le q_t\le1,\ 0\le q'_r\le1\}$ is strictly smaller (it contains no point with $q'_r<0$, while $\Pi_{\mathrm{id},--}=(\tfrac12,-\tfrac12)$ is an extreme effect).

*Proof.* $e_\pm=q_t\pm q'_r$; the condition $0\le e_\pm\le1$; the diagonal vertices: $\Pi_{--}$ has $q_t=\tfrac12$, $q'_r=-\tfrac12$.

**Corollary (the order).** The algebraic order $e\le f$ ($f-e\in C_+$) is the coordinatewise order in the idempotent coordinates; in the real coordinates it is the order of the Lorentzian cone, not the coordinatewise order.

*Proof.* $f-e\in C_+$ iff $f_\pm-e_\pm\ge0$.

## The Informational Completeness

**Theorem (informational completeness).** A POVM $(e_j)$ is **informationally complete** iff the affine map $p\mapsto(p_j)$ is injective iff there are $j,k$ with $e_{j+}-e_{j-}\ne e_{k+}-e_{k-}$; the minimal informationally complete POVM has two outcomes with $e_+-e_-\ne0$.

*Proof.* The map is affine in $p$: $p_j-p_{k}=p(e_{j+}-e_{j-})+(e_{j-}-e_{k-})$; injectivity iff some slope $e_{j+}-e_{j-}-(e_{k+}-e_{k-})\ne0$; for two outcomes the condition is $e_+\ne e_-$.

**Theorem (the minimal one).** The projective measurement $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$ is informationally complete with two outcomes; every informationally complete POVM dominates it affinely (its outcome statistics determine $p$).

*Proof.* The projective outcome $p_1=p$; any injective affine map of the segment determines $p$.

## Summary

| object | reduced |
|---|---|
| effect | $e\in[0,1]^{2}$ in $(e_+,e_-)$ |
| sharp effects | $0,\Pi_{++},\Pi_{--},1$ |
| Born weight | $\tau(\rho e)=pe_++(1-p)e_-$ |
| POVM | two probability vectors $(e_{j\pm})_j$ |
| outcome distribution | convex mixture with weights $p,1-p$ |
| projective measurement | $(\Pi_{++},\Pi_{--})$; distribution $(p,1-p)$ |
| informational completeness | the outcome statistics determine $p$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $E$ | the effect square $[0,1]^2$ | this article |
| $(e_j)$ | a POVM | this article |
| $p_j$ | the outcome probability | this article |
| $\rho(p)$ | the state | *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy* |

## Further Reading

- [The Informational Sector of the Reduced Biquaternions](the-informational-sector-of-the-reduced-biquaternions.html), for the cone.
- [Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](reduced-biquaternion-channels-kraus-operators-choi-rank-and-the-reversible-irreversible-dichotomy.html), for the channels.
- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html), for the states.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html), for the general theory.
