# __The Eight Weyl Fields Above $M_{\mathrm{VR}}$: Vector-Like by Pairing, Massless by Assumption, Anomaly-Free by Counting (simplified)__

----> <a href="../articles_physics/the-eight-weyl-fields-above-m-c.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Above $M_{\mathrm{VR}}$ the eight Weyl fields are massless, vector-like in pairs and parity-symmetric, and the three properties have three different grounds — vector-like is a theorem of the content, parity symmetry is a consequence of vector-likeness, and masslessness is an assumption, since the local symmetry permits an invariant mass and the model sets it to zero.

## The Load-Bearing Ideas

### 1. Masslessness: a parameter set to zero, not a theorem

A connection's mass term $\tfrac12m^2A_{a,\imath}A_{a,\imath}$ is not gauge invariant, so local invariance forbids it and the fifteen must be massless until a vacuum forms — that is the model's only structural protection. The eight has no such protection: $\mathbf{4}\otimes\bar{\mathbf{4}}=\mathbf{15}\oplus\mathbf{1}$, the singlet is an invariant bilinear, and a mass term built from it is allowed at every scale.

$$
\mathcal{L}_m=-m\,\bar\xi_{\alpha}\xi_{\alpha}+\text{h.c.}
$$

with $m$ a single complex number and the contraction over $\alpha$ the singlet of $\mathbf{4}\otimes\bar{\mathbf{4}}$. A phase rotation of the field brings $m$ to a non-negative real value, so the physical content of $m=0$ is one mass set to zero, and no symmetry of the phase protects it.

| sector | mass term | invariant? | so the masslessness is |
|---|---|---|---|
| the fifteen | $\tfrac12m^2\sum_{a,\imath}A_{a,\imath}A_{a,\imath}$ | no | protected |
| the eight | $m\bar\xi\xi$ | yes | assumed |
| the scalar | $m^2\operatorname{tr}\Xi^2$ | yes | assumed |

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Two of the three sectors have an assumed masslessness and only one a protected one; a reader who takes "all fifteen directions are massless above $M_{\mathrm{VR}}$" as a theorem should take "the eight are massless" as an assumption. The setting is of the same kind as $\mu_{\Xi}>0$ in the potential: a coefficient the group does not fix, chosen so that the phase has the spectrum the block describes. Why the choice is not arbitrary: if $m$ were nonzero the fermions would be massive at every scale, the lightest generation would weigh $m$, and the masses would not come from the vacuum; the observed spectrum constrains it — the electron's mass is $1.67\times10^{-23}$, and a Dirac mass at the primordial scale would be at least fourteen orders of magnitude larger unless $m$ were tuned, and tuning $m$ to zero is a choice while tuning it to $10^{-18}$ of the primordial scale is a coincidence; and the local symmetry does not care either way — because the content is vector-like a mass term is a singlet, and the theory is consistent with or without it; a chiral theory would have forbidden it, which is where being vector-like costs nothing and buys nothing.

### 2. Vector-like is a theorem, and the anomaly count costs nothing

$$
1(+1)+1(-1)=0 ,
$$

the cubic index $+1$ on the $\mathbf{4}$ and $-1$ on the $\bar{\mathbf{4}}$, so the $\mathrm{SU}(4)^3$ triangle vanishes — a cancellation between a representation and its own conjugate rather than among three distinct charges, so it costs no trace computation; and every mixed coefficient is absent, since there is one factor and nothing to mix with: no $\mathrm{SU}(4)^2\mathrm{U}(1)$, no gravitational–$\mathrm{SU}(4)$, no $\mathrm{U}(1)^3$.

What the count buys, item by item. No anomaly condition on the spectrum — the conjugate is present because a lone quartet is anomalous, and once it is present the triangle vanishes identically, whereas in the Standard Model $\operatorname{tr}Y=0$, $\operatorname{tr}Y^3=0$ and the even doublet count are conditions a wrong assignment would break. No global anomaly, and the reason is the group and not the count — $\pi_4(\mathrm{SU}(4))=0$, so the Witten $\mathbb{Z}_2$ obstruction that an $\mathrm{SU}(2)$ with an odd number of doublets carries has nothing to attach to above $M_{\mathrm{VR}}$; two different facts that a single word, anomaly-free, would run together. No Green–Schwarz mechanism — no axion, no Wess–Zumino term, no anomaly inflow; the question does not arise, and its absence is not a gap. No constraint on the number of generations — one generation gives $1(+1)+1(-1)=0$ and so does any number, so the generation count is unexplained by the anomaly. And it buys nothing for a chiral coupling: the same pairing that cancels the anomaly is the pairing that forbids a chiral connection coupling, and the two statements have one cause — a representation and its conjugate are the same object twice.

### 3. Sixteen states either way, and what distinguishes the phases

| configuration | fields | states each | total |
|---|---|---|---|
| eight massless Weyl fields | $8$ | $2$ | $16$ |
| four massive Dirac fields | $4$ | $4$ | $16$ |

The arithmetic is the same and the physics is not: a massless Weyl field has two helicities and no rest frame; a massive Dirac field has two spin states and two antiparticle states and always has a rest frame. So the state count is not a test of masslessness, and any argument inferring the phase from the multiplicity is wrong. What distinguishes them is the dispersion: above $M_{\mathrm{VR}}$ every mode has $\omega=\lvert\vec k\rvert$, so no mode can be brought to rest, no longitudinal polarisation exists, and the eight propagate at one speed; at a later stage the same eight pair into four massive Dirac fields and the dispersion acquires four masses. The count is invariant; the dispersion is not.

Consequence for the thermal history, stated as a limit: a phase with sixteen massless fermionic states and thirty massless representative states is a radiation-dominated plasma with

$$
g_*=\underbrace{15\times2}_{\text{the fifteen}}+\underbrace{16}_{\text{the eight}}\times\tfrac78=30+14=44,
$$

counting two polarisations per connection and the fermions' factor $\tfrac78$ — the fifteen contribute thirty and not sixty. That number is the phase's contribution to a thermal bath, stated here only because it is the one place the state count is a physical quantity, and no cosmological use of it is made in this block: the phase may never have been populated, and the corpus does not claim it was.

### 4. What the phase cannot do, because the local sector is vector-like

- No parity violation: a connection interaction that treats a module and its conjugate equally cannot produce a parity-odd rate; every tree-level process above $M_{\mathrm{VR}}$ is parity-symmetric.
- No $C$ violation from the connection: $C$ carries $\mathbf{4}$ to $\bar{\mathbf{4}}$, and the $\bar{\mathbf{4}}$ fields are already there — that is what vector-like means — so a symmetry of the content that the interaction also respects gives no asymmetric rate.
- No $CP$ violation above $M_{\mathrm{VR}}$: with $C$ and $P$ each respected by the sector, the product is.
- And $\theta_4$ does not reopen it: $\theta_4\operatorname{tr}(F\tilde{F})$ is $P$-odd and $C$-even, so the product argument does not reach it; what removes it is the masslessness — the axial rotation shifts $\theta_4$ and costs nothing above $M_{\mathrm{VR}}$, because no mass term is there to absorb the shift, so the angle is redundant rather than merely suppressed. The statement is exact, and not an estimate at $e^{-S}$.
- No left–right asymmetry in the spectrum: the four Dirac fields have a common mass — zero — because the only thing that could split them is the mass parameter $m$, and it is zero.

### 5. The ledger: three costs, three benefits, one neither

| item | what it is | sign |
|---|---|---|
| no chiral connection coupling | parity and $CP$ respected above $M_{\mathrm{VR}}$ | cost |
| no anomaly condition | content fixed by the group alone | benefit |
| no generation constraint | three generations unexplained | neither |
| assumed fermion masslessness | one mass set to zero, not a theorem | cost |
| the content is minimal | one quartet and one conjugate, nothing added | benefit |
| masses from one vacuum | one scale, one mechanism, no second source | benefit |
| no value split | the content is real, so no chiral coupling exists at all | cost |

The generation row is neither because the benefit was never on offer: a chiral theory does not explain three generations either — the Standard Model's anomaly conditions are satisfied generation by generation and fix nothing — so the absence of a constraint is a benefit not collected rather than a cost paid. The last row is the ledger's sum: a phase that is vector-like cannot be the whole theory, because the world is chiral, so the restructuring is required by the phase's own symmetry structure — and quantitatively, without it the model would be parity-symmetric at every scale and the model would predict zero for every parity-odd observable. The ledger is not a criticism: a vector-like high-scale sector with a chiral restructuring is coherent, and what the ledger establishes is which statements are theorems and which are choices — the choice is $m=0$, two masses set to zero; the theorem is the pairing.

## Numbers Kept from the Original

- Content $4+4=8$; states $8\times2=16$ per colour, or $4\times4=16$ as Dirac fields; cubic indices $+1$, $-1$; $\mathrm{SU}(4)^3$ coefficient $0$; mixed coefficients none; global anomaly absent with $\pi_4(\mathrm{SU}(4))=0$; $g_*=30+14=44$; the electron mass $1.67\times10^{-23}$.
- One decomposition, three consequences: the singlet of $\mathbf{4}\otimes\bar{\mathbf{4}}=\mathbf{15}\oplus\mathbf{1}$ is the same singlet that makes the mass term invariant, that makes the anomaly cancel, and that made the coupling article's coefficient blind to the scalar's representation.

## Five-Sentence Summary

1. The eight are vector-like by theorem, massless by assumption and parity-symmetric as a consequence — three properties with three different grounds, since $\mathbf{4}\otimes\bar{\mathbf{4}}$ contains a singlet and the one mass in $m$ is simply set to zero.
2. The bosons are protected because a connection's mass term breaks the symmetry that defines it, while the eight and the scalar have assumed masslessness; the choice $m=0$ is made because otherwise the electron's mass would require a coincidence.
3. The anomaly cancels by counting, $1(+1)+1(-1)=0$, no mixed coefficient exists with one factor, the global obstruction is removed by $\pi_4(\mathrm{SU}(4))=0$ rather than by the count, and no condition is imposed on the spectrum or the generation number.
4. Sixteen states result either way — eight massless Weyl fields or four massive Dirac fields — so only the dispersion, $\omega=\lvert\vec k\rvert$ above against four masses below, tells the phases apart; the phase's thermal weight would be $g_*=44$, with no cosmological claim attached.
5. The phase can violate neither $P$ nor $C$ nor $CP$, because the content is a module beside its own conjugate, and that is a property of the phase rather than of the group.

## One-Sentence Version

Above $M_{\mathrm{VR}}$ the eight are vector-like by theorem and anomaly-free by counting, parity-symmetric because vector-like, and massless only because one mass is set to zero — so the phase cannot be the whole theory, and the absence of a value split is a consequence of the content.

## What This Simplification Omits

- The conventions section in full, the proof-level detail of the state-count and dispersion discussion, the nine-row checks table, and the summary, notation table and further reading.

Kept: the three claims with their grounds; the mass term and the three reasons for $m=0$; the protection table; the anomaly count with all four benefits and the chirality operator remark; the state table with $g_*$ and its limit; all five things the phase cannot do including the $\theta_4$ argument; and the full ledger with the generation row's "neither".
