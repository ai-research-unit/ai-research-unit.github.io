# __The Landau Pole, Triviality and Vacuum Stability__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-landau-pole-triviality-and-vacuum-stability_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** Three questions about the Standard Model's validity at high energy have one common source: the running of $\varpi_{\mathrm{cpl}}$ and of $g_{\mathrm Y}$. Asked separately they look like three separate worries. Asked together they are one calculation, and the three answers have the same shape — a scale, a bound, and a lifetime.

**The answer.**

$$
\boxed{\;M_{\text{pole}}=5.882\times10^{21},\qquad
m_H\le4.705\times10^{-18},\qquad
\tau_{\text{vac}}=10^{649}\,t_{U}\;}
$$

**Units.** Every mass, cutoff, running scale and decay rate in this article is a dimensionless ratio in the Original Planck Units. A mass and an energy are the same kind of quantity here, so no conversion between them is needed and none is made; the letter carries whatever dimension the quantity has.

**The three questions.**

| Question | Quantity | Answer's form | This article's value |
|---|---|---|---|
| Does the theory remain defined at arbitrarily high energy? | $g_{\mathrm Y}(\mu)$ | A pole scale | $5.882\times10^{21}$ |
| Can a fundamental scalar be both weakly coupled and UV-complete? | $\varpi_{\mathrm{cpl}}(\mu)$ | An upper bound on $m_H$ | $4.705\times10^{-18}$ at the Planck scale |
| What is the fate of the vacuum we live in? | $\varpi_{\mathrm{cpl}}(\mu)$ | A lifetime | Metastable, $10^{649}$ times the age of the universe |

**The standing.** Every equation below is standard. The framework's contribution is confined to one section and consists of two structural statements and one gap, and the gap is the more informative of the three.

**The four results.**

- The hypercharge Landau pole is at $5.882\times10^{21}$, which is $5.9\times10^{21}$ Planck masses. So it is not a problem for the Standard Model alone: gravity intervenes $22$ orders of magnitude first. But it is a statement about the *kind* of group $\mathrm{U}(1)_Y$ is, and that statement is structural.
- Triviality bounds the Higgs mass from above at every cutoff, and at the Planck scale the bound is $m_H=4.705\times10^{-18}$. The measured $m_H=4.088\times10^{-18}$ is $86.8\%$ of it. That is a striking saturation and this article refuses to call it a hint.
- The vacuum is metastable, not unstable, and the distinction is $649$ orders of magnitude. The tunnelling exponent is $S_E\approx1880$ against a threshold of about $440$.
- We sit $\Delta m_t=4.546\times10^{-20}$ above the stability edge, which is $4.6$ standard deviations of the top mass. That is one of the sharpest statements of its kind in the model, and it is a statement about where we are, not about what the theory says.

One methodological warning, given early because it governs the whole article. The fate of $\varpi_{\mathrm{cpl}}$ is decided by a difference of terms of order one, so the answer is a *precision* statement: it needs two- and three-loop running and a careful conversion between the pole and $\overline{\mathrm{MS}}$ top mass. A one-loop estimate gets the *sign* right and the *scale* wrong, sometimes by many orders of magnitude. The corpus's rule — never print a number without its order and its scheme — is not a formality here; it is the difference between a correct and an incorrect answer.

**The order.** The three questions, then the hypercharge pole, then why abelian is different, then triviality, then the near miss of the three couplings, then the fate of $\varpi_{\mathrm{cpl}}$, then what "unstable" means, then the metastability window, then the renormalisation group input, then the two-sector question, then what the algebra says, then what would change the answer, then the ledger.

## Three Questions, One Calculation

Why they are one. Each is a question about the value of a coupling at a scale far from the weak scale, and each is answered by solving the same system of ordinary differential equations:

$$
\frac{dg_i}{d\ln\mu}=\frac{b_i}{16\pi^2}g_i^3 ,\qquad
\frac{dy_t}{d\ln\mu}=\frac{y_t}{16\pi^2}\left(\frac92y_t^2-8g_s^2-\frac94g^2-\frac{17}{12}g_{\mathrm Y}^2\right) ,
$$

$$
\frac{d\varpi_{\mathrm{cpl}}}{d\ln\mu}=\frac{1}{16\pi^2}\left[24\varpi_{\mathrm{cpl}}^2-6y_t^4+\frac38\left(2g^4+\left(g^2+g_{\mathrm Y}^2\right)^2\right)+\varpi_{\mathrm{cpl}}\left(12y_t^2-9g^2-3g_{\mathrm Y}^2\right)\right] .
$$

The one-loop coefficients, which decide the first question outright.

| Coupling | $b$ | Sign | Consequence |
|---|---|---|---|
| $g_{\mathrm Y}$ | $+\tfrac{41}{6}$ | Positive | Grows with energy: a Landau pole |
| $g$ | $-\tfrac{19}{6}$ | Negative | Falls: asymptotically free |
| $g_s$ | $-7$ | Negative | Falls fastest: strongly asymptotically free |

The signs are the whole content of the first two questions. A positive $b$ means the coupling grows, and a coupling that grows without bound reaches a pole in finite time. A negative $b$ means it shrinks, and a coupling that shrinks is free at short distances.

**What the three questions are not.** They are not three independent tests of the model. The model passes two of them trivially — a metastable vacuum with a lifetime $10^{649}$ times the age of the universe is not a problem — and the third is not a statement about the model at all but about the group. The article's value is in the arithmetic and in the distinctions, not in a verdict.

## The $\mathrm{U}(1)_Y$ Landau Pole

The computation, in three lines. With $\alpha_{\mathrm Y}=g_{\mathrm Y}^2/4\pi$ and $b_1=41/6$,

$$
\frac{1}{\alpha_{\mathrm Y}(\mu)}=\frac{1}{\alpha_{\mathrm Y}(M_Z)}-\frac{b_1}{2\pi}\ln\frac{\mu}{M_Z} ,
$$

so the pole is where the right-hand side vanishes:

$$
\ln\frac{\Lambda}{\mu}=\frac{2\pi}{b_1\,\alpha_{\mathrm Y}(\mu)}=\frac{6\pi\cdot98.41}{41}=90.48 .
$$

With $\mu=2.980\times10^{-18}$ at the $Z$ pole, $\Lambda=5.882\times10^{21}$.

Where that sits.

| Comparison | Value |
|---|---|
| $\Lambda_{\mathrm{Landau}}$ | $5.882\times10^{21}$ |
| Planck scale | $1$ |
| Ratio | $5.882\times10^{21}$ |
| In Planck masses | $5.882\times10^{21}\,m_P$ |

So the pole is not reached. Whatever replaces the Standard Model does so at or below the Planck scale, and the hypercharge coupling at that scale is still small.

The coupling along the way, which is the more useful table.

| $\mu$ | $g_{\mathrm Y}$ | Comment |
|---|---|---|
| $2.980\times10^{-18}$ ($Z$ pole) | $0.357$ | Input |
| $3.268\times10^{-17}$ | $0.362$ | Barely moves |
| $3.268\times10^{-16}$ | $0.367$ | — |
| $3.268\times10^{-9}$ | $0.407$ | $14\%$ above the input |
| $3.268\times10^{-4}$ | $0.446$ | $25\%$ |
| $m_P$ | $0.476$ | $33\%$, still perturbative |

**The physical statement.** $g_{\mathrm Y}$ grows by a third over thirty-eight e-folds. That is not a crisis; it is the mark of an abelian factor with matter that carries hypercharge. The growth is slow because $b_1$ is small and because logarithms are logarithms.

Why the pole is nevertheless worth printing. Because it is the only place in the model where a coupling's growth is *unbounded*, and because the reason is structural rather than accidental. A non-abelian coupling has a negative $b$ because the connections themselves carry charge and screen the other way; an abelian coupling has no such self-interaction, so its $\beta$ function is the sum of matter contributions alone and is necessarily positive for the matter the model contains. Section *Why Abelian Is Different* makes that exact.

What the framework says about it, stated here so it is not repeated. The framework's minimal coupling produces a *central* abelian factor — this is the ceiling's constructive half, recorded in [the symmetry group article](the-electroweak-symmetry-group-and-the-hypercharge-assignment.html) — and a central factor has no self-interaction by definition. So the positive $b_1$ is not a choice the framework could have made differently. That is a real structural statement and it is the strongest thing this article has to say on the subject.

**A word used three ways.** "The Landau pole" is three statements, and the number $5.882\times10^{21}$ is the position of the first only.

- **The one-loop zero.** In the one-loop solution $1/\alpha_{\mathrm Y}$ reaches zero at a finite scale, and that is where the number comes from. Its position moves when the next order is added, so the position is a property of the truncation and not of the theory; only the sign of the approach is robust.
- **The triviality statement.** If a cutoff is removed at fixed renormalised coupling, the coupling goes to zero, so the theory is trivial. This is the statement that survives the truncation, and it is what the phrase means when it is used as an argument rather than as a number.
- **The Wilsonian statement.** With all operators allowed there need not be a divergence at all: higher-dimension operators absorb the growth, and what happens instead is that the flow runs to the Gaussian fixed point. The theory is then trivial for a different reason, and a ultraviolet completion still requires new states.

The three agree that $\mathrm{U}(1)_Y$ alone cannot be complete, and they disagree about what fails. This article uses the first for the number and the second for the conclusion.

## Why Abelian Is Different

The diagrammatic reason. The $\beta$ function's sign is decided by the screening-versus-antiscreening competition:

| Contribution | Sign of $b$ | Present for |
|---|---|---|
| Matter loop (fermions, scalars) | Positive: screening | All couplings |
| Connection loop | Negative: antiscreening | Non-abelian only |
| Ghost loop | Negative: antiscreening | Non-abelian only |
| Scalar loop | Positive | All couplings with scalars |

The numbers, decomposed. For the Standard Model,

$$
b_1=+\frac{41}{6}\ \text{(matter only)},\qquad
b_2=-\frac{19}{6}=\underbrace{-\frac{22}{3}}_{\text{connection+ghost}}+\underbrace{\frac{4}{3}N_g}_{\text{fermions}}+\underbrace{\frac16}_{\text{scalar}} ,
$$

where $N_g=3$. The non-abelian case has a large negative connection term and a smaller positive matter term; the abelian case has no negative term at all.

**Why the framework's abelian factor cannot escape this.** A central element commutes with everything, so the field strength built from a central connection has no commutator term — the curvature is $dA$ and not $dA+A\wedge A$ — and there is no self-coupling. No self-coupling means no antiscreening loop. So the sign of $b_1$ is a theorem about central factors, not a numerical accident.

What this costs the framework's picture. It means that the one coupling the framework supplies most naturally — the central abelian one, whose parameter $q$ [Nineteen and Nineteen](nineteen-and-nineteen-the-parameter-count-before-and-after-the-rotation.html) counts as entry 14 — is precisely the one that cannot be UV-complete on its own. The framework's most native object is its least UV-safe one. That is an honest observation and it has no remedy inside the algebra.

The contrast with QCD, which is the corpus's reference case. [The asymptotic-freedom article](asymptotic-freedom-and-the-running-of-the-strong-coupling.html) records $b_3=-7$ and the resulting screening: $g_s$ falls from $1.221$ at $M_Z$ to $0.49$ at $m_P$, a factor of $2.5$. The two couplings move in opposite directions from the same starting magnitude, and the difference is entirely the representative self-interaction.

## Triviality: a Fundamental Scalar Cannot Be Both Weak and Complete

The statement. Take the quartic's own $\beta$ function, dominated by $24\varpi_{\mathrm{cpl}}^2$ when $\varpi_{\mathrm{cpl}}$ is the largest coupling:

$$
\frac{d\varpi_{\mathrm{cpl}}}{d\ln\mu}=\frac{24\varpi_{\mathrm{cpl}}^2}{16\pi^2}
\quad\Longrightarrow\quad
\frac{1}{\varpi_{\mathrm{cpl}}(\mu)}=\frac{1}{\varpi_{\mathrm{cpl}}(v)}-\frac{24}{16\pi^2}\ln\frac{\mu}{v} .
$$

The consequence. $\varpi_{\mathrm{cpl}}(\mu)$ diverges at

$$
\Lambda_{\mathrm{pole}}=v\exp\left(\frac{16\pi^2}{24\varpi_{\mathrm{cpl}}(v)}\right)=8.046\times10^{-18}\times e^{50.97}=1.111\times10^{5} .
$$

That pole is $2.8\times10^{5}$ Planck masses away, so it is not reached either. But the *bound* that follows from it is sharp, because it can be turned around: for a given cutoff $\Lambda$, $\varpi_{\mathrm{cpl}}$ must satisfy $1/\varpi_{\mathrm{cpl}}(\Lambda)>0$, that is

$$
\varpi_{\mathrm{cpl}}(v)<\frac{16\pi^2}{24\ln(\Lambda/v)}
\quad\Longrightarrow\quad
m_H<\sqrt{\frac{16\pi^2}{12\ln(\Lambda/v)}}\,v .
$$

The bound as a function of cutoff.

| Cutoff $\Lambda$ | $\varpi_{\mathrm{cpl},\max}$ | $m_H$ ceiling | $m_{H,\text{meas}}/m_{H,\max}$ |
|---|---|---|---|
| $3.268\times10^{-17}$ | $4.69$ | $2.464\times10^{-17}$ | $0.166$ |
| $3.268\times10^{-16}$ | $1.78$ | $1.516\times10^{-17}$ | $0.270$ |
| $3.268\times10^{-14}$ | $0.792$ | $1.013\times10^{-17}$ | $0.404$ |
| $3.268\times10^{-9}$ | $0.332$ | $6.568\times10^{-18}$ | $0.624$ |
| $m_P$ | $0.171$ | $4.705\times10^{-18}$ | $0.868$ |

The direction of the bound, which is the counter-intuitive part. A *larger* cutoff gives a *tighter* bound. At $3.268\times10^{-17}$ a Higgs of $2.464\times10^{-17}$ is allowed; at the Planck scale only $4.705\times10^{-18}$ is. So triviality says: the further the theory is claimed to reach, the lighter the scalar must be.

Why it is called triviality. If $\varpi_{\mathrm{cpl}}(v)$ is held fixed while $\Lambda\to\infty$, then $1/\varpi_{\mathrm{cpl}}(\Lambda)\to-\infty$, which means the theory is not defined. The only way to take the cutoff to infinity is $\varpi_{\mathrm{cpl}}(v)\to0$, that is a free field — a trivial theory. Hence: a $\xi_{\mathrm{pot}}^4$ theory in four dimensions is at best an *effective* theory with a finite cutoff. This is a rigorous lattice result, not a perturbative artefact.

The saturation, and the corpus's refusal. The measured $4.088\times10^{-18}$ is $86.8\%$ of the ceiling at the Planck scale. One can say that the Standard Model is "just barely" a valid effective theory to $m_P$. One can also say that any number is some percentage of some bound. The honest statement is the arithmetic: the margin is a factor $1.15$ in mass, and it is not evidence for or against anything. [The naturalness article](the-hierarchy-problem-and-naturalness.html) established the same discipline for tuning; it applies here.

**What the bound is not.** It is not a bound on the Higgs mass in the real world. If the Higgs is composite, $\varpi_{\mathrm{cpl}}$ is not a fundamental coupling and the argument does not apply. Triviality constrains a *fundamental* scalar, and whether the Higgs is fundamental is open.

## The Near Miss at the Planck Scale

The observation. Run the three connection couplings to the Planck scale with the one-loop coefficients above and they almost meet:

| $\mu$ | $g_{\mathrm Y}$ | $g$ | $g_s$ | Spread |
|---|---|---|---|---|
| $M_Z$ | $0.357$ | $0.652$ | $1.221$ | $0.864$ |
| $3.268\times10^{-16}$ | $0.367$ | $0.627$ | $0.959$ | $0.592$ |
| $3.268\times10^{-9}$ | $0.407$ | $0.560$ | $0.630$ | $0.223$ |
| $3.268\times10^{-4}$ | $0.446$ | $0.523$ | $0.532$ | $0.086$ |
| $m_P$ | $0.476$ | $0.504$ | $0.490$ | $0.028$ |

The numbers. At the Planck scale the three couplings are $0.476$, $0.504$ and $0.490$ — a spread of $0.028$, which is $5.7\%$ of their mean $0.490$. They do not meet, but they come within $6\%$ of doing so, at the scale where the calculation stops.

Why this is worth a section. Because it is the strongest single hint that the Standard Model is a fragment of something larger, and because it is *quantitatively* strong: three couplings that start two orders of magnitude apart and converge to within $6\%$ at $0.327$ is not a coincidence that happens by chance. The standard reading is that a Grand Unified group completes the meeting at a scale near $3.268\times10^{-4}$, and that the mismatch at the Planck scale is the footprint of the states that complete it.

**What the framework can say, which is nothing.** [The ceiling article](the-compact-subalgebra-of-the-biquaternions-is-u2.html) established that no compact algebra of dimension above four fits inside $\mathbb{B}$, so no Grand Unified group is available and the near miss has no completion here. This is the cleanest case in the corpus where an empirical hint points at precisely the structure the algebra forbids.

What the near miss does not prove. That unification happens, that it happens at $3.268\times10^{-4}$, or that a GUT exists. It says that the three couplings' trajectories converge, which is a fact about the spectrum the model happens to have. Supersymmetry changes the convergence point; a different matter content changes it too. The observation is robust; its interpretation is not.

## The Fate of $\varpi_{\mathrm{cpl}}$: a Difference of Terms of Order One

The $\beta$ function, term by term, at the weak scale. With $y_t=\sqrt2\,m_t/v=0.991$, $\varpi_{\mathrm{cpl}}=0.1291$, $g=0.652$ and $g_{\mathrm Y}=0.357$:

| Term | Origin | Value |
|---|---|---|
| $24\varpi_{\mathrm{cpl}}^2$ | Scalar self-coupling | $+0.400$ |
| $-6y_t^4$ | Top quark | $-5.81$ |
| $\tfrac38\left(2g^4+(g^2+g_{\mathrm Y}^2)^2\right)$ | Connections | $+0.250$ |
| $\varpi_{\mathrm{cpl}}\left(12y_t^2-9g^2-3g_{\mathrm Y}^2\right)$ | Mixed | $+0.98$ |
| **Sum** | | $-4.18$ |
| $\beta_{\varpi_{\mathrm{cpl}}}=\text{sum}/16\pi^2$ | | $-0.0265$ |

**The structure, which is the article's central methodological point.** One negative term of order five is cancelled by three positive terms summing to about $1.6$. The residual is a *difference of terms of order one*, and the sign of $\varpi_{\mathrm{cpl}}$'s fate depends on that difference.

Why that makes the answer a precision question.

- The residual is a large fraction of the largest term. $\lvert-4.18\rvert$ is $72\%$ of $\lvert-6y_t^4\rvert$, and the negative term exceeds the sum of the three positive ones by a factor $3.56$. So the sum is not a near-cancellation in the arithmetic sense — but it is a *difference*, and a $20\%$ correction to any one term changes it by $20$ to $35\%$, while the *scale* at which $\varpi_{\mathrm{cpl}}$ reaches zero depends exponentially on the sum.
- The running of $\beta$ matters as much as $\beta$. $y_t$ falls from $0.991$ at $M_Z$ to $0.42$ at $m_P$, so $-6y_t^4$ falls from $-5.81$ to $-0.19$ — a factor of $30$. $\beta_{\varpi_{\mathrm{cpl}}}$ is therefore not the weak-scale number throughout: it shrinks by an order of magnitude, and once $\varpi_{\mathrm{cpl}}$ is small the $+0.25$ connection term is comparable to what remains of the top term. A one-loop estimate that holds $\beta$ fixed at its weak-scale value gives the wrong crossing scale by many orders of magnitude.
- The scheme matters. $y_t$ is defined from the top mass, and the pole mass and the $\overline{\mathrm{MS}}$ mass differ by $\Delta m_t=2.616\times10^{-19}$, which is a $5\%$ change in $y_t$ and a $20\%$ change in $y_t^4$. The instability scale is exponentially sensitive to precisely that.

So the article quotes the higher-order result and labels it. The three-loop computation with $m_H=4.088\times10^{-18}$ and $m_t=5.644\times10^{-18}$ gives

$$
\varpi_{\mathrm{cpl}}(\mu)=0\ \text{at}\ \mu\approx3.268\times10^{-9},
\qquad
\varpi_{\mathrm{cpl}}(m_P)\approx-0.014 .
$$

Both numbers are imported. What this article computes is the structure above and the consequences below; what it does not do is re-derive the running to three loops.

Why the corpus prints the caveat rather than the number alone. Because [the closure article](meson-mixing-rare-decays-and-the-unitarity-triangle-as-a-closure-test.html) established the rule that a number without its order is not a number, and because this is the case where the rule has teeth: the qualitative conclusion — metastable or stable — has flipped more than once in the literature as loops and mass definitions were improved.

## What "Unstable" Means: the Tunnelling Calculation

Three distinct statements, which are constantly confused.

| Statement | Condition | Meaning |
|---|---|---|
| Absolute stability | $\varpi_{\mathrm{cpl}}(\mu)>0$ for all $\mu$ | The vacuum is the global minimum everywhere |
| Metastability | $\varpi_{\mathrm{cpl}}$ goes negative, but the tunnelling time exceeds the age | The vacuum is a local minimum, deep enough to be long-lived |
| Instability | $\varpi_{\mathrm{cpl}}$ goes negative and the tunnelling time is short | The vacuum does not survive |

The Standard Model is in the second case, and the difference between the second and the third is the whole of the next computation.

The bounce action. For a negative quartic of magnitude $\lvert\varpi_{\mathrm{cpl}}\rvert$, the Euclidean bounce action is

$$
S_E\approx\frac{8\pi^2}{3\lvert\varpi_{\mathrm{cpl}}\rvert} .
$$

With $\lvert\varpi_{\mathrm{cpl}}\rvert=0.014$ from the three-loop result at the Planck scale,

$$
S_E=\frac{8\pi^2}{3(0.014)}=1880 .
$$

The comparison with the age of the universe. The decay rate per unit volume is of order $R^{-4}e^{-S_E}$, and the requirement that the vacuum survive the age of the universe is $S_E\gtrsim440$. Writing both sides as powers of ten:

| Quantity | Value |
|---|---|
| $e^{S_E}$ | $10^{816}$ |
| $H_0^{-4}$ (the age, fourth power) | $5.57\times10^{241}$ |
| Margin | $10^{649}$ |

**The reading.** The tunnelling exponent exceeds the threshold by a factor of about $4$, and in a quantity that appears in an exponent that factor becomes $649$ orders of magnitude in the rate. So the vacuum is metastable with an enormous margin. "The electroweak vacuum is unstable" is, taken literally, false; "the electroweak vacuum is not the global minimum" is true; and the difference between the two sentences is $10^{649}$.

What would make it short-lived. A lighter Higgs or a heavier top pushes $\lvert\varpi_{\mathrm{cpl}}\rvert$ at the Planck scale up, so $S_E$ falls. At $\lvert\varpi_{\mathrm{cpl}}\rvert\approx0.06$, $S_E=8\pi^2/(3\times0.06)=439$ and the lifetime is the age of the universe. So the margin is a factor $4.3$ in $\lvert\varpi_{\mathrm{cpl}}(m_P)\rvert$ — a shift of $0.046$. Since the metastability ceiling sits at $m_t\approx5.816\times10^{-18}$ against an edge at $5.598\times10^{-18}$, that shift corresponds to about $2.291\times10^{-19}$ in the top mass, which is why the statement is a measurement and not a theorem.

## The Metastability Window, and Where We Sit

The window in the top mass. For $m_H=4.088\times10^{-18}$:

| Top mass | Status |
|---|---|
| $m_t<5.598\times10^{-18}$ | Absolute stability: $\varpi_{\mathrm{cpl}}>0$ to $m_P$ |
| $5.598\times10^{-18}<m_t<5.816\times10^{-18}$ | Metastable, lifetime exceeding the age |
| $m_t>5.816\times10^{-18}$ | Lifetime shorter than the age: effectively unstable |

And the measurement:

$$
m_t=5.644\times10^{-18}\pm9.715\times10^{-21},
\qquad
m_t-m_{\mathrm{crit},t}=4.546\times10^{-20}=4.6\sigma .
$$

So the vacuum is metastable at four and a half standard deviations. Not marginally, and not by a wide margin either: the measurement sits $4.546\times10^{-20}$ into a window that is $2.181\times10^{-19}$ wide.

The same statement in the Higgs mass, which is the more striking form. Solving for the Higgs mass at the stability edge, with $m_t=5.644\times10^{-18}$, gives $m_{\mathrm{crit},h}\approx4.232\times10^{-18}$. So

$$
m_{\mathrm{meas},h}=4.088\times10^{-18}=m_{\mathrm{crit},h}-1.441\times10^{-19} ,
$$

and the triviality ceiling is $4.705\times10^{-18}$. The allowed window for absolute stability to the Planck scale is therefore about $[4.232,\,4.705]\times10^{-18}$, and the measured value sits $1.441\times10^{-19}$ below it.

**The temptation, and the refusal.** The measured Higgs mass sits just below a stability bound and just below a triviality bound, in a window about $4.747\times10^{-19}$ wide out of a range spanning five orders of magnitude. It is tempting to read this as selection or design. The corpus records the numbers and declines the inference, for a reason [the naturalness article](the-hierarchy-problem-and-naturalness.html) already gave: the window is a bound from an *assumption* — that the Standard Model holds to $m_P$ — and if new physics enters at $3.268\times10^{-9}$, which is where $\varpi_{\mathrm{cpl}}$ crosses zero, the whole window moves.

The one legitimate inference. The crossing scale $3.268\times10^{-9}$ is below the Planck scale, so the Standard Model *as an effective theory* is self-consistent up to that scale and no further, and new physics between $10^{11}$ and $0.327$ is not merely allowed but required to prevent the vacuum from being the wrong one. That is a real constraint on model building, and it is the same constraint that makes the stability statement interesting.

## The Renormalisation Group Input

What [the renormalisation-group article](the-renormalization-group-in-biquaternionic-form.html) supplies, and what it does not. That article establishes three things this one uses:

- The flow equation is exact and the regulator is an input. The Wetterich equation holds for any admissible $R_{\imath}$, and $R_{\imath}$ is not determined by the theory. So the trajectory $\Gamma_{\imath}$ depends on the scheme, while the physics does not.
- The algebra supplies a canonical home for the regulator. The wave biquaternion's norm $\langle\tilde P_\Phi\rangle_\natural=N$ is a *central* element, so the shell variable $N$ has an algebraic home, which is the one constructive thing the framework contributes to the renormalisation group.
- The regulator cannot assign the sectors different scales. It is a sharp cutoff on the central norm, and it is diagonal in the two sectors but common to both.

**The consequence for this article, which is a defect rather than a feature.** The quantities computed here span an enormous range of scales in one sector and a different range in another:

| Quantity | Scale | Sector |
|---|---|---|
| The weak scale, $v$ | $8.046\times10^{-18}$ | Electroweak |
| $\Lambda_{\mathrm{QCD}}$ | $6.535\times10^{-21}$ | Strong |
| Instability of $\varpi_{\mathrm{cpl}}$ | $3.268\times10^{-9}$ | Electroweak |
| $\mathrm{U}(1)_Y$ Landau pole | $5.882\times10^{21}$ | Hypercharge |

The span is $42$ orders of magnitude, and a single central-norm cutoff serves all of it. That is not wrong — a common cutoff is exactly what a Wilsonian scheme does — but it means the framework's regulator cannot be the *physical* cutoff of any one sector, because the physical cutoffs are $42$ orders apart. [The RG article](the-renormalization-group-in-biquaternionic-form.html) already flagged this as an open question; this article gives it a number.

What is imported whole. The three $\beta$ functions, the coefficients, the two- and three-loop corrections, the pole-to-$\overline{\mathrm{MS}}$ mass conversion, the bounce action, and the lifetime criterion. Every one of those is standard field theory. The framework supplies the shell, the central norm that hosts it, and no coefficient.

## What the Algebra Says

Three statements, one of which is a structural result.

**First, and this is the real one: the Landau pole is structural.** The framework's minimal coupling produces a central abelian factor. A central connection has no self-coupling, therefore no antiscreening, therefore $b_1>0$ for any matter content with the observed quantum numbers. So the hypercharge pole is not a numerical accident that a different model might avoid; it is what a central factor *is*. The consequence is uncomfortable: the framework's most native object, the abelian connection with its free parameter $q$, is the one object that cannot be UV-complete alone. Nothing in the algebra repairs this, because the repair would require the abelian factor to become non-abelian, which is precisely what the ceiling forbids.

Second: triviality is imported. The bound comes from the $\xi_{\mathrm{pot}}^4$ $\beta$ function, and the framework has no potential of its own from which a quartic's running could be derived. [The electroweak-symmetry-breaking article](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html) records that the potential is standard input; so is its running.

Third: the tunnelling calculation cannot be done here. A bounce is a saddle point of a Euclidean functional integral, and [the path-integral article](the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form.html) established that the measure lies outside $\mathbb{B}$. So the metastability statement is imported whole, and the framework neither confirms nor contradicts it.

**A second stability mechanism, which does not need the measure.** The obstacle just named is real, but it is narrower than the list of things the framework cannot do might suggest, and the distinction changes what this article is waiting for. A bounce is one way a vacuum decays; it is not the only way. A vacuum can also be an *unstable equilibrium of a flow*, and that question is settled by linearising a finite-dimensional dynamical system — a Jacobian and its eigenvalues — with no functional integral anywhere in it. A Wilsonian coarse-graining of a scalar on a cosmological background produces exactly this: with the Hubble rate as the cutoff and the effective potential a function $U(\xi,H)$, the constant-$H$ configurations reduce to a two-dimensional autonomous system whose de Sitter equilibrium carries one positive eigenvalue, so that it is a saddle and not an attractor, with eigenvalues $\frac{-1\pm\sqrt 5}{2}$ (arXiv:2608.23676). The lifetime is then a count of e-folds, not the exponent of a bounce action.

What that does and does not supply. It gives no tunnelling rate, it does not touch the imported $S_E$, and it is not a statement about the electroweak vacuum at zero temperature. What it does is identify a class of vacuum-stability statement the framework could make on its own terms once it carries an $H$ and a $U$: a saddle of a flow needs a phase space, not a measure. The two mechanisms are not interchangeable and their numbers are not comparable — one is exponentially suppressed and the other is not — so this is an additional route, not a replacement for the imported result, and it must not be reported as though the framework had computed the lifetime above.

The gap, stated as the article's conclusion about the framework. These three questions are questions about the *space of couplings*. The framework's objects live in the algebra, and the space of couplings lives outside it. So on this subject the framework is not a partial language with a few missing pieces; it is a language that does not address the question. That is a sharper and more useful statement than "the framework does not solve it", and it is the same kind of statement [Nineteen and Nineteen](nineteen-and-nineteen-the-parameter-count-before-and-after-the-rotation.html) made about the nineteen.

One thing the algebra does say, and it is small. The instability scale is the scale at which the *effective* potential's quartic changes sign. In the framework's language the scalar potential is the one object with no derivational origin, so its coupling's running has no algebraic shadow either. The absence is consistent: nothing about $\varpi_{\mathrm{cpl}}$ is algebraic, from its value to its fate.

## What Would Change the Answer

Four possibilities, with their consequences.

| Change | Effect on the three questions |
|---|---|
| New physics at $3.268\times10^{-9}$ | Vacuum stability restored; instability scale becomes a threshold, not a fate |
| A composite Higgs | Triviality moot: $\varpi_{\mathrm{cpl}}$ is not fundamental; the bound disappears |
| A GUT at $3.268\times10^{-4}$ | The near miss is completed; $g_{\mathrm Y}$ runs into a non-abelian group, so no pole |
| Supersymmetry | All three change: two Higgs doublets, a different quartic, and the couplings meet exactly |

**Which of these the framework can express.** The last two, no: [the ceiling](the-compact-subalgebra-of-the-biquaternions-is-u2.html) forbids both a GUT group and a second confining sector, so neither a GUT nor compositeness is available. The first, yes in principle — new physics at $3.268\times10^{-9}$ is not a statement about the algebra — but the framework offers no candidate for it. The second, no, for the ceiling's reason.

The honest position. Of the four standard escapes, two are forbidden by the framework's own structure and two it cannot populate. That is a stronger statement than silence, and it is worth stating plainly: the framework's ceiling costs it exactly the escape routes that this article's three problems require.

## What the Framework Supplies

One structural result, three imports, one gap.

Supplied. The structural origin of the hypercharge Landau pole: a central abelian factor has no self-coupling, hence no antiscreening, hence $b_1>0$ necessarily. The algebraic home for the regulator, as a central biquaternion norm, which [the RG article](the-renormalization-group-in-biquaternionic-form.html) constructs. The observation that the framework's single cutoff is $42$ orders of magnitude too coarse to be any one sector's physical cutoff.

Imported. The three $\beta$ functions and their coefficients. The two- and three-loop running that locates the instability at $3.268\times10^{-9}$ and gives $\varpi_{\mathrm{cpl}}(m_P)=-0.014$. The pole-to-$\overline{\mathrm{MS}}$ top mass conversion. The bounce action and the lifetime criterion. The stability edge $m_{\mathrm{crit},t}=5.597\times10^{-18}$ and the metastability ceiling $5.816\times10^{-18}$.

The ledger.

| Item | Status |
|---|---|
| $b_1=41/6$, $b_2=-19/6$, $b_3=-7$ | **Imported** one-loop coefficients |
| $\Lambda_{\mathrm{Landau}}=5.882\times10^{21}$ | **Computed** here |
| $g_{\mathrm Y}(m_P)=0.476$ | **Computed** here |
| $\Lambda_{\mathrm{pole}}(\varpi_{\mathrm{cpl}})=1.111\times10^{5}$ | **Computed** here from $24\varpi_{\mathrm{cpl}}^2$ alone |
| The triviality ceiling table, $4.705\times10^{-18}$ at the Planck scale | **Computed** here; the criterion stated |
| $m_{\mathrm{meas},H}/m_{H,\max}=0.868$ | **Computed** here |
| The three couplings at $m_P$, spread $0.028$ | **Computed** here |
| $\beta_{\varpi_{\mathrm{cpl}}}$ decomposition, sum $-4.13$ | **Computed** here at one loop, convention stated |
| $\varpi_{\mathrm{cpl}}=0$ at $3.268\times10^{-9}$, $\varpi_{\mathrm{cpl}}(m_P)=-0.014$ | **Imported**, three loops; the one-loop value differs and is not printed |
| $S_E=1880$, margin $10^{649}$ | **Computed** here from the imported $\varpi_{\mathrm{cpl}}$ |
| $m_{\mathrm{crit},t}=5.598\times10^{-18}$, metastability to $5.816\times10^{-18}$ | **Imported** |
| $4.546\times10^{-20}$ in $m_t$, equal to $4.6\sigma$ | **Computed** here |
| $m_{\mathrm{crit},h}\approx4.232\times10^{-18}$, window $[4.232,\,4.705]\times10^{-18}$ | **Imported** edge, window computed here |
| The structural origin of $b_1>0$ | **Framework** result |
| A UV completion, a GUT, a composite Higgs | **Not available**, by the ceiling |

**What this article does not do.** It does not re-derive the three-loop running, does not compute a two-loop bounce, does not survey the vacuum-stability literature, and does not propose new physics at $3.268\times10^{-9}$. It collects three questions into one calculation, prints the arithmetic, and states what the algebra does and does not say about the space of couplings.

## Summary

Three questions about the Standard Model's high-energy behaviour share one calculation, and the answers have the same shape.

The hypercharge coupling grows, because an abelian factor has no self-coupling and therefore no antiscreening: $b_1=+41/6$, and the pole is at $5.882\times10^{21}$, which is $5.9\times10^{21}$ Planck masses. The pole is never reached, but it is structural — a central factor cannot be UV-complete alone — and it singles out as the framework's weakest coupling the very object the framework supplies most naturally.

The quartic's growth bounds the Higgs mass from above at every cutoff: $2.464\times10^{-17}$ at $3.268\times10^{-17}$, $1.013\times10^{-17}$ at $3.268\times10^{-14}$, $4.705\times10^{-18}$ at the Planck scale. A larger cutoff gives a tighter bound, and at infinity the theory is free. The measured $4.088\times10^{-18}$ is $86.8\%$ of the Planck-scale ceiling.

The three connection couplings almost meet: $0.476$, $0.504$, $0.490$ at $m_P$, a spread of $5.7\%$. They do not meet, and the framework cannot complete them, because the ceiling forbids any algebra above dimension four.

The quartic itself turns negative, because $\beta_{\varpi_{\mathrm{cpl}}}$ is a difference of terms of order one: $-6y_t^4=-5.76$ against $+0.400+0.250+0.98$. That structure makes the answer a precision question, and the three-loop answer is $\varpi_{\mathrm{cpl}}=0$ at $3.268\times10^{-9}$ and $\varpi_{\mathrm{cpl}}(m_P)=-0.014$. A one-loop estimate gets the sign right and the scale wrong by orders of magnitude, which is why the corpus prints the order with the number.

The vacuum is metastable, not unstable. The bounce action is $S_E=1880$ against a threshold of about $440$, so $e^{S_E}=10^{816}$ against $H_0^{-4}=10^{167}$: a margin of $10^{649}$.

We sit $\Delta m_t=4.546\times10^{-20}$ above the stability edge, that is $4.6\sigma$ in the top mass, and $1.441\times10^{-19}$ below the equivalent edge in the Higgs mass, in a window $[4.232,\,4.705]\times10^{-18}$ wide out of a range spanning five orders of magnitude. The corpus records that and declines the inference, because the window is conditional on the Standard Model holding to the Planck scale, and $\varpi_{\mathrm{cpl}}$ crosses zero eight orders below it.

The framework supplies one structural result — the sign of $b_1$ — one regulator, and one observation about its own cutoff being $42$ orders of magnitude too coarse to serve any single sector. It imports the $\beta$ functions, the running, the bounce and the lifetime criterion. On the space of couplings it has nothing to say, and that is a statement about what the algebra is, not about how well it has been used.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $b_i$ | One-loop coefficients: $41/6$, $-19/6$, $-7$ |
| $\alpha_{\mathrm Y}$ | $g_{\mathrm Y}^2/4\pi$ |
| $\Lambda_{\mathrm{Landau}}$ | Scale of the hypercharge pole |
| $\varpi_{\mathrm{cpl}}$ | Higgs quartic, $0.1291$ at $v$ |
| $\Lambda_{\mathrm{pole}}$ | Scale of the quartic's own pole |
| $y_t$ | Top Yukawa, $\sqrt2\,m_t/v=0.991$ |
| $S_E$ | Euclidean bounce action |
| $H_0$ | Hubble constant, $4.901\times10^{-62}$ |
| $m_{\mathrm{crit},t}$ | Top mass at the stability edge, $5.598\times10^{-18}$ |
| $m_{\mathrm{crit},h}$ | Higgs mass at the stability edge, $4.232\times10^{-18}$ |
| $m_P$ | Planck scale, $1$ |

## Further Reading

- [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html). The exact flow equation, the regulator the algebra supplies, and the open question this article turns into a number.
- [Asymptotic Freedom and the Running of the Strong Force](asymptotic-freedom-and-the-running-of-the-strong-coupling.html). $b_3=-7$ and the contrast with the abelian case.
- [The Hierarchy Problem and Naturalness](the-hierarchy-problem-and-naturalness.html). The other consequence of the scalar sector's couplings, and the same discipline about what a bound means.
- [Electroweak Symmetry Breaking: the Doublet, the Potential and the Vector-Boson Masses](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The potential whose quartic is the subject of half this article.
- [The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators](the-compact-subalgebra-of-the-biquaternions-is-u2.html). Why neither a GUT nor a composite Higgs can be built here.
- [The Path Integral in Biquaternionic Form](the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form.html). Why a bounce cannot be computed inside the algebra.
- [Cosmology in the Biquaternion Framework: The Carried Metric and the Missing Source](cosmology-in-the-biquaternion-framework-the-carried-metric-and-the-missing-source.html). The carried Hubble rate, the third reading of $\Lambda$, and the flow whose de Sitter saddle the second mechanism above linearises.
- [The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form](the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html). The object whose quartic changes sign, in the framework's language.
- [Anomalies and Anomaly Cancellation: Four Conditions Become None](anomalies-and-anomaly-cancellation.html). The conditions on the matter content that the $\beta$ coefficients inherit.
