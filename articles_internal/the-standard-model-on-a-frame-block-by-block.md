# Internal Note: The Standard Model on a Frame, Block by Block

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## What this note does

It takes the complete Lagrangian density of the Standard Model — the five blocks below $M_{\mathrm{VR}}$ — and puts each block on a curved frame, one at a time. For every component it states three things in this order: **what the block is in flat space**, **what it is on a frame**, and **what changed and why**. Then it collects the assembled action, the source, the trace, the vacuum shift, and the one-loop running.

The companion note does the same for the primordial model above $M_{\mathrm{VR}}$. The two are laid out identically so they can be read side by side; the differences are collected in §11.

One scope remark before anything else. Below $M_{\mathrm{VR}}$ the group is broken, so a gauge must be chosen. This note writes the density in **unitary gauge**, which is how the complete density article writes it and how the physical spectrum is counted: twelve connections, sixteen Weyl fields, one scalar doublet with its three Goldstones eaten. §4.6 gives the general-gauge rows, because the one-loop companion needs them, and says which of the two is meant where.

## 1. The rule, and what it is not

Putting a density on a frame is four moves.

**Measure.** $d^{4}x\mapsto\sqrt{|g|}\,d^{4}x$. One factor, once, multiplying the whole bracket. The frame's determinant *is* $\sqrt{|g|}$, so the fermion brings no second measure.

**Contraction.** Every contraction written with $\digamma_{\mathrm{met}}=\mathrm{diag}(-1,1,1,1)$ becomes a contraction with $G_{\imath\jmath}$, the inverse of the Gram matrix $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$ of the frame.

**Derivative.** A gauge-charged derivative keeps its gauge connection and, if the field is also a spinor, gains the spin connection. Nothing else is added.

**Gravity's own term.** $S_{\mathrm{grav}}=\frac{1}{16\pi G}\int d^{4}x\sqrt{|g|}\,R$, with $R$ the scalar curvature of the Gram metric.

The fourth move is not part of minimal coupling. Minimal coupling is a rule for matter: it says how to place a matter Lagrangian on a frame that is given, and it says nothing about the frame's own dynamics. The Einstein–Hilbert term is added because the frame is now a dynamical variable, and its coefficient is Newton's constant, not anything in the Standard Model. Merging the four moves into one sentence produces the false conclusion that minimal coupling predicts gravity.

Two further facts about the rule, both used below.

*It is a rule for derivatives, so it is applied block by block.* A block is classified by its spin, and spin is what decides how a frame enters. The forcing recipe has three questions. How many derivatives? That is the number of inverse Gram matrices, with two exceptions noted where they occur. Is the field a scalar, a vector or a spinor? That decides whether a spin connection appears. Is there a metric in the expression at all? That decides whether the block changes at all.

*The rule never produces a curvature coupling.* $\xi R\,H^{\dagger}H$ contains no derivative of the field and no first derivative of the metric, so there is nothing in it for the rule to act on. The frame version of the theory is therefore the five blocks as the rule transforms them, **plus** a set of curvature terms that the rule neither produces nor forbids — and the Standard Model's free gravitational coefficient lives in that second set.

## 2. The content, and the two derivatives

In the broken phase: twelve connections $A_{a,\imath}$ — the eight gluons and the photon, which sit in the adjoint of the unbroken $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, plus the four real components of the broken $\mathrm{SU}(2)$ that become $W^{\pm}$ and $Z$; sixteen Weyl fields in two copies of $\mathbf 4\oplus\bar{\mathbf 4}$; and one complex doublet $H$ with four real components, three of which are the longitudinal modes of the $W$ and $Z$.

The two covariant derivatives:

$$
D_{\imath}\psi=\Big(\partial_{\imath}+ig_{s}T_{a}G_{a,\imath}+ig\tau_{a}W_{a,\imath}+ig_{Y}YB_{\imath}\Big)\psi,
\qquad
D_{\imath}H=\Big(\partial_{\imath}+ig\tau_{a}W_{a,\imath}+ig_{Y}YB_{\imath}\Big)H,
$$

with $\tau_{a}$ the three weak-isospin generators on the doublet, $[\tau_{a},\tau_{b}]=i\varepsilon_{abc}\tau_{c}$. On a frame the fermion's derivative gains $\vec\Gamma_{\imath}$; the scalar's does not, and §4.3 says why. Note what is *absent* from the scalar's derivative: no spin connection, and no colour. The Higgs is a colour singlet, so the strong sector never touches it — a fact that survives the frame unchanged and that is why the QCD anomaly enters the trace through the gluons alone.

## 3. The answer, on one page

| block | flat | on a frame |
|---|---|---|
| $\mathcal L_{1}$ | $-\tfrac14\sum_{a}\sum_{\mu\nu}F_{a,\mu\nu}F_{a,\mu\nu}$ | $-\tfrac14\sum_{a}\sum_{\imath\jmath mn}G_{\imath m}G_{\jmath n}F_{a,\imath\jmath}F_{a,mn}$ |
| $\mathcal L_{1/2}$ | $\sum_{f}\bar\psi_{f}\,i\mathbf{g}_{\mu}D_{\mu}\psi_{f}$ | $\sum_{f}\bar\psi_{f}\bigl(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\bigr)\psi_{f}$, $D_{\imath}\to D_{\imath}+\vec\Gamma_{\imath}$ |
| $\mathcal L_{0}$, kinetic | $\sum_{\mu}(D_{\mu}H)^{\dagger}(D_{\mu}H)$ | $-\tfrac12\sum_{\imath\jmath}G_{\imath\jmath}(D_{\imath}H)^{\dagger}(D_{\jmath}H)$ |
| $\mathcal L_{0}$, potential | $-\lambda\bigl(H^{\dagger}H-\tfrac{v^{2}}{2}\bigr)^{2}$ | unchanged |
| $\mathcal L_{1/2\otimes0}$ | $-\sum\bigl(y_{u}\bar Q_{L}\tilde H u_{R}+\dots\bigr)+\text{h.c.}$ | unchanged |
| $\mathcal L_{1,\mathrm{top}}$ | $\frac{\theta g_{s}^{2}}{32\pi^{2}}\sum_{a}\sum_{\mu\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}$ | unchanged |
| $\mathcal L_{\mathrm{gf}}$, $\mathcal L_{\mathrm{gh}}$ | unitary gauge: absent | absent |
| curvature | absent | $\xi R\,H^{\dagger}H+R\bar\psi\psi+RF^{2}+R^{2}+R_{\imath\jmath}R^{\imath\jmath}+\Lambda$ |

Three rows do not change at all — potential, Yukawa, topological — and in each case for the same reason: no derivative to transform. One row changes only by $G$'s; one by $G$'s and a spin connection; the curvature row is added by the frame and is not a block.

The one structural fact worth carrying from this page: **the coupling is blind to the internal group.** A frame carries no internal index, so the measure, the inverse Gram matrix and the frame legs are all internal singlets, and the gravitational coupling of a gauge multiplet is the coupling of one field times the multiplet's dimension. That is why one note covers twelve connections or fifteen, sixteen Weyl fields or eight, and a doublet or a matrix: the sum is over spin structures, not over particles.

## 4. The blocks, one at a time

### 4.1 $\mathcal L_{1}$ — the gauge block

**Flat.**

$$
\mathcal L_{1}=-\tfrac14\sum_{a=1}^{12}\sum_{\mu,\nu}F_{a,\mu\nu}F_{a,\mu\nu},
\qquad
F_{a,\mu\nu}=\partial_{\mu}A_{a,\nu}-\partial_{\nu}A_{a,\mu}+g_{4}f_{abc}A_{b,\mu}A_{c,\nu}.
$$

**On a frame.**

$$
\mathcal L_{1}=-\tfrac14\sum_{a=1}^{12}\sum_{\imath\jmath mn}G_{\imath m}G_{\jmath n}F_{a,\imath\jmath}F_{a,mn}.
$$

**What changed.** Two inverse Gram matrices — and nothing else. The curvature's own expression is the flat one.

**Why.** $F$ is a two-form, so its two frame indices are contracted independently, hence two $G$'s. And because it is an *antisymmetrised* derivative, the spacetime connection cancels inside it:

$$
\nabla_{\imath}A_{\jmath}-\nabla_{\jmath}A_{\imath}
=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-\big(\Gamma^{\lambda}_{\ \imath\jmath}-\Gamma^{\lambda}_{\ \jmath\imath}\big)A_{\lambda},
$$

and the bracket vanishes for a torsion-free connection. So the field strength built from $\nabla$ equals the one built from $\partial$: the gauge block needs no Christoffel symbol and no spin connection. The sector with the most fields is the cheapest to place on a frame.

**On the source.** Having two explicit $G$'s, the block's source is not proportional to itself: $\Theta^{(A)}_{\imath\jmath}=F_{a,\imath n}F_{a,\jmath}{}^{n}-\tfrac14g_{\imath\jmath}F_{a}^{2}$, summed over the twelve (or fifteen, unbroken). Its trace vanishes identically in four dimensions, because the Yang–Mills action is conformally invariant there. Note that this is *off shell*: a massless vector's stress is traceless without using its equation of motion.

### 4.2 $\mathcal L_{1/2}$ — the fermion block

**Flat.**

$$
\mathcal L_{1/2}=\sum_{f}\sum_{\mu}\bar\psi_{f}\,i\mathbf{g}_{\mu}D_{\mu}\psi_{f}.
$$

**On a frame.**

$$
\mathcal L_{1/2}=\sum_{f}\bar\psi_{f}\Big(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\Big)\psi_{f},
\qquad
D_{\imath}\psi_{f}=\Big(\partial_{\imath}+\vec\Gamma_{\imath}+\text{(gauge)}\Big)\psi_{f},
$$

with $\{\mathbf{g}_{\imath},\mathbf{g}_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}$.

**What changed.** The operator's shape, and only this block's. On a frame $\mathbf{g}_{\imath}$ becomes a function of the frame rather than a fixed set of matrices, and the derivative gains $\vec\Gamma_{\imath}$.

**Why the two spellings differ, and why that is bookkeeping.** The flat display writes $i\mathbf{g}_{\mu}D_{\mu}$ summed over $\mu$ with the signature already inside $\mathbf{g}_{\mu}$; the frame display writes $-i\sum\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}$ with the weight explicit. One is the signature absorbed into the operator $\mathbf{g}_{\mu}$, the other written out; they are the same Dirac operator. What matters is that the weight $\varepsilon_{\imath}$ must be present somewhere, and in the explicit form it is present as a factor. A reader who drops it gets a kinetic term whose time-derivative part has the wrong sign.

**Why this block and no other.** A spinor is a representation of the local Lorentz group, so its components rotate when the frame rotates from point to point, and the derivative must be corrected. A metric alone cannot do the correction: there is no invariant way to contract a derivative with $g_{\imath\jmath}$ for a spinor. Ordinary general relativity therefore introduces a vierbein by hand, gives it a spin connection, and proves by the tetrad postulate that the pair adds nothing to the metric. Here the frame $\tilde E_{\Phi,\imath}$ is primitive and $g_{\imath\jmath}$ is its Gram matrix, so the object GR bolts on is the starting point of the construction.

The two connections in $D_{\imath}$ commute, and that is the precise content of blindness. $\vec\Gamma_{\imath}$ is valued in the six-dimensional Lie subspace of $\mathbb B$; the gauge connections act on the internal factor. They act on different tensor factors, so the sum is well defined and the order is irrelevant. Gravity does not ignore colour or hypercharge; it acts on the other factor.

**On the source.** Alone among the blocks, this one has an intrinsic frame dependence, so its source is canonical plus Belinfante. The antisymmetric part of the canonical source is a total divergence and carries no charge; whether it is discarded (torsion-free reading) or made the source of contorsion (torsion reading) does not change the assembled symmetric $\Theta$.

### 4.3 $\mathcal L_{0}$ — the scalar block

Separate kinetic term from potential: the frame treats them completely differently, and conflating them is the most common error in this material.

**Flat, kinetic.**

$$
\mathcal L_{0}^{\mathrm{kin}}=\sum_{\mu}\big(D_{\mu}H\big)^{\dagger}\big(D_{\mu}H\big),
\qquad
D_{\mu}H=\Big(\partial_{\mu}+ig\tau_{a}W_{a,\mu}+ig_{Y}YB_{\mu}\Big)H.
$$

**On a frame, kinetic.**

$$
\mathcal L_{0}^{\mathrm{kin}}=-\tfrac12\sum_{\imath\jmath}G_{\imath\jmath}\big(D_{\imath}H\big)^{\dagger}\big(D_{\jmath}H\big).
$$

**What changed.** One inverse Gram matrix per derivative, and no spin connection. $H$ is a Lorentz scalar: under a local Lorentz rotation it does not transform, so there is nothing for $\vec\Gamma_{\imath}$ to correct. Writing a spin connection into $D_{\imath}H$ is an error that is invisible only in an orthonormal frame, where the connection vanishes.

**Why one $G$.** The kinetic term is a quadratic form in the gradient; on a frame the matrix defining that form is the inverse Gram matrix. The counting rule is exact — one $G$ per derivative — with the two exceptions already met: the antisymmetrised pair inside $F$, which needs no connection, and the spinor, whose contraction is done by the gammas.

**Flat, potential.**

$$
V(H)=\lambda\Big(H^{\dagger}H-\frac{v^{2}}{2}\Big)^{2},
\qquad
\lambda=\frac{m_{h}^{2}}{2v^{2}} .
$$

**On a frame, potential.** Identical.

**Why the potential cannot change, and why that is stronger than it looks.** The potential has no derivatives: it is a function of the field at a point, and a frame cannot change the value of a function at a point. It is multiplied by $\sqrt{|g|}$ and by nothing else. So the tree-level Higgs mass, the quartic, and the position of the minimum are frame-independent. Everything the one-loop companion says about curvature moving the vacuum comes from the added term $\xi R\,H^{\dagger}H$ (§5), not from any change in $V$. A reader who expects the potential itself to acquire metric dependence has mistaken a curvature coupling for a modification of $V$.

**The doublet, counted.** $H$ has two complex components, four real. Three are the Goldstones and are eaten in unitary gauge; the fourth is the physical Higgs. The frame does not change this count: it is a statement about the representation, and blindness says the frame does not see representations. What the frame does see is that $H^{\dagger}H$ is the *only* invariant of degree two, which is why the Standard Model has one curvature channel where the primordial matrix has two (§5).

**On the source.** $\Theta^{(H)}_{\imath\jmath}=(\partial_{\imath}H)^{\dagger}(\partial_{\jmath}H)+g_{\imath\jmath}\mathcal L_{H}$.

### 4.4 $\mathcal L_{1/2\otimes0}$ — the Yukawa block

**Flat.**

$$
\mathcal L_{1/2\otimes0}=
-\sum_{u,d,e}\Big(y_{u}\bar Q_{L}\tilde H u_{R}+y_{d}\bar Q_{L}H d_{R}+y_{e}\bar L_{L}H e_{R}\Big)+\text{h.c.}
$$

**On a frame.** Identical.

**Why nothing changes, and the three consequences.** No derivative: the block is a pointwise product of three fields. So (i) it enters the source only through the measure, $\Theta^{(Y)}_{\imath\jmath}=g_{\imath\jmath}\mathcal L_{\mathrm{Yuk}}$; (ii) it contributes no derivative part to the trace; and (iii) every fermion mass in the broken phase is $y_{f}v/\sqrt2$, a Yukawa point-coupling, and a point-coupling has no metric dependence at all. That is why the fermion masses are invisible to the frame at dimension four.

**The dimension count, which is the whole reason.** $\bar\psi\psi R$ has dimension five, so no renormalisable coupling of a fermion to curvature exists. The scalar has one at dimension four ($RH^{\dagger}H$) and the gauge field has one at dimension six ($RF^{2}$). So the Standard Model on a frame is asymmetric between its sectors not by accident but by dimension, and that asymmetry is exactly what produces the one-loop result: the scalar masses move with $R$ and the fermion masses do not.

### 4.5 $\mathcal L_{1,\mathrm{top}}$ — the topological block

**Flat and on a frame, identical.**

$$
\mathcal L_{1,\mathrm{top}}=\frac{\theta g_{s}^{2}}{32\pi^{2}}\sum_{a}\sum_{\mu\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}
=\frac{\theta g_{s}^{2}}{32\pi^{2}}\sum_{a}\sum_{\imath\jmath\kappa\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda}.
$$

**Why nothing changes.** No metric. The antisymmetric symbol is a density of weight one, so its factor of $\sqrt{|g|}$ cancels against the measure and the rest is the algebra trace and the curvature. The block is therefore **frame-invariant**, not merely a total derivative: its variation with respect to $\tilde E_{\Phi,\imath}$ vanishes identically, so it contributes no source and no trace at any order. The familiar statement — a total derivative, hence no vertex — is true and weaker.

### 4.6 The gauge rows, and the two gauges

**Unitary gauge, which this note uses.** Nothing to write: $\mathcal L_{\mathrm{gf}}=\mathcal L_{\mathrm{gh}}=0$, the three Goldstones are the longitudinal $W$ and $Z$, and the propagator is the physical one. This is the density article's choice and the reason the content is counted as twelve connections and sixteen Weyl fields.

**General gauge, which the one-loop companion uses.** With Goldstones and ghosts restored,

$$
\mathcal L_{\mathrm{gf}}=-\frac{1}{2\zeta}\sum_{a}\Big(\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}A_{a,\imath}\Big)^{2},
\qquad
\mathcal L_{\mathrm{gh}}=-\sum_{a}\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\big(\bar c_{a}D_{\imath}c_{a}\big).
$$

**What changed from flat.** The weight $\varepsilon_{\imath}$ on each term, and in the ghost the position of the derivative. There is no inverse Gram matrix, because the fixing uses the divergence $\partial_{\imath}A_{a,\imath}$ — a scalar — rather than a contracted gradient. The ghost is a complex scalar with the wrong statistics, so on a frame it behaves exactly like the scalar block: one weight per derivative, no spin connection.

**Why the two gauges must not be mixed.** The one-loop effective potential is computed with the Goldstones and the ghosts present, because the determinant runs over their masses; the tree-level density is written in unitary gauge, because that is the physical spectrum. Both are correct, and a display that writes unitary-gauge fields while quoting a Goldstone-loop result has silently changed the gauge in the middle of a calculation. This is one of the corpus's recorded debts: the gauge should be declared once and kept.

## 5. The one curvature channel, and what it does

The rule generates every row of §4 and no term containing $R$. At dimension four the doublet admits exactly one scalar–curvature coupling:

$$
\xi\,R\,H^{\dagger}H .
$$

**Why one and not three.** $H^{\dagger}H$ is the only invariant of the doublet at degree two. There is no second contraction to write, because a doublet has one index pair and no internal trace. A Hermitian matrix has two — $\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{2}$ — and a singlet direction as well, which is why the primordial ledger has three channels and this one has one. The counting is a property of the representation, not of the frame.

**Why it cannot be derived.** It contains $R$ — a function of the metric and its second derivatives — times a function of the field. No field derivative, no first metric derivative. The rule has nothing to act on. $\xi$ is free in exactly the way $\Lambda$, $1/G$ and the curvature squares are free.

**Why the ambiguity is not removable, and why that is the honest position.** Three arguments are available and two fail. "The improvement is a total derivative, so it does not matter" fails because gravity is local: the dictionary is a pointwise variation, and a pointwise variation cannot see a total derivative. "Set $\xi=0$ by minimal coupling" fails because minimal coupling is a rule for derivatives and $\xi RH^{\dagger}H$ has none. What survives is the third: choose a value and say that you chose it.

**What the improvement does, measured.** For a single real scalar the added stress is $\Delta\Theta_{\imath\jmath}=\xi(\digamma_{\mathrm{met},\imath\jmath}\Box-\partial_{\imath}\partial_{\jmath})\phi^{2}$. Its divergence vanishes identically, so every one of the ten total charges is unchanged; on a grid $\int\Delta\Theta_{00}=5.6\times10^{-15}$ against $\int\Theta_{00}=2.51$, which is the grid's error. But the *local* density moves by half its own magnitude at $\xi=1/6$ — the period-averaged $\int|\Delta\Theta_{00}|/\int|\Theta_{00}|$ is $0.50$ and peaks at $0.82$. That is the exact sense in which "the stress–energy tensor of the Standard Model" is not a unique object: it is a one-parameter family, the parameter is $\xi$, and the total charge does not see the parameter while gravity does.

**What the trace fixes.** The trace at $\xi=1/6$ is not zero; it is the potential's own response to a rescaling,

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\Big|_{\text{on shell},\ \xi=1/6}=\phi\,V'(\phi)-4V,
$$

which is identically zero for a pure quartic and $-m^{2}\phi^{2}$ for a mass. So $\xi=1/6$ is the value at which the trace stops measuring the field's motion and starts measuring the potential's departure from scale invariance. That is the sharper statement, and it survives the massive case that "the trace vanishes" does not. Below $M_{\mathrm{VR}}$ neither phase is massless, so the massless special case is not the one that applies.

## 6. The assembled action

$$
\boxed{
\begin{aligned}
S_{\downarrow}=\int d^{4}x\,\sqrt{|g|}\Big[&\frac{1}{16\pi G}\big(R-2\Lambda\big)+\alpha_{1}R^{2}+\alpha_{2}R_{\imath\jmath}R^{\imath\jmath}\\
&+\mathcal L_{1}+\mathcal L_{1/2}+\mathcal L_{0}+\mathcal L_{1/2\otimes0}+\mathcal L_{1,\mathrm{top}}+\xi R\,H^{\dagger}H\Big],
\end{aligned}}
$$

with

$$
\begin{aligned}
\mathcal L_{1}&=-\tfrac14\sum_{a=1}^{12}\sum_{\imath\jmath mn}G_{\imath m}G_{\jmath n}F_{a,\imath\jmath}F_{a,mn},\\
\mathcal L_{1/2}&=\sum_{f}\bar\psi_{f}\Big(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\Big)\psi_{f},
\qquad
D_{\imath}=\partial_{\imath}+\vec\Gamma_{\imath}+\text{(gauge)},\\
\mathcal L_{0}&=-\tfrac12\sum_{\imath\jmath}G_{\imath\jmath}\big(D_{\imath}H\big)^{\dagger}\big(D_{\jmath}H\big)-\lambda\Big(H^{\dagger}H-\frac{v^{2}}{2}\Big)^{2},\\
\mathcal L_{1/2\otimes0}&=-\sum_{u,d,e}\Big(y_{u}\bar Q_{L}\tilde H u_{R}+y_{d}\bar Q_{L}H d_{R}+y_{e}\bar L_{L}H e_{R}\Big)+\text{h.c.},\\
\mathcal L_{1,\mathrm{top}}&=\frac{\theta g_{s}^{2}}{32\pi^{2}}\sum_{a}\sum_{\imath\jmath\kappa\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda}.
\end{aligned}
$$

**What the frame contributed to each line.** The first line is entirely the frame's: Einstein–Hilbert, $\Lambda$, and the two curvature squares that the corpus's domain suppresses by $(E/M_{\mathrm{VR}})^{2}$. The next five lines are the five blocks under the substitutions of §4, with no change at all in the last two of them. The remaining entry of the boxed action, $\xi R\,H^{\dagger}H$, is the one free coupling of the matter sector, and it is a curvature term the rule could not produce.

**Counted, and why the count matters.** Nineteen parameters in flat space; twenty on a frame, if $\xi$ is counted; twenty-two if the further suppressed couplings $R\bar\psi\psi$ and $RF^{2}$ are admitted as well. The extra entries are all curvature terms, and only the last two are suppressed by the corpus's domain. That is the precise sense in which "the Standard Model on a frame" is not a finite prediction but a family: the content fixes nineteen numbers and leaves the gravitational ones to be measured or chosen.

## 7. The source, summed over the content

The source is defined by varying the matter action at fixed fields:

$$
\delta S_{\mathrm{matter}}=\int d^{4}x\,\sqrt{|g|}\,\Theta_{\imath\jmath}\,\big\langle\delta\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\big\rangle_{\natural},
\qquad
\Theta_{\imath\jmath}=G_{\imath\jmath}\mathcal L+2\frac{\partial\mathcal L}{\partial g_{\imath\jmath}} .
$$

The two terms are the measure's variation and the explicit metric dependence, and reading them that way sorts the blocks immediately: a block with no metric in its written expression has a source proportional to itself or none.

| block | explicit $g$? | source |
|---|---|---|
| $\mathcal L_{1}$ | yes, twice | $F_{a,\imath n}F_{a,\jmath}{}^{n}-\tfrac14g_{\imath\jmath}F_{a}^{2}$ |
| $\mathcal L_{1/2}$ | through $\mathbf{g}_{\imath}$ and $\vec\Gamma_{\imath}$ | canonical $+$ Belinfante |
| $\mathcal L_{0}$ | once per derivative | $(\partial_{\imath}H)^{\dagger}(\partial_{\jmath}H)+g_{\imath\jmath}\mathcal L_{H}$ |
| $\mathcal L_{1/2\otimes0}$ | no | $g_{\imath\jmath}\mathcal L_{\mathrm{Yuk}}$ |
| $\mathcal L_{1,\mathrm{top}}$ | no | $0$ |

The assembled source is therefore four expressions, and the sum is over spin structures rather than over particles: twelve copies of the Maxwell expression, sixteen of the fermion's, four of the scalar's. That is the operational meaning of blindness, and it is why the unbroken phase (fifteen, eight, sixteen real) differs from the broken one only by a count.

**Why no conservation postulate is needed.** The identity above is off shell. It holds whether or not the matter is on shell and whether or not anything is conserved, which is what allows the source to be defined before the dynamics of the frame is known.

## 8. The trace, and what is in it

Contracting the source and summing gives three kinds of term.

**The gauge block contributes nothing.** Traceless identically in four dimensions.

**The fermion block contributes the masses.** On shell a fermion's trace is $-m\bar\psi\psi$, so the sixteen Weyl fields contribute $-\sum_{f}m_{f}\bar\psi_{f}\psi_{f}$ with $m_{f}=y_{f}v/\sqrt2$.

**The scalar block contributes the derivative part and the potential.** With the improvement included and the canonical normalisation,

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\Big|_{\text{scalar}}
=\big(6\xi-1\big)\big(\partial H\big)^{2}+6\xi\,H^{\dagger}\Box H+\text{h.c.}-4V(H).
$$

So the assembled classical trace is

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}
=\big(6\xi-1\big)\big(\partial H\big)^{2}
-\sum_{f}m_{f}\bar\psi_{f}\psi_{f}-4V(H),
$$

on shell, and the scalar masses are already inside $-4V$: the potential, in its unshifted form, carries $-\mu^{2}H^{\dagger}H$, so writing the Higgs mass as a fourth term would count it twice. That double count is the most common arithmetic error in this display, and it is worth stating in the same sentence as the formula.

**The one quantum term that does not vanish, and it is where ordinary mass comes from.** The QCD trace anomaly,

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\supset\frac{\beta(g_{s})}{2g_{s}}\sum_{a}\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath},
$$

is nonzero for massless quarks. At $3.27\times10^{-20}$, $b_{0}=9$ gives a coefficient that is $0.673$ of the gauge density — and this is where about ninety-nine per cent of the proton's mass comes from. So the corpus's "matter curves the frame" has, in the Standard Model, its most quantitative instance: what gravitates in ordinary matter is a quantum anomaly of the strong interaction.

**The two anomalies are different objects in one sum.** The $b_{0}$ term is the anomaly of the internal symmetry's running; the $\beta_{\xi}$ and curvature-square terms are the anomaly of the arena's conformal symmetry. They appear in the same display because the trace is one number, but a reader who asks for "the trace anomaly of the Standard Model" is asking for a sum with no single term.

**Conservation, on a frame.** The corpus derives the conservation laws from one identity, and the identity is the vanishing of an *ordinary* divergence: $\sum_{\imath}\partial_{\imath}\Theta_{\imath\jmath}=0$ on shell, and likewise for the three gauge currents. On a flat frame the connection is zero, so ordinary and covariant divergence are the same number and the identity is the law.

On a curved frame they are different numbers, and the difference is physical rather than technical. $\partial\cdot\Theta$ is the force density — the rate at which energy and momentum are exchanged with the gravitational field. A fluid in hydrostatic balance has a non-zero pressure gradient; that gradient *is* $\partial\cdot\Theta$, and it must not vanish, or nothing would fall. $\nabla\cdot\Theta=0$ is the statement that the total force, gravity included, vanishes. That is the law.

So the corpus's derivation is a flat-frame result, and the reason is visible in its own steps: it uses a *constant* translation, and a constant translation is a symmetry of the matter action on a curved frame only if the frame is constant, which it is not. What survives exactly is the pointwise statement: in Riemann normal coordinates at $p$ the connection vanishes, so $\nabla\cdot\Theta|_{p}=\partial\cdot\Theta|_{p}$, and the corpus's identity evaluated there *is* the covariant law. What is missing is the passage from a point to a neighbourhood, which costs the connection.

The gauge currents behave the same way with one distinction worth keeping. A non-abelian current already carries a connection term in flat space — the $f_{abc}A_{b,\imath}$ term inside its covariant derivative — so the frame adds only the Christoffel symbol. An abelian current gains its whole connection term from the frame. Nothing here changes the block transcription of §4; it changes what the transcribed conservation statement means.

## 9. The vacuum, and the vacuum energy

**The classical vacuum, and a constant that has to be placed somewhere.** Write the potential in its unshifted form, $V=-\mu^{2}H^{\dagger}H+\lambda(H^{\dagger}H)^{2}$ with $\mu^{2}=\lambda v^{2}$. At the minimum $\langle H\rangle=(0,v/\sqrt2)$ it is $V_{\min}=-\lambda v^{4}/4<0$, so the assembled source is not zero: the broken vacuum carries a stress proportional to the depth of the potential. Written instead as $\lambda(H^{\dagger}H-v^{2}/2)^{2}$ — which is how the density article prints it — the same potential is shifted by $+\lambda v^{4}/4$ and vanishes at the minimum, so the stress there is zero and the same energy sits in $\Lambda$.

The two writings are the same theory, and the difference between them is the cosmological-constant problem in miniature: the depth of the Higgs potential is either a stress of the vacuum or a constant in the gravitational action. Above $M_{\mathrm{VR}}$ this ambiguity does not arise, because $V(0)=0$ in both forms and the vacuum's classical stress is zero either way. That is the structural difference between the phases — below, the zero is a choice of where to put a constant; above, it is a property of the potential.

**The quantum vacuum, and the failure that is quantitative rather than interpretive.** The zero-point sums contribute $\pi\Lambda_{\mathrm{cut}}^{4}/2$ per bosonic degree of freedom, and against the measured $\rho_{\Lambda}=2.90\times10^{-125}$:

| cutoff | excess |
|---|---|
| Planck, $1$ | $5.5\times10^{120}$ |
| electroweak, $8.05\times10^{-18}$ | $9.1\times10^{53}$ |
| QCD, $6.54\times10^{-21}$ | $4.0\times10^{41}$ |

Three cutoffs, three answers, none acceptable. The dependence on the cutoff is the point: the instruction "put the Standard Model Lagrangian into the Einstein–Hilbert action" has no cutoff-free meaning for the vacuum, and this is the one place where a measurement contradicts the prescription rather than merely failing to test it.

## 10. One loop: one parameter, every mass

The classical statements say that the potential is frame-independent and the scalar masses are constants. At one loop the added $\xi R\,H^{\dagger}H$ becomes a mass term for the fluctuation, and the vacuum moves.

**The shift.** $\xi R\,H^{\dagger}H$ shifts the Higgs mass parameter, so

$$
v^{2}(R)=\frac{-\mu^{2}-\xi R}{\lambda}=v^{2}-\frac{\xi R}{\lambda},
\qquad
m_{h}^{2}(R)=2\lambda v^{2}(R).
$$

Every mass in the broken phase is proportional to $v$, so every mass is the flat-space mass times $v(R)/v$: the $W$ and $Z$ at $gv(R)/2$ and $\sqrt{g^{2}+g'^{2}}\,v(R)/2$, the fermions at $y_{f}v(R)/\sqrt2$, the Higgs at $\sqrt{2\lambda}\,v(R)$. **No ratio moves.** In particular

$$
\frac{m_{h}^{2}}{M_{W}^{2}}=\frac{8\lambda}{g^{2}}
$$

at every curvature, which is the exact statement that a frame can make the electroweak scale heavier or lighter and cannot change what the Standard Model says about the ratios of its masses.

**Why the two effects add rather than compete.** At fixed field the mass shifts by $+\xi R$; the field at which the mass is read shifts by $\delta v^{2}=-\xi R/\lambda$; the physical mass is $m_{h}^{2}=\mu^{2}+\xi R+3\lambda v^{2}(R)$, so the second contributes $3\lambda\delta v^{2}=-3\xi R$ and the sum is $-2\xi R$. That is exactly $\delta(2\lambda v^{2})$, which is what $m_{h}^{2}=2\lambda v^{2}$ demands. The arithmetic is the one calculation in the one-loop story and it is exact.

**The critical curvature.** $v^{2}(R)$ vanishes at

$$
R_{c}=\frac{\lambda v^{2}}{\xi}=-\frac{\mu^{2}}{\xi},
$$

the curvature at which the symmetry is restored. Today's curvature is about eighty-eight orders of magnitude below it; inflation's is far above the linearisation's domain. So the effect is exact and computable, and it is invisible at both ends — which is the honest shape of a statement about a non-minimal coupling.

**The running, and why $1/6$ is special twice.** $\xi$ runs with a beta function proportional to $\xi-\frac16$:

$$
\beta_{\xi}\propto\Big(\xi-\frac16\Big)\big(\text{the quartic, Yukawa and gauge combination the channel carries}\big).
$$

The divergence comes from the $\Box R$ and $R^{2}$ terms of the heat-kernel coefficient for the fluctuation operator $-\Box+m_{h}^{2}(h)+\xi R$, both of which are built from $\xi-\frac16$. So the value the classical trace selects is a fixed point of the quantum flow: the Standard Model does not supply $\xi$, but it supplies the statement that $1/6$ is where a theory stays.

## 11. Where this differs from the primordial model on a frame

| | Standard Model, below $M_{\mathrm{VR}}$ | primordial, above |
|---|---|---|
| scalar | doublet, 4 real | Hermitian $4\times4$, 16 real |
| gauge derivative of the scalar | fundamental | commutator, so $[t_{a},\mathbb 1]=0$ |
| scalar–curvature channels | one, $R H^{\dagger}H$ | three, one of them odd |
| relevant curvature coupling | none | $\xi_{R}R\operatorname{tr}\Xi$, dimension 3 |
| conformal condition | one equation, one coefficient: $\xi=1/6$ | two equations, two coefficients: $(1/6,0)$ |
| effect of an odd channel | does not exist | displaces the vacuum, group stays exact |
| fermion masses on a frame | constant | constant |
| scalar masses at one loop | one function of $R$, all masses follow $v(R)$ | two functions of $R$ |
| vacuum at tree level | stress $\propto V_{\min}$, unshifted form | zero identically |
| what the trace is at the minimum | potential $+$ QCD anomaly | potential alone |

**Read the first three rows together.** They are one fact seen three ways: the doublet has one invariant at degree two, so it has one curvature channel, no odd channel, and no singlet direction that the gauge sector can leave alone. The matrix has two even channels and a singlet, so it has three, and the third is odd. Nothing about the frame changes between the phases; the content changes, and the ledger follows the content.

**Read the last two rows together.** Below, the vacuum has a classical stress, and the trace at the minimum is the potential plus the strong anomaly — which is where ordinary mass comes from. Above, the vacuum has no classical stress at all, and the trace is the potential alone, with the anomaly a ten-per-cent correction ($b_{0}\alpha_{4}/2\pi=0.105$ against QCD's $0.56$). So the restructuring changes not only the group but the object that gravitates.

**Read the one-loop row last.** Below, one parameter moves and every mass follows it, so no ratio moves. Above, two masses move independently, so the phase can acquire a curvature boundary in one direction before the other. Those are different physical situations, and the difference is exactly the difference between one curvature channel and two.

## 12. Conventions that bite, one line each

1. **The fermion's two spellings.** The flat density writes $i\mathbf{g}_{\mu}D_{\mu}$; the frame version writes $-i\sum\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}$. Same operator, one with the signature inside the gammas and one with the weight explicit. Declared once, used consistently.
2. **The scalar's normalisation and sign.** The flat density writes $+\sum_{\mu}(D_{\mu}H)^{\dagger}(D_{\mu}H)$; the frame version writes $-\tfrac12\sum G(D H)^{\dagger}(D H)$. The two differ by the signature convention and by a normalisation. All physical ratios quoted here — $m_{h}^{2}/M_{W}^{2}$, $R_{c}/v^{2}$, the trace's coefficient structure — are independent of that choice, because they are ratios of quadratic quantities.
3. **The $4$ in $-4V$.** It is $\dim M=4$, not the number of components of the doublet. The trace of a stress is a four-dimensional trace, and the potential's coefficient is four for that reason alone.
4. **The two gauges.** §4.6. The tree-level density is unitary gauge; the one-loop determinant uses Goldstones and ghosts. Do not mix them in one display.
5. **$\xi$'s sign.** $v^{2}(R)=v^{2}-\xi R/\lambda$ means positive $\xi$ restores the symmetry at positive curvature. The sign is a convention on $R$ and on the signature, and it should be fixed together with the signature, not separately.
6. **What is not here.** The spin connection's own equation is not derived in the corpus; the functional whose frame variation is $\mathcal G_{\imath\jmath}$ is absent; and the value of $\xi$ is not supplied. Those three are the open items, and none of them changes the block-by-block transcription above.

## Summary

The Standard Model density on a frame is the flat density under three substitutions — $\digamma_{\mathrm{met}}\to G_{\imath\jmath}$, $\partial\to D$ with $\vec\Gamma_{\imath}$ in the fermion's derivative and nowhere else, $1\to\sqrt{|g|}$ — plus an Einstein–Hilbert term that the substitutions do not produce and cannot.

The gauge block gets two $G$'s and no Christoffel symbol, because its curvature is a two-form and the antisymmetrised derivative kills the connection. The fermion block is the only one whose operator changes shape, and it is the only place ordinary general relativity needs an object this framework already has. The scalar block gets one $G$ per derivative and no spin connection, and its potential does not change at all — which is why the tree-level masses are frame-independent. The Yukawa block and the topological block do not change at all: one for lack of a derivative, the other for lack of a metric.

The rule produces no curvature term, so the Standard Model's gravitational freedom is one number at dimension four, $\xi$, plus two suppressed couplings and the two curvature squares. That number is not determined by the content, cannot be argued away, and changes the local stress by half its magnitude while leaving every total charge fixed. At $\xi=1/6$ the trace stops measuring the field's motion and reports the potential's scale violation instead, and $1/6$ is also the fixed point of $\xi$'s running.

At one loop the vacuum moves, $v^{2}(R)=v^{2}-\xi R/\lambda$, every mass follows it, and no ratio moves; the symmetry is restored at $R_{c}=\lambda v^{2}/\xi$, which is unreachable today and past the linearisation during inflation. The vacuum energy is measured, unexplained, and cutoff-dependent — the one place where the prescription fails quantitatively rather than interpretively.
