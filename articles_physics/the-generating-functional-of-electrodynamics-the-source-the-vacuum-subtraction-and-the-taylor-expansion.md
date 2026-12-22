# __The Generating Functional of Electrodynamics: The Source, the Vacuum Subtraction, and the Taylor Expansion__

----> <a href="../articles_physics_simplified/the-generating-functional-of-electrodynamics-the-source-the-vacuum-subtraction-and-the-taylor-expansion_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this article is.** The abelian generating functional in full: its definition, its two sources, the vacuum
subtraction, the Taylor expansion that produces the correlators, and the free case computed exactly. It is the third
rung of [the chain](the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section.html),
and the first rung at which the action is asked a question rather than written down.

**The claim.** $Z[J,\bar\eta,\eta]$ is the integral of the exponentiated action with two sources. Division by $Z[0]$
removes the vacuum diagrams, the logarithm removes the disconnected ones, and the Taylor coefficients are the
correlators. In the free case the integral is Gaussian and the result is the exponential of the two propagators'
quadratic forms.

$$
\boxed{\;
Z[J,\bar\eta,\eta]=\int\mathcal D A\,\mathcal D\tilde{Ξ}\,\mathcal D\bar{\tilde{Ξ}}\;
\exp\Bigl(2\pi i\bigl[S+\langle J,A\rangle+\langle\bar\eta,\tilde{Ξ}\rangle+\langle\bar{\tilde{Ξ}},\eta\rangle\bigr]\Bigr)
\;}
$$

with $Z_0[J,\bar\eta,\eta]=\exp\bigl[-\tfrac{i}{2}\langle J,DJ\rangle-i\langle\bar\eta,S\eta\rangle\bigr]$ in the free
case.

**What it does not do.** It does not evaluate the interacting integral, which is the perturbation series' and the
loop's business, and it does not renormalise. It defines the object and computes the case that can be computed.

**Standing.** The conventions are the corpus's: the metric is $\delta_{\imath\jmath}$ with four $+1$, the weight is
$\varepsilon=(1,-1,-1,-1)$, the measure is $\mathrm d^4r_\Phi$ with a unit coefficient in front, the charge is
$e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$); the rationalized amplitude coupling is $\hat e=2\sqrt{2}\,\pi e$, and the constant of action enters only through the angle $\theta=2\pi S$.

## The Definition

The integral is over the three field variables, with the action's angle and the source terms. The sources are
external: $J$ is a commuting vector, $\bar\eta$ and $\eta$ are Grassmann, and none of them is integrated over.

**Why two sources.** One per independent field: the photon's and the fermion's. The scalar, if kept, adds a third
commuting source. The count is the content's, and it is the same count the chain slot gives.

**The source is the current.** Varying the exponent with respect to $A_{\imath}$ before integrating gives the
inhomogeneous Maxwell equation with the source on the right,
$\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath} F_{\jmath\imath}=J_{\imath}$, so the photon's source is the external current the field
responds to. A shift $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\alpha$ moves the source term by
$-\int\alpha\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} J_{\imath}$, and the integral can be invariant only if the divergence
vanishes: conservation is the condition for the source to couple to the connection at all, and not an added
assumption about it. The same shift is the zero mode of the free quadratic form, and it is why the Gaussian of the
free case needs the gauge fixing of
[The Two Propagators](the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse.html).

**The Grassmann signs.** The fermionic source terms are bilinear in the Grassmann variables, and their order matters.
The convention is fixed by the derivative's action: the left derivative with respect to $\eta$ brings down
$-\bar{\tilde{Ξ}}$, and the sign is carried through the expansion.

**The measure's constant.** The constant in front of the integral is fixed once, by $Z_0[0]=1$ for the free field at
zero source; every correlator is a ratio and the constant cancels out of it. With that choice $Z[0]$ of the
interacting theory is the vacuum persistence amplitude, and $\lvert Z[0]\rvert^{2}$ is the probability that the
vacuum stays the vacuum. The article therefore carries the measure as a symbol and never as a number.

## The Vacuum Subtraction

$Z[0]$ is the vacuum amplitude, the sum of the diagrams with no external point. The ratio $Z/Z[0]$ is the sum of the
diagrams with at least one external point, and the division is the subtraction.

**Why the division is needed.** The correlator is a ratio of integrals, and the vacuum's factor cancels in it. The
unnormalised $Z$ carries the vacuum's phase, which is unobservable, and the division removes it.

**What $Z[0]$ is in the Gaussian.** For the free theory the integral evaluates, up to the constant just fixed, to
$Z_0[0]=\det(K_B)^{-1/2}\det(K_F)$, one factor per field. The bosonic determinant enters with the exponent $-\tfrac12$
because the Gaussian is even in $A$; the fermionic one with $+1$ because a Grassmann integral is a determinant and not
an inverse square root. The whole of the vacuum's content is those two exponents.

**The phase.** The vacuum amplitude's phase is the vacuum energy times the time, and the normal ordering sets it to
zero. The division is the same statement in the functional language.

**Why the division is not yet the logarithm.** Two disconnected clusters that both have external points still
factorise, $Z_{A\cup B}=Z_AZ_B$, and the division by $Z[0]$ leaves the product intact. The division removes the
no-external-point piece only; the products that survive are the logarithm's business, and that is the next section.

## The Taylor Expansion

The functional derivatives bring down the fields:

$$
\frac{\delta}{\delta J_{\imath}(x)}Z=2\pi i\langle A_{\imath}(x)\rangle Z,
\qquad
\frac{\delta}{\delta\eta(x)}Z=2\pi i\langle\bar{\tilde{Ξ}}(x)\rangle Z .
$$

The $n$-th derivative at zero source is the $n$-point correlator times $(2\pi i)^{n}$, and the correlators are the
Taylor coefficients:

$$
\langle\xi(x_1)\cdots\xi(x_n)\rangle
=\Bigl(\frac{1}{2\pi i}\Bigr)^{n}
\frac{1}{Z[0]}\,
\frac{\delta^{n}Z}{\delta J(x_1)\cdots\delta J(x_n)}\Bigr|_{J=0},
$$

with $J$ standing for whichever source couples to $\xi$.

**What each order is.**

| $n$ | the derivative | free theory | interacting theory |
|---|---|---|---|
| $1$ | one source | $\langle\xi\rangle=0$ | the tadpole, removed by normal ordering |
| $2$ | two sources | the propagator | the dressed propagator |
| $3$ | three sources | $0$ | the vertex |
| $4$ | four sources | three pairings | three pairings and the first connected scattering |

**The pairings.** The Gaussian's $2n$-point function is the sum over the ways of pairing the $2n$ sources, and the
number of pairings is $(2n-1)!!$: one for $n=1$, three for $n=2$, fifteen for $n=3$. That factorial is the free
theory's entire combinatorics, and the interaction's expansion is what corrects it.

**The fourth order, written out.**

$$
G_4=G_2G_2+G_2G_2+G_2G_2+G_{\mathrm{c},4} .
$$

The three products are the three pairings and the last term is the connected part; in the free theory the last term
vanishes, so the whole of $G_4$ is the three products, and the interaction is what fills the last slot. The identity is
why the free four-point function knows nothing about scattering even though it is not zero.

**The Grassmann truncation.** A Grassmann variable squares to zero, so the expansion in the sources terminates at the
number of components: with one Dirac species $Z_0$ is a polynomial of degree four in each of $\bar\eta$ and $\eta$, and
with $N_f$ species of degree $4N_f$. A correlator with more external fermions than components therefore vanishes in
the free theory, which is the Pauli principle read in the source rather than in the state.

## The Connected Functional

The logarithm gives the connected diagrams, and it is the logarithm because $\ln$ turns a product into a sum: if the
diagrams split into two clusters then $Z=Z_AZ_B$ and $W=W_A+W_B$. The subtraction of $Z[0]$ makes the expansion of
$W$ start at one external point.

**The derivatives.**

$$
\frac{\delta W}{\delta J_{\imath}(x)}=\langle A_{\imath}(x)\rangle,
\qquad
\frac{\delta^{2}W}{\delta J_{\imath}(x)\,\delta J_{\jmath}(y)}=D_{\imath\jmath}(x-y),
$$

the one-point function and the propagator; the third derivative is the connected three-point function, which is the
vertex, and the fourth is the connected scattering amplitude.

**Why the second derivative is the propagator.** The free $W$ is the quadratic form whose kernel is the coefficient of
the displayed exponent, and that coefficient is the inverse operator; the propagators' article identifies the inverse
operator with $D$. In the interacting theory the same derivative is the full propagator, the geometric series the
one-loop slot resums.

**The free connected content.** In the free theory every $G_{2n}$ is a sum of products and $W$ has no term beyond the
quadratic, so $W^{(n)}=0$ for $n>2$: the propagator is the whole connected content. That is the functional form of the
statement that a free theory has no scattering, and it is also the statement that the four-point connected part of the
previous section costs one vertex.

## The Effective Action

The Legendre transform of $W$ with respect to the source is the effective action $\Gamma$, and its derivatives are the
one-particle-irreducible correlators. The transform is the chain's fourth rung.

$$
\xi(x)=\frac{\delta W}{\delta J(x)},
\qquad
\Gamma[\xi]=\langle J,\xi\rangle-W[J],
\qquad
\frac{\delta\Gamma}{\delta\xi(x)}=J(x).
$$

The third relation inverts the first, and differentiating it once more gives

$$
\int\mathrm d^4z\;
\frac{\delta^{2}\Gamma}{\delta\xi(x)\,\delta\xi(z)}
\frac{\delta^{2}W}{\delta J(z)\,\delta J(y)}
=\delta^{4}(x-y),
$$

which is $\Gamma^{(2)}W^{(2)}=1$: the 1PI two-point function is the inverse of the full propagator.

**The tree and the loop.** At tree order $\Gamma=S$, because the Legendre transform of the Gaussian's logarithm
returns the quadratic form and the quadratic form is the free action. The first correction is the functional
determinant,

$$
\Gamma[\xi]=S[\xi]+\frac{1}{4\pi}\,\mathrm{Tr}\ln S^{(2)}[\xi]+\cdots,
$$

with $1/4\pi$ the product of the bosonic $\tfrac12$ and the inverse of the angle's $2\pi$.
[The Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html)
carries the derivation and [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html) the
determinant.

**Why 1PI and not connected.** A connected diagram that falls into two pieces when one internal line is cut is a
correction to a line, and the line is already an object of $\Gamma$'s tree. The transform subtracts those pieces, so
the derivatives of $\Gamma$ are the diagrams that do not fall apart, and each propagator is counted once.

**The loop is a power of $1/(2\pi)$.** The series above is in powers of $1/(2\pi)$, and the power is the loop number minus
one: Euler's relation $L=I-V+1$ for a diagram with $I$ internal lines and $V$ vertices makes each additional loop cost
exactly one more power. The expansion parameter is therefore not the coupling — the coupling sits in the vertices and
does not order the series — and that is why a weak-coupling expansion and a loop expansion are different statements
about the same integral.

## The Free Case

The free integral is Gaussian:

$$
Z_0[J,\bar\eta,\eta]
=\exp\Bigl[-\frac{i}{2}\int J_{\imath} D_{\imath\jmath}J_{\jmath}
-i\int\bar\eta\,S\,\eta\Bigr],
$$

with $D$ the photon propagator and $S$ the Dirac propagator. The two quadratic forms are the inverses of the free
operators, and the exponential's exponent is the sum of the two.

**Why the formula is exact.** The Gaussian integral's value is the inverse of the quadratic form's matrix, and the
free action is quadratic. The photon's quadratic form is $D^{-1}$, the fermion's is $S^{-1}$, and the integral gives
their inverses. Completing the square shifts $A$ by the kernel acting on $J$, and $\tilde{Ξ}$ by $S\eta$; the shift is a
change of integration variable, so the measure is unchanged and what remains is the source-free integral times the
exponent above.

**The photon's determinant needs the gauge.** The unfixed operator $k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}$ has one zero
eigenvalue at every $k$ — the longitudinal direction — so its determinant vanishes and the free functional does not
exist as written. The fixing replaces that eigenvalue by $k^{2}/\xi$, the determinant becomes $(k^{2})^{4}/\xi$ per
mode, and the $1/\xi$ is source-independent, so it cancels in $Z/Z[0]$. What survives in the ratio is the $\xi$ of the
propagator, and that one cancels only against a conserved source.

**The signs.** The photon's $-\tfrac{i}{2}$ is the symmetric kernel's $\tfrac12$ and the Gaussian's $i$; the fermion's
$-i$ is the Grassmann Gaussian's. The signs are the conventions', and the article states them so that the two
propagators are read consistently.

**The two determinants' signs.** The bosonic Gaussian contributes $-\tfrac12\mathrm{Tr}\ln K_B$ to $\ln Z_0$ and the
fermionic one $+\mathrm{Tr}\ln K_F$. The relative minus sign is the statistics, and it is the reason the vacuum's mode
sum has one sign for the photon and the opposite for the electron.

## What It Does Not Do

It does not evaluate the interacting integral: the interaction's exponential is expanded, and the expansion is the
diagram series. It does not renormalise: the integral is the bare one, and the regulator slot subtracts. It does not
choose a gauge: the photon's quadratic form is not invertible until a gauge is fixed, and the fixing is the propagator
article's.

**The measure.** It does not define the functional measure beyond its constant. The integral is used in the two
settings where it is a definition or a Gaussian, and the interacting series is the diagram expansion's; a reader who
wants the measure's construction wants the path-integral articles, not this one.

**The field normalisation.** It does not fix the normalisation of the fields: the residue of each propagator is a
convention, and the amplitudes' independence of it is the amputation's statement at the chain's seventh rung.

## Checks

1. The integral. Three field variables, two sources; a third source if the scalar is kept.
2. The exponent. $2\pi$ times the action and the same $2\pi$ times the source pairing; one normalisation and not two.
3. The source. $\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath} F_{\jmath\imath}=J_{\imath}$; gauge invariance forces $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} J_{\imath}=0$.
4. The division. $Z/Z[0]$ keeps the diagrams with at least one external point.
5. The logarithm. $Z_{A\cup B}=Z_AZ_B$ gives $W_{A\cup B}=W_A+W_B$, so $W$ is the connected sum.
6. The Taylor coefficient. One factor $2\pi i$ per external field.
7. The pairings. $(2n-1)!!=1,3,15$ for $n=1,2,3$.
8. The fourth order. Three products plus one connected part; the free connected part is zero.
9. The Grassmann degree. Four in each source per Dirac species, $4N_f$ for $N_f$ species.
10. The Legendre pair. $\Gamma^{(2)}W^{(2)}=1$; and $\Gamma_{\mathrm{tree}}=S$.
11. The one-loop term. $1/4\pi=\tfrac12\cdot 1/(2\pi)$, times $\mathrm{Tr}\ln S^{(2)}$.
12. The free photon. $-\tfrac{i}{2}\langle J,DJ\rangle$; the bosonic determinant to the power $-\tfrac12$.
13. The free fermion. $-i\langle\bar\eta,S\eta\rangle$; the fermionic determinant to the power $+1$.
14. The gauge. The unfixed longitudinal eigenvalue is zero; the fixing makes it $k^{2}/\xi$, so $\det=(k^{2})^{4}/\xi$ per mode.

## Summary

The generating functional is the integral of the exponentiated action with two sources. Division by $Z[0]$ removes
the vacuum, the logarithm gives the connected part, and the Legendre transform gives the 1PI part. Each step is an
operation on the same integral, and the operations are ordered: the division before the logarithm, the logarithm
before the transform.

In the free case the integral is Gaussian and the result is the exponential of the two propagators' quadratic forms,
with the signs fixed by the bosonic and fermionic Gaussians. The determinants carry the vacuum's content with the
exponents $-\tfrac12$ and $+1$, and the pairings $(2n-1)!!$ carry the free correlators' combinatorics. The interacting
case is the perturbation series', and the renormalisation is the regulator slot's.

The functional's value to the rest of the category is that it reduces the theory to two unknowns: every correlation
function is a derivative of one integral, and the integral is fixed once the quadratic operator and the interaction
term are fixed.

## Summary of Notation

| symbol | meaning |
|---|---|
| $Z[J,\bar\eta,\eta]$ | the generating functional |
| $J_{\imath}$ | the photon source, the external current |
| $\bar\eta,\eta$ | the Grassmann sources |
| $Z[0]$ | the vacuum amplitude |
| $W$ | the connected functional, $-i\ln(Z/Z[0])$ |
| $\Gamma$ | the effective action, the Legendre transform of $W$ |
| $\xi$ | the classical field, $\delta W/\delta J$ |
| $D,S$ | the two propagators |
| $K_B,K_F$ | the bosonic and fermionic quadratic operators |

## Further Reading

- [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html). The general construction.
- [The Chain of Electrodynamics](the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section.html). The ladder this rung sits on.
- [The Two Propagators](the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse.html). The two inverses in the free case.
- [The Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html). The Legendre transform.
- [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html). The Gaussian's normalisation.
- [The Wick Theorem](the-wick-theorem-in-biquaternionic-form.html). The expansion's combinatorics.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html). The $(2n-1)!!$ counting worked out.
- [The Path Integral](the-connection-path-integral-in-biquaternionic-form.html). The integral itself.
- [The Free Energy Functional](the-free-energy-functional-at-finite-temperature.html). The thermal analogue.
