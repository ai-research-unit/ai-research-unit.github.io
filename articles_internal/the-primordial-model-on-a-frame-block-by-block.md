# Internal Note: The Primordial Model on a Frame, Block by Block

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## What this note does

It takes the complete Lagrangian density of the primordial model — the five blocks above $M_{\mathrm{VR}}$ — and puts each block on a curved frame, one at a time. For every component it states three things in this order: **what the block is in flat space**, **what it is on a frame**, and **what changed and why**. Then it collects the assembled action, the source, the trace, the vacuum, and the one-loop shift.

The companion note does the same for the Standard Model below $M_{\mathrm{VR}}$. The two are laid out identically so they can be read side by side, and the differences between them are §11.

## 1. The rule, and what it is not

Putting a density on a frame is four moves.

**Measure.** $d^{4}x\mapsto\sqrt{|g|}\,d^{4}x$. One factor, once, multiplying the whole bracket. The frame's determinant *is* $\sqrt{|g|}$, so there is no second measure coming from the fermion.

**Contraction.** Every contraction written with $\digamma_{\mathrm{met}}=\mathrm{diag}(-1,1,1,1)$ becomes a contraction with $G_{\imath\jmath}$, the inverse of the Gram matrix $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$ of the frame.

**Derivative.** A gauge-charged derivative keeps its gauge connection and, if the field is also a spinor, gains the spin connection. Nothing else is added.

**Gravity's own term.** $S_{\mathrm{grav}}=\frac{c^{4}}{16\pi G}\int d^{4}x\sqrt{|g|}\,R$, with $R$ the scalar curvature of the Gram metric.

The fourth move is not part of minimal coupling, and the distinction matters for everything below. Minimal coupling is a rule for matter: it says how to place a matter Lagrangian on a frame that is given. It says nothing about the frame's own dynamics. The Einstein–Hilbert term is added because the frame is now a dynamical variable, and its coefficient is fixed by Newton's constant and by nothing in the matter sector. A reader who merges the four moves into one sentence will conclude that minimal coupling predicts gravity, and it does not.

Two further facts about the rule, both used below.

*It is a rule for derivatives, so it is applied block by block.* A block of the density is classified by its spin, and spin is exactly what decides how a frame enters. So the procedure is not one operation performed on a sum; it is five operations, one per block, each forced by the block's derivative count and by whether its field is a Lorentz scalar, vector or spinor. The forcing recipe has three questions. How many derivatives? That is the number of inverse Gram matrices, with two exceptions noted where they occur. Is the field a scalar, a vector or a spinor? That decides whether a spin connection appears. Is there a metric in the expression at all? That decides whether the block changes at all.

*The rule never produces a curvature coupling.* A term like $\xi R\operatorname{tr}\Xi^{2}$ contains no derivative of the field and no first derivative of the metric. There is nothing in it for the rule to act on. So the frame version of the theory is the five blocks as the rule transforms them, **plus** a set of curvature terms the rule neither produces nor forbids — and every free coefficient of the theory is in that second set, not in the blocks.

## 2. The content, and the two derivatives

Fifteen connections $A_{a,\imath}$, $a=1,\dots,15$, in the adjoint of $\mathrm{SU}(4)$, one coupling $g_{4}$; eight Weyl fields $\xi_{f}$, $f=1,\dots,8$, four in the $\mathbf 4$ and four in the $\bar{\mathbf 4}$; and one Hermitian $4\times4$ matrix $\Xi$ with sixteen real components, transforming as $\Xi\mapsto U\Xi U^{\dagger}$.

Two covariant derivatives, and they are not the same operator:

$$
D_{\imath}\xi_{f}=\Big(\partial_{\imath}-ig_{4}A_{a,\imath}t_{a}\Big)\xi_{f},
\qquad
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_{4}A_{a,\imath}\big[t_{a},\Xi\big].
$$

On a frame the fermion's derivative gains $\vec\Gamma_{\imath}$, the spin connection; the scalar's does not, and §4.3 says why. The commutator is the single fact this note turns on: a commutator is a derivation, and a derivation annihilates the identity, $[t_{a},\mathbb 1]=0$. So the trace direction of $\Xi$ is not merely unmixed with the other fifteen — it is annihilated by the entire gauge sector.

## 3. The answer, on one page

| block | flat | on a frame |
|---|---|---|
| $\mathcal L_{1}$ | $-\tfrac14\sum_{a}\sum_{\imath\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ | $-\tfrac14\sum_{a}\sum_{\imath\jmath mn}G_{\imath m}G_{\jmath n}F_{a,\imath\jmath}F_{a,mn}$ |
| $\mathcal L_{1/2}$ | $\sum_{f}\bar\xi_{f}\bigl(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\bigr)\xi_{f}$ | same shape, $D_{\imath}\to D_{\imath}+\vec\Gamma_{\imath}$, $\mathbf{g}_{\imath}$ read off the frame |
| $\mathcal L_{0}$, kinetic | $\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)$ | $-\tfrac12\sum_{\imath\jmath}G_{\imath\jmath}\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\jmath}\Xi)$ |
| $\mathcal L_{0}$, potential | $V(\Xi)$, six coefficients | unchanged |
| $\mathcal L_{1/2\otimes0}$ | $\sum y\,\bar\xi\Xi_{0}\xi+y'(\operatorname{tr}\Xi)\bar\xi\xi+\text{h.c.}$ | unchanged |
| $\mathcal L_{1,\mathrm{top}}$ | $\theta_{4}\frac{g_{4}^{2}}{16\pi^{2}}\sum\varepsilon\varepsilon\varepsilon\varepsilon\,\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda}$ | unchanged |
| $\mathcal L_{\mathrm{gf}}$ | $-\frac{1}{2\zeta}\sum_{a}(\partial_{\imath}A_{a,\imath})^{2}$ | $-\frac{1}{2\zeta}\sum_{a}\bigl(\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}A_{a,\imath}\bigr)^{2}$ |
| curvature | absent | $\xi_{1}R\operatorname{tr}\Xi^{2}+\xi_{2}R(\operatorname{tr}\Xi)^{2}+\xi_{R}R\operatorname{tr}\Xi+R\bar\xi\xi+RF^{2}+R^{2}+R_{\imath\jmath}R^{\imath\jmath}+\Lambda$ |

Three rows do not change at all, and the reason is the same in all three: no derivative to transform. One row is the only one whose operator changes shape. One row is added by the frame and is not a block. The rest are the same expression with $G$ written where $\digamma_{\mathrm{met}}$ was.

The count is also the check. Two $G$'s for the curvature, because it is a two-form. One $G$ per derivative for the scalar. None for the Yukawa, none for the topological block, none for the potential.

## 4. The blocks, one at a time

### 4.1 $\mathcal L_{1}$ — the gauge block

**Flat.**

$$
\mathcal L_{1}=-\tfrac14\sum_{a=1}^{15}\sum_{\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath},
\qquad
F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}+g_{4}f_{abc}A_{b,\imath}A_{c,\jmath}.
$$

**On a frame.**

$$
\mathcal L_{1}=-\tfrac14\sum_{a=1}^{15}\sum_{\imath\jmath mn}G_{\imath m}G_{\jmath n}F_{a,\imath\jmath}F_{a,mn}.
$$

**What changed.** Two inverse Gram matrices. The curvature's own expression is identical to the flat one — and that is the content of the next paragraph.

**Why.** $F$ is a two-form: its two frame indices are independent, so each is contracted by the metric, hence two $G$'s. And because it is built from an *antisymmetrised* derivative, the spacetime connection cancels inside it. Explicitly, $\nabla_{\imath}A_{\jmath}=\partial_{\imath}A_{\jmath}-\Gamma^{\lambda}_{\ \imath\jmath}A_{\lambda}$, so

$$
\nabla_{\imath}A_{\jmath}-\nabla_{\jmath}A_{\imath}
=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-\big(\Gamma^{\lambda}_{\ \imath\jmath}-\Gamma^{\lambda}_{\ \jmath\imath}\big)A_{\lambda},
$$

and the bracket vanishes because the connection is torsion-free. So the field strength computed with $\nabla$ equals the one computed with $\partial$, and the gauge block never sees a Christoffel symbol and never sees the spin connection. **The sector with the largest field content is the cheapest one to put on a frame.**

**On the source.** Because the block contains $g$ twice explicitly, its source is not proportional to itself: $\Theta^{(A)}_{\imath\jmath}=F_{a,\imath n}F_{a,\jmath}{}^{n}-\tfrac14g_{\imath\jmath}F_{a}^{2}$, summed over the fifteen. Its trace is zero identically in four dimensions, because the Yang–Mills action is conformally invariant there — an off-shell statement, not an on-shell one.

### 4.2 $\mathcal L_{1/2}$ — the fermion block

**Flat.**

$$
\mathcal L_{1/2}=\sum_{f=1}^{8}\bar\xi_{f}\Big(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\Big)\xi_{f},
\qquad
D_{\imath}\xi_{f}=\Big(\partial_{\imath}-ig_{4}A_{a,\imath}t_{a}\Big)\xi_{f}.
$$

**On a frame.**

$$
\mathcal L_{1/2}=\sum_{f=1}^{8}\bar\xi_{f}\Big(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\Big)\xi_{f},
\qquad
D_{\imath}\xi_{f}=\Big(\partial_{\imath}+\vec\Gamma_{\imath}-ig_{4}A_{a,\imath}t_{a}\Big)\xi_{f},
$$

with $\mathbf{g}_{\imath}$ satisfying $\{\mathbf{g}_{\imath},\mathbf{g}_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}$.

**What changed.** The operator is written identically; what changes is that $\mathbf{g}_{\imath}$ is no longer a fixed set of matrices but a function of the frame, and the derivative gains $\vec\Gamma_{\imath}$.

**Why this block and no other.** A spinor is a representation of the local Lorentz group, so when the frame rotates from point to point its components change and the derivative must be corrected. A metric cannot do the correction, because there is no invariant way to contract a derivative with $g_{\imath\jmath}$ alone. Ordinary general relativity therefore introduces a vierbein $e^{a}_{\ \imath}$ by hand, gives it a spin connection $\omega_{\imath}^{\ ab}$, and then proves by the tetrad postulate that the pair carries no information beyond the metric. Here the frame $\tilde E_{\Phi,\imath}$ is the primitive and $g_{\imath\jmath}$ is its Gram matrix, so the object GR bolts on is where the construction started. That is this framework's one structural advantage in the section, and it is a statement about this row of the table and no other.

The two connections commute, and that is the precise content of blindness. $\vec\Gamma_{\imath}$ is valued in the six-dimensional Lie subspace of $\mathbb B$ and $A_{a,\imath}t_{a}$ in the internal algebra; they act on different tensor factors, so the sum is well defined and the order does not matter. Gravity does not ignore $\mathrm{SU}(4)$; it acts on the other factor.

**On the source.** This is the only block with an intrinsic dependence on the frame, so its source is the canonical one plus a Belinfante term, and the antisymmetric part of the canonical one is a total divergence carrying no charge. The fermions are massless above $M_{\mathrm{VR}}$, so their trace vanishes on shell.

### 4.3 $\mathcal L_{0}$ — the scalar block

This is the block where a factor is most often lost, so it is worth doing slowly. Separate kinetic term from potential: the frame treats them completely differently.

**Flat, kinetic.**

$$
\mathcal L_{0}^{\mathrm{kin}}=\operatorname{tr}\big(D_{\imath}\Xi\big)^{\dagger}\big(D_{\imath}\Xi\big),
\qquad
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_{4}A_{a,\imath}\big[t_{a},\Xi\big].
$$

**On a frame, kinetic.**

$$
\mathcal L_{0}^{\mathrm{kin}}=-\tfrac12\sum_{\imath\jmath}G_{\imath\jmath}\operatorname{tr}\big(D_{\imath}\Xi\big)^{\dagger}\big(D_{\jmath}\Xi\big).
$$

**What changed.** The inverse Gram matrix, one per kinetic term — and nothing else. In particular **no spin connection**: $\Xi$ is a Lorentz scalar and does not transform under a local Lorentz rotation. Writing $\vec\Gamma_{\imath}$ into $D_{\imath}\Xi$ is the standard error in this subject, and it is invisible only in an orthonormal frame, where the connection vanishes.

**Why one $G$.** The kinetic term is a quadratic form in the gradient, and a quadratic form needs a matrix. On a frame that matrix is the inverse Gram matrix: this is "the metric measures the length of a gradient", written once. The counting rule is exact — the number of $G$'s is the number of derivatives — with the two exceptions already met: the curvature's antisymmetrised pair, which needs no connection, and the spinor's, where the contraction is done by the basis operators.

**Where the $\tfrac12$ and the sign come from.** The flat display above is the density article's, and it carries no $\tfrac12$ and no $\varepsilon_{\imath}$; the frame display is the minimal-coupling article's, and it carries both. They are two normalisations of one object, and the canonical one is the second: for a single real component the Minkowski kinetic term is $-\tfrac12\sum_{\imath}\varepsilon_{\imath}(\partial_{\imath}\phi)^{2}$, and the $\varepsilon_{\imath}$ is what makes the time-derivative term positive in energy. Every number in this note uses the second. The first differs from it by the overall sign of the Lagrangian — equivalently, by the sign convention for the stress tensor — and by the factor $\tfrac12$. The overall sign changes no equation of motion and cancels in every ratio of quadratic quantities; what it does change is the sign of the trace's gradient term, which is why the two traces are printed with opposite signs. §12 says which is used where.

**Flat, potential.**

$$
V(\Xi)=\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_{s}\big(\operatorname{tr}\Xi\big)^{2}
+\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\big(\operatorname{tr}\Xi^{2}\big)^{2}
+\lambda_{3}\big(\operatorname{tr}\Xi\big)^{2}\operatorname{tr}\Xi^{2}
+\lambda_{4}\big(\operatorname{tr}\Xi\big)^{4}.
$$

**On a frame, potential.** Identical.

**Why the potential cannot change.** It has no derivatives. It is a function of the field at a point, evaluated at that point, and a frame cannot change the value of a function at a point. The potential is multiplied by $\sqrt{|g|}$ like everything else, and by nothing else. Six coefficients in, six coefficients out, the same six.

This is not a small remark. It means every scalar mass the potential defines is frame-independent **at tree level**. The one-loop result — that on a frame those mass parameters become functions of the curvature — is a quantum statement with no classical counterpart. A reader who expects a tree-level mass shift has mistaken an added curvature coupling (§5) for a modification of the potential.

**Why the six-coefficient shape survives.** A Hermitian $4\times4$ carries eleven polynomial invariants at degree four or below, where a doublet carries two. Six are written as the potential, two quadratics and four quartics, and the reason the count is six and not two is a property of the matrix under conjugation — untouched by the frame. The frame changes the geometry of the derivative, never the algebra of the invariants.

**The commutator, and the singlet's status.** $\Xi$ carries one line label up and one down, so the group acts by conjugation. The commutator is a derivation and annihilates the identity, so the trace direction has no gauge coupling at all: its only couplings are the frame's, the potential's ($\mu_{s}$, $\lambda_{3}$, $\lambda_{4}$) and the trace Yukawa $y'$. The count of the content is sixteen and not fifteen for the same reason: a generator is traceless because the algebra removes the trace, but a field is not a generator.

**On the source.** $\Theta^{(\Xi)}_{\imath\jmath}=\operatorname{tr}(\partial_{\imath}\Xi\,\partial_{\jmath}\Xi)+g_{\imath\jmath}\mathcal L_{\Xi}$. Restricted to the trace direction — writing $\Xi=\tfrac{\sigma}{2}\mathbb 1+\Xi_{0}$, so $\operatorname{tr}\Xi=2\sigma$ and $\operatorname{tr}\Xi^{2}=\sigma^{2}+\operatorname{tr}\Xi_{0}^{2}$ — it is the source of a single real scalar on a frame with no gauge dressing left in it, so every statement the scalar-sector article proves applies verbatim.

### 4.4 $\mathcal L_{1/2\otimes0}$ — the Yukawa block

**Flat.**

$$
\mathcal L_{1/2\otimes0}=\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}\Xi_{0}\xi_{\beta}
+y'_{\alpha\beta}\big(\operatorname{tr}\Xi\big)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.},
\qquad
\Xi_{0}=\Xi-\tfrac14\big(\operatorname{tr}\Xi\big)\mathbb 1.
$$

**On a frame.** Identical.

**Why nothing changes, and the three consequences.** There is no derivative: it is a pointwise product of three fields. So (i) it enters the source only through the measure, $\Theta^{(y)}_{\imath\jmath}=g_{\imath\jmath}\mathcal L_{\mathrm{Yuk}}$; (ii) it contributes no derivative part to the trace, so the trace's $(6\xi-1)(\partial\Xi)^{2}$ structure is the scalar block's alone; and (iii) every fermion mass in the theory is either such a coupling or a potential term, and neither sees a derivative — which is why the fermion masses are invisible to the frame at dimension four.

The last point is what makes the one-loop story work. On a frame the *scalar* masses shift by $\xi R$ and the fermion masses do not, and the asymmetry is not an accident of the calculation: $\bar\xi\xi R$ has dimension five, so the fermion has no renormalisable curvature coupling at all.

**One structure worth naming.** The trace Yukawa $y'(\operatorname{tr}\Xi)\bar\xi\xi$ is the only term in the density, outside the potential, that uses the singlet direction — and it is odd in the field. That is why the odd curvature coupling $\xi_{R}R\operatorname{tr}\Xi$ of §5 has a matter-sector partner, and why the naturalness argument for $\xi_{R}$ has to be made on field content rather than on parity.

### 4.5 $\mathcal L_{1,\mathrm{top}}$ — the topological block

**Flat and on a frame, identical.**

$$
\mathcal L_{1,\mathrm{top}}=\theta_{4}\,\frac{g_{4}^{2}}{16\pi^{2}}
\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\,
\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda}.
$$

**Why nothing changes.** The block contains no metric. The antisymmetric symbol is a density of weight one, so its factor of $\sqrt{|g|}$ cancels against the measure, and what is left is the algebra trace and the curvature. So it is not merely a total derivative on a frame — it is **frame-invariant**. Its variation with respect to $\tilde E_{\Phi,\imath}$ vanishes identically, so it contributes nothing to the source and nothing to the trace at any order. The usual statement, "a total derivative, so no vertex and no classical source", is weaker than the correct one, which is that the frame cannot see the block at all.

### 4.6 The two gauge rows

**Flat.**

$$
\mathcal L_{\mathrm{gf}}=-\frac{1}{2\zeta}\sum_{a}\big(\partial_{\imath}A_{a,\imath}\big)^{2},
\qquad
\mathcal L_{\mathrm{gh}}=-\sum_{a}\partial_{\imath}\bar c_{a}\,D_{\imath}c_{a}.
$$

**On a frame.**

$$
\mathcal L_{\mathrm{gf}}=-\frac{1}{2\zeta}\sum_{a}\Big(\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}A_{a,\imath}\Big)^{2},
\qquad
\mathcal L_{\mathrm{gh}}=-\sum_{a}\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\big(\bar c_{a}D_{\imath}c_{a}\big).
$$

**What changed.** The weight, and in the ghost the position of the derivative. There is no inverse Gram matrix to write, because the fixing uses the divergence $\partial_{\imath}A_{a,\imath}$ — a scalar — rather than a contracted gradient. The ghost is a complex scalar with the wrong statistics, so on a frame it behaves like $\mathcal L_{0}$: one weight per derivative, no spin connection.

**Why they exist above $M_{\mathrm{VR}}$.** There is no vacuum to supply unitary gauge above the restructuring, so a representative must be chosen and paid for; the fifteen ghosts and the parameter $\zeta$ are the price. They are written and are not counted: the census counts eleven physical rows, and these two lie outside it.

## 5. The three curvature channels — what the rule cannot supply

The rule generates every row of §4 and no term containing $R$. At dimension four or below the content admits exactly three scalar–curvature couplings:

$$
\xi_{1}R\operatorname{tr}\Xi^{2},
\qquad
\xi_{2}R\big(\operatorname{tr}\Xi\big)^{2},
\qquad
\xi_{R}R\operatorname{tr}\Xi .
$$

**Why three and not the Standard Model's one.** The invariants of a Hermitian matrix under conjugation are generated by $\operatorname{tr}\Xi^{k}$, and $\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{2}$ are different contractions of four indices — the same distinction the potential makes between $\lambda_{1}\operatorname{tr}\Xi^{4}$ and $\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}$. A doublet has one invariant, $H^{\dagger}H$; a matrix has two. The third exists only because $\operatorname{tr}\Xi$ is a gauge singlet: $R\Xi_{\mathrm{Hig}}$ is not invariant for a doublet, while $R\operatorname{tr}\Xi$ is.

**Why the third is unlike the other two.** $\operatorname{tr}\Xi$ has dimension one, so $\xi_{R}$ has dimension one and the term is *relevant*: its effect grows towards the infrared. The two even channels are marginal, $R\bar\xi\xi$ is irrelevant and $RF^{2}$ more so. So $\xi_{R}R\operatorname{tr}\Xi$ is the only relevant matter–curvature coupling in the corpus, and the only one whose size is set by an environment scale — $\xi_{R}\sim M_{\mathrm{VR}}$ turns the shift into $R/M_{\mathrm{VR}}$.

**Why it is a tadpole, and why the group survives it.** Being odd in the field, it is a linear source in the stationarity condition. At $\Xi=0$ the gradient of $V+\xi_{R}R\operatorname{tr}\Xi$ is $\xi_{R}R\,\mathbb 1$, which is not zero unless $\xi_{R}=0$. So the symmetric point stops being stationary and the vacuum moves along the singlet to

$$
\langle\operatorname{tr}\Xi\rangle=-\frac{2\xi_{R}R}{\mu_{\Xi}+4\mu_{s}} .
$$

The displacement is along the identity, which commutes with all fifteen generators, so the stabiliser of the shifted vacuum is the whole of $\mathfrak{su}(4)$: no generator is broken, no direction is eaten, and the fifteen stay massless. That is what makes the term survivable, and it is a direct consequence of the commutator fact of §4.3.

What it costs is the *reason* the phase was exact. The matter sector's claim — with $\mu_{\Xi}>0$, $\mu_{s}>0$ and a bounded quartic the minimum is at $\Xi=0$ — becomes, on a frame, a claim that holds only at $\xi_{R}=0$: the symmetric minimum is a region in the matter couplings and a single point in the gravitational one.

**Why none of the three can be derived.** Each is $R$ — a function of the metric and its second derivatives — multiplied by a function of the field. There is no field derivative and no first metric derivative for the rule to act on. The rule is silent about $\xi_{1},\xi_{2},\xi_{R}$ in exactly the way it is silent about $\Lambda$, $1/G$ and the curvature squares.

## 6. The assembled action

Taking the canonical $-\tfrac12$ for the scalar kinetic term (§4.3), the primordial action on a frame is

$$
\boxed{
\begin{aligned}
S_{\uparrow}=\int d^{4}x\,\sqrt{|g|}\Big[&\frac{c^{4}}{16\pi G}\big(R-2\Lambda\big)+\alpha_{1}R^{2}+\alpha_{2}R_{\imath\jmath}R^{\imath\jmath}\\
&+\mathcal L_{1}+\mathcal L_{1/2}+\mathcal L_{0}+\mathcal L_{1/2\otimes0}+\mathcal L_{1,\mathrm{top}}+\mathcal L_{\mathrm{curv}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}\Big],
\end{aligned}}
$$

with

$$
\begin{aligned}
\mathcal L_{1}&=-\tfrac14\sum_{a=1}^{15}\sum_{\imath\jmath mn}G_{\imath m}G_{\jmath n}F_{a,\imath\jmath}F_{a,mn},\\
\mathcal L_{1/2}&=\sum_{f=1}^{8}\bar\xi_{f}\Big(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\Big)\xi_{f},
\qquad
D_{\imath}=\partial_{\imath}+\vec\Gamma_{\imath}-ig_{4}A_{a,\imath}t_{a},\\
\mathcal L_{0}&=-\tfrac12\sum_{\imath\jmath}G_{\imath\jmath}\operatorname{tr}\big(D_{\imath}\Xi\big)^{\dagger}\big(D_{\jmath}\Xi\big)-V(\Xi),\\
\mathcal L_{1/2\otimes0}&=y_{\alpha\beta}\,\bar\xi_{\alpha}\Xi_{0}\xi_{\beta}
+y'_{\alpha\beta}\big(\operatorname{tr}\Xi\big)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.},\\
\mathcal L_{1,\mathrm{top}}&=\theta_{4}\,\frac{g_{4}^{2}}{16\pi^{2}}\sum_{\imath\jmath\kappa\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda},\\
\mathcal L_{\mathrm{curv}}&=\xi_{1}R\operatorname{tr}\Xi^{2}+\xi_{2}R\big(\operatorname{tr}\Xi\big)^{2}+\xi_{R}R\operatorname{tr}\Xi
+\frac{c_{5}}{M_{\mathrm{VR}}}R\,\bar\xi\xi+\frac{c_{6}}{M_{\mathrm{VR}}^{2}}R\,F^{2},\\
\mathcal L_{\mathrm{gf}}&=-\frac{1}{2\zeta}\sum_{a}\Big(\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}A_{a,\imath}\Big)^{2},
\qquad
\mathcal L_{\mathrm{gh}}=-\sum_{a}\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\big(\bar c_{a}D_{\imath}c_{a}\big).
\end{aligned}
$$

**What is in each line, and what the frame contributed to it.** The first line is gravity's own: Einstein–Hilbert, the cosmological constant, and the two curvature squares that the corpus's domain suppresses by $(E/M_{\mathrm{VR}})^{2}$. The frame contributed all of it; the rule contributed none of it. The next five lines are the five blocks with the substitutions of §4 — two $G$'s, one $G$ per derivative, a spin connection in one place, a measure in all, and no change at all in the last two. The sixth is the curvature ledger of §5: three scalar channels, one of them relevant, plus the two suppressed ones for the other sectors. The last two are gauge-fixing and ghosts, which are bookkeeping and not physics.

**Counted.** Ten matter constants from eleven flat rows ($g_{4}$; $\mu_{\Xi},\mu_{s}$; four $\lambda$; $y,y'$), plus the three $\xi$'s and the two higher-dimension curvature couplings, plus $\Lambda$, $1/G$, $\alpha_{1}$ and $\alpha_{2}$. The flat census's "nineteen candidates, eleven written" and the frame ledger's "nine additions" are different lists that happen to meet at similar numbers; they are not to be identified.

## 7. The source, summed over the content

The source is defined by varying the matter action at fixed fields:

$$
\delta S_{\mathrm{matter}}=\int d^{4}x\,\sqrt{|g|}\,\Theta_{\imath\jmath}\,\big\langle\delta\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\big\rangle_{\natural},
\qquad
\Theta_{\imath\jmath}=G_{\imath\jmath}\mathcal L+2\frac{\partial\mathcal L}{\partial g_{\imath\jmath}} .
$$

The two terms are worth reading as physics rather than as a formula. The first is the measure's variation: when the frame changes, the volume element changes, and the change is proportional to the block's own value. The second is the explicit dependence: how much the block's written expression contains $g_{\imath\jmath}$. A block with no metric in it therefore has a source proportional to itself, or none — and that single observation sorts the whole density.

| block | explicit $g$? | source |
|---|---|---|
| $\mathcal L_{1}$ | yes, twice | $F_{a,\imath n}F_{a,\jmath}{}^{n}-\tfrac14g_{\imath\jmath}F_{a}^{2}$ |
| $\mathcal L_{1/2}$ | through $\mathbf{g}_{\imath}$ and $\vec\Gamma_{\imath}$ | canonical $+$ Belinfante |
| $\mathcal L_{0}$ | once per derivative | $\operatorname{tr}(\partial_{\imath}\Xi\,\partial_{\jmath}\Xi)+g_{\imath\jmath}\mathcal L_{0}$ |
| $\mathcal L_{1/2\otimes0}$ | no | $g_{\imath\jmath}\mathcal L_{1/2\otimes0}$ |
| $\mathcal L_{1,\mathrm{top}}$ | no | $0$ |

Summed over the content the source is thirty-nine copies of three expressions: fifteen of the Maxwell form, eight of the fermion form, sixteen of the scalar form. **The number is not the census's eleven written rows, nor its nineteen candidates**, which count distinct invariant terms rather than copies of a source. The two are different objects and are not to be added.

Two structural facts about the sum. It is blind: no term depends on $a$, $f$ or a component label, so the source of a gauge multiplet is one expression times the multiplet's dimension. And it needs no conservation postulate — the identity above is off shell, so the source is defined before any dynamics of the frame is known.

## 8. The trace, and why only the scalar block has one

Contract the source with $G^{\imath\jmath}$ and sum. In four dimensions:

- $\mathcal L_{1}$: zero identically. A massless vector's stress is traceless off shell, because the Yang–Mills action is conformally invariant in four dimensions.
- $\mathcal L_{1/2}$: zero on shell for a massless fermion, for the same reason. The fermions are massless above $M_{\mathrm{VR}}$.
- $\mathcal L_{1/2\otimes0}$: proportional to $\mathcal L$ itself, and it vanishes at the primordial vacuum where the Yukawa expectation is zero.
- $\mathcal L_{1,\mathrm{top}}$: zero identically.
- $\mathcal L_{0}$: the only survivor.

So the entire classical trace of the primordial content is the scalar block's:

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\Big|_{\text{classical}}
=\sum_{i=1}^{16}\Big[\big(6\xi_{\mathrm{eff},i}-1\big)\big(\partial\Xi_{i}\big)^{2}+6\xi_{\mathrm{eff},i}\,\Xi_{i}\,\Box\Xi_{i}\Big]-4V(\Xi),
$$

with $\xi_{\mathrm{eff}}=\xi_{1}+4\xi_{2}$ on the singlet and $\xi_{1}$ on each of the fifteen traceless directions, and with $\Xi=\sum_{i}\Xi_{i}T_{i}$ in a basis where $\operatorname{tr}(T_{i}T_{j})=\delta_{ij}$ and $T_{0}=\tfrac12\mathbb 1$.

**Where the $6\xi-1$ comes from, once.** The improvement contributes $\xi(\digamma_{\mathrm{met},\imath\jmath}\Box-\partial_{\imath}\partial_{\jmath})\Xi^{2}$ to the stress. In four dimensions the trace of $(\digamma_{\mathrm{met},\imath\jmath}\Box-\partial_{\imath}\partial_{\jmath})$ is $3\Box$, and $3\Box\phi^{2}=6\phi\Box\phi+6(\partial\phi)^{2}$. That $6$ combines with the $-1$ of the unimproved scalar trace to give $6\xi-1$ on the gradient, and the $6\xi\Xi\Box\Xi$ is what remains of the improvement after the trace.

**What the trace measures at $\xi_{\mathrm{eff}}=1/6$.** The gradient term drops out and, using the equation of motion $\Box\Xi_{i}=\partial V/\partial\Xi_{i}$,

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\Big|_{\text{on shell},\ \xi=\mathrm{conf}}=\sum_{i}\Xi_{i}\frac{\partial V}{\partial\Xi_{i}}-4V,
$$

which is the potential's response to a rescaling of the field. For a pure quartic it is zero; for a quadratic it is $-2V$, that is $-m^{2}\Xi_{i}^{2}$ per direction. So the correct statement is **not** "the trace vanishes at the conformal coupling" — that is the massless quartic special case — but "at the conformal coupling the trace stops measuring the field's motion and measures only the potential's departure from scale invariance". The sixteen masses are inside $-4V$; writing them as a third term would count them twice.

**Why the conformal condition is a point and not a line.** The two even channels are independent functionals, and the map from coefficients to physical couplings,

$$
(\xi_{1},\xi_{2})\longmapsto\big(\xi_{\mathrm{eff,singlet}},\,\xi_{\mathrm{eff,traceless}}\big)=\big(\xi_{1}+4\xi_{2},\ \xi_{1}\big),
$$

has determinant $-4$ and is invertible. Requiring both directions conformal gives the single point $(\xi_{1},\xi_{2})=(1/6,0)$. The invertibility is exactly the statement that $\operatorname{tr}\Xi^{2}$ retains a traceless piece; a content with a singlet alone would give two multiples of the same functional and a line of solutions.

**The factor four, which is the thing readers move.** $\dim M=4$ gives the $4\mathcal L$ in the trace. $\operatorname{tr}\mathbb 1_{4}=4$ gives the $4\mu_{s}$, the $\xi_{1}+4\xi_{2}$, and $(\operatorname{tr}\Xi)^{2}=4\sigma^{2}$. They are different objects that happen to share a numeral. The consequence is that a value of $\xi$ means nothing without its invariant: $(\operatorname{tr}\Xi)^{2}$ weights the singlet four times over, so $\xi_{2}=1/24$ is the same physical coupling as $\xi_{1}=1/6$, and the local redistribution of the stress is $0.50$ at one and $1.98$ at the other.

**Conservation, on a frame.** The corpus derives the conservation laws from the vanishing of an *ordinary* divergence: $\sum_{\imath}\partial_{\imath}\Theta_{\imath\jmath}=0$ on shell, and likewise for the fifteen currents. On a flat frame the connection is zero and ordinary and covariant divergence coincide, so the identity is the law.

On a curved frame they do not coincide, and the difference is physical. $\partial\cdot\Theta$ is the force density — the exchange of energy and momentum with the gravitational field — and a fluid in hydrostatic balance has a non-zero pressure gradient, which *is* that divergence. It must not vanish, or nothing would fall. $\nabla\cdot\Theta=0$ is the statement that the total force, gravity included, vanishes, and that is the law.

The derivation is Noether's with a *constant* translation: $\partial_{\imath}\zeta=0$ twice. That is a symmetry of the curved matter action only if the frame is constant, which it is not, so the corpus's result is a flat-frame statement. What survives exactly is its value at a point: in Riemann normal coordinates at $p$ the connection vanishes, so $\nabla\cdot\Theta|_{p}=\partial\cdot\Theta|_{p}$, and the identity evaluated there is the covariant law. The gap is the passage from a point to a neighbourhood.

For the fifteen currents the distinction has a sharp edge, and it is the same edge as in §4.3. A non-abelian current already carries a connection term in flat space, inside its covariant derivative; the frame adds the Christoffel symbol on top. The singlet's current — the one whose field is annihilated by $[t_{a},\cdot]$ — is abelian and gains its entire connection term from the frame. So the one direction that the gauge sector cannot see is also the one whose conservation law the frame changes most.

## 9. The vacuum

At $\Xi=0$ with $V(0)=0$ and every other field zero, four of the five blocks vanish and $\mathcal L=0$. Since $\Theta_{\imath\jmath}=G_{\imath\jmath}\mathcal L$ at such a point, the source is zero **identically**: the primordial vacuum carries no classical stress at all.

That is the phase's central claim, and a frame does not touch it: the claim is about $\mathcal L$, and the frame multiplies $\mathcal L$ by $\sqrt{|g|}$. What the frame does touch is the *reason* the minimum sits at the origin, through $\xi_{R}$ (§5). And it changes what "the vacuum energy" means, because above $M_{\mathrm{VR}}$ there is no classical term at all to compare with the quantum one: the whole of $\Lambda$ is the zero-point sum.

Contrast with below $M_{\mathrm{VR}}$, where the Higgs minimum has $V_{\min}<0$ in the unshifted form and the broken vacuum carries $\Theta_{\imath\jmath}=g_{\imath\jmath}V_{\min}$ — a classical source proportional to the depth of the potential. There the same energy can instead be written as a constant in $\Lambda$, so the zero is a bookkeeping choice; here it is not (companion note, §9). The restructuring is the event at which the vacuum acquires a classical source, and the sign flip of $\mu_{\Xi}$ is the switch.

## 10. One loop: the masses become functions

The tree-level potential is frame-independent (§4.3) and the scalar masses are constants. At one loop that stops being true, and the mechanism is one line.

The second variation of $\mathcal L_{0}$ on a constant-curvature background is the flat one plus $\xi_{1}R\operatorname{tr}\Xi^{2}$ and $\xi_{2}R(\operatorname{tr}\Xi)^{2}$. Both are quadratic in the fluctuation and carry no derivative, so on a constant background they are **mass terms**. Hence

$$
m_{15}^{2}(R)=\mu_{\Xi}+\xi_{1}R,
\qquad
m_{1}^{2}(R)=\mu_{\Xi}+4\mu_{s}+\big(\xi_{1}+4\xi_{2}\big)R .
$$

Three things follow, and each is worth a sentence.

*The pair multiplying $R$ is the pair the conformal condition was written in.* The same two combinations that decide whether the classical trace sees the field's motion decide how far the curvature moves the spectrum. Not a coincidence: both statements say how the two channels weight the identity.

*The fermions do not shift.* $\mathcal L_{1/2\otimes0}$ has no curvature coupling at dimension four, so the fermion masses are constants while the scalar masses are functions. That asymmetry is what lets the potential's stability boundary move.

*The symmetric phase acquires two boundaries.* The fifteen go massless at $R_{c}=-\mu_{\Xi}/\xi_{1}$ and the singlet at $R_{s}=-(\mu_{\Xi}+4\mu_{s})/(\xi_{1}+4\xi_{2})$, and the two coincide only on $\mu_{s}\xi_{1}=\mu_{\Xi}\xi_{2}$ — a relation the content is free to break. Which one ends the phase depends on which arrives first. At tree level the odd channel displaced the vacuum and kept the group exact; at one loop the even channels can break it, along the traceless directions, and the breaking is a statement about the curvature rather than about a fine-tuned coupling.

The vacuum energy at one loop is the zero-point sum over the shifted spectrum,

$$
\rho_{\Lambda}^{(1)}=\frac{1}{64\pi^{2}}\Big[15\,\mu_{\Xi}^{2}\Big(\ln\frac{\mu_{\Xi}}{\mu^{2}}-\tfrac32\Big)+\big(\mu_{\Xi}+4\mu_{s}\big)^{2}\Big(\ln\frac{\mu_{\Xi}+4\mu_{s}}{\mu^{2}}-\tfrac32\Big)\Big],
$$

which at $\mu_{\Xi}\sim\mu_{\Xi}+4\mu_{s}\sim M_{\mathrm{VR}}$ is $\frac{1}{64\pi^{2}}M_{\mathrm{VR}}^{4}\approx6.84\times10^{-60}$, some $2.5\times10^{65}$ times the measured density. The curvature-dependent part of the same sum is a running of $1/G$: a term linear in $R$ in the effective action is a correction to $1/G$ and a term quadratic is a correction to the curvature squares. That is why $\Lambda$ and $\xi$ meet — $\Lambda$ is the constant part of a function whose slope is $\xi$'s.

## 11. Where this differs from the Standard Model on a frame

| | primordial, above $M_{\mathrm{VR}}$ | Standard Model, below |
|---|---|---|
| scalar | Hermitian $4\times4$, 16 real | doublet, 4 real |
| gauge derivative of the scalar | commutator, so $[t_{a},\mathbb 1]=0$ | fundamental, nothing annihilated |
| scalar–curvature channels | three, one of them odd | one, $R H^{\dagger}H$ |
| relevant curvature coupling | $\xi_{R}R\operatorname{tr}\Xi$, dimension 3 | none |
| conformal condition | two equations, two coefficients; invertible, so the point $(1/6,0)$ | one equation, one coefficient; the value $1/6$ |
| effect of the odd channel | displaces the vacuum, group stays exact | does not exist |
| fermion masses on a frame | constant | constant |
| scalar masses at one loop | two functions of $R$ | one function, all masses follow $v(R)$ |
| vacuum at tree level | zero stress identically | stress $\propto V_{\min}$ |
| trace at the primordial/broken vacuum | potential alone | potential $+$ QCD anomaly |

The last row is the sharpest thing in the table. Above $M_{\mathrm{VR}}$ the trace of the vacuum stress is the potential's, and the gauge anomaly is a small correction: $b_{0}=34/3$ with $\alpha_{4}(M_{\mathrm{VR}})=0.058$ gives $b_{0}\alpha_{4}/2\pi=0.105$, against QCD's $0.56$ at $3.27\times10^{-20}$. Below, the trace is the anomaly, and that anomaly is where ninety-nine per cent of ordinary mass comes from. The restructuring changes not only the group but the object that gravitates.

## 12. Conventions that bite, one line each

1. **The scalar's normalisation.** The density article writes $\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)$; the minimal-coupling article writes $-\tfrac12\sum G\operatorname{tr}(D\Xi)^{\dagger}(D\Xi)$. The two differ by the overall sign of the Lagrangian and by $\tfrac12$. This note uses the second. The overall sign is the sign convention for the stress tensor: it cancels in every ratio and is the reason the two printed traces have opposite gradient signs. With the canonical normalisation the gradient term is $(6\xi-1)(\partial\Xi)^{2}$, and the one-loop masses are as displayed.
2. **The fermion's sign.** The primordial and Standard Model displays differ by an $i$ in $\mathcal L_{1/2}$. One convention, declared once.
3. **The trace's displayed sign.** One printed version has $-(6\xi-1)(\partial\Xi)^{2}$, the other $+$. With the canonical normalisation of item 1 the sign is $+$, and the one-loop results do not see it because they are quadratic in the field.
4. **Two fours.** $\dim M=4$ and $\operatorname{tr}\mathbb 1_{4}=4$ are not the same object, and moving a four between them produces a factor sixteen.
5. **The measure and the gauge rows.** Both minimal-coupling articles write $\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}$ and neither prints them; §4.6 supplies them, and the weights are the signature's, not the metric's.

## Summary

The primordial density on a frame is the flat density with three substitutions — $\digamma_{\mathrm{met}}\to G_{\imath\jmath}$, $\partial\to D$ with $\vec\Gamma_{\imath}$ in the fermion's derivative and nowhere else, $1\to\sqrt{|g|}$ — plus an Einstein–Hilbert term that the substitutions do not produce.

The gauge block gets two $G$'s and no Christoffel, because its curvature is a two-form. The fermion block is the only one whose operator changes shape, and it is the only place the standard construction needs an object this framework already has. The scalar block gets one $G$ per derivative and no spin connection; its gauge derivative is a commutator, so the trace direction is annihilated and the content counts sixteen. The Yukawa block and the topological block do not change at all — one for lack of a derivative, the other for lack of a metric — and the potential does not change at all, which is why the tree-level masses are frame-independent and the one-loop ones are not.

The rule produces no curvature term, so three scalar–curvature channels are free: two even, which make the conformal condition a single point $(1/6,0)$, and one odd, which is the only relevant matter–curvature coupling in the corpus and which displaces the vacuum along the singlet while leaving $\mathrm{SU}(4)$ exact.

The classical trace is the scalar block's alone, and it is the potential's at the conformal coupling. The vacuum has zero stress identically, which a frame does not alter. At one loop the two scalar masses become $\mu_{\Xi}+\xi_{1}R$ and $\mu_{\Xi}+4\mu_{s}+(\xi_{1}+4\xi_{2})R$, the fermion masses do not move, and the symmetric phase acquires a curvature boundary that it did not have at tree level.
