# __The Stability of the Potential: The Bosonic One-Loop Effective Potential__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-stability-of-the-potential-the-bosonic-one-loop-effective-potential_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The bosonic electroweak potential is stable: at one loop the effective potential receives positive gauge-boson and scalar contributions, and the negative top-quark term that drives the Standard Model vacuum toward instability at large field values is absent. The one-loop effective potential is bounded below for positive $\lambda$; the only ultraviolet issue is the Landau pole of $\lambda$ and the gauge couplings at very high scale.

**The answer.**

$$
\boxed{\;
V_{\mathrm{eff}}(h)=V_0(h)
+\frac{1}{64\pi^2}\sum_{i\in\mathrm{bosons}} n_i\,m_i^4(h)
\left[\ln\frac{m_i^2(h)}{\mu^2}-c_i\right],\;
}$$

with $V_0(h)=-\frac{\mu^2}{2}h^2+\frac{\lambda}{4}h^4$, the sum over the four gauge fields, the radial Higgs and the three Goldstones, and no spin-half term. The negative top contribution $-3 y_t^4 h^4/(32\pi^2)[\ln(m_t^2(h)/\mu^2)-3/2]$ is absent.

## The One-Loop Potential

The field-dependent masses in the background $h$ are

$$
m_W^2(h)=\frac{\hat g^2h^2}{4},\qquad
m_Z^2(h)=\frac{(g^2+g_{\mathrm Y}^2)h^2}{4},\qquad
m_A^2(h)=0,
$$

and for the scalar doublet

$$
m_h^2(h)=3\lambda h^2-\mu^2,\qquad
m_\pi^2(h)=\lambda h^2-\mu^2\quad(\text{three Goldstones}).
$$

The Coleman–Weinberg sum runs over bosonic degrees of freedom. With $\overline{\mathrm{MS}}$ constants $c_i=3/2$ for scalars and $c_i=5/6$ for gauge bosons (the precise constants depend on the renormalisation prescription), the one-loop correction is

$$
V_1(h)=\frac{1}{64\pi^2}\left[
6\,m_W^4(h)\left(\ln\frac{m_W^2(h)}{\mu^2}-\frac56\right)
+3\,m_Z^4(h)\left(\ln\frac{m_Z^2(h)}{\mu^2}-\frac56\right)
+m_h^4(h)\left(\ln\frac{m_h^2(h)}{\mu^2}-\frac32\right)
+3\,m_\pi^4(h)\left(\ln\frac{m_\pi^2(h)}{\mu^2}-\frac32\right)
\right].
$$

The photon contributes nothing because $m_A=0$. There is no top, bottom, lepton or gluon term.

## Large-Field Behaviour and Stability

At large $h\gg v$ the masses scale as $m_i(h)\propto h$. The gauge-boson terms contribute positive $h^4\ln(h^2/\mu^2)$ for large $h$; the scalar terms contribute $h^4\ln(h^2/\mu^2)$ with positive coefficient from the radial and three Goldstone modes (the negative $\mu^2$ is subleading at large $h$). Thus

$$
V_{\mathrm{eff}}(h)\sim\frac{h^4}{4}\left[\lambda+\frac{1}{16\pi^2}\left( \frac{3}{16}\left[2g^4+(g^2+g_{\mathrm Y}^2)^2\right]+12\lambda^2 \right)\ln\frac{h^2}{\mu^2}+\cdots\right].
$$

The coefficient of the logarithm is positive. In the Standard Model the top-quark contribution has the opposite sign, $-3y_t^4/(16\pi^2)\,h^4\ln(h^2/\mu^2)$ (times colour), and can turn the effective quartic negative at high field values, producing a second minimum below the electroweak one. Here $y_t=0$ and no such term exists.

The running quartic of [The Running of the Higgs Quartic](the-running-of-the-higgs-quartic-the-gauge-and-scalar-contributions-without-a-top-loop.html) reinforces the conclusion: $\lambda$ is driven upward by the positive scalar and gauge-quartic terms and has no top-induced sign change. The potential is therefore bounded below at one loop, with the electroweak minimum at $h=v$ stable against large-field runaway.

## Qualifications

The one-loop effective potential is renormalisation-scale dependent; the scale $\mu$ should be chosen of order the field value or the physical masses to avoid large logarithms. At very large $h$ the growth of $\lambda$ (Landau pole) means the one-loop effective potential is not valid beyond the scale where $\lambda/(16\pi^2)\sim1$; a UV completion is required there. The Goldstone masses become negative inside the broken phase ($m_\pi^2<0$ at $h<v$); in the effective potential this is handled by the standard Goldstone resummation or by working in a gauge where the Goldstone contributions are treated properly. None of these issues introduces a top-quark instability.

There are no colour or gluon contributions to the effective potential and no spin-half loops. The one-loop potential has no new minima generated by fermion negative terms.

## The Coleman–Weinberg Formula and Its Normalisation

The one-loop effective potential in the background field formalism is obtained by integrating over quantum fluctuations around a constant background $h$. For each bosonic degree of freedom with field-dependent mass $m_i(h)$ and spin degeneracy $n_i$, the contribution is

$$
V_1(h)=\frac{1}{64\pi^2}\sum_i n_i\,m_i^4(h)\left[\ln\frac{m_i^2(h)}{\bar\mu^2}-c_i\right],
$$

where $\bar\mu$ is the $\overline{\mathrm{MS}}$ renormalisation scale and $c_i$ is a scheme-dependent constant ($c=3/2$ for scalars and $c=5/6$ for transverse gauge bosons in the conventions used here; the precise constants depend on the treatment of the longitudinal and Goldstone modes). The field-dependent masses in the neutral background $H=(0,(v+h)/\sqrt2)^T$ are

$$
m_W^2(h)=\frac{\hat g^2h^2}{4},\quad
m_Z^2(h)=\frac{(g^2+g_{\mathrm Y}^2)h^2}{4},\quad
m_A^2(h)=0,
$$

and the scalar background masses are $m_h^2(h)=3\lambda h^2-\mu^2$ (radial) and $m_\pi^2(h)=\lambda h^2-\mu^2$ (three Goldstones), with $\mu^2=\lambda v^2$. The photon has $m_A=0$ and contributes no $m^4\ln m^2$ term. The explicit sum is

$$
V_1(h)=\frac{1}{64\pi^2}\left[
6m_W^4\left(\ln\frac{m_W^2}{\bar\mu^2}-\frac56\right)
+3m_Z^4\left(\ln\frac{m_Z^2}{\bar\mu^2}-\frac56\right)
+m_h^4\left(\ln\frac{m_h^2}{\bar\mu^2}-\frac32\right)
+3m_\pi^4\left(\ln\frac{m_\pi^2}{\bar\mu^2}-\frac32\right)
\right],
$$

where the arguments of the logarithms are understood as $m_i^2(h)/\bar\mu^2$. The weights are the $W_{\pm}$ multiplicity $2\times3=6$, the $Z$ multiplicity $3$, the radial Higgs $1$ and the three Goldstones $3$. There is no spin-half term: the top contribution $-3y_t^4h^4/(32\pi^2)[\ln(m_t^2(h)/\bar\mu^2)-3/2]$ (including colour) of the parent Standard Model is absent, as are all other fermion loops and the gluon loops.

## Large-Field Expansion and Boundedness

At large $h\gg v$ the field-dependent masses scale as $m_i(h)\propto h$ and the $\mu^2$ terms in the scalar masses are subleading. The quartic coefficient of the logarithm is

$$
V_{\mathrm{eff}}(h)\sim\frac{h^4}{4}\left[
\lambda+\frac{1}{16\pi^2}\left(
\frac{3}{16}\left[2g^4+(g^2+g_{\mathrm Y}^2)^2\right]
+12\lambda^2
\right)\ln\frac{h^2}{\bar\mu^2}+\cdots
\right].
$$

The coefficient of $\ln(h^2/\bar\mu^2)$ is $ \frac{1}{16\pi^2}[\frac{3}{16}(2g^4+(g^2+g_{\mathrm Y}^2)^2)+12\lambda^2]$, which is positive for $\lambda>0$. This is precisely half of the one-loop beta-function combination for $\lambda$ (the factor of one-half reflects the relation between the effective potential and the running coupling); the gauge part is half of the gauge-quartic term and the scalar part is half of $24\lambda^2$. The absence of a negative fermionic term means the coefficient cannot become negative at any field value, and the effective potential is bounded below for $\lambda>0$.

In the Standard Model the top-quark contribution enters with the opposite sign and a large coefficient $-3y_t^4/(16\pi^2)h^4\ln(h^2/\bar\mu^2)$ (after including colour and the appropriate normalisation), which can turn the effective quartic negative at large $h$ and produce a second, deeper minimum or a runaway direction. In the bosonic model $y_t=0$, and there is no such term. The potential therefore has its electroweak minimum at $h=v$ and no large-field instability in the one-loop approximation. The running quartic of [The Running of the Higgs Quartic](the-running-of-the-higgs-quartic-the-gauge-and-scalar-contributions-without-a-top-loop.html) is the same statement in renormalisation-group language: $\lambda$ stays positive and grows toward a Landau pole rather than crossing zero.

## Renormalisation-Scale Dependence and Qualifications

The one-loop effective potential depends on the renormalisation scale $\bar\mu$; the scale should be chosen of order of the field value or the largest field-dependent mass to keep the logarithms small. Changing $\bar\mu$ shifts the tree-level parameters $\lambda,\mu^2$ and the constant term in such a way that the full effective potential is scale independent up to higher-loop corrections. At very large $h$ the growth of $\lambda$ toward the Landau pole means the one-loop effective potential is not valid beyond the scale where $\lambda/(16\pi^2)\sim1$; a UV completion is required there. The Goldstone masses become negative for $h<v$ ($m_\pi^2=\lambda(h^2-v^2)<0$); in the effective potential this is handled by the standard Goldstone resummation or by working in a gauge where the Goldstone contributions are treated properly. The gauge-boson longitudinal modes and the ghosts also require care in the gauge-fixing; the final gauge-invariant effective potential is independent of the gauge choice.

None of these technical issues introduces a top-quark instability or a colour contribution. There are no gluon loops and no spin-half loops; the one-loop potential contains only the gauge, Goldstone and Higgs fluctuations. The bosonic electroweak potential is therefore stable at one loop for positive $\lambda$, with the only ultraviolet limitation being the Landau pole of the quartic and gauge couplings.

## Additional Structural Notes

## Gauge Invariance and the Effective Potential

The one-loop effective potential is gauge dependent if computed in a general gauge, but the value at the minimum and the physical mass spectrum are gauge independent when the calculation is complete. In the background-field formalism the effective potential is gauge invariant to one loop if the background field is chosen appropriately and the quantum fluctuations include the gauge, Goldstone, ghost and Higgs modes. The field-dependent masses in the neutral background are $m_W=\hat g\,h/2$, $m_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,h/2$, $m_A=0$, the radial Higgs mass $m_h^2(h)=3\lambda h^2-\mu^2$ and the three Goldstone masses $m_\pi^2(h)=\lambda h^2-\mu^2$. The Goldstone masses become negative for $h<v$; the standard treatment is to resum the Goldstone loops or to use a gauge where the Goldstone contributions are properly organized at the minimum. The photon massless contribution vanishes in the Coleman–Weinberg sum, and the longitudinal gauge modes and ghosts combine with the Goldstone modes to give the gauge-invariant result. The large-field expansion has positive logarithmic coefficient $\frac{1}{16\pi^2}[\frac{3}{16}(2g^4+(g^2+g_{\mathrm Y}^2)^2)+12\lambda^2]$, which is half the corresponding beta-function combination; there is no negative top-quark term and no colour contribution. The effective potential is bounded below for $\lambda>0$, the electroweak minimum is stable at one loop, and the only ultraviolet limitation is the Landau pole where the one-loop expansion breaks down. The scale $\bar\mu$ should be chosen of order $h$ or the largest field-dependent mass to avoid large logarithms; the full effective potential is scale independent up to higher-loop corrections.

## Additional Structural Notes

## Boundedness and the Absence of a Fermionic Instability

The one-loop effective potential is bounded below for positive $\lambda$ because every bosonic contribution to the large-field logarithmic coefficient is positive and there is no negative fermionic term. The top-quark loop of the Standard Model enters with the opposite sign and a large coefficient; its absence is the reason the bosonic potential has no second minimum or runaway direction at large field values. The gauge-boson and scalar loops generate positive $h^4\ln(h^2/\bar\mu^2)$ terms, and the running quartic stays positive and grows toward a Landau pole. The only ultraviolet limitation is strong coupling at the Landau pole, where a UV completion or cutoff is required; within the range of validity the electroweak minimum is stable and the potential is bounded below. The Goldstone resummation and the gauge-fixing dependence are technical issues that do not alter this conclusion, and there are no colour or spin-half contributions anywhere in the effective potential.

## Checks on the Effective Potential

First, $V_0(h)=-\frac{\mu^2}{2}h^2+\frac{\lambda}{4}h^4$ with $\mu^2=\lambda v^2$. Second, the background masses are $m_W=\hat g\,h/2$, $m_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,h/2$, $m_A=0$, and the radial and three Goldstone scalar masses. Third, the one-loop Coleman–Weinberg sum runs over bosons only and has no top term. Fourth, the large-field effective quartic is positive, its logarithmic coefficient is $\frac{1}{16\pi^2}[\frac{3}{16}(2g^4+(g^2+g_{\mathrm Y}^2)^2)+12\lambda^2]>0$, and there is no second minimum from fermion loops. Fifth, the running $\lambda$ stays positive and grows to a Landau pole with no top-driven instability. Sixth, there is no colour or spin-half contribution, and the scale and Goldstone-resummation caveats are stated. These checks confirm that the bosonic electroweak effective potential is bounded below at one loop and that its ultraviolet behaviour is governed by the positive gauge and scalar contributions alone.

## Checks

1. $V_0(h)=-\frac{\mu^2}{2}h^2+\frac{\lambda}{4}h^4$, $\mu^2=\lambda v^2$.
2. Background masses: $m_W=\hat g\,h/2$, $m_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,h/2$, $m_A=0$; radial and three Goldstone scalar masses.
3. One-loop Coleman–Weinberg sum over bosons only; no top term.
4. Large-field effective quartic positive; logarithmic coefficient positive; no second minimum from fermion loops.
5. Running $\lambda$ stays positive and grows to Landau pole; no top-driven instability.
6. No colour or spin-half contribution; scale and Goldstone-resummation caveats stated.

## Summary

The bosonic electroweak effective potential is stable at one loop. The gauge-boson and scalar loops give positive contributions, and the negative top-quark term that can destabilise the Standard Model vacuum is absent.

At large field values the effective quartic remains positive; the running quartic stays positive and grows toward a Landau pole, where the one-loop treatment breaks down. There are no colour or spin-half contributions.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $V_{\mathrm{eff}}$ | One-loop effective potential |
| $h$ | Background scalar |
| $m_i(h)$ | Field-dependent mass |
| $\mu$ | Renormalisation scale |
| $c_i$ | Renormalisation constant |
| $y_t$ | Top Yukawa, absent |

## Further Reading

- [The Stability of the Potential of the Electroweak Model](the-stability-of-the-potential-of-the-electroweak-model-the-effective-potential-and-the-top-quark.html). The parent with the top quark.
- [The Running of the Higgs Quartic](the-running-of-the-higgs-quartic-the-gauge-and-scalar-contributions-without-a-top-loop.html). The beta function without the top loop.
- [The One-Loop Effective Potential of the Bosonic Electroweak Model](the-one-loop-effective-potential-of-the-bosonic-electroweak-model-the-coleman-weinberg-term-without-the-top.html). The Coleman–Weinberg term.
