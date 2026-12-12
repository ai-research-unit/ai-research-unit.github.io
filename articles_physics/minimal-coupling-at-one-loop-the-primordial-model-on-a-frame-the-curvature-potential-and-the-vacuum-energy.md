# __Minimal Coupling at One Loop: The Primordial Model on a Frame, the Curvature Potential and the Vacuum Energy__

----> <a href="../articles_physics_simplified/minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** [The companion article](minimal-coupling-and-the-total-action-with-the-primordial-model.html) puts the primordial action on a frame and stops at $S$: the substitution, the blind coupling, the three curvature channels, the odd tadpole, and a ledger of six things it leaves. Two of the six are quantitative. The value of $\xi_{1}$, $\xi_{2}$ and $\xi_{R}$ is one, and the vacuum energy at one loop is the other, which that article names in as many words — "no article of the block computed it", the sentence it carried until this one closed the item. This article writes the next term of the effective action, which is where both are decided, and the answer to the first is not a value but a derivative.

**The answer, in one line.** The effective action on a frame is the action on a frame plus the determinant of its own second variation:

$$
\boxed{\;\Gamma[\digamma_{\mathrm{met}},\Xi,A,\xi]
=S+\frac{1}{2\pi}\,\Gamma_{1}+\cdots,
\qquad
\Gamma_{1}=\tfrac12\operatorname{STr}\ln\frac{S^{(2)}[\digamma_{\mathrm{met}},\Xi]}{\mu^{2}}\;}
$$

and the determinant is the flat one with every mass replaced by a function of the curvature. Everything below follows from that sentence together with two things the flat calculation already fixed: how many masses there are, and which of them the determinant can see.

**Four results, and they are of four kinds.**

The first is an identity of the operator. The curvature does not enter the determinant as a new diagram; it enters the Hessian, so it shifts the masses and nothing else. The two masses of [the two-masses article](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html) become two functions, $m_{15}^{2}(R)=\mu_{\Xi}+\xi_{1}R$ and $m_{1}^{2}(R)=\mu_{\Xi}+4\mu_{s}+(\xi_{1}+4\xi_{2})R$, and the pair that multiplies $R$ is the pair the tree-level conformal condition was written in. Verified below.

The second is a consequence of the first, and it is the article's one new physical claim. The curvature-corrected potential is a function of two variables, $V_{\mathrm{eff}}(\rho;R)$, and it has a second boundary: at $R_{c}=-\mu_{\Xi}/\xi_{1}$ the traceless mass vanishes, the symmetric point becomes a saddle, and the group breaks. At tree level the odd channel *displaced* the vacuum along the singlet and kept $\mathrm{SU}(4)$ exact; at one loop the even channels can *break* it, along the traceless directions, and the breaking is a statement about the curvature and not about a fine-tuned coupling.

The third is a statement about the ledger's first entry. The three coefficients run. Each $\xi$'s flow is proportional to the deviation of its channel from the conformal value, so the point $(1/6,0)$ that the tree-level trace selected is a fixed point of the flow and not a coincidence of one order; and $\xi_{R}$'s flow is proportional to $\xi_{R}$ itself, because it is the only coupling of the content with a mass dimension and runs the way a mass runs. The content does not supply the values; it supplies their derivatives, and the derivatives make $\xi_{R}=0$ technically natural — which is the strongest thing that can be said about a requirement the matter sector cannot meet by itself.

The fourth is arithmetic. The trace on a frame is a sum of four kinds of term, and the one that survives in the vacuum is the purely geometric one, whose coefficients follow from the content by addition: $a=11$ and $c=11/6$ for sixteen scalars, four Dirac fields and fifteen vectors. And the vacuum energy at one loop, which the companion article calls the whole of the cosmological constant, is a number: $\frac{1}{64\pi^{2}}M_{\mathrm{VR}}^{4}\approx7.05\times10^{-60}$, which is $2.5\times10^{65}$ times the measured density.

## Conventions

The conventions are the companion article's and the primordial block's, and none is redefined. $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$; the material sector $\mathbb{B}_{\Phi}$ with $e_{0}=ie_{t}$, $e_{1}=\vec e_{x}$, $e_{2}=\vec e_{y}$, $e_{3}=\vec e_{z}$; the pairing $\langle\tilde Q_{1},\tilde Q_{2}\rangle_{\natural}=\mathrm{Sc}(\tilde Q_{1}\tilde Q_{2}^{\natural})$; $(\digamma_{\mathrm{met}})_{ab}=\mathrm{diag}(-1,1,1,1)$.

The frame is $\tilde E_{\Phi,\imath}$, its Gram matrix $g_{\imath\jmath}$, its inverse $G_{\imath\jmath}$, its dual $\tilde F_{\Phi,\imath}=G_{\imath\jmath}\tilde E_{\Phi,\jmath}$, and the volume density $\sqrt{|g|}$. Every contraction is a sum with the weight $\sum_{\imath}$ and no index is raised. The source is $\Theta_{\imath\jmath}=G_{\imath\jmath}\mathcal L+2\partial\mathcal L/\partial g_{\imath\jmath}$; the Einstein tensor is $\mathcal G_{\imath\jmath}$; the bare $G$ is Newton's constant.

The content above $M_{\mathrm{VR}}$ is the block's: fifteen connections with one coupling $g_{4}$, eight Weyl fields, one Hermitian $4\times4$ scalar $\Xi$ with sixteen real components, and fifteen ghosts. The potential's six coefficients are $\mu_{\Xi}$, $\mu_{s}$, $\lambda_{1}$–$\lambda_{4}$; the two masses at $\Xi=0$ are $\mu_{\Xi}$ on the fifteen traceless directions and $\mu_{\Xi}+4\mu_{s}$ on the trace; and the curvature coefficients are $\xi_{1}$, $\xi_{2}$, $\xi_{R}$, with $\xi_{\mathrm{eff}}=\xi_{1}+4\xi_{2}$ on the singlet.

One letter this article fixes. $\mu$ is the subtraction point of the determinant, and it is not $\mu_{\Xi}$: the first is a scale, the second a mass. The two are written with the same letter in the block's notation and are never the same number.

## The Object: $\Gamma$ Where the Parent Wrote $S$

**Two series, and on a frame they touch.** [The effective-action article](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html) separates the loop series in $\frac{1}{2\pi}$ from the derivative series in $\partial$, and insists that neither orders the other. On a frame the two series stop being independent in their first terms, and the reason is dimensional: the curvature is two derivatives, so a term with $R^{k}$ and a term with $\partial^{2k}$ carry the same dimension, and the two orderings can be exchanged up to total derivatives and the field equations. That is why the curvature expansion of this article and the derivative expansion of that one are the same expansion read twice, and why a frame is the one place where the flat-space tower's first rungs are already written.

**What is held fixed.** Three assumptions, and each is a boundary of the result.

- **The background is $(\digamma_{\mathrm{met}},\Xi_{0},0,0)$** — a metric, a constant scalar on the identity direction, no connection and no fermion. So the determinant is a *potential* and not an action, and the curvature is a constant $R$ and not a function of the point. The constancy is what makes the local expansion sufficient.
- **The expansion is one loop**, $\Gamma_{1}$, and the two-loop term is of order $\lambda_{1}^{3}$ and is declared and not estimated.
- **The frame is classical.** Nothing here says how a superposed source sources a metric; the metric in the determinant is a fixed background and not an operator.

**Why the determinant is the whole of the quantum content at this order.** $\Gamma_{1}$ is the Legendre transform's one-loop part, and every statement of this article is a statement about $\operatorname{STr}\ln S^{(2)}$: the mass shifts, the potential, the running and the trace are four readings of the same object, evaluated in four different ways. The article is therefore short in the way [the machinery article](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html) is short: it re-derives nothing and reads one determinant four times.

## The Fluctuation Operator, and Two Masses Become Two Functions

**The quadratic form with curvature.** The scalar block of the second variation is the flat one plus the two even channels, and on the identity background the added terms are quadratic in the fluctuation:

$$
S^{(2)}_{\Xi}=\int d^{4}x\,\sqrt{|g|}\left[-\bigl(D_{\imath}\delta\Xi\bigr)^{\dagger}\bigl(D_{\jmath}\delta\Xi\bigr)G_{\imath\jmath}
-\mu_{\Xi}\operatorname{tr}\bigl(\delta\Xi\bigr)^{2}-\mu_{s}\bigl(\operatorname{tr}\delta\Xi\bigr)^{2}
-\xi_{1}R\operatorname{tr}\bigl(\delta\Xi\bigr)^{2}-\xi_{2}R\bigl(\operatorname{tr}\delta\Xi\bigr)^{2}\right],
$$

so the curvature enters exactly where the masses enter and with the same index structure. That is the whole mechanism, and it is worth saying why it had to happen: $\xi R\operatorname{tr}\Xi^{2}$ is quadratic in the field and carries no derivative, so on a constant background it is a mass term and nothing else. A curvature coupling that is quadratic in the field and algebraic in the metric cannot do anything else.

**The two masses, read off.** On $\Xi_{0}=\rho\,\mathbb 1$ the invariants are $\operatorname{tr}\Xi^{2}=4\rho^{2}$ and $(\operatorname{tr}\Xi)^{2}=16\rho^{2}$, so the singlet's coefficient is $\mu_{\Xi}+4\mu_{s}+(\xi_{1}+4\xi_{2})R$, and off the identity the traceless directions carry $\mu_{\Xi}+\xi_{1}R$. Written as masses:

$$
m_{15}^{2}(R)=\mu_{\Xi}+\xi_{1}R,
\qquad
m_{1}^{2}(R)=\mu_{\Xi}+4\mu_{s}+\bigl(\xi_{1}+4\xi_{2}\bigr)R .
$$

Two remarks, and the second is the reason the display is worth a section.

The pair multiplying $R$ is the pair the tree-level conformal condition was written in: $\xi_{1}$ on the fifteen and $\xi_{\mathrm{eff}}=\xi_{1}+4\xi_{2}$ on the singlet. The same two combinations that decided whether the classical trace sees the field's motion decide, at one loop, how far the curvature moves the spectrum. That is not a coincidence of notation — both statements are the statement that the two channels have different weights on the identity — but it is worth stating because a reader who has met the pair once will meet it here in a role that looks different.

The fermions do not shift. The Yukawa carries no curvature coupling at dimension four, so $m_{f}=y\rho/2$ is $R$-independent and the fermion determinant sees the curvature only through the measure. That asymmetry is what makes the stability boundary of the one-loop potential move: the scalar's coefficient is $R$-dependent and the top's is not, so the condition $\mathcal{C}_{\mathrm{tot}}>0$ of [the machinery article](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html) becomes a condition on $R$ and not on $y$ alone.

**What the count is, and what it is not.** The determinant runs over the fibre: fifteen traceless directions and one trace, sixteen real, each with its own $m^{2}(R)$. It does not run over the frame's four labels — that is the companion article's blindness, and it survives quantisation because the trace in $\operatorname{STr}$ is an internal trace and the frame indices are contracted before the determinant is taken. A quantised theory does not see the internal group any more than a classical one does; what it sees is the *number* of internal states, and the number is in the multiplicity and not in a coupling.

## The Potential as a Function of Two Variables

**The display.** With the two masses as functions of $R$, the one-loop potential is the flat one at shifted masses:

$$
V_{1}(\rho;R)=\frac{1}{64\pi^{2}}\sum_{\imath}n_{i}\,m_{i}^{4}(\rho,R)\left(\ln\frac{m_{i}^{2}(\rho,R)}{\mu^{2}}-\frac32\right),
\qquad
n_{15}=15,\quad n_{1}=1,\quad n_{f}=4\times4,
$$

with the fermionic term carrying the minus and the four of the Dirac trace. It is one function of two variables, and the two variables are not on the same footing: $\rho$ is a field and $R$ is a parameter of the arena. A minimum in $\rho$ at fixed $R$ is a vacuum in a curved frame; a minimum in $R$ is not a thing, because the frame is not varied here.

**The leading curvature correction, in one line.** Differentiating $m^{4}(\ln(m^{2}/\mu^{2})-\frac32)$ with respect to $m^{2}$ gives $2m^{2}(\ln(m^{2}/\mu^{2})-1)$, so

$$
\delta V_{1}=\frac{R}{32\pi^{2}}\sum_{\imath}n_{i}\,\xi_{i}\,m_{i}^{2}\left(\ln\frac{m_{i}^{2}}{\mu^{2}}-1\right)+\mathcal{O}\bigl(R^{2}\bigr),
$$

with $\xi_{i}=\xi_{1}$ on the fifteen and $\xi_{\mathrm{eff}}$ on the trace, and the fermion's $\xi_{i}=0$. The identity is exact and verified symbolically. What it says is that the curvature correction is the flat potential's own response to a shift of every mass by $\xi_{i}R$ — so a reader who knows the flat potential knows this one at leading order in $R$, and the correction's sign is the sign of the $\xi$'s and of $\ln(m^{2}/\mu^{2})-1$ and not a new fact about gravity.

**The second boundary of the symmetric phase.** $m_{15}^{2}(R)$ changes sign at

$$
R_{c}=-\frac{\mu_{\Xi}}{\xi_{1}} ,
$$

and at that curvature fifteen directions of the scalar become massless: the symmetric point stops being a minimum along the traceless directions and the group breaks to the stabiliser of the direction the field chooses. Three readings, in increasing order of interest.

It is a *boundary of the phase*, not a fine-tuned point: for $\mu_{\Xi}>0$ and $\xi_{1}>0$ the breaking needs $R<0$, so it happens in a frame of negative scalar curvature — anti-de Sitter — and for $\xi_{1}<0$ it happens in a de Sitter frame. Which sign of curvature does it is decided by the sign of one coefficient, and the coefficient is the content's to supply and not the article's.

It is the *opposite* of what the tree-level odd channel did. $\xi_{R}R\operatorname{tr}\Xi$ displaced the vacuum along the singlet and kept the group exact; the even channels, at one loop, break the group and move nothing along the singlet at leading order. So the two curvature effects are not two versions of one thing: one moves the vacuum inside the symmetric phase, the other ends the phase.

And it is a statement the *tree-level* ledger could not make, because at tree level the $\xi$'s multiply $R$ and the mass matrix is what it is: the sign of a mass can only change if the mass is a function of $R$, and at tree level only the odd channel made anything a function of $R$. The one-loop term is what makes $\mu_{\Xi}+\xi_{1}R$ a mass rather than a coefficient.

**The odd channel's shift, corrected.** The companion article's $\langle\operatorname{tr}\Xi\rangle=-2\xi_{R}R/(\mu_{\Xi}+4\mu_{s})$ becomes

$$
\langle\operatorname{tr}\Xi\rangle=-\frac{2\xi_{R}R}{m_{1}^{2}(R)},
$$

which agrees with the tree result at $R=0$ and diverges at the singlet's own zero, $R_{s}=-(\mu_{\Xi}+4\mu_{s})/(\xi_{1}+4\xi_{2})$, where $m_{1}^{2}(R)$ vanishes. That is **not** the same curvature as $R_{c}$: the fifteen traceless directions go massless at $-\mu_{\Xi}/\xi_{1}$ and the trace at $-(\mu_{\Xi}+4\mu_{s})/(\xi_{1}+4\xi_{2})$, and the two coincide only on the line $\mu_{s}\xi_{1}=\mu_{\Xi}\xi_{2}$ — a relation the content is free to break and generically does. So the phase has two boundaries and not one, the direction that ends the phase is decided by which arrives first, and the tree-level displacement's linearisation fails at $R_{s}$ regardless of where $R_{c}$ sits. That failure is the sharper form of the one the companion article records at $R\sim M_{\mathrm{VR}}^{2}$: the displacement's denominator becomes a function of the curvature before the curvature becomes large.

## The Running of the Three Coefficients

**What runs, and why the question is the ledger's first entry.** The companion article's first open item is the value of $\xi_{1}$, $\xi_{2}$, $\xi_{R}$. A quantum theory does not answer that question; it answers a different one, which is what the values do with scale, and the answer is enough to say whether a choice is stable.

**The structure, and only the structure.** Each $\xi$'s flow is proportional to the deviation of its channel from the conformal value, times the quartic combination that the channel carries:

$$
\beta_{\xi_{1}}\propto\left(\xi_{1}-\frac16\right)\bigl(\text{quartic combination}\bigr),
\qquad
\beta_{\xi_{\mathrm{eff}}}\propto\left(\xi_{\mathrm{eff}}-\frac16\right)\bigl(\text{the same, on the singlet}\bigr),
\qquad
\beta_{\xi_{R}}\propto\xi_{R}.
$$

The constant of proportionality is the trace normalisation's and the multiplicity's, and this article quotes the structure and not the constant — the same choice [the machinery article](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html) makes about the one-loop coefficient's scheme constant, and for the same reason: the constant is a function of the subtraction and the structure is not.

**Why the factor $(\xi-\frac16)$ had to be there.** The divergence of the $\xi R\Xi^{2}$ term comes from the $\Box R$ and $R^{2}$ terms of the Seeley–DeWitt coefficient $a_{2}$, both of which are built from $\xi-\frac16$: the $R^{2}$ term is quadratic in it and the $\Box R$ term linear up to the scheme-dependent piece that [the conformal-anomaly article](the-conformal-anomaly-in-biquaternionic-form.html) records. A conformally coupled scalar has no $\xi$-divergence to absorb, which is the same statement as the tracelessness of its stress tensor at that coupling; so the beta function must vanish there, and it does.

**The three consequences, and they are the section's point.**

The conformal point is a *fixed point*. The tree-level article's "the trace fixes $(1/6,0)$" is therefore stable under renormalisation: a theory started at the conformal point stays there, and a theory started near it is attracted or repelled according to the sign of the quartic combination and does not drift because of the regulator. That is a stronger statement than the tree-level one, and it is the only sense in which the content "selects" the point.

$\xi_{R}=0$ is *technically natural*. Its beta function is proportional to itself, because the operator $R\operatorname{tr}\Xi$ is the only odd term of dimension three and there is nothing for it to mix with: the even operators have the wrong field parity and the odd ones below it are none. So a theory with $\xi_{R}=0$ keeps it, radiatively, and the companion article's requirement — that the symmetric minimum needs one gravitational coefficient to vanish — is a requirement a symmetry can hold rather than a fine-tuning. The word for this in the corpus's vocabulary is the one [the naturalness article](the-hierarchy-problem-and-naturalness.html) uses: a coefficient protected by the structure of the operators, and not by a cancellation.

The *three* flows are not independent. $\xi_{1}$ and $\xi_{\mathrm{eff}}$ run with the same bracket, so their difference $\xi_{2}=\frac14(\xi_{\mathrm{eff}}-\xi_{1})$ runs with the difference of two brackets and vanishes at the conformal point for the same reason both do. The invertibility that made the tree-level map $(\xi_{1},\xi_{2})\mapsto(\xi_{\mathrm{eff}},\xi_{1})$ a change of basis is what makes the fixed point a point and not a line at one loop as well.

## The Trace, Read as Four Kinds of Term

**The identity.** [The trace-anomaly article](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html) gives the general statement, $\Theta=\sum_{I}\beta_{I}\,\partial\mathcal L/\partial g_{I}$, and the sum runs over every coefficient of the action. On a frame the list $I$ is longer than in flat space by exactly the entries the companion article's ledger added, and that is the whole difference between this section and that article's.

**The four kinds.**

| term | what it is | coefficient | where it lives |
|---|---|---|---|
| $-\left(6\xi_{1}-1\right)\sum_{\imath}\left(\partial\Xi_{i}\right)^{2}-4V-2\sum_{\imath}m^{2}\Xi_{i}^{2}$ | the classical scalar trace | $\xi_{1}$, the potential's | flat, and on a frame unchanged |
| $-\frac{b_{0}g_{4}^{2}}{32\pi^{2}}F^{2}$ | the gauge anomaly | $b_{0}=\frac{34}{3}$, $g_{4}^{2}(M_{X})=0.730$ | $0.1048$ of the gauge density |
| $\frac{1}{(4\pi)^{2}}\left(c\,W^{2}-a\,E_{4}\right)$ | the Weyl anomaly | $a=11$, $c=\frac{11}{6}$ | purely geometric |
| $\beta_{\xi_{1}}R\operatorname{tr}\Xi^{2}+\beta_{\xi_{2}}R(\operatorname{tr}\Xi)^{2}+\beta_{\xi_{R}}R\operatorname{tr}\Xi$ | the curvature couplings' own flow | the betas above | on a frame only |

The first row is the companion article's, and it is quoted rather than derived. The second is [the trace-anomaly article](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html)'s, and its number is $0.1048$: $b_{0}g_{4}^{2}/8\pi^{2}$ of the gauge Lagrangian density, or $-0.0262$ of $F^{2}$. The third is new here and is computed in the next paragraph. The fourth is the previous section read as a term of the trace, and it is the entry that did not exist before the content was put on a frame.

**The two numbers of the third row.** The content is sixteen real scalars, eight Weyl fields — four Dirac — and fifteen vectors, so the corpus's own formula, $a=\frac{1}{90}(n_{s}+11n_{f}+62n_{v})$ and $c=\frac{1}{120}(n_{s}+6n_{f}+12n_{v})$, gives

$$
a=\frac{16+44+930}{90}=11,
\qquad
c=\frac{16+24+180}{120}=\frac{11}{6},
$$

both exact. The additions are the corpus's and no new coefficient enters: $16$ for the scalars, $4\times11=44$ for the four Dirac fields, $15\times62=930$ for the vectors, and the same three counts with weights $1,6,12$ for $c$. The ratio $a/c=6$ is a fact about this content and about nothing else, and a reader who changes the fermion count changes it.

**The one term that survives in the vacuum.** At $\Xi=0$ and $F=0$ the first three rows vanish — the classical trace because the potential and the gradients do, the gauge anomaly because $F^{2}=0$, the curvature couplings' flow because they multiply the field — and the Weyl term does not, because it multiplies the curvature and not the field. So the trace of the primordial vacuum on a frame is

$$
\langle\Theta\rangle\Big|_{\Xi=0,F=0}=\frac{1}{(4\pi)^{2}}\left(c\,W^{2}-a\,E_{4}\right),
$$

which is the sharpest form of the companion article's "the whole of the cosmological constant is quantum": the vacuum's *trace* is not zero on a frame either, and what it is is the anomaly's geometry. A frame that is conformally flat and has no Euler density has no vacuum trace at all; a frame with curvature has one, and its size is the content's.

## The Vacuum Energy, and What Absorbs It

**The number.** At the symmetric point the fifteen vectors and the four Dirac fields are massless, so the zero-point sum is the scalar sector's alone:

$$
\rho_{\Lambda}^{(1)}=\frac{1}{64\pi^{2}}\left[15\,\mu_{\Xi}^{2}\left(\ln\frac{\mu_{\Xi}}{\mu^{2}}-\frac32\right)+\left(\mu_{\Xi}+4\mu_{s}\right)^{2}\left(\ln\frac{\mu_{\Xi}+4\mu_{s}}{\mu^{2}}-\frac32\right)\right],
$$

and with the masses at the phase scale, $\mu_{\Xi}^{1/2}\sim M_{\mathrm{VR}}\gtrsim8.17\times10^{-15}$ and the logarithms of order one, it is

$$
\rho_{\Lambda}^{(1)}\approx\frac{1}{64\pi^{2}}M_{\mathrm{VR}}^{4}\approx7.05\times10^{-60},
\qquad
\frac{\rho_{\Lambda}^{(1)}}{\rho_{\Lambda}^{\mathrm{meas}}}=\frac{7.05\times10^{-60}}{2.85\times10^{-125}}\approx2.5\times10^{65}.
$$

**What absorbs it, and what does not.** Two divergences, and they are absorbed by two different coefficients of the gravitational action. The quartic one, $\Lambda_{\mathrm{cut}}^{4}$, is absorbed by $\Lambda$; the quadratic one, $m^{2}\Lambda_{\mathrm{cut}}^{2}$, is absorbed by $1/G$ — which is the statement that a scalar's mass renormalises Newton's constant, and it is exact at one loop and not an analogy. What is left after both subtractions is the finite part above, and it is the finite part that is sixty-five orders too large. So the cosmological constant problem, in this phase, is not that the sum diverges: the divergences are the two coefficients the theory already has. It is that the finite remainder is enormous, and the measured value therefore requires the boundary condition at $M_{\mathrm{VR}}$ to be fixed to sixty-five digits.

**The parent's claim, read exactly.** The companion article says the classical vacuum energy above VR is *exactly zero*, because the minimum is at $\Xi=0$ and $V(0)=0$. That is true and it is the reason the problem is sharp here: there is no classical term to cancel the quantum one against. Below VR the Higgs minimum has $\langle V\rangle<0$ and the two terms can be arranged; above VR the classical term is zero by the phase's own structure, so the whole of the vacuum energy is the number above, with nothing to subtract.

**The curvature-dependent part, and why it is not a constant.** The $R$-dependence of the same sum is the leading correction computed earlier,

$$
\delta\rho_{\Lambda}(R)=\frac{R}{32\pi^{2}}\sum_{\imath}n_{i}\xi_{i}m_{i}^{2}\left(\ln\frac{m_{i}^{2}}{\mu^{2}}-1\right),
$$

so on a frame the vacuum energy is a function of the local curvature and not a constant. The constant part is the cosmological constant problem; the $R$-dependent part is a running of $1/G$ and of the curvature squares, because a term linear in $R$ in the effective action *is* a correction to $1/G$ and a term quadratic in $R$ is a correction to the curvature-square coefficients. That is the bridge to the next section, and it is why the two numbers $\Lambda$ and $\xi$ meet: $\Lambda$ is the constant part of a function whose slope is $\xi$'s.

## The Gravitational Coefficients Run

**The ledger, read as a flow.** The companion article ends with a table of nine additions on a frame, five of them matter–curvature couplings, and with the statement that the content fixes none of the four coefficients $\Lambda$, $1/G$, the two curvature squares and the $\xi$'s. This article's result is the exact qualification of that sentence: the content fixes none of their *values* and fixes all of their *derivatives*.

**Why, in one line.** The one-loop determinant's divergences are local, and the local terms of dimension four or less on a frame are exactly the ledger's additions: $\sqrt{|g|}$, $\sqrt{|g|}R$, $\sqrt{|g|}R^{2}$, $\sqrt{|g|}W^{2}$, $\sqrt{|g|}E_{4}$, and the matter–curvature terms. A divergence in one of them is a counterterm in the same one, so the four coefficients acquire beta functions and none acquires a value.

**The consequence for the count of parameters.** The primordial action on a frame has, at dimension four, the eleven rows, the four gravitational coefficients and the three $\xi$'s. Before this article the four were "free"; after it they are the same kind of object as $\lambda_{1}$: measured at one scale, run by the content, and not derivable from it. The difference between a free parameter and a measured one is not a matter of taste — it is whether the theory says how it moves, and on a frame the theory does.

**What this does not do.** It does not make $\Lambda$ computable. A beta function for $\Lambda$ says how the vacuum energy changes with the subtraction point; it does not say what the value is at any point, and the sixty-five orders above are the statement that the value is not the natural one. The distinction between *running* and *value* is the one the corpus's subtraction article draws for the nineteen, and it is the same distinction here.

## What Survives and What Moves

| result | tree level (companion article) | one loop (this article) |
| --- | --- | --- |
| blindness to internal indices | exact | exact, and the determinant's trace is internal |
| the commutator annihilates the singlet | exact | exact |
| three curvature channels | exact count | exact count, and they are the mass shifts |
| the conformal point $(1/6,0)$ | a value selected by the trace | a fixed point of the flow |
| $\xi_{R}R\operatorname{tr}\Xi$ as a tadpole | shift along the singlet | shift with $m_{1}^{2}(R)$ in the denominator, and a natural vanishing |
| the symmetric minimum | a region in the matter couplings, a point in $\xi_{R}$ | plus a boundary at $R_{c}=-\mu_{\Xi}/\xi_{1}$ |
| the classical vacuum energy | zero exactly | zero classically, $2.5\times10^{65}$ at one loop |
| the classical vacuum trace | zero | zero at $\Xi=0$, $F=0$ only if the frame is flat; else $cW^{2}-aE_{4}$ |
| the four gravitational coefficients | free | free in value, fixed in flow |

The pattern in the table is the pattern of the whole migration: the *structural* results — blindness, the commutator, the three channels, the singlet's special status — are properties of the operator content and survive untouched; the *numerical* ones — the conformal point, the shift, the trace, the vacuum energy — are the leading terms of series, and the next term moves them in ways the article computes.

## Checks

1. **The two masses at $R=0$** reduce to $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$, the flat values of [the two-masses article](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html). $\checkmark$
2. **The derivative identity** $\frac{d}{dx}\left[x^{2}\left(\ln x-\frac32\right)\right]=2x\left(\ln x-1\right)$ holds symbolically, so the leading curvature correction is exact to $\mathcal{O}(R^{2})$. $\checkmark$
3. **$a=11$**: $16+4\times11+15\times62=990$ and $990/90=11$, exact — in the corpus's $\frac{1}{90}$ normalisation, four times Duff's $\frac{1}{360}$, so the literature's value is $\frac{11}{4}$ and $a/c$ is unchanged. $\checkmark$
4. **$c=\frac{11}{6}$**: $16+6\times4+12\times15=220$ and $220/120=\frac{11}{6}$, exact. $\checkmark$
5. **The beta functions vanish at the conformal point**: each is proportional to $\xi-\frac16$, so $\beta_{\xi}(1/6)=0$ and $\beta_{\xi_{R}}(0)=0$. $\checkmark$
6. **The critical curvature**: $m_{15}^{2}(R_{c})=0$ at $R_{c}=-\mu_{\Xi}/\xi_{1}$, and the singlet's mass there is $m_{1}^{2}(R_{c})=4\mu_{s}+4\xi_{2}R_{c}$, not $4\mu_{s}+\xi_{\mathrm{eff}}R_{c}$: the displacement of $\mu_{\Xi}$ by $-\xi_{1}R_{c}$ cancels the $\xi_{1}R_{c}$ inside $\xi_{\mathrm{eff}}R_{c}$, and what survives is the $\xi_{2}$ part. It is not zero in general, so the breaking is along the traceless directions and not the singlet, and the singlet's own zero $R_{s}=-(\mu_{\Xi}+4\mu_{s})/(\xi_{1}+4\xi_{2})$ is a second boundary. $\checkmark$
7. **The vacuum-energy ratio**: $\frac{1}{64\pi^{2}}\left(8.17\times10^{-15}\right)^{4}=7.05\times10^{-60}$, and $7.05\times10^{-60}/2.85\times10^{-125}=2.5\times10^{65}$. $\checkmark$
8. **Blindness survives quantisation**: the trace in $\operatorname{STr}$ is over the fibre's sixteen dimensions and the frame's four labels are contracted before the determinant is taken, so no frame index enters the multiplicity. $\checkmark$

## Summary

The one-loop effective action of the primordial model on a frame is the flat determinant with every mass replaced by a function of the curvature, and the replacement is the whole article. The two masses of the symmetric phase become $m_{15}^{2}(R)=\mu_{\Xi}+\xi_{1}R$ and $m_{1}^{2}(R)=\mu_{\Xi}+4\mu_{s}+(\xi_{1}+4\xi_{2})R$; the pair that multiplies $R$ is the pair the tree-level conformal condition was written in; and the fermions do not shift, which is what makes the potential's stability boundary move.

The potential is therefore a function of two variables, and the second one has a boundary: at $R_{c}=-\mu_{\Xi}/\xi_{1}$ the traceless mass vanishes, the symmetric point becomes a saddle, and the group breaks. At tree level the odd channel displaced the vacuum and kept the group exact; at one loop the even channels can end the phase. The two effects are not two versions of one thing, and the difference is that only at one loop is a mass a function of $R$.

The ledger's first entry is answered in the only way it can be: the three coefficients run, each with a beta function proportional to the deviation of its channel from the conformal value, so the tree-level point $(1/6,0)$ is a fixed point and not a coincidence, and $\xi_{R}=0$ — the requirement the matter sector cannot meet alone — is radiatively stable because its beta is proportional to itself.

The trace on a frame is four kinds of term, and the one that survives in the vacuum is the geometric one, with $a=11$ and $c=\frac{11}{6}$ following from the content by addition. The vacuum energy at one loop is $\frac{1}{64\pi^{2}}M_{\mathrm{VR}}^{4}\approx7.05\times10^{-60}$, which is $2.5\times10^{65}$ times the measured density and has no classical term to cancel against; and the curvature-dependent part of the same sum is a running of $1/G$. So the four gravitational coefficients the companion article lists as free are free in value and fixed in flow, which is the exact sense in which they are parameters of the theory and not predictions of it.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Gamma$, $\Gamma_{1}$ | the effective action, and its one-loop part $\tfrac12\operatorname{STr}\ln S^{(2)}/\mu^{2}$ |
| $m_{15}^{2}(R)$, $m_{1}^{2}(R)$ | the two scalar masses on a frame, $\mu_{\Xi}+\xi_{1}R$ and $\mu_{\Xi}+4\mu_{s}+(\xi_{1}+4\xi_{2})R$ |
| $\xi_{1}$, $\xi_{2}$, $\xi_{\mathrm{eff}}$ | curvature coefficients, and $\xi_{1}+4\xi_{2}$ on the singlet |
| $\xi_{R}$ | coefficient of $R\operatorname{tr}\Xi$, dimension one |
| $R_{c}$ | $-\mu_{\Xi}/\xi_{1}$, the curvature at which the traceless mass vanishes |
| $V_{1}(\rho;R)$ | the one-loop potential as a function of field and curvature |
| $a$, $c$ | Weyl-anomaly coefficients, $11$ and $\frac{11}{6}$ for this content |
| $b_{0}$ | $\frac{34}{3}$; the gauge anomaly's coefficient, $0.1048$ of the gauge density |
| $\mu$ | subtraction point of the determinant; not $\mu_{\Xi}$ |

## Further Reading

- [Minimal Coupling and the Total Action with the Primordial Model](minimal-coupling-and-the-total-action-with-the-primordial-model.html), for the tree-level action, the three channels and the ledger this article continues.
- [Minimal Coupling at One Loop: The Standard Model on a Frame, the Running Vacuum and the Trace](minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace.html), for the same construction below $M_{\mathrm{VR}}$, where there is one $\xi$ and the vacuum shifts instead of breaking.
- [The Effective Action of the Primordial Model: 1PI, the One-Loop Potential and the Derivative Expansion](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html), for the flat potential and the tower that this article curves.
- [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html), for the determinants, the two that drop out and the sign the fermion flips.
- [The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html), for $0.0570\lambda_{1}^{2}$ and the field value at which the logarithm overtakes the quartic.
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html), for the two values that become two functions here.
- [The Trace Anomaly: The Same Coefficient Read as a Quantum Trace](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html) and [The Conformal Anomaly in Biquaternionic Form](the-conformal-anomaly-in-biquaternionic-form.html), for the $\beta$-function term and the $a$, $c$ coefficients this article evaluates.
- [Power Counting on a Frame](power-counting-on-a-frame.html), for the operator menu and the four curvature couplings whose flows this article computes.
- [The Exact Gravitational Action](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html), for the absent functional and the boundary term.
- [The Primordial Potential: One Symmetric Minimum Above $M_{\mathrm{VR}}$](the-primordial-potential-one-symmetric-minimum-above-m-c.html), for the region of parameter space that acquires the boundary at $R_{c}$.
- [The Subtraction and the Nineteen Parameters](the-subtraction-and-the-nineteen-parameters-what-the-counterterms-do-not-add.html), for the distinction between a running coefficient and a value.
