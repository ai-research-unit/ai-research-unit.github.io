# __Electroweak Symmetry Breaking: the Doublet, the Potential and the Vector-Boson Masses (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** One complex scalar doublet of hypercharge $\tfrac12$ breaks $SU(2)_L\times\mathrm{U}(1)_Y$ to $\mathrm{U}(1)_{\mathrm{em}}$, its four real components becoming one massive scalar and three longitudinal polarisations, and the connections acquire $M_W=\frac{\hat g\,v}{2}$, $M_Z=\frac{\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v}{2}$, $M_\gamma=0$ with $v=8.0456\times10^{-18}$.

**Symbols:** $\omicron_{\mathrm{pot}}=(\omicron_{\mathrm{pot},+},\ \omicron_{\mathrm{pot},0})$ the doublet with components of charge $+1$ and $0$; $Y_{\mathrm{hch}}=\tfrac12$ its hypercharge; $\mu^2$ and $\digamma_{\mathrm{qtc}}>0$ the potential's two parameters; $v$ the vacuum value; $h$ the physical scalar; $W_{a,\imath}$ ($a=1,2,3$) and $B_{\imath}$ the four connections; $g$ and $g_{\mathrm Y}$ their couplings; $\tau_a=\tfrac12\sigma_a$; $T_3$ the third weak isospin; $Q=T_3+Y$ the charge; $\theta_W$ the mixing angle; $M_H$ the scalar mass.

Standing: the mechanism is standard theory, transcribed; the biquaternion framework supplies the abelian version as a construction and reaches the group of the non-abelian version, not the representation.

## The Load-Bearing Ideas

### 1. Three requirements fix the doublet, and the third is usually left implicit

| Requirement | Why | What it excludes |
|---|---|---|
| the vacuum must not be invariant under $SU(2)_L$ | a symmetric vacuum gives no mass to $W_\pm$ | a singlet, which no group can break |
| the vacuum must be invariant under one abelian combination | the photon must stay massless | a vacuum charged under every combination |
| the vacuum must carry $T=\tfrac12$ content | $\rho=1$ at tree level | larger multiplets, which shift $\rho$ |

A triplet can break the group and leave a massless photon, at the price of $\rho\neq1$; the doublet is the smallest multiplet meeting the first two conditions and happens to meet the third. Its hypercharge is not free: it is fixed by the invariance of the Yukawa couplings, from $-Y_{L_L}+Y_{\mathrm{hch}}+Y_{e_R}=0$. A doublet of complex fields is four real fields, $2\times2=4$, with the charges $+1$ for both parts of $\omicron_{\mathrm{pot},+}$ and $0$ for both parts of $\omicron_{\mathrm{pot},0}$.

### 2. The potential, its three-sphere of minima, and the alignment that keeps the photon massless

The renormalisable invariant potential is $V=-\mu^2\omicron_{\mathrm{pot}}^\dagger\omicron_{\mathrm{pot}}+\digamma_{\mathrm{qtc}}(\omicron_{\mathrm{pot}}^\dagger\omicron_{\mathrm{pot}})^2$ with $\digamma_{\mathrm{qtc}}>0$ — only the combination $\omicron_{\mathrm{pot}}^\dagger\omicron_{\mathrm{pot}}$ can appear — and the sign of $\mu^2$ is the difference between a broken and an unbroken vacuum: a negative $\mu^2$ would put the minimum at the origin.

The minima satisfy $\omicron_{\mathrm{pot}}^\dagger\omicron_{\mathrm{pot}}=\frac{v^2}{2}$ with $v^2=\mu^2/\digamma_{\mathrm{qtc}}$, a three-sphere $S^3$ of radius $v/\sqrt2$ — and $S^3$ is the group manifold of $\mathrm{SU}(2)=\mathrm{Spin}(3)$, so the three Goldstones are coordinates on $\mathrm{SU}(2)$ and the count is $3=\dim S^3=\dim\mathrm{SU}(2)=\dim SO(3)$, with the unitary fixing condition the choice of one point.

The vacuum is $\langle\omicron_{\mathrm{pot}}\rangle=\frac{1}{\sqrt2}\binom{0}{v}$, and neither $T_3$ nor $Y_{\mathrm{hch}}$ annihilates it, but their sum does: $Q\langle\omicron_{\mathrm{pot}}\rangle=(T_3+Y)\frac{1}{\sqrt2}\binom{0}{v}=(-\tfrac12+\tfrac12)\langle\omicron_{\mathrm{pot}}\rangle=0$ — that single line is the whole alignment, the electromagnetic group survives and the three generators orthogonal to it do not.

Shifting, $\omicron_{\mathrm{pot}}=\frac{1}{\sqrt2}\binom{0}{v+h}$, gives $V=\frac{M_H^2}{2}h^2+\frac{M_H^2}{2v}h^3+\frac{M_H^2}{8v^2}h^4+\text{const}$ with $M_H^2=2\digamma_{\mathrm{qtc}}v^2$; there is no linear term, and that vanishing is the stationarity condition. The pair $(\mu^2,\digamma_{\mathrm{qtc}})$ and the pair $(v,M_H)$ carry the same information, so the three parameters are two.

What this does not claim: the doublet is a carrier choice and is imported, not derived; the potential, $\digamma_{\mathrm{qtc}}$, $v$ and the normalisation of $\omicron_{\mathrm{pot}}$ are imported with it.

### 3. The covariant derivative at the vacuum gives the mass term, and the third bracket is the whole mechanism

With $D_{\imath}\omicron_{\mathrm{pot}}=\partial_{\imath}\omicron_{\mathrm{pot}}+ig\sum_a\tau_aW_{a,\imath}\omicron_{\mathrm{pot}}+ig_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath}\omicron_{\mathrm{pot}}$, the four actions on the vacuum are $g\tau_1\omicron_{\mathrm{pot},0}=\frac{g}{2}\omicron_{\mathrm{pot},0,\uparrow}$, $g\tau_2\omicron_{\mathrm{pot},0}=\frac{ig}{2}\omicron_{\mathrm{pot},0,\uparrow}$, $g\tau_3\omicron_{\mathrm{pot},0}=-\frac{g}{2}\omicron_{\mathrm{pot},0}$, $g_{\mathrm Y}Y_{\mathrm{hch}}\omicron_{\mathrm{pot},0}=+\frac{g_{\mathrm Y}}{2}\omicron_{\mathrm{pot},0}$.

The kinetic term $-\sum_{\imath}(D_{\imath}\omicron_{\mathrm{pot}})^\dagger(D_{\imath}\omicron_{\mathrm{pot}})$ at the vacuum is a quadratic form in the four connections:

$$
\mathcal{L}_{\mathrm{mass}}=-\frac{v^2}{8}\left[g^2(W_{1,\imath})^2+g^2(W_{2,\imath})^2+(gW_{3,\imath}-g_{\mathrm Y}B_{\imath})^2\right].
$$

The third bracket is the mechanism in one expression: the combination $gW_3-g_{\mathrm Y}B$ is not zero and not one of the original fields, it is a specific linear combination whose orthogonal partner $g_{\mathrm Y}W_3+gB$ is absent — and that absence is the masslessness of the photon. The two charged directions carry the same coefficient because the vacuum is neutral and they are related by the residual $\mathrm{U}(1)_{\mathrm{em}}$; the equality $M_{W_1}=M_{W_2}$ is the residual symmetry and not arithmetic.

### 4. The mass matrix: three non-zero eigenvalues, one structural zero, one mixing angle

In the basis $(W_1,W_2,W_3,B)$ the squared-mass matrix is $\frac{v^2}{4}$ times a block-diagonal matrix with the charged block $g^2\mathrm{I}$ and the neutral block $\binom{\,g^2\ \ -gg_{\mathrm Y}}{-gg_{\mathrm Y}\ \ g_{\mathrm Y}^2}$ — real, symmetric, and block diagonal.

| Eigenvalue | Value | Reading |
|---|---|---|
| charged, twice | $\hat g^2v^2/4=M_W^2$ | $W_\pm=(W_1\mp iW_2)/\sqrt2$ of mass $M_W=\hat g\,v/2$ |
| zero | $M_\gamma^2=0$ | the photon |
| neutral | $M_Z^2=(\hat g^2+\hat g_{\mathrm Y}^2)v^2/4$ | the $Z$ |

The neutral block's trace is $\frac{v^2}{4}(g^2+g_{\mathrm Y}^2)$ and its determinant is $(\frac{v^2}{4})^2[g^2g_{\mathrm Y}^2-(-gg_{\mathrm Y})^2]=0$ identically, for every $g$, $g_{\mathrm Y}$ and $v$: the zero eigenvalue is structural and not a fine-tuning. The eigenvectors give $A_{\imath}=\sin\theta_WW_{3,\imath}+\cos\theta_WB_{\imath}$, $Z_{\imath}=\cos\theta_WW_{3,\imath}-\sin\theta_WB_{\imath}$ with $\tan\theta_W=g_{\mathrm Y}/g$ — the angle is the one that diagonalises the neutral block and is not an independent input.

The trace sum rule $2M_W^2+M_Z^2=\frac{v^2}{4}(3\hat g^2+\hat g_{\mathrm Y}^2)$ holds; checked against the numbers, both sides are $2.2689\times10^{-35}$, so the check is one on the arithmetic and not on the physics. The two masses satisfy $M_Z=M_W/\cos\theta_W$, exact at tree level, so measuring both is measuring the angle; the on-shell value is $1-M_W^2/M_Z^2=0.22305$. The unbroken direction carries $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W=\frac{gg_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}}$, numerically $e=0.03527$ with $g=0.07335$, $g_{\mathrm Y}=0.04022$ (rationalized amplitude couplings $2\sqrt2\pi e=0.3134$, $2\sqrt2\pi g=0.6517$, $2\sqrt2\pi g_{\mathrm Y}=0.3574$), giving $\alpha_u^{-1}=803.934$ at $M_Z$.

### 5. The count balances at twelve, and each component's fate is fixed

Before: four massless connections, $4\times2=8$, plus four real scalar components, $4$ — total $12$. After: photon $2$, three massive vectors $3\times3=9$, physical scalar $h$ $1$ — total $12$. The balance is $12=12$ and is not automatic: exactly three scalar components ceased to be independent and exactly three polarisations were gained, the two events being one event seen from two sides.

The eaten components are the two real parts of $\omicron_{\mathrm{pot},+}$ (the charged Goldstones, longitudinal $W_\pm$) and the imaginary part of $\omicron_{\mathrm{pot},0}$ (the neutral Goldstone, longitudinal $Z$); the fourth, the real part of $\omicron_{\mathrm{pot},0}$ after the shift, is $h$. Four generators minus one surviving gives three broken, and three is the number of eaten components — the Goldstone theorem in its counting form.

The spectrum, with couplings fixed by the masses and not by free constants: $g_{hWW}=2M_W^2/v$, $g_{hZZ}=2M_Z^2/v$, $g_{hhWW}=2M_W^2/v^2=g^2/2$, $g_{hhZZ}=(g^2+g_{\mathrm Y}^2)/2$, $g_{hhh}=3M_H^2/v$, $g_{hhhh}=3M_H^2/v^2$ — the proportionality follows because mass and coupling come from the same term $|D_{\imath}\omicron_{\mathrm{pot}}|^2$ at different orders in $h$.

### 6. The numbers: three routes, one genuine test, and a correction with a name

Route A, from the couplings and the scale: with $\alpha_u^{-1}(M_Z)=803.934$, $\sin^2\theta_W=0.23122$ in the $\overline{\mathrm{MS}}$ scheme and $v=8.0456\times10^{-18}$, $\hat g=2\sqrt2\pi g=0.65174$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}=0.35742$, $\hat e=2\sqrt2\pi e=0.31339$ with corpus charges $g=0.073346$, $g_{\mathrm Y}=0.040224$, $e=\sqrt{\alpha_u}=0.035269$, so $M_W=2.6212\times10^{-18}$ and $M_Z=2.9896\times10^{-18}$ against the measured $2.626\times10^{-18}$ and $2.9797\times10^{-18}$ — the tree $W$ $4.583\times10^{-21}$ low and the tree $Z$ $1.0448\times10^{-20}$ high, in opposite directions within one route.

Route B, from $2\pi\alpha_u$, $G_F$ and $M_Z$: with $M_W=M_Z\cos\theta_W$ and $\sin^2\theta_W\cos^2\theta_W=\frac{\pi2\pi\alpha_u}{\sqrt2G_FM_Z^2}$, taking $2\pi\alpha_u$ at the Z pole gives $0.17901$ on the right, $\sin^2\theta_W=0.23357$ and $M_W=2.6084\times10^{-18}$, which is $1.7963\times10^{-20}$ below the measured $2.626\times10^{-18}$, a gap of $0.68$ per cent. Route C, the same relation with $\alpha_u^{-1}(0)=861.023$: the right side becomes $0.16714$, the quadratic solves to $\sin^2\theta_W=0.21215$ and $M_W=2.6450\times10^{-18}$, $1.8330\times10^{-20}$ *above* the measured value — so the tree prediction moves by $3.6660\times10^{-20}$ and the gap flips sign, and the two numbers bracket the measurement.

The correction has a name and a size: $\delta r=1-\frac{\pi2\pi\alpha_u(0)}{\sqrt2G_FM_W^2\sin^2\theta_W}=0.0355$, with the running of $2\pi\alpha_u$ from zero momentum to $M_Z$ contributing $+0.071$ and the top-quark and scalar loops about $-0.033$. Route A lands between the others because its three inputs already have radiative corrections folded in.

The scale comes from the muon lifetime: $\frac{G_F}{\sqrt2}=\frac{\hat g^2}{8M_W^2}=\frac{1}{2v^2}$ gives $v=(\sqrt2G_F)^{-1/2}=8.0456\times10^{-18}$, a low-energy constant measured to five digits. And $\Gamma(W\to e\xi_{\mathrm{neu}})=\frac{G_FM_W^3}{6\pi\sqrt2}=7.418\times10^{-21}$ against the measured $7.2868\times10^{-21}$, two per cent, again the radiative correction. The sector has five measured quantities and four tree relations, so one combination is a genuine test, and it passes to the accuracy of the one-loop correction.

### 7. $\rho$, the equivalence theorem, and where the framework stops

$\rho=\frac{M_W^2}{M_Z^2\cos^2\theta_W}$ is $1$ identically for the doublet, and that is an algebraic identity rather than a measurement; the general formula $\rho=\frac{\sum_iv_i^2[T_i(T_i+1)-T_{3i}^2]}{\sum_i2v_i^2T_{3i}^2}$ gives $\tfrac12$ for a triplet. The identity is the sign of a custodial $SU(2)$ of the potential that the local hypercharge breaks explicitly at one loop; the measured $\rho$ is unity to about four parts in $10^4$, which bounds any extra multiplet's vacuum value.

The equivalence theorem: at energies large compared with the connection mass, an amplitude with a longitudinal $W$ or $Z$ equals, up to corrections of order $M/E$, the amplitude with the corresponding Goldstone — it is the dynamical counterpart of $12=12$. Without a scalar, $W_LW_L\to W_LW_L$ grows as $E^2/v^2$ and violates unitarity at about $3.8493\times10^{-17}$; the scalar exchange cancels the growth.

The framework supplies the abelian mechanism whole and stops at exactly three items:

| Item | Framework | Standard Model |
|---|---|---|
| the symmetry group | central $\mathrm{U}(1)$, or $SU(2)$ from $\mathbb{B}_{\omicron_{\mathrm{hgs}}}$ | $SU(2)_L\times\mathrm{U}(1)_Y$ |
| the scalar's representation | the centre, a singlet of $SU(2)$ | a doublet, charged under both factors |
| the scalar's hypercharge | one central charge, vector-like | $\tfrac12$, chiral |

The singlet cannot break the group: a field in the centre commutes with every element and is annihilated by the $SU(2)$ action, and a vacuum invariant under a group does not break it. The algebra does supply a two-dimensional module, since $\mathbb{B}\cong M_2(\mathbb{C})$ acts on $\mathbb{C}^2$, so a doublet-shaped object is available; what is missing is the assignment of the two factors' actions on it. One formula matches: $M_A=\kappa v$ and $M_W=\hat g\,v/2$ are the same with $\kappa=g/2$, and the one half is the isospin of the scalar and not a property of the vector. A derivation would need a scalar in the defining module, a hypercharge operator distinguishing the two values, and a potential invariant under both.

## Five-Sentence Summary

1. Three requirements — a vacuum that breaks $SU(2)_L$, one abelian combination left unbroken, and $T=\tfrac12$ content — are met by one complex doublet of hypercharge $\tfrac12$, whose hypercharge is fixed by Yukawa invariance.
2. The potential's minima form a three-sphere of radius $v/\sqrt2$, and the charge $Q=T_3+Y$ annihilates the chosen vacuum, which is why the photon stays massless structurally rather than by tuning.
3. The kinetic term at the vacuum is a quadratic form in the connections whose third bracket pairs $gW_3-g_{\mathrm Y}B$ and omits its orthogonal partner, giving the mass matrix with eigenvalues $\hat g^2v^2/4$ twice, $0$ and $(\hat g^2+\hat g_{\mathrm Y}^2)v^2/4$ and the mixing $\tan\theta_W=g_{\mathrm Y}/g$.
4. The degrees of freedom balance at $12=12$ because the three eaten scalar components and the three gained longitudinal polarisations are one event, and the couplings to $h$ are then fixed by the masses with no free constant.
5. The sector is over-determined and the test passes once $\delta r=0.0355$ is included, while the framework supplies only the abelian mechanism and stops at the group, the representation and the hypercharge, its central scalar being unable to break $SU(2)$.

## One-Sentence Version

One hypercharge-$\tfrac12$ doublet breaks the electroweak group to electromagnetism, and its potential, covariant derivative and mass matrix give $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, a structurally massless photon, a balanced $12=12$ count and a tested set of numbers — while the biquaternion framework reaches only the abelian version, since its central scalar is an $SU(2)$ singlet.

## What This Simplification Omits

- The introduction's three headline results and reading order, the carrier discussion comparing the algebra's sectors with $S_+$, the stationarity and potential-energy details, the $R_\xi$-type fixing discussion, the component-fate derivation, the full spectrum table's coupling column, the $M_H$ vintage discussion, the equivalence-theorem derivation, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list and standing; the three-requirement table; the hypercharge origin; the four-real-field count; the potential with its sign reading and $v^2=\mu^2/\digamma_{\mathrm{qtc}}$; the three-sphere and the $\mathrm{SU}(2)$ dimension count; the alignment line; the shifted potential with $M_H^2=2\digamma_{\mathrm{qtc}}v^2$ and the two-parameter remark; the "does not claim" sentence; the covariant derivative, the four actions and the mass Lagrangian; the three-bracket reading and the charged-equality reason; the mass matrix, the eigenvalues, the structural determinant, the eigenvectors and $\tan\theta_W$; the trace sum rule with both sides $2.2689\times10^{-35}$; $M_Z=M_W/\cos\theta_W$ with $0.22305$; $e$ and $\alpha_u^{-1}=803.934$; the full $12=12$ count with component fates and the broken-generator count; the coupling relations; all three numeric routes with every stated offset and percentage; $\delta r=0.0355$ with $+0.071$ and $-0.033$; $v$ from $G_F$; the $W$ width; $\rho$, the general formula and the four-parts-in-$10^4$ bound; the equivalence theorem and $3.8493\times10^{-17}$; and the three-item boundary table with the module remark and $\kappa=g/2$.
