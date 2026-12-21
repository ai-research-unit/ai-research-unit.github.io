# __Matching the Electron Out: The Wilson Coefficients at $1/m$__ (simplified)

----> <a href="../articles_physics/matching-the-electron-out-the-wilson-coefficients-at-inverse-m.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Integrating the electron out at $m_e$ leaves the two four-photon operators at dimension 8, with $c_1=(2\pi\alpha_u)^{2}/(90m_e^{4})$ and $c_2=7(2\pi\alpha_u)^{2}/(360m_e^{4})$. The matching at $m_e$ fixes them at one loop, and the inverse-mass truncation is the corner's $(p/m_e)^{4}$ remainder.

$$
\boxed{\;
\mathcal L_{\mathrm{eff}}=-\frac14F_{\imath\jmath}F_{\imath\jmath}+c_1(F_{\imath\jmath}F_{\imath\jmath})^{2}+c_2(F_{\imath\jmath}\tilde F_{\imath\jmath})^{2}+\cdots,
\qquad
c_1=\frac{(2\pi\alpha_u)^{2}}{90m_e^{4}},
\qquad
c_2=\frac{7(2\pi\alpha_u)^{2}}{360m_e^{4}}
\;}
$$

## The Load-Bearing Ideas

### 1. The two bases

The same pair is written two ways, and the corpus's Euler–Heisenberg shelf uses the second:

$$
\mathcal L_{\mathrm{eff}}=\frac{2(2\pi\alpha_u)^{2}}{45m_e^{4}}\Bigl[(\mathbf E^{2}-\mathbf B^{2})^{2}+7(\mathbf E\cdot\mathbf B)^{2}\Bigr]
=\frac{(2\pi\alpha_u)^{2}}{90m_e^{4}}(F^{2})^{2}+\frac{7(2\pi\alpha_u)^{2}}{360m_e^{4}}(F\tilde F)^{2},
$$

with $F^{2}=2(\mathbf B^{2}-\mathbf E^{2})$ and $F\tilde F=-4\mathbf E\cdot\mathbf B$. The $7$ is the same in both writings: the factors $4$ and $16$ from the invariants' normalisation carry $2/45\to1/90$ and $14/45\to7/360$.

### 2. The operator list and the coefficients' dimension

At dimension 4 the Maxwell term; at dimension 6 no purely photonic operator; at dimension 8 the two four-photon operators. A dimension-8 coefficient has dimension $-4$, so it is a power of $1/m_e$: the box is one loop ($(2\pi\alpha_u)^{2}$) and the mass enters as $1/m_e^{4}$.

The matching produces two sets, not one: the four-photon pair from the photon channel of the four-point function, and the four-fermion pair at dimension 6 with coefficient $e^{2}/m_e^{2}$ from the fermion channel (single-photon exchange plus an $(2\pi\alpha_u)^{2}/m_e^{2}$ loop correction). Different external legs, different dimensions, no diagram feeding both; the four-fermion pair is the contact term the two-component theory carries.

### 3. The numbers

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

$$
c_1=\frac{5.325\times10^{-5}}{90\times7.7753\times10^{-92}}=7.6311\times10^{84},
\qquad
c_2=\frac{7\times5.325\times10^{-5}}{360\times7.7753\times10^{-92}}=1.3157\times10^{85}.
$$

### 4. The matching condition

The full theory's low-momentum four-photon amplitude equals $c_1$ times the $(F^{2})^{2}$ vertex plus $c_2$ times the $(F\tilde F)^{2}$ vertex. The equality at $p\ll m_e$ fixes both. The amplitude is the box's low-energy limit, and the coefficients are scheme-independent because the operators are the only ones with the right quantum numbers at dimension 8.

### 5. No subtraction needed

The four-photon amplitude is finite by gauge invariance and the Ward identity: no counterterm, no running at leading order (the electron is the lightest charged particle). The matching's accuracy is $(2\pi\alpha_u)^{2}$; the next order, $(2\pi\alpha_u)^{3}$, is smaller than the $(p/m_e)^{4}$ remainder at optical momenta.

### 6. The predictions

| observable | correction |
|---|---|
| photon gas | $(2\pi\alpha_u)^{2}(T/m_e)^{4}$ |
| Casimir | $(2\pi\alpha_u)^{2}/(m_e^{4}d^{8})$ |
| light-by-light | $c_1,c_2$ |
| birefringence | $c_2B^{2}$ |

Each is the coefficients' dimension written as a suppression, and each carries the same $(p/m_e)^{4}$ error.

### 7. The expansion's two sides

The coefficients' $1/m_e^{4}$ and the remainder's $(p/m_e)^{4}$ are the same statement seen from the two sides of the matching: the first is the coefficient's dimension, the second is the truncation's size. The article states the identity because the corner's error bar is the coefficient's dimension.

### 8. What is matched, and where

The full theory's four-point functions at momentum $\Lambda=m_e$ are equated to the effective theory's, operator by operator. The matching is done in the full theory—loop present—and the derivative expansion is applied to the result, which is why the coefficients carry loop numbers.

## What the Article Does Not Claim

- It does not compute the box; the next article reduces it to one vertex.
- It does not claim the coefficients are free parameters.
- It does not claim there is any running below $m_e$ at leading order.
- It does not include the dimension-6 four-fermion operators, which are the $W$'s cut's.

## Five-Sentence Summary

1. Integrating the electron out produces the two four-photon operators at dimension 8.
2. Their coefficients are $(2\pi\alpha_u)^{2}/(90m_e^{4})$ and $7(2\pi\alpha_u)^{2}/(360m_e^{4})$, fixed at one loop by the box.
3. The matching is at $p\sim m_e$, needs no counterterm, and is scheme-independent.
4. The coefficients' dimension $-4$ and the remainder $(p/m_e)^{4}$ are the two sides of one expansion.
5. The observables — photon gas, Casimir, light-by-light, birefringence — all carry the same $(p/m_e)^{4}$ error.

## One-Sentence Version

The electron's cut leaves two dimension-8 four-photon operators with coefficients $(2\pi\alpha_u)^{2}/(90m_e^{4})$ and $7(2\pi\alpha_u)^{2}/(360m_e^{4})$, matched at one loop and wrong only at $(p/m_e)^{4}$.

## What This Simplification Omits

- The conventions preamble, the operator list's discussion, the regulator section, the five applications, the fifteen-item checks list, the notation table and the further reading.

Kept: the operators and their dimensions; the two coefficients and their arithmetic; the matching condition; the absence of subtraction; the predictions' table; the dimension-remainder identity.
