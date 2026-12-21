# __The Heavy Sector Below Its Threshold: Decoupling, Matching, and the One Loop__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.

**Model coupling normalization.** The primordial and left–right model couplings $g_4$, $g_L$ and $g_R$ are rationalized amplitude gauge couplings, with $\alpha_i=g_i^{2}/(4\pi)$ (the same convention as QCD's $\alpha_s=g_s^{2}/(4\pi)$). They are distinct from the corpus unrationalized electromagnetic charge symbols $e,g,g_{\mathrm Y}$ and therefore do not take the hat used in the Standard Model amplitude conversion; every mass display using $g_4$, $g_L$ or $g_R$ is already in this model amplitude normalization.


----> <a href="../articles_physics_simplified/the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The chain removes nine connections and a scalar sector at two thresholds. Is the removal exact, or is it an approximation? What happens to the effects of the fields that are removed, and what is computed when one says "the couplings are matched at one loop"?

**The answer.**

$$
\boxed{\;
\mathcal L_{\text{eff}}\big|_{\imath<M}=\mathcal L_{\text{light}}+\sum_{n\ge 4}\frac{1}{M^{n-4}}\,c_n\,\mathcal O_n,
\qquad
g_{i,\text{light}}(M)=g_{i,\text{heavy}}(M)+\frac{1}{16\pi^{2}}\,\Delta_i+\dots
\;}
$$

**The single idea.** Two operations are at work and only one of them is an approximation. The breaking is exact: the vacuum is a fact, and the group below a scale is the stabiliser, not an approximation to the group above it. The truncation is approximate: removing a field of mass $M$ costs powers of $E/M$. Matching is where the two descriptions are made to agree, and it is exact order by order in the loop expansion — the approximation is in the truncation, never in the matching.

**What the article establishes.** The distinction between breaking and truncation; the form of the decoupling expansion; the inventory of what leaves at each threshold; the structure of tree-level and one-loop matching; the way the truncation's error is estimated; and the reason the minimal content's running fails.

What the article does not establish. No numerical result of the running. The failure of the minimal content is stated here and computed in [The One Coupling That Returns the Standard Model: One Equation, One Scale, One Content Statement](the-one-coupling-that-returns-the-standard-model.html), which owns every number.

**Where the neighbours are.** The derivative that is matched is [The Connection Below the Restructuring: Three Pieces, Three Couplings, and One Relation from Orthogonality](the-connection-below-the-restructuring.html). The scales are [The Threshold Scales: One Restructuring, the Bound from $K_L\to\mu e$, and Four Routes to a Value](the-threshold-scales.html). The one-loop machinery, with its coefficient, is [The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form](the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html).

## Two Operations That Are Often Confused

A fact and an approximation. The whole article turns on keeping them apart.

**1.1 The breaking.** The vacuum takes a value; the group that leaves it fixed is the unbroken group; the fields whose generators do not annihilate it acquire mass. This is exact. It holds whether or not anyone computes a correction, and no power of $E/M$ enters it.

**1.2 The truncation.** At energies far below $M$, a field of mass $M$ cannot be produced, so it is removed from the list of dynamical fields. This is approximate: the removal changes the predictions by terms of order $E^{2}/M^{2}$, and the expansion in those terms is the effective Lagrangian.

**1.3 The confusion.** "Below $M_{\mathrm{VR}}$ the group is $\mathrm{SU}(3)\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$" is exact. "Below $M_{\mathrm{VR}}$ a leptoquark does not exist" is shorthand for "the leptoquark is not a dynamical field of the truncated description". The first is a statement about the vacuum; the second about the description. Merging them produces the false claim that the breaking is approximate.

1.4 Why the distinction has teeth. If breaking were an approximation, the low-energy theory would be a fit with the breaking scale as a parameter. It is not: the low-energy group is fixed by the vacuum, and the only free parameters are the two scales and the couplings.

## What Decoupling Says, Exactly

One theorem, one expansion, one caveat.

**2.1 The statement.** Take a renormalisable theory with a heavy field of mass $M$ and a light sector. At energies $E\ll M$ every Green's function of light fields is reproduced, to any fixed order in $E/M$, by a local Lagrangian built from light fields only, with coefficients that depend on $M$ and on the heavy couplings.

**2.2 The form.** The coefficients are $c_n/M^{n-4}$ for an operator of dimension $n$. Dimension six gives $1/M^{2}$: the four-fermion terms left by the leptoquarks. Dimension five gives $1/M$: the Majorana mass of the neutrino, from the right doublet's vacuum at $M_{\mathrm{VR}}$.

**2.3 The caveat.** Decoupling as stated requires that the heavy mass comes from a vacuum and not from a hierarchy of couplings. Here it does: every heavy mass is a coupling times a vacuum value. A theory whose heavy mass came from a small coupling at a high scale would not decouple in this form, and that is the trap the phrase "the heavy fields decouple" hides.

2.4 The third scale is different in kind. At $M_W$ the removed fields are the $W$, the $Z$ and the top. Their masses are not all much greater than the energies of interest — the top is heavier than the $W$ by a factor of two — so the expansion in $E/M$ converges slowly and the top is often kept. The practice is standard and it is a truncation with a small parameter, not a breaking.

## The Three Thresholds and What Leaves at Each

An inventory, with the operator each removal leaves behind.

| threshold | what leaves | what remains of it | status of the removal |
|---|---|---|---|
| $M_{\mathrm{VR}}$ | six leptoquarks, the non-singlet components of $Ξ$; $W_{R,\pm}$, $Z_R$; the stage doublet $\Delta_R$; $\nu_R$'s Majorana mass | four-fermion operators with $\Delta B=\Delta L=\pm1$; the dimension-five operator for neutrino mass; the $1/M_{\mathrm{VR}}^{2}$ corrections to $W$ couplings | one threshold, several removals, truncated effects |
| $M_W$ | $W_{\pm}$, $Z$, the top, the Higgses | the four-fermion charged-current and neutral-current operators of the Fermi theory | exact breaking, slowly converging truncation |

**3.1 The restructuring.** The leptoquarks leave and their exchange becomes contact interactions. The same threshold removes the six leptoquarks, the three right vectors and the stage doublet, and the neutrino's Majorana mass becomes a dimension-five operator — the seesaw. The bound on $M_{\mathrm{VR}}$ is the bound on those coefficients, and the diquark channel is the one that would give proton decay — with a suppression that makes it harmless, as [Six Leptoquarks Above $M_{\mathrm{VR}}$](six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.html) shows.

3.2 Why one threshold and not two. The leptoquarks, the right vectors, the stage doublet and the Majorana mass all leave at $M_{\mathrm{VR}}$ and not at scales of their own, because the vacuum that gives them their mass is the vacuum that breaks the strong group. A reader who expects a second threshold will look for one that the content does not have.

**3.3 The electroweak threshold.** The bosons leave and the theory becomes Fermi's. The removal is the most familiar and the least clean, because the top is close in mass.

3.4 The order of the thresholds is the order of the chain. The removals are nested: what leaves at $M_{\mathrm{VR}}$ is gone at $v$ too, and the description at $v$ is built from what survived the first removal. This nesting is why the chain reads as a descent and not as two parallel truncations.

## Matching: Tree Level and One Loop

Where the two descriptions are made to agree. Three statements of increasing precision.

**4.1 Tree level.** The couplings are equated at the threshold. At $M_{\mathrm{VR}}$ the single $\mathrm{SU}(4)$ coupling matches the strong one and the $B-L$ one, both equal to $g_4$:

$$
g_s(M_{\mathrm{VR}})=g_4(M_{\mathrm{VR}}),
\qquad
g_{B-L}(M_{\mathrm{VR}})=g_4(M_{\mathrm{VR}}).
$$

The weak couplings are the stage's own. Under the unification assumption of §4.5 they also equal $g_4$:

$$
g_L(M_{\mathrm{VR}})=g_4(M_{\mathrm{VR}}),
\qquad
g_R(M_{\mathrm{VR}})=g_4(M_{\mathrm{VR}}).
$$

The first two equations are matching; the last two are the assumption.

At the same scale the two neutral couplings combine into hypercharge by the orthogonality relation of [The Connection Below the Restructuring: Three Pieces, Three Couplings, and One Relation from Orthogonality](the-connection-below-the-restructuring.html). Both steps are at $M_{\mathrm{VR}}$: the group factor and the hypercharge factor are made by the same vacuum. No correction, no logarithm: at tree level a coupling passes through a threshold unchanged.

**4.2 One loop.** The equality acquires a finite shift,

$$
g_{i,\text{light}}(M)=g_{i,\text{heavy}}(M)+\frac{g_i^{3}}{16\pi^{2}}\,\Delta_i ,
$$

where $\Delta_i$ is computed from the heavy fields' contribution to the two-point function at zero external momentum. It is finite, it is a number, and it is not a logarithm: the logarithms live in the running below the threshold and cancels across it.

**The constant for a heavy scalar multiplet, computed.** Take a complex scalar multiplet of mass $M$ in a representation with index $T(R)$, coupled to a gauge boson of coupling $g$. The loop gives, with denominators $(k^2-M^2)((k+q)^2-M^2)$ and the seagull diagram included,

$$
i\Sigma^{\mu\nu}(q)=\frac{i\,g^2T(R)}{16\pi^2}\left(q^2g^{\mu\nu}-q^\mu q^\nu\right)\left[\tfrac13\ln\frac{M^2}{\mu^2}-\tfrac13 P\right]+O(q^4),
\qquad P\equiv\tfrac1\epsilon-\gamma+\ln4\pi .
$$

Two checks fix the normalisation: the pole coefficient is $\tfrac13$ per complex scalar, the scalar entry of $b=\tfrac{11}{3}C_2-\tfrac{4}{3}T_F n_f-\tfrac16T_S n_s$ (a complex scalar being two real ones); and at $q=0$ the loop's $M^2g^{\mu\nu}$ piece is cancelled by the seagull, term by term in $P$ and in $\ln M^2$. The finite part at the matching scale $\mu=M$ is $\tfrac13\ln(M^2/\mu^2)=0$: **the constant vanishes**. A real scalar is half a complex one and also gives zero.

**The constant for a heavy fermion multiplet.** The same transverse coefficient for a Dirac fermion is $\tfrac23 T(R)\ln(M^2/\mu^2)$ with no additive constant at one loop in MS-bar (the tensor reduction uses only $B_0$-type integrals, whose finite part is a pure logarithm); a Weyl or Majorana field is half this. At $\mu=M$ it is zero too.

**The constant for a heavy vector multiplet.** A massive vector in a background gauge field: in the background-field gauge the multiplet's one-loop effective action is a sum of determinants of second-order operators, all with mass $M$ — the vector ($-D^2 g_{\mu\nu}+M^2 g_{\mu\nu}+2ieF_{\mu\nu}$), the Goldstone and the ghost ($-D^2+M^2$). The coefficient of $F_{\mu\nu}F^{\mu\nu}$ at zero momentum is the $a_2$ heat-kernel coefficient of those operators, and its proper-time integral is

$$
\int_0^\infty ds\,s^{-1}e^{-M^2s}=\frac1\epsilon+\ln\frac{\mu^2}{M^2}+\dots
$$

in $\overline{\mathrm{MS}}$: a pure logarithm, no additive constant, for the vector as for the Goldstone and the ghost. The vector's constant vanishes at one loop too, and its log coefficient is the multiplet's $b$: the adjoint value $\tfrac{11}{3}C_2$ for the gauge part, $C_2=2$ for the $\mathrm{SU}(2)_R$ triplet, $22/3$.

**What this leaves at $M_{\mathrm{VR}}$.** The heavy content is scalar multiplets (the sextet of $\Xi$, the sixteen real components of $\Delta_R$), one Majorana neutrino (a fermion), and the right vector triplet $W_R{}^\pm,Z_R$. Every heavy multiplet — scalar, fermion, vector — gives $\Delta_i=0$ at one loop at $\mu=M_{\mathrm{VR}}$; the threshold matching is purely logarithmic at one loop, and the first non-zero constant is a two-loop one (not computed).

4.3 What "the running" then means. Between thresholds the couplings evolve with the beta functions of the fields present. The beta coefficients are the content of the thresholds: at each stage the coefficient changes when a field leaves. The one-loop coefficients are

$$
\beta(g)=-\frac{b\,g^{3}}{16\pi^{2}},\qquad b=\tfrac{11}{3}C_2(G)-\tfrac{4}{3}T_F n_f-\tfrac{1}{6}T_S n_s,
$$

with $n_f$ and $n_s$ the number of Dirac fermions and real scalars in the representation, and $C_2(G)$ the Casimir of the group.

The stage content at $M_{\mathrm{VR}}$ has no interval of its own, so it adds no $b$: the right triplet is eaten into the sextet's scale, and the stage doublet $\Delta_R$ (sixteen real components, heavy at $M_{\mathrm{VR}}$) and the electroweak doublet $H$ enter as finite threshold shifts of the light couplings. Below the point the coefficients are the Standard Model's; above it the coefficient is the $\mathrm{SU}(4)$ one, $b_0=34/3$, computed from the eight Weyl fields and the one real adjoint scalar $\Xi$.

**4.4 The composition.** Running from $M_W$ to $M_{\mathrm{VR}}$ with the Standard Model's coefficients, matching at $M_{\mathrm{VR}}$, running above it with the $\mathrm{SU}(4)$ content: the composition is the prediction. Each of the three steps is exact at its order, and the prediction's accuracy is limited by the order kept, not by the truncations.

4.5 The assumption that is not a computation. $g_4=g_L=g_R$ at one scale is an assumption of the model, not a result of the matching. It is what turns three independent couplings into one, and it is the statement the running then tests.

## What the Truncation Costs

The error budget, stated before the result. A prediction without an error estimate is not a prediction.

**5.1 The two truncations.** The decoupling expansion in $E/M$, and the loop expansion. The first is controlled by the ratio of the energy to the lowest removed mass; the second by the coupling.

**5.2 The size.** At the $Z$ pole, $E/M_W\approx1$, so the electroweak truncation is not a small expansion; at $M_{\mathrm{VR}}$, $E/M_{\mathrm{VR}}\ll1$, so the leptoquark truncation is excellent. The model's predictions at low energy are therefore mostly insensitive to $M_{\mathrm{VR}}$, which is exactly why $M_{\mathrm{VR}}$ has to be bounded by a rare process rather than by a precision observable.

5.3 What the truncation cannot hide. A mismatch of the *slopes* between thresholds is not a truncation effect: it is a statement about the content. If the content is wrong, the running misses by an amount that does not shrink as the truncation is improved. This is the failure of §*The Failure of the Minimal Content*.

**5.4 The honest summary.** Truncation errors are powers of $E/M$; content errors are not powers of anything. A model is tested by the second, and the second is what the corpus reports.

## The Failure of the Minimal Content

**One statement, no numbers.** The numbers are elsewhere by design.

**6.1 The failure.** With the minimal content — one $(\mathbf{15}\oplus\mathbf1)$ and the Standard Model fermions — the running from $M_{\mathrm{VR}}$ down to $M_W$ does not reproduce the measured $\sin^{2}\theta_W$ and the measured $\alpha_s$ simultaneously. The size and the sign are computed in [The One Coupling That Returns the Standard Model: One Equation, One Scale, One Content Statement](the-one-coupling-that-returns-the-standard-model.html).

6.2 Why the minimal content is the hardest case. It has the fewest fields above $M_W$ and the fewest thresholds, so it has the least freedom to bend the slopes. Adding content adds freedom and also adds constraints, because every new field changes both $\alpha_s$ and $\sin^{2}\theta_W$.

6.3 What the failure is not. It is not evidence against the chain. The chain's content — the stabilisers, the budget and the massless count — is independent of any coupling. The failure is a statement about the field list above $M_W$, and it is the one open quantitative problem of the model.

6.4 What the article claims and does not. It claims that the machinery of matching is in place and that the minimal content fails within it. It does not claim that some other content succeeds. That would require a scan, and the scan is not in the corpus.

## The Checks

**Five checks.**

| check | computation | result |
|---|---|---|
| the tree matching | a coupling through a threshold | unchanged |
| the one-loop shift | finite, no logarithm | the logarithm cancels across the threshold |
| the beta coefficient | $b$ changes at each threshold | one value per stage |
| the operator dimensions | $1/M$ from the right vacuum, $1/M^{2}$ from the sextet, both at $M_{\mathrm{VR}}$ | dimension five and six |
| the error estimate | $E/M$ at each threshold | small at $M_{\mathrm{VR}}$, of order one at $M_W$ |

## Distinctions That Are Easy to Lose

**Three pairs.**

**7.1 Breaking and truncation.** The first is exact and sets the group; the second is approximate and sets the field list. Everything in §*Two Operations That Are Often Confused* is one instance of this.

**7.2 Matching and running.** Matching compares two theories at one scale; running moves within one. A prediction is a composition of both, and quoting one without the other is incomplete.

7.3 The cancellation of logarithms. The logarithm of the matching scale must cancel between the two theories' contributions; if it does not, the matching is wrong or the content is. This is the sharpest diagnostic the machinery has, and it is why the one-loop matching is worth the trouble at all.

## Summary

**Two operations.** Breaking, exact, a fact about the vacuum; truncation, approximate, a statement about the field list.

**Decoupling.** Removed fields become local operators of dimension five (the right vacuum) and six (the sextet), both at $M_{\mathrm{VR}}$.

**Two thresholds.** $M_{\mathrm{VR}}$: the leptoquarks, the right vectors, the stage doublet, the Majorana mass. $M_W$: $W$, $Z$, the top.

**Matching.** Tree level equalities; one-loop finite shifts; logarithms cancel.

**The failure.** The minimal content does not reproduce the measured couplings, and the size of the failure is in the coupling article.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal L_{\text{eff}}$ | the low-energy Lagrangian |
| $\mathcal O_n$, $c_n$ | an operator of dimension $n$ and its coefficient |
| $\Delta_i$ | the finite one-loop matching shift of coupling $i$ |
| $b$ | the one-loop beta coefficient |
| $n_f$, $n_s$ | the numbers of Dirac fermions and real scalars |
| $C_2(G)$, $T_F$, $T_S$ | the Casimir and the index factors |
| $M_{\mathrm{VR}}$, $M_W$ | the two thresholds |

## Further Reading

- [The One Coupling That Returns the Standard Model: One Equation, One Scale, One Content Statement](the-one-coupling-that-returns-the-standard-model.html). The running, the failure and its size.
- [The Threshold Scales: One Restructuring, the Bound from $K_L\to\mu e$, and Four Routes to a Value](the-threshold-scales.html). The scales this article matches at.
- [The Connection Below the Restructuring: Three Pieces, Three Couplings, and One Relation from Orthogonality](the-connection-below-the-restructuring.html). The couplings that are matched.
- [Six Leptoquarks Above $M_{\mathrm{VR}}$](six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.html). The dimension-six operators of the first threshold.
- [The Seesaw Mechanism and Majorana Mass in Biquaternionic Form](the-seesaw-mechanism-and-majorana-mass-in-biquaternionic-form.html). The dimension-five operator made at $M_{\mathrm{VR}}$.
- [The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form](the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html). The loop machinery used here, with its coefficient.
