# __Entanglement at $1/N\to0$: What the Fluid Keeps and the Field Loses__

----> <a href="../articles_physics_simplified/entanglement-at-one-over-n-to-zero-what-the-fluid-keeps-and-the-field-loses_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the *The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy* sub-slot of the
large-$N$ limit. The fluid description keeps five variables per point. What happens to the entanglement the field
carried?

**The claim.** The corner replaces a field by five variables per point and deletes the quantum potential with it, so
every correlation that is not a function of the density goes. What survives is a classical flow whose entropy is the
Boltzmann functional of those five variables. The corner is therefore a statement about how much of the state a
description retains — it retains none of the non-local part.

**The answer.**

$$
\boxed{\;
5\ \text{variables per point}:\ n,\ \mathbf u,\ \varepsilon;
\qquad
S=-\int n\ln n
\;}
$$

**What this article is not.** It is not a claim that the field's entanglement is unreal; it is a claim about what
the fluid description keeps. It is not a derivation of the fluid equations, which the corpus gives in the polar-action
articles. It is not a claim that the Boltzmann entropy equals the von Neumann entropy.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The fluid
variables are the number density $n$, the three-velocity $\mathbf u$ and the energy density $\varepsilon$. The limit
is $1/N\to0$ at fixed $g^{2}N$, or the long-wavelength limit of the polar decomposition.

## The Corner

The fluid description is a projection, and the projection is the corner.

**The variables.** Five functions of space and time: $n$, $\mathbf u$, $\varepsilon$. The field had infinitely many
degrees of freedom; the fluid has five per point.

**The projection.** The polar decomposition writes the field as $\sqrt n\,e^{2\pi i\theta}$, and the fluid keeps the
modulus and the phase gradient. The phase itself, beyond its gradient, is dropped.

**The limit.** In the large-$N$ limit the field's fluctuations are suppressed by $1/N$, and the five variables become
the whole description at leading order. In the long-wavelength limit the same five variables are the leading
terms of a derivative expansion.

**What the corner asserts.** It asserts that at leading order every observable is a functional of the five
variables. That is a statement about the description, not about the state.

**Two suppressions, not one.** The large-$N$ limit suppresses the field's fluctuations by $1/\sqrt N$ in
amplitude, and the derivative expansion suppresses gradients by the wavelength over the variation scale.
They are independent. The quantum potential of a state of width $\sigma$ is $1/(8\pi^{2}m\sigma^{2})$ ,
which is of the order of the kinetic energy at the uncertainty limit and small against the rest energy by
$(\lambda_C/\sigma)^{2}$ . So the fluid description is the leading term in two expansions at once, with two
different parameters, and an article that called them one parameter would be trading a coincidence of
smallness for a derivation.

## What Is Deleted

The quantum potential is the clearest name for what the projection removes.

**The quantum potential.** In the Madelung form of the Schrödinger equation the dynamics contains a term
$-\nabla^{2}\sqrt n/(8\pi^{2}m\sqrt n)$. It is the term that carries the wavefunction's non-local information.

**What it encodes.** The quantum potential depends on the curvature of the amplitude, which is a statement about
neighbouring points. It is the part of the dynamics that cannot be written as a function of $n$ and $\mathbf u$ at
one point.

**The deletion.** Dropping it gives the classical Euler equations. The dropped term is the corner's remainder, and it
is the entire entanglement of the field.

**Why it is called non-local.** The term involves second derivatives of $\sqrt n$, so it depends on the amplitude in
a neighbourhood. A local functional of $n$ and $\mathbf u$ cannot reproduce it.

**The state the fluid cannot write.** Take two modes in a squeezed vacuum with squeezing parameter $r$. The
correlations are in the combinations $x_1-x_2$ and $p_1+p_2$, whose variances are $e^{-2r}$ in units of the vacuum
variance. At $r=2$ that is $0.018$, a factor of fifty-five below the vacuum, and it is the clearest laboratory object
that no local density can describe: each mode alone is thermal, and the correlation is entirely between them. The
fluid's five variables at each point cannot express a correlation between two points that leaves each point's own
density unchanged. The state is not merely hard for the fluid; it is outside the fluid's vocabulary.

## Which Correlations Survive

The fluid keeps the correlations that are functionals of the five variables, and deletes the rest.

**What survives.** Density–density correlations at equal time are functionals of $n$ at leading order; velocity
correlations are functionals of $\mathbf u$. The thermodynamic relations are functionals of $\varepsilon$ and $n$.

**What does not survive.** The two-point correlation of the phase, the entanglement between separated regions, and
the quantum discord. None is a functional of the five variables at leading order.

**The reason.** The phase's two-point function is not determined by its gradient at one point. The fluid keeps the
gradient and loses the function, and the function is where the non-local correlations live.

**The honest statement.** The corner deletes the correlations that require more than the local density. It does not
argue that they are small; it argues that they are not in the description.

**Counting what is lost.** For the same squeezed state the entanglement entropy of one mode is
$S=\cosh^{2}r\ln\cosh^{2}r-\sinh^{2}r\ln\sinh^{2}r$, which at $r=1$ is $1.6$ nats, or $2.3$ bits. That is the amount
of information about one mode that is stored entirely in its correlation with the other, and it is exactly the
information the fluid's description cannot hold. The Boltzmann functional of the marginal density is finite and
positive, but it counts a different thing: the spread of the marginal, not its entanglement with anything else. Two
numbers, both called entropy, and only one of them is deleted by the projection.

## The Entropy

The surviving entropy is the Boltzmann functional, and its form says what the description retains.

**The functional.** $S=-\int n\ln n$ is the Boltzmann entropy of a distribution with density $n$. It counts the
configurations consistent with the five variables.

**What it counts.** It counts the one-particle information: how the particles are distributed in space and momentum.
It does not count the correlations between them.

**The H-theorem.** The fluid's dynamics increases this entropy, because the collision term is a gradient flow. The
increase is a statement about the five-variable description, not about the field's von Neumann entropy.

**The gap.** The von Neumann entropy of the field includes the entanglement; the Boltzmann functional does not. The
difference is the corner's deletion, measured in bits.

**The table.** What each description retains.

| description | variables | entropy | non-local correlations |
|---|---|---|---|
| field | infinitely many | von Neumann | retained |
| fluid | $5$ per point | Boltzmann | deleted |
| fluid at $1/N\to0$ | $5$ per point | Boltzmann | deleted at leading order |

**The projection is exact; the deletion is not.** The Madelung rewriting is an identity: every solution of the
Schrodinger equation is a solution of the fluid equations with the quantum potential included. Nothing is
approximated by writing the field in terms of $n$ and $\theta$. What the corner does is drop $\digamma_{\mathrm{qnt}}$, and that is where
the physics changes. The distinction matters because it locates the approximation: the five variables are not a
truncated description of the state, they are a complete rewriting of it, and the corner is the statement that the term
coupling them to the non-local information is negligible. An article that said the fluid cannot represent
entanglement would be wrong; the fluid represents it through $\digamma_{\mathrm{qnt}}$, and the corner drops the term that carries it.

## The Quantum Potential in Numbers

The deleted term is not small in general, and a Gaussian state shows its size.

**The state.** Take a one-dimensional Gaussian, $n(r)\propto e^{-r^{2}/\sigma^{2}}$. The quantum potential is
$\digamma_{\mathrm{qnt}}=-\nabla^{2}\sqrt n/(8\pi^{2}m\sqrt n)=(1-r^{2}/\sigma^{2})/(8\pi^{2}m\sigma^{2})$.

**The scale.** At the centre $\digamma_{\mathrm{qnt}}=1/(8\pi^{2}m\sigma^{2})$. For an electron confined to $\sigma=2.47\times10^{24}$, that is
$1.24\times10^{-28}$.

**The reading.** The deleted term is of the order of the binding energy of an atomic electron. It is not a small
correction to the fluid; it is the whole of the quantum binding.

**Why the fluid still works.** The fluid's classical flow describes the collective motion, where the quantum
potential is small compared with the kinetic and potential terms. It does not describe the bound state, where the
quantum potential is the binding.

**The honest statement.** The corner is a limit, and the limit's error is $\digamma_{\mathrm{qnt}}$ over the other energy scales. For
cold, slowly varying systems it is small; for atomic states it is not.

**How many bits.** The Boltzmann functional's size says how much the description retains, and the number is worth computing once.

**The formula.** For a gas, $S=N[\tfrac52-\ln(n\lambda^{3})]$ with $\lambda$ the thermal wavelength. It is
extensive in $N$.

**The number.** For one mole of a gas at room temperature and atmospheric pressure, $S\approx1.09\times10^{25}$.
Dividing by $\ln2$ gives about $1.6\times10^{25}$ bits.

**What those bits are.** They are the one-particle distribution's bits: which particle is in which cell of phase
space. They are not the entanglement bits between particles.

**The comparison.** The entanglement entropy of a region of a quantum field scales with the boundary's area, not with
the volume. The Boltzmann functional scales with the volume. The two scalings differ, which is the sharpest sign that
they count different things.

**The moral.** The fluid's entropy is the volume law; the field's entanglement is the area law. The corner keeps the
former and deletes the latter.

## The Refusal

The corner refuses three identifications.

**It refuses "the fluid's entropy is the field's entropy".** The Boltzmann functional counts the one-particle
distribution; the von Neumann entropy counts everything.

**It refuses "the deleted correlations are zero".** They are deleted from the description, not set to zero. The field
still has them; the fluid cannot state them.

**It refuses "the corner is a statement about nature".** It is a statement about a description. The five variables
are a choice, and the choice determines what can be asked.

**What remains.** Five variables, one Boltzmann functional, and a deletion of everything that is not a local function
of them. That is the informational content of the corner.

**What would tell the two descriptions apart.** A measurement of a Bell inequality on two separated regions of the
field cannot be reproduced by any assignment of local five-variable data, by construction. That is the sharpest test
the article can name: the fluid's predictions and the field's differ most where the correlation is purely non-local,
and the squeezed vacuum is the cheapest place to look. A fluid description that reproduced the fringe visibility of
such a state would have to have kept $\digamma_{\mathrm{qnt}}$, and then it would not be the corner's description.

## What This Article Adds

The corpus derives the fluid equations in the polar-action articles and defines the entropy functional in the
coarse-graining article. What is not already there is the statement that the corner's informational content is a
deletion: five variables per point, a Boltzmann entropy, and no non-local correlations. The one thing this article
adds is that accounting of what the description keeps and what it loses.

## Notation

| symbol | meaning |
|---|---|
| $n$ | the number density |
| $\mathbf u$ | the three-velocity |
| $\varepsilon$ | the energy density |
| $S$ | the Boltzmann entropy functional |
| $N$ | the number of colours or components |

## Further Reading

- [Schrödinger Fluid Equations From the Polar Action](../articles_physics/schrodinger-fluid-equations-from-the-polar-action.html). Where the five variables come from.
- [Coarse-Graining and the Biquaternion Entropy Functional](../articles_physics/coarse-graining-and-the-biquaternion-entropy-functional.html). The entropy functional this article prices.
- [Five Steps From a Lagrangian to Fluid Equations](../articles_physics/five-steps-from-a-lagrangian-to-fluid-equations.html). The projection in five steps.
- [Quantum Discord and Correlations Beyond Entanglement in Biquaternionic Form](../articles_physics/quantum-discord-and-correlations-beyond-entanglement-in-biquaternionic-form.html). The correlations the fluid deletes.
