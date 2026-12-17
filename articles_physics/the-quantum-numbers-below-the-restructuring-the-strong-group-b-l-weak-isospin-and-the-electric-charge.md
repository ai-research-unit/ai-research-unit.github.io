# __The Quantum Numbers Below the Restructuring: The Strong Group, $B-L$, Weak Isospin and the Electric Charge__


----> <a href="../articles_physics_simplified/the-quantum-numbers-below-the-restructuring-the-strong-group-b-l-weak-isospin-and-the-electric-charge_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Which charges survive the chain exactly, which survive only above a scale, and by what criterion? Is there one rule that decides all of them?

**The answer.**

$$
\boxed{\;
\text{a symmetry charge is conserved}\iff\text{its generator annihilates the vacuum}
\iff\text{it is in }\mathfrak h
\iff\text{its boson is massless},
\;}
$$

$$
\boxed{\;
\underbrace{Q}_{\text{exact}},\quad
\underbrace{\text{strong}}_{\text{exact, confined}},\quad
\underbrace{B-L}_{\text{eigenvalue fixed, charge lost at }M_{\mathrm{VR}}},\quad
\underbrace{T_{3L},T_{3R},Y}_{\text{broken at }M_W,\ M_{\mathrm{VR}},\ M_W}.
\;}
$$

**The single idea.** Conservation and masslessness are the same condition. A generator that annihilates the vacuum gives a massless boson *and* a conserved charge, and a generator that does not gives a massive boson *and* a charge that is no longer a symmetry. So the table of conserved charges is the table of massless bosons read as quantum numbers, and there is nothing to compute twice. No charge escapes the criterion, and $B-L$ looks as though it does. Its boson is the $Z_R$, and its eigenvalue never moves; that is why it is easy to write as though it survived the restructuring. The $B-L$ section below shows that it does not, and that what survives in its place is $B$, by accident of the content.

**What the article establishes.** The criterion and its proof; the table of charges with the scale at which each is lost; the two charges that survive — the strong charge and the electric charge — with the different senses in which they survive; the exact status of $B-L$; the reason $B$ and $L$ separately are not symmetries and why the proton is stable anyway; the charges that are accidents of the field content; and the anomalous combination.

What the article does not establish. No dynamics and no decay rate. The proton's stability is treated in [Six Leptoquarks Above $M_{\mathrm{VR}}$](six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.html), and the sphaleron statement in [Three Gaps in the Standard Model: Dark Matter, Baryogenesis and the Sphaleron](three-gaps-in-the-standard-model.html).

**Where the masses are.** [The Restructuring of the Primordial Model](the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html) lists the bosons. This article is the same list read as charges.

## The Criterion

One condition, four equivalent statements, one proof.

**1.1 The statement.** Let $Q$ be a symmetry generator and $\Xi_0$ the vacuum. For the matrix field, which transforms in the adjoint, $Q$ generates a symmetry of the vacuum if and only if $[Q,\Xi_0]=0$. For a field in a fundamental representation, the same statement is $Q\omicron_{\mathrm{hgs},0}=0$. The two forms are one criterion written for the object that carries the vacuum.

**1.2 The proof.** A matrix field transforms as $\Xi\mapsto e^{i\theta Q}\Xi e^{-i\theta Q}$, so for infinitesimal $\theta$ the change is $i\theta[Q,\Xi_0]$; the vacuum is invariant if and only if $[Q,\Xi_0]=0$. A vector transforms as $\omicron_{\mathrm{hgs}}\mapsto e^{i\theta Q}\omicron_{\mathrm{hgs}}$, so its condition is $Q\omicron_{\mathrm{hgs},0}=0$.

1.3 The equivalence with masslessness. The mass matrix is $M^{2}_{XY}=\operatorname{tr}([X,\Xi_0]^\dagger[Y,\Xi_0])$, so $[Q,\Xi_0]=0$ is exactly the vanishing of the row and column of $Q$. Same equation, two readings: a conserved charge and a massless boson.

1.4 The converse, and its warning. A charge whose generator does not leave the vacuum invariant is not conserved. That is a strong statement: it says the corresponding current has a divergence proportional to the Goldstone field, and the charge is not a well-defined operator on the physical Hilbert space. The charge is not "approximately conserved"; it is not defined.

1.5 What the criterion does not cover. It applies to symmetry charges, and it is silent about global symmetries that are not made local. Those are discussed in §*The Charges That Are Merely Accidental*, and their status is different in kind.

## The Table of Charges and Their Fates

**Six charges, three fates.**

| charge | generator | exact above | exact below | lost at | reason |
|---|---|---|---|---|---|
| electric, $Q$ | $T_{3L}+Y$ | below $M_W$ only | at every scale below $M_W$ | never below $M_W$ | it annihilates both vevs |
| the strong charge | $\mathfrak{su}(3)$ | at every scale | at every scale | never | $X e_t=0$ |
| $B-L$ | the surviving $\mathrm{SU}(4)$ Cartan | as a direction of $\mathrm{SU}(4)$ above $M_{\mathrm{VR}}$ | no | $M_{\mathrm{VR}}$ | the matrix vacuum has $[B-L,\Xi_0]=0$; the stage doublet lies on the lepton line with $B-L=-1$, so $[B-L,\Delta_R]=-\Delta_R\neq0$ |
| $T_{3R}$ | $\sigma_{3}/2$ | above $M_{\mathrm{VR}}$ | no | $M_{\mathrm{VR}}$ | the right line is a $T_{3R}$ eigenstate, not an eigenstate of the other two |
| $Y$ | $T_{3R}+\tfrac12(B-L)$ | above $M_W$ | no | $M_W$ | the left line breaks it |
| $T_{3L}$ | $\tau_{3}/2$ | above $M_W$ | no | $M_W$ | the left line is a $T_{3L}$ eigenstate |

**2.1 The reading.** Above its breaking scale each charge is exact and its boson is massless. Below it, the charge is not a symmetry and the boson is massive. There is no intermediate status.

2.2 The apparent exception of $Q$. $Q$ is written as a combination of $T_{3L}$ and $Y$, both of which are broken at $M_W$, and yet $Q$ survives. That is not a contradiction: the combination is the one direction that annihilates the vacuum, and the two ingredients annihilate it only in that combination. A sum of two broken generators can be unbroken; a single one cannot be.

**2.3 The rank statement.** At each step the rank of the conserved charge lattice is the rank of $\mathfrak h$: $3\to5\to4\to3$. The number of independent conserved Cartan charges is that rank, and it is why there are three at the bottom and not more. The rank rises at the first step, because the two weak $\mathrm{SU}(2)$ factors arrive — the right with the doublet index, the left by the separate chiral assumption — and bring their Cartans; it falls back to four in the same vacuum, because the right factor is broken there; and it falls to three at $v$, because a broken $\mathrm{SU}(2)_L$ leaves a single abelian direction. Rank five exists at $M_{\mathrm{VR}}$ and has no width.

## The Strong Group: Exact and Confined

Three different senses of "survives", and the strong charge has two of them.

3.1 The strong charge is exact. $\mathfrak{su}(3)\subset\mathfrak h_i$ at every stage, so the eight strong charges are conserved at every scale. No step of the chain touches them.

3.2 The strong charge is confined. Conserved does not mean realised. The physical states are singlets, so no state carries a strong charge, and the conservation law is realised as the absence of non-singlet asymptotic states rather than as a selection rule among them.

3.3 Why the two statements are compatible. A conserved charge can be realised trivially on the physical spectrum. The strong charge is the standard example, and it is the reason "the strong charge is conserved" and "there are no free quarks" are both true.

3.4 The consequence for the model. Because the strong group is a stabiliser at every scale, no step of the chain can make a non-singlet state light in a way that would show up as a free particle. The confinement statement is [Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The $\mathrm{SU}(3)$ Wall, Restated](quantum-chromodynamics-as-the-residual-of-su4.html).

## $B-L$: A Fixed Eigenvalue at Every Scale, a Charge Broken at $M_{\mathrm{VR}}$

The charge that is the article's hardest case, because its number never moves while its symmetry does.

4.1 Inside $\mathrm{SU}(4)$ it is a direction; the $M_{\mathrm{VR}}$ step promotes it to a factor with no interval attached. $B-L$ is a Cartan generator of the simple group and carries no coupling of its own, so there is no scale above $M_{\mathrm{VR}}$ at which it is a separate local symmetry. The spatial half of the restructuring leaves it in the residual group, $\mathrm{SU}(3)_c\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R\times\mathrm{U}(1)_{B-L}$ at rank five and dimension fifteen ([Matching at $M_{\mathrm{VR}}$](matching-at-m-c.html)). That group has no interval of scales: the doublet half of the same vacuum breaks it at once (§4.2), so the factor is a statement about the residual algebra and never about a range of energies.

4.2 The restructuring does two things to it, and they must be told apart. The spatial part of the vacuum, $iD$, commutes with $B-L$: the corner is in the stabiliser, so the six generators that become heavy do not include it, and the sextet's $\pm\tfrac43$ are eigenvalues of a generator the $M_{\mathrm{VR}}$ step leaves alone. The matrix vacuum therefore preserves $B-L$, $[B-L,\Xi_0]=0$. The stage doublet is the object that does not. Its vacuum $\Delta_R=(0,v_R)$ lies on the lepton line, where $B-L=-1$ and $T_{3R}=+\tfrac12$, so $[B-L,\Delta_R]=-\Delta_R\neq0$. By the criterion of §*The Criterion*, $B-L$ is not conserved below $M_{\mathrm{VR}}$ — and by §1.4 it is not approximately conserved either: it is not defined.

4.3 What does annihilate the vacuum is hypercharge. $Y_{\mathrm{interval}}=T_{3R}+\tfrac12(B-L)$ gives $\tfrac12-\tfrac12=0$ on that line, so $Y$ is the unbroken direction and $B-L$ alone is not. Below $M_{\mathrm{VR}}$ the exact symmetry charges are the strong charge, $Y_{\mathrm{interval}}$, and — below $v$ — $Q$. The charge that survives in $B-L$'s place does so by accident: $B$, because the renormalisable Lagrangian contains no operator that violates it once the leptoquarks are gone (§*The Charges That Are Merely Accidental*).

4.4 The eigenvalue is what does not move, and it is a different statement. $B-L$ takes the same values at every scale — $-1$ on the lepton line, $\tfrac13$ on the three spatial lines — because an eigenvalue is a property of an array and not of the vacuum, and no mixing between $W_{L,3}$, $W_{R,3}$ and $B'$ changes a diagonal entry of $B'$. "The chain never renormalises $B-L$" is true; "$B-L$ is conserved below $M_{\mathrm{VR}}$" is false, and the two are easy to run together because both are sentences about a number that stays put.

4.5 The breaking is wanted twice over, and it costs no Goldstone. A Majorana mass for the right-handed neutrino carries $B-L=-2$, so it needs a vacuum that breaks the charge — and the restructuring supplies one. That is the seesaw's licence, and it is the same vev that breaks $\mathrm{SU}(2)_R$ ([The Seesaw Mechanism](the-seesaw-mechanism-and-majorana-mass-in-biquaternionic-form.html)). And because the broken direction was a direction of a *representative* group above $M_{\mathrm{VR}}$, the would-be Goldstone is eaten: it is the longitudinal mode of the $Z_R$, whose mass $\tfrac58g^2v_C^2$ is the neutral sector's ([The Weak Sector Below $M_{\mathrm{VR}}$](the-weak-sector-below-m-c-three-neutrals-of-rank-two-a-charged-pair-and-rho-equals-one.html)).

4.6 Compared with the Standard Model. There $B-L$ is an accidental global symmetry from the start and is never made local, and it is broken only by the Weinberg operator at dimension five. Here it is a redundant direction above $M_{\mathrm{VR}}$, broken at $M_{\mathrm{VR}}$, and accidental below it — the exact opposite order of statuses, with the same low-energy consequence, because the residual violation below $M_{\mathrm{VR}}$ is again of dimension five and suppressed by the same scale.

## $B$ and $L$ Separately

The charges that are not symmetries, and the reason the proton is stable anyway.

**5.1 The violation.** Above $M_{\mathrm{VR}}$ the leptoquark vertex couples a quark to a lepton, and the connection that mediates it carries $B-L=\pm\tfrac43$ and no baryon number. So $B$ alone and $L$ alone are explicitly broken by the connection coupling; above $M_{\mathrm{VR}}$ only $B-L$ is a symmetry of the sector — and the vacuum breaks even that one, at the same scale, by §4.2.

5.2 The size of the violation. Below $M_{\mathrm{VR}}$ the mediator is gone and the violation appears as dimension-six operators suppressed by $1/M_{\mathrm{VR}}^{2}$. So $B$ and $L$ are violated at low energy by an amount that is small because $M_{\mathrm{VR}}$ is large, not because a symmetry protects them.

5.3 Why there is no proton decay. A proton decay operator needs a mediator that couples two quarks: a diquark. The representative leptoquarks carry $B-L=\pm\tfrac43$, and a diquark coupling would need $B-L=\pm\tfrac23$, because two quarks have $B-L=\tfrac23$. The charge forbids the vertex, and the model contains no scalar with the right $B-L$ to supply it. The proton's stability is therefore a consequence of the charge of the leptoquarks, not of a baryon-number symmetry.

**5.4 The honest qualification.** "No proton decay" means no dimension-six connection-mediated decay in the minimal content. Operators of higher dimension, or new scalars, could change it, and the bound on $M_{\mathrm{VR}}$ from the operators that do exist is in [Six Leptoquarks Above $M_{\mathrm{VR}}$](six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.html).

## The Charges That Are Merely Accidental

Not every conserved number is a symmetry of the vacuum. Three examples, and one warning.

**6.1 What "accidental" means.** A charge that is conserved because the renormalisable Lagrangian contains no operator violating it, given the field content and the local symmetries. It is not imposed; it follows.

6.2 The examples, and one that is not one. Baryon number below $M_{\mathrm{VR}}$ is accidental: no renormalisable operator violates it once the leptoquarks are removed, and the leading violation is of dimension six. **Lepton number is not accidental here.** The right-handed neutrino is a symmetry singlet below $M_{\mathrm{VR}}$, its Majorana mass carries $B-L=-2$, and the vacuum has already broken the charge that forbade it — so $L$ is broken at dimension three, with no suppression at all. That is the seesaw, and it is why the neutrino mass is the one place the framework's broken charge shows.

**6.3 The warning.** An accidental charge has no reason to survive a change of content, and a model that relies on one is relying on the absence of a term rather than on a symmetry. The proton's stability rests on one of these, on $B$ below $M_{\mathrm{VR}}$, and §*$B$ and $L$ Separately* says why the resting is nevertheless firm: the forbidden vertex is forbidden by $B-L$, and $B-L$ is a direction of the symmetry group above the scale that would supply a diquark.

**6.4 The flavour charges.** The generation numbers are accidental in the same sense, and their violation is the Yukawa sector's business: [The Yukawa Sector of the Primordial Model: One Matrix and Its Diagonalisation](the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.html).

## The Anomalous Combination

One combination is violated by non-perturbative effects, and it is not $B-L$.

**7.1 The statement.** In the Standard Model the combination $B+L$ is violated by sphalerons while $B-L$ is not. The same holds here below $M_{\mathrm{VR}}$, because the field content and the symmetry group restricted to the Standard-Model factors are the same. The anomalous statement is about the coefficients of the currents, not about the vacuum, so the breaking of §4.2 does not touch it: the triangle coefficient of $B-L$ vanishes whether or not a vev carries the charge. What the breaking does change is the *kind* of protection — accidental rather than representative — and the leading explicit violation is the dimension-five Weinberg operator, suppressed by the restructuring scale.

**7.2 Why $B-L$ escapes.** Its current has vanishing anomaly coefficients. The triangle coefficient of $B-L$ cancels inside a generation for the same reason every other anomaly does, the trace $\operatorname{tr}_{\mathbf4}(B-L)=0$ over the four entries of the carrier. So the current is conserved even where it is only global, and the sphaleron has nothing to act on. Above $M_{\mathrm{VR}}$ the direction is inside a simple group and there is no separate current to discuss.

**7.3 Why it matters.** Sphaleron violation of $B+L$ with $B-L$ conserved is the mechanism that makes leptogenesis possible and that erases a $B+L$ asymmetry. Its absence for $B-L$ is what leaves an asymmetry to survive. Below $M_{\mathrm{VR}}$ the conservation is exact at the level of the anomaly and approximate at the level of the operators, and the second half is the qualification §4.2 puts on the first. The details are [Three Gaps in the Standard Model: Dark Matter, Baryogenesis and the Sphaleron](three-gaps-in-the-standard-model.html).

## The Checks

**Six checks.**

| check | computation | result |
|---|---|---|
| the criterion | $QΞ_0=0$ | equivalent to a zero row of $M^{2}$ |
| the rank | $3\to5\to4\to3$ | two gained and one lost at $M_{\mathrm{VR}}$, one lost at $M_W$ |
| the two steps at $M_W$ | $T_{3L}$ and $Y$ broken, $Q$ conserved | a sum of two broken generators can be unbroken |
| the $B-L$ of the leptoquarks | $\pm\tfrac43$ against $\pm\tfrac23$ for a diquark | the diquark vertex is forbidden |
| the $B-L$ status | a redundant direction above $M_{\mathrm{VR}}$, broken at $M_{\mathrm{VR}}$ | the eigenvalue never changes; the charge is lost |
| the anomaly of $B-L$ | $\operatorname{tr}_{\mathbf4}(B-L)=0$ | no anomalous violation |

## Distinctions That Are Easy to Lose

**Three pairs.**

**8.1 Conserved and realised.** The strong charge is conserved and has no non-singlet asymptotic states. A charge can be exact and act trivially on the spectrum.

8.2 Made local, broken, accidental. $B-L$ is made local above $M_{\mathrm{VR}}$ and broken at $M_{\mathrm{VR}}$; $B$ is accidental below $M_{\mathrm{VR}}$ and violated at dimension six; $L$ is broken at dimension three by the right-handed neutrino's mass. Three statuses, and the third is the one that produces a measured number, because a dimension-three term is not suppressed (the seesaw article has it).

**8.3 Broken and violated.** A broken symmetry charge is not defined on the physical Hilbert space. A violated global charge is defined and its non-conservation is a computable rate. The words are not interchangeable, and §*The Criterion* is where the difference is made.

## Summary

**The criterion.** A symmetry charge is conserved exactly when its generator annihilates the vacuum — the same condition as a massless boson.

**The survivors.** $Q$ and the strong charge, and with them $B$ by accident of the content. **$B-L$ is not one of them**: its eigenvalue is fixed at every scale, but the restructuring that breaks $\mathrm{SU}(2)_R$ breaks it, and the Majorana neutrino mass is the price and the payoff.

**The casualties.** $T_{3R}$ and $B-L$ at $M_{\mathrm{VR}}$; $T_{3L}$ and $Y$ at $M_W$; $L$ just below $M_{\mathrm{VR}}$, through the right-handed neutrino's mass. **$B$ is never one of them** — it is not broken at all, and it is accidental, which is a weaker thing than conserved.

**The proton.** Stable because the leptoquarks carry $B-L=\pm\tfrac43$ and cannot couple two quarks, not because $B$ is a symmetry.

**The anomaly.** $B+L$ violated by sphalerons, $B-L$ not.

## Summary of Notation

| symbol | meaning |
|---|---|
| $Q$ | the electric charge, $T_{3L}+Y$ |
| $B-L$ | baryon number minus lepton number; a direction of $\mathrm{SU}(4)$, broken at $M_{\mathrm{VR}}$ |
| $T_{3L}$, $T_{3R}$, $Y$ | the three broken Cartan charges |
| $\mathfrak h$ | the algebra of conserved charges at a given stage |
| $M^{2}_{XY}$ | the connection mass matrix whose kernel is $\mathfrak h$ |
| $\Delta B$, $\Delta L$ | the changes a leptoquark vertex would produce |

## Further Reading

- [The Restructuring of the Primordial Model](the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html). The same criterion read as a mass spectrum.
- [Six Leptoquarks Above $M_{\mathrm{VR}}$](six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.html). The $B-L$ of the leptoquarks and the absent diquark channel.
- [Charge Quantisation from the Fourth Line: One Trace, One Third](charge-quantisation-from-the-fourth-line-one-trace-one-third.html). Where the charge lattice comes from.
- [Three Gaps in the Standard Model: Dark Matter, Baryogenesis and the Sphaleron](three-gaps-in-the-standard-model.html). The anomalous combination and its consequences.
- [Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The $\mathrm{SU}(3)$ Wall, Restated](quantum-chromodynamics-as-the-residual-of-su4.html). The strong charge exact and confined.
