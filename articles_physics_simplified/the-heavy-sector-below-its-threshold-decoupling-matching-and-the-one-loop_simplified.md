# __The Heavy Sector Below Its Threshold: Decoupling, Matching, and the One Loop (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.

**Model coupling normalization.** The primordial and left–right model couplings $g_4$, $g_L$ and $g_R$ are rationalized amplitude gauge couplings, with $\alpha_i=g_i^{2}/(4\pi)$ (the same convention as QCD's $\alpha_s=g_s^{2}/(4\pi)$). They are distinct from the corpus unrationalized electromagnetic charge symbols $e,g,g_{\mathrm Y}$ and therefore do not take the hat used in the Standard Model amplitude conversion; every mass display using $g_4$, $g_L$ or $g_R$ is already in this model amplitude normalization.


----> <a href="../articles_physics/the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two operations are at work in the chain and only one of them is an approximation — the breaking is exact, since the group below a scale is the stabiliser and not an approximation to the group above it, while the truncation is approximate, since removing a field of mass $M$ costs powers of $E/M$ — and matching is where the two descriptions are made to agree, exactly order by order in the loop expansion.

$$
\mathcal{L}_{\text{eff}}\big|_{\imath<M}=\mathcal{L}_{\text{light}}+\sum_{n\ge4}\frac{1}{M^{n-4}}\,c_n\,\mathcal{O}_n,\qquad g_{i,\text{light}}(M)=g_{i,\text{heavy}}(M)+\frac{1}{16\pi^{2}}\,\Delta_i+\dots
$$

The approximation is in the truncation, never in the matching.

What the article does not establish: no numerical result of the running — the failure of the minimal content is stated here and computed in [The One Coupling That Returns the Standard Model](the-one-coupling-that-returns-the-standard-model_simplified.html), which owns every number.

## The Load-Bearing Ideas

### 1. A fact and an approximation

The breaking: the vacuum takes a value, the group that leaves it fixed is the unbroken group, and the fields whose generators do not annihilate it acquire mass — this is exact, it holds whether or not anyone computes a correction, and no power of $E/M$ enters it. The truncation: at energies far below $M$, a field of mass $M$ cannot be produced, so it is removed from the list of dynamical fields — this is approximate, and the removal changes the predictions by terms of order $E^2/M^2$, whose expansion is the effective Lagrangian.

The confusion: "below $M_{\mathrm{VR}}$ the group is $\mathrm{SU}(3)\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$" is exact, while "below $M_{\mathrm{VR}}$ a leptoquark does not exist" is shorthand for "the leptoquark is not a dynamical field of the truncated description" — the first is a statement about the vacuum, the second about the description, and merging them produces the false claim that the breaking is approximate.

Why the distinction has teeth: if breaking were an approximation, the low-energy theory would be a fit with the breaking scale as a parameter — it is not, since the low-energy group is fixed by the vacuum, and the only free parameters are the two scales and the couplings.

### 2. What decoupling says, exactly

The statement: take a renormalisable theory with a heavy field of mass $M$ and a light sector; at energies $E\ll M$ every Green's function of light fields is reproduced, to any fixed order in $E/M$, by a local Lagrangian built from light fields only, with coefficients depending on $M$ and on the heavy couplings.

The form: the coefficients are $c_n/M^{n-4}$ for an operator of dimension $n$ — dimension six gives $1/M^2$, the four-fermion terms left by the leptoquarks, and dimension five gives $1/M$, the Majorana mass of the neutrino from the stage doublet $\Delta_R$'s vacuum at $M_{\mathrm{VR}}$. The caveat: decoupling as stated requires that the heavy mass comes from a vacuum and not from a hierarchy of couplings, and here it does, since every heavy mass is a coupling times a vacuum value — a theory whose heavy mass came from a small coupling at a high scale would not decouple in this form, and that is the trap the phrase "the heavy fields decouple" hides.

The third scale is different in kind: at $M_W$ the removed fields are the $W$, the $Z$ and the top, and their masses are not all much greater than the energies of interest — the top is heavier than the $W$ by a factor of two — so the expansion in $E/M$ converges slowly and the top is often kept; the practice is a truncation with a small parameter, not a breaking.

### 3. The three thresholds and what leaves at each

| threshold | what leaves | what remains of it | status of the removal |
| --- | --- | --- | --- |
| $M_{\mathrm{VR}}$ | six leptoquarks, the non-singlet components of $\Xi$; $W_{R,\pm}$, $Z_R$; the stage doublet $\Delta_R$; $\nu_R$'s Majorana mass | four-fermion operators with $\Delta B=\Delta L=\pm1$; the dimension-five operator for neutrino mass; the $1/M_{\mathrm{VR}}^2$ corrections to $W$ couplings | one threshold, several removals, truncated effects |
| $M_W$ | $W_\pm$, $Z$, the top, the Higgses | the four-fermion charged-current and neutral-current operators of the Fermi theory | exact breaking, slowly converging truncation |

The leptoquarks leave and their exchange becomes contact interactions; the same threshold removes the six leptoquarks, the three right vectors and the stage doublet, and the neutrino's Majorana mass becomes a dimension-five operator — the seesaw; the bound on $M_{\mathrm{VR}}$ is the bound on those coefficients, and the diquark channel is the one that would give proton decay, with a suppression that makes it harmless.

Why one threshold and not two: the leptoquarks, the right vectors, the stage doublet and the Majorana mass all leave at $M_{\mathrm{VR}}$ and not at scales of their own, because the vacuum that gives them their mass is the vacuum that breaks the strong group — a reader who expects a second threshold will look for one the content does not have. And the order of the thresholds is the order of the chain: the removals are nested, what leaves at $M_{\mathrm{VR}}$ being gone at $v$ too, and the description at $v$ is built from what survived the first removal — which is why the chain reads as a descent and not as two parallel truncations.

### 4. Matching: tree level and one loop

At tree level the couplings are equated at the threshold: at $M_{\mathrm{VR}}$ the single $\mathrm{SU}(4)$ coupling matches the strong one and the $B-L$ one, both equal to $g_4$,

$$
g_s(M_{\mathrm{VR}})=g_4(M_{\mathrm{VR}}),\qquad g_{B-L}(M_{\mathrm{VR}})=g_4(M_{\mathrm{VR}}),
$$

and the weak couplings are the stage's own; under the corpus's unification assumption they also equal $g_4$,

$$
g_L(M_{\mathrm{VR}})=g_4(M_{\mathrm{VR}}),\qquad g_R(M_{\mathrm{VR}})=g_4(M_{\mathrm{VR}}),
$$

and at the same scale the two neutral couplings combine into hypercharge by the orthogonality relation — both steps are at $M_{\mathrm{VR}}$, the group factor and the hypercharge factor being made by the same vacuum; no correction, no logarithm: at tree level a coupling passes through a threshold unchanged.

At one loop the equality acquires a finite shift,

$$
g_{i,\text{light}}(M)=g_{i,\text{heavy}}(M)+\frac{g_i^3}{16\pi^2}\,\Delta_i,
$$

where $\Delta_i$ is computed from the heavy fields' contribution to the two-point function at zero external momentum — it is finite, it is a number, and it is not a logarithm, since the logarithms live in the running below the threshold and cancel across it.

What "the running" then means: between thresholds the couplings evolve with the beta functions of the fields present, and the beta coefficients are the content of the thresholds, changing at each stage when a field leaves:

$$
\beta(g)=-\frac{b\,g^3}{16\pi^2},\qquad b=\tfrac{11}{3}C_2(G)-\tfrac{4}{3}T_Fn_f-\tfrac{1}{6}T_Sn_s,
$$

with $n_f$ and $n_s$ the number of Dirac fermions and real scalars in the representation, and $C_2(G)$ the Casimir of the group. The composition — running from $M_W$ to $M_{\mathrm{VR}}$ with the Standard Model's coefficients, matching at $M_{\mathrm{VR}}$, running above it with the $\mathrm{SU}(4)$ content — is the prediction: each of the three steps is exact at its order, and the accuracy is limited by the order kept, not by the truncations.

The assumption that is not a computation: $g_4=g_L=g_R$ at one scale is an assumption of the model, not a result of the matching — it is what turns three independent couplings into one, and it is the statement the running then tests.

### 5. What the truncation costs

The error budget, stated before the result: two truncations, the decoupling expansion in $E/M$ controlled by the energy over the lowest removed mass, and the loop expansion controlled by the coupling. The size: at the $Z$ pole $E/M_W\approx1$, so the electroweak truncation is not a small expansion; at $M_{\mathrm{VR}}$, $E/M_{\mathrm{VR}}\ll1$, so the leptoquark truncation is excellent — the model's low-energy predictions are therefore mostly insensitive to $M_{\mathrm{VR}}$, which is exactly why $M_{\mathrm{VR}}$ has to be bounded by a rare process rather than by a precision observable.

What the truncation cannot hide: a mismatch of the slopes between thresholds is not a truncation effect but a statement about the content — if the content is wrong, the running misses by an amount that does not shrink as the truncation is improved. The honest summary: truncation errors are powers of $E/M$, content errors are not powers of anything; a model is tested by the second, and the second is what the corpus reports.

### 6. The failure of the minimal content

With the minimal content — one $(\mathbf{15}\oplus\mathbf{1})$ and the Standard Model fermions — the running from $M_{\mathrm{VR}}$ down to $M_W$ does not reproduce the measured $\sin^2\theta_W$ and the measured $\alpha_s$ simultaneously; the size and the sign are computed elsewhere.

Why the minimal content is the hardest case: it has the fewest fields above $M_W$ and the fewest thresholds, so it has the least freedom to bend the slopes; adding content adds freedom and also constraints, because every new field changes both $\alpha_s$ and $\sin^2\theta_W$. What the failure is not: it is not evidence against the chain, whose content — the stabilisers, the budget and the massless count — is independent of any coupling; it is a statement about the field list above $M_W$, and it is the one open quantitative problem of the model. What the article claims and does not: it claims that the machinery of matching is in place and that the minimal content fails within it; it does not claim that some other content succeeds, which would require a scan that is not in the corpus.

## Five-Sentence Summary

1. The breaking is exact — the group below a scale is the stabiliser — while the truncation that removes heavy fields is approximate, costing powers of $E/M$.
2. Decoupling states that light-field Green's functions are reproduced by a local Lagrangian with coefficients $c_n/M^{n-4}$, valid here because every heavy mass comes from a vacuum rather than a coupling hierarchy.
3. One threshold at $M_{\mathrm{VR}}$ removes the leptoquarks, the right vectors, the stage doublet and the neutrino's heavy mass, leaving four-fermion operators, the dimension-five neutrino mass and $1/M_{\mathrm{VR}}^2$ corrections; $M_W$ removes the $W$, $Z$, top and Higgses, leaving the Fermi operators, with the truncation slow there because the top is only twice the $W$.
4. Matching equates couplings at the thresholds, with a finite one-loop shift $\Delta_i$ and not a logarithm, and the prediction is the composition of running, matching and running.
5. The minimal content fails on the slopes, which is a content error rather than a truncation error, and no value of $M_{\mathrm{VR}}$ repairs it.

## One-Sentence Version

The chain's breaking is exact and its truncation approximate, matching makes the two descriptions agree order by order, and the minimal content's failure is a content error in the slopes that no threshold adjustment can remove.

## What This Simplification Omits

- The checks table, the "distinctions easy to lose" list, the summary, the notation table and further reading; the derivative-level details of the orthogonality relation; the one-loop machinery with its coefficient; and the numerical size and sign of the running failure.

Kept: both boxed expressions with the $1/M^{n-4}$ expansion and the $\Delta_i$ shift; the approximation-lives-in-the-truncation verdict; the no-numbers caveat; the breaking-versus-truncation definitions with $E^2/M^2$; the exact-versus-shorthand comparison; the parameter-count argument; the decoupling statement, the dimension-six and dimension-five identifications and the vacuum-mass caveat; the top-versus-$W$ factor of two; the two-row threshold table with $\Delta B=\Delta L=\pm1$ and the $1/M_{\mathrm{VR}}^2$ corrections; the one-removal and nested-order arguments; all three tree-level equalities; the one-loop formula and its finiteness and no-logarithm remark; the beta function with $b=\tfrac{11}{3}C_2(G)-\tfrac{4}{3}T_Fn_f-\tfrac{1}{6}T_Sn_s$; the three-step composition; the $g_4=g_L=g_R$ assumption; the $E/M_W\approx1$ and $E/M_{\mathrm{VR}}\ll1$ comparison with the rare-process consequence; the slopes-versus-truncation distinction; and the minimal-content failure with its three qualifications.
