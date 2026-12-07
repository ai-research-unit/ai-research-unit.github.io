# __The Neutrino Closure: Alikhanov's $3/4$, the Silver Ratio, and the Count $Q_N=(N+1)/2N$__

*Status of this note.* Every claim carries one of seven tags, and the tags are not decoration. [ALGEBRA] is an exact consequence of a definition. [PUBLISHED] is a claim in the literature, attributed. [ANSATZ] is an assumption made here and not derived.

| tag | meaning | weight |
|---|---|---|
| [MEASURED] | a number from experiment, independent of the corpus | usable |
| [PUBLISHED] | a claim already in the literature, attributed | usable |
| [ALGEBRA] | exact consequence of a definition, no physics assumed | usable, but often trivial |
| [ANSATZ] | an assumption made here, not derived | conditional |
| [SPECULATION] | a guess with no support beyond plausibility | none |
| [FAILED] | tried, computed, and it does not work | negative |
| [WITHDRAWN] | asserted in an earlier version, now retracted | negative |

This is the third of four notes that replace *Flavour Research: The Ladder Arithmetic*, and it is the only one that is not a split. The previous note contained no neutrino sector at all: the closure was written for a triple with a known absolute scale, and the neutrinos have none. This note asks what the closure says when the scale is unknown, and the answer has a shape worth stating carefully, because the variable in which it holds is not the variable of the charged-lepton relation.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

Two numbers are measured in the neutrino sector: $\Delta m^{2}_{21}$ and $\Delta m^{2}_{31}$. No mass is measured. The closure is scale-free but not offset-free, so a statement about the masses cannot be tested here.

The closure can still be written, on the two measured differences rather than on the masses. Written that way it is Alikhanov's relation, and the exact content is one line of algebra:

$$
K=\frac{\Delta m^{2}_{21}+\Delta m^{2}_{31}}{\left(\sqrt{\Delta m^{2}_{21}}+\sqrt{\Delta m^{2}_{31}}\right)^{2}}=\frac{3}{4}
\iff
\frac{\Delta m^{2}_{31}}{\Delta m^{2}_{21}}=17+12\sqrt2=33.9706 .
$$

Measured, the ratio is $33.8275$ and $K=0.7496$: the agreement is $0.42\%$ in the ratio and $0.05\%$ in $K$.

Two things make this weaker than the charged-lepton relation, and both are stated here rather than at the end. The agreement is three orders of magnitude worse. And the variable is the squared mass, so the functional being applied is not Koide's functional; applied to the masses themselves the same pair gives $0.586$, which is nothing.

The note also carries the counting. For $N$ rungs there are two natural generalisations of the closure, $Q_N=2/N$ and $Q_N=(N+1)/(2N)$, and they agree at one count only, which is three. At two rungs the first is empty and the second is $3/4$, which is Alikhanov's value. **So the two sectors agree on a principle and disagree on a coefficient, and three is the unique count at which the disagreement vanishes.**

## 1. Why This Sector Is Different

**[MEASURED]** Oscillation measures differences of squared masses:

$$
\Delta m^{2}_{21}=7.95\times10^{-62},
\qquad
\Delta m^{2}_{31}=2.69\times10^{-60},
$$

with the sign of the second still unknown. The absolute scale is bounded from above by cosmology and from below by the oscillation pattern, and no experiment fixes it.

**[ALGEBRA]** The closure ratio is homogeneous of degree zero in the masses, so it is blind to an overall scale but not to an offset. Under $m_i\to m_i+c$, numerator and denominator do not scale together, and $Q$ moves. **So the unmeasured quantity is exactly the one that matters, and a closure on the masses is untestable until the offset is known.**

There are two ways out.

The first is to take a scale from cosmology and test the closure on the masses. That is what the texture literature does, and it is why its predictions come in families: each family is a different assumption about the lightest mass.

The second is to write the closure on the two measured differences, which are known, and check whether it holds. **That route uses measured numbers only and assumes nothing about the scale.** It is the route taken here, and it is Alikhanov's.

**The price is that the variable changes.** A closure on $\Delta m^{2}$ is a closure on squared masses, and the functional

$$
K=\frac{x_1+x_2}{\left(\sqrt{x_1}+\sqrt{x_2}\right)^{2}},
\qquad x_i=\Delta m^{2}_{i1},
$$

is not the functional $Q$ of the charged leptons applied to $m_i$. Section 4 computes what the difference costs.

## 2. The Count, and Why $3/4$ Is Not $2/3$

### 2.1 Two generalisations that agree only at three

**[ALGEBRA]** For $N$ rungs the ratio lies in $[1/N,1]$, and two rules present themselves.

The first fixes the spread at the charged-lepton value, $k=1$, which gives

$$
Q_N=\frac{1+k^{2}}{N}=\frac{2}{N}.
$$

The second fixes the position halfway between the two ends of the allowed interval,

$$
Q_N=\frac{N+1}{2N}.
$$

They are different sequences, and they coincide only once:

$$
\frac{2}{N}=\frac{N+1}{2N}\iff4=N+1\iff N=3 .
$$

| $N$ | $k=1$ rule, $2/N$ | halfway rule, $(N+1)/(2N)$ | equal |
|---|---|---|---|
| $2$ | $1.000$ | $0.750$ | no |
| $3$ | $0.667$ | $0.667$ | **yes** |
| $4$ | $0.500$ | $0.625$ | no |
| $5$ | $0.400$ | $0.600$ | no |

**[ALGEBRA]** At $N=2$ the first rule is empty. With two roots,

$$
\sqrt{\rho_1}=\mu(1+k),
\qquad
\sqrt{\rho_2}=\mu(1-k),
\qquad
Q_2=\frac{1+k^{2}}{2},
$$

so $Q_2=1$ requires $k=1$, hence $\sqrt{\rho_2}=0$: a massless member and no pair left. The second rule at $N=2$ gives $k^{2}=1/2$, which is a pair with $\sigma=\mu/\sqrt2$ and both members positive. **So for two rungs the halfway rule is the only non-empty closure, and its value is $3/4$.**

**This is the point of the note, and it is not a unification.** The neutrino relation is not the charged-lepton relation with the same coefficient; it is the same geometric principle — the ratio sits halfway between the democratic end and the single-participant end — applied at a count where the coefficient differs. **The two sectors agree on the principle and disagree on $k$, and three is the unique count at which the disagreement vanishes.**

### 2.2 The same statement as a purity

**[ALGEBRA]** With the purity reading of the companion note, $N_{\rm eff}=1/Q$, so $Q_2=3/4$ is $N_{\rm eff}=4/3$: the light pair shares the mass as if among four thirds of two. Measured, $1/K=1.334\,0$ against $4/3=1.333\,3$.

| sector | $Q$ | $N_{\rm eff}$ | $k^{2}=NQ-1$ |
|---|---|---|---|
| charged leptons, $N=3$ | $0.666\,660$ | $1.500\,014$ | $0.999\,982$ |
| neutrino pair, $N=2$ | $0.749\,627$ | $1.334\,0$ | $0.499\,254$ |

The last column is the honest statement: the lepton coefficient is one and the neutrino coefficient is one half. **Two sectors, two coefficients, one principle.**

## 3. The Relation on the Measured Pair

**[PUBLISHED]** Write the two measured differences as a pair and apply the two-term closure:

$$
K=\frac{x_1+x_2}{\left(\sqrt{x_1}+\sqrt{x_2}\right)^{2}},
\qquad x_1=\Delta m^{2}_{21},\quad x_2=\Delta m^{2}_{31},
\qquad R=\frac{x_2}{x_1}.
$$

Then $K=\left(1+R\right)/\left(1+\sqrt R\right)^{2}$, and $K=3/4$ is Alikhanov's value for neutrinos.

**[ALGEBRA]** The solution is exact and elementary. Write $k=\left(1-\sqrt R\right)/\left(1+\sqrt R\right)$; then

$$
K=\frac{1+k^{2}}{2},
$$

which is the $N=2$ case of §2, so $K=3/4$ is $k^{2}=1/2$ and $k$ has modulus $1/\sqrt2$. Solving for the physical branch,

$$
\sqrt R=\frac{1+1/\sqrt2}{1-1/\sqrt2}=\frac{\sqrt2+1}{\sqrt2-1}=3+2\sqrt2=\left(1+\sqrt2\right)^{2},
$$

and therefore

$$
R=\left(3+2\sqrt2\right)^{2}=17+12\sqrt2=33.9706 .
$$

**So the closure at two rungs is the silver ratio, twice over:** the square root of the measured ratio is $3+2\sqrt2=5.8284$ and the ratio itself is $17+12\sqrt2=33.9706$. The number is the square of the silver ratio $1+\sqrt2=2.4142$, and it equals its own reciprocal shifted by six, $1/\left(3-2\sqrt2\right)=3+2\sqrt2$.

**A second reading of the same statement.** With the lightest mass at zero the masses are $m_2=\sqrt{x_1}$ and $m_3=\sqrt{x_2}$, so $m_3/m_2=\sqrt R$ and the silver ratio is a mass ratio:

$$
\sqrt{\frac{\Delta m^{2}_{31}}{\Delta m^{2}_{21}}}=\frac{m_3}{m_2}=3+2\sqrt2 .
$$

## 4. What the Data Say, and What the Variable Costs

**[MEASURED]** With the parameters of §1:

| quantity | value |
|---|---|
| $R=\Delta m^{2}_{31}/\Delta m^{2}_{21}$ | $33.827\,5$ |
| $17+12\sqrt2$ | $33.970\,6$ |
| difference in $R$ | $-0.42\%$ |
| $\sqrt R=m_3/m_2$ at $m_1=0$ | $5.816\,1$ |
| $3+2\sqrt2$ | $5.828\,4$ |
| difference in the root | $-0.21\%$ |
| $K$ | $0.749\,63$ |
| $3/4$ | $0.750\,00$ |
| difference in $K$ | $-0.05\%$ |

**The three differences are one difference at three magnifications.** $K$ is the flattest variable near the solution, so a $0.05\%$ miss in $K$ is $0.21\%$ in the root and $0.42\%$ in the ratio. A reader who quotes one row without the others has quoted the most flattering one.

**[ALGEBRA]** Now the cost of the variable. Apply the closure to the masses instead, with $m_1=0$:

$$
Q=\frac{m_2+m_3}{\left(\sqrt{m_2}+\sqrt{m_3}\right)^{2}}
=\frac{1+\sqrt R}{\left(1+R^{1/4}\right)^{2}}=0.5856 .
$$

**That number is not $2/3$ and it is not $3/4$.** Applying the same closure to the same pair, in the variable of the charged leptons, gives something with no short form. So the neutrino agreement holds in the squared-mass variable and only there.

**What that means, stated without softening.** Koide's functional and Alikhanov's functional are different functions of the same two numbers, and nothing in the corpus says which one a flavon potential should produce. A potential whose minimum is at equal singlet and octet weight produces the closure in the variable in which the eigenvalues are the square roots of the masses. If the flavon eigenvalues are the $\Delta m^{2}$ and the masses are their square roots, the potential produces Alikhanov's relation; if the eigenvalues are the masses, it produces Koide's and the neutrinos miss. **The two sectors differ in which variable is fundamental, and that is the weakest joint in the whole programme.**

**What would repair it.** A model in which one flavon supplies both sectors, with the seesaw supplying the square root between them. The corpus does not have one, and this note does not invent one.

## 5. A Texture That Realises It Exactly

**[PUBLISHED]** The relation is realised by a neutrino mass matrix whose eigenvalues are

$$
\left(0,\ \sqrt2-1,\ \sqrt2+1\right)m_0 .
$$

**[ALGEBRA]** The ratio is exact:

$$
\frac{\sqrt2+1}{\sqrt2-1}=\left(1+\sqrt2\right)^{2}=3+2\sqrt2,
\qquad
\left(\frac{\sqrt2+1}{\sqrt2-1}\right)^{2}=17+12\sqrt2 .
$$

So the texture and the closure are the same statement written twice, and the check is one line. This is the value of the texture literature in this sector: it turns a relation between measured differences into a matrix, and a matrix can be diagonalised, mixed and confronted with the mixing data.

**[ALGEBRA]** One warning, because the numbers are close and the confusion is easy. The texture's masses give $Q=0.5858$ under the mass functional, and the measured pair gives $0.5856$; the two agree because the texture is built from the same ratio. **Neither $0.5858$ nor $0.5856$ is a closure value.** A note that reported either as evidence for $2/3$ would be reporting the wrong functional's output, and this is the trap §4 exists to name.

**[PUBLISHED]** The papers that construct these textures classify them by the number of directions fixed for all values of the phase, and the catalog runs to several hundred families. Their predictions for the normal ordering include a lightest mass near $1.39\times10^{-27}$ once the texture is perturbed off the exact silver point, an effective Majorana mass $m_{\beta\beta}$ of order $2.3\times10^{-28}$, and a sum of neutrino masses near $2.91\times10^{-30}$. **These numbers are quoted and not recomputed here**; the arithmetic in this note stops at the eigenvalue ratio, which is the part that is exact.

**[ALGEBRA]** One statement from that literature is worth importing because it is exact and does not depend on the texture count: if the two nonzero eigenvalues are in the silver ratio, the two-term closure holds identically, for every overall scale and every mixing angle. **The closure fixes the spectrum and not the mixing.** A texture that also predicts a mixing angle is predicting something else, and the prediction should be counted separately.

## 6. What the Corpus Can and Cannot Take

**It can take the relation.** $K=3/4$, equivalently $R=17+12\sqrt2$, equivalently $m_3/m_2=3+2\sqrt2$ at $m_1=0$, is exact algebra, it uses only measured quantities, and the corpus had no statement in this sector.

**It can take the counting.** The halfway rule gives $3/4$ at two rungs and $2/3$ at three, and the two rules coincide only at three. That sharpens the "why three" discussion: if the same principle is applied in both sectors, three is the unique count at which the two readings agree.

**It cannot take the agreement as evidence of the same strength.** The lepton closure holds to $10^{-6}$; this one to $5\times10^{-4}$, on data known to $10^{-2}$.

**It cannot take the coefficient as shared.** $k^{2}=1$ for the leptons and $k^{2}=1/2$ for the neutrino pair. A note that says "Koide with $3/4$" without saying that the coefficient, the count and the functional all changed has said something false in a way that is easy to miss.

**What would settle it.** A measurement of the lightest mass would let the closure be written on the masses, where the lepton functional applies, and the prediction would then be sharp: one constraint on three masses. Until then the sector carries a choice of variable in every direction.

## Summary

The neutrino sector has no measured absolute scale, so the closure is written on the two measured mass-squared differences. There it is Alikhanov's relation: $K=3/4$, equivalently $\sqrt{\Delta m^{2}_{31}/\Delta m^{2}_{21}}=3+2\sqrt2=5.8284$, equivalently $\Delta m^{2}_{31}/\Delta m^{2}_{21}=17+12\sqrt2=33.9706$.

Measured, the ratio is $33.8275$ and $K=0.7496$. The agreement is $0.42\%$ in the ratio, $0.21\%$ in its root and $0.05\%$ in $K$; the three are one difference at three magnifications.

The counting is the sharpest part. For $N$ rungs, $Q_N=2/N$ and $Q_N=(N+1)/(2N)$ agree at one count only, and at two rungs the first is empty because it forces a massless member. The non-empty two-rung value is $3/4$, and three is the unique count at which the two rules coincide.

The weakness is the variable. Applied to the masses with the lightest at zero, the same pair gives $Q=0.5856$, which is no closure value at all. So the neutrino relation holds in the squared-mass variable and only there, and nothing in the corpus says which variable a flavon potential should produce.

A texture with eigenvalues $\left(0,\sqrt2-1,\sqrt2+1\right)m_0$ realises the relation exactly, and the check is one line. The texture literature builds on it and predicts a lightest mass near $1.38\times10^{-30}$, $m_{\beta\beta}$ of a few $10^{-30}$ and a sum near $2.91\times10^{-30}$; those numbers are quoted and not recomputed.

The relation is a candidate and not a result. It belongs in the corpus because the corpus had nothing here, and it belongs with its variable dependence attached.

## Summary of Notation

| symbol | meaning |
|---|---|
| $Q_N$ | the closure ratio for $N$ rungs, $\left(1+k^{2}\right)/N$ |
| $k$ | the spread coefficient $\sigma/\mu$; $1$ at the lepton closure, $1/\sqrt2$ at the neutrino one |
| $K$ | the two-term ratio $\left(x_1+x_2\right)/\left(\sqrt{x_1}+\sqrt{x_2}\right)^{2}$ |
| $x_1$, $x_2$ | $\Delta m^{2}_{21}$ and $\Delta m^{2}_{31}$ |
| $R$ | $x_2/x_1=\Delta m^{2}_{31}/\Delta m^{2}_{21}$ |
| $N_{\rm eff}$ | $1/Q$, the effective number of participants |
| $m_{\beta\beta}$ | the effective Majorana mass in neutrinoless double beta decay |
| $3+2\sqrt2$, $17+12\sqrt2$ | $\left(1+\sqrt2\right)^{2}=5.8284$ and its square, $33.9706$ |

## Further Reading

- [Koide's Ratio: The Bound, the Purity, and the Fourth Rung](../articles_internal/flavour-the-ladder-arithmetic.html). The measurement, the purity reading, and the fourth-rung theorem.
- [Two Coordinates of One Vector](../articles_internal/flavour-two-coordinates-of-one-vector.html). The $N$-rung form, the bounds, and why two rungs cannot close at $k=1$.
- [The PMNS Matrix and Lepton Mixing](../articles_physics/the-pmns-matrix-and-lepton-mixing.html). The mixing matrix this note deliberately does not touch.
- [An Introduction to Flavour: Mass, Lifetime, Decay Pattern, the Three Handles](../articles_physics/an-introduction-to-flavour.html). Where the neutrino rows sit in the roster.
- [The Excitation Ladder Theory of Flavour](../articles_physics/the-excitation-ladder-theory-of-flavour.html). The public statement of the picture.

## Appendix. Checks

| claim | check | result |
|---|---|---|
| the two rules | $2/N$ against $(N+1)/(2N)$ | equal at $N=3$ only |
| two rungs at $k=1$ | $Q_2=\left(1+k^{2}\right)/2$ at $k=1$ | $1$, with $\sqrt{\rho_2}=0$ |
| two rungs at $K=3/4$ | $k^{2}=2K-1$ | $1/2$ |
| the silver ratio | $\left(\sqrt2+1\right)/\left(\sqrt2-1\right)$ | $5.828\,427\,1$ |
| its square | $17+12\sqrt2$ | $33.970\,562\,7$ |
| the measured ratio | $2.510\times10^{-3}/7.42\times10^{-5}$ | $33.827\,5$ |
| the measured root | $\sqrt{33.8275}$ | $5.816\,1$, against $5.828\,4$ |
| the two-term $K$ | $\left(1+33.8275\right)/\left(1+5.8161\right)^{2}$ | $0.749\,63$ |
| the purity reading | $1/K$ against $4/3$ | $1.334\,0$ against $1.333\,3$ |
| the mass functional | $\left(1+\sqrt R\right)/\left(1+R^{1/4}\right)^{2}$ | $0.5856$, no closure value |
| the texture ratio | $\left(\sqrt2+1\right)/\left(\sqrt2-1\right)$ | $3+2\sqrt2$ exactly |
| the texture's mass functional | $\left(a+b\right)/\left(\sqrt a+\sqrt b\right)^{2}$, $a=\sqrt2-1$, $b=\sqrt2+1$ | $0.5858$ |
| the sector coefficients | $k^{2}=NQ-1$ | $0.999\,982$ (leptons), $0.499\,254$ (pair) |
| the $N=4$ row | $2/4$ and $5/8$ | $0.500$ and $0.625$ |
