# __Matching the Electron Out: The Wilson Coefficients at $1/m$__

----> <a href="../articles_physics_simplified/matching-the-electron-out-the-wilson-coefficients-at-inverse-m_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *Effective Theory* slot of the low-energy corner, and its question is what the
electron's removal leaves behind. Integrate the electron out at $p\sim m_e$, and the photon's action acquires local
operators whose coefficients are powers of $1/m_e$. The article asks which operators, which coefficients, and how
the matching fixes them.

**The claim.** The electron's cut produces the four-photon operators at dimension 8 with coefficients at
$1/m_e^{4}$: $c_1=(2\pi\alpha_u)^{2}/(90m_e^{4})$ for $(F^{2})^{2}$ and $c_2=7(2\pi\alpha_u)^{2}/(360m_e^{4})$ for
$(F\tilde F)^{2}$. The matching at $m_e$ fixes them at one loop, and the inverse-mass expansion's next order is the
corner's $(p/m_e)^{4}$ remainder.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{eff}}=-\frac14F_{\imath\jmath}F_{\imath\jmath}
+c_1(F_{\imath\jmath}F_{\imath\jmath})^{2}+c_2(F_{\imath\jmath}\tilde F_{\imath\jmath})^{2}+\cdots,
\qquad
c_1=\frac{(2\pi\alpha_u)^{2}}{90m_e^{4}},
\qquad
c_2=\frac{7(2\pi\alpha_u)^{2}}{360m_e^{4}}
\;}
$$

**What this article is not.** It is not the box diagram's computation, which the next article reduces to one vertex;
it is not the Euler–Heisenberg Lagrangian's history; and it is not a claim that the coefficients are free. It is the
matching's result, its numbers and its order.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Standing.** The charge is $e$, the mass $m_e=1.66976\times10^{-23}$, and the coefficients carry dimension $-4$ with
$m_e^{4}=7.7753\times10^{-92}$ and $(2\pi\alpha_u)^{2}=5.325\times10^{-5}$. The next-order remainder is $(p/m_e)^{4}$.

## The Effective Theory

The effective theory below $m_e$ is the photon's, and its operators are the four-photon ones.

**The operator list.** At dimension 4 the Maxwell term; at dimension 6 there is no gauge-invariant purely photonic
operator (the next article shows why); at dimension 8 the two independent parity-even and parity-odd four-photon
operators $(F^{2})^{2}$ and $(F\tilde F)^{2}$, plus the parity-odd $F^{2}F\tilde F$ which is a total derivative in
four dimensions. The list is finite at each dimension, and the corner keeps the dimension-8 pair.

**The coefficients' dimension.** A dimension-8 operator's coefficient has dimension $-4$, so it is a power of
$1/m_e$. The power is fixed by the electron's loop: the box diagram is one loop and gives $(2\pi\alpha_u)^{2}$, and the
mass enters as $1/m_e^{4}$.

**The two invariants.** $(F^{2})^{2}$ is parity-even and CP-even; $(F\tilde F)^{2}$ is parity-even and CP-even but
odd under $F\to\tilde F$. Their coefficients are independent, and the matching fixes both: $c_1$ from the
parity-even part of the box, $c_2$ from the parity-odd part.

**The absence of a dimension-6 term.** A dimension-6 purely photonic operator would be $F^{3}$ or $F^{2}\tilde F$,
and both vanish identically in four dimensions. The article states the absence because it is the next article's
subject and the reason the leading correction is at dimension 8.

**The corner's use.** The effective theory's predictions are the Maxwell term's plus the dimension-8 corrections'
$(p/m_e)^{4}$. The corrections are the corner's signal, and their coefficients are the matching's output.

## The Matching

The matching compares the two theories' $S$-matrices at $p\sim m_e$ and fixes the coefficients.

**The matching condition.** The full theory's four-photon amplitude at low momentum equals the effective theory's,
which is $c_1$ times the $(F^{2})^{2}$ vertex plus $c_2$ times the $(F\tilde F)^{2}$ vertex. The equality at
$p\ll m_e$ fixes the two coefficients.

**The one-loop input.** The full theory's amplitude is the box diagram at one loop, and its low-momentum expansion's
leading term is the $(F^{2})^{2}$ structure. The coefficient's value is the box's low-energy limit, and it is
$(2\pi\alpha_u)^{2}/90m_e^{4}$ for the parity-even part and $7(2\pi\alpha_u)^{2}/360m_e^{4}$ for the parity-odd part.

**The two bases.** The same pair has two standard writings, and the corpus's Euler–Heisenberg shelf uses the
second. With $F^{2}\equiv F_{\imath\jmath}F_{\imath\jmath}=2(\mathbf B^{2}-\mathbf E^{2})$ and
$F\tilde F=-4\,\mathbf E\cdot\mathbf B$,

$$
\mathcal L_{\mathrm{eff}}=\frac{2(2\pi\alpha_u)^{2}}{45m_e^{4}}\Bigl[(\mathbf E^{2}-\mathbf B^{2})^{2}
+7(\mathbf E\cdot\mathbf B)^{2}\Bigr]
=\frac{(2\pi\alpha_u)^{2}}{90m_e^{4}}(F^{2})^{2}+\frac{7(2\pi\alpha_u)^{2}}{360m_e^{4}}(F\tilde F)^{2}.
$$

The bracket's two terms are the two invariants, and one substitution carries the first writing into the second: the
parity-even term's coefficient changes by the factor $4$ in $F^{2}=2(\mathbf B^{2}-\mathbf E^{2})$ squared, and the
parity-odd term's by the factor $16$ in $F\tilde F=-4\mathbf E\cdot\mathbf B$, so that
$2/45\to1/90$ and $14/45\to7/360$. The $7$ is the same $7$ in both writings; only the normalisation of the
invariants moves.

**The numbers.**

$$
c_1=\frac{5.325\times10^{-5}}{90\times7.7753\times10^{-92}}=7.6311\times10^{84},
\qquad
c_2=\frac{7\times5.325\times10^{-5}}{360\times7.7753\times10^{-92}}=1.3157\times10^{85}.
$$

**The matching's order.** The coefficients are known to $(2\pi\alpha_u)^{2}$, because the box is one loop. The next order
would be two loops, $(2\pi\alpha_u)^{3}$, and it is smaller than the corner's $(p/m_e)^{4}$ remainder at optical momenta.

**The matching's uniqueness.** The coefficients are fixed by the on-shell amplitude and are scheme-independent at
this order, because the operators are the only ones with the right quantum numbers at dimension 8. The article
states the uniqueness because it is the matching's justification.

**The two sets.** The matching produces two coefficient sets and not one, and they come from two different
topologies of the same four-point function. The photon channel — two photons in, two photons out, the electron line
running round the loop — is the box, and it feeds the four-photon pair at dimension 8 with the $1/m_e^{4}$ above.
The fermion channel — two electron lines in, two electron lines out — is single-photon exchange at tree level,
giving the four-fermion pair at dimension 6 with a coefficient $e^{2}/m_e^{2}$ at leading order and a loop
correction of order $(2\pi\alpha_u)^{2}/m_e^{2}$; that pair is the contact term the two-component theory carries as one of
its four coefficients. The two sets are independent: they have different external legs, they sit at different
dimensions, and no single diagram feeds both. The article separates them because a calculation that reports one set
and calls it the matching has reported half the output.

**The inverse-mass expansion.** The coefficients series is $1/m_e^{4}$ times a power series in $p^{2}/m_e^{2}$, and
the truncation at the leading term is the corner's $(p/m_e)^{4}$. The article states the expansion because the
coefficients' dimension and the remainder are the same statement.

## The Regulator and the Subtraction

The matching's subtraction is at $m_e$, and the regulator's role is limited.

**The subtraction point.** The matching is done at $p\sim m_e$, and the coefficients are the subtracted ones. Below
the matching, the coefficients do not run at leading order, because the electron is the lightest charged particle.

**The regulator.** The box's ultraviolet divergence is absent: the four-photon amplitude is finite by gauge
invariance and the Ward identity. The matching needs no counterterm, and the coefficients are finite numbers.

**The scheme independence.** The coefficients' values are the same in every scheme that preserves the gauge
symmetry, because the amplitude is finite and the operators are unique. The article states the independence because
it is the matching's check.

**The check.** The effective theory's prediction for the light-by-light cross section at low momentum agrees with the
full theory's, and the agreement is the check that the matching is right. The agreement's accuracy is the
$(p/m_e)^{4}$ remainder.

## The Applications

The coefficients are applied in the photon gas, in the Casimir effect and in light-by-light scattering.

**The photon gas.** The $(F^{2})^{2}$ coefficient gives the Stefan–Boltzmann law's correction
$(2\pi\alpha_u)^{2}(T/m_e)^{4}$, which is the dimension-8 article's subject.

**The Casimir effect.** The same coefficient gives the Casimir pressure's correction at order
$(2\pi\alpha_u)^{2}/(m_e^{4}d^{8})$, and the correction's smallness is the coefficient's dimension.

**The light-by-light scattering.** The low-energy cross section is the coefficients' prediction, and its measurement
at low momentum is a measurement of the matching.

**The birefringence.** The $(F\tilde F)^{2}$ coefficient gives the vacuum's birefringence in a magnetic field, and
the effect's size is $c_2B^{2}$ with $B$ the external field.

**The coefficient's dimension as an error bar.** Every prediction is suppressed by $(p/m_e)^{4}$, and the article
states the suppression as the coefficients' common error. The error bar is the inverse-mass expansion's, and it is
the corner's.

## The Chain

**The chain's head.** The full density with the electron field present, and the four-point functions of photons and
of light fermions as the objects to be matched.

**The tree link.** At tree level the photon channel's matching gives no dimension-6 purely photonic operator, and the
fermion channel's matching gives single-photon exchange, which is the dimension-6 four-fermion operator with
coefficient $e^{2}/m_e^{2}$.

**The loop link.** At one loop the photon channel gives the box's two dimension-8 four-photon operators with
coefficients of order $(2\pi\alpha_u)^{2}/m_e^{4}$, and the fermion channel gives the $(2\pi\alpha_u)^{2}/m_e^{2}$ correction to the
four-fermion coefficient.

**The chain's output.** The Wilson coefficients of the effective theory below $m_e$, complete to the order kept and
organised by dimension. The output is a finite list, and the list's finiteness at each order is the effective
theory's claim.

**The chain's error.** The truncation at dimension 8 leaves dimension-10 operators of order $(p/m_e)^{2}$ relative.
The chain's accuracy is therefore the same $(p/m_e)^{2}$ the non-relativistic corner carries, and it is not smaller
for being stated in the effective-theory language.

## Neighbouring Objects, Deformations and Branches Not Taken

**The deformation to a light fermion below $m_e$.** Keeping a fermion lighter than the electron changes the
matching's light spectrum and adds operators built from that field. The deformation is the reason the matching is
stated per channel rather than per operator list.

**The deformation to two heavy species.** Adding a second heavy fermion of mass $M$ gives coefficients with $1/M^{2}$
pieces and, when both are integrated out, mixed operators. The deformation's first effect is a $\ln(M/m_e)$ in the
matching, and the logarithm is the sign of two scales rather than one.

**The branch with a magnetic moment.** If the heavy fermion has an anomalous moment, the matching produces the Pauli
operator at dimension 5 with a coefficient that is not $1/m_e$ but $a_e/m_e$. The branch is the one the
non-relativistic corner's $c_F$ occupies, and the two articles describe the same operator at different orders in the
expansion.

**The branch not taken.** One could match at a scale far above $m_e$ and run down with the renormalisation group,
which gives the same coefficients plus the running's resummation. The branch is the standard one for a theory with
several widely separated scales, and this corner has one scale and does not need it.

## Checks

1. The operators. $(F^{2})^{2}$ and $(F\tilde F)^{2}$, dimension 8.
2. The coefficients in the $F$ basis. $c_1=(2\pi\alpha_u)^{2}/(90m_e^{4})$, $c_2=7(2\pi\alpha_u)^{2}/(360m_e^{4})$.
3. The same pair in the $(\mathbf E,\mathbf B)$ basis. $2(2\pi\alpha_u)^{2}/45m_e^{4}$ times
$[(\mathbf E^{2}-\mathbf B^{2})^{2}+7(\mathbf E\cdot\mathbf B)^{2}]$.
4. The values. $7.6311\times10^{84}$ and $1.3157\times10^{85}$.
5. The dimension. $-4$, i.e. $1/m_e^{4}$.
6. The loop order. One, giving $(2\pi\alpha_u)^{2}$.
7. The absence. No dimension-6 purely photonic operator.
8. The matching's point. $p\sim m_e$; the amplitude is the box's low-momentum limit.
9. The two sets. The four-photon pair at dimension 8, from the photon channel; the four-fermion pair at
dimension 6 with $e^{2}/m_e^{2}$, from the fermion channel; the photonic operators are the only ones at
dimension 8.
10. The finiteness. No counterterm; the amplitude is finite.
11. The running. None at leading order.
12. The remainder. $(p/m_e)^{4}$.
13. The photon gas. $(2\pi\alpha_u)^{2}(T/m_e)^{4}$; the Casimir, $(2\pi\alpha_u)^{2}/(m_e^{4}d^{8})$.
14. The birefringence. $c_2B^{2}$.
15. The conversion. $2/45\times\tfrac14=1/90$ and $14/45\times\tfrac1{16}=7/360$.

## Summary

Integrating the electron out at $m_e$ produces the two four-photon operators at dimension 8, with coefficients
$(2\pi\alpha_u)^{2}/(90m_e^{4})$ and $7(2\pi\alpha_u)^{2}/(360m_e^{4})$. The matching at $m_e$ fixes them at one loop, and the
inverse-mass expansion's truncation is the corner's $(p/m_e)^{4}$.

| quantity | value |
|---|---|
| $c_1$ | $7.6311\times10^{84}$ |
| $c_2$ | $1.3157\times10^{85}$ |
| dimension | 8 |
| loop order | one, $(2\pi\alpha_u)^{2}$ |
| matching point | $m_e$ |
| remainder | $(p/m_e)^{4}$ |

The article's point is that the coefficients are not free: the electron's loop fixes them, and their dimension fixes
the corner's error.

## Summary of Notation

| symbol | meaning |
|---|---|
| $c_1$ | the $(F^{2})^{2}$ coefficient |
| $c_2$ | the $(F\tilde F)^{2}$ coefficient |
| $F\tilde F$ | the pseudoscalar invariant |
| $m_e^{4}$ | $7.7753\times10^{-92}$ |
| $(p/m_e)^{4}$ | the corner's remainder |

## Further Reading

- [The Box Behind the Four-Photon Vertex](the-box-behind-the-four-photon-vertex-six-diagrams-contracted-to-one.html). The amplitude the matching uses.
- [Dimension-Six Four-Fermion Operators](dimension-six-four-fermion-operators-allowed-f-cubed-forbidden.html). Why there is no dimension-6 photonic term.
- [The Photon Gas at Dimension Eight](the-photon-gas-at-dimension-eight-alpha-squared-t-over-m-e-to-the-fourth-and-the-casimir-coefficient.html). The coefficients' thermodynamics.
- [The Effective Theory](the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html). The construction in general.
- [The Two Cuts' Order](the-two-cuts-order-the-derivative-cut-before-the-loop-cut-and-the-anomaly-it-buys.html). The order the matching requires.
- [The Deleted $F^4$ Tower](the-deleted-f-four-tower-euler-heisenberg-as-the-only-piece-the-classical-limit-removes.html). The coefficients' origin in the deletion.
