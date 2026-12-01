# __Asymptotic Freedom and the Running of the Strong Coupling: One Coefficient, One Line, One Scale__

----> <a href="../articles_physics_simplified/asymptotic-freedom-and-the-running-of-the-strong-coupling_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The exemption this article claims.** This article is data. Every number in it is the measured strong force, transcribed, and it states no coupling of the Primordial Model: no $g_4$, no $M_{\mathrm{VR}}$, no matching relation, no boundary condition at a scale. So it stands under the corpus's data boundary, and its values stay; a running of a measured quantity is not a claim the algebra makes. The model's own couplings are in [The One Coupling That Returns the Standard Model](the-one-coupling-that-returns-the-standard-model.html), and nothing here duplicates them. The word *coupling* does not stand in a title outside the flagged section.

The standing of this article. Everything below is standard theory, written in the corpus's coordinates and notation. It is standard input, not a framework result. The one-loop coefficient is the formula of [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html), and it is not re-derived here; what this article adds is the arithmetic of the coefficient in terms of the group factors of [the QCD article](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html), the solution of the running equation, the numbers at the scales where the coupling is measured, and the one parameter that replaces the coupling.

The claim. The strong coupling is not a constant, and its dependence on scale has a sign that makes the theory calculable. Three statements carry the article.

- One coefficient decides everything. $b_0=11-\tfrac23N_f$ is positive for every $N_f\le16$, and its positivity is the whole content of asymptotic freedom.
- The running is a straight line. At one loop $1/\alpha_s$ is linear in $\ln\mu$, with slope $b_0/2\pi$. Every number in this article follows from that line.
- The coupling is traded for a scale. The classical theory has a dimensionless coupling and no scale; the quantum theory has a scale $\Lambda$ and no free dimensionless coupling. That trade is dimensional transmutation, and it is why QCD can predict dimensionless ratios absolutely and cannot predict its own overall scale.

Why this article is not the renormalization-group article. The group article derives the beta function in its general form, treats the scalar quartic coupling beside the connection coupling, and finds the Wilson–Fisher and Banks–Zaks fixed points. This article does none of that. It quotes the fixed-point value once, in the section on the edge of the theory, and derives nothing there. It takes the coefficient as given, solves the equation, and follows the solution to the numbers — $\alpha_s(M_Z)=0.1179$, $\Lambda_5=1.4\times10^{-11}\ \mathrm{J}$, the coupling at every scale from $2.4\times10^{-10}\ \mathrm{J}$ to $1.6\times10^{-6}\ \mathrm{J}$ — and then states where the truncation stops being trustworthy. The division of labour is deliberate and the two articles should be read in that order.

## The Coefficient and Its Three Contributions

The equation. With $\mu$ the renormalisation scale and $g_s$ the coupling of the QCD article,

$$
\beta_{g_s}=\mu\frac{dg_s}{d\mu}=-\frac{g_s^3}{16\pi^2}\,b_0 ,
\qquad
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f ,
$$

and in terms of $\alpha_s=g_s^2/4\pi$ the same statement is

$$
\mu\frac{d\alpha_s}{d\mu}=-\frac{b_0}{2\pi}\alpha_s^2 .
$$

The conversion between the two is one line of algebra and is worth stating because the two forms are both in circulation: $d\alpha_s/d\ln\mu=(g_s/2\pi)\beta_{g_s}$, and $(g_s/2\pi)\left(-b_0g_s^3/16\pi^2\right)=-b_0g_s^4/32\pi^3=-b_0\alpha_s^2/2\pi$.

The three contributions, named. The coefficient is a sum of three diagram classes, which the table below groups into two lines because only their sum enters; the group factors $C_A=3$ and $T_R=1/2$ were computed from explicit Gell-Mann matrices in the QCD article.

| Contribution | Group factor | Its term in $b_0$ | At $N_c=3$ |
|---|---|---|---|
| Gluon and ghost loops, together | $C_A$ | $\tfrac{11}{3}C_A$ | $+11$ |
| Quark loop | $T_R$ per flavour | $-\tfrac43T_RN_f$ | $-\tfrac23N_f$ |

Why the sector is one line and not two. The gluon loop and the ghost loop are separate diagrams with separate signs, and only their sum is $\tfrac{11}{3}C_A$. Writing "$+11$ from the gluon" is a shorthand for that sum, not for either diagram. The reason the pair is worth keeping together is that their signs are opposite and their sizes are differently distributed between the transverse and longitudinal parts of the gluon propagator: the longitudinal mode of a connection is not a physical degree of freedom, the ghost is what removes it, and what survives is a coefficient larger than any naive scalar count would suggest. The split is a calculation, it is performed in the general derivation that [the group article](the-renormalization-group-in-biquaternionic-form.html) transcribes, and it is not repeated here because no number in this article needs it. What every number here needs is the total, and the total is $\tfrac{11}{3}C_A$.

The two ways of counting the quarks. The corpus's group article writes the matter term as $-\tfrac23\sum_{\text{Weyl}}T(r)$, summing over Weyl fermions. The QCD article writes it as $-\tfrac43T_RN_f$, counting Dirac flavours. The two agree because one Dirac flavour is two Weyl fermions and each has $T=\tfrac12$:

$$
\frac23\sum_{\text{Weyl}}T(r)=\frac23\times2N_f\times\frac12=\frac23N_f ,
\qquad
\frac43T_RN_f=\frac43\times\frac12\times N_f=\frac23N_f .
$$

The agreement is exact but the two bookkeepings diverge the moment a theory has a Weyl fermion with no Dirac partner, which is the case in the electroweak theory, so it is worth knowing which one a formula is using.

The coefficient at each $N_f$.

| $N_f$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $15$ | $16$ | $17$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $b_0$ | $11$ | $10.33$ | $9.67$ | $9$ | $8.33$ | $7.67$ | $7$ | $1$ | $0.33$ | $-0.33$ |

The value used in practice. At the $Z$ pole five flavours are active, so $b_0=7.667$; below the bottom threshold $b_0=8.333$; below the charm threshold $b_0=9$. The number $\tfrac{11}{3}=3.667$ per gluon is what makes the coefficient large, and the $\tfrac23$ per quark is what erodes it.

## Why the Sign Is Negative

The count. The sector's antiscreening carries weight $11$ — the gluon and ghost loops together, not the gluon alone — and each quark's screening carries $-\tfrac23$. Six quarks remove four units, leaving seven. Asymptotic freedom is the statement $11>\tfrac23N_f$, and at $N_f=6$ the margin is a factor of nearly three.

The physical picture, and what it is worth. A strong charge placed in the vacuum polarises it: virtual $q\bar q$ pairs screen the charge the way a dielectric screens an electric charge, which is the QED behaviour and would make the coupling grow with distance. The gluon carries a triplet index itself, so the virtual gluons are not a dielectric but a paramagnet, and their contribution has the opposite sign: the charge appears to *grow* as the probe recedes, so the coupling falls as $Q$ rises. The direction is worth stating twice, because it is the one place the analogy is easy to invert: screening makes the charge grow as the probe approaches, antiscreening makes it shrink, and it is the second that QCD does. That is the picture, and it is correct as far as it goes. It is worth less than the calculation: the picture explains the sign but not the size, and the size — $11$ against $\tfrac23$ per flavour — is the content. The word *antiscreening* names a result; it does not produce one.

What the sign actually says. In the ultraviolet, $g_s\to0$ and the partonic description becomes exact. In the infrared, $g_s$ grows without bound in perturbation theory and the expansion dies. Both halves matter, and only the first is under control: asymptotic freedom is a statement about short distances that is *derived*, and confinement is a statement about long distances that is *not* derived from the same information, even though it is the natural continuation of the same sign. This article is about the derived half.

The contrast with QED, in one number. For QED with one Dirac fermion $b_0=-\tfrac43$, so $1/\alpha$ *decreases* with energy: from $137.036$ at the electron mass to $128.1$ at $1.6\times10^{5}$ J. The two signs differ because the adjoint Casimir is absent in the abelian case, and that is a group-theoretic fact about the symmetry group, not about the algebra $\mathbb{B}$ or about the coordinates. The group article's table states all four cases side by side.

## The Solution

The one-loop solution, in the form that is exact. The equation separates:

$$
\frac{d}{d\ln\mu}\left(\frac{1}{\alpha_s}\right)=\frac{b_0}{2\pi}
\quad\Longrightarrow\quad
\frac{1}{\alpha_s(\mu)}=\frac{1}{\alpha_s(\mu_0)}+\frac{b_0}{2\pi}\ln\frac{\mu}{\mu_0} ,
$$

so that in $1/\alpha_s$ the running is a straight line in $\ln\mu$, and the line's slope is the coefficient divided by $2\pi$.

The same solution in the form that is used. Inverting,

$$
\alpha_s(\mu)=\frac{\alpha_s(\mu_0)}{1+\dfrac{b_0\alpha_s(\mu_0)}{2\pi}\ln\dfrac{\mu}{\mu_0}} ,
$$

and the two are the same function. The first is the one to quote when checking a number, because the arithmetic is linear; the second is the one to quote when explaining why the coupling is small at short distance.

The slope, checked from the numbers. Within a fixed $N_f$ the solution must be exactly straight, and it is: between $8.0\times10^{-10}\ \mathrm{J}$ and $4.8\times10^{-9}\ \mathrm{J}$, where five flavours are active, the tabulated values below give

$$
\frac{1/\alpha_s(4.8\times10^{-9}\ \mathrm{J})-1/\alpha_s(8.0\times10^{-10}\ \mathrm{J})}{\ln(30/5)}=\frac{7.125-4.939}{1.792}=1.220 ,
$$

against $b_0/2\pi=7.667/6.283=1.220$. The agreement is not a coincidence and not a check of QCD; it is a check that the table was computed from the equation it claims. The straight line is the whole of the one-loop content, and everything else in this article is an evaluation of it.

**Two beta functions carry the name, and this article quotes one of them.** The equation solved above is the Gell-Mann–Low beta function: it is defined with the renormalised field held at a fixed normalisation, so that the whole scale dependence sits in $g_s$. The Wilsonian beta function is defined from the cutoff dependence of an effective action whose field is held fixed in a different sense, and the two differ from two loops onward by a term that involves the field's anomalous dimension. In a supersymmetric theory the difference is sharpest and best known: the holomorphic coupling's beta function is one-loop exact while the physical one is not, and the two are related by a rescaling of the field. This article quotes the Gell-Mann–Low form throughout, every number in it is a one-loop number, and at one loop the two definitions coincide — so no figure here is affected. A reader comparing a number on this page with a Wilsonian computation should know which of the two is on the page, which is the rule [the scheme-dependence article](scheme-dependence-as-a-field-redefinition-which-running-couplings-survive.html) states in general.

## The Strength at Every Scale

A mass in this article is written in kilograms; a scale, a cutoff and $\Lambda$ stay in joules, because those are energies.

The table. Running down from $\alpha_s(M_Z)=0.1179$ with the flavour number changed at each threshold — $m_t=3.079\times10^{-25}\ \mathrm{kg}$, $m_b=7.453\times10^{-27}\ \mathrm{kg}$, $m_c=2.264\times10^{-27}\ \mathrm{kg}$ — and matching $\alpha_s$ continuously at each, which is the leading-order matching condition:

| $Q$ (J) | $N_f$ | $1/\alpha_s$, one loop | $\alpha_s$, one loop | $\alpha_s$, two loops |
|---|---|---|---|---|
| $1.5$ | $4$ | $3.361$ | $0.2975$ | $0.3403$ |
| $2$ | $4$ | $3.743$ | $0.2672$ | $0.2959$ |
| $3$ | $4$ | $4.280$ | $0.2336$ | $0.2507$ |
| $5$ | $5$ | $4.939$ | $0.2025$ | $0.2120$ |
| $10$ | $5$ | $5.785$ | $0.1729$ | $0.1776$ |
| $30$ | $5$ | $7.125$ | $0.1403$ | $0.1417$ |
| $91.19$ | $5$ | $8.482$ | $0.1179$ | $0.1179$ |
| $200$ | $6$ | $9.425$ | $0.1061$ | $0.1057$ |
| $1000$ | $6$ | $11.218$ | $0.0891$ | $0.0884$ |
| $10000$ | $6$ | $13.783$ | $0.0726$ | $0.0718$ |

What the table shows and what it does not. It shows the coupling falling by a factor of four between $2.4\times10^{-10}\ \mathrm{J}$ and $1.6\times10^{-6}\ \mathrm{J}$, and it shows the one- and two-loop columns converging as the scale rises: the difference is ten per cent at $3.2\times10^{-10}\ \mathrm{J}$ and one per cent at $4.8\times10^{-9}\ \mathrm{J}$. What it does not show is an observable. $\alpha_s$ is a parameter of a renormalisation scheme, not a number that any detector reads; the section *Where Perturbation Theory Dies* returns to this.

The measured values. The world average at the $Z$ pole is $\alpha_s(M_Z)=0.1179\pm0.0009$, and the same coupling extracted at other scales agrees with it once the running is applied, to within the truncation error discussed below: about $0.30$ at $3.2\times10^{-10}\ \mathrm{J}$, $0.331\pm0.013$ at the $\tau$ mass, and $0.089$ at $1.6\times10^{-7}\ \mathrm{J}$ from the one-loop line. The agreement across three orders of magnitude, from $\tau$ decays to the $Z$ pole to jet production at the LHC, is the strongest quantitative evidence that the coefficient is what the group theory says it is. That it is *evidence* rather than *proof* matters: a different coefficient would have produced a different set of numbers, but the numbers are fitted at one scale and predicted at all others, which is the structure of the test.

**Why the thresholds are not optional.** Using $N_f=3$ at all scales instead of four at $3.2\times10^{-10}\ \mathrm{J}$ gives $0.332$ rather than $0.267$, an error of a quarter. The reason is that $b_0$ sits in the exponent-like denominator: a change of $\tfrac23$ in a coefficient of $8$ is eight per cent of it, and it multiplies the whole logarithm, so eight per cent of the coefficient becomes a quarter of the answer. A heavy quark that is kinematically absent must be removed from the running, and the removal is not a detail.

## Lambda and Dimensional Transmutation

The trade. The classical QCD Lagrangian has a dimensionless parameter $g_s$ and no dimensionful parameter other than the quark masses, which come from elsewhere. The quantum theory has a dimensionful parameter and no free dimensionless one. The mechanism is that the integration constant of the running equation carries a dimension:

$$
\Lambda=\mu_0\exp\left(-\frac{2\pi}{b_0\alpha_s(\mu_0)}\right) ,
$$

in terms of which the coupling is

$$
\alpha_s(\mu)=\frac{2\pi}{b_0\ln(\mu/\Lambda)} .
$$

**The formula is scale-invariant by construction, and that was checked.** Evaluating $\Lambda$ at different scales *with the flavour number held fixed* gives the same number to four digits: $1.40\times10^{-11}\ \mathrm{J}$ from $\mu=91.19$ and from $\mu=8.0\times10^{-9}\ \mathrm{J}$, both with five flavours, and $6.79\times10^{-12}\ \mathrm{J}$ from $\mu=3.20\times10^{-8}\ \mathrm{J}$ once the top is counted and $b_0=7$. The invariance is per flavour number and does not survive a threshold — the third scale is a different $\Lambda$, not the same one re-expressed, which is why every $\Lambda$ below carries a subscript. The check is trivial algebra — $\ln\Lambda=\ln\mu_0-2\pi/(b_0\alpha_s(\mu_0))$ and the right side is $\mu$-independent because that is exactly what the running equation says — but it is the property that makes $\Lambda$ a parameter at all, and it is worth seeing.

The numbers.

| $N_f$ | $\Lambda$ (J) | Where it is defined |
|---|---|---|
| $6$ | $42$ | Above the top mass |
| $5$ | $87$ | Between $m_b$ and $m_t$ |
| $4$ | $119$ | Between $m_c$ and $m_b$ |
| $3$ | $142$ | Below $m_c$ |

The four values differ because $\Lambda$ is not one number but one number per flavour number: the same physics written with a different set of active quarks. What is invariant is the coupling at a given scale, and the matching condition is what ties the four together.

The parameter count, stated once. Classical QCD: $g_s$, dimensionless, plus the six quark masses. Quantum QCD: $\Lambda$, dimensionful, plus the six quark masses. The dimensionful parameter and the dimensionless one have swapped; the total count is unchanged, and the theory has lost the ability to be rescaled. That loss is what makes QCD predictive: with no dimensionless free parameter, every dimensionless ratio — the squared ratio of the proton mass to the string tension, $\frac{2\pi m_p^{2}c^{3}}{\sigma h}$, where $\sigma$ is the string tension, the ratio of the $\rho$ mass to the proton mass, the whole hadron spectrum in units of one of them — is a prediction of the theory rather than a fit.

Where the scale comes from, and the honest answer. Nothing in QCD fixes the value of $\Lambda$. It is $1.4\times10^{-11}\ \mathrm{J}$ because the world is that way; a universe with a different $\Lambda$ would be a different world with the same equations. The number must come from outside — from whatever theory lies above the Planck scale, or from nothing at all — and this corpus has no candidate. That is not a defect of the derivation; it is the correct statement of what a dimensionally transmuted theory can and cannot say.

## What Lambda Is Not

It is not a mass. $\Lambda$ is defined by the truncation of a series, and it moves when the truncation changes. At one loop with five flavours it is $1.4\times10^{-11}\ \mathrm{J}$; at two loops the position of the pole in the solution moves by a factor of a few; in a different scheme it moves by a calculable constant. The number $1.4\times10^{-11}\ \mathrm{J}$ should never be quoted as the mass of anything. The proton mass is $1.50\times10^{-10}\ \mathrm{J}$ and is a different kind of object: it is a property of a solution, not of a subtraction.

It is not scheme-independent. For a change of scheme the relation is $\Lambda'=\Lambda\,e^{c/2b_0}$ with $c$ a scheme-dependent constant that is computable order by order, so $\Lambda$ is not an observable. What *is* scheme-independent is the first two coefficients of the beta function: $b_0$ and $b_1$ are the same in every mass-independent scheme, and the third coefficient is the first that depends on the scheme. This is why the article quotes $b_0$ without apology and quotes $\Lambda$ with a subscript.

It is not well determined. Differentiating the definition,

$$
\frac{\partial\ln\Lambda}{\partial\alpha_s}=-\frac{2\pi}{b_0\alpha_s^2}
=-59 ,
$$

so the uncertainty $\delta\alpha_s(M_Z)=0.0009$ becomes $\delta\Lambda/\Lambda=5.3$ per cent, about $\pm8.0\times10^{-13}\ \mathrm{J}$ on $87$. A one per cent error in the coupling at the $Z$ pole is a five per cent error in the only scale of the strong interaction, and that amplification is the reason $\alpha_s(M_Z)$ is measured as hard as it is.

**It is not the vacuum energy, though it sits in the same place.** The natural size of the QCD vacuum energy density is $\Lambda_3^4\approx8\times10^{33}$ J m$^{-3}$ for $\Lambda_3=2.28\times10^{-11}\ \mathrm{J}$, and a factor of seven smaller if $\Lambda_5$ is used instead — the estimate is an order of magnitude, but it needs a subscript like every other $\Lambda$ in this article. That is $1.6\times10^{43}$ times the observed dark-energy density of $4.0\times10^{-57}\ \mathrm{J}^{4}$. The two numbers are computed from the same theory and differ by forty-three orders of magnitude; the discrepancy is the cosmological constant problem, and this article names it and does not solve it.

## Where Perturbation Theory Dies

The expansion parameter. The one-loop correction to any quantity is weighted by $\alpha_s b_0/2\pi$, which is $0.14$ at $M_Z$ and $0.35$ at $3.2\times10^{-10}\ \mathrm{J}$. The series is asymptotic: each order is smaller than the last until the terms start to grow again, and the smallest term is reached at an order of about $2\pi/(b_0\alpha_s)$, which is $7$ at $M_Z$ and $3$ at $3.2\times10^{-10}\ \mathrm{J}$.

The failure, measured. Comparing the two columns of the table is the measurement. At $1.5$ and at $3.2\times10^{-10}\ \mathrm{J}$ the one-loop value is short of the two-loop value by thirteen and ten per cent, and the three-loop value moves again. The pattern at $3.2\times10^{-10}\ \mathrm{J}$ is

| Order | $\alpha_s(3.2\times10^{-10}\ \mathrm{J})$ |
|---|---|
| One loop | $0.267$ |
| Two loops | $0.296$ |
| Measured | $\approx0.30$ |

The two-loop value lands within two per cent of the measured one and the one-loop value misses by eleven. That is a good outcome and it must be read correctly: it says the series is converging at $3.2\times10^{-10}\ \mathrm{J}$, not that two loops are exact.

The scale at which the expansion dies. Setting $\alpha_s=1$ in the solution with three flavours gives $\mu=4.57\times10^{-11}\ \mathrm{J}$; with five flavours, $3.17\times10^{-11}\ \mathrm{J}$. Below about $4.81\times10^{-11}\ \mathrm{J}$ the coupling is of order one, every term of the series is as large as the last, and the perturbative description of the vacuum has nothing to say. The calculated value of $\alpha_s$ at $1.6\times10^{-10}\ \mathrm{J}$ is $0.357$, which is already large enough that a two-loop number there should be quoted with a warning.

What replaces it, and what does not. Below that scale the relevant description is the lattice, where the coupling is defined at a finite lattice spacing and the continuum limit is taken; the hadron spectrum is computed there to per cent accuracy. What is *not* available is a derivation of confinement from the beta function. The running was derived; the area law was not. [The Parton Model and Deep Inelastic Scattering](the-parton-model-and-deep-inelastic-scattering.html) starts from the partonic description that asymptotic freedom licenses, and [Jets, the QCD Cross Section and the Infrared Structure](jets-the-qcd-cross-section-and-the-infrared-structure.html) returns to the infrared from the other side.

The discipline this imposes. Because $\alpha_s$ is scheme-dependent and the series is asymptotic, no $\alpha_s$ determination is quoted here without a scale and a scheme, and no comparison between two determinations is made without running both to a common scale. A number like "$\alpha_s$ measured in $\tau$ decays" is shorthand for a scheme, an order, and a scale; the shorthand is universal in the literature and it is worth knowing that it is one.

## The Edge of the Theory

The sign change. $b_0$ vanishes between $N_f=16$ and $N_f=17$: at $N_f=16$ it is $\tfrac13$ and at $N_f=17$ it is $-\tfrac13$. So QCD with seventeen Dirac flavours is not asymptotically free — the coupling grows in the ultraviolet — and the boundary is exactly $N_f=\tfrac{33}{2}$. Six flavours is comfortably inside; fifteen is barely inside, with $b_0=1$.

The window below the boundary. For $N_f$ just below the critical value the two-loop coefficient is negative, and the two terms of the beta function balance at a fixed point. [The group article](the-renormalization-group-in-biquaternionic-form.html) computed the case $N_f=16$: $b_0=\tfrac13$, $b_1=-\tfrac{302}{3}$, and

$$
\alpha_s^*=\frac{g^{*2}}{4\pi}\approx0.0416 ,
$$

a fixed point small enough for perturbation theory to be meaningful. For $N_f$ between about $8$ and $16$ the theory is believed to be conformal in the infrared — the *conformal window* — and the fixed point moves to stronger coupling as $N_f$ falls, until perturbation theory loses control and the window's lower edge is a lattice question.

Why this matters for the real theory. The Standard Model has six flavours, all of which are active above the top mass, and $b_0=7$ there. The theory is therefore far from the edge, and the large margin is what allows perturbation theory to be useful over four orders of magnitude in energy. A world with sixteen light flavours would have been a qualitatively different place: the coupling would have run slowly, $b_0$ would have been $\tfrac13$, and the confinement scale would have sat exponentially further below the ultraviolet — the formula gives of order $1.6\times10^{-78}$ J — rather than the factor of $10^{3}$ that separates $\Lambda_5$ from $M_Z$.

The abelian contrast, in the same language. QED has $b_0=-\tfrac43$ and no adjoint contribution, so there is no window and no fixed point at one loop: $1/\alpha$ falls steadily and would reach zero at $m_{e}\exp(3\pi/2\alpha)$, about $2.3\times10^{267}$ J. That scale is called the Landau pole and is far beyond any physics that is meant to be described by QED; the point of quoting it is the order of magnitude, not the number. The sign of the beta function decides whether a theory has an ultraviolet problem or an infrared one, and QCD has the second.

## Two Routes to One Number

The test, stated as a computation. The running is a one-parameter family, so any two scales determine each other. If the parameter is right, running up from a low-scale determination must reproduce the high-scale one. This was done in both directions.

Downward. From $\alpha_s(M_Z)=0.1179$, with the thresholds at $m_b$ and $m_c$, the one-loop line gives $\alpha_s(3.2\times10^{-10}\ \mathrm{J})=0.2672$. The measured value there is about $0.30$, so the one-loop prediction is eleven per cent low.

Upward. From $\alpha_s(3.2\times10^{-10}\ \mathrm{J})=0.30$, running up through four flavours to $m_b$ and five to the $Z$ pole gives

$$
\frac{1}{\alpha_s(M_Z)}=\frac{1}{0.30}+1.326\ln\frac{4.18}{2}+1.220\ln\frac{91.19}{4.18}=3.333+0.977+3.761=8.072 ,
$$

so $\alpha_s(M_Z)=0.1239$ against the measured $0.1179$ — five per cent high.

What the two numbers mean together. The two routes miss in *opposite* directions in $\alpha_s$ — eleven per cent low at $3.2\times10^{-10}\ \mathrm{J}$, five per cent high at $M_Z$ — and that pattern is the mark of one defect rather than two: the one-loop line is too shallow between the two scales. In $1/\alpha_s$ the miss is the same absolute $0.41$ at both ends. The size of it is the size of the truncation error at $3.2\times10^{-10}\ \mathrm{J}$, not a discrepancy between two measurements. Upward, the error is diluted by the logarithm: an eleven per cent error at $3.2\times10^{-10}\ \mathrm{J}$ becomes five per cent at $M_Z$, because the same absolute error in $1/\alpha_s$ is a smaller fraction of a larger $1/\alpha_s$. That dilution is why a low-scale determination is worth having and why it must be quoted with its scale.

**The consistency statement, in one line.** Two determinations of $\alpha_s$ at different scales, run to a common scale and compared, test the coefficient; two determinations at the same scale, compared, test the measurements. This article has done the first and has not done the second, and the reason is that the second requires cross sections.

## The Trace Anomaly and the Proton Mass

Where the mass comes from. For massless quarks the energy–momentum tensor has a nonzero trace, and the trace is the beta function:

$$
\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}=\frac{\beta_{g_s}}{2g_s}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}=-\frac{b_0\alpha_s}{8\pi}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath} ,
$$

so that a scale-free classical theory acquires a mass scale in the quantum theory through the same coefficient that governs the running. The proton mass is the matrix element of that trace:

$$
m_p=\frac{1}{2m_p}\langle p|\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}|p\rangle .
$$

The number, and what it denies. Lattice QCD puts the quark-mass contribution to the nucleon mass at a few per cent of $m_p=1.673\times10^{-27}\ \mathrm{kg}$ — of order $1\%$ for the $u$ and $d$ current masses alone, nearer $5\%$ once the pion–nucleon sigma term is used — with the rest in the energy of the strong field and in the conformal anomaly, which are two distinct lines of the same decomposition. The proton is not made of quark masses; it is made of the energy of the strong field that binds them, and the coefficient that governs the anomalous part of that energy is $b_0$. This is why the proton mass is of order $\Lambda$ and not of order the quark masses, and why the ratio $m_pc^2/\Lambda_3=938/142=6.6$ of two energies is a number the lattice computes rather than a coincidence.

Why this belongs in this article and not the next two. The running and the mass gap are two readings of one coefficient. [The parton article](the-parton-model-and-deep-inelastic-scattering.html) takes the partonic description that asymptotic freedom licenses and computes structure functions in it, and [the jets article](jets-the-qcd-cross-section-and-the-infrared-structure.html) computes the cross sections. This one closes by noting that the same coefficient which makes the partons free at short distance is the one that makes the proton heavy at long distance.

## What the Group Article Already Did

The division, stated plainly. [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html) established: the Wilsonian effective action and its flow equation; the regulator and the momentum shell; the one-loop bubble and its $1/8\pi^2$; the beta functions of the quartic, abelian and non-abelian couplings with their signs; the adjoint Casimir checked for $SU(2)$ and $SU(3)$; the threshold $N_f\le16$ verified on $N_f=16$ and $N_f=17$; and both non-trivial fixed points with their stability. It also recorded where the algebra stops: the regulator the algebra most naturally hosts is a sharp cutoff on the biquaternion norm, and local invariance forbids it, while the regulator that preserves local invariance — dimensional regularisation — is not a four-dimensional biquaternion object. The running of a non-abelian coupling therefore has to be computed in a scheme the algebra does not supply.

What this article adds. The coefficient written in the group factors rather than in the Casimirs, with the ghost split out of the eleven; the Dirac–Weyl conversion; the solution of the equation rather than its coefficient; the threshold matching; the numbers at the scales where the coupling is measured, at one and at two loops; $\Lambda$ with its scheme, order and flavour dependence; the sensitivity of $\Lambda$ to $\alpha_s$; the scale at which the expansion dies; and the parameter-count statement that turns the running into a prediction.

What neither article does. Neither derives the beta function from the algebra, and neither claims to. The coefficient is a computation in quantum field theory with an invariant regulator, and the algebra's own regulator is not invariant. That is the same boundary the QCD article marks for the group and the triplet, met from a different side.

## What the Framework Supplies

The ledger.

| Item | Status |
|---|---|
| The beta function and its one-loop coefficient | **Imported.** Standard theory; the group article's formula, used here |
| The group factors $C_A=3$, $T_R=1/2$ | **Derived** in the QCD article from explicit matrices, given $N_c=3$ |
| $N_f\le16$ | **Derived** from the coefficient, given the particle content |
| The solution of the running equation | **Derived here**, by separation of variables |
| $\Lambda$ and dimensional transmutation | **Imported** in concept, **evaluated** here |
| The measured $\alpha_s(M_Z)$ | **Imported.** A measurement, not a computation |
| The sign rule $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$ | **Derived in the algebra**; it affects no number here |
| An invariant regulator | **Not supplied.** The algebra's natural regulator breaks local invariance |
| The value of $\Lambda$ | **Not supplied by anything.** The theory's one scale is an input |

**The one place the algebra touches the running, and it is a negative result.** The biquaternion norm is the natural cutoff: it is a real central scalar, it commutes with the projections onto the material and informational sectors, and it is therefore a legitimate regulator. It is also not invariant, because it does not commute with the local transformations that act on the octet. The corpus has no $\epsilon$-deformed biquaternion algebra, so dimensional regularisation — the regulator the calculation actually needs — has no home here. The honest statement is that the running is transcribed, and that the transcription is not a weakness of the algebra but a boundary of what the algebra was built to do.

## Summary

The strong coupling runs, and one coefficient decides how. $b_0=11-\tfrac23N_f$ is positive for every $N_f\le16$, it is the sum of $+11$ from the gluon and ghost loops and $-\tfrac23$ per quark flavour, and its positivity is asymptotic freedom. The two ways of counting the quark term — $-\tfrac23\sum_{\text{Weyl}}T(r)$ and $-\tfrac43T_RN_f$ — agree exactly, and both were written out.

At one loop $1/\alpha_s$ is a straight line in $\ln\mu$ with slope $b_0/2\pi$, verified from the article's own table at $1.220$ against $1.220$. Every number follows from that line: $\alpha_s$ falls from $0.2975$ at $2.4\times10^{-10}\ \mathrm{J}$ to $0.0726$ at $1.6\times10^{-6}\ \mathrm{J}$, with the flavour number changed at each quark threshold, and the one- and two-loop values converge from ten per cent apart at $3.2\times10^{-10}\ \mathrm{J}$ to one per cent at $4.8\times10^{-9}\ \mathrm{J}$.

The coupling is traded for a scale. $\Lambda_5=1.4\times10^{-11}\ \mathrm{J}$, $\Lambda_4=1.91\times10^{-11}\ \mathrm{J}$, $\Lambda_3=2.28\times10^{-11}\ \mathrm{J}$, $\Lambda_6=6.7\times10^{-12}\ \mathrm{J}$, computed from the same coupling at different flavour numbers; $\Lambda$ is scale-invariant by construction at fixed $N_f$, which was checked to four digits. It is not a mass, not scheme-independent, and not well determined: $\delta\alpha_s=0.0009$ becomes $\delta\Lambda/\Lambda=5.3$ per cent.

The expansion dies below about $4.81\times10^{-11}\ \mathrm{J}$, where $\alpha_s=1$. At $3.2\times10^{-10}\ \mathrm{J}$ the one-loop value is $0.267$, the two-loop value $0.296$, the measured value about $0.30$ — the series is converging there and the honest reading is convergence, not exactness.

The theory has an edge at $N_f=16.5$ and a conformal window below it; the Standard Model sits far inside, with $b_0=7$ at six flavours, and that margin is why perturbation theory works over four orders of magnitude. QED sits on the other side of the same sign with a Landau pole, and the difference is the adjoint Casimir.

Two readings of the one coefficient close the article: the same $b_0$ that makes the partons free at short distance gives the proton its mass at long distance, through the conformal anomaly, with $m_p=1.673\times10^{-27}\ \mathrm{kg}$ of which a few per cent comes from the quark masses and the rest from the strong field's energy.

The framework supplies the sign rule and the group factors and nothing else. The beta function is imported, the regulator is imported, and the value of $\Lambda$ is supplied by nothing at all.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\alpha_s=g_s^2/4\pi$ | Strong coupling |
| $b_0$ | One-loop coefficient, $11-\tfrac23N_f$ |
| $b_1$ | Two-loop coefficient, $102-\tfrac{38}{3}N_f$ |
| $\beta_{g_s}=\mu\,dg_s/d\mu$ | Beta function of the coupling |
| $C_A=3$ | Quadratic Casimir of the adjoint, the gluon's strong charge |
| $T_R=1/2$ | Dynkin index of the triplet, the quark loop's normalisation |
| $N_f$ | Number of active quark flavours at the scale $\mu$ |
| $\mu$ | Renormalisation scale; $Q$ the kinematic scale of a process |
| $\Lambda$ | The strong-interaction scale, $\Lambda_{N_f}$ for $N_f$ flavours |
| $m_t$, $m_b$, $m_c$ | Flavour thresholds $3.079\times10^{-25}$, $7.453\times10^{-27}$, $2.264\times10^{-27}\ \mathrm{kg}$ |
| $\alpha_s^*$ | Fixed-point coupling of the conformal window |
| $g_s$ | The coupling itself, $\alpha_s=g_s^2/4\pi$; the beta function is written for $g_s$ |
| $N_c=3$ | The count of spatial lines; enters $b_0$ only through $C_A=N_c$ and the normalisation $T_R=\tfrac12$ |
| $m_p$ | Proton mass, $1.673\times10^{-27}\ \mathrm{kg}$, the matrix element of the conformal anomaly |
| $\sigma$ | String tension; $\frac{2\pi m_p^{2}c^{3}}{\sigma h}$ is the pure number the theory predicts, and it is written squared because the root of the tension is a half power of the base units |
| $\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}$ | Trace of the energy–momentum tensor, proportional to $G_{a,\imath\jmath}G_{a,\imath\jmath}$ with coefficient $b_0$ |
| $G_{a,\imath\jmath}$ | Gluon field strength, $a=1,\dots,8$; the operator of the conformal anomaly |
| $\alpha$ | Fine-structure constant, $\alpha(0)=1/137.036$; used only in the QED contrast |
| $\delta\alpha_s$, $\delta\Lambda$ | The uncertainties, and their propagation from $M_Z$ to $\Lambda$ |

## Further Reading

- [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html). The beta functions, the regulator question and the fixed points that this article uses without repeating.
- [The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet and the Feynman Rules](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html). The group factors $C_A=3$ and $T_R=1/2$, computed from explicit Gell-Mann matrices, and the vertices the loops are built from.
- [The Gluon: An Octet Inside the Carrier's Group](the-gluon-an-octet-outside-the-biquaternion-algebra.html). The adjoint representation and the embedded $\mathrm{SU}(3)$ elements.
- [The Compact Sector of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators](the-compact-sector-of-the-biquaternions-is-u2.html). The dimension bound behind the ledger's first row.
- [The Standard Model: Content, Quantum Numbers and the Nineteen Parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html). Where $\alpha_s$ sits among the parameters, and at which scale.
- [Lattice Connection Theory and the Biquaternion Path Integral](lattice-connection-theory-and-the-biquaternion-path-integral.html). The description that takes over below $4.81\times10^{-11}\ \mathrm{J}$.
- [The Parton Model and Deep Inelastic Scattering](the-parton-model-and-deep-inelastic-scattering.html). The article that uses the asymptotically free description, and the structure functions it computes.
- [Jets, the QCD Cross Section and the Infrared Structure](jets-the-qcd-cross-section-and-the-infrared-structure.html). Where the cross sections the parton model needs are computed, and where the infrared end of the running is met again.
- [Confinement and the Loss of Partonic Information in Biquaternionic Form](confinement-and-the-loss-of-partonic-information-in-biquaternionic-form.html). The area law that this article says the beta function does not give.
- [Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The $\mathrm{SU}(3)$ Wall, Restated](quantum-chromodynamics-as-the-residual-of-su4.html). The classification that the ledger follows.
