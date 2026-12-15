# __Jets, the QCD Cross Section and the Infrared Structure (simplified)__


----> <a href="../articles_physics/jets-the-qcd-cross-section-and-the-infrared-structure.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** This is the article that computes quantities whose individual terms are infinite: every real-emission diagram at order $\alpha_s$ diverges when a gluon is soft or collinear and every virtual diagram diverges at the same points, and only their sum is finite — so the subject is what survives the cancellation and how the surviving logarithms are summed.

The four statements that carry it: the total cross section is computable and blind, $R=N_c\sum_fQ_f^2[1+\alpha_s/\pi+c_2(\alpha_s/\pi)^2+\cdots]$ with $N_c=3$ the number of colours and $Q_f$ the quark charges; a jet is a definition and the definition is part of the prediction; the divergences cancel because the measurement is inclusive; and what survives is a logarithm that must be summed into an exponential.

The article's standing: everything below is standard theory in the corpus's coordinates — standard input, not a framework result — since the strong group is the sharpest boundary in the corpus.
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. $R$ is the cleanest prediction and the bluntest coupling measurement

The Born-level values are exact rationals because the charges are: $\sum_fQ_f^2=\frac23$ and $R_0=2$ for $u,d,s$; $\frac{10}{9}$ and $R_0=\frac{10}{3}=3.333$ adding $c$ at threshold $2m_c$; $\frac{11}{9}$ and $\frac{11}{3}=3.667$ adding $b$ at $2m_b$; $\frac53$ and $R_0=5$ adding $t$ at $2m_t$.

Each step is a separate measurement of $N_c$ — the $11/3$ plateau excludes $N_c=1$ and $N_c=4$ by a wide margin — and the staircase does *not* test the coupling, since the correction is only a few per cent: with $\alpha_s$ run from $\alpha_s(M_Z)=0.1179$ and $c_2=1.4092-0.0781N_f$, the $M_Z$ row gives $R_0=3.667$, $3.804$ at order $\alpha_s$ and $3.810$ at order $\alpha_s^2$, against a measured value on the $b$-inclusive plateau of about $3.9$ — within two and a half per cent, against a number that also carries electroweak and radiative corrections of that size.

Why it is blunt: the correction is $\alpha_s/\pi\approx0.04$, so $\delta\alpha_s=\pi\,\delta R/R_0=\pi\times0.078/3.667\approx0.067$ for a two per cent measurement of $R$ — half the value of $\alpha_s$ itself — and inverting the leading formula against $R=3.9$ gives $\alpha_s=0.20$ against the $0.14$ the running demands, a factor of $1.45$ out.

### 2. A jet is a definition, and the definition enters the prediction

A quark does not reach a detector; it fragments into a collimated spray, and a jet is the algorithm that recovers the quark's four-momentum from the spray — a choice between cone algorithms, whose boundary is set by a geometric parameter $R$, and sequential recombination, which is infrared and collinear safe by construction because its ordering variable is the resolution.

Rapidity and pseudorapidity are different variables: the pseudorapidity is $\eta=-\ln\tan(\vartheta/2)$, a function of the polar angle, and the rapidity is $\theta_{\mathrm{rap}}=\operatorname{artanh}\beta$, a function of energy and longitudinal momentum; they coincide only for a massless particle. The corpus keeps $\eta$ for the angle and $\theta_{\mathrm{rap}}$ for the rapidity.

In the generalised $\nu_T$ family the distance measure is $d_{ij}=\min(4\pi^2\nu_{Ti}^{2p},4\pi^2\nu_{Tj}^{2p})\delta R_{ij}^2/R^2$ with $d_{iB}=4\pi^2\nu_{Ti}^{2p}$, and the exponent $p$ selects the algorithm: $p=1$ is $\nu_T$, $p=0$ is Cambridge–Aachen, $p=-1$ is anti-$\nu_T$, the default at the LHC because it produces geometrically regular jets.

The number of jets in an event is not a property of the event but of the event and the resolution: at a coarse resolution any event is two-jet, at a fine one every event is many-jet, so a cross section "for three jets" is meaningless until the resolution is given.

The three-jet rate at order $\alpha_s$ comes wholly from $e_{+}e_{-}\to q\bar qg$,

$$
\frac{\sigma_3}{\sigma_0}=\frac{2\alpha_sC_F}{\pi}\ln^2\frac1y\Bigl[1+O\Bigl(\frac{1}{\ln(1/y)}\Bigr)\Bigr],
$$

with $C_F=\frac43$ and $y$ the resolution; at $y=0.02$ the leading log alone is $1.532$ — impossible for a rate — and the subleading $-\frac32\ln(1/y)$ is not small, which is why the table of that section shows the two orders separately. The squaring has a reason: one logarithm comes from the soft energy integration $\int dE/E$, the other from the collinear angle integration $\int d\theta/\theta$, and the ranges are independent, so the probability is a product of two logs.

### 3. Two divergences, and why they cancel

Soft: a gluon of energy $E\to0$ has an amplitude $\propto1/E$, so the squared amplitude is $1/E^2$ and the phase space carries a factor $E$ from $d^3\nu_\Phi/2E$, leaving $\int_0^{E_{\max}}dE/E$ — logarithmically divergent, and the divergence is not an artefact of perturbation theory but the statement that the number of soft gluons is indeterminate. Collinear: a gluon at angle $\theta\to0$ has amplitude $\propto1/\theta$, since the emission is coherent over a transverse distance growing as the angle falls, so the rate goes as $d\theta/\theta$.

One sentence covers both: a divergence appears whenever a configuration with $n$ partons is physically indistinguishable from one with $n+1$, and the divergence is the infinite volume of that indistinguishable region. Give the fermion a mass and the collinear divergence becomes $\ln(Q^2/m^2)$; give the gluon a mass and the soft one becomes $\ln(Q^2/m_g^2)$ — QCD has no such masses, so the logarithms are large.

They cancel because the measurement is inclusive: Bloch–Nordsieck for the soft emissions, whose sum with the virtual correction is finite, and Kinoshita–Lee–Nauenberg for the collinear ones, summed over degenerate final states order by order. The physical content: a hard process is never observed in isolation, since an electron–positron annihilation into a quark pair always produces an indeterminate number of soft gluons, so the quark pair alone is not a state any apparatus can prepare. What cancellation does *not* give is a finite distribution: thrust, jet mass and energy–energy correlation keep logarithms, because the measurement is not inclusive enough to remove them.

### 4. The splitting functions and their sum rules

The collinear limit is described by four kernels — the same objects that drive the evolution of the parton densities, appearing once in DGLAP and once in the shower:

$$
P_{qq}(z)=C_F\Bigl[\frac{1+z^2}{1-z}\Bigr]_+,\qquad P_{gq}(z)=C_F\frac{1+(1-z)^2}{z},\qquad P_{qg}(z)=T_R\bigl[z^2+(1-z)^2\bigr],
$$

with $P_{gg}$ the gluon's own kernel and $z$ the fraction of the parent's momentum carried by the emitted parton's sibling.

The integrals, evaluated with a four-million-point quadrature using the plus prescription as $\int[F]_+h=\int F(z)[h(z)-h(1)]$: $\int_0^1P_{qq}dz=0$ exactly, $\int_0^1zP_{qq}dz=-\frac{16}{9}$, $\int_0^1z^2P_{qq}dz=-\frac{25}{9}$, $\int_0^1zP_{gq}dz=+\frac{16}{9}$, $\int_0^1P_{qg}dz=\frac13$, $\int_0^1zP_{qg}dz=\frac16$, and $\int_0^1z[P_{qq}+P_{gq}]dz=0$ exactly — $1.4\times10^{-14}$ on the grid, which is the quadrature's own rounding.

That last identity is energy conservation on the quark line: the momentum a quark loses is exactly what a gluon gains, and it is not imposed but follows from the two kernels. And $\int P_{qq}=0$ is the deepest: a quark that radiates is still one quark — what keeps baryon number fixed in DGLAP, and what makes a branching a redistribution of momentum rather than a creation of partons.

### 5. The double logarithm and the Sudakov exponent

For a soft gluon of energy $E$ at angle $\theta$ from a massless fermion of energy $Q$, the emission probability is the eikonal $dw=\frac{\alpha_sC_F}{\pi}\frac{dE}{E}\frac{d\theta}{\theta}$ — it factorises, which is why the logs come in pairs. Integrating the energy from a resolution $Q_0$ to $Q$ and the angle from $Q_0/Q$ to $1$ — the lower limit being where the transverse momentum falls below the resolution — gives the mean number of emissions

$$
W=\frac{2\alpha_sC_F}{\pi}\ln^2\frac{Q}{Q_0},
$$

the factor two counting the two fermions of the dipole.

At $Q=M_Z$ with $\alpha_s=0.118$ and $Q_0=1.63\times10^{-19}$, $\ln(2.98\times10^{-18}/1.63\times10^{-19})=2.903$ and $W=\frac{2\times0.1179\times\frac43}{\pi}\times2.904^2=0.844$: $W$ is of order one, which is the whole reason the truncation fails — the expansion parameter is not $\alpha_s$ but $\alpha_s\ln^2$. The no-emission probability is its exponential,

$$
\mathcal{R}_{\mathrm{ev}}(Q,Q_0)=\exp\Bigl[-\frac{2\alpha_sC_F}{\pi}\ln^2\frac{Q}{Q_0}\Bigr],
$$

the Sudakov form factor, which is not an approximation to a sum but *is* the sum of the leading double logarithms to all orders, because independent emissions multiply probabilities.

The numbers: at $Q_0=1.63\times10^{-19}$ only $43$ per cent of $Z$ events are two-jet, at $6.54\times10^{-19}$, $79$ per cent, and at $9.80\times10^{-20}$, $31$ per cent; replacing one log by $\ln(Q/\Lambda_{\mathrm{eff}})$, as the modified leading-log approximation does, changes the exponent from $0.844$ to $1.779$ and the no-emission probability from $0.43$ to $0.17$. Neither number is a prediction of the measured two-jet fraction, which needs the full shower and hadronisation.

The shower is the numerical evaluation of this resummation: draw a random number, solve $\mathcal{R}_{\mathrm{ev}}(t,t_1)=r$ for the next scale, branch if above the cutoff — the splitting functions plus a random number generator, with the ordering variable not optional, the angle version being the one that gets coherence right. Below a cutoff of order $3.27\times10^{-20}$ a fitted model hadronises, with an event-shape correction $\langle1-T\rangle_{\text{had}}\approx1.63\times10^{-20}/Q$ — $0.036$ at $4.57\times10^{-19}$, $0.015$ at $1.11\times10^{-18}$, $0.0055$ at $M_Z$, roughly ten per cent of the perturbative $0.05$ there — scaling as a power because it is a non-perturbative mass scale over the hard scale.

### 6. Infrared safety is the criterion

An observable is infrared safe if its value on an $n$-parton configuration equals its value on any $(n+1)$-parton configuration obtained by adding an infinitely soft parton or splitting one collinearly — the test being to compute it, split one parton collinearly, and compare.

| Observable | Safe? | Why |
|---|---|---|
| total cross section | yes | fully inclusive |
| thrust, $C$-parameter, jet broadening | yes | defined by momenta, insensitive to splitting |
| jet rates with a sequential algorithm | yes | its distance measure vanishes for collinear pairs |
| jet rates with a fixed cone and no seedless procedure | not always | the boundary can depend on a soft parton |
| number of charged particles | no | a collinear splitting changes the count |
| $b$-tagged jet multiplicity at fixed parton level | no | flavour is not infrared safe |

The charged multiplicity is the cleanest negative example: a perfectly good measured quantity with no perturbative expansion, because the number of partons is not a perturbative concept. The lesson is that an infrared-safe observable is a functional on the *final state* rather than on the partonic description.

What the algebra supplies is kinematic only — the null structure hosting the light-cone decomposition the eikonal and collinear factorisation rest on — and the limitation is plain: the divergences are properties of a connection theory's phase space and the cancellation is a theorem about that phase space, and neither is an object of $\mathbb{B}$, which has no $\mathrm{SU}(3)$ and no triplet.

## Five-Sentence Summary

1. $R$ is the cleanest QCD prediction, with exact Born plateaus $2$, $10/3$, $11/3$, $5$ measuring $N_c$, and it is the bluntest coupling determination because the correction is four per cent.
2. A jet is an algorithm, and since the number of jets depends on the resolution, a cross section without a stated algorithm is not a prediction.
3. Soft and collinear divergences appear when an $n$-parton configuration is indistinguishable from an $(n+1)$-parton one, and they cancel only in inclusive quantities, by Bloch–Nordsieck and Kinoshita–Lee–Nauenberg.
4. What survives is a double logarithm, $W=\frac{2\alpha_sC_F}{\pi}\ln^2(Q/Q_0)=0.844$ at $Q_0=1.63\times10^{-19}$, which must be exponentiated into the Sudakov form factor.
5. The splitting functions obey exact sum rules — $\int P_{qq}=0$ and $\int z(P_{qq}+P_{gq})=0$ — and observables must be infrared safe to have a perturbative expansion at all.

## One-Sentence Version

QCD's infrared structure is finite only in inclusive quantities, where soft and collinear divergences cancel, leaving double logarithms that exponentiate into the Sudakov form factor and demanding that observables, and jet definitions, be infrared safe.

## What This Simplification Omits

- The introduction's framing, the full $R$ correction table, the two-family algorithm comparison, the three-jet table's intermediate rows, the explicit plus-prescription derivation, the shower's ordering-variable discussion in full, the $1/Q$ dimensional argument, the LEP fit values, the ledger of what the framework supplies, the summary, the notation table and the further reading.

Kept: the claim and the four statements; the standing; the exact Born plateaus with thresholds; the $N_c$ verdict and the $R$ values at $M_Z$ with the $3.9$ measurement and two-and-a-half per cent; $\delta\alpha_s\approx0.067$ and the factor $1.45$; the jet-as-definition point; the distance measure with all three $p$ values; the three-jet formula with $C_F=\frac43$ and the $1.532$ at $y=0.02$; the origin of the squared log; both divergences with their amplitudes and masses; the indistinguishability sentence; the two theorems and the physical statement; the distribution caveat; the three kernels; all seven sum-rule values with the $1.4\times10^{-14}$; the eikonal and $W=0.844$; the Sudakov form factor and its all-orders meaning; the jet-fraction numbers and the improved-log values; the shower and hadronisation with all four corrections; the infrared-safety table in full; and the $\mathbb{B}$ limitation.
