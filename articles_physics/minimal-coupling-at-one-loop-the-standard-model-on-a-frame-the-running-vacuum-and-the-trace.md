# __Minimal Coupling at One Loop: The Standard Model on a Frame, the Running Vacuum and the Trace__

----> <a href="../articles_physics_simplified/minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** [The companion article](minimal-coupling-and-the-total-action-with-the-standard-model.html) puts the Standard Model on a frame at tree level and ends with a list of what the substitution does not fix: four curvature couplings and one ambiguity, and the sharpest of the four is $\xi R\,\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}}$, the one number on which the article's whole physical claim turns — that the stress–energy tensor of the Standard Model is not a well-defined object until $\xi$ is named. This article writes the next term of the effective action. What happens to that ledger when the frame is quantised, what does the one-loop determinant do to $\xi$, and what happens to the vacuum when the curvature is allowed to act on the only field that has a background?

**The answer, in one line.** The effective action is the action plus the determinant of its second variation, and on a frame the determinant is the flat one with the spectrum replaced by a spectrum that depends on the local curvature through one parameter:

$$
\boxed{\;\Gamma[\digamma_{\mathrm{met}},\Xi_{\mathrm{Hig}},A,\tilde\Xi]
=S+\frac{1}{2\pi}\,\Gamma_{1}+\cdots,
\qquad
\Gamma_{1}=\tfrac12\operatorname{STr}\ln\frac{S^{(2)}[\digamma_{\mathrm{met}},\Xi_{\mathrm{Hig}}]}{\mu^{2}}\;}
$$

**Four results, and the first is the reason the other three are short.**

The vacuum moves, and it moves in one direction. $\xi R H^{\dagger}H$ is a shift of the Higgs mass parameter, so the vacuum expectation value is a function of the local curvature, $v^{2}(R)=v^{2}-\xi R/\lambda$, and every mass in the broken phase is the flat-space mass times $v(R)/v$ — the Higgs, the $W$, the $Z$, the fermions, the Goldstones. The parent article's "one parameter gives three masses" therefore survives quantisation and curvature exactly, in the stronger form "one parameter gives every mass, at every curvature, and no ratio moves". Verified below, with the two effects that produce it separated: the mass shifts by $+\xi R$ at fixed field and the field shifts by $-3\xi R$ at fixed mass, and the sum is the $-2\xi R$ that $2\lambda v^{2}$ demands.

The shift has a critical value, and the critical value is a symmetry-restoration curvature, $R_{c}=\lambda v^{2}/\xi=-\mu^{2}/\xi$. Today's curvature is eighty-eight orders of magnitude too small to matter and inflation's is many orders too large for the linearised statement to hold, so the effect is exact, computable and invisible at both ends — which is the honest shape of a statement about a non-minimal coupling.

$\xi$ runs, and the running makes the parent's trace argument stronger rather than weaker. The one-loop flow is proportional to $\xi-\frac16$, so the value the classical trace selects is a fixed point of the quantum flow: the Standard Model does not supply $\xi$, but it does supply the statement that $1/6$ is where a theory stays.

And the ledger's four couplings are free in value and fixed in flow. The trace on a frame is four kinds of term; the geometric one is computed from the content by addition, $a=\frac{418}{45}$ and $c=\frac{49}{30}$; and the vacuum energy at one loop, with the quartic and quadratic divergences absorbed by $\Lambda$ and $1/G$, leaves a finite remainder dominated by the top quark at $6.8\times10^{53}$ times the measured density — which is the number behind the parent's electroweak row, computed rather than estimated.

## Conventions

The conventions are the companion article's and none is redefined. $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$; the material sector $\mathbb{B}_{\Phi}$ with $e_{0}=ie_{t}$, $e_{1}=\vec e_{x}$, $e_{2}=\vec e_{y}$, $e_{3}=\vec e_{z}$; the pairing $\langle\tilde Q_{1},\tilde Q_{2}\rangle_{\natural}=\mathrm{Sc}(\tilde Q_{1}\tilde Q_{2}^{\natural})$; $(\digamma_{\mathrm{met}})_{ab}=\mathrm{diag}(-1,1,1,1)$.

The frame is $\tilde E_{\Phi,\imath}$ with Gram matrix $g_{\imath\jmath}$, inverse $G_{\imath\jmath}$, dual $\tilde F_{\Phi,\imath}$, and volume density $\sqrt{|g|}$; every contraction is a sum with the weight $\sum_{\imath}$ and no index is raised. The source is $\Theta_{\imath\jmath}=G_{\imath\jmath}\mathcal L+2\partial\mathcal L/\partial g_{\imath\jmath}$; $\mathcal G_{\imath\jmath}$ is the Einstein tensor; $G$ bare is Newton's constant.

The content in the broken phase is the corpus's: twelve connections, sixteen Weyl fields — eight Dirac — and one scalar doublet with four real components. The potential is $V=\mu^{2}H^{\dagger}H+\lambda\left(H^{\dagger}H\right)^{2}$ with $\mu^{2}<0$, and $v^{2}=-\mu^{2}/\lambda$ at tree level. The curvature coefficient is $\xi$, one number, and it multiplies $R\,H^{\dagger}H$.

Two letters this article adds. $\mu$ is the determinant's subtraction point and not the Higgs mass parameter, which is written $\mu^{2}$ with its square attached wherever both appear. $\Delta m^{2}$ is the curvature's contribution to the Higgs mass parameter, $\xi R$.

## The Object: The Determinant at the Broken Vacuum

**What is expanded about.** The background is a constant frame, a constant Higgs at its minimum, no gauge field and no fermion: $(\digamma_{\mathrm{met}},v,0,0)$ with $R$ constant. So the determinant is a potential and not an action, in the sense [the effective-action article](the-effective-action-of-the-standard-model-1pi-the-smeft-tower-and-the-quantum-equation-of-motion.html) fixes for the flat case: the curvature is a parameter of the arena and the only varied object is the field.

**The spectrum the determinant runs over** is the broken phase's, and on a frame it is the flat spectrum with every mass evaluated at $v(R)$: the $W^{\pm}$ and $Z$ at $M_{W}=gv(R)/2$ and $M_{Z}=\sqrt{g^{2}+g'^{2}}\,v(R)/2$; the photon and the eight gluons massless; the Higgs at $m_{h}^{2}=2\lambda v^{2}(R)$; the three Goldstones at $\zeta M_{W}^{2}(R)$ and $\zeta M_{Z}^{2}(R)$ with $\zeta$ the gauge parameter; the ghosts at $\zeta$ times the same; and the fermions at $m_{f}=y_{f}v(R)/\sqrt2$. One parameter, $R$, and it enters every mass through one function.

**The five types, and the two that cancel.** On a frame the numerator's five terms are the transverse vectors, the longitudinal vectors, the scalars, the ghosts and the fermions, exactly as in flat space, and the $\zeta$-dependence cancels between the second and the fourth at every $R$ — because the cancellation is a property of the gauge fixing and not of the metric. So the frame changes the masses and not the structure, and the one-loop potential is the flat one with $v\to v(R)$ plus the local curvature terms of the Seeley–DeWitt coefficient.

**Why the structure survives, in one sentence.** The frame enters the quadratic operator through the measure, through $G_{\imath\jmath}$ in the derivative terms, and through the $\xi R$ mass term; the first two produce the $a_{2}$ local terms and the third produces the mass shift, and neither produces a new field. A curved frame does not add degrees of freedom to a gauge theory; it adds coefficients.

## The Curvature-Shifted Vacuum

**The algebra, once.** With $S\supset\int d^{4}x\sqrt{|g|}\left[-\xi R\,H^{\dagger}H-V\right]$ and $H^{\dagger}H=\frac12 h^{2}$ in the physical direction,

$$
V_{\mathrm{tot}}(h)=\frac{\mu^{2}}{2}h^{2}+\frac{\xi R}{2}h^{2}+\frac{\lambda}{4}h^{4},
\qquad
\frac{\partial V_{\mathrm{tot}}}{\partial h}=0
\;\Longrightarrow\;
v^{2}(R)=-\frac{\mu^{2}+\xi R}{\lambda}=v^{2}-\frac{\xi R}{\lambda}.
$$

**The two effects that make it, separated.** The mass at fixed field shifts by $\Delta m^{2}=+\xi R$; the field at which the mass is read shifts by $\delta v^{2}=-\xi R/\lambda$; and the physical mass is $m_{h}^{2}=\mu^{2}+\xi R+3\lambda v^{2}(R)$, so the second contributes $3\lambda\delta v^{2}=-3\xi R$ and the sum is $-2\xi R$. That is exactly $\delta\left(2\lambda v^{2}\right)$, which is what the relation $m_{h}^{2}=2\lambda v^{2}$ requires. The arithmetic is the article's one calculation and it is exact: the two effects do not compete, they add to the single rescaling.

**The consequence for the mass relations.** Every mass in the broken phase is proportional to $v$, so

$$
\frac{m_{h}^{2}}{M_{W}^{2}}=\frac{8\lambda}{g^{2}},
\qquad
\frac{m_{f}}{m_{f'}}=\frac{y_{f}}{y_{f'}},
\qquad
\frac{M_{W}}{M_{Z}}=\frac{g}{\sqrt{g^{2}+g'^{2}}},
$$

and none of the three ratios contains $R$. Curvature rescales the electroweak scale and moves no ratio, which is the exact statement of what the parent article's "one parameter gives three masses" becomes on a frame. A frame cannot make the Higgs heavy relative to the $W$; it can only make both heavier or both lighter together.

**The critical curvature.** $v^{2}(R)$ vanishes at

$$
R_{c}=\frac{\lambda v^{2}}{\xi}=-\frac{\mu^{2}}{\xi},
$$

at which point the electroweak symmetry is restored by the curvature alone. For $\xi>0$ the restoration needs $R>0$ — a de Sitter frame — and for $\xi<0$ an anti-de Sitter one; which sign does it is the sign of the same coefficient inflation wants large and positive.

**The two ends, with numbers.** Today's curvature is of order $H_{0}^{2}\sim\left(3.27\times10^{-62}\right)^{2}$, so $\xi R\lesssim1.07\times10^{-123}$ against $\lambda v^{2}\approx8.33\times10^{-36}$: a relative shift of $1.3\times10^{-88}$, which is not a small correction but a zero. At inflation, with $H\sim3.27\times10^{-6}$ and the $\xi\sim10^{4}$ the parent article records, $\xi R\sim\left(3.27\times10^{-4}\right)^{2}$ against the same denominator, so $\delta v^{2}/v^{2}\sim-10^{28}$: the linearised relation is not merely inaccurate there, it has no domain. The effect is therefore exact in the middle and unusable at both ends, and the article states both rather than quoting the middle as if it were the whole.

**What this does to the parent's vacuum-energy row.** The parent article notes that below VR the Higgs minimum has $\langle V\rangle<0$, so the broken vacuum carries a definite negative classical energy. On a frame that number is $\langle V\rangle=-\frac{\lambda}{4}v^{4}(R)$, and it is a function of the local curvature — so the "definite classical term" the parent counts against the zero-point sum is itself curvature-dependent, and its curvature-dependence is a contribution to the effective cosmological constant of the same kind as the tree-level $\xi$ ambiguity. The two are the same freedom seen twice: on a frame, a non-minimal coupling and a vacuum energy cannot be varied independently, because the first moves the second.

## The Spectrum on a Frame, and the One Loop That Sees It

**The one-loop potential.** With the spectrum at $v(R)$ and the $a_{2}$ terms local,

$$
V_{1}(h;R)=\frac{1}{64\pi^{2}}\sum_{i}n_{i}\,m_{i}^{4}(h,R)\left(\ln\frac{m_{i}^{2}(h,R)}{\mu^{2}}-c_{i}\right)
+\frac{1}{(4\pi)^{2}}\left(\text{local curvature terms}\right),
$$

with the sum over the five types and $n_{i}$ their degrees of freedom. The truncation is the same one the flat calculation makes and for the same reason: at $h$ far from $\mu$ the logarithm overtakes the tree term and the one-loop potential is not a potential.

**What the curvature does to the shape, and what it does not.** The mass argument shifts by $\xi R$ in every entry that depends on the Higgs, so at fixed $h$ the whole potential moves by a term proportional to $\xi R$ times the sum of $n_{i}m_{i}^{2}\left(\ln(m_{i}^{2}/\mu^{2})-1\right)$ — one number times one function, and not a new functional form. The shape of the potential in $h$, its minima and its barrier, are therefore the flat ones, translated; the curvature does not change what the potential is, only where it sits.

**Why this is the sharpest difference between the two phases.** Above $M_{\mathrm{VR}}$ the scalar is a matrix and the curvature shifts *two* masses by different amounts, $\xi_{1}R$ and $(\xi_{1}+4\xi_{2})R$, so the spectrum's shape does change with $R$ and the potential's second derivative in the field is curvature-dependent at fixed field. Below $M_{\mathrm{VR}}$ the scalar is a doublet, the shift is one term in one invariant $H^{\dagger}H$, and the whole effect is a translation of the vacuum. One coupling moves one parameter below VR and two masses above it, and that is the tree-level statement of [the companion primordial article](minimal-coupling-and-the-total-action-with-the-primordial-model.html) read at one loop.

**The Goldstones, and why they are not a problem here.** Their masses are $\zeta M_{W}^{2}(R)$ and $\zeta M_{Z}^{2}(R)$, so they scale with $v(R)$ like everything else, and the $\zeta$-cancellation is exact at every $R$ because it is exact at every $M_{W}^{2}$. A reader who expects a curved frame to spoil the gauge-fixing cancellation is expecting the connection to enter the ghost sector; it does not, because the ghost action is a scalar's and a scalar carries no spin connection.

## The Running of $\xi$

**The structure.** The one number the parent article says nothing supplies has a one-loop flow proportional to its own deviation from the conformal value:

$$
\beta_{\xi}\propto\left(\xi-\frac16\right)\left(\text{the quartic, Yukawa and gauge combination the channel carries}\right),
$$

and the constant is the trace normalisation's. The article quotes the structure and not the constant, for the reason [the trace-anomaly article](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html) gives about the anomaly's normalisation: the structure is scheme-independent and the constant's spelling is not.

**Why the factor had to be there.** The $\xi$-divergence of the Standard Model comes from the $\Box R$ and $R^{2}$ terms of $a_{2}$ for the Higgs fluctuation operator $-\Box+m_{h}^{2}(h)+\xi R$, and both are built from $\xi-\frac16$ — the $R^{2}$ one quadratically and the $\Box R$ one linearly, up to the scheme-dependent piece [the conformal-anomaly article](the-conformal-anomaly-in-biquaternionic-form.html) records. A conformally coupled scalar has no $\xi$-divergence because its stress tensor is traceless at that coupling, so the beta function must vanish at $\xi=\frac16$. That is the derivation, and it is one line.

**What it does to the parent's argument.** The parent article says the trace fixes $\xi=\frac16$ and that the Standard Model has no principle that fixes it. Both sentences survive, and the second is qualified: the theory does not fix the value, but it fixes the point, because $\xi=\frac16$ is where the flow stops. A theory that starts at $1/6$ stays at $1/6$ at every scale; a theory that starts elsewhere moves towards or away from it according to the sign of the bracket and the sign of the quartic, and either way it moves logarithmically. So the parent's "choose a value and say that you chose it" becomes "choose a value, and the theory will tell you what it becomes".

**How fast, and why the answer matters for inflation.** The flow is logarithmic, so a value of order $10^{4}$ at the inflationary scale is a value of the same order at laboratory scales: thirty decades of scale give a change of order $\frac{1}{16\pi^{2}}\int\!6\lambda\,d\ln\mu\sim10^{-1}$ in the logarithm, not in the exponent. That is why a large $\xi$ is a legitimate input at both ends and not a coincidence of one epoch, and it is the quantitative form of the parent article's remark that inflation requires $\xi\sim10^{4}$ and nothing in the content supplies it.

**What does not run, and is worth saying.** The $RF^{2}$ and $R\bar{\tilde\Xi}\tilde\Xi$ coefficients run with their own channels and are suppressed by $(E/M_{\mathrm{VR}})^{2}$ as the parent article's power counting says; the two curvature squares run with the $a$ and $c$ of the next section, which is the statement that their beta functions are the anomaly's coefficients. Nothing in the ledger is static, and the entries that matter are the ones whose flows are largest, which are $\Lambda$'s and $1/G$'s.

## The Trace on a Frame: $a$, $c$ and the Two Anomalies

**The identity, and the longer list it sums over.** $\Theta=\sum_{I}\beta_{I}\,\partial\mathcal L/\partial g_{I}$, with $I$ running over every coefficient of the action. Below VR that list is the nineteen parameters plus the four curvature coefficients, and on a frame the trace acquires the terms the parent article's ledger added. Four kinds:

| term | what it is | coefficient | size |
|---|---|---|---|
| $-\left(\partial H\right)^{2}\left(6\xi-1\right)-4V-\sum_{f}m_{f}\bar{\tilde\Xi}_{f}\tilde\Xi_{f}$ | the classical trace | $\xi$, the potential's, the Yukawas' | the parent article's display |
| $-\frac{b_{0}g_{s}^{2}}{32\pi^{2}}G^{2}$ | the QCD anomaly | $b_{0}=9$ at $3.27\times10^{-23}$ | $0.673$ of the gauge density |
| $\frac{1}{(4\pi)^{2}}\left(c\,W^{2}-a\,E_{4}\right)$ | the Weyl anomaly | $a=\frac{418}{45}$, $c=\frac{49}{30}$ | purely geometric |
| $\beta_{\xi}R\,H^{\dagger}H$ | the $\xi$ coupling's flow | the beta above | on a frame only |

**The two numbers of the third row.** The content is four real scalars, eight Dirac fields and twelve vectors, so the corpus's formula gives

$$
a=\frac{4+88+744}{90}=\frac{418}{45}\approx9.29,
\qquad
c=\frac{4+48+144}{120}=\frac{49}{30}\approx1.63,
$$

with the additions being $4$ for the doublet's real components, $8\times11=88$ and $8\times6=48$ for the eight Dirac fields, and $12\times62=744$ and $12\times12=144$ for the twelve vectors. The count is the parent article's content count — twelve connections, sixteen Weyl fields read as eight Dirac — and a different fermion count moves both numbers, since both are sums.

**The comparison the two articles make possible.**

| | Standard Model below VR | primordial above VR |
| --- | --- | --- |
| $a$ | $\frac{418}{45}\approx9.29$ | $11$ |
| $c$ | $\frac{49}{30}\approx1.63$ | $\frac{11}{6}\approx1.83$ |
| gauge anomaly | $0.673$ at $3.27\times10^{-23}$; $0.144$ at $M_{Z}$ | $0.1048$ at $M_{X}$ |
| $\beta_{\xi}$'s factor | one $\xi$, one factor $\left(\xi-\frac16\right)$ | three $\xi$'s, the same factor per channel |
| what the trace sees at the vacuum | $-4V$ plus the anomalies | $cW^{2}-aE_{4}$ alone |

The last row is the phase distinction read at one loop, and it sharpens the parent articles' statement. Above VR the vacuum has $\Xi=0$ and $F=0$, so the classical trace, the gauge anomaly and the $\beta_{\xi}$ terms all vanish and the vacuum's trace is purely geometric. Below VR the vacuum has $H^{\dagger}H=v^{2}/2\neq0$ and $V<0$, so the classical trace does not vanish and the geometric term is a correction to it rather than the whole of it.

**The trace as the sum of the two anomalies, and the reason they are both here.** The $b_{0}$ term is the anomaly of the *internal* symmetry's running and the $c$, $a$ terms are the anomaly of the *arena's* conformal symmetry; the parent article's stress–energy discussion uses the first for the proton's mass and the second for the vacuum's trace, and on a frame the two are terms of one sum. A reader who wants one number for "the trace anomaly of the Standard Model" is asking for a sum over $I$, and the sum has no single term.

## The Vacuum Energy, and the Number Behind the Table

**What the parent estimated.** The parent article tabulates the zero-point excess against the measured $\rho_{\Lambda}c^{2}=2.90\times10^{-125}$ at three cutoffs: $5.5\times10^{120}$ at the Planck scale, $9.1\times10^{53}$ at the electroweak scale, $4.0\times10^{41}$ at the QCD scale. Those are quartic-divergence estimates, and the article says so: the dependence on the cutoff is the point.

**What the determinant gives instead.** With the quartic divergence absorbed by $\Lambda$ and the quadratic one by $1/G$ — the same two absorptions the primordial article records — the finite remainder is

$$
\rho_{\Lambda}^{(1)}=\frac{1}{64\pi^{2}}\sum_{i}n_{i}\,E_{i}^{4}\left(\ln\frac{E_{i}^{2}}{\mu^{2}}-c_{i}\right),
$$

with $E_{i}=m_{i}c^{2}$ the rest energy of field $i$. Written on the rest energy, every factor inside the bracket and every power of the prefactor is an energy, which is what the display needs; written on the mass alone it would be a statement that $c=1$.

and the sum is dominated by the heaviest field, which is the top: $n_{t}=12$ for colour times spin, with rest energy $E_{t}=m_{t}c^{2}=5.65\times10^{-18}$ — the mass itself is $m_{t}=5.65\times10^{-18}$ — and with the logarithm of order one,

$$
\rho_{\Lambda}^{(1)}\approx\frac{12}{64\pi^{2}}\left(5.65\times10^{-18}\right)^{4}\approx1.94\times10^{-71},
\qquad
\frac{\rho_{\Lambda}^{(1)}}{\rho_{\Lambda}^{\mathrm{meas}}}\approx6.7\times10^{53},
$$

**The comparison with the parent's row, and what it means.** The parent's electroweak row is $9.1\times10^{53}$ and this article's finite sum is $6.8\times10^{53}$: the same number to within the cutoff ambiguity that produced the first. The agreement is not a derivation of the quartic estimate — the two are different objects, one a divergence and one a finite part — but it is why the estimate is quoted, and it is the sense in which "the vacuum energy is fifty-odd orders too large" is a statement about the spectrum and not about a regulator.

**What the article does and does not claim.** It does not claim the cosmological constant problem is solved, and it does not claim it is worsened. It claims the problem has a precise location: the two divergences are absorbed by two coefficients the theory already carries, the finite remainder is a calculable function of the measured masses, and the measured $\Lambda$ is therefore a boundary condition fixed to fifty-three digits rather than a prediction. That is the same structure the primordial article finds above VR, with a different number and with the opposite sign of the classical term available.

## What Survives and What Moves

| result | tree level (companion article) | one loop (this article) |
| --- | --- | --- |
| blindness to the internal group | exact | exact, and the determinant's trace is internal |
| the gauge row needs no spin connection | exact | exact: the $a_{2}$ term is local and the $\zeta$-cancellation is $R$-independent |
| one parameter gives three masses | $v$, $M_{W}$, $m_{h}$ from $\lambda$, $g$ | the same, at every $R$: no ratio moves |
| the vacuum | fixed at $v$ | $v(R)=v\sqrt{1-\xi R/\lambda v^{2}}$, and restored at $R_{c}$ |
| the trace fixes $\xi=\frac16$ | a value forced by the trace | a fixed point of the flow |
| the improvement ambiguity | $O(1)$ local change, no charge | unchanged: it is a tree-level total derivative |
| four curvature couplings | free | free in value, fixed in flow |
| the vacuum energy | measured, unexplained, cutoff-dependent | measured; a finite sum, $6.8\times10^{53}$ too large |

The pattern is the primordial article's: everything structural survives, and everything numerical is the leading term of a series whose next term the article computes.

## Checks

1. **The vacuum shift**: $v^{2}(R)=-\left(\mu^{2}+\xi R\right)/\lambda$, and at $R=0$ it is $v^{2}=-\mu^{2}/\lambda$, the flat value. $\checkmark$
2. **The mass relation survives**: $m_{h}^{2}=\mu^{2}+\xi R+3\lambda v^{2}(R)=-2\left(\mu^{2}+\xi R\right)=2\lambda v^{2}(R)$, so $m_{h}^{2}/M_{W}^{2}=8\lambda/g^{2}$ exactly, independent of $R$; verified symbolically. $\checkmark$
3. **The two effects add**: $\Delta m^{2}=+\xi R$ at fixed field, $3\lambda\delta v^{2}=-3\xi R$, sum $-2\xi R$. $\checkmark$
4. **The critical curvature**: $v^{2}(R_{c})=0$ at $R_{c}=-\mu^{2}/\xi=\lambda v^{2}/\xi$. $\checkmark$
5. **$a=\frac{418}{45}$**: $4+88+744=836$ and $836/90=\frac{418}{45}$, exact — in the corpus's $\frac{1}{90}$ normalisation, which is four times Duff's $\frac{1}{360}$, so the literature's $a$ for this content is $\frac{209}{90}$ and $a/c$ is the same either way. $\checkmark$
6. **$c=\frac{49}{30}$**: $4+48+144=196$ and $196/120=\frac{49}{30}$, exact. $\checkmark$
7. **The beta function vanishes at the conformal point**: $\beta_{\xi}\propto\left(\xi-\frac16\right)$, so $\beta_{\xi}\left(\frac16\right)=0$. $\checkmark$
8. **The vacuum-energy number**: $\frac{12}{64\pi^{2}}\left(5.65\times10^{-18}\right)^{4}=1.94\times10^{-71}$ with the bracket $\left(\ln\left(E_{t}^{2}/\mu^{2}\right)-\frac32\right)$ at one, and $1.94\times10^{-71}/2.90\times10^{-125}=6.7\times10^{53}$; the bracket is of order one for any subtraction point within a decade of the top mass or below, and the figure quoted is that convention. $\checkmark$

## Summary

The one-loop effective action of the Standard Model on a frame is the flat determinant with the spectrum evaluated at $v(R)$, and the whole of the curvature dependence of the broken phase is one parameter. $\xi R H^{\dagger}H$ shifts the Higgs mass parameter, the vacuum moves to $v^{2}(R)=v^{2}-\xi R/\lambda$, and every mass follows it, so no ratio moves: a frame can make the electroweak scale heavier or lighter and cannot change what the Standard Model says about the ratios of its masses. The two effects that produce the shift — $+\xi R$ at fixed field and $-3\xi R$ from the moved field — add to the $-2\xi R$ the relation $m_{h}^{2}=2\lambda v^{2}$ demands.

The shift has a critical value, $R_{c}=\lambda v^{2}/\xi$, at which the symmetry is restored by curvature; today's curvature is a zero against it and inflation's is past the linearisation's domain, so the result is exact where nothing is measured and unusable where something is.

$\xi$ runs with a beta function proportional to $\xi-\frac16$, so the value the classical trace selects is a fixed point of the quantum flow. The Standard Model still does not supply $\xi$; it supplies the statement that $\frac16$ is where a theory stays, and that the flow is logarithmic and slow enough for a large $\xi$ to be a legitimate input at both ends.

The trace on a frame is four kinds of term, of which the geometric one is $a=\frac{418}{45}$, $c=\frac{49}{30}$ by addition over the content; and the vacuum energy, with its two divergences absorbed by $\Lambda$ and $1/G$, leaves the top quark's $1.94\times10^{-71}$, which is the number behind the parent's electroweak row. The four curvature couplings the parent article lists as free are free in value and fixed in flow — which is the exact sense in which they are parameters of the theory, and the exact sense in which the theory is not finished.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Gamma$, $\Gamma_{1}$ | the effective action, and its one-loop part $\tfrac12\operatorname{STr}\ln S^{(2)}/\mu^{2}$ |
| $v(R)$ | the vacuum expectation value on a frame, $v^{2}-\xi R/\lambda$ |
| $\Delta m^{2}$ | $\xi R$, the curvature's contribution to the Higgs mass parameter |
| $R_{c}$ | $\lambda v^{2}/\xi$, the curvature at which $v$ vanishes |
| $m_{h}^{2}$, $M_{W}^{2}$, $m_{f}$ | $2\lambda v^{2}(R)$, $g^{2}v^{2}(R)/4$, $y_{f}v(R)/\sqrt2$ |
| $\zeta$ | the gauge parameter; cancels between Goldstones and ghosts at every $R$ |
| $a$, $c$ | Weyl-anomaly coefficients, $\frac{418}{45}$ and $\frac{49}{30}$ for this content |
| $b_{0}$ | $9$ at $3.27\times10^{-23}$; the QCD anomaly's coefficient, $0.673$ |
| $\mu$ | subtraction point of the determinant; not the Higgs mass parameter |

## Further Reading

- [Minimal Coupling and the Total Action with the Standard Model](minimal-coupling-and-the-total-action-with-the-standard-model.html), for the tree-level action, the improvement ambiguity and the four-coupling ledger this article continues.
- [Minimal Coupling at One Loop: The Primordial Model on a Frame, the Curvature Potential and the Vacuum Energy](minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy.html), for the same construction above $M_{\mathrm{VR}}$, where the scalar is a matrix and the curvature shifts two masses instead of one.
- [The Effective Action of the Standard Model: 1PI, the SMEFT Tower and the Quantum Equation of Motion](the-effective-action-of-the-standard-model-1pi-the-smeft-tower-and-the-quantum-equation-of-motion.html), for the flat construction and the operator tower.
- [The Generating Functional and the Effective Action in Biquaternionic Form](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html), for the Legendre transform and the determinant's definition.
- [The Trace Anomaly: The Same Coefficient Read as a Quantum Trace](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html) and [The Conformal Anomaly in Biquaternionic Form](the-conformal-anomaly-in-biquaternionic-form.html), for the $\beta$-function term and the $a$, $c$ formula this article evaluates.
- [The Nielsen Identity and the Gauge Dependence of the Effective Action of the Standard Model](the-nielsen-identity-and-the-gauge-dependence-of-the-effective-action-of-the-standard-model.html), for why the $\zeta$-cancellation is a statement about the effective action and not about a diagram.
- [The Background Field Method: The Split, the Background-Covariant Derivative and the Invariant Effective Action](the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action.html), for the split this article uses without re-deriving.
- [Power Counting on a Frame](power-counting-on-a-frame.html), for the thirteen-entry menu and the four curvature couplings.
- [The Exact Gravitational Action](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html), for the absent functional and the boundary term.
- [The Subtraction and the Nineteen Parameters](the-subtraction-and-the-nineteen-parameters-what-the-counterterms-do-not-add.html), for the distinction between a running coefficient and a value.
