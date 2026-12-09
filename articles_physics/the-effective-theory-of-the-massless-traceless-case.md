# __The Effective Theory of the Massless-Traceless Case: What Chooses the Condensate Direction__

----> <a href="../articles_physics_simplified/the-effective-theory-of-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The tree potential cannot choose a direction and cannot choose a scale. The one-loop potential
can do both. Which direction does it choose, and in what sense is a direction chosen at all?

**The answer.**

$$
\boxed{\;V_{\text{eff}}(\phi\mathsf U_{\mathrm{dir}})=\phi^{4}\Bigl[f(\mathsf U_{\mathrm{dir}})+A(\mathsf U_{\mathrm{dir}})\ln\frac{\phi^{2}}{\mu^{2}}+B(\mathsf U_{\mathrm{dir}})\Bigr],\quad
\phi_{*}^{4}=\mu^{4}e^{-2(f+B)/A-1},\quad
\text{the orbit maximises }A\,e^{-2(f+B)/A};\ \text{the point on the orbit is a rotation.}\;}
$$

**The three statements.** First, the one-loop potential is a sum of four determinants — the sixteen scalars, the
fifteen connections with their ghosts, and the eight Weyl fields — and in a background it is a function of the
direction through two invariants only, $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ and the Hessian's spectrum. Second, the
vacuum is selected in two steps that must be kept apart: the *orbit* of the direction is chosen by maximising
$A e^{-2(f+B)/A}$, and the *point* on the orbit is not chosen at all, because $V_{\text{eff}}$ is
$\mathrm{SU}(4)$-invariant and every point of an orbit is the same physics rotated. Third, the radial scale is
chosen by the same competition and is exponentially below $\mu$.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$, at one loop, in minimal subtraction. The computation is
leading-log; the two-loop and the orbit-dependent corrections are stated as the conditions of validity, not
performed.

**Position.** The central article of *Biquaternion Universe Primordial Model Massless-Traceless*. It assembles
the coefficient, the rule and the direction comparison; *The Particular Cases and Approximations* places it
among its limits, and §*The Neighbouring Objects* says what it is not.

## The Four Determinants

The one-loop effective potential is the sum of the determinants of the quadratic operators of every field in the
background:

| field | determinant | $n_{i}$ | $c_{i}$ | its contribution to $A$ |
| --- | --- | --- | --- | --- |
| sixteen scalars | $\det(-D^{2}+H)^{-1/2}$ | $+1$ | $\tfrac32$ | $+\operatorname{tr}H^{2}$ |
| fifteen connections + fixing + ghosts | $\det(\Delta_{1})^{-1/2}\det(\Delta_{\mathrm{gh}})$ | $+3$ | $\tfrac56$ | $+3g_{4}^{4}\sum w_{a}^{2}$ |
| eight Weyl fields | $\det(\mathbf{D}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1)^{+1}$ | $-4$ | $\tfrac32$ | $-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ |

**Why three and not four.** The connection's determinant has four polarisations before the fixing and the ghost
determinant removes the longitudinal one, leaving three with the constant $\tfrac56$ — the would-be Goldstones
of a broken phase are the same two components in a different language. A reader who uses four polarisations with
a scalar's constant gets the gauge term wrong by a factor of $\tfrac43$ and the constant wrong by $\tfrac95$.

**The scalar's sixteen.** The determinant is over sixteen real components: fifteen at $h_{i}$ and one at
$4\mu_{s}/\phi^{2}$. The trace's entry is $\phi$-independent and small when $\mu_{s}\ll\phi^{2}$; it contributes
$\bigl(4\mu_{s}/\phi^{2}\bigr)^{2}$ to $\operatorname{tr}H^{2}$, so it is negligible at large amplitude and is
kept for completeness.

**The result.** With $H$ the fifteen's mass-squared matrix at $\phi=1$ and $w_{a}$ the connection eigenvalues,

$$
A(\mathsf U_{\mathrm{dir}})=\frac{1}{64\pi^{2}}\Bigl(\operatorname{tr}H^{2}(\mathsf U_{\mathrm{dir}})+3g_{4}^{4}\sum_{a}w_{a}^{2}(\mathsf U_{\mathrm{dir}})-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\Bigr),
$$

$$
B(\mathsf U_{\mathrm{dir}})=\frac{1}{64\pi^{2}}\Bigl(\sum_{\imath}h_{i}^{2}\ln h_{i}
+3g_{4}^{4}\sum_{a}w_{a}^{2}\ln\bigl(g_{4}^{2}w_{a}\bigr)
-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\ln\bigl(y^{2}\lambda^{2}\bigr)\Bigr)-\frac{3}{2}A,
$$

up to the scheme's constants collected in $-\tfrac32A$.

## The Rule

**The minimisation.** $V_{\text{eff}}$ is a function of $\phi$ and of $\mathsf U_{\mathrm{dir}}$. For fixed $\mathsf U_{\mathrm{dir}}$ the $\phi$
minimum is at

$$
\ln\frac{\phi_{*}^{2}}{\mu^{2}}=-\frac{f+B}{A}-\frac12,
\qquad
V_{\text{eff}}\big|_{\phi_{*}}=-\frac{A}{2}\phi_{*}^{4},
\qquad
\phi_{*}^{4}=\mu^{4}e^{-1-2(f+B)/A}.
$$

So the depth is $-\tfrac12A\mu^{4}e^{-1}e^{-2(f+B)/A}$, and the direction is selected by

$$
\boxed{\;\mathsf U_{\mathrm{dir},*}\ \text{maximises}\ A(\mathsf U_{\mathrm{dir}})\,e^{-2(f(\mathsf U_{\mathrm{dir}})+B(\mathsf U_{\mathrm{dir}}))/A(\mathsf U_{\mathrm{dir}})}.\;}
$$

**The two limits.** When the exponent's variation dominates — $f$ large compared with $A$ — the rule is
"minimise $f$", the tree's rule. When $f$ is small compared with $A$, the rule is "maximise $A$", the loop's
rule. The case lives between them, and the ratio $f/A$ is the parameter that says which limit applies.

**Why it is a maximum and not a minimum.** The depth is negative and proportional to $+A$, so a deeper vacuum
means a larger $A$ at smaller $f$; the exponential converts a difference in $f/A$ into a difference in depth.
The rule is not "minimise the potential at fixed $\phi$" — at fixed $\phi$ the potential is minimised by
minimising $f+A\ln+B$, which is a different comparison.

## The Direction Comparison

**The two reference directions.** On the traceless hyperplane the invariant's range is
$\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\in[\tfrac14,\tfrac{7}{12}]$, with the ends attained at the even split $E$ and the
one-against-three direction $D$. They are the two reference directions of the corpus, and the comparison below
is made between them. (Off the hyperplane the range extends to $1$, attained at the rank-one directions, and
the edge of the bounded cone is where that end matters; it is treated at the end of the section.)

$$
f(D)-f(E)=\frac{\lambda_{1}}{3},
\qquad
A(D)-A(E)=\frac{1}{64\pi^{2}}\Bigl[\frac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}+8g_{4}^{4}-\frac43y^{4}\Bigr]
\equiv\frac{\Delta A}{64\pi^{2}} .
$$

**The rule, in one inequality.** The vacuum maximises $A e^{-2(f+B)/A}$, so $D$ beats $E$ exactly when

$$
\ln\frac{A(D)}{A(E)}>\frac{2\bigl(f(D)+B(D)\bigr)}{A(D)}-\frac{2\bigl(f(E)+B(E)\bigr)}{A(E)}
\;\Longrightarrow\;
\Delta A\gtrsim\frac{2}{3}\lambda_{1},
$$

the second form being the leading-log one in which $A(D)\approx A(E)=A$ and $B$ is direction-blind. The rule
is therefore a comparison between a **constant** — $\Delta A$, which is a number of order $g_{4}^{4}$ or
$\lambda^{2}$ — and a **linear** term $\tfrac23\lambda_{1}$. That asymmetry is the whole content of the
sentence "the loop and the tree are of the same order", and it is why the answer changes with the sign of
$\lambda_{1}$ and not with its magnitude alone.

**The two branches.**

- **$\lambda_{1}>0$.** The tree prefers $E$ ($f(D)-f(E)>0$), and the loop prefers $D$ unless the fermion
  dominates, because $\Delta A$ is positive for $\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}>0$. The
  condition $\Delta A>\tfrac23\lambda_{1}$ is a *constant* against a *linear* term, so it holds only for
  $\lambda_{1}\lesssim10^{-2}$ at $g_{4}=0.854$: the window in which the loop wins is a sliver near the
  origin. Above it the tree wins and the vacuum is the even split.
- **$\lambda_{1}<0$.** The tree prefers $D$, and the loop prefers $E$ only when the scalar bracket's
  $-\tfrac{34}{3}\lvert\lambda_{1}\rvert^{2}$ drags $\Delta A$ below $-\tfrac23\lvert\lambda_{1}\rvert$, which
  needs $\lvert\lambda_{1}\rvert\gtrsim0.5$ at $y\approx1$. Below that, tree and loop agree on $D$; above it,
  they disagree and the exponent decides in favour of $E$.

**Why the tree can win at all.** $D$'s advantage is in $f$, and the depth is
$-\tfrac12Ae^{-2(f+B)/A}\phi^{4}$: a difference $\delta f$ in the tree energy multiplies the depth by
$e^{-2\delta f/A}$, so a tree difference of order $A$ outweighs any power-law difference in $A$. The ratio of
the two effects is exactly $\delta f/A$ against $\ln(A_{D}/A_{E})$, and the first is a coupling while the
second is a coupling squared — which is the parametric reason the tree usually wins away from the origin.

**What the comparison is not.** It is not a comparison of $A$'s at the same $\phi$: the two directions have
different $\phi_{*}$, and the exponential carries that difference. A rule that compared $A(D)$ with $A(E)$ and
ignored $f$ would be the loop limit of the rule, and it would pick $D$ everywhere at small $y$ — which is wrong
on the whole positive branch above a per cent.

## What Is Chosen and What Is Not

**The orbit is chosen.** The comparison selects between the stabiliser types, i.e. between the
symmetry-breaking patterns $S(U(3)\times U(1))$ and $S(U(2)\times U(2))$ of a would-be condensate. That is
physical: the two patterns have different spectra below the scale, and the case can say which one its vacuum
has.

**The point on the orbit is not chosen.** $V_{\text{eff}}(U\Xi U^{\dagger})=V_{\text{eff}}(\Xi)$ for every $U$,
so every point of an orbit has the same energy. A "condensate direction" that names a particular matrix and not
its rotations is naming a gauge choice: $UDU^{\dagger}$ is the same physics rotated by a global $\mathrm{SU}(4)$
transformation. So the honest answer to "what selects the direction" is: **the orbit is selected, the point is a
rotation**, and a computation that claimed to select a point would have broken a symmetry by hand.

**The radial scale is chosen.** $\phi_{*}$ is fixed by the competition between $f$ and $A\ln$, and it is the one
number the classical theory could not supply. It is the same competition, applied to the amplitude instead of
the direction: $\partial_{\phi}V_{\text{eff}}=0$ gives
$\phi_{*}^{4}=\mu^{4}\exp(-2(f+B)/A-1)$, an exponential of a ratio of couplings.

**At the edge of the bounded cone the two steps collapse.** The cone is $\lambda_{1}+4\lambda_{2}\ge0$ and
$\lambda_{1}+\lambda_{2}\ge0$. On its first edge ($\lambda_{1}>0$, $\lambda_{2}=-\tfrac14\lambda_{1}$) the
potential is $\lambda_{1}\phi^{4}(\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}-\tfrac14)$ and vanishes on the even-split orbit; on
its second ($\lambda_{1}<0$, $\lambda_{2}=\lvert\lambda_{1}\rvert$) it is
$\lvert\lambda_{1}\rvert\phi^{4}(1-\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4})$ and vanishes on the rank-one directions, the
orbit $\{c\lvert\psi\rangle\langle\psi\rvert\}$. Either way the zero set is a single orbit times a scale, and
$A$ is constant on it by invariance. So the one-loop potential lifts the radial direction and *not* the orbit:
at leading log the vacuum is the whole of that manifold at $\phi=\phi_{*}$. The orbit is lifted only by moving
off the edge, where a single orbit is preferred, or by the two-loop and derivative terms, which are not computed
here. That is the sharpest statement the case can make about its own flatness, and it is the reason the category
insists on the distinction between "the direction" and "the orbit".

## Validity

**The expansion.** One loop is the first term of an expansion in the couplings over $16\pi^{2}$, and at
$\alpha_{4}=0.058$ the parameter is $1.85\%$. The two-loop correction is a few per cent of the one-loop term at
the corpus's values, and the neglect is declared.

**The logarithm.** The stationary point requires $\ln(\phi_{*}^{2}/\mu^{2})$ of order $1/\lambda$ to be large
for the leading-log resummation to be reliable; when the exponent is small the minimum is near $\mu$ and the
one-loop formula is only a perturbative statement about the potential's curvature.

**The scheme.** $A$ is scheme-independent and $B$ is not, so the depth and the location carry a scheme
dependence that the case states and does not remove. A scheme change shifts $\phi_{*}$ by a factor and leaves the
orbit selection unchanged when the shift is direction-independent, which at leading log it is.

**The fermion corner.** For $y^{4}\gtrsim6g_{4}^{4}+\tfrac72\lambda_{1}^{2}+12\lambda_{1}\lambda_{2}$ the fermion
term makes $\Delta A$ negative on the positive branch, and the loop then prefers $E$ — agreeing with the tree
there. The case states the boundary $\tfrac43y^{4}=8g_{4}^{4}+\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}$
and does not claim a value for $y$.

## What the Article Does Not Do

It does not compute the two-loop potential, the derivative expansion or the spectrum at the minimum beyond its
leading form. It does not match $\phi_{*}$ to $M_{\mathrm{VR}}$: the case is above the restructuring and the
matching is a separate statement. It does not claim that the condensate is the Standard Model's Higgs: the
symmetry-breaking pattern, the leptoquark masses and the broken-phase spectrum are below $M_{\mathrm{VR}}$ and
belong to the restructuring, which this article cites and does not restate.

## Checks

1. The four determinants are the sixteen scalars, the connections with ghosts (three polarisations, $c=\tfrac56$),
   and the four Dirac fields ($n=-4$).
2. $V_{\text{eff}}=\phi^{4}[f+A\ln(\phi^{2}/\mu^{2})+B]$ with
   $\phi_{*}^{4}=\mu^{4}e^{-1-2(f+B)/A}$ and depth $-\tfrac12A\phi_{*}^{4}$.
3. The rule is "maximise $A e^{-2(f+B)/A}$"; its tree and loop limits are "minimise $f$" and "maximise $A$".
4. $f(D)-f(E)=\lambda_{1}/3$ and $\Delta A=\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}+8g_{4}^{4}-\tfrac43y^{4}$.
5. $D$ wins iff $\Delta A\gtrsim\tfrac23\lambda_{1}$: a constant against a linear term, so the window has width
   $\sim10^{-2}$ in $\lambda_{1}$ at $g_{4}=0.854$.
6. $\lambda_{1}>0$: tree $E$, loop $D$ — they agree on $E$ above a per cent. $\lambda_{1}<0$: tree $D$, loop
   $D$ below $\lvert\lambda_{1}\rvert\approx0.5$ and $E$ above.
7. $V_{\text{eff}}$ is $\mathrm{SU}(4)$-invariant: the orbit is selected, the point on it is a rotation.
8. On the cone's edges the zero set is one orbit times a scale (even split, or rank one), and $A$ is constant on
   it, so the orbit is not lifted at leading log.

## Summary

The effective theory of the case is one formula and one rule. The formula is
$V_{\text{eff}}=\phi^{4}[f+A\ln(\phi^{2}/\mu^{2})+B]$, with $A$ a sum of four determinants and $B$ its finite
partner; the rule is that the vacuum maximises $A e^{-2(f+B)/A}$, which reduces to the tree's "minimise $f$" or
the loop's "maximise $A$" in the two limits. Applied to the two candidate directions it finds that the tree
prefers $E$ for $\lambda_{1}>0$ and $D$ for $\lambda_{1}<0$, that the loop prefers $D$ whenever
$8g_{4}^{4}+\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}>\tfrac43y^{4}$ and $E$ otherwise, and that
the winner is decided by $\Delta A$ against $\tfrac23\lambda_{1}$ — a constant against a linear term, which is
why the answer flips with the sign of $\lambda_{1}$. And it gives the case's sharpest statement about its own question: the orbit is selected, the
point on the orbit is a rotation, and at the boundedness boundary not even the orbit is lifted at leading log.
The radial scale $\phi_{*}$ is the one number the classical theory could not supply, and the loop supplies it
exponentially.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $f(\mathsf U_{\mathrm{dir}})$ | $\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\lambda_{2}$ |
| $A(\mathsf U_{\mathrm{dir}})$, $B(\mathsf U_{\mathrm{dir}})$ | the logarithm's coefficient and the finite part |
| $\phi_{*}$ | the radial minimum |
| $\mathcal M$ | the zero set at a cone edge, a single orbit times a scale |
| orbit | the set $\{U\mathsf U_{\mathrm{dir}} U^{\dagger}\}$ at fixed $\mathsf U_{\mathrm{dir}}$ |

## Further Reading

- [The One-Loop Coefficient of the Massless-Traceless Case](the-one-loop-coefficient-of-the-massless-traceless-case.html). $A$ and the three computations it is confused with.
- [What the Coefficient Is For in the Massless-Traceless Case](what-the-coefficient-is-for-in-the-massless-traceless-case.html). The transmutation formula.
- [The Effective Theory of the Case With No Force](the-effective-theory-of-the-case-with-no-force.html). The same rule with the gauge sector removed.
- [The Solutions of the Massless-Traceless Case](the-solutions-of-the-massless-traceless-case.html). The flat manifolds the rule acts on.
