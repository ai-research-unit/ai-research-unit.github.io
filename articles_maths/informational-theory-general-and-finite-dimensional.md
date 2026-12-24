# __Informational Theory: The General and the Finite-Dimensional Cases__

## Introduction

This is the lead of the category **Informational Theory** in Part V. The category has two wings. The **general wing** is the classical Shannon/asymptotic theory of finite alphabets, probability spaces and measure-preserving systems; its lead is [Classical Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html). The **finite-dimensional wing** is the theory of the informational sector $A^{+}$ of a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ with the canonical positive trace $\tau$; its lead is [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html).

**Scope and division of labour.** The first wing is Shannon's theory and its asymptotic refinements. The second is the algebraic core — states, effects, channels, registers, entropy, protocols — stated for $A$ and specialised to the matrix, quaternion and biquaternion instances. Neither wing imports physics: no physical Born rule, Hamiltonian, dynamics or spacetime enters as a hypothesis. The general-dimension theorem articles (Schmidt decomposition, MUB/Kochen–Specker, no-cloning/no-deleting in general dimension, Bell operator bounds) are physics-owned and are cited only. The common setting of the three algebraic categories of Part V — the algebra with an involution and its space, the two sectors and their decomposition, the exchange, the forms, the trace, the cone and the standing hypotheses — is [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html); it defines no state, no channel, no entropy and no probability. The sibling categories of Part V are [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html), whose wings are [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html) (the anti-fixed sector $A^{-}$ in any dimension) and [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html) (the anti-fixed complement of the finite-dimensional informational sector), and [Informational-Material Synthesis: The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html), which treats the pair $(A^{+},A^{-})$; neither defines a state, a channel or an entropy. Material Theory treats the anti-Hermitian sector $A^{-}$ derived from $A^{+}$; the general wing is [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html), the finite-dimensional wing is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html), and the derivation is [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html).

## The Two Generalities

**General-classical.** The object is a finite alphabet, a probability space or a measure-preserving system. The quantities are Shannon entropy, mutual information and capacity; the theorems are source coding, the noisy-channel coding theorem, large deviations and the entropy methods. The articles under *General Theory* are this wing.

**General-finite-dimensional.** The object is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$, equivalently a finite-dimensional semisimple complex $*$-algebra with a positive involution. By the finite-dimensional Wedderburn–Artin theorem
$$
A\cong\bigoplus_i M_{n_i}(\mathbb C).
$$
Write
$$
A^{+}=\{a\in A:a^{*}=a\},\qquad
C_+=\Bigl\{\sum_j a_j^{*}a_j\Bigr\}\subset A^{+},
$$
for the **informational sector** and its positive cone, and fix the canonical positive trace $\tau:A\to\mathbb C$, $\tau(ab)=\tau(ba)$, $\tau(a^{*}a)>0$ for $a\neq0$. A **state** is $\rho\in A^{+}$ with $\tau(\rho)=1$; the **entropy** is $S(\rho)=-\tau(\rho\log\rho)$, with $0\log0=0$. The standing hypothesis of the quantum layer is that $A$ contains a block $M_n(\mathbb C)$ with $n\ge2$; the commutative case is the classical wing. The real-type variants allow blocks $M_n(\mathbb R)$, $M_n(\mathbb C)$ as a real algebra, or $M_n(\mathbb H)$.

**Conventions.**

| Item | Convention |
|---|---|
| Entropy base | Nats in the finite-dimensional wing; bits are $S/\ln2$; every display names the base when it is not the article's default |
| State | Positive element $\rho\in A^{+}$ with $\tau(\rho)=1$ |
| Trace | Canonical positive trace $\tau$; the matrix trace in the matrix instances, $2\,\mathrm{Sc}$ in the biquaternion instance |
| Channel | Completely positive trace-preserving map $\mathcal E$ between finite-dimensional $\mathrm{C}^{*}$-algebras |
| Relative entropy | Umegaki form $D(\rho\|\sigma)=\tau\bigl(\rho(\log\rho-\log\sigma)\bigr)$ |
| Informational sector | $A^{+}$, the fixed space of the involution |
| Classical case | A commutative algebra of functions on a finite set; Shannon entropy in bits |

## The Finite-Dimensional Wing

The wing has eight subheadings in the menu. Two articles of the Foundations category, [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html), supply the prerequisites: the first defines $A^{+}$, the Hermitian decomposition, the positive cone, the order unit and the spectral resolution, and the second lists the structural requirements, classifies the finite-dimensional cases and proves that $M_2(\mathbb C)$ is the minimal complex case and $M_2(\mathbb R)$ the minimal real-type algebra with a nontrivial sector. [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html) treats states, purity, the extreme points and the rank-one projections. [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html) and [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html) treat effects, POVMs, Naimark dilation, completely positive maps, Kraus forms, Choi rank and Stinespring dilation. [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html) treats tensor powers, partial trace, reduced states and entanglement. [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html), [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html) and [Accessible Information: The Holevo Bound and Discord](accessible-information-the-holevo-bound-and-discord.html) treat entropy, the inequalities, the Holevo bound and discord. [Information Protocols: No-Cloning, Teleportation and Error Correction](information-protocols-no-cloning-teleportation-and-error-correction.html) treats the algebraic protocols. [Information Thermodynamics: Erasure, Work and the Demon](information-thermodynamics-erasure-work-and-the-demon.html) treats erasure, work and the record ledger. [Entropy Rates and Tensor Powers on an Informational Sector](entropy-rates-and-tensor-powers-on-an-informational-sector.html) treats the tensor powers and the entropy rate. The nine lifts of the classical asymptotic articles are that article and eight in *Asymptotics and Tensor Powers*: [Large Deviations on an Informational Sector](large-deviations-on-an-informational-sector.html), [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html), [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html), [Description Length on an Informational Sector](description-length-on-an-informational-sector.html), [Codes on an Informational Sector: Rate, Capacity and the Asymptotic Picture](codes-on-an-informational-sector-rate-capacity-and-the-asymptotic-picture.html), [The Method of Types on an Informational Sector](the-method-of-types-on-an-informational-sector.html), [Shearer's Inequality on an Informational Sector](shearers-inequality-on-an-informational-sector.html) and [Bit Accounting on an Informational Sector: Congruence, Dyadic Approximation and Bit Loss](bit-accounting-on-an-informational-sector.html); the overview of the lifts is [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The instances are [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html), [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html), [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html), [The Informational Sector of the Split Biquaternions](the-informational-sector-of-the-split-biquaternions.html) and [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html).

**Relation to Part VIII.** The biquaternion series [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) is the instance at
$$
A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C),\qquad
A^{+}=\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C),\qquad
\tau=2\,\mathrm{Sc}.
$$
Every finite-dimensional general article above has the biquaternion article as its specialisation; the biquaternion series is the minimal complex instance.

## Summary

The category has a classical wing and a finite-dimensional algebraic wing. The classical wing is Shannon/asymptotic; the finite-dimensional wing is the theory of $A^{+}$ inside a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ with its canonical trace, in the quantum case with a block $M_n(\mathbb C)$, $n\ge2$. The biquaternion series is the instance $\mathbb B=M_2(\mathbb C)$.

## Further Reading

- [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). The common setting of the algebraic categories of Part V.

- [Classical Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html). The classical lead, in bits.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html). The finite-dimensional lead.
- [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The structural requirements and the minimal complex and real-type cases.
- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html), [States and Positive Functionals on an Involutive Algebra](states-and-positive-functionals-on-an-involutive-algebra.html). The algebraic prerequisites.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The biquaternion instance.
