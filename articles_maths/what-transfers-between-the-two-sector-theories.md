# __What Transfers Between the Two Sector Theories__

## Introduction

The general theory of the two sectors contains statements of four kinds: those true on both sectors verbatim, those that change sign or type under an exchange, those that are present on one sector only, and those special to an instance that do not transfer. This article collects the four lists, gives the proof or the counterexample for each entry, and compares with the biquaternion series where every question has a concrete answer. The instance comparison is [What Transfers and What Does Not](synthesis-what-transfers-and-what-does-not.html); the general single-sector theory is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html); the exchange is [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. Hypotheses (H-iso), (N-iso), (N-mult), (H-compat), (trace) and (fs) are named where used.

## The Four Classes

**Theorem (transfer classification).** Let $s\in\{+1,-1\}$ denote the sector $A^{s}$.

**(T1) True on both sectors verbatim.**
- The sector decomposition $A=A^{+}\oplus A^{-}$, the eigenspace description, the product inclusions and the symmetry $\sigma^{2}=\mathrm{id}$.
- $x\in A^{s}\Rightarrow x^{2}\in A^{+}$ (for both $s$; the square of either sector lands in $A^{+}$).
- The restrictions $N^{s}$, $H^{s}$ and their polar forms; the positivity of $H^{s}$; the radical formula.
- The reduced polynomial, its discriminant and the Vieta formulas for degree-two elements of either sector.
- $N(xy)=N(x)N(y)$ and $N(x^{2})=N(x)^{2}$ when (N-mult) holds.
- The invariance $\mathrm{Ad}_u$: it preserves each sector, the trace, $P$, the reduced polynomial and $N$ (under (N-mult)), and the positive cone.
- The congruence $C_g$ preserves each sector and $N$ (under (N-mult) and the matching (N-iso)).
- The squaring map $S(x)=x^{2}$ from either sector into $A^{+}$ and its derivative $dS_x(h)=xh+hx$.

**(T2) Changes sign or type under an exchange.**
- For the central exchange $J=L_j$: $N(Jx)=N(j)N(x)$, so the sign of $N$ changes by $N(j)=\pm1$; the level sets are exchanged with a possible sign flip in the inertia indices (the inertias are preserved if $N(j)>0$ and swapped if $N(j)<0$).
- $P(Jx)=-P(x)$ and $\Delta(Jx)=-\Delta(x)$; the trace coefficient scales by $j$ and the constant coefficient by $-1$.
- The real-root versus purely-imaginary-root type in the complexified quadratic instances.
- The forms $P$ and $\mathrm{Kr}$ on the sectors: their signs relative to $H$ and $N$ are opposite in the biquaternion instance, and in general no sign is prescribed without the collapse hypotheses.

**(T3) Present on one sector only.**
- The unit $1$ lies in $A^{+}$ and $A^{-}$ is not unital.
- The idempotents: $0$, $1$ and possibly non-trivial idempotents lie in $A^{+}$; $A^{-}$ has no non-zero idempotent (proved in [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html)).
- The positive cone $C_+$ is a subset of $A^{+}$ and its order is an order on $A^{+}$; $A^{-}$ carries no cone of sums $a\sigma(a)$, and $C_+\cap A^{-}=\{0\}$.
- The symmetrised product closes on $A^{+}$ and maps $A^{-}\times A^{-}$ into $A^{+}$; the Jordan-type structure with the cone is on $A^{+}$. The commutator closes only on $A^{-}$ (while $[A^{+},A^{+}]\subseteq A^{-}$ and $[A^{+},A^{-}]\subseteq A^{+}$); the Lie-theoretic reading of $A^{-}$ is the one used in Material Theory.
- The correspondence between scaled idempotents and the null cone involves $A^{-}$ and $A^{+}$ together and requires the anti-fixed central scalar (complexified case).
- The positive cone and the state-like normalised elements belong to the informational side; the material side is the domain of the squaring map and of the congruence orbits.

**(T4) Special to an instance and not transferring.**
- The identities $P=\pm H$ and $\mathrm{Kr}=\pm N$ on the sectors are consequences of the collapse hypotheses, not general theorems; the split quaternion algebra gives $P$ not proportional to $H$ on $A^{-}$ (the trace form has signature $(2,1)$ while $H$ is positive definite), and the quaternion algebra has no exchange at all while the biquaternion algebra has one.
- The rank-one parametrisation of the material N-null cone by Hermitian projections requires a rank-two matrix structure and a complexified centre; in the quaternion algebra the material N-null cone is empty (positive definite norm), and in the matrix algebras the cones are empty for the trace form.
- The anti-fixed (purely imaginary) linear coefficient on $A^{-}$ is special to a complexified centre; in the quaternion and split-quaternion material sectors the coefficients are real and the linear coefficient vanishes there (the quaternion roots are nevertheless purely imaginary).
- The Lorentz-cone identification of the positive cone is special to the biquaternion instance.
- The non-existence of non-zero nilpotents in $A^{-}$ is special to the quaternion and biquaternion material sectors; the split quaternion algebra has non-zero square-zero matrices in its material sector.
- The claim that the positive cone is pointed is not general: the split quaternion algebra has $C_+=\mathbb R I$.

*Proof.* (T1): each item is proved for a general sector in the article cited in the text or in the corresponding article of the series; the proofs use only the involution and the named hypotheses. (T2): the central exchange computations are in [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html) and [The Discriminant on the Two Sectors](the-discriminant-on-the-two-sectors.html). (T3): the unit and idempotent statements are in [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html), the cone statements in [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). (T4): the counterexamples are the quaternion, split-quaternion and matrix computations of the instance articles of this series.

## The Comparison Table

| property | informational sector $A^{+}$ | material sector $A^{-}$ | under an exchange |
| --- | --- | --- | --- |
| unit $1$ | yes | no | $J(1)=j$ is not $1$ (the exchange is linear, not unital); preserved by $\mathrm{Ad}_u$ |
| idempotents | $0,1$, possibly more | only $0$ | $J$ sends idempotents to scaled idempotents in the complexified case |
| non-zero nilpotents | possible | possible in general; absent in $\mathbb H$ and $\mathbb B$ | not preserved by $J$ in general |
| commutator bracket | maps to $A^{-}$ | closes | preserved by $\mathrm{Ad}_u$, not by general $C_g$ |
| symmetrised product | closes | maps to $A^{+}$ | not closed on $A^{-}$ |
| positive cone | $C_+$ | none | $S$ maps into $-C_+$ |
| norm $N$ | $N^{+}$ | $N^{-}$ | multiplied by $N(j)=\pm1$ for the central exchange |
| trace $\tau$ | $\tau^{+}$ | $\tau^{-}$ (zero in the real quadratic case) | multiplied by $j$ for the central exchange |
| discriminant | $\Delta^{+}$ | $\Delta^{-}$ | sent to $-\Delta$ for the central exchange |
| spectrum type | real/complex as the coefficients | same, with parity if the centre is complexified | exchanged with the real/imaginary dichotomy in the biquaternion case |
| group action | $U_\sigma$ and $G_N$ | $U_\sigma$ and $G_N$ | preserved by the exchange when it respects the group data |

## The Biquaternion Comparison

In the biquaternion instance the four classes have the following content: (T1) the two sectors share the involution, the norm identity, the characteristic quadratic and the squaring map; (T2) the central exchange $J=L_{ie_t}$ negates $N$ and $P$, preserves $H$ and $\mathrm{Kr}$, and sends $\Delta$ to $-\Delta$, exchanging real and purely imaginary spectra; (T3) the positive cone and the idempotents live on $\mathbb B_\Psi$, the null cone, the scaled idempotents and the squaring-map domain on $\mathbb B_\Phi$; (T4) the collapse $P=\pm H$, $\mathrm{Kr}=\pm N$, the rank-one parametrisation, the Lorentz cone and the absence of nilpotents are special to the algebra $\mathbb B$ and are not hypotheses of the general theory. The instance list is [What Transfers and What Does Not](synthesis-what-transfers-and-what-does-not.html).

## Summary

The statements valid on both sectors are those proved from the involution and the two forms without a choice of a sign of the norm or of a trace coefficient; the statements that change sign or type under the exchange are the norm, the discriminant, the companion forms and the type of the spectrum; the structures present on one sector only are the unit, the idempotents, the positive cone and the Jordan-type symmetrised product on $A^{+}$, against the Lie algebra and the scaling correspondence of $A^{-}$; and the identities and parametrisations special to the biquaternion, quaternion and matrix instances do not transfer to the general theory.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| (T1) | statements true on both sectors verbatim |
| (T2) | statements changing sign or type under an exchange |
| (T3) | structures present on one sector only |
| (T4) | statements special to an instance |

## Further Reading

- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html), [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html). The single-sector theory of $A^{-}$.
- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The sector decomposition and the product split.
- [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html). The sign changes under the central exchange.
- [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The one-sided cone.
- [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html). The one-sided idempotents and the scaling correspondence.
- [What Transfers and What Does Not](synthesis-what-transfers-and-what-does-not.html). The biquaternion instance.
