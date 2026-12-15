# __Asymptotic Freedom and the Running of the Strong Coupling: One Coefficient, One Line, One Scale (simplified)__


----> <a href="../articles_physics/asymptotic-freedom-and-the-running-of-the-strong-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The strong coupling is not a constant, and its dependence on scale has a sign that makes the theory calculable: one coefficient $b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f=11-\frac23N_f$ decides everything, the running is a straight line in $1/\alpha_s$ against $\ln\mu$ with slope $b_0/2\pi$, and the coupling is traded for a scale $\Lambda$.

$$
\beta_{g_s}=\mu\frac{dg_s}{d\mu}=-\frac{g_s^3}{16\pi^2}b_0,\qquad \mu\frac{d\alpha_s}{d\mu}=-\frac{b_0}{2\pi}\alpha_s^2,
$$

with $\mu$ the renormalisation scale, $g_s$ the strong coupling, $\alpha_s=g_s^2/4\pi$, $C_A=3$ the adjoint Casimir, $T_R=\frac12$ the trace normalisation and $N_f$ the number of Dirac flavours.

The standing of the article: every number in it is the measured strong force transcribed, so it states no coupling of the Primordial Model — no $g_4$, no $M_{\mathrm{VR}}$, no matching relation — and stands under the corpus's data boundary; the one-loop coefficient is the renormalisation-group article's formula, and what is added here is the arithmetic.
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. Three contributions, and why the sign is negative

| Contribution | Group factor | Term in $b_0$ | At $N_c=3$ |
|---|---|---|---|
| gluon and ghost loops, together | $C_A$ | $\tfrac{11}{3}C_A$ | $+11$ |
| quark loop | $T_R$ per flavour | $-\tfrac43T_RN_f$ | $-\tfrac23N_f$ |

The gluon loop and the ghost loop are separate diagrams with separate signs, and only their sum is $\tfrac{11}{3}C_A$: writing "$+11$ from the gluon" is shorthand for that sum. The two ways of counting quarks agree because one Dirac flavour is two Weyl fermions each with $T=\frac12$.

The count is $11$ of antiscreening against $-\frac23$ of screening per quark: six quarks remove four units, leaving seven, and asymptotic freedom is the statement $11>\frac23N_f$ — at $N_f=6$ the margin is a factor of nearly three.

What the sign says: in the ultraviolet $g_s\to0$ and the partonic description becomes exact; in the infrared $g_s$ grows without bound in perturbation theory and the expansion dies — only the first half is under control, and asymptotic freedom is a statement about short distances that is *derived*, not assumed.

The contrast with QED in one number: for one Dirac fermion $b_0=-\frac43$, so $1/\alpha_u$ *decreases* with energy, from $861.023$ at the electron mass to $128.1$ at $3.27\times10^{-5}$ — the two signs differ because the adjoint Casimir is absent in the abelian case.

### 2. The running is a straight line, and it is checked

The equation separates:

$$
\frac{d}{d\ln\mu}\Bigl(\frac{1}{\alpha_s}\Bigr)=\frac{b_0}{2\pi}\quad\Longrightarrow\quad\frac{1}{\alpha_s(\mu)}=\frac{1}{\alpha_s(\mu_0)}+\frac{b_0}{2\pi}\ln\frac{\mu}{\mu_0},
$$

equivalently $\alpha_s(\mu)=\alpha_s(\mu_0)\bigl/\bigl[1+\frac{b_0\alpha_s(\mu_0)}{2\pi}\ln\frac{\mu}{\mu_0}\bigr]$ — the first form to quote when checking a number, because the arithmetic is linear, the second when explaining why the coupling is small at short distance.

The slope, checked from the numbers: between $1.63\times10^{-19}$ and $9.80\times10^{-19}$, where five flavours are active, $\bigl(7.125-4.939\bigr)/\ln 6=1.220$, against $b_0/2\pi=7.667/6.283=1.220$ — a check that the table was computed from the equation it claims, not a check of QCD.

**Two beta functions carry the name.** The equation solved above is the Gell-Mann–Low beta function, defined with the renormalised field at a fixed normalisation so that the whole scale dependence sits in $g_s$. The Wilsonian beta function is read from the cutoff dependence of an effective action whose field is held fixed in a different sense, and the two differ from two loops onward by a term involving the field's anomalous dimension — sharpest in supersymmetry, where the holomorphic coupling's beta function is one-loop exact and the physical one is not. Every number in this article is one-loop, where the two definitions coincide, so no figure is affected; but a reader comparing with a Wilsonian computation should know which definition is on the page.

### 3. The strength at every scale

Running down from $\alpha_s(M_Z)=0.1179$ with the flavour number changed at each threshold — $m_t=5.64\times10^{-18}$, $m_b=1.37\times10^{-19}$, $m_c=4.15\times10^{-20}$ — and matching $\alpha_s$ continuously:

| $Q$ | $N_f$ | $1/\alpha_s$, one loop | $\alpha_s$, one loop | $\alpha_s$, two loops |
|---|---|---|---|---|
| $4.90\times10^{-20}$ | $4$ | $3.361$ | $0.2975$ | $0.3403$ |
| $1.63\times10^{-19}$ | $5$ | $4.939$ | $0.2025$ | $0.2120$ |
| $9.80\times10^{-19}$ | $5$ | $7.125$ | $0.1403$ | $0.1417$ |
| $2.98\times10^{-18}$ | $5$ | $8.482$ | $0.1179$ | $0.1179$ |
| $3.27\times10^{-16}$ | $6$ | $13.783$ | $0.0726$ | $0.0718$ |

The table shows the coupling falling by a factor of four between $4.90\times10^{-20}$ and $3.27\times10^{-16}$, and the one- and two-loop columns converging as the scale rises — the difference is ten per cent at $6.54\times10^{-20}$ and one per cent at the top. The world average at the $Z$ pole is $\alpha_s(M_Z)=0.1179\pm0.0009$, and the same coupling extracted at other scales agrees once the running is applied, within the truncation error: about $0.30$ at $6.54\times10^{-20}$ and $0.331\pm0.013$ at the $\tau$ mass.

The thresholds are not optional: using $N_f=3$ at all scales instead of four at $6.54\times10^{-20}$ gives $0.332$ rather than $0.274$, an error of a quarter, because a change of $\frac23$ in a coefficient of $8$ is eight per cent of it. And at $6.54\times10^{-20}$ the pattern is one loop $0.274$, two loops $0.296$, measured $\approx0.30$: the two-loop value lands within two per cent and the one-loop misses by eleven — a good outcome to be read correctly, as convergence rather than exactness.

### 4. $\Lambda$, and dimensional transmutation

The integration constant of the running carries the dimension:

$$
\Lambda=\mu_0\exp\Bigl(-\frac{2\pi}{b_0\alpha_s(\mu_0)}\Bigr),\qquad \alpha_s(\mu)=\frac{2\pi}{b_0\ln(\mu/\Lambda)},
$$

so classical QCD with a dimensionless $g_s$ and no scale becomes quantum QCD with a scale and no free dimensionless coupling: the parameter count is unchanged and the theory has lost the ability to be rescaled. The formula is scale-invariant by construction, and that was checked — evaluating $\Lambda$ at different scales with the flavour number held fixed gives the same number to four digits, $2.86\times10^{-21}$ from $\mu=2.98\times10^{-18}$ and from $\mu=1.63\times10^{-18}$, both with five flavours.

$\Lambda$ is one number per flavour number, not one number: $1.37\times10^{-21}$ at $N_f=6$ above the top mass, $2.84\times10^{-21}$ at $N_f=5$ between $m_b$ and $m_t$, $3.89\times10^{-21}$ at $N_f=4$ between $m_c$ and $m_b$, and $4.64\times10^{-21}$ at $N_f=3$ below $m_c$ — the same physics written with a different set of active quarks, and what is invariant is the coupling at a given scale.

What $\Lambda$ is not: it is not a mass, since it is defined by the truncation of a series and moves when the truncation changes, and at two loops the pole moves by a factor of a few; it is not scheme-independent, since $\Lambda'=\Lambda e^{c/2b_0}$ with $c$ a computable scheme-dependent constant, so what *is* scheme-independent is only the first two coefficients $b_0$ and $b_1$; and it is not well determined, since $\partial\ln\Lambda/\partial\alpha_s=-2\pi/(b_0\alpha_s^2)=-59$, so $\delta\alpha_s(M_Z)=0.0009$ becomes $\delta\Lambda/\Lambda=5.3$ per cent, about $\pm1.63\times10^{-22}$ on $2.84\times10^{-21}$ — a one per cent error in the coupling is a five per cent error in the only scale of the strong interaction. Nor is it the vacuum energy, though it sits in the same place: the natural size of the QCD vacuum energy density is $\Lambda_3^4\approx1.09\times10^{-79}$ for $\Lambda_3=4.64\times10^{-21}$, a factor of seven smaller if $\Lambda_5$ is used.

### 5. Where perturbation theory dies, and the edge of the theory

The expansion parameter is $\alpha_sb_0/2\pi$, which is $0.14$ at $M_Z$ and $0.35$ at $6.54\times10^{-20}$; the series is asymptotic, each order smaller than the last until the terms grow again. Setting $\alpha_s=1$ gives $\mu=9.31\times10^{-21}$ with three flavours and $6.47\times10^{-21}$ with five, so below about $9.80\times10^{-21}$ the coupling is of order one and every term is as large as the first; below that the relevant description is the lattice, and what is *not* available is a derivation of confinement.

As a consequence no $\alpha_s$ is quoted without a scale and a scheme, and no two determinations are compared without running both to a common scale.

The edge: $b_0$ vanishes between $N_f=16$ and $N_f=17$ — $\frac13$ at sixteen and $-\frac13$ at seventeen — so seventeen Dirac flavours is not asymptotically free, the boundary being exactly $N_f=\frac{33}{2}$; just below it the two-loop coefficient is negative and the beta function balances at $\alpha_s^*\approx0.0416$ for $N_f=16$, small enough for perturbation theory, and for $N_f$ between about $8$ and $16$ the theory is believed conformal in the infrared — the conformal window. The Standard Model has six flavours and $b_0=7$ above the top mass, far from the edge, and that margin is what lets perturbation theory be useful over four orders of magnitude in energy; QED, with $b_0=-\frac43$ and no adjoint contribution, has no window and no one-loop fixed point, only the Landau pole at $m_{e}\exp(3\pi/2\alpha_u)$, about $4.58\times10^{257}$.

### 6. One coefficient, two readings: running and the proton mass

For massless quarks the energy–momentum tensor has a nonzero trace, and the trace is the beta function,

$$
\sum_{\imath}\varepsilon_{\imath}T_{\imath\imath}=\frac{\beta_{g_s}}{2g_s}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}=-\frac{b_0\alpha_s}{8\pi}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath},
$$

so a scale-free classical theory acquires a mass scale through the same coefficient that governs the running, and the proton mass is the matrix element of that trace, $m_p=\frac{1}{2m_p}\langle p|\sum_{\imath}\varepsilon_{\imath}T_{\imath\imath}|p\rangle$. Lattice QCD puts the quark-mass contribution at a few per cent of $m_p=3.07\times10^{-20}$ — of order $1\%$ for the $u$ and $d$ current masses alone, nearer $5\%$ once the pion–nucleon sigma term is used — the rest being in the energy of the gluon field. The running and the mass gap are two readings of one coefficient.

## Five-Sentence Summary

1. One coefficient $b_0=11-\frac23N_f$ decides the strong running, positive for every $N_f\le16$ because antiscreening's eleven outweighs each quark's $-\frac23$.
2. The one-loop solution is a straight line in $1/\alpha_s$ against $\ln\mu$ with slope $b_0/2\pi$, verified at $1.220$ against $7.667/6.283$ between $1.63\times10^{-19}$ and $9.80\times10^{-19}$.
3. The coupling falls from $0.2975$ at $4.90\times10^{-20}$ to $0.0726$ at $3.27\times10^{-16}$ at one loop, agreeing with $\alpha_s(M_Z)=0.1179\pm0.0009$, and at $6.54\times10^{-20}$ one loop gives $0.274$, two loops $0.296$, against roughly $0.30$ measured.
4. The coupling is traded for a scale, $\Lambda=\mu_0\exp(-2\pi/b_0\alpha_s(\mu_0))$, which is neither a mass, nor scheme-independent, nor well determined — $\partial\ln\Lambda/\partial\alpha_s=-59$ amplifies $0.0009$ into $5.3$ per cent.
5. Perturbation theory dies below about $9.80\times10^{-21}$ where $\alpha_s$ reaches one, and the same coefficient appears in the trace anomaly that makes the proton's mass.

## One-Sentence Version

One positive coefficient $b_0=11-\frac23N_f$ makes the strong coupling fall as a straight line in $1/\alpha_s$ against $\ln\mu$, trades the dimensionless coupling for a scale $\Lambda$ that is not observable, and reappears in the trace anomaly that gives the proton its mass.

## What This Simplification Omits

- The introduction's framing of the article's data status, the conversion algebra between the two beta-function forms, the full ten-row running table, the measured values at other scales in full, the section on what the group article already did, the ledger of what the framework supplies, the summary, the notation table and the further reading.

Kept: the claim with both beta functions and every symbol, including the Gell-Mann–Low against Wilsonian distinction and their one-loop coincidence; the data-boundary statement; the three-contribution table with the ghost-splitting caution and the Dirac–Weyl conversion; the count $11$ against $-\frac23$; both halves of the sign's meaning; the QED contrast with $861.023$ and $128.1$ at $3.27\times10^{-5}$; the separated solution in both forms and their uses; the $1.220$ slope check; the trimmed running table with all five rows' values; the factor-of-four fall and the column convergence; $\alpha_s(M_Z)=0.1179\pm0.0009$ and the $\tau$ mass value; the threshold error of a quarter with $0.332$ against $0.274$; the three-order comparison at $6.54\times10^{-20}$; $\Lambda$'s definition and the four-digit scale-invariance check; the four $\Lambda$ values; the three things $\Lambda$ is not with $-59$, $5.3$ per cent and $\pm1.63\times10^{-22}$; the vacuum-energy comparison; the expansion parameter at both scales; the two $\alpha_s=1$ scales and $9.80\times10^{-21}$; the scheme-and-scale discipline; the edge with $\frac13$, $-\frac13$, $\frac{33}{2}$, $0.0416$, the conformal window and the Landau pole; and the trace anomaly with $m_p=3.07\times10^{-20}$ and the $\sim1\%$ and $\sim5\%$ quark-mass fractions.
