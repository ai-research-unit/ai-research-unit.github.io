# __The Effective Theory of the Massless-Scalar Case: The One-Loop Potential, the Direction and the Condensate's Sole Scale__

----> <a href="../articles_physics_simplified/the-effective-theory-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The tree potential has no scale and, for generic quartics, no direction. The one-loop potential
can supply both. Which direction does it choose, and where does the scale come from when the theory never had one?

**The answer.**

$$
\boxed{\;V_{\mathrm{eff}}=\phi^{4}\Bigl[f(\mathsf U_{\mathrm{dir}})+A(\mathsf U_{\mathrm{dir}})\ln\frac{\phi^{2}}{\mu^{2}}+B(\mathsf U_{\mathrm{dir}})\Bigr],\quad
\ln\frac{\phi_{*}^{2}}{\mu^{2}}=-\frac12-\frac{f}{A}-c,\quad
\mathsf U_{\mathrm{dir},*}\ \text{minimises}\ \frac{f}{A}+c-\ln A.\;}
$$

**The three statements.** First, the one-loop potential is a sum of four determinants — sixteen scalars, fifteen
connections with ghosts, eight Weyl fields — and in a background it depends on the direction through the
Hessian's spectrum, the weights of $\mathrm{ad}(\mathsf U_{\mathrm{dir}})$ and the fermion masses. Second, the direction and the
scale are chosen by one competition, $\phi^{4}f$ against $\phi^{4}A\ln\phi^{2}$, and the outcome is that the
vacuum sits at $\phi_{*}$ exponentially below $\mu$ and at the direction that minimises $f/A+c-\ln A$. Third, and
this is the case's own structural novelty, the identity $\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$ is a candidate direction that
generates a scale **without breaking the gauge group**: at the identity $\mathrm{ad}(\mathsf U_{\mathrm{dir}})=0$, so no connection
acquires a mass and $v\neq0$ with $\mathrm{SU}(4)$ intact.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, one loop, leading log, in minimal subtraction.
The two-loop terms and the derivative expansion are not computed.

**Position.** The central article of *Biquaternion Universe Primordial Model Massless-Scalar*, and the only one
of the category whose result is not inherited from the parent. *The Particular Cases and Approximations* places
it among its limits; *The Neighbouring Objects* says what it is not.

## The Four Determinants

| field | determinant | $n_{i}$ | $c_{i}$ | its contribution to $64\pi^{2}A$ |
| --- | --- | --- | --- | --- |
| sixteen scalars | $\det(-D^{2}+H)^{-1/2}$ | $+1$ | $\tfrac32$ | $+\operatorname{tr}H^{2}$ |
| fifteen connections + fixing + ghosts | $\det(\Delta_{1})^{-1/2}\det(\Delta_{\mathrm{gh}})$ | $+3$ | $\tfrac56$ | $+3g_{4}^{4}\sum_{a}w_{a}^{2}$ |
| eight Weyl fields | $\det(\mathbf{D}+M)^{+1}$ | $-4$ | $\tfrac32$ | $-4\sum_{\imath}(\text{mass}_{i}/\phi)^{4}$ |

**The scalar's sixteen.** The determinant is over all sixteen real components, the trace included: there is no
massive spectator to set aside, and the trace's Hessian eigenvalue is as dynamical as the other fifteen. This is
the one place where the massless-scalar case is structurally simpler than its sibling — there is no entry to
separate, so there is no bookkeeping decision to make.

**Why three polarisations.** The connection's determinant has four before the fixing and the ghost removes the
longitudinal one, leaving three with the constant $\tfrac56$. A reader who uses four polarisations with a scalar
constant gets the gauge term wrong by $\tfrac43$ and the constant by $\tfrac95$.

**The fermion masses.** $\mathbb M=y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1=y\Xi+(y'-\tfrac14y)(\operatorname{tr}\Xi)\mathbb 1$,
so at $\Xi=\phi\mathsf U_{\mathrm{dir}}$ the four eigenvalues are $\phi\bigl(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir}}\bigr)$
and the fourth powers enter with the minus sign of the fermion loop. **Both the $y$ and the $y'$ structure appear
here**, because the trace is part of the sixteen: in the traceless sibling only $y\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$
survived.

## The Coefficient and the Logarithm

$$
A(\mathsf U_{\mathrm{dir}})=\frac{1}{64\pi^{2}}\Bigl(\operatorname{tr}H^{2}(\mathsf U_{\mathrm{dir}})+3g_{4}^{4}\sum_{a}w_{a}^{2}(\mathsf U_{\mathrm{dir}})
-4\sum_{\imath=1}^{4}\bigl(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir}}\bigr)^{4}\Bigr),
\qquad
B=Ac,
$$

with $c(\mathsf U_{\mathrm{dir}})=A^{-1}\sum_{\imath}n_{i}k_{i}^{2}(\ln k_{i}-c_{i})/64\pi^{2}$ a weighted mean of $\ln k_{i}$, and
$k_{i}$ the mass-squared matrix divided by $\phi^{2}$.

**The scalar piece at the four directions,** computed exactly from $V_{0}$ in the sixteen canonical components:

| direction | $\operatorname{tr}H^{2}$ |
| --- | --- |
| $D$ | $\tfrac43\bigl(23\lambda_{1}^{2}+69\lambda_{1}\lambda_{2}+9\lambda_{1}\lambda_{3}+72\lambda_{2}^{2}+12\lambda_{2}\lambda_{3}+12\lambda_{3}^{2}\bigr)$ |
| $E$ | $4\bigl(5\lambda_{1}^{2}+19\lambda_{1}\lambda_{2}+3\lambda_{1}\lambda_{3}+24\lambda_{2}^{2}+4\lambda_{2}\lambda_{3}+4\lambda_{3}^{2}\bigr)$ |
| $I$ | $12\bigl(3\lambda_{1}^{2}+9\lambda_{1}\lambda_{2}+21\lambda_{1}\lambda_{3}+24\lambda_{1}\lambda_{4}+8\lambda_{2}^{2}+44\lambda_{2}\lambda_{3}+96\lambda_{2}\lambda_{4}+68\lambda_{3}^{2}+384\lambda_{3}\lambda_{4}+768\lambda_{4}^{2}\bigr)$ |
| $P$ | $12\bigl(5\lambda_{1}^{2}+10\lambda_{1}\lambda_{2}+8\lambda_{1}\lambda_{3}+6\lambda_{1}\lambda_{4}+8\lambda_{2}^{2}+12\lambda_{2}\lambda_{3}+12\lambda_{2}\lambda_{4}+10\lambda_{3}^{2}+36\lambda_{3}\lambda_{4}+48\lambda_{4}^{2}\bigr)$ |

**The identity's spectrum, in closed form.** Two values:

$$
h_{15}=\tfrac{3}{2}\lambda_{1}+2\lambda_{2}+4\lambda_{3}\ \ (\text{fifteen}),\qquad
h_{1}=\tfrac{3}{2}\bigl(\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}\bigr)\ \ (\text{one}),
$$

so $\operatorname{tr}H^{2}(I)=15h_{15}^{2}+h_{1}^{2}$, and $h_{1}$ is exactly the radial curvature of the identity
ray — zero precisely when the identity is a stationary ray of the tree. The identity is the only reference
direction whose Hessian is already diagonal in the trace split, which is why it is the only one at which the
scalar piece can be written in one line.

**The corpus's number, audited.** At $\lambda_{2}=\lambda_{3}=\lambda_{4}=0$ all sixteen eigenvalues equal
$\tfrac32\lambda_{1}$, so $\operatorname{tr}H^{2}=36\lambda_{1}^{2}$ and
$A=36\lambda_{1}^{2}/64\pi^{2}=9\lambda_{1}^{2}/16\pi^{2}=0.0570\lambda_{1}^{2}$. Keeping $\lambda_{2}$ replaces $36\lambda_{1}^{2}$ by
$15(\tfrac32\lambda_{1}+2\lambda_{2})^{2}+(\tfrac32\lambda_{1}+6\lambda_{2})^{2}$, which agrees at
$\lambda_{2}=0$ and is the general identity value on the two-quartic slice.

**The closed form of $c$ at the identity.** At $\lambda_{2}=\lambda_{3}=\lambda_{4}=0$ the sixteen scalar
$k$'s are equal and the gauge weights vanish, so

$$
c(I)=\ln\bigl(\tfrac32\lambda_{1}\bigr)-\tfrac32
\quad\text{(scalars only)},
$$

and the fermion and gauge entries add their own logarithms where they are non-zero. This is the only direction at
which $c$ has a closed form, and it is quoted to show that $c$ is not a constant: it carries $\ln\lambda_{1}$, a
dependence on the coupling that the tree coefficient $f$ does not have.

**The three pieces have three characters.** The scalar piece is a quadratic form in the quartics and is the only
one that sees the trace quartics; the gauge piece is $\tfrac{32}{3}g_{4}^{4}$ at $D$, $24g_{4}^{4}$ at $E$,
$18g_{4}^{4}$ at $P$ and exactly $0$ at $I$; the fermion piece is $-\tfrac73y^{4}$ at $D$, $-y^{4}$ at $E$ and
$-256y'^{4}$ at $I$.

## The Rule

**The minimisation.** For fixed $\mathsf U_{\mathrm{dir}}$, $\partial V_{\mathrm{eff}}/\partial\phi=0$ gives

$$
\ln\frac{\phi_{*}^{2}}{\mu^{2}}=-\frac12-\frac{f+B}{A}=-\frac12-\frac{f}{A}-c,
\qquad
V_{\mathrm{eff}}\big|_{\phi_{*}}=-\frac{A}{2}\phi_{*}^{4}
=-\frac{A\mu^{4}}{2}\,e^{-1-2(f/A+c)}.
$$

**The selection.** The depth is $-\tfrac{A}{2}\mu^{4}e^{-1}e^{-2(f/A+c)}$, so the direction is the one that

$$
\boxed{\;\text{minimises}\quad \frac{f(\mathsf U_{\mathrm{dir}})}{A(\mathsf U_{\mathrm{dir}})}+c(\mathsf U_{\mathrm{dir}})-\ln A(\mathsf U_{\mathrm{dir}}).\;}
$$

**The two limits, and why the form is what it is.** $\frac{f}{A}$ is a coupling over a coupling squared, so it is
large when the quartics are small; $-\ln A$ is the logarithm of a coupling squared, so it is *positive* and grows
as the couplings shrink. The tree's term therefore dominates unless $f$ is accidentally small, and the loop's
preference for large $A$ is a logarithmic correction to it. A rule that dropped $-\ln A$ would be the tree's rule;
a rule that dropped $f/A$ would be the loop's; the case lives where both matter, and the comparison is between a
ratio of couplings and a logarithm of one.

**Why a minimum and not a maximum.** The depth is negative and proportional to $+A$ at fixed $f/A$, so a deeper
vacuum is a larger $A$ at smaller $f$. The exponential converts a difference in $f/A$ into a difference in depth,
which is why a tree difference of order $A$ can outweigh a power-law difference in $A$.

## The Direction Comparison

**The tree differences** are the density article's and are exact:

$$
f(D)-f(E)=\frac{\lambda_{1}}{3},\qquad
f(I)-f(E)=4\lambda_{3}+16\lambda_{4},\qquad
f(P)-f(E)=\frac{3\lambda_{1}}{4}+\lambda_{3}+\lambda_{4}.
$$

**The loop differences.** At the traceless directions the $\lambda_{3}$ dependence cancels and

$$
64\pi^{2}\bigl[A(D)-A(E)\bigr]=\frac{32}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}+8g_{4}^{4}-\frac43y^{4}.
$$

The coefficient $\tfrac{32}{3}$ is the case's own and not the sibling's $\tfrac{14}{3}$: the difference is
exactly $6\lambda_{1}^{2}$, the contribution of the sixteenth mode. In the traceless model the trace is absent;
here it is a dynamical direction and it shifts the comparison by that amount.

**The identity against the even split.** With both trace quartics at zero, $f(I)=f(E)$ exactly, and the loop is
the only thing that separates them:

$$
64\pi^{2}\bigl[A(I)-A(E)\bigr]=16\lambda_{1}^{2}-24g_{4}^{4}-256y'^{4}\qquad(\lambda_{2}=\lambda_{3}=\lambda_{4}=0).
$$

The identity is therefore **penalised** by the loop: it has no gauge contribution at all, while $E$ has
$24g_{4}^{4}$, and its fermion contribution is the full $y'$, not the traceless projection of it. At
$g_{4}=0.854$ the penalty $24g_{4}^{4}$ alone is about $12.8$, so at weak coupling the identity cannot win on $A$.
It can still win on $f$: the tree prefers the identity whenever $4\lambda_{3}+16\lambda_{4}<0$, and then the
exponential $e^{-(f(I)-f(E))/A}$ carries the decision. **Which of the two wins is a condition on the couplings,
not a rule** — the identity is a candidate, not a conclusion.

**The rank-one direction.** $f(P)-f(E)=\tfrac34\lambda_{1}+\lambda_{3}+\lambda_{4}$ and $A(P)$ has
$18g_{4}^{4}$ against $E$'s $24g_{4}^{4}$. It is the direction that reaches the edge of the bounded cone
($\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}=1$), so it is where the quartic can vanish and the vacuum become degenerate; it is
not a generic interior minimum.

**What the comparison is not.** It is not a comparison of $A$'s at the same $\phi$: each direction has its own
$\phi_{*}$ and the exponential carries the difference. Nor is it a comparison of $f$'s alone: the loop's
$-\ln A$ term and the direction dependence of $c$ are the same order as small tree differences whenever the
$\ln k_{i}$ spread is not small.

## The Identity: A Scale Without a Breaking

**The statement.** If the one-loop minimum lies at $\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$, the residual group is all of
$\mathrm{SU}(4)$ and **no connection acquires a mass**. The phase would have $v\neq0$ and an unbroken gauge group:
a scale, not a breaking.

**Why.** The connection masses are $g_{4}^{2}\phi^{2}w_{a}$ with $w_{a}$ the weights of $\mathrm{ad}(\mathsf U_{\mathrm{dir}})$; the
identity commutes with every generator, so every $w_{a}=0$ and the whole gauge determinant is
field-independent. The gauge bosons are massless at such a minimum **because $\mathrm{ad}(\mathsf U_{\mathrm{dir}})=0$ there, not
because $g_{4}=0$**: the coupling is untouched, the eighty brackets are there, and the theory is still the
interacting one.

**Why it deserves its own section.** Every broken-phase article in the corpus teaches that $v$ implies gauge
masses $g_{4}v$. This is the one place where it does not, and the reason is structural rather than tuned: the
identity is the unique direction on which the gauge determinant does not see the background. A reader who meets
$v\neq0$ with massless connections anywhere else should look for an error; here it is the point.

**Its price.** The same commutativity that keeps the gauge bosons massless removes the gauge contribution from
$A$, and the fermions contribute $-256y'^{4}$ with no traceless projection. The identity is therefore the
*least* favoured of the four directions on the loop's own count, and it can only be selected when the tree
strongly prefers it — $4\lambda_{3}+16\lambda_{4}$ negative and large enough to beat the exponential's penalty.

## What Is Chosen and What Is Not

**The orbit is chosen.** The comparison selects between stabiliser types — the identity's $\mathrm{SU}(4)$, the
even split's $S(U(2)\times U(2))$, the one-against-three's $S(U(3)\times U(1))$, the rank-one's
$S(U(1)\times U(3))$ — and that is physical: the four patterns have different spectra below the scale.

**The point on the orbit is not chosen.** $V_{\mathrm{eff}}(U\Xi U^{\dagger})=V_{\mathrm{eff}}(\Xi)$, so every
point of an orbit has the same energy. Naming a matrix rather than its orbit is naming a gauge choice.

**The radial scale is chosen.** $\phi_{*}$ is fixed by the competition of $f$ and $A\ln$, and it is the one number
the classical theory could not supply: $\phi_{*}^{4}=\mu^{4}e^{-1-2(f/A+c)}$, an exponential of a ratio of
couplings. That is dimensional transmutation in its purest form — the theory had no input scale at all, so the
only scale in the phase is the one the running generated.

**What happens on the cone's edge.** There $f$ vanishes on an orbit, the tree is degenerate, and at leading log
the one-loop potential lifts only the radial direction: the vacuum is the whole orbit at $\phi_{*}$. The orbit is
separated only by moving off the edge or by two-loop and derivative terms, which are not computed here.

## The Generated Spectrum

**Gauge bosons.** $g_{4}v$ for every generator outside the stabiliser of $\mathsf U_{\mathrm{dir},*}$ — six at $D$, eight at
$E$, six at $P$ — and **zero at the identity**, for the reason above.

**Fermions.** $\phi_{*}\bigl(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir},*}\bigr)$; at the identity this is
$2y'v$ for all four Dirac fields, four equal masses and no splitting. On $D$ the ratio is the traceless-Yukawa
$-3/+3$; off the traceless directions the ratio is a function of the direction through $\operatorname{tr}\mathsf U_{\mathrm{dir}}$
and the eigenvalues, and the case predicts no fixed number. That is a structural difference from the
traceless-Yukawa category, not a failure of this one.

**Scalars.** The eigenvalues of the Hessian of $V_{\mathrm{eff}}$, not of $V_{0}$: the one-loop logarithm adds
$2A$ to every diagonal entry at leading log and the off-diagonal structure through $\partial^{2}c$, so the
sixteen masses at the minimum are not proportional to the tree $h_{i}$.

**The dilaton.** The radial mode. **Its mass is not computed here and this article does not claim it.** It is the
curvature of $V_{\mathrm{eff}}$ along the radial direction at the minimum; with sixteen scalars, a
direction-dependent $A$ and a direction-dependent $c$, it is not simply proportional to the anomaly coefficient,
and getting it requires the $\partial_{\mathsf U_{\mathrm{dir}}}A$ and $\partial_{\mathsf U_{\mathrm{dir}}}c$ terms that leading-log bookkeeping
drops. A category that quoted a dilaton mass from the anomaly coefficient alone would be quoting the
trace-anomaly relation of a different model.

## Validity

**The conditions.** The one-loop potential is trustworthy when the quartics are small ($\lambda_{i}\ll1$), the
minimum is at $\phi_{*}\ll\mu$, and the leading logarithm is the dominant term — i.e. when
$\lvert\ln(\phi_{*}^{2}/\mu^{2})\rvert\gg1$, which the transmutation formula delivers automatically when $f/A$ is
large. The couplings must also lie inside the boundedness cone, whose sufficient condition is the copositivity
property the density article states as an object rather than a result.

**The dropped term, stated.** The selection rule minimises $f/A+c-\ln A$; the article uses it, and the term it
would be tempting to drop is $c$. $c$ is a weighted mean of $\ln k_{i}$ and varies with $\mathsf U_{\mathrm{dir}}$ by of order the
spread of the $\ln k_{i}$ across the sixteen eigenvalues. The dropped term competes with the variation of $f/A$
unless that spread is small, and $\lambda_{i}\ll1$ controls $f$ and $A$, not $\ln k_{i}-\overline{\ln k}$. The
regime is therefore stated concretely: $\lvert c(\mathsf U_{\mathrm{dir}})-\bar c\rvert\ll\lvert f/A\rvert$ over the candidate set,
and where it fails the corrected comparison is the one to use.

**What is not claimed.** No precision value for $v$; no two-loop coefficient; no dilaton mass; no statement
about the spectrum below $M_{\mathrm{VR}}$.

## What This Article Does Not Compute

Three computations are called "the coefficient" in this corpus, and none of them is interchangeable with
another. The article names all three and says why.

**One: the identity-background coefficient $0.0570\lambda_{1}^{2}$** of *The One-Loop Effective Potential of the
Scalar Matrix at Sixteen Real Components*. That computation sits at $\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$ on the
$\lambda_{2}=0$ slice, in the same normalisation as this article ($\phi^{2}=\operatorname{tr}\mathsf U_{\mathrm{dir}}^{2}$), so it
may be quoted as it stands. It is one entry of $A(\mathsf U_{\mathrm{dir}})$, not $A$ itself, and it is *not* this case's
computation: it does not minimise, it does not include the trace quartics, and it does not produce a $v$.

**Two: the $D$-vacuum computation of the broken phase,** which uses
$v^{2}=\mu_{\Xi}/(14\lambda_{1}+24\lambda_{2})$, $\lambda_{5}=-\lambda_{1}$ and a non-zero $\mu_{s}$. Every one
of those three ingredients is absent here: $\mu_{\Xi}=0$, so there is no $v^{2}$ formula of that shape; $\lambda_{5}$
is declared zero; and $\mu_{s}=0$. Its spectrum is not this case's spectrum, and its $v$ is not this case's $v$.

**Three: this article's own computation** — the all-massless sixteen-direction potential, both masses zero, a
generated $v$, and the direction chosen by the competition of $f$ and $A\ln\phi^{2}$. It is the only one of the
three that belongs to *Biquaternion Universe Primordial Model Massless-Scalar*.

**The guardrail.** A reader who takes a number from one of the first two and inserts it here will get a
consistent-looking but wrong spectrum. The three are separated by which masses are zero, which quartics are
present, and whether a background is being minimised over.

## Checks

1. Four determinants, three polarisations for the connection, sixteen scalar components with the trace included.
2. $\operatorname{tr}H^{2}(I)=15h_{15}^{2}+h_{1}^{2}$ with $h_{15}=\tfrac32\lambda_{1}+2\lambda_{2}+4\lambda_{3}$
   and $h_{1}=\tfrac32(\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4})$.
3. At $\lambda_{2}=\lambda_{3}=\lambda_{4}=0$: $\operatorname{tr}H^{2}(I)=36\lambda_{1}^{2}$ and
   $A=0.0570\lambda_{1}^{2}$.
4. $64\pi^{2}[A(D)-A(E)]=\tfrac{32}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}+8g_{4}^{4}-\tfrac43y^{4}$, with
   no $\lambda_{3}$ or $\lambda_{4}$.
5. The $D$-$E$ coefficient exceeds the traceless model's $\tfrac{14}{3}$ by exactly $6$, the trace mode's
   contribution.
6. At $\lambda_{3}=\lambda_{4}=0$, $f(I)=f(E)$ and the loop separates them by $16\lambda_{1}^{2}-24g_{4}^{4}-256y'^{4}$.
7. The gauge weights vanish at the identity, so no connection acquires a mass there.
8. $\ln(\phi_{*}^{2}/\mu^{2})=-\tfrac12-f/A-c$ and $V_{\mathrm{eff}}(\phi_{*})=-\tfrac{A}{2}\phi_{*}^{4}$: the
   two formulas are consistent, one being the logarithm of the other's scale.
9. $c(I)=\ln(\tfrac32\lambda_{1})-\tfrac32$ on the $\lambda_{2}=\lambda_{3}=\lambda_{4}=0$ slice, scalars only.
10. The dilaton mass is not computed, and the article does not quote one.

## Five-Sentence Summary

1. The one-loop potential is $\phi^{4}[f+A\ln(\phi^{2}/\mu^{2})+B]$ over four determinants, with the trace of the
   scalar included among the sixteen.
2. The minimisation gives $\ln(\phi_{*}^{2}/\mu^{2})=-\tfrac12-f/A-c$ and selects the direction minimising
   $f/A+c-\ln A$.
3. The identity $\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$ is a candidate that generates $v\neq0$ with the gauge group unbroken,
   because $\mathrm{ad}(\mathsf U_{\mathrm{dir}})=0$ there — a scale, not a breaking.
4. The identity is penalised by the loop ($16\lambda_{1}^{2}-24g_{4}^{4}-256y'^{4}$ at $\lambda_{3}=\lambda_{4}=0$)
   and can only win when the tree strongly prefers it, so it is a candidate and not a conclusion.
5. The generated spectrum has gauge masses $g_{4}v$ except at the identity, fermion masses
   $\phi_{*}(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir},*})$, scalar masses from the Hessian of
   $V_{\mathrm{eff}}$, and a dilaton mass this article does not compute.

## One-Sentence Version

A pure quartic theory with no scale generates one at $\phi_{*}^{4}=\mu^{4}e^{-1-2(f/A+c)}$ in the direction that
minimises $f/A+c-\ln A$ — possibly the identity, where the scale appears without breaking the gauge group — and
every mass in the phase is a curvature of that one-loop potential.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $f(\mathsf U_{\mathrm{dir}})$ | the tree quartic shape, $\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\lambda_{2}+\lambda_{3}(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2}+\lambda_{4}(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{4}$ |
| $A(\mathsf U_{\mathrm{dir}})$ | the one-loop coefficient, the sum of the three determinant contributions |
| $B$, $c$ | $B=Ac$, $c$ the weighted mean of $\ln k_{i}$ |
| $h_{i}$, $k_{i}$ | Hessian eigenvalues at $\phi=1$; $k_{i}$ the mass-squared matrix divided by $\phi^{2}$ |
| $w_{a}$ | the weights of $\mathrm{ad}(\mathsf U_{\mathrm{dir}})$, the connection masses in units of $g_{4}^{2}\phi^{2}$ |
| $\phi_{*}$ | the generated amplitude, $v$ |

## Further Reading

- [The One-Loop Coefficient of the Massless-Scalar Case](the-one-loop-coefficient-of-the-massless-scalar-case.html). The coefficient's arithmetic and the inherited $\tfrac{34}{3}$.
- [The Solutions of the Massless-Scalar Case](the-solutions-of-the-massless-scalar-case.html). The tree spectrum and the zero-mode problem.
- [What the Coefficient Is For in the Massless-Scalar Case](what-the-coefficient-is-for-in-the-massless-scalar-case.html). The transmutation in words — to follow.
- [The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html). The identity-background computation, quoted and not reused.
- [The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form](the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html). The mechanism in the corpus's language.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
