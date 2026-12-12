# __Minimal Coupling and the Total Action with the Primordial Model__

----> <a href="../articles_physics_simplified/minimal-coupling-and-the-total-action-with-the-primordial-model_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The domain, first, because every sentence below is a statement about it. $M_{\mathrm{VR}}$ is the energy of *Biquaternion Universe Vacuum Restructuring*. Above it the group is $\mathrm{SU}(4)$ and this article's content is the theory; below it the group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ and this article's content is not. Nothing here is a broken-phase statement, and no result here is carried across the transition.

**The question.** The companion article puts the Standard Model on a frame. This one puts the content *above* $M_{\mathrm{VR}}$ on a frame, and the content is different in the one way that matters for gravity: the scalar is a Hermitian $4\times4$ matrix with sixteen real components, not a doublet with four. A matrix carries more curvature couplings than a doublet can, and one of them is odd in the field. What is the Lagrangian, what does the substitution leave free, and does the phase's central claim — that the group is exact above VR because the minimum sits at $\Xi=0$ — survive being coupled to a curved frame?

The answer, in one line. The substitution is the companion article's, unchanged:

$$
\boxed{\;S=\int d^{4}x\,\sqrt{|g|}\left[\frac{1}{16\pi G}R+\mathcal L_{\mathrm{primordial}}\right],\qquad
\partial_{\imath}\to D_{\imath},\qquad
\digamma_{\mathrm{met}}\to G_{\imath\jmath}\ (\text{in every contraction}),\qquad
1\to\sqrt{|g|}\;}
$$

What the substitution does not fix is not the same list as the Standard Model's, and that is the article. Four results, and only the last is a surprise.

Blindness holds, and the primordial content makes it sharper rather than weaker. A frame carries no internal index; the fifteen act on a carrier labelled by the same four lines the frame is labelled by; and the coincidence of labels is a coincidence of the table, not a shared index. The article states why, because above VR it is the one place a naive reading manufactures a coupling that does not exist.

The content has a component that sees the frame and nothing else. The scalar enters the gauge sector through the commutator $[t_{a},\Xi]$, and a commutator annihilates the identity. So the trace direction of the scalar is invisible to the fifteen, and its couplings are the frame's, the potential's and one Yukawa's, and no others. The fifteen and the eight Weyl fields, by contrast, are massless above VR and contribute nothing to the classical trace at all.

Three curvature couplings where the Standard Model has one, and the conformal condition is therefore a point and not a line. $\xi_{1}R\operatorname{tr}\Xi^{2}$ and $\xi_{2}R(\operatorname{tr}\Xi)^{2}$ are different invariant channels, and $\xi_{R}R\operatorname{tr}\Xi$ is a third. Verified below: each is a total divergence in its own right, so no charge moves; the map $(\xi_{1},\xi_{2})\mapsto(\xi_{1}+4\xi_{2},\xi_{1})$ from the two coefficients to the singlet and traceless couplings is invertible, so the trace fixes both at the single point $(1/6,0)$ — and only because $\operatorname{tr}\Xi^{2}$ retains a traceless piece: a content with a singlet alone would give both channels the same functional and a line of solutions. At that point the on-shell trace stops seeing the field's motion and reduces to the potential's own trace $\sum_{\imath}\Xi_{i}\partial_{i}V-4V$, which is $-m^{2}\Xi^{2}$ for a mass and zero for a pure quartic. **And the numeral is not channel-independent**: $(\operatorname{tr}\Xi)^{2}$ weights the singlet by four, so the local redistribution is $0.50$ at an effective coupling of $1/6$ and $1.98$ at $2/3$.

And the surprise: the odd channel moves the vacuum. $\xi_{R}R\operatorname{tr}\Xi$ is dimension three, invariant, and the lowest-degree coupling of the content to curvature — and the only relevant matter–curvature coupling in the corpus, every other one being marginal or irrelevant, so its coefficient carries a power of mass and its effect is governed by $R/M_{\mathrm{VR}}^{2}$ and not by a small number. Being odd in the field it is a tadpole, and in a curved frame it displaces the trace direction to $\langle\operatorname{tr}\Xi\rangle=-2\xi_{R}R/(\mu_{\Xi}+4\mu_{s})$. The displacement is along the identity, which commutes with all fifteen, so the group stays exact and the stabiliser is the whole of $\mathfrak{su}(4)$ — but the primordial potential's *minimum at $\Xi=0$* now holds only at $\xi_{R}=0$. A claim the matter sector makes with one sign of one coefficient has become a claim that requires a gravitational coefficient to vanish.

## Conventions

The conventions are the companion article's and the primordial block's, and none is redefined. $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, the material sector $\mathbb{B}_{\Phi}$ with $e_{0}=ie_{t}$, $e_{1}=\vec e_{x}$, $e_{2}=\vec e_{y}$, $e_{3}=\vec e_{z}$, the pairing $\langle\tilde Q_{1},\tilde Q_{2}\rangle_{\natural}=\mathrm{Sc}(\tilde Q_{1}\tilde Q_{2}^{\natural})$, and $(\digamma_{\mathrm{met}})_{ab}=\mathrm{diag}(-1,1,1,1)$.

The received letters, recorded once. The literature writes the Higgs doublet Φ and the multiplet components φ; this article writes $\Xi_{\mathrm{Hig}}$ and the components $\Xi_i$ of the multiplet $\Xi$. The letter Φ is otherwise the material sector alone, in $\mathbb{B}_{\Phi}$ and $\tilde E_{\Phi,\imath}$.

The frame is $\tilde E_{\Phi,\imath}$, its Gram matrix $g_{\imath\jmath}$, its inverse $G_{\imath\jmath}$, its dual $\tilde F_{\Phi,\imath}=G_{\imath\jmath}\tilde E_{\Phi,\jmath}$, and the volume density $\sqrt{|g|}$. The source is $\Theta_{\imath\jmath}=G_{\imath\jmath}\mathcal L+2\partial\mathcal L/\partial g_{\imath\jmath}$; the Einstein tensor is $\mathcal G_{\imath\jmath}$; the bare $G$ is Newton's constant.

The content, as the primordial block states it. Fifteen connections $A_{a,\imath}$ with one coupling $g_{4}$; eight Weyl fields $\xi_{f}$, $f=1,\dots,8$, four in the $\mathbf 4$ and four in the $\bar{\mathbf4}$; and one Hermitian $4\times4$ scalar $\Xi$ with **sixteen** real components, $\Xi\rightarrow U\Xi U^{\dagger}$ so the fifteen traceless components are the adjoint and the trace is the singlet. $15+1=16$ and the $+1$ is not optional: a generator is traceless because $\mathfrak{su}(4)$ removes the trace, and a field is not a generator.

The two derivatives, both carrying the one coupling, and they are not the same operator.

$$
D_{\imath}\xi_{f}=\partial_{\imath}\xi_{f}-ig_{4}\sum_{a}A_{a,\imath}\,t_{a}\,\xi_{f},
\qquad
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_{4}\sum_{a}A_{a,\imath}\left[t_{a},\Xi\right].
$$

The scalar's derivative is a commutator because $\Xi$ carries one line label up and one down, and that is the fact the whole article turns on.

Two letters this article adds, and one it inherits. $\vec\Gamma_{\imath}$ is the spin connection, valued in the six-dimensional Lie subspace, entering the fermion's derivative and no other sector's. $\xi_{1}$, $\xi_{2}$ and $\xi_{R}$ are the coefficients of the three curvature–scalar channels, and they are declarations the corpus has not made.

**No index is raised.** Every contraction is a sum with the weight $\sum_{\imath}$ and the inverse Gram matrix is written $G$. One display keeps the standard mixed-index form — the trace $\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}$ — because it is unrecognizable otherwise.

## The Coupling Is Blind, and the Labels Coincide

**The claim.** The gravitational coupling of a field depends on its spin and on nothing else. Its representation and its colour are invisible to the frame. This holds above VR exactly as it holds below it, and the reason is worth stating once because the labels make it tempting to deny.

**The temptation.** The fifteen act on a carrier that the corpus labels by the same four lines $(t,x,y,z)$ that label the frame's legs. So the internal index of $\Xi$ and the frame index of $g_{\imath\jmath}$ are written with the same four letters, and a reader can reach for a contraction $\sum_{\imath\jmath}G_{\imath\jmath}\Xi_{\imath\jmath}$ that would be a scalar–metric mixing with no counterpart anywhere else in the corpus.

Why there is no such term. A line letter is a coordinate on the $4\times4$ table and not a charge, and the rule that says so is the rule that decides this. If the two index sets were one index set, the model would have to identify them, and it does not: $\Xi$ transforms under $\mathrm{SU}(4)$ by conjugation and is a scalar under the frame; $g_{\imath\jmath}$ transforms under a frame change and is a singlet under $\mathrm{SU}(4)$. Two transformation laws, two index sets, one alphabet. The contraction is not invariant under either group separately, so it is not a term.

Where the coincidence does show, it shows as the count. The carrier's four lines and the frame's four legs are the same *number*, and that number is why the algebra is $\mathbb{B}\cong M_{2}(\mathbb{C})$ acting on $\mathbb{C}^{4}$ in the first place. The corpus's line-letter rule is what keeps a number from becoming an identification, and this is the article where that rule earns its keep on the gravitational side.

The consequence, as a count. $\Theta$ sums over spin structures and not over particles:

$$
\Theta_{\imath\jmath}=\underbrace{\sum_{a=1}^{15}\Theta^{(A)}_{\imath\jmath}}_{\text{fifteen copies}}
+\underbrace{\sum_{f=1}^{8}\Theta^{(\xi)}_{\imath\jmath}}_{\text{eight copies}}
+\underbrace{\sum_{\imath=1}^{16}\Theta^{(\Xi)}_{\imath\jmath}}_{\text{sixteen real}},
$$

thirty-nine contributions — fifteen from the connections, eight from the Weyl fields, sixteen from the real scalar components — and the number is not the forty-seven of the broken-phase census, which counts invariant terms and not copies of a source. The two are different objects and are not to be added.

What blindness does not mean. It does not mean the three sectors look alike. The scalar's is a matrix-valued source, the fermion's carries the antisymmetric part, and the connection's is the Maxwell expression fifteen times; the blindness is that none of them depends on $a$, $f$ or the internal index, and it is not that they agree.

## The Three Entries, Sector by Sector

*Matter Into the Frame* separates the three ways a frame enters an action. Applied to this content, the table is the same table as the Standard Model's, with one row changed. The measure itself — the one factor $\sqrt{|g|}$, its neutrality, and the boundary term it forces — is [The Action From the Density on a Frame: The Measure, the Boundary and the Dimension](the-action-from-the-density-on-a-frame-the-measure-the-boundary-and-the-dimension.html), and the table's first column is that article's display read per sector.

| sector | measure | inverse Gram | intrinsic legs | why |
| --- | --- | --- | --- | --- |
| scalar $\Xi$ | yes | yes | no | $\partial_{\imath}\Xi$ contracted with $G$; a commutator, and no spin |
| fifteen connections | yes | twice | no | $F$ is a two-form and needs no Christoffel symbol |
| eight Weyl fields | yes | yes | yes | $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ and $\vec\Gamma_{\imath}$ are not functions of $g$ |
| ghosts, fifteen | yes | yes | no | a scalar with the wrong statistics |
| gravity | yes | yes | yes | the frame is the variable, not a field on it |

The scalar row is where the primordial content differs, and the difference is not the entry — it is the derivative. $\partial_{\imath}\Xi$ is entered the same way a doublet's is, twice through $G$ and once through the measure. What changes is that the gauge connection acts by commutator, and a commutator is a derivation: $[t_{a},\mathbb 1]=0$ for every $a$. So the singlet direction of $\Xi$ is a gauge singlet in the strongest sense — it does not merely fail to mix, it is annihilated.

The consequence, stated as the article's second result. *The trace direction of the scalar couples to the frame, to the potential, and to one Yukawa, and to nothing else.* Its rows in the census above VR are $\mu_{s}(\operatorname{tr}\Xi)^{2}$, $\lambda_{3}$, $\lambda_{4}$, the trace Yukawa $y'$, and — on a frame — the three $\xi$'s. Every other coupling of the content misses it. There is no direction in the primordial content with that property except this one, and there is no second scalar at all.

Why the gauge row is unchanged and worth one line. $F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}+g_{4}f_{abc}A_{b,\imath}A_{c,\jmath}$ is a two-form, and an antisymmetrised derivative needs no Christoffel symbol. So the fifteen see the frame exactly as the scalar does — twice through $G$, once through the measure — and the sector with the largest field content is the cheapest one to put on a frame.

The fermion row is the only intrinsic one, and it is the only place the standard construction needs an addition. A metric cannot contract with a spinor, so ordinary general relativity introduces a vierbein, gives it a spin connection, and then proves it redundant. Here the frame is the primitive and the Gram matrix is its shadow, so the vierbein is not added: it is what the construction started from.

## The Total Action

**The gravitational term, transcribed.** $S_{\mathrm{grav}}=\frac{1}{16\pi G}\int d^{4}x\sqrt{|g|}\,R$, with $R$ the scalar curvature of the Gram metric. The functional whose frame variation *is* $\mathcal G_{\imath\jmath}$ is absent from the corpus and *The Exact Gravitational Action* states the absence; nothing below depends on it.

The matter term, which is the census's eleven rows with the two gauge rows and the topological block, written in one display.

$$
\mathcal L_{\mathrm{primordial}}=
\underbrace{-\tfrac14\sum_{a}\sum_{\imath\jmath}G_{\imath m}G_{\jmath n}F_{a,\imath\jmath}F_{a,mn}}_{1}
\underbrace{{}+\sum_{f=1}^{8}\bar\xi_{f}\Bigl(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\Bigr)\xi_{f}}_{2}
\underbrace{{}+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\jmath}\Xi\bigr)G_{\imath\jmath}}_{3}
$$

$$
\qquad{}-V(\Xi)
\underbrace{{}+\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}\Xi_{0}\,\xi_{\beta}+\text{h.c.}}_{10}
\underbrace{{}+y'_{\alpha\beta}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.}}_{11}
+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+\mathcal L_{\theta},
$$

with $V$ the six-coefficient potential, $\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$, the two gauge rows the fixing and the fifteen ghosts, and the topological block $\mathcal L_{\theta}=\mathcal L_{1,\mathrm{top}}$ carrying no row, its coefficient being the vacuum angle $\theta_{4}$.

Three remarks on the display, and each is a place the primordial content and the Standard Model part company.

The potential is six written rows and not one. A Hermitian $4\times4$ carries eleven polynomial invariants at degree four or below where a doublet carries two; six of them are written, two quadratics and four quartics, and the six coefficients $\mu_{\Xi}$, $\mu_{s}$, $\lambda_{1}$–$\lambda_{4}$ are the shape of $V$. Gravitationally this matters only through the trace of the source, and the trace of the source is where the potential enters with a factor four.

The two Yukawa rows are one vertex shape and two rows. The traceless contraction and the trace contraction have the same external fields. The trace row is the singlet's only non-gravitational coupling, and it is a point-coupling, so it enters $\Theta$ through the measure alone.

The gauge fixing carries fifteen ghosts and one parameter, and neither is gravitational. They are listed so that the action is the complete expression and not the eleven rows.

## The Source, Assembled

The dictionary applies row by row. Every row of $\mathcal L_{\mathrm{primordial}}$ depends on the frame only through $g$ except the fermion's intrinsic part, so *Matter Into the Frame*'s $\delta S=\int\sqrt{|g|}\Theta_{\imath\jmath}\langle\delta\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$ applies to each row with the same $\Theta$, and the totals add.

**The three contributions.**

$$
\Theta_{\mathrm{g},\imath\jmath}=\sum_{a=1}^{15}\left(F_{a,\imath n}F_{a,\jmath}{}^{n}-\tfrac14 g_{\imath\jmath}F_{a}^{2}\right),
\qquad
\Theta^{(\Xi)}_{\imath\jmath}=\operatorname{tr}\left(\partial_{\imath}\Xi\,\partial_{\jmath}\Xi\right)+g_{\imath\jmath}\mathcal L_{\Xi},
$$

$$
\Theta^{(\xi)}_{\imath\jmath}=\Theta_{\mathrm{can},\imath\jmath}+(\text{Belinfante}),
\qquad
\Theta^{(y)}_{\imath\jmath}=g_{\imath\jmath}\mathcal L_{\mathrm{Yuk}},
$$

and the traces are the physics. The fifteen are massless above VR and the eight Weyl fields are massless above VR, so neither contributes a classical trace: a massless vector's source is traceless identically, and a massless fermion's is traceless on shell. The whole classical trace of the primordial content is the scalar sector's.

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\Big|_{\text{classical}}=\sum_{\imath}\left(6\xi_{\mathrm{eff},i}-1\right)\left(\partial\Xi_{i}\right)^{2}-4V(\Xi),
$$

with $\Xi=\sum_{\imath=1}^{16}\Xi_{i}T_{i}$ in a basis with $\operatorname{tr}(T_{i}T_{j})=\delta_{ij}$ and $T_{0}=\tfrac12\mathbb 1$, so that $\operatorname{tr}\Xi=2\Xi_{0}$, and with $\xi_{\mathrm{eff}}=\xi_{1}+4\xi_{2}$ on the singlet and $\xi_{1}$ on the fifteen others. Two terms and not three: the improvement's and the potential's. The sixteen masses are *inside* the second — $V$ expanded about the origin carries $\mu_{\Xi}$ on the fifteen traceless directions and $\mu_{\Xi}+4\mu_{s}$ on the singlet — and writing them as a third term would count them twice, since $-4V$ already contains them.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

This is the sharpest difference from the Standard Model, and it is a difference of what gravitates. Below VR the classical trace is the trace anomaly of the strong sector, and that anomaly is where ninety-nine per cent of ordinary mass comes from. Above VR the trace is the potential alone, and the anomaly is a small correction because the coupling is small: $b_{0}=34/3$ with $\alpha_{4}(M_{\mathrm{VR}})=0.058$ gives $b_{0}\alpha_{4}/2\pi=0.105$, against QCD's $0.56$ at $3.27\times10^{-20}$. So the two phases of this corpus do not merely have different groups; they have different gravitating objects, and the change happens at the restructuring.

And at the vacuum the difference is total. Above VR the minimum sits at $\Xi=0$ with $V(0)=0$, and every other field vanishes there, so $\Theta_{\imath\jmath}=\eta_{\imath\jmath}\mathcal L=0$ **identically**: the primordial vacuum carries no classical stress at all. Below VR the Higgs minimum has $V_{\min}<0$, so the broken vacuum carries $\Theta_{\imath\jmath}=\eta_{\imath\jmath}V_{\min}$ and a classical source proportional to the depth of the potential. The sharp statement is therefore not anomaly against potential; it is that the broken vacuum has a classical source and the primordial vacuum has none, and above VR the vacuum's source is purely the zero-point sum. The sign flip of $\mu_{\Xi}$ at the restructuring is the event that switches that classical source on, and the cosmological-constant problem changes character there: above VR it is a sum of zero-point energies with no classical term to cancel, below VR it is that sum plus a definite negative one.

One quantum term that does not vanish, and it is not an anomaly in the gauge sense. The gauge anomaly cancels here by counting — the content is vector-like, so $\mathbf 4$ and $\bar{\mathbf4}$ cancel in pairs — while the **trace** anomaly is proportional to the beta function and cancels for no content whatever. Above VR it enters as $\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\supset\frac{\beta(g_{4})}{2g_{4}}\operatorname{tr}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath,\jmath} F_{\imath,\jmath}$, with $\beta=-\frac{g_{4}^{3}}{16\pi^{2}}b_{0}$ and $b_{0}=\frac{34}{3}>0$. The same number that makes the primordial force asymptotically free makes it trace-anomalous, which is the general statement that asymptotic freedom and the conformal anomaly are one coefficient seen twice.

The singlet's source is the one to watch. Because $[t_{a},\mathbb 1]=0$, $\Theta^{(\Xi)}$ restricted to the trace direction is $\Theta_{\mathrm{s}}$ of the scalar-sector article with no gauge dressing at all:

$$
\Theta_{\mathrm{s},\imath\jmath}=\partial_{\imath}\sigma\,\partial_{\jmath}\sigma+g_{\imath\jmath}\mathcal L_{\mathrm{s}},
\qquad
\Xi=\tfrac{\sigma}{2}\,\mathbb 1+\Xi_{0},\quad \operatorname{tr}\Xi=2\sigma,\quad \operatorname{tr}\Xi^{2}=\sigma^{2}+\operatorname{tr}\Xi_{0}^{2},
$$

so the singlet is a scalar field on a frame and nothing else — and every statement the scalar sector proves about a single real field applies to it verbatim, including the improvement's failure to be unique. That is what the next section computes.

## Three Curvature Couplings, and Where the Conformal Point Is

**The channels.** Above VR the content admits three curvature–scalar couplings at dimension four or below:

$$
\xi_{1}R\operatorname{tr}\Xi^{2},
\qquad
\xi_{2}R\left(\operatorname{tr}\Xi\right)^{2},
\qquad
\xi_{R}R\operatorname{tr}\Xi .
$$

Why three and not one. The invariants of a Hermitian matrix under conjugation are generated by $\operatorname{tr}\Xi^{k}$, and $\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{2}$ are different contractions of four indices — the same distinction the potential makes between $\lambda_{1}\operatorname{tr}\Xi^{4}$ and $\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}$. A doublet admits one channel, which is why the Standard Model's ledger has one $\xi$ and this one has three.

The third is odd, and nothing above VR forbids it. $\operatorname{tr}\Xi$ is a group singlet, so $R\operatorname{tr}\Xi$ is invariant; it is dimension three, so it is *below* the census's dimension-four ceiling and is not a suppressed correction to anything. The Standard Model cannot write the analogue: $R\Xi_{\mathrm{Hig}}$ is not gauge invariant because $\Xi_{\mathrm{Hig}}$ is a doublet, and the only invariant is $R\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}}$. The singlet direction is the difference, and the price of having it is a tadpole.

Each channel is a total divergence, verified. With the improvement written channel by channel,

$$
\Delta\Theta_{\imath\jmath}=\xi_{1}\left(\digamma_{\mathrm{met},\imath\jmath}\Box-\partial_{\imath}\partial_{\jmath}\right)\operatorname{tr}\Xi^{2}
+\xi_{2}\left(\digamma_{\mathrm{met},\imath\jmath}\Box-\partial_{\imath}\partial_{\jmath}\right)\left(\operatorname{tr}\Xi\right)^{2},
$$

the divergence of each term vanishes identically, because $\partial_{\imath}(\digamma_{\imath\jmath}\Box-\partial_{\imath}\partial_{\jmath})f=\partial_{\jmath}\Box f-\Box\partial_{\jmath}f=0$ for any $f$. Checked symbolically on both channels with an explicit matrix field: all four components exactly zero, and $\Delta\Theta_{00}=-\xi\,\Delta_{\mathrm{space}}f$ in each case, so all ten charges are boundary terms and the totals are unchanged.

Numerically, on the singlet direction: $\int\Delta\Theta_{00}=2.2\times10^{-14}$ against $\int\Theta_{00}=2.51$, so every charge is unchanged to the grid's error and the improvement is a redistribution and not a change of energy. The redistribution is $0.50$ when the singlet's effective coupling is $1/6$ and $1.98$ when it is $2/3$, and the two are one identity because the improvement is linear in $\xi$: $2/3$ is four times $1/6$, and $1.98$ is four times $0.50$. Run the $(\operatorname{tr}\Xi)^{2}$ channel at $\xi_{2}=1/6$ and the ratio is $1.98$; run it at $\xi_{2}=1/24$, whose effective coupling is $1/6$, and the ratio returns to $0.50$.

That is a statement about the coefficient and not about the physics, and it is the place a number misleads. $(\operatorname{tr}\Xi)^{2}=4\sigma^{2}$, so the same numeral placed on the two invariants is two different physical couplings, four apart. A value of $\xi$ is a statement about the invariant it multiplies, and the conformal point can only be stated as the pair $(1/6,0)$ — a single point in the coefficient plane, but a point whose coordinates are conventions.

The trace, written component by component. The two channels weight the singlet by one and by four — $\operatorname{tr}\Xi^{2}=\sigma^{2}+\operatorname{tr}\Xi_{0}^{2}$ against $(\operatorname{tr}\Xi)^{2}=4\sigma^{2}$ — so the effective coupling is $\xi_{1}+4\xi_{2}$ on the singlet and $\xi_{1}$ on each of the fifteen traceless directions. **Off shell** the trace is the sum of one single-field trace per component,

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}=\sum_{\imath}\left[\left(6\xi_{\mathrm{eff},i}-1\right)\left(\partial\Xi_{i}\right)^{2}+6\xi_{\mathrm{eff},i}\,\Xi_{i}\,\Box\Xi_{i}\right]-4V,
$$

and **on shell**, with $\Box\Xi_{i}=\partial V/\partial\Xi_{i}$,

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\Big|_{\text{on shell}}=\sum_{\imath}\left(6\xi_{\mathrm{eff},i}-1\right)\left(\partial\Xi_{i}\right)^{2}+\sum_{\imath}6\xi_{\mathrm{eff},i}\,\Xi_{i}\frac{\partial V}{\partial\Xi_{i}}-4V .
$$

Both displays are verified symbolically on one singlet and one traceless direction coupled by a potential, so the sixteen-component case is checked in the only place a second component can differ.

What the derivative part fixes. Setting every $\xi_{\mathrm{eff}}=1/6$ — the value at which $6\xi-1$ vanishes in four dimensions — leaves

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\Big|_{\text{on shell},\ \xi=\mathrm{conf}}=\sum_{\imath}\Xi_{i}\frac{\partial V}{\partial\Xi_{i}}-4V,
$$

which is the potential's response to a rescaling of the field and nothing else. For a quadratic potential, $\sum_{\imath}\Xi_{i}\partial_{i}V=2V$ and the residue is $-2V$, that is $-m^{2}\Xi^{2}$ per direction; for a pure quartic it is identically zero. So the correct statement is not that the trace vanishes at the conformal coupling — as an identity in the fields it does not, and at $\xi_{\mathrm{eff}}=1/6$ it vanishes only where $\sum_{\imath}\Xi_{i}\partial_{i}V=4V$, which above VR is the minimum $\Xi=0$ and no other configuration. The correct statement is that at the conformal coupling the trace stops measuring the field's motion and measures only the potential's departure from scale invariance: zero exactly when the potential is a homogeneous quartic, and the sixteen scalar masses when it is not. That is a sharper reading of the same point, and it survives the massive case that "the trace vanishes" does not.

The condition is two equations because the two channels are linearly independent functionals. The map from coefficients to physical couplings,

$$
\left(\xi_{1},\xi_{2}\right)\longmapsto\left(\xi_{\mathrm{eff},\text{singlet}},\xi_{\mathrm{eff},\text{traceless}}\right)=\left(\xi_{1}+4\xi_{2},\ \xi_{1}\right),
$$

has determinant $-4$ and is therefore invertible, so requiring both directions conformal pulls back to the single point

$$
6\xi_{1}=1,\quad 6\left(\xi_{1}+4\xi_{2}\right)=1
\qquad\Longleftrightarrow\qquad
\left(\xi_{1},\xi_{2}\right)=\left(\tfrac16,0\right).
$$

The invertibility is exactly the statement that $\operatorname{tr}\Xi^{2}$ retains a traceless piece. A content with a singlet alone would give $\operatorname{tr}\Xi^{2}=\sigma^{2}$ and $(\operatorname{tr}\Xi)^{2}=4\sigma^{2}$, two multiples of the same functional, so the map would have rank one and the conformal condition would be one equation for two coefficients — a line in the coefficient plane, every point of which is the same theory written twice. The matrix is what makes the conformal point a point, and it does it by making the second channel see a direction the first one sees differently.

That this is compatible with the declared vacuum is not an accident. The corpus's vacuum $D=\operatorname{diag}(-3,1,1,1)$ is trace-free, so $\langle\operatorname{tr}\Xi\rangle=0$ at the restructuring and the vanishing of $\xi_{2}$ changes nothing about it. The one vacuum the model declares is the one on which the conformal condition is silent.

## The Odd Channel Moves the Vacuum

**The term.** $\xi_{R}R\operatorname{tr}\Xi$ adds to the potential a source proportional to the frame's curvature, and the potential's stationarity condition becomes

$$
\frac{\partial}{\partial\Xi}\left[V(\Xi)+\xi_{R}R\operatorname{tr}\Xi\right]=2\mu_{\Xi}\Xi+2\mu_{s}\left(\operatorname{tr}\Xi\right)\mathbb 1+\left(\text{quartics}\right)+\xi_{R}R\,\mathbb 1=0 .
$$

At $\Xi=0$ the left side is $\xi_{R}R\,\mathbb 1$ and not zero. So the symmetric point is not a stationary point of the coupled system unless $\xi_{R}=0$. **Verified:** writing $\Xi=\mathbb 1$ plus a traceless block and minimising $4\mu_{\Xi}+16\mu_{s}+4\xi_{R}Rc$,

$$
\langle\operatorname{tr}\Xi\rangle=4c_{\min}=-\frac{2\xi_{R}R}{\mu_{\Xi}+4\mu_{s}} .
$$

The coefficient is the only one of the three that carries a power of mass. $\xi_{1}$ and $\xi_{2}$ are dimensionless, $\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{2}$ being of dimension two; $\xi_{R}$ multiplies a dimension-three operator and so has dimension one. In four dimensions that makes $\xi_{R}R\operatorname{tr}\Xi$ the only relevant matter–curvature coupling in the corpus, against the marginal $\xi_{1}$, $\xi_{2}$ at dimension four, $R\,\bar\xi_{f}\xi_{f}$ at five and $RF^{2}$ at six. A relevant operator is the one whose effect grows towards the infrared, so this is the single term of the three that could act at low energy; and its natural size is the scale that generated it, $\xi_{R}\sim M_{\mathrm{VR}}$, which turns the shift into $\langle\operatorname{tr}\Xi\rangle\sim R/M_{\mathrm{VR}}$: curvature over the restructuring scale, a property of the environment and not a small coupling.

The group stays exact, and this is the one thing that makes the term survivable. The displacement is along $\mathbb 1$, which commutes with all fifteen, so the stabiliser of the shifted vacuum is the whole of $\mathfrak{su}(4)$. No generator is broken, no direction is eaten, no mass is generated for the fifteen. The trace mode is displaced and its mass is unchanged at $\mu_{\Xi}+4\mu_{s}$ to this order, because the shift is linear in $R$ and the curvature is small.

What this costs the primordial potential's central claim. *The Primordial Potential* establishes that with $\mu_{\Xi}>0$, $\mu_{s}>0$ and a bounded quartic the minimum sits at $\Xi=0$ and the group is exact, and that the symmetric phase is a region of parameter space and not a fine-tuned point. On a frame the region acquires a boundary at $\xi_{R}=0$: for any nonzero $\xi_{R}$ the vacuum sits at a curvature-dependent distance from the origin, the boundary moves with the local curvature, and the statement "the symmetric minimum is a region" becomes "the symmetric minimum is a region in the matter couplings and a point in the gravitational one".

Why this is not a crisis, and where the linearisation stops being valid. The shift is proportional to $R$, so in a frame of small curvature it is small in the same sense the curvature is, and the mode it displaces is heavy, so nothing light is displaced. The expansion parameter is $R/M_{\mathrm{VR}}^{2}$, and it is not small everywhere the phase exists: at the restructuring the curvature is of order the phase's own scale squared, so $\langle\operatorname{tr}\Xi\rangle\sim M_{\mathrm{VR}}$ there and the linearised minimisation is no longer a good approximation — the quartics matter and the shift is the same size as the field. So the term is a small correction in today's universe and an $O(1)$ deformation of the vacuum at the very scale at which the phase is defined, which is the honest reading and a limitation of the linear result rather than of the term. The corpus's claim that the phase is exact above VR is a claim about the whole action, and the whole action now contains a term that moves the vacuum. The ledger entry is that the exactness requires the vanishing of one coefficient the content does not supply, and that this is the primordial analogue of the Standard Model's free $\xi$ — one number freer, in the sense that it is one power of the field lower.

The measured side, stated so that the term is testable rather than decorative. A singlet scalar coupled to $R$ and to nothing else light would mediate a fifth force with a strength set by $\xi_{R}$ and a range set by the mode's mass, which is at or above $M_{\mathrm{VR}}\gtrsim8.17\times10^{-15}$. At that mass the range is shorter than any table-top experiment and the coupling is invisible below the phase boundary, which is why the corpus can carry the term without contradicting anything: it is a statement about the primordial phase's vacuum, not about a light field in the laboratory.

## The Ledger, Above and Below

What a frame adds to the census above VR, counted. The census counts nineteen candidates at dimension four or below and writes eleven. It counts them in a flat frame, so it contains no $R$ and no $\Lambda$ and cannot contain a curvature coupling. On a frame the additions are:

| added on a frame | dimension | count |
| --- | --- | --- |
| $\Lambda$ | $0$ | $1$ |
| $R$ | $2$ | $1$ |
| $\xi_{R}R\operatorname{tr}\Xi$ | $3$ | $1$ |
| $\xi_{1}R\operatorname{tr}\Xi^{2}$, $\xi_{2}R(\operatorname{tr}\Xi)^{2}$ | $4$ | $2$ |
| $R\,\bar\xi\xi$ | $5$ | $1$ |
| $RF^{2}$ | $6$ | $1$ |
| $R^{2}$, $\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}R_{\imath,\jmath} R_{\imath,\jmath}$ | $4$ | $2$ |

Nine additions, five of them matter–curvature couplings, and one of the five relevant, and the Gauss–Bonnet density removes the third curvature square from the dynamical list exactly as *Power Counting on a Frame* shows.

The comparison that is the point of the table.

| | Standard Model below VR | primordial above VR |
| --- | --- | --- |
| curvature–scalar channels | $1$ ($R\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}}$) | $3$ |
| conformal condition | one equation, one unknown | two equations, invertible, one point |
| lowest-degree curvature coupling | $4$, marginal | $3$, relevant, and odd |
| does it move the vacuum? | no | yes, along the singlet |
| classical trace on shell | the QCD anomaly | $-4V$, with the masses inside it |
| classical vacuum energy | $\langle V\rangle<0$ at the Higgs minimum | $0$ exactly |
| classical vacuum stress | $\eta_{\imath\jmath}V_{\min}\neq0$ | $0$ identically |

The last two rows are the ones worth stating twice, and they are one fact. Above VR the minimum is at $\Xi=0$ with $V(0)=0$, so the classical vacuum energy is **exactly zero** *and* the classical vacuum stress is zero, because $\Theta_{\imath\jmath}=\eta_{\imath\jmath}\mathcal L$ and $\mathcal L$ vanishes at the vacuum. Below VR the Higgs minimum has $V_{\min}<0$ and the broken vacuum carries both a negative energy and a source, so the cosmological constant problem there is the zero-point sum plus a definite classical term. The restructuring is therefore the event at which the vacuum acquires a classical source at all, and the sign flip in $\mu_{\Xi}$ that produces the vacuum is the same flip that produces it.

## What This Article Establishes and What It Leaves

**Established.**

1. Minimal coupling of the primordial content is the companion article's substitution, unchanged: the frame is blind to the fifteen and to the internal labels, exactly and for the same reason.
2. The coincidence of the four line labels with the four frame legs manufactures no coupling, because the two index sets carry different transformation laws; the corpus's line-letter rule is what prevents the identification.
3. The scalar's derivative is a commutator, so the trace direction is annihilated by all fifteen: one component of the content sees the frame, the potential and one Yukawa, and nothing else.
4. The assembled source is $15+8+16$ contributions; the classical trace above VR is the scalar sector's alone, the fifteen and the eight being massless; the one-loop trace is the same $b_{0}=34/3$ that makes the force asymptotically free.
5. Each curvature–scalar channel is a total divergence with all ten charges unchanged; verified symbolically in all four components and numerically, where $\int\Delta\Theta_{00}/\int\Theta_{00}<10^{-14}$.
6. At the conformal point the on-shell trace is the potential's own trace, $\sum_{\imath}\Xi_{i}\partial_{i}V-4V$ — zero for a homogeneous quartic and $-m^{2}\Xi^{2}$ for a mass. The conformal coupling is the choice at which the trace measures scale-invariance violation and not the field's motion; "the trace vanishes" is the massless special case and holds only at configurations where the fields and the potential both vanish.
7. The conformal point is the single point $(1/6,0)$ because the map $(\xi_{1},\xi_{2})\mapsto(\xi_{1}+4\xi_{2},\xi_{1})$ is invertible, that is because $\operatorname{tr}\Xi^{2}$ retains a traceless piece. A singlet-only content would give a line of couplings describing one theory. The declared trace-free vacuum is the one on which the condition is silent.
8. The numeral is not channel-independent. $(\operatorname{tr}\Xi)^{2}$ weights the singlet by four, so the local redistribution is $0.50$ at an effective coupling of $1/6$ and $1.98$ at $2/3$; a value of $\xi$ is a statement about the invariant it multiplies.
9. $\xi_{R}R\operatorname{tr}\Xi$ is the only relevant matter–curvature coupling in the corpus (dimension three), displaces the vacuum along the singlet to $\langle\operatorname{tr}\Xi\rangle=-2\xi_{R}R/(\mu_{\Xi}+4\mu_{s})$, keeps $\mathrm{SU}(4)$ exact, and makes the symmetric minimum a statement that requires $\xi_{R}=0$.

**Left open, and named.**

1. The value of $\xi_{1}$, $\xi_{2}$ and $\xi_{R}$. Nothing above VR fixes them, and the corpus's boundary article has not declared them.
2. The spin connection's equation: the fermion's entry is stated and not solved, as in the companion article.
3. The functional whose frame variation is $\mathcal G_{\imath\jmath}$; every source statement above is independent of it.
4. Whether $\xi_{R}\neq0$ is compatible with the boundary conditions the restructuring assumes. The article shows the group survives it; it does not show the transition does.
5. The vacuum energy at one loop above VR, where the zero-point sum of fifteen vectors, sixteen fermion states and sixteen scalars would have to be compared with the measured $\Lambda$. Above VR that sum is the whole of the problem, and no article of the block computed it; [Minimal Coupling at One Loop](minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy.html) now does.
6. The vacuum above VR once $R\sim M_{\mathrm{VR}}^{2}$. There $\langle\operatorname{tr}\Xi\rangle\sim M_{\mathrm{VR}}$ and the linearised minimisation used here is invalid, so the displacement at the restructuring needs the full potential and not the quadratic approximation.

## Summary

The primordial model on a frame is the census's eleven rows under the same three substitutions, with the divergences and the measure and the inverse Gram matrix doing what they do below VR. The coupling is blind to the fifteen exactly and for the same reason as below, and the primordial content adds one wrinkle to that statement rather than removing it: the four lines that label the carrier are also the four lines that label the frame, and only the corpus's rule that a line letter is a coordinate keeps a number from becoming an identification.

The scalar is a matrix, and a matrix is why this article exists. $\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{2}$ are different channels, and the second weights the singlet by four the first does not, so there are three curvature–scalar couplings where a doublet has one; the conformal condition is two equations on two unknowns, invertible for the reason the second channel is not a multiple of the first, and it selects $(1/6,0)$. At that point the trace stops measuring the field's motion and measures the potential's departure from scale invariance — the sixteen scalar masses above VR, and a definite negative number below it. The singlet is annihilated by every generator, so it is the one component of the content that couples to the frame and to nothing else; and the odd channel, being invariant and dimension three, is a tadpole that displaces the vacuum along that singlet without breaking the group, and the only relevant matter–curvature coupling the corpus has.

So the primordial phase's central claim — the group is exact above VR because the minimum sits at the origin — is a claim the matter sector can make alone and the coupled system cannot. It needs $\xi_{R}=0$, the content does not supply it, and the difference from the Standard Model is that this one is one power of the field lower. What the phase gains for that price is a vacuum with no classical source at all: above VR the energy, the stress and the trace are zero at the minimum, and the whole of the cosmological constant is quantum.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Xi$, $\Xi_{0}$ | the Hermitian $4\times4$ scalar, sixteen real; its traceless part |
| $\sigma$, $\operatorname{tr}\Xi=2\sigma$ | the singlet direction |
| $A_{a,\imath}$, $a=1,\dots,15$ | the fifteen connections, one coupling $g_{4}$ |
| $t_{a}$ | the generators, $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ |
| $\xi_{f}$, $f=1,\dots,8$ | the eight Weyl fields, four in the $\mathbf4$ and four in the $\bar{\mathbf4}$ |
| $D_{\imath}\Xi$ | $\partial_{\imath}\Xi-ig_{4}\sum_{a}A_{a,\imath}[t_{a},\Xi]$ |
| $D_{\imath}\xi_{f}$ | $\partial_{\imath}\xi_{f}-ig_{4}\sum_{a}A_{a,\imath}t_{a}\xi_{f}+\vec\Gamma_{\imath}\xi_{f}$ |
| $\Theta_{\imath\jmath}$ | the source, $G_{\imath\jmath}\mathcal L+2\partial\mathcal L/\partial g_{\imath\jmath}$ |
| $\xi_{1}$, $\xi_{2}$ | dimensionless coefficients of $R\operatorname{tr}\Xi^{2}$, $R(\operatorname{tr}\Xi)^{2}$ |
| $\xi_{\mathrm{eff}}$ | $\xi_{1}+4\xi_{2}$ on the singlet, $\xi_{1}$ on the fifteen traceless directions |
| $\xi_{R}$ | coefficient of $R\operatorname{tr}\Xi$, dimension one; the only relevant one |
| $b_{0}=34/3$ | the one-loop coefficient, positive; asymptotic freedom and the trace anomaly |

## Further Reading

- [Minimal Coupling and the Total Action with the Standard Model](minimal-coupling-and-the-total-action-with-the-standard-model.html), for the substitution, the vierbein argument and the one-$\xi$ ledger this article extends.
- [The Primordial Model: Four Lines, Fifteen Generators, One Declaration](the-primordial-model-four-lines-fifteen-generators-one-declaration.html), for the group, the carrier and the line-letter rule.
- [The Lagrangian and the Primordial Model](the-lagrangian-and-the-primordial-model.html) and [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html), for the flat-space display this article puts on a frame.
- [The Census Above $M_{\mathrm{VR}}$](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html), for the nineteen candidates that contain no curvature and cannot.
- [The Primordial Potential: One Symmetric Minimum Above $M_{\mathrm{VR}}$](the-primordial-potential-one-symmetric-minimum-above-m-c.html), for the region of parameter space that the odd channel bounds.
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html) and [The Scalar's Two Indices](the-scalars-two-indices-and-the-count-sixteen.html), for the trace mode's mass and the count that keeps it.
- [No Confinement Above $M_{\mathrm{VR}}$](no-confinement-above-m-c.html), for $b_{0}=34/3$ and the coupling at the restructuring.
- [Matter Into the Frame: The Variation That Defines the Source](matter-into-the-frame-the-variation-that-defines-the-source.html) and [The Scalar Sector on a Frame](the-scalar-sector-on-a-frame.html), for the dictionary and the single-field improvement the singlet inherits.
- [Power Counting on a Frame](power-counting-on-a-frame.html), for the curvature-square trim and the suppression argument.
- [The Exact Gravitational Action](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html), for the absent first term.
- [The Restructuring of the Primordial Model](the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html), for the transition across which every statement here stops.
