# __What the One-Loop Coefficient Is For in Electrodynamics: The Input, the Running, and the Two Measurements (simplified)__

----> <a href="../articles_physics/what-the-one-loop-coefficient-is-for-in-electrodynamics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The one-loop coefficient has four uses: it fixes the charge at one scale, predicts it at every other scale, predicts the magnetic moment and the Lamb shift, and bounds new physics through the agreement of the three. It does not explain the value it fixes and does not supply the hadronic piece:

$$
\boxed{\;
\alpha_u^{-1}(0)=861.023,\qquad
\alpha_u^{-1}(m_Z)=803.946,\qquad
a_e=\alpha_u+\cdots=1.1597\times10^{-3},\qquad
\Delta E_{2S-2P}=1.430\times10^{-34}
\;}
$$

| the use | the number |
|---|---|
| the input, $\alpha_u^{-1}(0)$ | $861.022\,576$ |
| the prediction at the $Z$ scale, $\alpha_u^{-1}(m_Z)$ | $803.946(9)$ |
| the magnetic moment, $a_e$ | $1.159\,652\,180\,59(13)\times10^{-3}$ |
| the Lamb shift, $2S_{1/2}-2P_{1/2}$ | $1.430\times10^{-34}$ |

## The Load-Bearing Ideas

### 1. The input

$\alpha_u^{-1}=861.022\,576$ at zero momentum, the category's one input besides the masses, measured and not computed: the electron's anomalous moment and atomic recoil interferometry give the two most precise determinations. The condition is at $q^{2}=0$ because the charge is defined by the static Coulomb force, and every other value is the running's prediction; the choice of condition is a convention, while the relation between two scales is scheme-independent at one loop. The vertex's strength, the current's normalisation and the Coulomb force's strength are one number. A single number carries the electron's, proton's and muon's couplings because the charge matrix multiplies the one $e$ by each species' eigenvalue — the electron's $-1$, the up quark's $+\tfrac23$, the down quark's $-\tfrac13$ — so only the overall scale is measured, and the input is one number because the content is one abelian generator; a second would need a second input, and the projection deletes it.

### 2. The running across thresholds

The polarisation's logarithm differentiates to a constant, so

$$
\beta(2\pi\alpha_u)=\frac{2}{3\pi}\sum_f Q_f^{2}\,(2\pi\alpha_u)^{2},
\qquad
\frac{\mathrm d\alpha_u^{-1}}{\mathrm d\ln\mu}=-\frac{2}{3\pi}\sum_f Q_f^{2},
\qquad
\alpha_u^{-1}(\mu)=\alpha_u^{-1}(0)-\frac{2}{3\pi}\sum_{f:\,m_f<\mu}Q_f^{2}\ln\frac{\mu}{m_f}
$$

piecewise, the sum running over fermions lighter than the scale. Since the right-hand side is a sum of constants, $1/(2\pi\alpha_u)$ is a straight line in $\ln\mu$ between thresholds. Across the nine charged species the slope changes nine times:

| range | active species | $\sum Q_f^{2}$ | slope magnitude $\frac{2}{3\pi}\sum Q_f^{2}$ |
|---|---|---|---|
| $m_e<\mu<m_\mu$ | $e$ | $1$ | $0.212$ |
| $m_\mu<\mu<m_\tau$ | $e,\mu$ | $2$ | $0.424$ |
| $m_\tau<\mu<m_t$ | eight below the top | $\tfrac{38}{9}=4.22$ | $0.896$ |
| $\mu>m_t$ | all nine | $\tfrac{14}{3}=4.67$ | $0.990$ |

Each species adds its $Q_f^{2}$ and never subtracts, so the line steepens; the light quarks are lumped because their thresholds lie where perturbation theory fails, and the hadronic piece is an input. The value at the $Z$ is $\alpha_u^{-1}(m_Z)=803.946(9)$, a fall of about nine over fourteen orders of magnitude. The conventional split is the article's one worked number:

| source | $\Delta(2\pi\alpha_u)$ | contribution to $\alpha_u^{-1}$ |
|---|---|---|
| leptons | $0.03142$ | $4.31$ |
| hadrons | $0.02766$ | $3.79$ |
| top | $-0.00006$ | $-0.01$ |
| sum | $0.05902$ | $8.09$ |

The three fractions sum to $0.05902$ and convert to $8.09$, while the endpoints need $9.09$; the per-species logarithms give leptons $4.84$ and hadrons $4.25$, which sum to $9.09$ with no residual, and that is the bookkeeping the formula produces, so $861.023-9.09=803.934$. The running tests the number of charged species and their charges: the slope is a count, and a missed species shows as a wrong slope before it shows anywhere else.

### 3. The magnetic moment

$$
a_e=\alpha_u-0.328\,478\,965\left(2\alpha_u\right)^{2}
+1.181\,241\,456\left(2\alpha_u\right)^{3}-\cdots
=1.159\,652\,180\,59(13)\times10^{-3}.
$$

The one-loop term is $\alpha_u=1.1614\times10^{-3}$; the two-loop term is $-1.770\times10^{-6}$, about $0.15$ per cent of the first, moving the moment down to $1.1596\times10^{-3}$; the three-loop term is $+1.48\times10^{-8}$, three orders smaller again. The measured value sits at the sum; the twelve-digit agreement is the category's most precise test. It tests the finite part, the species count through the two-loop piece, and the absence of constituent structure in the electron down to $2.468\times10^{16}$ — but not the high-scale completion, because the loop momentum is of order $m_e$ and the $Z$ scale never enters. A deviation would mean a new charged particle or interaction coupling to the electron.

### 4. The Lamb shift

The coefficient also splits the levels the Dirac equation leaves degenerate. The Bethe estimate is

$$
\Delta E_{2S_{1/2}-2P_{1/2}}
\simeq\frac{(2\pi\alpha_u)^{5}m_e}{3\pi}\ln\frac{1}{\pi2\pi\alpha_u}
\approx1.378\times10^{-34},
$$

against a measured $1.430\times10^{-34}$; the three-per-cent difference is the non-logarithmic part the estimate omits. The logarithm comes from the Uehling potential's Fourier transform: the atomic wavefunction samples $r\sim1/(2\pi\alpha_u m_e)$, so the logarithm is $\ln(1/(2\pi\alpha_u))$ up to the $\pi$ inside the coupling's definition, the ratio of Compton wavelength to Bohr radius. The splitting is the running read at two scales, the electron's mass and the Bohr radius — the running's atomic signature, visible before the $Z$ scale was reachable. The stub printed $\frac{4(2\pi\alpha_u)^{5}m_e}{3\pi}\ln\frac{1}{2\pi\alpha_u}$, which is $7.216\times10^{-34}$, five times too large: the factor four is the stub's error and the $\pi$ inside the logarithm the convention's, together accounting for the factor five.

### 5. The shift is three terms

"The Lamb shift is the Uehling potential" is the most common misreading of the measurement. The measured $1.430\times10^{-34}$ is a sum of three one-loop terms of the same order: the **Uehling** term (the bubble), about $-3.65\times10^{-36}$, which **lowers** the $s$-state; the **vertex** correction, about $+1.374\times10^{-34}$, which raises it; and the **magnetic** term from $F_2$, whose sign depends on $j$. **The total's sign is the vertex's**, and the term with the clearest physical story is the smallest and negative.

The Uehling term is still worth isolating, for two reasons: it is **radius-free** (the proton's charge radius enters the measured shift and not this term, which is why the shift measures the radius), and its **coefficient is fixed** by the same $-\tfrac53$, so a new light charged particle moves it by a computable amount. Small, sign-definite and coefficient-fixed is a better instrument than large and parameter-dependent.

**The model's addition and the honest test.** A scalar of mass $m_0$ adds a Uehling term **one quarter** as large — the same $4:1$ trace ratio as the beta function. If $m_0$ is light the addition is measurable; if heavy it is not. The measurement therefore **bounds $m_0$ from below and does not confirm a value**, because the model's scalar mass is a free parameter. A test whose prediction depends on an unfixed parameter is a constraint, not a success.

**Three statements that are one.** The potential is steeper at short range; the charge is larger at short distance; $b>0$. These are one fact read in three variables, and the Fourier transform is the dictionary. **The Uehling potential is not a new force** — it is the same charge read at another distance. Its dispersion form says why: the real part at spacelike momentum and the imaginary part at timelike momentum are one analytic function, so the static force between two charges is the continuation of the rate at which the field makes pairs.

### 6. The four uses are one calculation

The input, the running, the moment and the bound on new physics are not four computations. The moment is the vertex's finite part, the running is the bubble's, and the input is the value at which the two are normalised; the coefficient ties them, and the ties are the Ward identity's. A new charged particle would enter the running above its mass and the moment at one loop, and the agreement of the three bounds its mass and coupling: a heavy particle decouples from the low-energy moment but not from the running above its mass, so a mismatch signals it. The honest ledger has two kinds of number — inputs ($2\pi\alpha_u$ and the masses) and predictions (the relations) — and one charge plus nine masses produce the whole electromagnetic sector.

## What the Article Does Not Claim

- It does not derive $2\pi\alpha_u$: the charge's value is the measurement's.
- It does not compute the hadronic vacuum polarisation, which enters the running and is an input from QCD.
- It does not predict the masses, which are the other inputs.
- It does not make the four uses four independent calculations: they are one coefficient read at different scales.

## Five-Sentence Summary

1. The input is $\alpha_u^{-1}(0)=861.022\,576$, one number because the content is one abelian generator, the species' charges being fixed ratios.
2. The running is $\alpha_u^{-1}(\mu)=\alpha_u^{-1}(0)-\frac{2}{3\pi}\sum_{f:m_f<\mu}Q_f^{2}\ln(\mu/m_f)$, piecewise across nine thresholds, giving $\alpha_u^{-1}(m_Z)=803.946(9)$.
3. The fraction rows sum to $0.05902$ ($8.09$); the per-species logarithms sum to $9.09$; both endpoints give $803.934$.
4. The magnetic moment is $\alpha_u$ plus two- and three-loop terms, agreeing to twelve digits at $1.159\,652\,180\,59\times10^{-3}$.
5. The Lamb shift is the Bethe $1.378\times10^{-34}$ against $1.430\times10^{-34}$, the stub's $7.216\times10^{-34}$ being five times too large.

## One-Sentence Version

The coefficient turns one measured charge into the scale dependence, the twelve-digit magnetic moment and the $1.430\times10^{-34}$ Lamb shift, and its agreement across the three bounds new charged physics — without ever deriving the charge itself.

## What This Simplification Omits

- The conventions preamble (metric with four $+1$, weight $\varepsilon=(1,-1,-1,-1)$, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$); the legacy rationalized symbol $ϙ$ in the displays below is $ϙ=2\sqrt{2}\,\pi e$, the angle $2\pi S$), the checks list, the summary, the notation table and the further reading.

Kept: the four numbers and their table; the input's zero-momentum condition, one-generator argument and the charge-matrix eigenvalues; the $\beta$ function, the integrated piecewise formula, the four-row staircase and the step table with the $0.05902$ fractions, the $4.84+4.25=9.09$ logarithms and the $803.934$ endpoint; the moment series with its one-, two- and three-loop sizes and what it tests; the Bethe estimate, the logarithm's origin and the stub's $7.216\times10^{-34}$ error; the four uses as one calculation and the input/prediction ledger.
