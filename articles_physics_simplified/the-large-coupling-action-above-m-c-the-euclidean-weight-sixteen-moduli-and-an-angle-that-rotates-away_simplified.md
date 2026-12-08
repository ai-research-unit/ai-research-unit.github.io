# __The Large-Coupling Action Above $M_{\mathrm{VR}}$: The Euclidean Weight, Sixteen Moduli and an Angle That Rotates Away (simplified)__

----> <a href="../articles_physics/the-large-coupling-action-above-m-c-the-euclidean-weight-sixteen-moduli-and-an-angle-that-rotates-away.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The large-coupling corner's action is the phase's action continued to Euclidean signature and restricted to a topological sector, whose weight spans a hundred and fifty-five orders of magnitude across the phase's window; but the sector's contribution is not the small exponential alone, because the one-instanton measure carries a large power $(2\pi/\alpha_4)^8$; and the angle $\theta_4$ carries no physics, because the eight Weyl fields are massless and a chiral rotation removes it.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

$$
S_E=\frac{8\pi^2}{g_4^2}|n|=\frac{2\pi}{\alpha_4}|n|,\qquad n\in\mathbb{Z},\qquad e^{-2\pi/\alpha_4}=\begin{cases}9.0\times10^{-48}, & \alpha_4=0.058\\ 3.7\times10^{-203}, & \alpha_4=0.0135\end{cases},\qquad \theta_4\ \text{rotates away}
$$

## The Load-Bearing Ideas

### 1. The Euclidean action and the topological term

$$
S_E=\int d^4x_E\Bigl[\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}+\tfrac14\sum_{a,\imath,\jmath}\tilde{F}_{a,\imath\jmath}F_{a,\imath\jmath}\,\theta_4\Bigr],\qquad \tilde{F}_{a,\imath\jmath}=\tfrac12\varepsilon_{\imath\jmath\kappa\lambda}F_{a,\kappa\lambda},
$$

with $F$ the field strength, $\tilde F$ its dual and $\theta_4$ the angle: the first term is positive definite and the second is a total derivative, so the second cannot change the equations and can change the weight — a combination that makes a lower bound possible.

$$
\tfrac14\bigl(F\mp\tilde{F}\bigr)^2=\tfrac12F^2\mp\tfrac12F\tilde{F}\ \ge0\qquad\Longrightarrow\qquad S_E\ \ge\ \frac{8\pi^2}{g_4^2}|n|,\qquad n=\frac{1}{8\pi^2}\int\operatorname{tr}\bigl(F\wedge F\bigr)\in\mathbb{Z},
$$

the integrality being the topology's: $\pi_3(\mathrm{SU}(4))=\mathbb{Z}$, so the winding number is an integer and the bound is attained exactly on the (anti-)self-dual configurations. The $8\pi^2$ and not $16\pi^2$ is the trace's: with $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ the unit-charge configuration has $\int\operatorname{tr}(F\wedge F)=8\pi^2$, the helicity quantum's $8\pi^2\mathbb{Z}$.

The equality $8\pi^2/g_4^2=2\pi/\alpha_4$ is one line of algebra: with $\alpha_4=g_4^2/4\pi$, $8\pi^2/(4\pi\alpha_4)=2\pi/\alpha_4$ — so the action's exponential is $e^{-2\pi/\alpha_4}$, and the exponent is $108.3$ at $M_X$ and $466$ at $M_P$.

### 2. The weight, its prefactor, and the two ends of a window

$$
Z_1\ \sim\ \Bigl(\frac{2\pi}{\alpha_4}\Bigr)^{2N}e^{-2\pi/\alpha_4}\times\bigl(\text{moduli measure}\bigr),\qquad 2N=8\ \text{for }\mathrm{SU}(4),
$$

the prefactor being a power of the same number that appears in the exponent: the collective-coordinate measure brings $(8\pi^2/g^2)^{2N}$ and the modulus integration brings the rest, and for $\mathrm{SU}(4)$ the power is eight.

| $\alpha_4$ | exponent $2\pi/\alpha_4$ | $e^{-2\pi/\alpha_4}$ | $(2\pi/\alpha_4)^8$ | product |
|---|---|---|---|---|
| $0.058$ at $M_X$ | $108.3$ | $9.0\times10^{-48}$ | $\approx1.9\times10^{16}$ | $\approx1.7\times10^{-31}$ |
| $0.0135$ at $M_P$ | $466$ | $3.7\times10^{-203}$ | $\approx2.2\times10^{21}$ | $\approx8.3\times10^{-182}$ |

The prefactor is a fixed power and not a small correction: at $M_X$ it is $1.9\times10^{16}$ and at $M_P$ $2.2\times10^{21}$, lifting the exponential by sixteen and twenty-one orders of magnitude — enough to change the leading digits and not enough to change the verdict. So a reader who quotes $10^{-48}$ and $10^{-203}$ has quoted the exponential and not the contribution, which is $1.7\times10^{-31}$ and $8.3\times10^{-182}$; the corner's own range is a range of the exponential.

Both statements can be true: the range $10^{-47}$ to $10^{-202}$ is the exponential's, and it is the right range for "how small can a topological weight be", while the contribution additionally carries a large prefactor — the article's claim being that the corner's number is the exponential and should be labelled as such. The two ends are two evaluations and not a range of ignorance: $\alpha_4=0.058$ is matched at $M_X$ and $0.0135$ is computed at $M_P$ by the coupling's running, so the weight's span is the phase's own span in energy, a hundred and fifty-five orders because the exponent is linear in $1/\alpha$ and the coupling spans a factor of four. The objection that a weight of $10^{-203}$ is indistinguishable from zero is answered by the claim being about what the sector is: a topological contribution whose size is a computable function of the coupling and whose prefactor exceeds the exponential by a known power — whether it matters is a question about the observable.

### 3. Sixteen moduli, and what they are

$$
4N=16=\underbrace{4}_{\text{translations}}+\underbrace{1}_{\text{scale }\rho}+\underbrace{11}_{\text{orientations}}.
$$

The count is $4N$ and the split is $4+1+(4N-5)$, so eleven orientations for $N=4$; and the orientation parameters are of two kinds, so a reader who counts only one will get eight. The embedding contributes $4N-8$ and the instanton's own rotations three: the instanton sits in an $\mathrm{SU}(2)$ subgroup, and the space of such embeddings is the coset $\mathrm{SU}(4)/(\mathrm{SU}(2)\times\mathrm{SU}(2)\times\mathrm{U}(1))$ of dimension $15-3-3-1=8$, while the $\mathrm{SU}(2)$ instanton also carries its own three rotational parameters which the embedding does not — so $8+3=11=4N-5$. The missing three are the internal rotations of the solution rather than of its embedding; the moduli space is a hyperkähler quotient of dimension $4N$, quoted and not re-derived.

The moduli are the integration variables of the one-instanton measure, and the scale $\rho$ is the one that runs: the quantum theory's instanton density is $\int d\rho/\rho^5$ times the running coupling at $1/\rho$, so the moduli are where the renormalisation group enters the topological sector. A large instanton probes small momenta and a small one large, so the $\rho$ integral spans the phase's window and is cut off at both ends — below by $M_{\mathrm{VR}}$, where the group changes, and above by $\Lambda$, where the truncation ends; the corpus does not evaluate that integral.

### 4. The angle that rotates away

The angle enters only as a total derivative, $\theta_4\operatorname{tr}(F\wedge F)=\theta_4\,\mathrm{d}\,\mathrm{CS}(A)$, so it changes no equation of motion and its only effect is a weight $e^{in\theta_4}$ per winding sector, a relative phase between the $|n\rangle$. A chiral rotation of the eight Weyl fields shifts it: under $\xi_f\to e^{i\alpha\mathsf{V}_{\mathrm{vol}}}\xi_f$ the measure shifts by the anomaly, $\theta_4\to\theta_4-2\alpha c_4$ with $c_4$ the anomaly coefficient, and the action is invariant under the rotation because every fermion is massless — there is no $\bar\xi\xi$ to break it.

So the angle can be set to zero by choosing $\alpha$ and carries no physics: the statement is exact above $M_{\mathrm{VR}}$ and fails below, where the fermions acquire masses and the rotation is no longer a symmetry. A reader who expects a strong-$CP$ problem of the ordinary kind will not find one here — the phase is above $M_{\mathrm{VR}}$, the fermions are massless and the angle is a gauge choice; the problem returns below $M_{\mathrm{VR}}$, and the corpus's silence there is a silence about the broken phase. The objection that a removable angle should not be counted is answered by the census counting rows: $\theta_4$ is a row's coefficient, admitted by the group and by dimension, and its removability is a statement about the phase and not about the ledger.

## Five-Sentence Summary

1. Continuing the action to Euclidean signature and restricting to winding number $n$ gives $S_E=2\pi|n|/\alpha_4$, bounded below and saturated on self-dual configurations.
2. The one-instanton measure carries $(2\pi/\alpha_4)^8$, so the contribution is $1.7\times10^{-31}$ at $M_X$ and $8.3\times10^{-182}$ at $M_P$ rather than the exponentials alone.
3. The two evaluations are the phase's own energy span, a hundred and fifty-five orders because the exponent is linear in $1/\alpha$.
4. One instanton has sixteen moduli, four translations, one scale and eleven orientations, the last being eight embedding directions plus three internal rotations.
5. The scale modulus runs, the $\rho$ integral is cut off at both ends and unevaluated, and the angle rotates away by a chiral rotation because the fermions are massless above $M_{\mathrm{VR}}$.

## One-Sentence Version

The large-coupling sector weighs $e^{-2\pi/\alpha_4}$ times $(2\pi/\alpha_4)^8$, spans a hundred and fifty-five orders between $M_X$ and $M_P$, sits on sixteen moduli, and carries an angle that a massless chiral rotation removes.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph.

Kept: the boxed weight with both numerical cases; the two-term Euclidean action; the completion of the square and the bound; the $\pi_3$ integrality; the $8\pi^2$-versus-$16\pi^2$ trace remark; the $2\pi/\alpha_4$ algebra with both exponents; the $Z_1$ display; the full arithmetic table with products; the sixteen-and-twenty-one order lifts; the two-evaluations-not-a-range statement and the factor three and a half; the $10^{-203}$ objection; the $4+1+11$ split with the coset dimension; the hyperkähler quotient; the $\int d\rho/\rho^5$ density and the two cutoffs; the total-derivative and anomaly shift; the below-$M_{\mathrm{VR}}$ failure; and the census objection.
