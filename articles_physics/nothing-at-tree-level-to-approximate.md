# Nothing at Tree Level to Approximate

----> <a href="../articles_physics_simplified/nothing-at-tree-level-to-approximate_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The case's three outputs are an amplitude, a direction and a spectrum. Which of them exists at
tree level, and if none does, what exactly does the classical limit leave behind?

**The answer.**

$$
\boxed{\;\phi_{*}^{4}=\mu^{4}e^{-1-2(f/A+c)},\qquad \mathsf U_{\mathrm{dir},*}\ \text{minimises}\ f/A+c-\ln A,\qquad m_{i}^{2}=\text{eigenvalues of }\partial^{2}V_{\mathrm{eff}};\ \text{none of the three exists at }\varepsilon_{\mathrm{cls}}=0.\;}
$$

**The claim.** Three objects exist only at one loop, and the classical limit deletes all three together: the
condensate amplitude, fixed by $\partial_{\phi}V_{\mathrm{eff}}=0$; the selected direction, fixed by minimising
$f/A+c-\ln A$; and the sixteen masses, which are the eigenvalues of the Hessian of $V_{\mathrm{eff}}$ and are
explicitly *not* proportional to the tree $h_{i}$. At tree level the potential is homogeneous of degree four,
$\partial_{\phi}V_{0}=0$ holds identically on the zero set, the amplitude is undetermined, no direction is preferred,
and the spectrum is sixteen at zero.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, one loop and leading log. The case is a point and
not a limit, so no statement here carries an error bar in either mass. The dilaton mass is not computed, here or
anywhere in the case's corpus.

**Position.** Second of the classical-corner articles, on the shelf *The Effective Theory*, in *Biquaternion Universe
Primordial Model Massless-Scalar*. It is the companion of
[The Corner That Restores the Symmetry the Case Exists to Break](the-corner-that-restores-the-symmetry-the-case-exists-to-break.html):
that article states why the symmetry argument forces this inventory, and this one states the inventory.

## Three Formulas, One Origin

**The origin, in one sentence.** The double deletion leaves no dimensionful coefficient, so every object with a
dimension is built at one loop, and the one-loop potential is the only object in the case that can build one. The
symmetry argument is the previous article's; this article's subject is the three formulas, what each one defines, and
what the tree says about each.

**The one-loop potential.** The whole inventory comes from a single expression,

$$
V_{\mathrm{eff}}=\phi^{4}\Bigl[f(\mathsf U_{\mathrm{dir}})+A(\mathsf U_{\mathrm{dir}})\ln\frac{\phi^{2}}{\mu^{2}}+B(\mathsf U_{\mathrm{dir}})\Bigr],
\qquad B=Ac,
$$

in which $f$ is the tree quartic shape, $A$ is a sum of three determinant contributions over $64\pi^{2}$, and $c$ is
a weighted mean of $\ln k_{i}$. Everything the case computes is a derivative or a minimisation of this function.

| object | its defining equation | its kind | exists at tree level? |
| --- | --- | --- | --- |
| $\phi_{*}$ | $\partial_{\phi}V_{\mathrm{eff}}=0$, giving $\phi_{*}^{4}=\mu^{4}e^{-1-2(f/A+c)}$ | a scale | no |
| $\mathsf U_{\mathrm{dir},*}$ | minimises $f/A+c-\ln A$ | a direction | no |
| $m_{i}^{2}$ | eigenvalues of $\partial^{2}V_{\mathrm{eff}}$ at $\phi_{*}\mathsf U_{\mathrm{dir},*}$ | a spectrum | no |
| $V_{\mathrm{eff}}(\phi_{*})$ | $-\tfrac12A\phi_{*}^{4}$ | a depth | no |

**Why all four fail together.** They are not four computations. They are one function and three readings of it: the
stationary point in $\phi$, the stationary point in $\mathsf U_{\mathrm{dir}}$, and the curvature at the pair. If the function has no
stationary point away from the origin, none of the three readings exists. That is the sense in which the inventory is
one object and not a list.

## The Amplitude

**The equation.** The derivative is $\partial_{\phi}V_{\mathrm{eff}}=\phi^{3}[4(f+A\ln(\phi^{2}/\mu^{2}))+2A]$,
because $\ln$ brings a factor of two and the prefactor $\phi^{4}$ brings a factor of four. Setting it to zero on the
branch $\phi\neq0$ gives

$$
\ln\frac{\phi_{*}^{2}}{\mu^{2}}=-\frac12-\frac{f}{A}-c,
\qquad
\phi_{*}^{4}=\mu^{4}\exp\Bigl(-1-2\Bigl(\frac{f}{A}+c\Bigr)\Bigr).
$$

**What the formula contains.** A ratio of a quartic to a coupling-squared, $f/A$, of order $1/\lambda$; a logarithm
of a coupling, $c$; the regulators' scale $\mu$; and two pure numbers, $-1$ and $-2$. Not one entry is a mass. The
amplitude is dimensionful because $\mu$ is, and $\mu$ is a subtraction point and not a mass of the case.

**Why the exponent is a fourth power.** The potential is quartic, so the stationary condition is homogeneous of
degree four. A reader who quotes $\phi_{*}\propto\mu e^{-f/(4A)}$ has taken a fourth root and dropped the $-1$ and
the $-2c$ with it; the corpus's formula is the fourth power and the exponent is $-\tfrac12-f/A-c$.

**What the tree says here.** $V_{0}=\phi^{4}f(\mathsf U_{\mathrm{dir}})$, so $\partial_{\phi}V_{0}=4\phi^{3}f(\mathsf U_{\mathrm{dir}})$. On the zero
set inside the boundedness cone $f>0$, so the derivative vanishes only at $\phi=0$ — and at $\phi=0$ the equation
$\partial_{\phi}V_{0}=0$ is satisfied for *every* $\mathsf U_{\mathrm{dir}}$. The amplitude is not approximately free; it is
undetermined, because the condition that would fix it is satisfied identically.

## The Direction

**The rule.** The depth is $-\tfrac{A}{2}\mu^{4}e^{-1}e^{-2(f/A+c)}$, so at fixed couplings the direction is the one
that minimises

$$
\frac{f(\mathsf U_{\mathrm{dir}})}{A(\mathsf U_{\mathrm{dir}})}+c(\mathsf U_{\mathrm{dir}})-\ln A(\mathsf U_{\mathrm{dir}}).
$$

**The three terms and their sizes.** $f/A$ is a coupling over a coupling squared and is large when the quartics are
small; $-\ln A$ is the logarithm of a coupling squared and is positive, growing as the couplings shrink; $c$ is a
weighted mean of $\ln k_{i}$ and varies with $\mathsf U_{\mathrm{dir}}$ by the spread of the logarithms. A rule that dropped
$-\ln A$ would be the tree's rule, a rule that dropped $f/A$ the loop's, and the case lives where both matter.

**What the tree says here.** $f(\mathsf U_{\mathrm{dir}})$ is a quartic form on the unit sphere, and for generic couplings in the
interior of the cone it has no stationary point except the trivial one. So the tree has a shape but no preference: it
can rank directions by the *value* of $f$, and the value is not what the loop minimises. The candidates the case
discusses — the identity, the even split, the one-against-three, the rank-one direction — are compared by
$f/A+c-\ln A$, an object in which $A$ appears twice.

**Why the direction is a loop object even where $f$ decides.** The exponential converts a tree difference in $f$ into
a depth difference only through $A$. Without $A$ there is no depth to compare, because every direction has
$V_{0}=0$ at $\phi=0$ and no direction has a stationary $\phi$ away from zero. The tree ranks; only the loop chooses.

## The Sixteen Masses

**The definition.** The masses at the minimum are the eigenvalues of the Hessian of $V_{\mathrm{eff}}$ at
$\phi_{*}\mathsf U_{\mathrm{dir},*}$, and the article's sharpest statement is that these are **not** proportional to the tree $h_{i}$.

**Why not.** At leading log the one-loop logarithm adds $2A$ to every diagonal entry of the scalar Hessian, a common
shift, and the direction dependence of $c$ adds off-diagonal structure through $\partial^{2}c$. Neither term is in
the tree Hessian. So the spectrum at the minimum is a curvature of a function the tree never wrote down.

| quantity | at the tree | at the one-loop minimum |
| --- | --- | --- |
| the Hessian | $\partial^{2}V_{0}$, sixteen zero eigenvalues at $\Xi=0$ | $\partial^{2}V_{\mathrm{eff}}$, shifted by $2A$ and mixed by $\partial^{2}c$ |
| the identity's values | $h_{15}=\tfrac32\lambda_{1}+2\lambda_{2}+4\lambda_{3}$, $h_{1}=\tfrac32(\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4})$ | the same plus the loop's shift, and not equal to them |
| the count at zero | sixteen | one radial lifted, fifteen massless on the cone's edges at leading log |
| proportional to $h_{i}$? | — | no |

**The identity's closed form is a tree statement.** $h_{15}$ and $h_{1}$ are the exact tree Hessian eigenvalues at
$\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$, in the trace split, and $\operatorname{tr}H^{2}(I)=15h_{15}^{2}+h_{1}^{2}$ is what feeds
$A$. That is why the identity is the direction at which the scalar piece of the coefficient can be written in one
line — and it is still a tree eigenvalue used as *input* to the loop, not the mass the loop produces.

**What the tree says here.** Sixteen zeroes. Not sixteen small masses, not sixteen masses to be corrected: the
Hessian of a quartic at the origin is the zero matrix. The case's spectrum at the symmetric point is exactly
degenerate at zero, and the degeneracy is an accident of the quartic and not a symmetry, since the vacuum is
$\mathrm{SU}(4)$-invariant and no coset is broken.

## What the Corner Leaves of the Inventory

**Three formulas, no tree counterpart.** The amplitude has no tree equation, the direction has no tree preference, and
the spectrum has no tree value. This is the consequence of the previous article's symmetry statement, and it is worth
saying in one sentence that it is a consequence rather than an independent fact — the reason the three objects are
loop objects is that every coefficient is dimensionless, and that is the dilatation.

**What the tree does supply.** A vacuum at $\Xi=0$, sixteen flat directions through it, a quartic shape $f(\mathsf U_{\mathrm{dir}})$
that ranks directions, the four reference directions with their exact $\operatorname{tr}H^{2}$, and the tree values
$h_{15}$ and $h_{1}$ that the coefficient consumes. That is a real inventory, and the article's claim is about what is
missing from it, not about what is there.

**One loop, leading log, all three.** The three objects are readings of one potential, computed at one loop with the
logarithm's constant absorbed into $B=Ac$. All three inherit that truncation, and none is more precise than it.

**What the truncation costs.** Set $A\to0$ and the stationary set of $\phi^{4}f(\mathsf U_{\mathrm{dir}})$ is $\phi=0$ with the cone
$f=0$: the amplitude returns zero, the direction no minimiser, the masses sixteen zeroes.

| object | tree level | one loop, leading log | two loops |
| --- | --- | --- | --- |
| $\phi_{*}$ | $0$ | $\mu e^{-\frac14-\frac12(f/A+c)}$ | not computed |
| $\mathsf U_{\mathrm{dir},*}$ | any direction with $f=0$ | the minimiser of $f/A+c-\ln A$ | not computed |
| $m_{i}^{2}$ | sixteen zeroes | eigenvalues at $\phi_{*}\mathsf U_{\mathrm{dir},*}$ | not computed |

**The sentence the table earns.** The inventory lists one-loop quantities; its precision is the potential's.

**The one sentence a reader should keep.** The classical limit does not produce a crude version of the amplitude, the
direction and the spectrum; it produces a theory with a vacuum, a shape and no scale, and therefore nothing for the
potential to be a potential of.

## What This Article Adds

The internal note's second claim is stated there in one paragraph. This article gives the three defining equations
side by side with their tree counterparts, shows that the four loop outputs are three readings of one function, and
separates the tree's *positive* inventory — the vacuum, the flat directions, the exact $\operatorname{tr}H^{2}$ at
the four directions, the two identity eigenvalues — from the tree's absence. It also states the $2A$ shift and the
$\partial^{2}c$ mixing explicitly, because that is the technical reason the spectrum is not the tree's $h_{i}$.

## Notation

| symbol | meaning |
| --- | --- |
| $\phi^{2}$ | $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{2}$, the radial coordinate |
| $f(\mathsf U_{\mathrm{dir}})$ | the quartic shape on the direction |
| $A(\mathsf U_{\mathrm{dir}})$ | the one-loop coefficient, $(\operatorname{tr}H^{2}+3g_{4}^{4}\sum_{a}w_{a}^{2}-4\sum_{\imath}m_{F,i}^{4})/64\pi^{2}$ |
| $c$ | the weighted mean of $\ln k_{i}$ |
| $h_{15},\ h_{1}$ | the identity's tree Hessian eigenvalues, fifteen and one |
| $H$ | the tree scalar Hessian at $\phi=1$ |
| $D,E,I,P$ | the even split, the one-against-three, the identity, the rank-one directions |

## Further Reading

- [The Corner That Restores the Symmetry the Case Exists to Break](the-corner-that-restores-the-symmetry-the-case-exists-to-break.html). The symmetry argument this inventory follows from.
- [The Effective Theory of the Massless-Scalar Case](the-effective-theory-of-the-massless-scalar-case.html). The coefficient, the selection rule, the generated spectrum and the validity conditions.
- [The Solutions of the Massless-Scalar Case](the-solutions-of-the-massless-scalar-case.html). The tree spectrum of sixteen zeroes.
- [One Point Eight Five Per Cent of Nothing](one-point-eight-five-per-cent-of-nothing.html). The same absence read on one number.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
