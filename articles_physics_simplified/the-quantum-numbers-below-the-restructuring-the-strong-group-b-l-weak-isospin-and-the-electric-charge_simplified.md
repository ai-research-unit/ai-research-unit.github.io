# __The Quantum Numbers Below the Restructuring: The Strong Group, $B-L$, Weak Isospin and the Electric Charge (simplified)__


----> <a href="../articles_physics/the-quantum-numbers-below-the-restructuring-the-strong-group-b-l-weak-isospin-and-the-electric-charge.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A symmetry charge is conserved if and only if its generator annihilates the vacuum — equivalently it is in $\mathfrak{h}$ (the unbroken subalgebra), equivalently its boson is massless — and on that one criterion $Q$ (the electric charge) and the strong charge survive exactly, $B-L$ (baryon number minus lepton number) keeps its eigenvalue while losing its charge at $M_{\mathrm{VR}}$, and $T_{3L}$, $T_{3R}$, $Y$ are broken at $M_W$, $M_{\mathrm{VR}}$, $M_W$ respectively.

The single idea: conservation and masslessness are the same condition. A generator that annihilates the vacuum gives a massless boson *and* a conserved charge, and one that does not gives a massive boson *and* a charge that is no longer a symmetry — so the table of conserved charges is the table of massless bosons read as quantum numbers, and there is nothing to compute twice. No charge escapes the criterion, and $B-L$ looks as though it does: its boson is the $Z_R$ (the right-handed neutral vector) and its eigenvalue never moves, which is why it is easy to write as though it survived the restructuring — it does not, and what survives in its place is $B$, by accident of the content.

What the article does not establish: no dynamics and no decay rate. Where the masses are: the restructuring article lists the bosons, and this article is the same list read as charges.

## The Load-Bearing Ideas

### 1. The criterion

Let $Q$ be a symmetry generator and $\Xi_0$ the vacuum: $Q$ generates a symmetry of the vacuum if and only if $Q\Xi_0=0$. The proof: a symmetry of the vacuum means $e^{i\theta Q}\Xi_0=\Xi_0$ for all $\theta$, which for infinitesimal $\theta$ is $Q\Xi_0=0$, and conversely $Q\Xi_0=0$ integrates to the finite statement.

The equivalence with masslessness: the mass matrix is $M^2_{XY}=\operatorname{tr}([X,\Xi_0]^{\dagger}[Y,\Xi_0])$, so $Q\Xi_0=0$ is exactly the vanishing of the row and column of $Q$ — the same equation, two readings, a conserved charge and a massless boson.

The converse, and its warning: a charge that does not annihilate the vacuum is not conserved, and that is strong — the corresponding current has a divergence proportional to the Goldstone field and the charge is not a well-defined operator on the physical Hilbert space; the charge is not *approximately* conserved, it is not defined.

What the criterion does not cover: it applies to symmetry charges, and is silent about global symmetries that are not made local — those have a different status in kind.

### 2. The table of charges and their fates

| charge | generator | exact above | exact below | lost at | reason |
| --- | --- | --- | --- | --- | --- |
| electric, $Q$ | $T_{3L}+Y$ | below $M_W$ only | at every scale below $M_W$ | never below $M_W$ | it annihilates both vevs |
| the strong charge | $\mathfrak{su}(3)$ | at every scale | at every scale | never | $Xe_t=0$ |
| $B-L$ | the surviving $\mathrm{SU}(4)$ Cartan | as a direction of $\mathrm{SU}(4)$ above $M_{\mathrm{VR}}$ | no | $M_{\mathrm{VR}}$ | the lepton line carries $B-L=-1$, so $[B-L,\Xi_0]\ne0$ |
| $T_{3R}$ | $\sigma_{3}/2$ | above $M_{\mathrm{VR}}$ | no | $M_{\mathrm{VR}}$ | the right line is a $T_{3R}$ eigenstate, not an eigenstate of the other two |
| $Y$ | $T_{3R}+\tfrac12(B-L)$ | above $M_W$ | no | $M_W$ | the left line breaks it |
| $T_{3L}$ | $\tau_{3}/2$ | above $M_W$ | no | $M_W$ | the left line is a $T_{3L}$ eigenstate |

The reading: above its breaking scale each charge is exact and its boson is massless, and below it the charge is not a symmetry and the boson is massive — there is no intermediate status. The apparent exception of $Q$: it is written as a combination of $T_{3L}$ and $Y$, both broken at $M_W$, and yet it survives, because the combination is the one direction that annihilates the vacuum and its two ingredients annihilate it only in that combination — a sum of two broken generators can be unbroken, and a single one cannot be.

The rank statement: at each step the rank of the conserved charge lattice is the rank of $\mathfrak{h}$, $3\to5\to4\to3$ — the number of independent conserved Cartan charges is that rank, which is why there are three at the bottom and not more. The rank rises at the first step because the two weak $\mathrm{SU}(2)$ factors arrive — the right with the doublet index, the left by the separate chiral assumption — and bring their Cartans, falls back to four in the same vacuum because the right factor is broken there, and falls to three at $v$ because a broken $\mathrm{SU}(2)_L$ leaves a single abelian direction — and rank five exists at $M_{\mathrm{VR}}$ with no width.

### 3. The strong group: exact and confined

Three different senses of *survives*, and the strong charge has two of them. It is exact: $\mathfrak{su}(3)\subset\mathfrak{h}_i$ at every stage, so the eight strong charges are conserved at every scale and no step of the chain touches them. It is confined: conserved does not mean realised — the physical states are singlets, no state carries a strong charge, and the conservation law is realised as the absence of non-singlet asymptotic states rather than as a selection rule among them. The two are compatible because a conserved charge can be realised trivially on the physical spectrum, which is the reason *the strong charge is conserved* and *there are no free quarks* are both true; and because the strong group is a stabiliser at every scale, no step can make a non-singlet state light in a way that would show up as a free particle.

### 4. $B-L$: a fixed eigenvalue at every scale, a charge broken at $M_{\mathrm{VR}}$

This is the hardest case, because the number never moves while the symmetry does.

Inside $\mathrm{SU}(4)$ it is a direction, and the $M_{\mathrm{VR}}$ step promotes it to a factor with no interval attached: $B-L$ is a Cartan generator of the simple group and carries no coupling of its own, so there is no scale above $M_{\mathrm{VR}}$ at which it is a separate local symmetry. The spatial half of the restructuring leaves it in the residual group, $\mathrm{SU}(3)_c\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R\times\mathrm{U}(1)_{B-L}$, at rank five and dimension fifteen — and that group has no interval of scales, because the doublet half of the same vacuum breaks it at once, so the factor is a statement about the residual algebra and never about a range of energies.

The restructuring does two things to it, and they must be told apart. The spatial part of the vacuum, $iD$, commutes with $B-L$: the corner is in the stabiliser, so the six generators that become heavy do not include it, and the sextet's $\pm\tfrac43$ are eigenvalues of a generator the $M_{\mathrm{VR}}$ step leaves alone. The doublet part of the same vacuum does not commute with it — that vacuum lies on the lepton line, where $B-L=-1$ and $T_{3R}=+\tfrac12$, so

$$
[B-L,\Xi_0]=-\Xi_0\ne0,
$$

and by the criterion $B-L$ is not conserved below $M_{\mathrm{VR}}$, and by the converse it is not approximately conserved either: it is not defined.

What does annihilate the vacuum is hypercharge: $Y=T_{3R}+\tfrac12(B-L)$ gives $\tfrac12-\tfrac12=0$ on that line, so $Y$ is the unbroken direction and $B-L$ alone is not. Below $M_{\mathrm{VR}}$ the exact symmetry charges are the strong charge, $Y$, and — below $v$ — $Q$. The charge that survives in $B-L$'s place does so by accident: $B$, because the renormalisable Lagrangian contains no operator that violates it once the leptoquarks are gone.

The eigenvalue is what does not move, and it is a different statement: $B-L$ takes the same values at every scale — $-1$ on the lepton line, $\tfrac13$ on the three spatial lines — because an eigenvalue is a property of an array and not of the vacuum, and no mixing between $W_{L,3}$, $W_{R,3}$ and $B'$ changes a diagonal entry of $B'$. So *the chain never renormalises $B-L$* is true, and *$B-L$ is conserved below $M_{\mathrm{VR}}$* is false, and the two are easy to run together because both are sentences about a number that stays put.

The breaking is wanted twice over and costs no Goldstone: a Majorana mass for the right-handed neutrino carries $B-L=-2$, so it needs a vacuum that breaks the charge, and the restructuring supplies one — that is the seesaw's licence, and it is the same vev that breaks $\mathrm{SU}(2)_R$. And because the broken direction was a direction of a *representative* group above $M_{\mathrm{VR}}$, the would-be Goldstone is eaten: it is the longitudinal mode of the $Z_R$, whose mass $\tfrac58g^2v_C^2$ is the neutral sector's.

Compared with the Standard Model: there $B-L$ is an accidental global symmetry from the start and is never made local, broken only by the Weinberg operator at dimension five; here it is a redundant direction above $M_{\mathrm{VR}}$, broken at $M_{\mathrm{VR}}$, and accidental below it — the exact opposite order of statuses, with the same low-energy consequence, because the residual violation is again of dimension five and suppressed by the same scale.

### 5. $B$ and $L$ separately

The violation: above $M_{\mathrm{VR}}$ the leptoquark vertex couples a quark to a lepton, and the connection that mediates it carries $B-L=\pm\tfrac43$ and no baryon number, so $B$ alone and $L$ alone are explicitly broken by the connection coupling; above $M_{\mathrm{VR}}$ only $B-L$ is a symmetry of the sector, and the vacuum breaks even that one at the same scale. Below $M_{\mathrm{VR}}$ the mediator is gone and the violation appears as dimension-six operators suppressed by $1/M_{\mathrm{VR}}^2$, so $B$ and $L$ are violated at low energy by an amount small because $M_{\mathrm{VR}}$ is large, not because a symmetry protects them.

Why there is no proton decay: a proton decay operator needs a mediator that couples two quarks, a diquark, and the representative leptoquarks carry $B-L=\pm\tfrac43$ while a diquark coupling would need $B-L=\pm\tfrac23$, because two quarks have $B-L=\tfrac23$ — the charge forbids the vertex, and the model contains no scalar with the right $B-L$ to supply it. The proton's stability is therefore a consequence of the charge of the leptoquarks, not of a baryon-number symmetry.

The honest qualification: *no proton decay* means no dimension-six connection-mediated decay in the minimal content — operators of higher dimension, or new scalars, could change it.

### 6. The charges that are merely accidental

A charge is accidental when it is conserved because the renormalisable Lagrangian contains no operator violating it, given the field content and the local symmetries: it is not imposed, it follows.

Baryon number below $M_{\mathrm{VR}}$ is accidental — no renormalisable operator violates it once the leptoquarks are removed, and the leading violation is of dimension six. Lepton number is not accidental here: the right-handed neutrino is a symmetry singlet below $M_{\mathrm{VR}}$, its Majorana mass carries $B-L=-2$, and the vacuum has already broken the charge that forbade it, so $L$ is broken at dimension three with no suppression at all — that is the seesaw, and it is why the neutrino mass is the one place the framework's broken charge shows.

The warning: an accidental charge has no reason to survive a change of content, and a model that relies on one relies on the absence of a term rather than on a symmetry — the proton's stability rests on one of these, on $B$ below $M_{\mathrm{VR}}$, and the resting is nevertheless firm, because the forbidden vertex is forbidden by $B-L$, and $B-L$ is a direction of the symmetry group above the scale that would supply a diquark. The generation numbers are accidental in the same sense, and their violation is the Yukawa sector's business.

### 7. The anomalous combination

One combination is violated by non-perturbative effects, and it is not $B-L$. In the Standard Model $B+L$ is violated by sphalerons while $B-L$ is not, and the same holds here below $M_{\mathrm{VR}}$, because the field content and the symmetry group restricted to the Standard-Model factors are the same.

The anomalous statement is about the coefficients of the currents, not about the vacuum, so the breaking of $B-L$ does not touch it: the triangle coefficient of $B-L$ vanishes whether or not a vev carries the charge. What the breaking does change is the *kind* of protection — accidental rather than representative — and the leading explicit violation is the dimension-five Weinberg operator, suppressed by the restructuring scale.

Why $B-L$ escapes: its current has vanishing anomaly coefficients, the triangle coefficient cancelling inside a generation for the same reason every other anomaly does, the trace $\operatorname{tr}_{\mathbf{4}}(B-L)=0$ over the four entries of the carrier — so the current is conserved even where it is only global, and the sphaleron has nothing to act on; above $M_{\mathrm{VR}}$ the direction is inside a simple group and there is no separate current to discuss.

Why it matters: sphaleron violation of $B+L$ with $B-L$ conserved is what makes leptogenesis possible and what erases a $B+L$ asymmetry, and the absence of $B-L$ violation leaves an asymmetry to survive — below $M_{\mathrm{VR}}$ the conservation is exact at the level of the anomaly and approximate at the level of the operators.

## Five-Sentence Summary

1. One criterion decides every charge: the generator annihilates the vacuum, sits in $\mathfrak{h}$, and its boson is massless — conservation and masslessness being the same equation read twice.
2. $Q$ survives because it is the one combination of the two $M_W$-broken generators that annihilates both vevs, and the strong charge survives at every scale yet is confined, so no state carries it.
3. $B-L$ keeps its eigenvalue $-1$ and $\tfrac13$ at every scale but is broken at $M_{\mathrm{VR}}$ by the lepton-line vacuum, $[B-L,\Xi_0]=-\Xi_0\ne0$, with $Y$ the unbroken direction and the would-be Goldstone eaten by the $Z_R$ at $\tfrac58g^2v_C^2$.
4. $B$ and $L$ are broken by the connection above $M_{\mathrm{VR}}$ and by dimension-six operators below it, and proton decay is forbidden because a diquark would need $B-L=\pm\tfrac23$ while the leptoquarks carry $\pm\tfrac43$.
5. $B$ is accidental below $M_{\mathrm{VR}}$ while $L$ is broken at dimension three by the seesaw, and the anomaly violates $B+L$ but not $B-L$, whose triangle coefficient vanishes.

## One-Sentence Version

One criterion — the generator annihilates the vacuum, so the boson is massless — sorts every charge: $Q$ and the strong charge survive, $B-L$ loses its charge at $M_{\mathrm{VR}}$ while keeping its eigenvalue, $B$ survives by accident, $L$ does not, and $B+L$ is anomalous while $B-L$ is not.

## What This Simplification Omits

- The checks table, the summary, the notation table and further reading; the cross-references to the leptoquark-bound, sphaleron, QCD-wall, matching, seesaw, weak-sector and Yukawa articles; and the detailed derivation of the rank sequence.

Kept: the boxed criterion and the boxed fate list; the single-idea paragraph; the $Z_R$ remark; the $B$-by-accident remark; the no-dynamics/no-decay-rate qualification; the $Q\Xi_0=0$ statement and its two-line proof; the mass matrix $M^2_{XY}$ and the row-and-column reading; the not-defined charge warning; the silence about non-local global symmetries; the six-row charge table with all generators, scales and reasons; the no-intermediate-status reading; the $Q$-as-combination explanation; the $3\to5\to4\to3$ rank sequence with the arrival and the two falls; rank five with no width; the exact/confined pair and their compatibility; the $\mathrm{SU}(4)$-direction status of $B-L$; the residual group at rank five and dimension fifteen with no interval; the $iD$ commutation and the sextet's $\pm\tfrac43$; $[B-L,\Xi_0]=-\Xi_0\ne0$; $Y=T_{3R}+\tfrac12(B-L)$; the exact charges below $M_{\mathrm{VR}}$; the eigenvalue-versus-vacuum distinction with the $W_{L,3}$, $W_{R,3}$, $B'$ mixing; the Majorana $B-L=-2$ and the eaten Goldstone with $\tfrac58g^2v_C^2$; the Standard-Model comparison with the dimension-five Weinberg operator; the $\pm\tfrac43$ versus $\pm\tfrac23$ proton argument with $1/M_{\mathrm{VR}}^2$; the higher-dimension qualification; the definition of accidental; the $B$ and $L$ asymmetry with dimension three versus six; the warning; the flavour remark; the $B+L$ sphaleron statement; $\operatorname{tr}_{\mathbf{4}}(B-L)=0$; and the leptogenesis remark.
