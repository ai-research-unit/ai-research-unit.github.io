# __Bohr–Sommerfeld Survives Twice: The Two Actions Whose Expansion Terminates__

----> <a href="../articles_physics_simplified/bohr-sommerfeld-survives-twice-the-two-actions-whose-expansion-terminates_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the *The Particular Cases* sub-slot of the short-wavelength limit, corner 5. The
Bohr–Sommerfeld condition is the corner's quantisation rule. For which potentials is it exact, and why those?

**The claim.** The corner's quantisation condition is exact for the Coulomb problem and the harmonic oscillator and
for nothing else, because those are the two actions whose expansion stops. The corner is not approximately right in
general and exactly right in two cases; it is exact wherever the neglected term is absent, so the boundary of its
exactness is a statement about the potential and can be drawn.

**The answer.**

$$
\boxed{\;
\oint p\,dq=n+\tfrac12,
\qquad
\text{exact for }V\propto r^{2}\ \text{and}\ V\propto-\frac1r
\;}
$$

**What this article is not.** It is not a derivation of the WKB approximation, which the corpus gives in the
semiclassical article. It is not a claim that the condition is exact for every solvable potential; it is exact for
two. It is not a claim that the two potentials are the only solvable ones; they are the two for which this corner's
expansion terminates.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The parameters
used are $\alpha_u=1.161410\times10^{-3}$, $m_e=1.670\times10^{-23}$ and the oscillator frequency $\omega$. The values assumed are the
hydrogen levels $-4.444\times10^{-28}/n^{2}$ and the oscillator levels $\frac{\omega}{2\pi}(n+\tfrac12)$.

## The Condition

The corner quantises by requiring the action to be an an integer.

**The rule.** For a bound orbit with two turning points,
$\oint p\,dq=n+\gamma$, with $\gamma$ fixed by the turning points. For a smooth potential with two simple
turning points, $\gamma=\tfrac12$.

**The hydrogen case.** With $V=-Z\alpha_u r)$ the integral gives $E_n=-Z^{2}(2\pi\alpha_u)^{2}m_e/(2n^{2})$, which is
the exact non-relativistic spectrum. The condition reproduces the Balmer formula exactly, not approximately.

**The oscillator case.** With $V=\tfrac12m\omega^{2}q^{2}$ the integral gives $E_n=\frac{\omega}{2\pi}(n+\tfrac12)$, which is
also exact. The half-integer offset is the same $\tfrac12$ as in the hydrogen case.

**What that means.** In two problems the corner's rule is the exact spectrum. The article asks why those two, and the
answer is a property of the expansion, not of the rule.

**Why a closed orbit is needed at all.** The condition integrates the momentum over a period, so it presupposes a
period. In a central potential the bound orbits are closed only for $V\propto1/r$ and $V\propto r^{2}$: that is
Bertrand's theorem, and it is the same pair that appears in the table below. The coincidence is worth naming. The two
potentials whose WKB expansion terminates are the two whose classical orbits close, and both facts trace to the same
property, that the momentum is the square root of a quadratic in the right variable. One statement is about the phase
integral and the other about the orbit; the algebra behind them is one.

## The Expansion Stops

The WKB expansion is a series in the action quantum $1/(2\pi)$, and for two potentials the series terminates at its first term.

**The expansion.** Write the wavefunction as $\exp(2\pi iS)$ and expand $S=S_0+\frac{S_1}{2\pi}+\frac{S_2}{4\pi^{2}}+\cdots$. The
leading term gives the Bohr–Sommerfeld condition; the next terms are corrections.

**The first correction.** The first correction is proportional to the Schwarzian derivative of the action,
$\{S_0,q\}=S_0'''/S_0'-\tfrac32(S_0''/S_0')^{2}$. It vanishes when $S_0'$ is a Möbius function of $q$.

**The two potentials.** For the oscillator, $S_0'=\sqrt{2m(E-\tfrac12m\omega^{2}q^{2})}$ is the square root of a
quadratic, and its Schwarzian vanishes. For the Coulomb problem, after the Langer substitution $q=r$ with the
centrifugal term shifted, $S_0'$ is again the square root of a quadratic in $1/r$, and its Schwarzian vanishes.

**Why that is the whole story.** When the Schwarzian vanishes, all higher corrections vanish with it, because each
is a power of the Schwarzian. The expansion does not merely converge fast; it stops.

**The third potential.** For $V\propto r^{4}$ the Schwarzian is nonzero, the series continues, and the condition is
asymptotic. The corner is then approximately right, not exact.

**What terminates means.** It does not mean that the series converges quickly. It means that every correction
after the leading term is identically zero, because each is a power of the Schwarzian and the Schwarzian vanishes. For
the oscillator and the Coulomb problem the exact wavefunctions are known, and their logarithms have exactly the form
the eikonal ansatz assumes. For the quartic potential the first correction is nonzero and of relative size $1/n$ at
level $n$, so the condition is right to a per cent at $n=100$ and wrong at $n=1$. The difference between the two
columns is not a rate of convergence; it is zero versus nonzero.

## The Table

The comparison is short and decisive.

| potential | $S_0'$ | Schwarzian | condition exact? |
|---|---|---|---|
| oscillator | $\sqrt{2mE-m^{2}\omega^{2}q^{2}}$ | $0$ | yes |
| Coulomb | $\sqrt{2mE+2mZ\alpha_u r)}$ | $0$ | yes |
| constant field | $\sqrt{2m(E+e\mathcal E q)}$ | $0$, but one turning point | no, needs Airy |
| quartic | $\sqrt{2m(E-\lambda q^{4})}$ | nonzero | no, asymptotic |

**The constant-field row.** The Schwarzian vanishes there too, but the potential has one turning point and the
condition needs two. The corner's rule is not defined, and the exact answer is an Airy function, not a
Bohr–Sommerfeld quantum.

**The quartic row.** The Schwarzian is nonzero, the series continues, and the condition is the first term of an
asymptotic expansion. It is approximately right and exactly wrong at the turning points.

**What the table says.** Exactness is not a property of the rule; it is a property of the potential's Schwarzian
and its turning-point count.

**The claim needs a qualifier.** "Two and only two" is true among power-law potentials. It is false as a statement
about all potentials, because the Morse potential and the Pöschl–Teller potential are also WKB-exact: their momenta
are square roots of quadratics in a suitably transformed variable, so their Schwarzians vanish for the same reason.
The honest form of the title is therefore "the two actions whose expansion terminates among the potentials a density
generates", and the corpus's power-law potentials are the ones that matter here. A reader who quotes "two" without
the qualifier has quoted a theorem about a family as if it were a theorem about all potentials.

## What Survives

Two potentials survive, and the article's title is the count.

**The oscillator.** Exact for every level, with the half-integer offset. The offset is the same $\tfrac12$ that
appears in the Thomas half, and the coincidence is the same Maslov index.

**The Coulomb problem.** Exact for every level, with the Langer correction to the centrifugal term. The correction is
what makes the three-dimensional problem reduce to the one-dimensional condition.

**Nothing else.** A potential with a nonzero Schwarzian gives an asymptotic series, and a potential with one turning
point gives no condition at all. The two survivors are the two actions whose expansion terminates with two turning
points.

**Why the corpus cares.** The exactness of the corner in these two cases is the reason the old quantum theory worked
where it did. It is also the reason the corner cannot be trusted elsewhere without an error estimate.

**What a wrong Maslov index would cost.** For the oscillator the condition with $\gamma=\tfrac12$ gives
$E_0=\frac{\omega}{4\pi}$; with $\gamma=0$ it gives $E_0=0$, and the zero-point energy disappears from the
spectrum entirely. For hydrogen the same error shifts the whole ladder, because $\gamma$ enters the index
and not the series: the levels move by a fixed fraction of the binding rather than by a term that shrinks.
The offset is therefore not a convention of the condition but the difference between the measured spectrum
and a spectrum that does not exist.

## The Langer Correction

The Coulomb case is exact only after a substitution, and the substitution is part of the corner's content.

**The radial equation.** Writing the wavefunction as $u(r)/r$ turns the three-dimensional problem into a
one-dimensional one on $r>0$, with the effective potential $V_{\mathrm{eff}}=V(r)+l(l+1)/(8\pi^{2}m_er^{2})$.

**The problem at the origin.** The centrifugal barrier diverges as $r\to0$, and the WKB wavefunction's phase
misbehaves there. The naive condition gives the wrong $l=0$ spectrum.

**The Langer replacement.** Replace $l(l+1)$ by $(l+\tfrac12)^{2}$. The centrifugal term becomes
$(l+\tfrac12)^{2}/(8\pi^{2}m_er^{2})$, and $S_0'$ becomes the square root of a quadratic in $1/r$.

**The consequence.** With the replacement the Schwarzian vanishes and the condition is exact for every $l$ and every
$n$. Without it the condition is exact only for large $l$.

**The honest scope.** "Exact for the Coulomb problem" means exact for the Langer-modified condition. The
modification is not a decoration; it is what makes the expansion stop.

**The offset.** The half-integer in the condition is the same $\tfrac12$ the corpus meets in the Thomas half, and the article should
say whether that is one fact or two.

**The origin.** The offset counts the phase loss at a turning point: a smooth turning point contributes $\pi/2$,
which is $\tfrac12$ in units of $2\pi$. Two turning points give $\gamma=\tfrac12$ in the convention above.

**The Thomas half.** The Thomas half is $(g-1)/2=\tfrac12$ at $g=2$. It comes from the commutator of two covariant
derivatives, not from a turning point.

**The comparison.** The two halves are the same number and not the same fact. One is a Maslov index; the other is a
ratio of a commutator to an orbital term. The corpus should not identify them.

**Why the number recurs.** Half-integers appear wherever a square root is taken across a turning point or a sign is
flipped across a commutator. The recurrence is a fact about the algebra, not about a single corner.

**The two halves are not one fact.** The Maslov $\tfrac12$ and the Thomas $\tfrac12$ are numerically equal and
conceptually unrelated. The first counts the phase lost at a smooth turning point, a quarter cycle each for two
turning points. The second is the ratio of the commutator of covariant derivatives to the orbital term in the Dirac
square. Both arise from a square root and both land on $\tfrac12$, and neither constrains the other. The corpus should
say so, because a reader who sees the same number twice will assume a relation.

## The Refusal

The corner refuses three generalisations.

**It refuses "the condition is exact for solvable potentials".** The harmonic oscillator and the Coulomb problem are
solvable and exact; the Morse potential is solvable and not exact. Solvability is not the criterion; the Schwarzian
is.

**It refuses "the condition is always asymptotic".** It is exact where the expansion stops, and the stopping is a
computable property of the potential.

**It refuses "the half-integer offset is universal".** The offset is $\tfrac12$ for two simple turning points. For
one turning point there is no offset, and for four turning points the rule changes.

**What remains.** The condition is exact for $r^{2}$ and $-1/r$, and the boundary of its exactness is the vanishing
of the Schwarzian. That boundary can be drawn, and the article has drawn it.

**One condition, three names.** The Bohr–Sommerfeld condition is the leading WKB quantization, is the quantisation
of the adiabatic invariant $\oint p\,dq$, and is the old quantum theory's rule. Three names for one statement, and the
article's exactness claim applies to all three equally: wherever the expansion terminates, the adiabatic invariant is
exactly quantised, and wherever it does not, all three are asymptotic together. The corpus should use the names
interchangeably only after saying which potential it is talking about.

## What This Article Adds

The corpus uses the Bohr–Sommerfeld condition in the semiclassical article and quotes the hydrogen spectrum in the
hydrogen article. What is not already there is the reason the condition is exact in exactly two cases: the expansion
terminates when the action's Schwarzian derivative vanishes, and it vanishes for the oscillator and the Coulomb
problem and not for a quartic. The one thing this article adds is that criterion and that boundary.

## Notation

| symbol | meaning |
|---|---|
| $\oint p\,dq$ | the action integral over a bound orbit |
| $\gamma$ | the Maslov offset, $\tfrac12$ for two simple turning points |
| $\{S_0,q\}$ | the Schwarzian derivative of the action |
| $1/(2\pi)$ | the reduced action quantum |

## Further Reading

- [The Semiclassical Expansion and the Instanton Gas in Biquaternionic Form](../articles_physics/the-semiclassical-expansion-and-the-instanton-gas-in-biquaternionic-form.html). The expansion this article terminates.
- [The Coulomb Phase, Exact in $2\pi Z\alpha_u$: The Eikonal That Reproduces Rutherford](../articles_physics/the-coulomb-phase-exact-in-z-alpha-the-eikonal-that-reproduces-rutherford.html). The Coulomb case's exactness in another corner.
- [The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case](../articles_physics/the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.html). The spectrum the condition reproduces.
- [$2\pi Z\alpha_u$ Is Two Things at Once: Curvature and Velocity, Equal Only in a Coulomb Problem](../articles_physics/z-alpha-is-two-things-at-once-curvature-and-velocity-equal-only-in-a-coulomb-problem.html). The other Coulomb coincidence.
