# __Minimal Coupling at One Loop: The Primordial Model on a Frame, the Curvature Potential and the Vacuum Energy (simplified)__

----> <a href="../articles_physics/minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The one-loop effective action of the primordial content on a frame is the flat determinant with every mass replaced by a function of the local curvature, $\Gamma=S+\frac{1}{2\pi}\Gamma_1+\cdots$ with $\Gamma_1=\frac12\operatorname{STr}\ln S^{(2)}/\mu^{2}$; the two scalar masses become $m_{15}^{2}(R)=\mu_\Xi+\xi_1R$ and $m_1^{2}(R)=\mu_\Xi+4\mu_s+(\xi_1+4\xi_2)R$; the potential becomes a function of two variables with a critical curvature $R_c=-\mu_\Xi/\xi_1$ at which the group breaks; the three $\xi$'s run toward a fixed point rather than being fixed by the content; and the vacuum energy at one loop is a calculable number that is $2.5\times10^{65}$ times the measured density.

**Symbols:** $\Gamma,\Gamma_1$ the effective action and its one-loop part, $\mu$ the subtraction point (not $\mu_\Xi$, a mass); $\Xi$ the Hermitian $4\times4$ scalar with sixteen real components, $\mu_\Xi$ the traceless mass coefficient, $\mu_s$ the singlet's, $\lambda_1$–$\lambda_4$ the quartics; $\xi_1$, $\xi_2$, $\xi_R$ the three curvature coefficients, with $\xi_{\mathrm{eff}}=\xi_1+4\xi_2$ on the singlet; $m_{15}^{2}(R)$, $m_1^{2}(R)$ the two masses on a frame; $R_c$ the curvature at which the traceless mass vanishes; $a$, $c$ the Weyl-anomaly coefficients; $b_0=\frac{34}{3}$ the gauge one-loop coefficient; $M_{\mathrm{VR}}$ the phase scale; $R$ the scalar curvature; $a_2$ the Seeley–DeWitt coefficient.

## The Load-Bearing Ideas

### 1. The curvature enters the Hessian and nowhere else

$\xi_1R\operatorname{tr}\Xi^{2}$ and $\xi_2R(\operatorname{tr}\Xi)^{2}$ are quadratic in the field and carry no derivative, so on a constant background they are mass terms. That is the whole mechanism: on $\Xi_0=\rho\mathbb 1$ the invariants are $\operatorname{tr}\Xi^{2}=4\rho^{2}$ and $(\operatorname{tr}\Xi)^{2}=16\rho^{2}$, so the traceless directions get $\mu_\Xi+\xi_1R$ and the singlet gets $\mu_\Xi+4\mu_s+(\xi_1+4\xi_2)R$. The pair multiplying $R$ is the pair the tree-level conformal condition was written in, in a new role. The fermions do not shift, because the Yukawa carries no curvature coupling at dimension four — and that asymmetry is why the stability boundary of the potential moves with $R$.

### 2. The determinant runs over the fibre, not over the frame's labels

The trace in $\operatorname{STr}$ is an internal trace over sixteen real components; the frame's four labels are contracted before the determinant is taken. So the blindness the companion article establishes at tree level survives quantisation: the quantum theory sees the *number* of internal states in the multiplicity and no internal index in any coupling.

### 3. The potential is a function of two variables, and the second has a boundary

$V_1(\rho;R)=\frac{1}{64\pi^{2}}\sum_i n_i m_i^{4}(\rho,R)(\ln(m_i^{2}/\mu^{2})-\frac32)$, and because $\frac{d}{dx}[x^{2}(\ln x-\frac32)]=2x(\ln x-1)$, the leading curvature correction is $\delta V_1=\frac{R}{32\pi^{2}}\sum_i n_i\xi_i m_i^{2}(\ln(m_i^{2}/\mu^{2})-1)$. At $R_c=-\mu_\Xi/\xi_1$ the traceless mass vanishes and the symmetric point becomes a saddle: the group breaks along the traceless directions. At tree level the odd channel $\xi_RR\operatorname{tr}\Xi$ *displaced* the vacuum along the singlet and kept $\mathrm{SU}(4)$ exact; at one loop the even channels can *end* the phase. The two are not versions of one thing.

### 4. The three coefficients run, and the conformal point is a fixed point

Each flow is proportional to the deviation of its channel from the conformal value, $\beta_{\xi_1}\propto(\xi_1-\frac16)$ and likewise for $\xi_{\mathrm{eff}}$, while $\beta_{\xi_R}\propto\xi_R$ because $R\operatorname{tr}\Xi$ is the only odd operator of dimension three and nothing can mix with it. So the tree-level point $(1/6,0)$ is a fixed point of the flow and not a coincidence of one order, and $\xi_R=0$ — the requirement the matter sector cannot meet alone — is radiatively stable. The content does not supply the values; it supplies their derivatives, which is the only sense in which it can be said to select anything.

### 5. The trace is four kinds of term, and the numbers are additions

$\Theta=\sum_I\beta_I\partial\mathcal L/\partial g_I$ runs over the classical scalar trace, the gauge anomaly ($0.1048$ of the gauge density, $b_0=\frac{34}{3}$), the Weyl anomaly and the three $\beta_\xi$ terms. The Weyl coefficients follow from the corpus's own formula with sixteen scalars, four Dirac fields and fifteen vectors:

$$
a=\frac{16+44+930}{90}=11,
\qquad
c=\frac{16+24+180}{120}=\frac{11}{6}.
$$

At $\Xi=0$ and $F=0$ only the geometric term survives, so the vacuum's trace is $cW^{2}-aE_4$: the companion article's "the whole of the cosmological constant is quantum" holds for the trace as well.

### 6. The vacuum energy is a number with nothing to cancel it

At the symmetric point only the scalars are massive, so $\rho_\Lambda^{(1)}=\frac{1}{64\pi^{2}}[15\mu_\Xi^{2}(\ln\frac{\mu_\Xi}{\mu^{2}}-\frac32)+(\mu_\Xi+4\mu_s)^{2}(\ln\frac{\mu_\Xi+4\mu_s}{\mu^{2}}-\frac32)]$, which at $\mu_\Xi^{1/2}\sim M_{\mathrm{VR}}\gtrsim8.17\times10^{-15}$ is $\approx\frac{1}{64\pi^{2}}M_{\mathrm{VR}}^{4}\approx7.05\times10^{-60}$, or $2.5\times10^{65}$ times the measured density. The quartic divergence is absorbed by $\Lambda$ and the quadratic one by $1/G$, so the problem is not divergence but the finite remainder; and above VR the classical energy is exactly zero, so there is no classical term to cancel it against.

### 7. The four gravitational coefficients are free in value and fixed in flow

The determinant's divergences are local and the local terms of dimension four or less on a frame are the companion article's ledger: $\sqrt{|g|}$, $\sqrt{|g|}R$, $R^{2}$, $W^{2}$, $E_4$ and the matter–curvature terms. A divergence in one is a counterterm in the same one, so the four coefficients acquire beta functions and no value. That is the exact qualification of the ledger's "the content fixes none of these": it fixes none of the values and all of the derivatives.

| result | tree level | one loop |
| --- | --- | --- |
| blindness, the commutator, three channels | exact | exact |
| the conformal point $(1/6,0)$ | selected by the trace | a fixed point of the flow |
| the tadpole's shift | linear in $R$ | denominator $m_1^{2}(R)$ |
| the symmetric minimum | a region in the matter couplings | plus a boundary at $R_c$ |
| the classical vacuum energy | zero | zero, with $2.5\times10^{65}$ on top of it |

## What the Article Does Not Claim

It does not compute the constant in any beta function: the structure is quoted and the constant is declared the trace normalisation's. It does not predict $\mu_\Xi$, and its critical curvature is a formula in a coupling the content does not supply. It does not resum the logarithm, so the potential is valid only near the subtraction point. It does not vary the frame: $R$ is a parameter and the article has no gravitational equation. And it does not derive the $R\ln R$ and higher terms that a full curvature expansion would carry.

## Five-Sentence Summary

1. The one-loop effective action on a frame is the flat determinant with every mass replaced by a function of the curvature, and the replacement is done by the Hessian because a curvature coupling quadratic in the field is a mass term.
2. The two masses become $m_{15}^{2}(R)=\mu_\Xi+\xi_1R$ and $m_1^{2}(R)=\mu_\Xi+4\mu_s+(\xi_1+4\xi_2)R$, with the fermions unshifted.
3. The potential becomes $V_1(\rho;R)$ with a leading correction $\frac{R}{32\pi^{2}}\sum n_i\xi_i m_i^{2}(\ln(m_i^{2}/\mu^{2})-1)$, and at $R_c=-\mu_\Xi/\xi_1$ the symmetric phase ends: the group breaks along the traceless directions.
4. The three coefficients run with betas proportional to $(\xi-\frac16)$ and to $\xi_R$, so the tree-level conformal point is a fixed point and $\xi_R=0$ is radiatively stable.
5. The trace is four kinds of term with $a=11$ and $c=\frac{11}{6}$ exact by addition, and the one-loop vacuum energy is $7.05\times10^{-60}$, $2.5\times10^{65}$ times the measured value, with no classical term to cancel it.

## One-Sentence Version

Quantising the primordial content on a frame turns the two masses into two functions of the curvature, gives the symmetric phase a boundary at $R_c=-\mu_\Xi/\xi_1$, turns the three curvature coefficients into running couplings with a fixed point at the conformal values, and makes the vacuum energy a number that is sixty-five orders too large with nothing classical to cancel it.

## What This Simplification Omits

- The three named assumptions of the background (constant curvature, one loop, classical frame) and the discussion of why the derivative and curvature expansions coincide on a frame.
- The corrected odd-channel shift $\langle\operatorname{tr}\Xi\rangle=-2\xi_RR/m_1^{2}(R)$ and the remark that its linearisation fails at the same curvature that ends the phase.
- The four-row trace table's derivation, the $R$-dependent vacuum energy $\delta\rho_\Lambda(R)$, and the eight checks with their exact arithmetic.

Kept: the claim; the symbol list; the mechanism; the two mass functions; the blindness's survival; the potential's second boundary; the running and the fixed point; the trace with $a=11$, $c=\frac{11}{6}$ and $0.1048$; the vacuum-energy number and what absorbs it; the free-in-value, fixed-in-flow reading of the ledger; and the survives/moves table.
