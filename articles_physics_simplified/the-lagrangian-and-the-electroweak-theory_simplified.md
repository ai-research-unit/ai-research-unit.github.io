# __The Lagrangian and the Electroweak Theory (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-lagrangian-and-the-electroweak-theory.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The electroweak theory is one action with two phases — the breaking is a classical statement about where a potential's minimum sits, not a change of action — and the vector masses $m_W=\hat g\,v/2$ and $m_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ are the coefficients its scalar gradient term produces about that minimum.

**Symbols:** $W_{a,\imath}$ the three $\mathrm{SU}(2)_L$ connections with $a=1,2,3$ and $\imath$ the spacetime index, $B_{\imath}$ the $\mathrm{U}(1)_Y$ connection, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath}W_{c,\jmath}$ and $B_{\imath\jmath}$ their field strengths, $\omicron_{\mathrm{hgs}}$ the complex doublet, $\tau_a$ the three generators in the doublet, $[\tau_a,\tau_b]=i\varepsilon_{abc}\tau_c$ (so $T_3$ has eigenvalues $\pm\tfrac12$), $g$ and $g_{\mathrm Y}$ the couplings, $Y_{\mathrm{hch}}=+\tfrac12$ the doublet's hypercharge, and $\digamma_{\mathrm{qt}}$ the quartic coupling.

The action, in four terms:

$$
S=\int\mathrm{d}^4x\,\Bigl\{-\tfrac14W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14B_{\imath\jmath}B_{\imath\jmath}+(D_{\imath}\omicron_{\mathrm{hgs}})^{\dagger}D_{\imath}\omicron_{\mathrm{hgs}}-V(\omicron_{\mathrm{hgs}})+\mathcal{L}_{\mathrm{matter}}\Bigr\},
$$

with $D_{\imath}\omicron_{\mathrm{hgs}}=(\partial_{\imath}+ig\tau_aW_{a,\imath}+ig_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath})\omicron_{\mathrm{hgs}}$, $V(\omicron_{\mathrm{hgs}})=-\mu^2\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}}+\digamma_{\mathrm{qt}}(\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}})^2$ with $\mu^2>0$, and $\mathcal{L}_{\mathrm{matter}}$ the fermion kinetic terms and Yukawa couplings, which the article names and does not expand.

One convention is a warning: the corpus carries the $\mathrm{U}(1)$ connection and the $\mathrm{SU}(2)$ group exactly — the compact factor being the unit real quaternions $\mathrm{Spin}(3)=S^3$ — but not the way electroweak theory uses that group, so the group is the algebra's and the representation is imported.

## The Load-Bearing Ideas

### 1. One action, two phases, and why the same action has them

The potential's minimum sits at $\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}}=\mu^2/2\digamma_{\mathrm{qt}}\equiv v^2/2$ — a circle of minima and not a point. If $\mu^2<0$ the minimum is at $\omicron_{\mathrm{hgs}}=0$ and the ground state is symmetric; if $\mu^2>0$ it is not; the action does not change.

In the unitary chart, $\omicron_{\mathrm{hgs}}=\frac{1}{\sqrt2}\binom{0}{v+h}$ with $h$ the physical scalar, the gradient term becomes

$$
(D_{\imath}\omicron_{\mathrm{hgs}})^{\dagger}D_{\imath}\omicron_{\mathrm{hgs}}\supset\frac{v^2}{8}\Bigl[g^2((W_{1,\imath})^2+(W_{2,\imath})^2)+(gW_{3,\imath}-g_{\mathrm Y}B_{\imath})^2\Bigr]+\frac{\hat g^2 v}{2}h\,W_+W_-+\cdots,
$$

a mass term for $W_\pm=(W_1\mp iW_2)/\sqrt2$ and $Z=(gW_3-g_{\mathrm Y}B)/\sqrt{g^2+g_{\mathrm Y}^2}$, and none for $A=(g_{\mathrm Y}B+gW_3)/\sqrt{g^2+g_{\mathrm Y}^2}$: the masses are $m_W=\hat g\,v/2$, $m_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_A=0$.

The display is not a fixing term and not a quantisation: it is the same action evaluated at a chosen vacuum with the scalar's fluctuations kept, and the chart is called unitary because it keeps only the physical scalar — the quantised theory's $R_\xi$ charts are a different construction and are not in this article.

### 2. The variation gives three equations and four constraints

Varying $W_{a,\imath}$ and $B_{\imath}$ gives $D_{\imath} W_{a,\imath\jmath}=J_{a,\jmath}$ and $\partial_{\imath} B_{\imath\jmath}=J_{Y,\jmath}$ with the covariant divergence on the left because the field strength is non-abelian; varying $\omicron_{\mathrm{hgs}}^{\dagger}$ gives the covariant Klein–Gordon equation $D_{\imath} D_{\imath}\omicron_{\mathrm{hgs}}=-\partial V/\partial\omicron_{\mathrm{hgs}}^{\dagger}$; varying the fermions gives their covariant Dirac equations.

Taking the time components gives Gauss's law for each generator — four constraints and not evolution equations — and the divergence of the spatial equations reproduces them, because the currents are covariantly conserved by the matter equations.

What the variation does not give: the ghost terms, the fixing terms or the BRST structure, which belong to the quantised theory this family does not contain.

### 3. The count is preserved: twelve modes before and after

Before breaking: four connections, two polarisations each if massless — eight; one complex doublet, four real scalars; total twelve. After breaking: three massive vectors, three polarisations each — nine; one massless vector, two — two; one physical scalar — one; total twelve.

The constraint is not the choice of representative: the constraint is the action's content, the choice of representative is a selection — and the unitary chart fixes that selection by putting the Goldstone modes inside the vectors. A massive vector's time component is still constrained, so its three polarisations are two transverse and one longitudinal, the longitudinal one being the Goldstone mode in this chart. The corpus can therefore state the Higgs mechanism as a count and not as a mechanism.

### 4. The masses are couplings times a vacuum value, and that forbids treating them as parameters

The hand check: expanding the doublet at its minimum, the $W$ parts of the gradient term give $\frac{\hat g^2v^2}{8}[(W_1)^2+(W_2)^2]$, which is the mass term, and the $1/\sqrt2$ is already inside $\omicron_{\mathrm{hgs}}$.

What follows without a further assumption: the ratio $m_W/m_Z=\cos\theta_W$ with $\tan\theta_W=g_{\mathrm Y}/g$; the photon's masslessness, because $A$ is the direction the doublet does not see; and the $W$'s and $Z$'s coupling to the scalar, $\frac{\hat g^2 v}{2}hW_+W_-=2M_W^2hW_+W_-/v$, which uses the same $v$.

What the claim forbids: treating the vector masses as independent parameters and then adding a scalar with a tuned coupling — the action has one $v$, one $g$, one $g_{\mathrm Y}$, and the masses and trilinear couplings are all read from them.

### 5. Three currents, one of which survives the breaking

The $\mathrm{SU}(2)$ currents $J_{a,\imath}$ and the hypercharge current $J_{Y,\imath}$ are conserved in the unbroken phase; after breaking the three combinations corresponding to broken generators are not, and $Q=T_3+Y$ is.

A current survives the breaking if its generator annihilates the vacuum: the vacuum is neutral under $Q$ and not under $T_1$, $T_2$ or $T_3-Y$ separately, so exactly one combination of the four generators leaves it invariant — the same statement as the photon's masslessness, read on the currents.

The sign of the electric charge is the sign of the eigenvalue of $Q$, with $Q$'s normalisation fixed by $Y_{\mathrm{hch}}=+\tfrac12$ and $T_3=\pm\tfrac12$: the electron sits in the lepton doublet with hypercharge $-\tfrac12$ and $T_3=-\tfrac12$, and the two sum to $-1$. The energy density is the sum of the connections', the scalar's and the fermions'; in the broken phase the vector masses contribute $\frac12m^2A_0^2$ terms, positive term by term, with no cross term of indefinite sign.

### 6. What is added, what is relabelled, and where the article stops

Adds: the two phases as one action, the mass relation as a computation, and the count as a consequence of the constraints and the orbit — each checkable from the displays and none needing a quantisation. Relabels: the corpus's electroweak statements — group, hypercharge, doublet, potential, masses, quotient, parity lock — are all recoverable from the action, and the action adds no number to them.

What it does not reach, and this family does not either: the quantised theory — the fixing of the representative and the ghosts, the $R_\xi$ charts, the Ward identities, the running of $g$ and $g_{\mathrm Y}$, the oblique parameters, the precision observables. The honest sentence: this family's electroweak content is a classical connection theory with a classical breaking, exact and checkable, and it is not the Standard Model; the gap is quantisation.

## Five-Sentence Summary

1. The unbroken action is the $\mathrm{SU}(2)\times\mathrm{U}(1)$ connection action with one complex doublet and its potential, and varying it gives the Yang–Mills and Maxwell equations, the covariant Klein–Gordon equation and four Gauss laws.
2. The two phases are two positions of the same potential's minimum, and at $\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}}=\mu^2/2\digamma_{\mathrm{qt}}=v^2/2$ the gradient term becomes $m_W=\hat g\,v/2$, $m_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_A=0$.
3. The mode count is preserved, twelve before and twelve after, because the three Goldstones become the longitudinal polarisations, so the Higgs mechanism is a count rather than a mechanism.
4. The masses are couplings times one vacuum value, which also fixes $m_W/m_Z=\cos\theta_W$ and the trilinear coupling $2M_W^2hW_+W_-/v$ and forbids treating the masses as independent parameters.
5. Of the four generators only $Q=T_3+Y$ annihilates the vacuum, so only its current survives, and the article stops at the classical theory — the gap to the Standard Model is quantisation.

## One-Sentence Version

One classical $\mathrm{SU}(2)\times\mathrm{U}(1)$ action with a doublet holds both electroweak phases, its minimum producing $m_W=\hat g\,v/2$ and $m_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ from one vacuum value, preserving the twelve-mode count and leaving exactly one unbroken current $Q=T_3+Y$ — exact and checkable, but not the Standard Model, because quantisation is absent.

## What This Simplification Omits

- The introduction's framing of what the corpus has and lacks, the conventions section in full, the discussion of why each term is what it is, the boundary-term paragraph, the notation table and the further reading.

Kept: the claim; the symbol list; the full action with the covariant derivative, the potential and $\mathcal{L}_{\mathrm{matter}}$; the $\mathrm{Spin}(3)=S^3$ warning; the circle of minima and both signs of $\mu^2$; the unitary-chart expansion with $W_\pm$, $Z$, $A$ and all three masses; the "not a fixing term" qualification; all three variations; the four Gauss laws and their reproduction; the absent ghosts and BRST; the full twelve-to-twelve count; the constraint-versus-representative distinction; the massive-vector polarisation remark; the $v^2/8$ hand check; the ratio, photon masslessness and trilinear coupling; the prohibition on independent masses; the current survival argument with $T_1$, $T_2$, $T_3-Y$; the electron's charge arithmetic; the positive energy terms; the adds-and-relabels ledger; and the excluded quantised theory with its list.
