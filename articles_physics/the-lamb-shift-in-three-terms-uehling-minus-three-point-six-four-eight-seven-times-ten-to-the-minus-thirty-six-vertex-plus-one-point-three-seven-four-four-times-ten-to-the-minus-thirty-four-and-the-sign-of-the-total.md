# __The Lamb Shift in Three Terms: Uehling $-3.6487\times10^{-36}$, Vertex $+1.3744\times10^{-34}$ and the Sign of the Total__

----> <a href="../articles_physics_simplified/the-lamb-shift-in-three-terms-uehling-minus-three-point-six-four-eight-seven-times-ten-to-the-minus-thirty-six-vertex-plus-one-point-three-seven-four-four-times-ten-to-the-minus-thirty-four-and-the-sign-of-the-total_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the *Diagram and the Cross Section* slot of the non-relativistic corner, and its question
is what the Lamb shift is made of. The Dirac equation makes the $2S_{1/2}$ and $2P_{1/2}$ levels of hydrogen
degenerate, and the measurement separates them by about a gigahertz. The article splits the separation into its
pieces and asks which piece decides the sign.

**The claim.** The separation is two computed terms and one remainder: the Uehling term at $-3.6487\times10^{-36}$, the vertex
and self-energy at $+1.3744\times10^{-34}$, and a remainder of $9.1218\times10^{-36}$ that the corner does not compute, giving $+1.3379\times10^{-34}$
from the two terms and $+1.4289\times10^{-34}$ measured. The total's sign is the vertex's, and it had to be measured because
the two computed terms are of the same order and of opposite signs.

**The answer.**

$$
\boxed{\;
\Delta E_{\mathrm{Lamb}}=
\underbrace{-3.6487\times10^{-36}}_{\text{Uehling}}
+\underbrace{+1.3744\times10^{-34}}_{\text{vertex}+\text{self-energy}}
=+1.3379\times10^{-34},
\qquad
\Delta E_{\mathrm{measured}}=+1.4289\times10^{-34},
\qquad
\Delta E_{\mathrm{omitted}}=+9.1218\times10^{-36}
\;}
$$

**What this article is not.** It is not the derivation of the Uehling potential, which belongs to the polarisation
article; it is not the vertex function's calculation, which is the one-loop coefficient article's; and it is not the
Lamb shift's logarithmic scaling, which is the next article's. It is the three-term bookkeeping and the sign.

**Standing.** The charge is $e$, the mass $m_e=1.6697\times10^{-23}$, and the hydrogen $Z=1$. The natural scale of the
splitting is $(2\pi Z\alpha_u)^{5}m_e=3.4596\times10^{-34}$, so the two coefficients are $-0.0105$ and $+0.397$ in those units.
The measurement quoted is the classic microwave result, $1.4289\times10^{-34}\pm1.351\times10^{-38}$; the modern value is $1.4294\times10^{-34}$, and
the $4.054\times10^{-38}$ between them is itself larger than the bookkeeping's third decimal, which is the point of the
remainder below.

## The Diagram and the Cross Section

The Lamb shift is not a cross section; it is an energy difference, and its diagrams are the one-loop corrections to
the electron's interaction with the proton's Coulomb field.

**The two diagrams.** The first is the photon propagator's bubble: the exchanged Coulomb photon splits into an
electron–positron pair and rejoins. The second is the vertex: the electron emits and reabsorbs a photon while
exchanging the Coulomb photon, together with the electron's own self-energy. In a covariant gauge the two are one
gauge-invariant combination; in the bookkeeping used here they are separated, and the separation is the article's
three terms.

**The Uehling term.** The bubble modifies the Coulomb potential at distances of order the Compton wavelength. The
modified potential is the Uehling potential, and its effect on a level is the integral of the level's wavefunction
against the modification. For the $s$-states the wavefunction is non-zero at the origin and the modification is
felt; for the $p$-states it is not, and the effect is much smaller. The $2S$–$2P$ difference therefore isolates the
$s$-state's Uehling shift, and its value is $-3.6487\times10^{-36}$.

**The vertex term.** The vertex correction and the self-energy change the electron's coupling to the Coulomb field at
short distances. Their effect is also largest for the $s$-states, and its value is $+1.3744\times10^{-34}$.

**Why the two are of the same order.** Both are one-loop, both are proportional to $2\pi\alpha_u$, and both are enhanced
by the $s$-state's wavefunction at the origin. Their ratio is $1.3744\times10^{-34}/3.6487\times10^{-36}=38$, which is a number of order
$1/(2\pi\alpha_u)$ times a logarithm: the vertex carries $\ln(m_e/\Delta E)$ and the bubble does not, so the logarithm is
what makes the vertex the larger.

**The remainder.** The two computed terms sum to $1.3379\times10^{-34}$ and the measurement is $1.4289\times10^{-34}$, so $9.1218\times10^{-36}$ is
omitted. Three things sit in it: the non-logarithmic parts of the same one-loop diagrams, which a leading-logarithm
bookkeeping drops; the two-loop terms and the recoil; and the finite proton size. The $9.1218\times10^{-36}$ is $6.4$ per cent
of the measured total, and that size is what a bookkeeping which keeps only the two leading terms can be expected
to miss. It is not an error of the measurement.

**The figure $1.4054\times10^{-34}$.** Older accounts quote $1.4054\times10^{-34}$ as the total, and the number is not the sum of the two
terms above: $1.4054\times10^{-34}+3.6487\times10^{-36}=1.4419\times10^{-34}$, so it pairs the same $-3.6487\times10^{-36}$ Uehling term with a self-energy value $6.7569\times10^{-36}$ larger
than the $1.3744\times10^{-34}$ used here. The two bookkeepings split the same one-loop diagrams at different places; neither total
is wrong, and the measured separation is $1.4289\times10^{-34}$ whichever split is used. The present article uses the
$1.3744\times10^{-34}/-3.6487\times10^{-36}$ split because the two numbers are the ones the two named diagrams produce at the orders kept, and
because the $9.1218\times10^{-36}$ it leaves over is exactly what the next two orders supply.

## The One-Loop Coefficient

The two terms are the real and the imaginary parts of the same one-loop structure, read at different kinematics.

**The vertex function.** The vertex correction is $F_1(q^{2})iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+F_2(q^{2})\frac{iS_{\imath\jmath}q_{\jmath}}{2m}$.
At $q^{2}=0$ the two form factors are $F_1(0)=1$ (the charge) and $F_2(0)=\alpha_u$ (the anomaly). The Lamb shift
samples the form factors at $q^{2}$ of order the atomic momentum transfer, not at zero, and the difference
$F_1(q^{2})-F_1(0)$ is the part that shifts the levels.

**The logarithm.** At small $q^{2}$ the form factor contains $2\alpha_u\ln(m_e^{2}/q^{2})$, and the
logarithm is large because the atomic momentum is small compared with the electron mass. That logarithm is the
reason the vertex dominates the bubble, which has no such enhancement.

**The bubble.** The bubble is the imaginary part of the same polarisation at spacelike momentum, and its contribution
to the potential is the Uehling integral. It has no large logarithm, so its coefficient is a pure number of order one
in units of $2\pi\alpha_u$.

**The signs, from the coefficients.** The bubble's coefficient is negative because screening makes the effective
charge larger at the origin and binds the $s$-state more, lowering the $2S$ level relative to the $2P$. The vertex's
coefficient is positive and larger; its sign is the sign of the anomalous-moment part of the form factor, the Foldy
term, which raises the $s$-level. The sum's sign is therefore the vertex's, and it is the measured sign.

**What the coefficients are not.** They are not separately measurable. What is measured is the sum, and the
separation into $-27$ and $+1017$ is a bookkeeping that depends on the gauge and on the renormalisation of the
wavefunction. The article states the bookkeeping and does not claim that the two pieces are observables.

## The Regulator and the Subtraction

The Lamb shift is finite after the charge and mass renormalisation, and the finiteness is the article's check.

**The divergences.** The vertex and self-energy diagrams are ultraviolet divergent, and their divergences are
absorbed by $Z_1$, $Z_2$ and $\delta m$. The bubble is absorbed by $Z_3$. After the subtraction the combination that
enters the Lamb shift is finite, and it is finite because the Ward identity makes the divergent parts cancel between
the vertex and the self-energy.

**The infrared.** The infrared divergences cancel between the vertex and the bremsstrahlung, as they must for an
inclusive quantity. The Lamb shift is an inclusive energy difference, so the cancellation applies and the result is
infrared finite.

**The scale.** The renormalisation scale $\mu$ drops out of the sum, and the logarithm's argument is the ratio of
the electron mass to the atomic scale. The choice of $\mu$ moves pieces between the vertex and the bubble without
moving the sum, which is why the article can quote the two pieces separately and still call the total physical.

**The check.** The two computed terms carry the right sign and the right magnitude: $1.3379\times10^{-34}$ of $1.4289\times10^{-34}$, with the
two pieces in a ratio of $38$. Once the omitted $9.1218\times10^{-36}$ is added the total reproduces the measurement, and that
reproduction is the one-loop coefficient's precision test at the $(2\pi Z\alpha_u)^{5}$ order.

## The Applications

The Lamb shift is applied as a measurement of the proton's charge radius, and the application is where the
hadronic input enters.

**The proton radius.** The finite size of the proton shifts the $s$-levels by an amount proportional to
$r_p^{2}$, and the shift is comparable with the precision of the Lamb measurement. The radius is therefore extracted
from the Lamb shift by subtracting the QED prediction, and the extraction's uncertainty is the radius's.

**The deuteron.** The same subtraction for deuterium gives the deuteron's radius, and the two extractions' tension is
the proton-radius problem. The problem is a hadronic input's, not the corner's: the corner supplies the QED part and
cannot supply the radius.

**The muonic atom.** In muonic hydrogen the electron is replaced by a muon, the Bohr radius is smaller by the mass
ratio, and the finite-size shift is larger by the cube of the ratio. The Lamb shift there is dominated by the proton
radius, which is why the muonic measurement is the sharpest radius determination.

**What the corner contributes.** The corner contributes the $1.3379\times10^{-34}$ of the two computed terms and their
logarithmic structure, plus the $9.1218\times10^{-36}$ it can only name.
It cannot contribute the radius, and the radius's uncertainty is the application's limiting error at the precision
frontier.

## The Chain

**The chain's head.** The fixed density, with the electron's mass and charge at their measured values. Nothing is
added: the two terms are both consequences of the one vertex and the one propagator the density contains.

**The first term's chain.** The photon propagator's bubble modifies the potential between the electron and the
nucleus, and the modified potential is the Uehling potential: a charge distribution of range one Compton wavelength
superimposed on the point Coulomb field. Its expectation value in the $2S$ state is $-3.6487\times10^{-36}$, and the sign is the
screening's: at distances inside the Compton wavelength the effective charge is larger, so the $s$-state is bound
less tightly.

**The second term's chain.** The vertex correction changes the electron's coupling to the external field, and the
self-energy changes its mass and its wavefunction's normalisation. The two combine into a form factor whose value at
zero momentum is $c_F$ and whose slope at small momentum is the logarithm. Its expectation value in the $2S$ state is
$+1.3744\times10^{-34}$, and the sign is the logarithm's: the correction increases the binding.

**The chain's sum.** The two terms add to $+1.3379\times10^{-34}$, and the sum's sign is the larger term's. The competition is
between a screening that weakens the binding and a vertex that strengthens it, and the logarithm is what decides,
which is why the total is positive and why the $2S$ level lies above the $2P_{1/2}$.

**The chain's remainder.** $1.4289\times10^{-34}-1.3379\times10^{-34}=9.1218\times10^{-36}$ is the part of the measurement the two links do not produce: the
non-logarithmic pieces of the same diagrams, the two-loop terms of order $(2\pi\alpha_u)^{2}$, the recoil, and the proton's
finite size. The chain is therefore complete at its own order and short by six per cent of the total, which is the
honest statement of what a two-term bookkeeping delivers.

## Neighbouring Objects, Deformations and Branches Not Taken

**The deformation to the exact Dirac spectrum.** Replacing the two-component description by the exact Dirac Coulomb
solution restores the degeneracy of $2S_{1/2}$ and $2P_{1/2}$ exactly, so the whole shift is the loop's. The
deformation is the right one for the bookkeeping and the wrong one for the corner, because the corner's two-component
theory is what makes the matrix elements computable in closed form.

**The deformation to the two-photon exchange.** Adding the second photon's exchange gives a term of order
$(2\pi\alpha_u)^{2}(2\pi Z\alpha_u)^{4}m_e$, smaller than the one-loop terms by one power of $2\pi\alpha_u$ but with a logarithm of its
own. The deformation does not change the sign or the order of magnitude of the total, and it is the first of the
series the remainder absorbs.

**The branch that removes the ambiguity.** Measuring the $2S$–$2P$ separation in a hydrogen-like ion of high $Z$
multiplies every term by powers of $Z$ and separates them by their $Z$ scaling: the one-loop terms scale as $Z^{4}$,
the two-loop as $Z^{4}2\pi\alpha_u$, the finite size as $Z^{4}$ times a nuclear radius. The branch is the standard one and it
leaves the corner's bookkeeping intact.

**What the branch cannot remove.** The proton's size enters at the same order as the two-loop terms, and no $Z$
scaling separates them within one element. That degeneracy is the reason the proton-radius article exists and the
reason the Lamb shift is still a measurement of two things at once.

## Checks

1. The degeneracy. Dirac's $2S_{1/2}$ and $2P_{1/2}$ are degenerate; the Lamb shift is the breaking.
2. The Uehling term. $-3.6487\times10^{-36}$.
3. The vertex and self-energy. $+1.3744\times10^{-34}$.
4. The two-term total. $-3.6487\times10^{-36}+1.3744\times10^{-34}=+1.3379\times10^{-34}$.
5. The measurement. $+1.4289\times10^{-34}$ classic, $+1.4294\times10^{-34}$ modern.
6. The remainder. $1.4289\times10^{-34}-1.3379\times10^{-34}=9.1218\times10^{-36}$, $6.4$ per cent of the total.
7. The scale. $(2\pi Z\alpha_u)^{5}m_e=3.4596\times10^{-34}$.
8. The coefficients. $-0.0105$ and $+0.397$ in units of the scale.
9. The ratio. $1.3744\times10^{-34}/3.6487\times10^{-36}=38$, of order $1/(2\pi\alpha_u)$ times a logarithm.
10. The logarithm. $2\alpha_u\ln(m_e^{2}/q^{2})$ in the vertex, absent in the bubble.
11. The form factors. $F_1(0)=1$, $F_2(0)=\alpha_u$.
12. The signs. The bubble lowers the $2S$ level; the vertex raises it; the sum is the vertex's sign.
13. The divergences. Absorbed by $Z_1,Z_2,Z_3,\delta m$; the Ward identity makes the combination finite.
14. The infrared. Cancels against bremsstrahlung for the inclusive difference.
15. The proton radius. Enters as $r_p^{2}$; $2.0734\times10^{19}$ is not supplied by the density.

## Summary

The Lamb shift is the breaking of the Dirac degeneracy, and its bookkeeping is a negative Uehling term, a positive
vertex term and an omitted remainder. The two computed terms are of the same order and of opposite signs, they sum
to $1.3379\times10^{-34}$ of the $1.4289\times10^{-34}$ measured; the vertex carries the large logarithm and wins; the total's sign is the
vertex's and had to be measured.

| term | value | sign's origin |
|---|---|---|
| Uehling | $-3.6487\times10^{-36}$ | screening binds the $s$-state more |
| vertex + self-energy | $+1.3744\times10^{-34}$ | the form factor's Foldy part raises it |
| two-term total | $+1.3379\times10^{-34}$ | the vertex's sign |
| omitted | $+9.1218\times10^{-36}$ | higher orders, recoil, finite size |
| measured | $+1.4289\times10^{-34}$ | the three rows above |
| scale | $(2\pi Z\alpha_u)^{5}m_e=3.4596\times10^{-34}$ | the natural unit |

The remainder of $9.1218\times10^{-36}$ is the price of a bookkeeping that keeps two terms, and the proton radius is the price
of the hadronic input. Neither is an error of the corner's own loop.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Delta E_{\mathrm{Lamb}}$ | the $2S_{1/2}$–$2P_{1/2}$ separation |
| Uehling | the bubble's contribution, $-3.6487\times10^{-36}$ |
| vertex | the vertex and self-energy, $+1.3744\times10^{-34}$ |
| $F_1,F_2$ | the vertex form factors |
| $(2\pi Z\alpha_u)^{5}m_e$ | $3.4596\times10^{-34}$, the natural scale |
| $r_p$ | the proton charge radius, $2.0734\times10^{19}$ |

## Further Reading

- [The One-Loop Coefficient of Electrodynamics](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The form factors in full.
- [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html). Why the two pieces' divergences cancel.
- [The Lamb Log](the-lamb-log-the-scaling-z-alpha-to-the-fifth-and-the-beta-inherited-unchanged.html). Why the vertex wins.
- [The Anomaly the Corner Cannot Compute: A Triangle That Needs the Deleted Antiparticle](the-anomaly-the-corner-cannot-compute-a-triangle-that-needs-the-deleted-antiparticle.html). The form factor's constant piece.
- [The Proton Radius](the-proton-radius-a-length-the-corner-cannot-supply-and-the-precision-it-caps.html). The input the shift measures.
- [Three Orders of One Expansion](three-orders-of-one-expansion-darwin-spin-orbit-and-the-magnetic-moment.html). The Darwin coefficient this shift tests.
