# __The Effective Theory of the Bosonic Electroweak Model: The Derivative Cut, the Electroweak Chiral Lagrangian and the Matching at $M_W$__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-effective-theory-of-the-bosonic-electroweak-model-the-derivative-cut-the-electroweak-chiral-lagrangian-and-the-matching-at-m-w_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** Below the electroweak scale the bosonic electroweak model is replaced by an effective theory obtained by a derivative cut. The heavy $W_{\pm}$, $Z$ and $h$ are integrated out; the massless photon survives, and the three Goldstone directions organize into the electroweak chiral Lagrangian when the Higgs is taken heavy. Matching at $M_W$ fixes the coefficients of the surviving operators in terms of the four bosonic parameters, with no spin-half or colour operator entering.

**The answer.** With the scale $M_W$ and the electroweak chiral field $U=e^{i\pi_{a}\tau_a/v}$,

$$
\boxed{\;
\mathcal L_{\mathrm{chiral}}
=\frac{v^2}{4}\operatorname{Tr}\bigl[(D_{\imath} U)^\dagger D_{\imath} U\bigr]
+\sum_{d\ge6}\frac{c_d}{M_W^{d-4}}\mathcal O_d
+\mathcal L_{\mathrm{EM}},\qquad
\mathcal L_{\mathrm{EM}}=-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}+\mathcal O\!\left(\frac{(2\pi\alpha_u)^{2}}{M_W^4}F^4\right) .\;}
$$

The derivative cut keeps the two-derivative Goldstone term at leading order and the first gauge-invariant photon self-interactions at dimension eight. No Fermi four-fermion operator exists because there are no spin-half fields.

## The Derivative Cut

The low-energy expansion is organized by powers of $p/M_W$, where $p$ is a typical external momentum. The fields of mass of order $M_W$ or larger are removed by the equations of motion or by matching; the massless photon and the Goldstone modes of the broken phase remain.

In the bosonic model there are no spin-half fields and no colour fields, so the derivative expansion contains only:

- the photon kinetic term $-\frac14F^2$;
- gauge-invariant photon self-interactions beginning at dimension eight, generated at one loop by virtual $W_{\pm}$ exchange;
- the electroweak chiral Lagrangian for the Goldstone directions if the Higgs is heavy compared with the matching scale;
- if $m_h$ is near the matching scale, the Higgs field is kept and the transverse/longitudinal vector description is the linear one of [The Complete Lagrangian Density](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html).

At tree level the photon has no self-interaction: the abelian field strength is linear in $A_{\imath}$, and integrating out the massive vectors at tree level produces no $F^4$ term. The leading photon self-coupling is a one-loop $W$ effect, of order $(2\pi\alpha_u)^{2}/M_W^4$.

## The Electroweak Chiral Lagrangian

When the physical Higgs is heavy and is integrated out, the scalar doublet is represented nonlinearly by the Goldstone matrix

$$
U(x)=\exp\!\left(i\frac{\pi_{a}\tau_a}{v}\right),
$$

transforming as $U\to LUR^\dagger$ under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$. The leading chiral Lagrangian is

$$
\mathcal L_{\mathrm{chiral}}^{(2)}
=\frac{v^2}{4}\operatorname{Tr}\bigl[(D_{\imath} U)^\dagger D_{\imath} U\bigr],
\qquad
D_{\imath} U=\partial_{\imath} U+igW_{a,\imath}\tau_aU-ig_{\mathrm Y}B_{\imath} U\tau_3 .
$$

With the Higgs kept, the same object appears in the linear parametrisation as

$$
\mathcal L_H=\frac12\partial_{\imath} h\,\partial_{\imath} h
+\frac{v^2}{4}\left(1+\frac{h}{v}\right)^2\operatorname{Tr}\bigl[(D_{\imath} U)^\dagger D_{\imath} U\bigr]-V(h).
$$

The three Goldstone directions become the longitudinal polarisations of $W_{\pm}$ and $Z$; the photon remains transverse and massless. The chiral Lagrangian contains no fermion kinetic term, no Yukawa term and no colour term. Its coefficients are fixed by $g$, $g_{\mathrm Y}$ and $v$; the Higgs mass enters only if $h$ is retained.

## Matching at $M_W$

Matching the full bosonic electroweak model onto the effective theory at the scale $\mu=M_W$ fixes the Wilson coefficients:

| Operator | Leading coefficient | Origin |
|---|---|---|
| $\frac{v^2}{4}\operatorname{Tr}[(D_{\imath} U)^\dagger D_{\imath} U]$ | $1$ | scalar kinetic term |
| $(\partial h)^2/2$ | $1$ if $h$ retained | scalar kinetic term |
| $hVV$ and $h^2VV$ | $2M_V^2/v$, $M_V^2/v^2$ | scalar kinetic term |
| $F^4/M_W^4$ | $O((2\pi\alpha_u)^{2})$ at one loop | virtual $W_{\pm}$ exchange |
| $\theta$-type terms | none | no $\theta$ term in the bosonic category |

The matching is performed at $M_W$ because that is the lightest heavy-vector threshold; below it the $W_{\pm}$ are removed. The $Z$ and $h$ thresholds are nearby and enter through finite threshold corrections of order $m_h^2/M_W^2$ when $h$ is integrated out. The photon remains and its effective coupling is $e$ at the matching scale, running only through the scalar and vector loops of [The One-Loop Coefficient](the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic.html).

There is no matching to a Fermi operator: the analogous four-fermion terms of the parent electroweak EFT require external spin-half fields, which are absent. There is no colour matching and no gluon operator.

## What the Effective Theory Does Not Contain

No spin-half operator, no magnetic-dipole operator, no four-fermion operator, no CKM or PMNS parameter and no colour operator. The only light fields below $M_W$ are the photon and, if not integrated out, the physical Higgs; the Goldstones live in the chiral matrix and are absorbed by the massive vectors above the matching scale. The effective theory is therefore the electromagnetic Euler–Heisenberg theory plus, when $m_h<M_W$, the Higgs sector coupled to the photon only through a $W$ loop.

## The Derivative Cut and the Light Fields

The bosonic electroweak model has four connections and one scalar doublet. Below the electroweak scale the massive fields $W_{\pm}$, $Z$ and the Higgs $h$ can be integrated out, leaving the massless photon and, in the nonlinear description, the Goldstone modes organized into a chiral matrix. The expansion is controlled by the ratio $p/M_W$, where $p$ is a typical external momentum; operators are organized by their loop order and by their dimension in the derivative expansion.

The derivative cut removes fields whose masses are of order $M_W$ or larger from the low-energy effective action. At tree level, integrating out a heavy field means substituting its classical equation of motion into the action; at one loop, it means matching the full and effective theories at the heavy threshold and absorbing the difference into local operators. The bosonic model has no spin-half fields and no colour fields, so the effective theory below $M_W$ contains only the photon, the possible light Higgs if $m_h<M_W$, and the Goldstone modes that are absorbed into the longitudinal polarisations of the heavy vectors above the threshold. The massless photon remains because $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken.

The leading operators of the low-energy expansion are:

- the photon kinetic term $-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}$;
- the photon self-interactions beginning at dimension eight, generated at one loop by virtual $W_{\pm}$ exchange;
- the electroweak chiral Lagrangian for the Goldstone directions if the Higgs is heavy compared with the matching scale;
- if $m_h$ is near or below the matching scale, the Higgs field is retained and the linear description of the broken bosonic electroweak model is used.

At tree level the photon has no self-interaction because the abelian field strength is linear in $A_{\imath}$. Integrating out the massive vectors at tree level cannot generate an $F^4$ term because the heavy vectors couple to the photon only through the gauge-invariant kinetic and mass terms, and the tree-level exchange of a massive vector between photons produces operators of dimension six or higher that vanish on shell for on-shell photons or are absent by gauge invariance. The leading photon self-coupling is a one-loop $W_{\pm}$ effect, the Euler–Heisenberg-type operator of order $(2\pi\alpha_u)^{2}/M_W^4$, analogous to the electron loop in QED but with the $W$ replacing the electron. There is no top-quark or other spin-half loop contribution.

## The Electroweak Chiral Lagrangian

When the Higgs is heavy and integrated out, the scalar doublet is represented nonlinearly by the Goldstone matrix

$$
U(x)=\exp\left(i\frac{\pi_{a}\tau_a}{v}\right),
$$

where $\tau_a$ are the $\mathrm{SU}(2)_L$ generators and $\pi_{a}$ are the three Goldstone fields. Under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, $U$ transforms as

$$
U\to L\,U\,R^\dagger,
$$

with $L\in\mathrm{SU}(2)_L$ and $R$ the hypercharge phase rotation in the appropriate representation. The leading chiral Lagrangian is

$$
\mathcal L_{\mathrm{chiral}}^{(2)}
=\frac{v^2}{4}\operatorname{Tr}\left[(D_{\imath} U)^\dagger D_{\imath} U\right],
$$

with the chiral covariant derivative

$$
D_{\imath} U=\partial_{\imath} U+ig\tau_aW_{a,\imath} U-ig_{\mathrm Y}B_{\imath} U\tau_3
$$

in the convention where $\tau_a=\sigma_a/2$ and the right hypercharge generator acts on the right. The normalization is fixed by the matching to the linear scalar kinetic term; expanding $U=1+i\pi_{a}\tau_a/v+\cdots$ gives

$$
\frac{v^2}{4}\operatorname{Tr}\left[(D_{\imath} U)^\dagger D_{\imath} U\right]
=\frac12(\partial_{\imath}\pi_{a})^2+\frac{\hat g^2v^2}{4}W_{a,\imath} W_{a,\imath}
+\cdots,
$$

which reproduces the Goldstone kinetic term and the vector masses. The three Goldstone directions become the longitudinal polarisations of $W_{\pm}$ and $Z$; the photon remains transverse and massless. The chiral Lagrangian contains no fermion kinetic term, no Yukawa term and no colour term. Its coefficients at leading order are fixed by the three parameters $g,g_{\mathrm Y},v$; the Higgs mass enters only if the Higgs is retained.

With the Higgs kept, the linear parametrization is

$$
\mathcal L_H
=\frac12\partial_{\imath} h\,\partial_{\imath} h
+\frac{v^2}{4}\left(1+\frac{h}{v}\right)^2
\operatorname{Tr}\left[(D_{\imath} U)^\dagger D_{\imath} U\right]
-V(h),
$$

where $V(h)=\tfrac12m_h^2h^2+\tfrac{m_h^2}{2v}h^3+\tfrac{m_h^2}{8v^2}h^4$. Expanding the factor $(1+h/v)^2$ reproduces the $hVV$ and $h^2VV$ couplings of the linear broken model. The chiral formulation is therefore equivalent to the linear formulation when the Higgs is retained; it becomes the electroweak chiral Lagrangian when the Higgs is taken heavy and integrated out.

## Matching at $M_W$

Matching the full bosonic electroweak model onto the effective theory at the scale $\mu=M_W$ fixes the Wilson coefficients of the leading operators. The scalar kinetic term matches onto the chiral term with coefficient one; the Higgs kinetic and potential terms match onto the retained-Higgs effective Lagrangian if $h$ is kept. The $hVV$ and $h^2VV$ couplings are matched to $2M_W^2/v$, $2M_Z^2/v$, $M_W^2/v^2$ and $M_Z^2/(2v^2)$ in the density normalization, and the gauge self-interactions match onto the chiral covariant derivative. The photon remains massless and its effective coupling is $e$ at the matching scale; below $M_W$ it runs only through the light fields, which are the photon and possibly the Higgs, and the scalar and vector loops are encoded in the matching coefficients. The matching scale $M_W$ is chosen because the $W_{\pm}$ are the lightest heavy-vector threshold; the $Z$ and $h$ thresholds are nearby and enter through finite threshold corrections when they are integrated out.

The leading photon self-interaction $F^4$ appears at one loop through the $W$ loop. In the parent Standard Model the same operator receives contributions from the $W$ loop and from charged fermion loops (top, charm, tau, etc.); in the bosonic model only the $W$ loop contributes. The coefficient is of order $(2\pi\alpha_u)^{2}/M_W^4$ and is fixed by $g$ and $M_W$; there is no independent Wilson coefficient for the Euler–Heisenberg operator at this order beyond the gauge coupling and the vector mass. At dimension six there are operators such as $h\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}$ or $hF_{\imath\jmath}Z_{\imath\jmath}$; in the linear model these are absent at tree level and generated at one loop by the $W$ loop. In the effective theory below $M_W$ they appear as local operators with coefficients determined by the matching. In the bosonic category there is no $h\to\gamma\gamma$ tree coupling and no four-fermion operator; the one-loop $h\gamma\gamma$ amplitude is finite and fixed by the $W$ loop.

There is no matching to a Fermi four-fermion operator. In the parent Standard Model, integrating out the $W$ and $Z$ at low energies produces the Fermi interaction $G_F/\sqrt2 \sum_{\imath}\varepsilon_{\imath}\varepsilon_{\imath}(\bar\psi\mathbf{g}_{\imath} P_L\psi)(\bar\psi\mathbf{g}_{\imath} P_L\psi)$ with $G_F=\sqrt2/(4v^2)$; the operator requires external spin-half fields. In the bosonic model there are no spin-half fields, so the four-fermion operator does not exist. The analogous low-energy limit of the bosonic model is pure electromagnetism plus possible Higgs interactions; the chiral Lagrangian describes the Goldstone sector that is absorbed into the massive vectors above the threshold.

## What the Effective Theory Does Not Contain

The effective theory contains no spin-half operator, no magnetic-dipole operator, no four-fermion operator, no CKM or PMNS parameter and no colour operator. The only light fields below $M_W$ are the photon and, if not integrated out, the physical Higgs; the Goldstone modes live in the chiral matrix and are absorbed by the massive vectors above the matching scale. The effective theory is therefore the electromagnetic Euler–Heisenberg theory plus, when $m_h<M_W$, the Higgs sector coupled to the photon only through a $W$ loop. There is no gluon operator, no colour matching, no theta term and no spin-half threshold. The matching at $M_W$ is complete at one loop with the four parameters of the bosonic model; the higher-dimensional operators are predictions of those parameters and the vector masses, not independent couplings.

## Checks on the Effective Theory

First, the derivative cut keeps $-\tfrac14F^2$, the chiral Goldstone term and the dimension-eight photon self-interactions; heavier fields decouple. Second, there is no spin-half, colour, Yukawa or four-fermion operator. Third, the chiral Lagrangian is $\tfrac{v^2}{4}\operatorname{Tr}[(D_{\imath} U)^\dagger D_{\imath} U]$ with $U=e^{i\pi_{a}\tau_a/v}$; with the Higgs retained, the factor $(1+h/v)^2$ multiplies the chiral term. Fourth, matching at $M_W$ fixes the leading coefficients in terms of $g,g_{\mathrm Y},v$ and $m_h$ if retained. Fifth, the tree-level photon self-interaction vanishes; the first $F^4$ term is one-loop $W$ exchange of order $(2\pi\alpha_u)^{2}/M_W^4$. Sixth, there is no theta term and no colour matching. These checks show that the effective theory is the correct low-energy derivative expansion of the bosonic electroweak model and that its content is determined by the same four parameters as the full theory.

## Standing

The parent effective theory is [The Effective Theory of the Electroweak Model](the-effective-theory-of-the-electroweak-model-the-fermi-theory-the-derivative-cut-and-the-matching-at-m-w.html). The complete density is [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The electromagnetic effective theory is [The Electrodynamic Effective Theory: Euler–Heisenberg](the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html).

## Checks

1. Derivative cut keeps $-\frac14F^2$, the chiral Goldstone term and dimension-eight photon self-interactions.
2. No spin-half, colour, Yukawa or four-fermion operator.
3. Chiral Lagrangian $v^2/4\operatorname{Tr}[(D_{\imath} U)^\dagger D_{\imath} U]$ with $U=e^{i\pi_{a}\tau_a/v}$; with Higgs, factor $(1+h/v)^2$.
4. Matching at $M_W$ fixes leading coefficients in terms of $g,g_{\mathrm Y},v$ and $m_h$ if retained.
5. Tree-level photon self-interaction vanishes; first $F^4$ term is one-loop $W$ exchange of order $(2\pi\alpha_u)^{2}/M_W^4$.
6. No theta term and no colour matching.

## Summary

The effective theory of the bosonic electroweak model is obtained by a derivative cut at $M_W$. Heavy $W_{\pm}$, $Z$ and (if heavier) $h$ are integrated out; the photon survives, and the Goldstone directions form the electroweak chiral Lagrangian $v^2/4\operatorname{Tr}[(D_{\imath} U)^\dagger D_{\imath} U]$.

Matching at $M_W$ fixes the chiral coefficients from $g$, $g_{\mathrm Y}$ and $v$; the first photon self-interaction is a one-loop $W$ effect. There are no spin-half, colour or Fermi operators.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $U$ | Chiral Goldstone matrix, $e^{i\pi_{a}\tau_a/v}$ |
| $D_{\imath} U$ | Chiral covariant derivative |
| $M_W$ | Matching scale |
| $F_{\imath\jmath}$ | Photon field strength |
| $c_d$ | Wilson coefficients |

## Further Reading

- [The Effective Theory of the Electroweak Model](the-effective-theory-of-the-electroweak-model-the-fermi-theory-the-derivative-cut-and-the-matching-at-m-w.html). The parent effective theory.
- [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The full theory being matched.
- [The Electrodynamic Effective Theory: Euler–Heisenberg](the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html). The photon self-interaction below the heavy thresholds.
