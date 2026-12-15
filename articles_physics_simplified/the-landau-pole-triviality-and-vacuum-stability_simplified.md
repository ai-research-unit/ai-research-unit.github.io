# __The Landau Pole, Triviality and Vacuum Stability (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-landau-pole-triviality-and-vacuum-stability.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Three questions about the Standard Model's validity at high energy — whether it is defined at arbitrarily high energy, whether a fundamental scalar can be both weakly coupled and UV-complete, and what is the fate of the vacuum — have one common source, the running of the hypercharge coupling $g_{\mathrm Y}$ and of the Higgs quartic $\varpi_{\mathrm{cpl}}$, and one common calculation, whose three answers are a scale, a bound and a lifetime: $M_{\text{pole}}=5.882\times10^{21}$, $m_H\le4.705\times10^{-18}$, and $\tau_{\text{vac}}=10^{649}\,t_{U}$ (with $t_U$ the age of the universe).

| Question | Quantity | Answer's form | This article's value |
|---|---|---|---|
| Is the theory defined at arbitrarily high energy? | $g_{\mathrm Y}(\mu)$ | A pole scale | $5.882\times10^{21}$ |
| Can a fundamental scalar be both weakly coupled and UV-complete? | $\varpi_{\mathrm{cpl}}(\mu)$ | An upper bound on $m_H$ | $4.705\times10^{-18}$ at the Planck scale |
| What is the fate of the vacuum? | $\varpi_{\mathrm{cpl}}(\mu)$ | A lifetime | Metastable, $10^{649}$ times the age |

Every equation below is standard; the framework's contribution is confined to one section and consists of two structural statements and one gap. Units: every mass, cutoff and running scale is a dimensionless ratio in the Original Planck Units, with no dimensionful number anywhere.

One methodological warning governs everything. The fate of $\varpi_{\mathrm{cpl}}$ is decided by a difference of terms of order one, so the answer is a precision statement needing two- and three-loop running and a careful pole-to-$\overline{\mathrm{MS}}$ conversion of the top mass. A one-loop estimate gets the sign right and the scale wrong, sometimes by many orders of magnitude.

## The Load-Bearing Ideas

### 1. Three questions, one system of equations

Each question is about a coupling's value far from the weak scale, and each is answered by the same flow equations, with $\mu$ the running scale, $g_i$ the gauge couplings, $y_t$ the top Yukawa coupling and $g_s$ the strong coupling:

$$
\frac{dg_i}{d\ln\mu}=\frac{b_i}{16\pi^{2}}g_i^{3},\qquad \frac{dy_t}{d\ln\mu}=\frac{y_t}{16\pi^{2}}\left(\frac92 y_t^{2}-8g_s^{2}-\frac94 g^{2}-\frac{17}{12}g_{\mathrm Y}^{2}\right),
$$
$$
\frac{d\varpi_{\mathrm{cpl}}}{d\ln\mu}=\frac{1}{16\pi^{2}}\left[24\varpi_{\mathrm{cpl}}^{2}-6y_t^{4}+\frac38\left(2g^{4}+\left(g^{2}+g_{\mathrm Y}^{2}\right)^{2}\right)+\varpi_{\mathrm{cpl}}\left(12y_t^{2}-9g^{2}-3g_{\mathrm Y}^{2}\right)\right].
$$

The one-loop coefficients decide the first question outright: $b_{\mathrm Y}=+\tfrac{41}{6}$ (positive — the coupling grows, so a Landau pole), $b=-\tfrac{19}{6}$ (negative — falls, asymptotically free), $b_s=-7$ (negative — falls fastest). A positive $b$ means a coupling that grows without bound reaches a pole in finite time; a negative one means a coupling free at short distances. The three questions are not three independent tests: the model passes the second trivially, and the third is a statement about the group rather than about the model.

### 2. The hypercharge Landau pole, and why it is structural

With $\alpha_{\mathrm Y}=g_{\mathrm Y}^{2}/4\pi$ and $b_1=41/6$,

$$
\frac{1}{\alpha_{\mathrm Y}(\mu)}=\frac{1}{\alpha_{\mathrm Y}(M_Z)}-\frac{b_1}{2\pi}\ln\frac{\mu}{M_Z},
$$

so the pole lies where the right side vanishes: $\ln(\Lambda/\mu)=2\pi/(b_1\alpha_{\mathrm Y}(\mu))=6\pi\cdot98.41/41=90.48$. With $\mu=2.980\times10^{-18}$ at the $Z$ pole, $\Lambda=5.882\times10^{21}$, that is $5.882\times10^{21}$ against a Planck scale of $1$ — a ratio of $5.882\times10^{21}$, or $5.882\times10^{21}$ Planck masses. The pole is not reached: gravity intervenes $22$ orders of magnitude first.

Along the way $g_{\mathrm Y}$ barely moves: $0.357$ at the $Z$ pole, $0.362$ at $3.268\times10^{-17}$, $0.367$ at $3.268\times10^{-16}$, $0.407$ at $3.268\times10^{-9}$ ($14\%$ above the input), $0.446$ at $3.268\times10^{-4}$ ($25\%$), and $0.476$ at $m_P$ ($33\%$, still perturbative). Growth by a third over thirty-eight e-folds is the mark of an abelian factor with charged matter, not a crisis.

What makes it worth printing is that the growth is *unbounded*, and structurally so. A non-abelian coupling has a negative $b$ because the connections carry charge and antiscreen; an abelian coupling has no self-interaction, so its $\beta$ function is matter contributions alone and is necessarily positive. Decomposed, $b_1=+\tfrac{41}{6}$ (matter only) while $b_2=-\tfrac{19}{6}=-\tfrac{22}{3}$ (connection and ghost) $+\tfrac43 N_g$ (fermions, $N_g=3$) $+\tfrac16$ (scalar). And the framework's minimal coupling produces a central abelian factor, whose curvature is $dA$ rather than $dA+A\wedge A$: no self-coupling, no antiscreening, hence $b_1>0$ by theorem about central factors. So the one coupling the framework supplies most naturally is the one that cannot be UV-complete alone — an honest observation with no remedy inside the algebra.

**The name covers three statements, and the number is the position of the first only.** The *one-loop zero*: $1/\alpha_{\mathrm Y}$ reaches zero at a finite scale, which is where $5.882\times10^{21}$ comes from, and its position moves when the next order is added, so only the sign of the approach is robust. The *triviality statement*: removing the cutoff at fixed renormalised coupling sends the coupling to zero, which is what survives the truncation and what the phrase means when it is used as an argument. The *Wilsonian statement*: with all operators allowed there need not be a divergence at all, since higher-dimension operators absorb the growth and the flow runs to the Gaussian fixed point — triviality for a different reason, and a ultraviolet completion still requires new states. The three agree that $\mathrm{U}(1)_Y$ alone cannot be complete and disagree about what fails; the article uses the first for the number and the second for the conclusion.

### 3. Triviality: a fundamental scalar cannot be both weak and complete

Keeping only the quartic's self-term,

$$
\frac{d\varpi_{\mathrm{cpl}}}{d\ln\mu}=\frac{24\varpi_{\mathrm{cpl}}^{2}}{16\pi^{2}}\quad\Longrightarrow\quad \frac{1}{\varpi_{\mathrm{cpl}}(\mu)}=\frac{1}{\varpi_{\mathrm{cpl}}(v)}-\frac{24}{16\pi^{2}}\ln\frac{\mu}{v},
$$

so the quartic diverges at $\Lambda_{\mathrm{pole}}=v\exp(16\pi^{2}/(24\varpi_{\mathrm{cpl}}(v)))=246.22\times e^{50.97}=1.111\times10^{5}$, which is $1.111\times10^{5}$ Planck masses away and also not reached. But the bound that follows is sharp, because it can be turned around: for a cutoff $\Lambda$, $\varpi_{\mathrm{cpl}}(\Lambda)>0$ requires $\varpi_{\mathrm{cpl}}(v)<16\pi^{2}/(24\ln(\Lambda/v))$, hence

$$
m_H<\sqrt{\frac{16\pi^{2}}{12\ln(\Lambda/v)}}\,v.
$$

The direction is counter-intuitive: a larger cutoff gives a tighter bound. At $\Lambda=3.268\times10^{-17}$ the ceiling is $2.464\times10^{-17}$ (with $\varpi_{\mathrm{cpl},\max}=4.69$ and measured/ceiling $=0.166$); at $3.268\times10^{-16}$, $1.516\times10^{-17}$ ($0.270$); at $3.268\times10^{-14}$, $1.013\times10^{-17}$ ($0.404$); at $3.268\times10^{-9}$, $6.568\times10^{-18}$ ($0.624$); at $m_P$, $4.705\times10^{-18}$ ($0.868$). The further the theory is claimed to reach, the lighter the scalar must be.

Hence the name: holding $\varpi_{\mathrm{cpl}}(v)$ fixed while $\Lambda\to\infty$ makes $1/\varpi_{\mathrm{cpl}}(\Lambda)\to-\infty$, so the theory is undefined; the only way to the infinite cutoff is a free field, a trivial theory. A $\xi_{\mathrm{pot}}^{4}$ theory in four dimensions is at best an effective theory with a finite cutoff — a rigorous lattice result, not a perturbative artefact. The measured $m_H=4.088\times10^{-18}$ is $86.8\%$ of the Planck-scale ceiling, a margin of a factor $1.15$ in mass; the article records the arithmetic and refuses to call it a hint. And it is not a bound in the real world: if the Higgs is composite, $\varpi_{\mathrm{cpl}}$ is not a fundamental coupling and the argument does not apply.

### 4. The quartic's fate: a difference of terms of order one

At the weak scale, with $y_t=\sqrt2 m_t/v=0.991$, $\varpi_{\mathrm{cpl}}=0.1291$, $g=0.652$ and $g_{\mathrm Y}=0.357$, the terms are $+0.400$ (scalar self-coupling), $-5.81$ (top quark), $+0.250$ (connections) and $+0.98$ (mixed), summing to $-4.18$, so $\beta_{\varpi_{\mathrm{cpl}}}=-0.0265$.

The structure is the central methodological point: one negative term of order five is cancelled by three positive terms summing to about $1.6$, and the sign of the quartic's fate depends on that difference. Three things make this a precision question. The residual is a large fraction of the largest term — $\lvert-4.18\rvert$ is $72\%$ of $\lvert-6y_t^{4}\rvert$, and the negative term exceeds the positive sum by a factor $3.56$ — so a $20\%$ correction to any term shifts the sum by $20$ to $35\%$, while the crossing scale depends exponentially on the sum. The running of $\beta$ matters as much as $\beta$: $y_t$ falls from $0.991$ at $M_Z$ to $0.42$ at $m_P$, so $-6y_t^{4}$ falls from $-5.81$ to $-0.19$, a factor of $30$, and a one-loop estimate holding $\beta$ fixed misses the crossing scale by many orders of magnitude. And the scheme matters: the pole and $\overline{\mathrm{MS}}$ top masses differ by $\Delta m_t=2.616\times10^{-19}$, a $5\%$ change in $y_t$ and $20\%$ in $y_t^{4}$.

The article therefore quotes the higher-order result and labels it: with $m_H=4.088\times10^{-18}$ and $m_t=5.644\times10^{-18}$, three loops give $\varpi_{\mathrm{cpl}}(\mu)=0$ at $\mu\approx3.268\times10^{-9}$ and $\varpi_{\mathrm{cpl}}(m_P)\approx-0.014$. Both numbers are imported; what the article computes is the structure.

### 5. What "unstable" means, and where we sit

Three statements are constantly confused: absolute stability ($\varpi_{\mathrm{cpl}}>0$ for all $\mu$, the vacuum the global minimum everywhere), metastability (the quartic goes negative but the tunnelling time exceeds the age) and instability (negative with a short tunnelling time). The Standard Model is in the second case.

For a negative quartic of magnitude $\lvert\varpi_{\mathrm{cpl}}\rvert$ the Euclidean bounce action is $S_E\approx8\pi^{2}/(3\lvert\varpi_{\mathrm{cpl}}\rvert)$; with $\lvert\varpi_{\mathrm{cpl}}\rvert=0.014$ at the Planck scale, $S_E=8\pi^{2}/(3\times0.014)=1880$. The vacuum survives the age of the universe if $S_E\gtrsim440$. In powers of ten, $e^{S_E}=10^{816}$ against $H_0^{-4}=5.57\times10^{241}$ (the age, fourth power): a margin of $10^{649}$. So "the electroweak vacuum is unstable" is literally false; "it is not the global minimum" is true; and the difference between the two sentences is $10^{649}$. Short-lived would need $\lvert\varpi_{\mathrm{cpl}}\rvert\approx0.06$, where $S_E=8\pi^{2}/(3\times0.06)=439$ — a factor $4.3$ in $\lvert\varpi_{\mathrm{cpl}}(m_P)\rvert$, a shift of $0.046$, about $2.291\times10^{-19}$ in the top mass. That is why the statement is a measurement, not a theorem.

The window for $m_H=4.088\times10^{-18}$: absolute stability for $m_t<5.598\times10^{-18}$; metastable with lifetime exceeding the age for $5.598\times10^{-18}<m_t<5.816\times10^{-18}$; effectively unstable above $5.816\times10^{-18}$. The measurement is $m_t=5.644\times10^{-18}\pm9.715\times10^{-21}$, so $m_t-m_{\mathrm{crit},t}=4.546\times10^{-20}$ $=4.6\sigma$: metastable at four and a half standard deviations, sitting $4.546\times10^{-20}$ into a window $2.181\times10^{-19}$ wide. In the Higgs mass the stability edge is $m_{\mathrm{crit},h}\approx4.232\times10^{-18}$, the measured value sits $1.441\times10^{-19}$ below it, and the triviality ceiling is $4.705\times10^{-18}$, so absolute stability to the Planck scale allows about $[4.232,4.705]\times10^{-18}$ — a window about $4.747\times10^{-19}$ wide out of a range spanning five orders of magnitude. The temptation to read this as design is recorded and refused: the window is a bound from an *assumption*, that the Standard Model holds to $m_P$, and new physics at $3.268\times10^{-9}$, where the quartic crosses zero, moves the whole window. The one legitimate inference is that the Standard Model is self-consistent as an effective theory only to $3.268\times10^{-9}$, so new physics between $3.268\times10^{-6}$ and $0.327$ is required.

The near miss. Running the three couplings to the Planck scale: spread $0.864$ at $M_Z$, $0.592$ at $3.268\times10^{-16}$, $0.223$ at $3.268\times10^{-9}$, $0.086$ at $3.268\times10^{-4}$ and $0.028$ at $m_P$, where the couplings are $0.476$, $0.504$ and $0.490$ — a spread that is $5.7\%$ of their mean $0.490$. They do not meet, but they come within $6\%$ at the scale where the calculation stops. The standard reading is a Grand Unified group completing the meeting near $3.268\times10^{-4}$; the framework can say nothing, since no compact algebra of dimension above four fits inside $\mathbb{B}$, so no GUT is available. This is the cleanest case in the corpus where an empirical hint points at precisely the structure the algebra forbids. The near miss does not prove that unification happens or where.

## What the Algebra Says

The Landau pole is structural — a central abelian factor has no self-coupling, hence no antiscreening, hence $b_1>0$ for any matter content with the observed quantum numbers — and the repair would require the abelian factor to become non-abelian, which is exactly what the ceiling forbids. Triviality is imported: the bound comes from the $\xi_{\mathrm{pot}}^{4}$ $\beta$ function, and the framework has no potential of its own from which a quartic's running could be derived. The tunnelling calculation cannot be done here: a bounce is a saddle point of a Euclidean functional integral, and the measure lies outside $\mathbb{B}$, so the metastability statement is imported whole. A second kind of stability statement needs no measure at all: a vacuum that is an unstable *equilibrium of a flow* is diagnosed by linearising a finite-dimensional system, and a Wilsonian coarse-graining at the Hubble scale reduces the constant-$H$ configurations to a two-dimensional plane system whose de Sitter point has eigenvalues $\frac{-1\pm\sqrt5}{2}$ — one positive, hence a saddle (arXiv:2608.23676). That is a route the framework could take once it carries an $H$ and a $U(\phi,H)$, and it is not a replacement: the mechanisms differ and their numbers are not comparable, one exponentially suppressed and the other counted in e-folds.

The gap stated plainly: these are questions about the *space of couplings*, the framework's objects live in the algebra, and the space of couplings lives outside it. So on this subject the framework is not a partial language with missing pieces; it is a language that does not address the question. Of the four standard escapes — new physics at $3.268\times10^{-9}$, a composite Higgs, a GUT at $3.268\times10^{-4}$, supersymmetry — two (compositeness and a GUT) are forbidden by the ceiling and two the framework cannot populate. That is a stronger statement than silence: the ceiling costs exactly the escape routes these three problems require.

## Five-Sentence Summary

1. The three questions are one calculation, because each asks for a coupling far from the weak scale and all are governed by the same flow equations with coefficients $b_{\mathrm Y}=+\tfrac{41}{6}$, $b=-\tfrac{19}{6}$ and $b_s=-7$.
2. The hypercharge pole is at $5.882\times10^{21}$, which is $5.882\times10^{21}$ Planck masses away and so not reached — but its existence is structural, since a central abelian factor has no self-coupling and hence $b_1>0$ necessarily.
3. Triviality gives the tighter bound the larger the cutoff, capping the Higgs at $4.705\times10^{-18}$ at the Planck scale, of which the measured $4.088\times10^{-18}$ is $86.8\%$.
4. The quartic's fate is a difference of terms of order one summing to $-4.18$ at the weak scale, giving $\varpi_{\mathrm{cpl}}(m_P)\approx-0.014$ and a bounce action $S_E\approx1880$ against a threshold of $440$ — metastability with a margin of $10^{649}$.
5. The framework supplies the structural origin of the pole, imports triviality and the tunnelling, and owns a gap: the space of couplings is outside the algebra, and its ceiling forbids the escapes these problems need — though a saddle of a flow, unlike a bounce, would need no measure.

## One-Sentence Version

One running-coupling calculation yields a hypercharge Landau pole at $5.882\times10^{21}$, a triviality ceiling of $4.705\times10^{-18}$ on a fundamental Higgs, and a vacuum metastable by $10^{649}$ times the age of the universe — and the framework can explain only why the first is structural, importing the other two.

## What This Simplification Omits

- The decomposed discussion of why abelian is different (the screening/antiscreening table and the ghost and connection loops), and the QCD comparison in full.
- The full triviality bound table, the $g_{\mathrm Y}$ running table, the top-mass window derivation, the landscape of what would change the answer, and the renormalisation-group input section.
- The Summary of Notation and the Further Reading.

Also kept: the three readings of the phrase "Landau pole" and which of them the number serves.

Numbers kept: $5.882\times10^{21}$, $1$; $2.980\times10^{-18}$, $90.48$, $98.41$; $g_{\mathrm Y}=0.357\to0.476$ with $14\%$, $25\%$, $33\%$; $1.111\times10^{5}$ Planck masses; ceilings $2.464\times10^{-17}$, $1.516\times10^{-17}$, $1.013\times10^{-17}$, $6.568\times10^{-18}$, $4.705\times10^{-18}$ and fractions $0.166$, $0.270$, $0.404$, $0.624$, $0.868$; $86.8\%$ and factor $1.15$; $-4.18$, $-0.0265$, $72\%$, $3.56$, $0.400$, $-5.81$, $0.250$, $0.98$; $0.991\to0.42$, $-5.81\to-0.19$, factor $30$; $\Delta m_t=2.616\times10^{-19}$ with $5\%$ and $20\%$; $3.268\times10^{-9}$ and $-0.014$; $S_E=1880$, $440$, $10^{816}$, $1.5\times10^{206}$, $10^{649}$, $4.3$, $0.046$, $2.291\times10^{-19}$; the window $3.054$, $3.173$, $2.309$, $2.567$, $4.088\times10^{-18}$, $4.546\times10^{-20}$ $=4.6\sigma$, $2.181\times10^{-19}$, $4.747\times10^{-19}$; and the near-miss spreads $0.864$, $0.592$, $0.223$, $0.086$, $0.028$ with $5.7\%$ of $0.490$.
