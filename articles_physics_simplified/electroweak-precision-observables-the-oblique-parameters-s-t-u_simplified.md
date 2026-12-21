# __Electroweak Precision Observables: the Oblique Parameters $S$, $T$, $U$ (simplified)__


----> <a href="../articles_physics/electroweak-precision-observables-the-oblique-parameters-s-t-u.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Three numbers summarise what any heavy new sector does to the electroweak connections — $S$, $T$ and $U$ — and they exist because the vacuum polarisation of those bosons has more freedom than the theory's three inputs can fix: the freedom is three-dimensional, $8-2-3=3$, and that dimension is a count, not a convention.

The material is standard theory written in the corpus's language: no number in it is derived from the biquaternion algebra, and the framework section separates the linear algebra the algebra can host from the part imported with the particle content.

## The Load-Bearing Ideas

### 1. The count, and why three and not more

Four self-energy functions, each with a value and a slope at zero momentum, give eight numbers; electromagnetic local invariance sets two of the values to zero; and the three measured inputs $2\pi\alpha_u$ (the fine-structure constant), $G_F$ (the Fermi constant) and $M_Z$ (the neutral boson mass) absorb three more.

| Step | Removed | Reason |
|---|---|---|
| four functions, value and slope | $8$ remain | definition |
| $\Sigma_{\gamma\gamma}(0)=0$ and $\Sigma_{Z\gamma}(0)=0$ | $6$ remain | electromagnetic local invariance |
| $\alpha_u$, $G_F$, $M_Z$ as inputs | $3$ remain | they fix three normalisations |
| the survivors | $S$, $T$, $U$ | by definition |

The three inputs are measurements of three combinations of the same eight numbers — $2\pi\alpha_u$ the residue of the photon propagator, $G_F$ the charged-current normalisation at zero momentum transfer, $M_Z$ the position of the neutral pole — so which input removes which number depends on the basis, but the dimension of what is left is invariant. What the inputs cannot fix is the *relative* normalisation of the charged and neutral sectors, which is the combination in $T$; the derivatives supply two more. $\Sigma_{WW}$ enters with both value and slope, the value in $T$ and the slope in $U$, and the $W$ enters two parameters while the $Z$ enters three because the $Z$ mixes with the photon and the $W$ does not.

### 2. The definitions

$$
S=\frac{4s_W^2c_W^2}{2\pi\alpha_u}\Bigl[\Sigma'_{ZZ}(0)-\frac{c_W^2-s_W^2}{s_Wc_W}\Sigma'_{Z\gamma}(0)-\Sigma'_{\gamma\gamma}(0)\Bigr],
$$

$$
T=\frac{1}{2\pi\alpha_u}\Bigl[\frac{\Sigma_{WW}(0)}{M_W^2}-\frac{\Sigma_{ZZ}(0)}{M_Z^2}\Bigr],\qquad U=\frac{4s_W^2}{2\pi\alpha_u}\Bigl[\Sigma'_{WW}(0)-c_W^2\Sigma'_{ZZ}(0)-2s_Wc_W\Sigma'_{Z\gamma}(0)-s_W^2\Sigma'_{\gamma\gamma}(0)\Bigr],
$$

with $\Sigma_{VV'}(q^2)$ the transverse part of the self-energy, the prime a derivative in $q^2$, and $s_W$, $c_W$ the sine and cosine of the Weinberg angle. All three are shifts, defined with a reference Standard Model of some reference top and Higgs mass subtracted. The transverse part is the only physical one: the longitudinal projector never contributes to a physical amplitude, since a conserved external current annihilates it — "the photon self-energy is transverse" and "the longitudinal projector is invisible to a conserved current" are the same statement, and both are the Ward identity. The two values that vanish do so because a massless photon cannot mix with anything at zero momentum, since a mixing would give it a mass; the two that do not are the masses themselves, $\Sigma_{ZZ}(0)=M_Z^2$ and $\Sigma_{WW}(0)=M_W^2$. The truncation to value and first derivative is the definition of "oblique": the new physics is assumed heavy compared with $M_Z$, so its contribution is a low-order polynomial in $q^2/M^2$.

### 3. What each measures

A custodial-respecting sector has the same two-point function in the charged direction and in the neutral direction of the same isospin multiplet, $\Sigma_{WW}(q^2)=\Sigma_{W_3W_3}(q^2)$ for all $q^2$; at $q^2=0$ this reads $\Sigma_{WW}(0)=c_W^2\Sigma_{ZZ}(0)$, which is $M_W^2=M_Z^2c_W^2$ — one relation, evaluated and differentiated, produces the zeros of $T$ and $U$.

- $T$ measures the relation at $q^2=0$: the two masses not being in the custodial ratio — it is the $\rho$ parameter written as a deviation, and at leading order $(2\pi\alpha_u)T=M_W^2/(M_Z^2c_W^2)-1=\rho-1$, so for the measured $T=0.05$, $\rho-1=3.6\times10^{-4}$, the custodial relation holding to four parts in ten thousand.
- $U$ measures the relation in its $q^2$ derivative: the two slopes not being in the custodial ratio; for a heavy sector it is suppressed relative to $S$ by $M_Z^2/M^2$.
- $S$ measures neither: it is the overall size of the isospin-breaking sector the relation does not constrain — not the $W_3$–$B$ function alone, since in the definition it appears with coefficient $-(c_W^2-s_W^2)/(s_Wc_W)$ against $\Sigma'_{Z\gamma}$ and $-1$ against $\Sigma'_{\gamma\gamma}$, so a sector whose $\Sigma_{3Y}$ vanishes still contributes.

That is why the pairing $S$–$T$ carries nearly all the information and $U$ is quoted last, with the largest relative uncertainty.

### 4. The measured values, and the correlation that matters

From the electroweak fit to the LEP and SLD data, $M_W$, $m_t$ and the $Z$-pole asymmetries, with the Higgs mass fixed at $4.0876\times10^{-18}$: $S=0.00\pm0.07$, $T=0.05\pm0.06$, $U=0.02\pm0.06$. The third digit is not meaningful and moves between editions and fits; what is stable is the size, a few hundredths, the same size as the standard estimate $N_c/(6\pi)$ for one chiral doublet. The three are consistent with zero, which is the sharpest statement in the sector: no new sector that couples obliquely to the connections sits at the electroweak scale — but the sentence is weaker than it sounds, for the reasons in idea 6.

$S$ and $T$ are quoted with a correlation close to $+0.9$, and both consequences are routinely ignored: the errors are not independent, so adding $\pm0.07$ and $\pm0.06$ in quadrature is wrong; and with those uncertainties the combination $S-1.2T$ is measured to $\pm0.020$ while the orthogonal one, $S+0.84T$, only to $\pm0.090$ — a factor of four and a half. Which axis a sector sits on decides its bound: a heavy scalar doublet raises $S$ and lowers $T$, so it moves along $S-1.2T$, the *tight* direction, which is why mass limits on such doublets are tight; the direction that hides is $S$ and $T$ rising together.

Some twenty quantities — $M_Z$, $\Gamma_Z$, $\sigma_{\mathrm{had}}$, the three $R_\ell$, the three $A_{FB,0,\ell}$, the three $A_\ell$ from SLD, $A_b$, $A_{FB,0,b}$, $A_c$, $A_{FB,0}$, $M_W$, $\Gamma_W$, $m_t$ — are fitted by three parameters, and the fact that the fit does not fail is the evidence that the oblique approximation captures the data at the current precision. The reduction discards nothing untested: a sector coupling directly to fermions would show as a residual, and the residuals are consistent with zero — the oblique reduction is a hypothesis, and the fit tests it at the same time as it tests the parameters.

### 5. The Higgs mass and the fit that predicted it

In the Standard Model the Higgs contributes to $S$ logarithmically,

$$
\frac{dS}{d\ln M_H}=\frac{1}{6\pi}=0.053,
$$

so a factor of two in $M_H$ moves $S$ by $0.037$, about half the experimental uncertainty, and a factor of eight moves it by $0.11$; the sign is positive, so a heavier Higgs pushes $S$ up. With $S$ consistent with zero a heavy Higgs was disfavoured, and the fit with $M_H$ free gave a central value near $2.9328\times10^{-18}$ with a 95 per cent upper bound near $5.2241\times10^{-18}$ — the sector's most-quoted number for a decade. The Higgs was found at $4.0876\times10^{-18}$, inside the window: the one place in the sector where a precision fit predicted a mass before discovery, under three stated assumptions — the Standard Model particle content, the oblique truncation, and the measured top mass. The same fit cannot predict a new sector's mass, since such a sector enters with three unknown parameters rather than one; what it supplies for new physics is an allowed region in the $S$–$T$ plane. The factor $1/(6\pi)$ is a slope in the Higgs mass and is not the same as the large-$N$ estimate $N_c/(6\pi)$ for a chiral doublet's $S$, which is a finite mixing from a fermion loop.

### 6. What the parameters cannot see

The three describe new physics coupling to the Standard Model *only* through the connection self-energies, and that assumption fails in identifiable ways: a $Z'$ with direct fermion couplings produces four-fermion operators rather than self-energies, so a full four-fermion fit is needed; leptoquarks with flavour structure need flavour-specific observables, since their couplings carry generation indices; new physics lighter than $M_Z$ breaks the expansion in $q^2/M^2$, needing a full momentum-dependent analysis; a sector coupling only to the Higgs shifts $M_H$ and the quartic rather than the phase functions, needing the Higgs couplings; and anything with a large width is not a heavy state, needing a line-shape analysis.

### 7. What the framework supplies

The multiplet structure behind the custodial relation is the display of the compact factor $\mathrm{SU}(2)=\mathrm{Spin}(3)$, and the custodial group is the diagonal rotor acting by the Hermitian pair, which is the spatial rotation — so $T=0$ when the vacuum is fixed by the diagonal rotor, $U=0$ with $T$ when no further carrier splits off at the same order, and $S$ measures how far the vacuum's carrier is from the trivial one, which is why it is the one parameter that does not vanish for a degenerate heavy sector. None of this computes a number: it names the objects whose failure to be symmetric the three parameters measure, and it is why the count is three — the rotor has three carriers, one per spin.

## Five-Sentence Summary

1. Four self-energy functions with value and slope give eight numbers, two values vanish by electromagnetic local invariance, and three are absorbed by $\alpha_u$, $G_F$ and $M_Z$, leaving the three-dimensional space of $S$, $T$ and $U$ — a count, not a convention.
2. $T$ is the value mismatch of the custodial relation and equals $\rho-1$ over $2\pi\alpha_u$, $U$ is the slope mismatch, suppressed by $M_Z^2/M^2$, and $S$ is the overall size of isospin breaking not constrained by that relation.
3. The measured values are $S=0.00\pm0.07$, $T=0.05\pm0.06$, $U=0.02\pm0.06$, with $S$–$T$ correlation near $+0.9$, so $S-1.2T$ is measured to $\pm0.020$ and $S+0.84T$ only to $\pm0.090$.
4. The Higgs slope $dS/d\ln M_H=1/(6\pi)=0.053$ produced a 95 per cent upper bound of $5.2241\times10^{-18}$, and the Higgs was found at $4.0876\times10^{-18}$.
5. The parameters see only oblique new physics — not $Z'$ couplings, leptoquark flavour, light states, Higgs-only sectors or broad resonances — and the framework names the carriers whose symmetry failure they measure without computing any number.

## One-Sentence Version

Three parameters exist because eight self-energy numbers minus two Ward identities minus three inputs leave three, and they measure the three ways a heavy sector can break custodial symmetry — the measured values, all consistent with zero and strongly correlated, turning that into the tightest bound the sector has.

## What This Simplification Omits

- The summary, notation table, further reading, the self-energy projector algebra in full, the section "The Custodial Limit as the Zero of Two Parameters" beyond its results, "What a Heavy Sector Would Shift", and the scheme section.

Kept: the claim; the standard-theory standing; the $8-2-3=3$ count with the full four-step table; the three input identifications; the relative-normalisation argument; the $W$-versus-$Z$ remark; all three definitions with $\Sigma'$ notation; the shift convention and reference masses; the transverse/Ward statement; the two vanishing values and the two mass values; the truncation as the definition of oblique; the custodial relation $\Sigma_{WW}=\Sigma_{W_3W_3}$ and $M_W^2=M_Z^2c_W^2$; the three bullets with $(2\pi\alpha_u)T=\rho-1$, $3.6\times10^{-4}$, the suppression, and the $-(c_W^2-s_W^2)/(s_Wc_W)$ coefficient; the measured values with the $4.0876\times10^{-18}$ reference; the $N_c/(6\pi)$ comparison; the $+0.9$ correlation with $\pm0.020$, $\pm0.090$ and the factor of four and a half; the heavy-doublet axis; the twenty-observable list and the residual argument; $1/(6\pi)=0.053$ with $0.037$ and $0.11$; the $2.9328\times10^{-18}$ central value and $5.2241\times10^{-18}$ bound; the found mass and the three assumptions; the allowed-region statement; the $1/(6\pi)$ versus $N_c/(6\pi)$ warning; the full five-row blindness table in prose; and the framework's carrier reading with the three zero statements.
