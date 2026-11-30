# __The Weyl Curvature Hypothesis and Twistor Space as the Arena (simplified)__

----> <a href="../articles_physics/the-weyl-curvature-hypothesis-and-twistor-space-as-the-arena.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Penrose's Weyl curvature hypothesis is a boundary condition on which solution of the Einstein equations the universe is — zero Weyl curvature at the initial singularity, rising monotonically since, with structure formation as the rise and the cosmological arrow as its direction — and the framework neither selects it nor derives it: its conformally flat route makes the hypothesis true by construction and therefore empty, while its frame route can only state it; twistor space, meanwhile, is not a reformulation of general relativity but a different theory.

**Symbols:** $C_{abcd}$ the Weyl tensor (the trace-free part of the Riemann tensor), $R_{abcd}$ Riemann, $R_{ab}$ Ricci, $R$ the curvature scalar, $g_{ab}$ the metric, $\varepsilon_a$ metric signs; $a(t)$ the scale factor, $H$ the Hubble rate, $\lambda$ a scalar conformal factor, $\eta_{\mu\nu}$ the Minkowski metric, $\tilde E_{\Phi,\mu}$ frame legs, $\langle\cdot,\cdot\rangle_{\natural}$ the algebra's bilinear form; $M$ a mass, $r$ the Schwarzschild radius coordinate, $h$ and $\ell$ the Kerr–Schild functions and null vector; $S=\mathbb C^{2}$ the Weyl spinor module, $\mathrm{sym}^{4}S$ its fourth symmetric power, $T\cong\mathbb C^{4}$ twistor space with $Z_\alpha=(\omega_A,\pi_{A'})$, $\mathbb{PT}$ projective twistor space, $x_{A\bar A}$ a point of complexified Minkowski space, $\det(x-y)$ the interval; $\vec\nabla_{+}$ the biquaternionic biwave operator, $\vec F=-E-iH$ a constant complex vector coefficient, $B$ the field; $\kappa$ the congruence parameter, $\mathcal Z(\kappa)$ a world line, $\zeta$ a spinor; $h$ helicity.

## The Load-Bearing Ideas

### 1. The hypothesis, stated

Cosmology faces two facts that look unrelated: the universe is homogeneous and isotropic on its largest scales to one part in $10^{5}$ in the microwave background, and it has a thermodynamic arrow; the hypothesis answers both with one condition. Its four claims: the Weyl tensor vanished, or was negligible, at the initial singularity; it has risen monotonically since; structure formation — the clumping of matter — *is* that rise; and the cosmological arrow of time is the direction of that rise. Weyl and not Riemann because the Riemann tensor splits as $R_{abcd}=C_{abcd}+\frac12(g_{ac}R_{bd}-g_{ad}R_{bc}+g_{bd}R_{ac}-g_{bc}R_{ad})-\frac16R(g_{ac}g_{bd}-g_{ad}g_{bc})$ and only the trace-free piece $C_{abcd}$ survives in vacuum: the trace part is fixed locally by the matter, the Weyl part is the field's own degrees of freedom. It is therefore not a field equation — the Einstein equations hold either way — but a statement about which solution the universe is, specifically the initial one, offered as a credible alternative to cosmic inflation. A third consequence costs most: generic solutions near a singularity are not isotropic, since the BKL analysis shows a generic spacelike singularity oscillating with the metric's components running chaotically. Its extension to conformal cyclic cosmology makes it a matching condition between aeons; it is stated once and used nowhere below.

### 2. The two computations it rests on

Both are exact and recomputed from the metric, not quoted. First, every Friedmann–Lemaître metric has zero Weyl curvature for every scale factor: with $g=\mathrm{diag}(-1,a(t)^{2},a(t)^{2},a(t)^{2})$ all 256 components of $C_{abcd}$ vanish identically, while the Ricci tensor does not — $R_{tt}=-3\ddot a/a$ — so the vanishing is not the trivial vanishing of flat space. Second, a single mass has non-zero Weyl curvature with an exact invariant: for Schwarzschild, $\sum_{abcd}\varepsilon_a\varepsilon_b\varepsilon_c\varepsilon_dC_{abcd}C_{abcd}=48M^{2}/r^{6}$ exactly, checked by raising all four indices numerically, where at $M=1$, $r=5$ the sum comes to $3.072\times10^{-3}$ and $48/5^{6}=3.072\times10^{-3}$; the tensor is Petrov type D. Together these are the hypothesis in numbers: smooth gives zero, a mass gives $48M^{2}/r^{6}$, so any departure from homogeneity raises the invariant. What they do not do is show that the early universe had zero Weyl: they show the hypothesis is statable and checkable for a given metric.

### 3. The framework's two routes, and opposite verdicts

| Route | Metric class | Weyl tensor | Status of the hypothesis |
| --- | --- | --- | --- |
| one, local scale factor | $g_{\mu\nu}=\lambda^{2}\eta_{\mu\nu}$ | $C_{abcd}=0$ identically | true by construction, hence empty |
| two, field of frames | $g_{\mu\nu}=\langle\tilde E_{\Phi,\mu},\tilde E_{\Phi,\nu}\rangle_{\natural}$ | $C\neq0$ in general | a boundary condition, not derived |
| two, Kerr–Schild sub-class | $\delta+2h\ell\ell$ | non-zero, null-aligned | statable, and not selected |

Route one is conformally flat, so in it the hypothesis is true by construction and therefore empty: it cannot distinguish an early universe from a late one. Route two's class is not conformally flat — its Weyl tensor is a functional of the frame field, non-zero in general — so route two is where the hypothesis can be stated, and where the framework stops: the hypothesis becomes a condition on that field's initial value, and nothing in the algebra fixes it. What the framework does supply is the carrier: the Weyl spinor is $\mathrm{sym}^{4}S$-valued, complex dimension five, whose real and imaginary parts give the ten real components.

### 4. Twistor space is a different theory, not a rewriting

Twistor space is $T\cong\mathbb C^{4}$ with coordinates $Z_\alpha=(\omega_A,\pi_{A'})$ — two Weyl spinors of opposite chirality, so $T=S\oplus\bar S$ — and projective twistor space is $\mathbb{PT}$. The correspondence in one display: a point of complexified Minkowski space is a $2\times2$ matrix $x_{A\bar A}$ and defines a line in $\mathbb{PT}$ by the incidence relation $\omega_A=ix_{A\bar A}\pi_{\bar A}$, with two points null-separated exactly when their lines meet, that is exactly when $\det(x-y)=0$ — the Minkowski interval as a determinant. Spacetime points become lines. It is not merely a rewriting because three of the programme's results have no counterpart in a metric-first formulation: the Penrose transform represents solutions of the massless field equations of helicity $h$ as cohomology classes; the nonlinear graviton builds half-flat spacetimes, whose Weyl tensor is self-dual or anti-self-dual, from a deformed twistor space; and the Ward correspondence translates bundles and connections into twistor data. The limitation is exactly this article's junction: half-flat is not general, and the framework's own second route is not confined to it.

### 5. Three senses of the word, and what is not claimed

The word *twistor* carries three different objects in the corpus's literature: the classical Penrose twistor, incidence data of a complex null line, a point of $T$; Alexeyeva's algebraic twistor, a solution of the homogeneous biquaternionic biwave equation $\vec\nabla_{+}B+\vec F\circ B=0$ with $\vec F=-E-iH$ and a constant complex vector coefficient, in four families (non-stationary, $H$-, stationary, static), each of unit norm with a generating scalar potential; and Kassandrov's congruence twistor, where the complex eikonal equation of the generalised Cauchy–Riemann conditions generates shear-free congruences of complex null rays, $(Z-\mathcal Z(\kappa))\zeta=0$ and $\tau=Z\zeta$, the incidence relation over complexified Minkowski space with the charge's world line as the caustic. The first and third senses are the same object used in two settings; only the second is a genuine homonym. The article does not derive the hypothesis, does not reproduce any twistor result — the Penrose transform, nonlinear graviton, Ward correspondence and twistor-string formulae are described, not derived — does not claim the framework is a version of twistor theory or the reverse, and does not adopt conformal cyclic cosmology.

### 6. The checks, and their status

The recorded checks: the Friedmann–Lemaître Weyl tensor vanishes on all 256 components for symbolic $a(t)$, while $R_{tt}=-3\ddot a/a\neq0$; route one's $g=\lambda^{2}\eta$ has $C_{abcd}\equiv0$; the Schwarzschild invariant is $48M^{2}/r^{6}$ and numerically $3.072\times10^{-3}$ at $M=1$, $r=5$, with the Ricci tensor zero; the Weyl spinor's carrier has complex dimension $5$ and the tensor ten real components; projective twistor space has complex dimension $3$; the conformal cover $\mathrm{SU}(2,2)\to C(1,3)$ is fourfold; the interval equals $\det(x-y)$ exactly; and the hypothesis's fine-tuning is Penrose's estimate $10^{-10^{123}}$. Every one of these is a property of a stated construction or an imported fact; none is a framework derivation of the hypothesis.

## What the Article Does Not Claim

It does not derive the Weyl curvature hypothesis: the framework states it, shows where it can be stated, and shows that one route empties it. It does not show the early universe had zero Weyl curvature. It does not reproduce any twistor result. It does not claim the framework is a version of twistor theory, or the reverse: the two share $S=\mathbb C^{2}$ and the covering $\mathrm{SL}(2,\mathbb C)\to SO^{+}(1,3)$, which is older than both. It does not adopt conformal cyclic cosmology. It does not claim route one is a cosmology: a conformally flat metric makes the hypothesis vacuous.

## Five-Sentence Summary

1. The Weyl curvature hypothesis says the initial singularity had zero Weyl curvature, that it has risen monotonically since through structure formation, and that this rise is the arrow of time.
2. It rests on two exact computations: all 256 Weyl components of any Friedmann–Lemaître metric vanish while $R_{tt}\neq0$, and Schwarzschild's invariant is $48M^{2}/r^{6}$, checked to $3.072\times10^{-3}$ at $M=1$, $r=5$.
3. The framework's conformally flat route makes the hypothesis true by construction and hence empty, while the frame route can state it as an unfixed boundary condition and supplies only the five-complex-dimensional Weyl spinor carrier.
4. Twistor space replaces spacetime points with lines by the incidence relation and is a different theory, not a rewriting, its nonlinear graviton covering only half-flat spacetimes.
5. The corpus's three senses of *twistor* reduce to one object in two settings plus one homonym, and nothing in the article derives the hypothesis or a twistor result.

## One-Sentence Version

The Weyl curvature hypothesis is a boundary condition the framework can only restate — empty on its conformally flat route, unfixed on its frame route — and twistor space is a different theory whose correspondence the framework does not reproduce.

## What This Simplification Omits

- The four-claim table's supporting detail; the BKL and conformal-cyclic discussion; the twistor-string descendants; notation and further reading.

Kept: the claim; the symbol list; the four claims of the hypothesis; the Weyl–Riemann split; both computations with $256$, $48M^{2}/r^{6}$ and $3.072\times10^{-3}$; the three-route table and its verdicts; the twistor incidence relation and the three no-counterpart results; the three senses; the full check list including $10^{-10^{123}}$; every non-claim.
