# __The Sixteen Weyl Fields Above $M_{\mathrm{VR}}$: Vector-Like by Theorem, Massless by Assumption, Anomaly-Free by Counting (simplified)__

----> <a href="../articles_physics/the-sixteen-weyl-fields-above-m-c.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Above $M_{\mathrm{VR}}$ the sixteen Weyl fields are massless, vector-like in pairs and parity-symmetric, and the three properties have three different grounds — vector-like is a theorem of the content, parity symmetry is a consequence of vector-likeness, and masslessness is an assumption, since the local symmetry permits an invariant mass and the model sets it to zero.

## The Load-Bearing Ideas

### 1. Masslessness: a parameter set to zero, not a theorem

A connection's mass term $\tfrac12m^2A_{a,\imath}A_{a,\imath}$ is not gauge invariant, so local invariance forbids it and the fifteen must be massless until a vacuum forms — that is the model's only structural protection. The sixteen has no such protection: $\mathbf{4}\otimes\bar{\mathbf{4}}=\mathbf{15}\oplus\mathbf{1}$, the singlet is an invariant bilinear, and a mass term built from it is allowed at every scale.

$$
\mathcal{L}_m=-\sum_{i,j}m_{ij}\,\bar\xi_{\alpha,i}\xi_{\alpha,j}+\text{h.c.}
$$

with $m$ a $2\times2$ matrix in the copy index and the contraction over $\alpha$ the singlet of $\mathbf{4}\otimes\bar{\mathbf{4}}$. The setting is more than one number and fewer than four: $m$ carries four complex entries, but the copy index is not made local and rotates freely, so a rotation of the two $\mathbf{4}$ copies against the two $\bar{\mathbf{4}}$ copies brings $m$ to a diagonal with two positive entries — its singular values. The physical content of $m=0$ is therefore two masses set to zero, and no symmetry of the phase protects either.

| sector | mass term | invariant? | so the masslessness is |
|---|---|---|---|
| the fifteen | $\tfrac12m^2\sum_{a,\imath}A_{a,\imath}A_{a,\imath}$ | no | protected |
| the sixteen | $m_{ij}\bar\xi_i\xi_j$ | yes | assumed |
| the scalar | $m^2\operatorname{tr}\Xi^2$ | yes | assumed |

Two of the three sectors have an assumed masslessness and only one a protected one; a reader who takes "all fifteen directions are massless above $M_{\mathrm{VR}}$" as a theorem should take "the sixteen are massless" as an assumption. The setting is of the same kind as $\mu_{\Xi}>0$ in the potential: a coefficient the group does not fix, chosen so that the phase has the spectrum the block describes. Why the choice is not arbitrary: if $m$ were nonzero the restructuring would be pointless — the sixteen would be massive at every scale, the lightest generation would weigh $m$, and the masses would not come from the vacuum; the observed spectrum constrains it — the electron's mass is $9.1\times10^{-31}\ \mathrm{kg}$, and a Dirac mass at the primordial scale would be at least fourteen orders of magnitude larger unless $m$ were tuned, and tuning $m$ to zero is a choice while tuning it to $10^{-18}$ of the primordial scale is a coincidence; and the local symmetry does not care either way — because the content is vector-like a mass term is a singlet, and the theory is consistent with or without it; a chiral theory would have forbidden it, which is where being vector-like costs nothing and buys nothing.

### 2. Vector-like is a theorem, and the anomaly count costs nothing

$$
2(+1)+2(-1)=0 ,
$$

the cubic index $+1$ on the $\mathbf{4}$ and $-1$ on the $\bar{\mathbf{4}}$, so the $\mathrm{SU}(4)^3$ triangle vanishes — a cancellation between a representation and its own conjugate rather than among three distinct charges, so it costs no trace computation; and every mixed coefficient is absent, since there is one factor and nothing to mix with: no $\mathrm{SU}(4)^2\mathrm{U}(1)$, no gravitational–$\mathrm{SU}(4)$, no $\mathrm{U}(1)^3$.

What the count buys, item by item. No anomaly condition on the spectrum — the content is fixed by the group and not by a cancellation requirement, whereas in the Standard Model $\operatorname{tr}Y=0$, $\operatorname{tr}Y^3=0$ and the even doublet count are conditions a wrong assignment would break. No global anomaly, and the reason is the group and not the count — $\pi_4(\mathrm{SU}(4))=0$, so the Witten $\mathbb{Z}_2$ obstruction that an $\mathrm{SU}(2)$ with an odd number of doublets carries has nothing to attach to above $M_{\mathrm{VR}}$; two different facts that a single word, anomaly-free, would run together. No Green–Schwarz mechanism — no axion, no Wess–Zumino term, no anomaly inflow; the question does not arise, and its absence is not a gap. No constraint on the number of generations — three generations give $6(+1)+6(-1)=0$ and so does any number, so the generation count is unexplained by the anomaly. And it buys nothing for chirality: the same pairing that cancels the anomaly is the pairing that forbids a chiral connection coupling, and the two statements have one cause — a representation and its conjugate are the same object twice.

### 3. Thirty-two states either way, and what distinguishes the phases

| configuration | fields | states each | total |
|---|---|---|---|
| sixteen massless Weyl fields | $16$ | $2$ | $32$ |
| eight massive Dirac fields | $8$ | $4$ | $32$ |

The arithmetic is the same and the physics is not: a massless Weyl field has two helicities and no rest frame; a massive Dirac field has two spin states and two antiparticle states and always has a rest frame. So the state count is not a test of masslessness, and any argument inferring the phase from the multiplicity is wrong. What distinguishes them is the dispersion: above $M_{\mathrm{VR}}$ every mode has $\omega=\lvert\vec k\rvert$, so no mode can be brought to rest, no longitudinal polarisation exists, and the sixteen propagate at one speed; below, the same sixteen split into eight massive Dirac fields and the dispersion acquires eight masses. The count is invariant; the dispersion is not.

Consequence for the thermal history, stated as a limit: a phase with thirty-two massless fermionic states and thirty massless representative states is a radiation-dominated plasma with

$$
g_*=\underbrace{15\times2}_{\text{the fifteen}}+\underbrace{32}_{\text{the sixteen}}\times\tfrac78=30+28=58,
$$

counting two polarisations per connection and the fermions' factor $\tfrac78$ — the fifteen contribute thirty and not sixty. That number is the phase's contribution to a thermal bath, stated here only because it is the one place the state count is a physical quantity, and no cosmological use of it is made in this block: the phase may never have been populated, and the corpus does not claim it was.

### 4. What the phase cannot do, because the local sector is vector-like

- No parity violation: a connection interaction that treats the two copies equally cannot produce a parity-odd rate; every tree-level process above $M_{\mathrm{VR}}$ is parity-symmetric, and the asymmetry the weak sector shows below has no counterpart above.
- No $C$ violation from the connection: $C$ carries $2\cdot\mathbf{4}$ to $2\cdot\bar{\mathbf{4}}$, and the $\bar{\mathbf{4}}$ fields are already there — that is what vector-like means — so a symmetry of the content that the interaction also respects gives no asymmetric rate.
- No $CP$ violation above $M_{\mathrm{VR}}$: with $C$ and $P$ each respected by the sector, the product is; the observed $CP$ violation is a statement about the phase below.
- And $\theta_4$ does not reopen it: $\theta_4\operatorname{tr}(F\tilde{F})$ is $P$-odd and $C$-even, so the product argument does not reach it; what removes it is the masslessness — the axial rotation shifts $\theta_4$ and costs nothing above $M_{\mathrm{VR}}$, because no mass term is there to absorb the shift, so the angle is redundant rather than merely suppressed. The statement is exact, and not an estimate at $e^{-S}$.
- No left–right asymmetry in the spectrum: the two copies have the same mass, the same couplings and the same dispersion, because the only thing that could differ is the mass matrix $m_{ij}$, and it is zero.
- No distinction between the copies at all: nothing in the connection Lagrangian refers to $i$ except the fermion's own label; the mass term would, and it is set to zero. The copy index is invisible to every interaction above $M_{\mathrm{VR}}$, and that invisibility is what makes the doubling exact rather than approximate.

One thing the phase can do, and it is the reason the restructuring exists: the copy index is not made local above $M_{\mathrm{VR}}$ and made local below it — the index does not change, its status does. At $M_{\mathrm{VR}}$ the two copies are separated, one coupling to the $L$ factor and one to the $R$, and the same sixteen fields with the same labels become chiral. That separation is a postulate and not a derivation: a single factor acting on the copy index would leave the content vector-like, since $(\mathbf{4},\mathbf{2})\oplus(\bar{\mathbf{4}},\mathbf{2})$ is its own conjugate, so chiral content needs the two copies acted on by two different factors, $(\mathbf{4},\mathbf{2},\mathbf{1})\oplus(\bar{\mathbf{4}},\mathbf{1},\mathbf{2})$ — one choice of representation, carried as the restructuring's single postulate. What the restructuring supplies is the status of the index and the mechanism that assigns the two factors; the assignment itself is declared.

### 5. The ledger: three costs, three benefits, one neither

| item | what it is | sign |
|---|---|---|
| no chiral connection coupling | parity and $CP$ respected above $M_{\mathrm{VR}}$ | cost |
| no anomaly condition | content fixed by the group alone | benefit |
| no generation constraint | three generations unexplained | neither |
| assumed fermion masslessness | two masses set to zero, not a theorem | cost |
| doubling exact | the copy index is invisible to every vertex | benefit |
| masses from one vacuum | one scale, one mechanism, no second source | benefit |
| chirality deferred | the restructuring must exist | cost |

The generation row is neither because the benefit was never on offer: a chiral theory does not explain three generations either — the Standard Model's anomaly conditions are satisfied generation by generation and fix nothing — so the absence of a constraint is a benefit not collected rather than a cost paid. The last row is the ledger's sum: a phase that is vector-like cannot be the whole theory, because the world is chiral, so the restructuring is required by the phase's own symmetry structure — and quantitatively, without it the sixteen would be parity-symmetric at every scale and the model would predict zero for every parity-odd observable. The ledger is not a criticism: a vector-like high-scale sector with a chiral restructuring is coherent, and what the ledger establishes is which statements are theorems and which are choices — the choice is $m=0$, two masses set to zero; the theorem is the pairing.

## Numbers Kept from the Original

- Content $2\cdot4+2\cdot4=16$; states $16\times2=32$, or $8\times4=32$ as Dirac fields; cubic indices $+1$, $-1$; $\mathrm{SU}(4)^3$ coefficient $0$; mixed coefficients none; global anomaly absent with $\pi_4(\mathrm{SU}(4))=0$; $g_*=30+28=58$; the electron mass $9.1\times10^{-31}\ \mathrm{kg}$; three generations giving $6(+1)+6(-1)=0$.
- One decomposition, three consequences: the singlet of $\mathbf{4}\otimes\bar{\mathbf{4}}=\mathbf{15}\oplus\mathbf{1}$ is the same singlet that makes the mass term invariant, that makes the anomaly cancel, and that made the coupling article's coefficient blind to the scalar's representation.

## Five-Sentence Summary

1. The sixteen are vector-like by theorem, massless by assumption and parity-symmetric as a consequence — three properties with three different grounds, since $\mathbf{4}\otimes\bar{\mathbf{4}}$ contains a singlet and the two physical masses in $m_{ij}$ are simply set to zero.
2. The bosons are protected because a connection's mass term breaks the symmetry that defines it, while the sixteen and the scalar have assumed masslessness; the choice $m=0$ is made because otherwise the restructuring would be pointless and the electron's mass would require a coincidence.
3. The anomaly cancels by counting, $2(+1)+2(-1)=0$, no mixed coefficient exists with one factor, the global obstruction is removed by $\pi_4(\mathrm{SU}(4))=0$ rather than by the count, and no condition is imposed on the spectrum or the generation number.
4. Thirty-two states result either way — sixteen massless Weyl fields or eight massive Dirac fields — so only the dispersion, $\omega=\lvert\vec k\rvert$ above against eight masses below, tells the phases apart; the phase's thermal weight would be $g_*=58$, with no cosmological claim attached.
5. The phase can violate neither $P$ nor $C$ nor $CP$, is exactly blind to the copy index, and needs the restructuring, which changes the index's status rather than the index and supplies the two weak factors as a postulate.

## One-Sentence Version

Above $M_{\mathrm{VR}}$ the sixteen are vector-like by theorem and anomaly-free by counting, parity-symmetric because vector-like, and massless only because two masses are set to zero — so the phase cannot be the whole theory and the restructuring is required by its own symmetry structure.

## What This Simplification Omits

- The conventions section in full, the proof-level detail of the state-count and dispersion discussion, the nine-row checks table, and the summary, notation table and further reading.

Kept: the three claims with their grounds; the mass term, the two singular values and the three reasons for $m=0$; the protection table; the anomaly count with all four benefits and the chirality remark; the state table with $g_*$ and its limit; all six things the phase cannot do including the $\theta_4$ argument; the restructuring's status change and its two-factor postulate; and the full ledger with the generation row's "neither".
