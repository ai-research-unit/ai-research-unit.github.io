from pathlib import Path

FULL = {
"the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic": r"""
## Deriving the Gauge Beta Functions

The gauge beta functions follow from the divergent parts of the vector two-point functions and the three-point functions in a gauge-invariant regulator. The general one-loop formula for a gauge coupling of a simple group $G_A$ is

$$
16\pi^2\beta_{g_A}
=g_A^3\left[
-\frac{11}{3}C_2(G_A)
+\frac{1}{3}\sum_{\text{real scalars}}T(R_s)
+\frac{2}{3}\sum_{\text{Weyl fermions}}T(R_f)
\right],
$$

where $C_2(G_A)$ is the quadratic Casimir of the adjoint representation and $T(R)$ is the Dynkin index of a complex representation, with $T(\text{fundamental})=\tfrac12$ for $\mathrm{SU}(2)$. For a real scalar multiplet the contribution is $\tfrac13 T(R_s)$; a complex scalar doublet counts as two real scalar degrees of freedom, so the scalar contribution is $\tfrac13 \cdot \tfrac12=\tfrac16$ for the single complex doublet. In the bosonic electroweak model there are no spin-half fields, so the fermion sum is empty.

For $\mathrm{SU}(2)_L$ the adjoint Casimir is $C_2(\mathrm{SU}(2))=2$, giving

$$
-\frac{11}{3}\cdot2=-\frac{22}{3}.
$$

Adding the scalar doublet gives

$$
16\pi^2\beta_g
=g^3\left(-\frac{22}{3}+\frac16\right)
=g^3\left(-\frac{44}{6}+\frac16\right)
=-\frac{43}{6}g^3.
$$

The coefficient is negative: the non-abelian self-interaction antiscreens and makes $\mathrm{SU}(2)_L$ asymptotically free, while the single scalar doublet gives only a small screening correction. In the parent Standard Model the twelve spin-half species contribute a positive term $+4g^3$ (the doublets have $T=1/2$ and there are four quark/lepton doublets with colour multiplicity three for quarks), changing the coefficient from $-43/6$ to $-19/6$. The bosonic coefficient is much more negative because the fermion screening is absent.

For hypercharge the group is abelian, so $C_2(\mathrm U(1))=0$ and there is no gauge self-interaction. The only contribution is from the scalar doublet via the trace of $Y^2$ over the complex scalar components. With $Y_{\mathrm{hch}}=\tfrac12$ on both components of the doublet, the trace over the two components is $2\cdot(\tfrac12)^2=\tfrac12$, and the one-loop formula gives

$$
16\pi^2\beta_{g_{\mathrm Y}}
=\frac13\left(\sum_{\text{scalar}}Y^2\right)g_{\mathrm Y}^3
=\frac13\cdot\frac12 g_{\mathrm Y}^3
=\frac16 g_{\mathrm Y}^3.
$$

In the parent Standard Model the hypercharge trace over the chiral fermions is large and positive (giving $+41/6$), while here it is absent, leaving only the small scalar screening term $+1/6$. The hypercharge coupling therefore grows very slowly toward the ultraviolet; its Landau pole is exponentially far away compared with the quartic Landau pole.

## The Quartic Beta Function and Its Terms

The one-loop beta function of the Higgs quartic has three types of contributions: scalar self-coupling, gauge-scalar mixed terms and pure gauge quartics. In the normalization $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$, the standard electroweak result with the Yukawa terms removed is

$$
16\pi^2\beta_\lambda
=24\lambda^2
-\bigl(9g^2+3g_{\mathrm Y}^2\bigr)\lambda
+\frac38\left[2g^4+\bigl(g^2+g_{\mathrm Y}^2\bigr)^2\right].
$$

The scalar term $24\lambda^2$ comes from the box, triangle and bubble diagrams with four external Higgs legs and internal scalar lines; the factor reflects the four real components of the doublet and the $O(4)$ symmetry of the potential. The mixed term $-(9g^2+3g_{\mathrm Y}^2)\lambda$ comes from diagrams with two external Higgs legs, one gauge loop and one scalar loop; it is negative and tends to reduce the quartic as the scale increases. The pure gauge quartic terms come from diagrams with four external Higgs legs and internal gauge-boson loops; they are positive and grow with the fourth power of the gauge couplings.

In the parent Standard Model there are additional Yukawa terms $+12\lambda y_t^2-6y_t^4$ (and smaller terms from other fermions). The $-6y_t^4$ term is negative and large because $y_t\approx1$; it drives $\lambda$ negative at a scale of order $10^{10}$–$10^{12}$ GeV. In the bosonic model there is no top quark, no Yukawa coupling and no spin-half field, so these terms are absent. The beta function is the purely bosonic part.

The numerical evaluation at the physical point illustrates the balance. With $g\simeq0.65174$, $g_{\mathrm Y}\simeq0.35742$, $\lambda\simeq0.129085$:

$$
24\lambda^2\simeq0.3998,
$$

$$
-\bigl(9g^2+3g_{\mathrm Y}^2\bigr)\lambda
\simeq-(3.823+0.383)\cdot0.129085\simeq-0.5429,
$$

$$
\frac38\left[2g^4+\bigl(g^2+g_{\mathrm Y}^2\bigr)^2\right]
\simeq\frac38(0.3610+0.3053)\simeq0.2499.
$$

The sum is $+0.1068$, so $16\pi^2\beta_\lambda\simeq0.1068$ and $\beta_\lambda\simeq6.76\times10^{-4}$. The positive sign means the quartic increases toward the ultraviolet; the gauge terms partially cancel the scalar term but not enough to make the beta negative at this scale. The relative size of the three terms depends on the scale through the running of the couplings; at very high scales the gauge couplings and $\lambda$ run, and the quartic eventually grows toward a Landau pole in the one-loop truncation.

## Scheme, Thresholds and the Meaning of the Coefficients

The beta functions are coefficients of the renormalisation-group equation $d\lambda/d\ln\mu=\beta_\lambda/(16\pi^2)$ in a mass-independent scheme such as $\overline{\mathrm{MS}}$. The coefficients $24$, $9$, $3$, $3/8$ and the factor $2$ are universal in the sense that they do not depend on the choice of gauge or on the renormalisation of the fields; they depend only on the normalisation of the couplings and on the field content. The $W$, $Z$, photon and Higgs thresholds determine the finite matching conditions when one integrates out heavy fields, but they do not change the one-loop beta coefficients above their thresholds. In the broken phase the photon remains massless and contributes to the running of $e$; the $W$ and $Z$ are massive and contribute to the running of the broken-basis couplings with their own threshold functions. The symmetric-basis beta functions given here are the ones that apply above the electroweak scale, where all four gauge bosons and the doublet are active.

The beta functions contain no beta function for an independent Weinberg angle. The angle is defined by $\tan\theta_W=g_{\mathrm Y}/g$; its running is determined by the running of $g$ and $g_{\mathrm Y}$,

$$
\frac{d\theta_W}{dt}
=\frac{g g_{\mathrm Y}}{g^2+g_{\mathrm Y}^2}
\left(\frac{\beta_{g_{\mathrm Y}}}{g_{\mathrm Y}}-\frac{\beta_g}{g}\right),
$$

and the running of $\sin^2\theta_W$ is given in [What the Coefficient Is For](what-the-coefficient-is-for-in-the-bosonic-electroweak-model-the-running-of-g-and-g-y-and-the-stability-of-the-potential.html). There is no independent counterterm or beta function for $\theta_W$ beyond the two gauge couplings. Similarly, the vacuum value $v$ does not have a beta function in the unbroken normalization beyond the field anomalous dimension; the renormalisation of the scalar wave function is absorbed into the definition of the renormalised field and does not introduce a new parameter.

## What the Absent Terms Would Do

The fermion contributions to the gauge beta functions are positive and large in the parent. In the bosonic model their absence makes $\mathrm{SU}(2)_L$ more asymptotically free and makes hypercharge screening much weaker. If fermions were added back with the Standard Model representations, the coefficients would move to $-(19/6)$ and $+41/6$; the difference is entirely the spin-half trace. In the quartic beta, the top Yukawa term would add $+12\lambda y_t^2$ and $-6y_t^4$; the negative quartic term would dominate at high scales and drive $\lambda$ through zero, producing the metastability of the Standard Model vacuum. In the bosonic model this mechanism is absent; the potential remains stable under one-loop running, with the quartic growing rather than crossing zero.

There is no $g_s$ or colour contribution because the colour group is absent. There is no gluon loop in the gauge beta functions, no colour factor in the scalar quartic beta and no QCD correction to any electroweak vertex. There is no theta angle or vacuum-angle beta function; the theta term is a total derivative and is deleted with the vacuum-angle block. There is no mixing-angle beta function for CKM or PMNS matrices because those matrices belong to the spin-half mass and mixing sector, which is absent.

## Checks on the One-Loop Coefficients

First, the $\mathrm{SU}(2)_L$ coefficient is $-\tfrac{43}{6}=-\tfrac{22}{3}+\tfrac16$, with the pure-gauge antiscreening and the single-doublet screening; there is no fermion $+4$ term. Second, the hypercharge coefficient is $+\tfrac16$, from the scalar trace $\operatorname{Tr}Y^2=\tfrac12$; there is no fermion trace. Third, the quartic beta has the scalar $24\lambda^2$, the mixed $-(9g^2+3g_{\mathrm Y}^2)\lambda$ and the pure gauge $\tfrac38[2g^4+(g^2+g_{\mathrm Y}^2)^2]$ terms, with no Yukawa terms. Fourth, at the quoted physical couplings the numerical values are $16\pi^2\beta_g\simeq-1.984$, $16\pi^2\beta_{g_{\mathrm Y}}\simeq0.00761$ and $16\pi^2\beta_\lambda\simeq0.1068$, corresponding to $\beta_g\simeq-0.01257$, $\beta_{g_{\mathrm Y}}\simeq4.82\times10^{-5}$ and $\beta_\lambda\simeq6.76\times10^{-4}$. Fifth, there is no $g_s$, colour, Yukawa or independent $\theta_W$ beta function. Sixth, $\beta_g<0$ gives asymptotic freedom of $\mathrm{SU}(2)_L$ and $\beta_{g_{\mathrm Y}}>0$ gives weak screening. These checks verify the coefficients and their physical interpretation.
""",

"what-the-coefficient-is-for-in-the-bosonic-electroweak-model-the-running-of-g-and-g-y-and-the-stability-of-the-potential": r"""
## Integrating the Running Couplings

The one-loop beta functions are

$$
16\pi^2\frac{dg}{dt}=-\frac{43}{6}g^3,
\qquad
16\pi^2\frac{dg_{\mathrm Y}}{dt}=+\frac16g_{\mathrm Y}^3,
\qquad
t=\ln\frac{\mu}{\mu_0}.
$$

They are separable and integrate directly. For $g$,

$$
\frac{d}{dt}\frac{1}{g^2}
=-\frac{2}{g^3}\frac{dg}{dt}
=\frac{43}{48\pi^2},
$$

so

$$
\frac{1}{g^2(\mu)}=\frac{1}{g^2(\mu_0)}+\frac{43}{48\pi^2}\ln\frac{\mu}{\mu_0}.
$$

The inverse coupling grows with the logarithm, so $g(\mu)$ decreases toward the ultraviolet. This is asymptotic freedom of the $\mathrm{SU}(2)_L$ factor, driven by the negative pure-gauge coefficient $-\tfrac{22}{3}$; the scalar doublet contributes only $+\tfrac16$, so it does not overcome the antiscreening. For the hypercharge coupling,

$$
\frac{d}{dt}\frac{1}{g_{\mathrm Y}^2}
=-\frac{2}{g_{\mathrm Y}^3}\frac{dg_{\mathrm Y}}{dt}
=-\frac{1}{48\pi^2},
$$

so

$$
\frac{1}{g_{\mathrm Y}^2(\mu)}
=\frac{1}{g_{\mathrm Y}^2(\mu_0)}-\frac{1}{48\pi^2}\ln\frac{\mu}{\mu_0}.
$$

The inverse hypercharge coupling decreases very slowly; $g_{\mathrm Y}$ grows toward the ultraviolet and would reach a Landau pole at an exponentially large scale. The coefficient $+1/6$ is much smaller than the Standard Model value $+41/6$ because the fermion hypercharge trace is absent. The numerical running is therefore weak for hypercharge and stronger (negative) for the $\mathrm{SU}(2)_L$ coupling.

The running of the Weinberg angle is obtained from the ratio $x=g_{\mathrm Y}/g$:

$$
\sin^2\theta_W=\frac{g_{\mathrm Y}^2}{g^2+g_{\mathrm Y}^2}
=\frac{x^2}{1+x^2},
\qquad
\tan\theta_W=x.
$$

Differentiating with respect to $t$,

$$
\frac{d\sin^2\theta_W}{dt}
=2\sin^2\theta_W\cos^2\theta_W
\frac{d\ln x}{dt},
$$

and

$$
\frac{d\ln x}{dt}
=\frac{\beta_{g_{\mathrm Y}}}{g_{\mathrm Y}}-\frac{\beta_g}{g}
=\frac{1}{16\pi^2}
\left(\frac16 g_{\mathrm Y}^2+\frac{43}{6}g^2\right).
$$

Thus

$$
\frac{d\sin^2\theta_W}{dt}
=\frac{2\sin^2\theta_W\cos^2\theta_W}{16\pi^2}
\left(\frac{43}{6}g^2+\frac16g_{\mathrm Y}^2\right)>0.
$$

At the physical point $g\simeq0.6517$, $g_{\mathrm Y}\simeq0.3574$, $\sin^2\theta_W\simeq0.2312$, $\cos^2\theta_W\simeq0.7688$, the coefficient is

$$
\frac{d\sin^2\theta_W}{dt}
\simeq\frac{2\cdot0.2312\cdot0.7688}{157.914}
\left(\frac{43}{6}\cdot0.4248+\frac16\cdot0.1277\right)
\simeq0.0069.
$$

The angle grows toward the ultraviolet because $g$ decreases faster than $g_{\mathrm Y}$ increases. In the parent Standard Model the hypercharge coupling grows much faster because of the fermion trace, and the running of $\sin^2\theta_W$ has a different sign at low scales before the top Yukawa and QCD effects modify the picture; here the running is purely bosonic and positive.

## The Quartic, Stability and Triviality

The quartic beta function is

$$
16\pi^2\beta_\lambda
=24\lambda^2-\bigl(9g^2+3g_{\mathrm Y}^2\bigr)\lambda
+\frac38\left[2g^4+\bigl(g^2+g_{\mathrm Y}^2\bigr)^2\right].
$$

At the physical point the three terms are approximately $+0.400$, $-0.543$ and $+0.250$, summing to $+0.107$. The beta function is positive; the quartic grows toward the ultraviolet. For small $\lambda$ the scalar term is negligible and the gauge term $\tfrac38[...]$, which is positive, dominates; for large $\lambda$ the $24\lambda^2$ term dominates and is also positive. The negative mixed term can make the beta negative in an intermediate range if $\lambda$ is large compared with the gauge couplings, but the running of $\lambda$ then moves it; at the physical point the net sign is positive. In the Standard Model the top-Yukawa term $-6y_t^4$ is negative and large at low scales, driving $\lambda$ negative and producing the metastability of the vacuum. Here that term is absent, so the potential is stable under one-loop running: for $\lambda(\mu_0)>0$, the beta function does not drive $\lambda$ through zero at any scale in the one-loop approximation. There is no instability scale.

Triviality is the other side of the positive beta. If one ignores the gauge terms, the scalar beta is $16\pi^2 d\lambda/dt=24\lambda^2$, which gives

$$
\frac{1}{\lambda(\mu)}
=\frac{1}{\lambda(\mu_0)}-\frac{24}{16\pi^2}\ln\frac{\mu}{\mu_0}.
$$

The quartic blows up at the Landau scale

$$
\ln\frac{\Lambda_{\mathrm L}}{\mu_0}
\sim\frac{16\pi^2}{24\lambda(\mu_0)}.
$$

For $\lambda\simeq0.129$ this logarithm is about $51$, so $\Lambda_{\mathrm L}$ is exponentially far above the electroweak scale (of order $e^{51}M_Z$ in this crude one-loop estimate). The gauge terms slow the growth and shift the scale, but they do not remove the Landau pole in the one-loop truncation. In the full theory, triviality is the statement that a pure scalar quartic cannot be a fundamental interacting continuum theory without a cutoff; in the bosonic electroweak model it is the only ultraviolet issue, since the gauge couplings are asymptotically free or weakly screening rather than Landau-pole-like at low scales. The Landau pole is not a physical instability of the potential; it is the limit of the one-loop expansion and signals the need for new dynamics or a cutoff at that scale.

The one-loop effective potential adds finite Coleman–Weinberg terms to the tree potential. The dominant heavy-field contributions at large field values come from the $W$, $Z$, Higgs and Goldstone loops; there is no top loop. The resulting potential is stable in the sense that the effective quartic remains positive at the scales where the one-loop expansion is reliable. The detailed field-dependent potential is the subject of [The Stability of the Potential](the-stability-of-the-potential-the-bosonic-one-loop-effective-potential.html).

## What the Running Coefficients Are For

The running coefficients answer three practical questions. First, they determine the values of the gauge couplings and the Weinberg angle at a high scale from their low-scale values; this is needed for matching to a grand-unified or high-scale theory, and it shows that the $\mathrm{SU}(2)_L$ coupling decreases while the hypercharge coupling increases. Second, they determine the stability of the electroweak vacuum: the sign of $\beta_\lambda$ and the absence of the top-Yukawa term imply that the bosonic potential does not develop a second, lower minimum at high field values within the one-loop approximation. Third, they determine the triviality scale of the Higgs sector, which is the scale at which the quartic coupling becomes strong and the perturbative description breaks down.

The absence of spin-half and colour contributions changes all three answers relative to the parent. The $\mathrm{SU}(2)_L$ beta coefficient is $-43/6$ instead of $-19/6$; the hypercharge coefficient is $+1/6$ instead of $+41/6$; the quartic beta lacks the top-Yukawa terms; and there are no QCD corrections to the running of the electroweak couplings above the electroweak scale. The model is therefore a clean testing ground for the pure bosonic running: the signs of the gauge beta functions follow from asymptotic freedom and screening, the Weinberg angle grows toward the ultraviolet, and the potential is stable up to the triviality scale.

## Checks on the Running and Stability

First, $16\pi^2\beta_g=-43g^3/6$; $1/g^2$ grows with $\ln\mu$, so $g$ decreases toward the UV. Second, $16\pi^2\beta_{g_{\mathrm Y}}=g_{\mathrm Y}^3/6$; $1/g_{\mathrm Y}^2$ decreases very slowly, so $g_{\mathrm Y}$ grows slowly. Third, $d\sin^2\theta_W/dt>0$ with the coefficient $2s^2c^2(\tfrac{43}{6}g^2+\tfrac16g_{\mathrm Y}^2)/(16\pi^2)\simeq0.0069$ at the physical point. Fourth, $\beta_\lambda>0$ at the physical point with the three terms $+0.400-0.543+0.250=+0.107$; no zero crossing because there is no top-Yukawa term. Fifth, there is no instability scale, and the triviality Landau pole is exponentially far away in the one-loop approximation. Sixth, no spin-half, colour or Yukawa contribution appears in any of the coefficients. These checks confirm that the running and stability statements follow directly from the bosonic beta functions and that the results are consistent with the four-parameter field content.
""",

"the-effective-theory-of-the-bosonic-electroweak-model-the-derivative-cut-the-electroweak-chiral-lagrangian-and-the-matching-at-m-w": r"""
## The Derivative Cut and the Light Fields

The bosonic electroweak model has four connections and one scalar doublet. Below the electroweak scale the massive fields $W^\pm$, $Z$ and the Higgs $h$ can be integrated out, leaving the massless photon and, in the nonlinear description, the Goldstone modes organized into a chiral matrix. The expansion is controlled by the ratio $p/M_W$, where $p$ is a typical external momentum; operators are organized by their loop order and by their dimension in the derivative expansion.

The derivative cut removes fields whose masses are of order $M_W$ or larger from the low-energy effective action. At tree level, integrating out a heavy field means substituting its classical equation of motion into the action; at one loop, it means matching the full and effective theories at the heavy threshold and absorbing the difference into local operators. The bosonic model has no spin-half fields and no colour fields, so the effective theory below $M_W$ contains only the photon, the possible light Higgs if $m_h<M_W$, and the Goldstone modes that are absorbed into the longitudinal polarisations of the heavy vectors above the threshold. The massless photon remains because $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken.

The leading operators of the low-energy expansion are:

- the photon kinetic term $-\tfrac14F_{\mu\nu}F^{\mu\nu}$;
- the photon self-interactions beginning at dimension eight, generated at one loop by virtual $W^\pm$ exchange;
- the electroweak chiral Lagrangian for the Goldstone directions if the Higgs is heavy compared with the matching scale;
- if $m_h$ is near or below the matching scale, the Higgs field is retained and the linear description of the broken bosonic electroweak model is used.

At tree level the photon has no self-interaction because the abelian field strength is linear in $A_\mu$. Integrating out the massive vectors at tree level cannot generate an $F^4$ term because the heavy vectors couple to the photon only through the gauge-invariant kinetic and mass terms, and the tree-level exchange of a massive vector between photons produces operators of dimension six or higher that vanish on shell for on-shell photons or are absent by gauge invariance. The leading photon self-coupling is a one-loop $W^\pm$ effect, the Euler–Heisenberg-type operator of order $\alpha^2/M_W^4$, analogous to the electron loop in QED but with the $W$ replacing the electron. There is no top-quark or other spin-half loop contribution.

## The Electroweak Chiral Lagrangian

When the Higgs is heavy and integrated out, the scalar doublet is represented nonlinearly by the Goldstone matrix

$$
U(x)=\exp\left(i\frac{\pi^a\tau_a}{v}\right),
$$

where $\tau_a$ are the $\mathrm{SU}(2)_L$ generators and $\pi^a$ are the three Goldstone fields. Under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, $U$ transforms as

$$
U\to L\,U\,R^\dagger,
$$

with $L\in\mathrm{SU}(2)_L$ and $R$ the hypercharge phase rotation in the appropriate representation. The leading chiral Lagrangian is

$$
\mathcal L_{\mathrm{chiral}}^{(2)}
=\frac{v^2}{4}\operatorname{Tr}\left[(D_\mu U)^\dagger D^\mu U\right],
$$

with the chiral covariant derivative

$$
D_\mu U=\partial_\mu U+ig\tau_aW^a_\mu U-ig_{\mathrm Y}B_\mu U\tau_3
$$

in the convention where $\tau_a=\sigma_a/2$ and the right hypercharge generator acts on the right. The normalization is fixed by the matching to the linear scalar kinetic term; expanding $U=1+i\pi^a\tau_a/v+\cdots$ gives

$$
\frac{v^2}{4}\operatorname{Tr}\left[(D_\mu U)^\dagger D^\mu U\right]
=\frac12(\partial_\mu\pi^a)^2+\frac{g^2v^2}{4}W^a_\mu W^{a\mu}
+\cdots,
$$

which reproduces the Goldstone kinetic term and the vector masses. The three Goldstone directions become the longitudinal polarisations of $W^\pm$ and $Z$; the photon remains transverse and massless. The chiral Lagrangian contains no fermion kinetic term, no Yukawa term and no colour term. Its coefficients at leading order are fixed by the three parameters $g,g_{\mathrm Y},v$; the Higgs mass enters only if the Higgs is retained.

With the Higgs kept, the linear parametrization is

$$
\mathcal L_H
=\frac12\partial_\mu h\,\partial^\mu h
+\frac{v^2}{4}\left(1+\frac{h}{v}\right)^2
\operatorname{Tr}\left[(D_\mu U)^\dagger D^\mu U\right]
-V(h),
$$

where $V(h)=\tfrac12m_h^2h^2+\tfrac{m_h^2}{2v}h^3+\tfrac{m_h^2}{8v^2}h^4$. Expanding the factor $(1+h/v)^2$ reproduces the $hVV$ and $h^2VV$ couplings of the linear broken model. The chiral formulation is therefore equivalent to the linear formulation when the Higgs is retained; it becomes the electroweak chiral Lagrangian when the Higgs is taken heavy and integrated out.

## Matching at $M_W$

Matching the full bosonic electroweak model onto the effective theory at the scale $\mu=M_W$ fixes the Wilson coefficients of the leading operators. The scalar kinetic term matches onto the chiral term with coefficient one; the Higgs kinetic and potential terms match onto the retained-Higgs effective Lagrangian if $h$ is kept. The $hVV$ and $h^2VV$ couplings are matched to $2M_W^2/v$, $2M_Z^2/v$, $M_W^2/v^2$ and $M_Z^2/(2v^2)$ in the density normalization, and the gauge self-interactions match onto the chiral covariant derivative. The photon remains massless and its effective coupling is $e$ at the matching scale; below $M_W$ it runs only through the light fields, which are the photon and possibly the Higgs, and the scalar and vector loops are encoded in the matching coefficients. The matching scale $M_W$ is chosen because the $W^\pm$ are the lightest heavy-vector threshold; the $Z$ and $h$ thresholds are nearby and enter through finite threshold corrections when they are integrated out.

The leading photon self-interaction $F^4$ appears at one loop through the $W$ loop. In the parent Standard Model the same operator receives contributions from the $W$ loop and from charged fermion loops (top, charm, tau, etc.); in the bosonic model only the $W$ loop contributes. The coefficient is of order $\alpha^2/M_W^4$ and is fixed by $g$ and $M_W$; there is no independent Wilson coefficient for the Euler–Heisenberg operator at this order beyond the gauge coupling and the vector mass. At dimension six there are operators such as $hF_{\mu\nu}F^{\mu\nu}$ or $hF_{\mu\nu}Z^{\mu\nu}$; in the linear model these are absent at tree level and generated at one loop by the $W$ loop. In the effective theory below $M_W$ they appear as local operators with coefficients determined by the matching. In the bosonic category there is no $h\to\gamma\gamma$ tree coupling and no four-fermion operator; the one-loop $h\gamma\gamma$ amplitude is finite and fixed by the $W$ loop.

There is no matching to a Fermi four-fermion operator. In the parent Standard Model, integrating out the $W$ and $Z$ at low energies produces the Fermi interaction $G_F/\sqrt2 (\bar\psi\gamma^\mu P_L\psi)(\bar\psi\gamma_\mu P_L\psi)$ with $G_F=\sqrt2/(4v^2)$; the operator requires external spin-half fields. In the bosonic model there are no spin-half fields, so the four-fermion operator does not exist. The analogous low-energy limit of the bosonic model is pure electromagnetism plus possible Higgs interactions; the chiral Lagrangian describes the Goldstone sector that is absorbed into the massive vectors above the threshold.

## What the Effective Theory Does Not Contain

The effective theory contains no spin-half operator, no magnetic-dipole operator, no four-fermion operator, no CKM or PMNS parameter and no colour operator. The only light fields below $M_W$ are the photon and, if not integrated out, the physical Higgs; the Goldstone modes live in the chiral matrix and are absorbed by the massive vectors above the matching scale. The effective theory is therefore the electromagnetic Euler–Heisenberg theory plus, when $m_h<M_W$, the Higgs sector coupled to the photon only through a $W$ loop. There is no gluon operator, no colour matching, no theta term and no spin-half threshold. The matching at $M_W$ is complete at one loop with the four parameters of the bosonic model; the higher-dimensional operators are predictions of those parameters and the vector masses, not independent couplings.

## Checks on the Effective Theory

First, the derivative cut keeps $-\tfrac14F^2$, the chiral Goldstone term and the dimension-eight photon self-interactions; heavier fields decouple. Second, there is no spin-half, colour, Yukawa or four-fermion operator. Third, the chiral Lagrangian is $\tfrac{v^2}{4}\operatorname{Tr}[(D_\mu U)^\dagger D^\mu U]$ with $U=e^{i\pi^a\tau_a/v}$; with the Higgs retained, the factor $(1+h/v)^2$ multiplies the chiral term. Fourth, matching at $M_W$ fixes the leading coefficients in terms of $g,g_{\mathrm Y},v$ and $m_h$ if retained. Fifth, the tree-level photon self-interaction vanishes; the first $F^4$ term is one-loop $W$ exchange of order $\alpha^2/M_W^4$. Sixth, there is no theta term and no colour matching. These checks show that the effective theory is the correct low-energy derivative expansion of the bosonic electroweak model and that its content is determined by the same four parameters as the full theory.
""",

"the-gauge-identity-the-anomaly-and-the-axioms-of-the-bosonic-electroweak-model": r"""
## The Axioms Stated Precisely

The bosonic electroweak model is defined by the following axioms:

1. **Gauge group.** The local gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, with three $\mathrm{SU}(2)_L$ connections $W^a_\mu$ and one hypercharge connection $B_\mu$.
2. **Scalar representation.** There is one complex scalar doublet $H$ in the fundamental of $\mathrm{SU}(2)_L$ with hypercharge $Y_{\mathrm{hch}}=\tfrac12$. There are no other scalar fields.
3. **Locality and dimension.** The Lagrangian is local and contains operators of mass dimension at most four. It is Lorentz invariant and Hermitian.
4. **Parameters.** There are four independent parameters: $g$, $g_{\mathrm Y}$, $\mu^2$ and $\lambda$, or equivalently $g$, $g_{\mathrm Y}$, $v$ and $m_h$ after the tadpole condition.
5. **Absence of spin-half and colour fields.** There are no spin-half fields, no colour gauge group, no colour connections and no gluons. These are structural deletions, not fields set to zero.

The axioms are minimal in the sense that no further field or interaction is required for renormalisability and gauge invariance. The gauge group fixes the connection content; the scalar representation fixes the hypercharge and the electric charge through $Q=T_3+Y$; locality and dimension four fix the five operators of the density; the tadpole condition trades $\mu^2$ for $v$. Every other quantity in the model — the vector masses, the Higgs couplings, the gauge self-interactions and the running coefficients — is a consequence of these axioms.

## The Gauge Identity and BRST

The quantum gauge identity is the Slavnov–Taylor identity

$$
\mathcal S(\Gamma)=0,
$$

which is the quantum version of the BRST invariance of the gauge-fixed action. The BRST charge $Q_{\mathrm{BRST}}$ is nilpotent, $Q_{\mathrm{BRST}}^2=0$, and acts on the gauge connections, ghosts, antighosts and scalar fields. The physical Hilbert space is the ghost-number-zero cohomology of $Q_{\mathrm{BRST}}$. The Slavnov–Taylor identity implies the Ward identities for the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ current and the Slavnov–Taylor identities for the non-abelian $\mathrm{SU}(2)_L$ currents, and it ensures that physical amplitudes are independent of the gauge parameter $\xi$. It also constrains the divergent counterterms to gauge-invariant dimension-four operators, which is the basis of the renormalisability proof of [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html).

The identity holds at tree level and at every loop order in a gauge-invariant regulator. The only possible obstruction is the gauge anomaly, which is the failure of the regularised measure to preserve the BRST symmetry. The anomaly is a local dimension-four polynomial in the curvatures and ghosts with coefficients given by the triangle sums over chiral spin-half fields. In the bosonic model there are no chiral spin-half fields, so the coefficients are empty sums and the anomaly vanishes identically. There is no need to cancel hypercharge traces between quarks and leptons, as in the parent Standard Model; the anomaly-free condition is satisfied trivially. There is also no Witten global $\mathrm{SU}(2)$ anomaly, which requires an odd number of chiral $\mathrm{SU}(2)$ doublets; here there are zero chiral doublets. The nonperturbative sphaleron structure is not an anomaly of the gauge symmetry in this sense; it is a topological property of the gauge-field configuration space and does not imply a violation of any fermion number because no fermion-number current exists.

## Consequences of the Axioms

From the axioms follow a number of structural statements:

- **Photon masslessness.** The vacuum $H_0=(0,v/\sqrt2)^T$ is annihilated by $Q=T_3+Y$; the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ protects the photon mass. The neutral mass matrix has a zero eigenvalue identically.
- **Vector masses.** The scalar kinetic term gives $M_W=gv/2$ and $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$; the mass ratio $M_Z/M_W=1/\cos\theta_W$ and the tree-level custodial relation $\rho=1$ follow from the single-doublet structure.
- **Physical spectrum.** The broken phase has three massive vectors with three polarisations each, the photon with two and the Higgs with one, total $12$; the symmetric phase has four massless vectors (eight) plus four real scalars, total $12$.
- **Gauge self-interactions.** The two triple and four quartic vertices are fixed by $g,g_{\mathrm Y}$ (or $e,\theta_W$); there is no independent triple or quartic coupling.
- **Higgs couplings.** The $hVV$, $h^2VV$, $h^3$ and $h^4$ couplings are fixed by $M_W,M_Z,m_h,v$; there is no independent scalar cubic or quartic parameter beyond $m_h$ and $v$.
- **Stability.** The one-loop quartic beta is positive at the physical point because there is no top-Yukawa term; the potential is stable under one-loop running, with a triviality Landau pole at an exponentially high scale.
- **Absences.** There is no colour coupling, colour ghost, $\theta_{\mathrm{QCD}}$ term or colour anomaly; there is no spin-half field, Yukawa coupling, mixing matrix, fermion mass or perturbative gauge anomaly.

Conversely, the gauge identity, locality, the field content and the dimension-four restriction force the Lagrangian of [The Complete Lagrangian Density](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The five operators are the unique gauge-invariant dimension-four operators built from the four connections and the doublet. Any additional operator would either exceed dimension four, break one of the gauge symmetries, or require a field that is absent. Thus the axioms determine the model completely, with no freedom beyond the four parameters and the choice of field normalization.

## The Topological Sector and the Anomaly Distinction

The bosonic gauge theory has a nontrivial vacuum structure because $\pi_3(\mathrm{SU}(2))=Z$: the space of gauge-field configurations has winding-number sectors, and there is a static sphaleron saddle between adjacent vacua. The theta term $\theta F^a_{\mu\nu}\widetilde F^{a\mu\nu}$ is a total derivative and is not included in the density; its coefficient is deleted with the vacuum-angle block. The sphaleron is a classical saddle of the bosonic energy functional and contributes to the finite-temperature transition rate; it changes the Chern–Simons number by one.

It is important to distinguish this topological statement from the anomaly statement. In the parent Standard Model with chiral fermions, the anomaly equation relates the change of Chern–Simons number to a change of fermion number, and the sphaleron is said to violate baryon and lepton number. In the bosonic model there is no fermion-number current and no chiral spin-half field, so there is no anomaly equation of that form and no fermion-number observable to change. The sphaleron remains a bosonic saddle and a topological transition, but it does not violate any number conservation law because no such number is carried by the fields. The gauge anomaly vanishes identically, and the topological sector is purely bosonic.

## Checks on the Axioms and Identity

First, the field content is four connections and one doublet, with dimension-four locality and four parameters. Second, the Slavnov–Taylor identity holds, the counterterms are gauge invariant and physical amplitudes are $\xi$-independent. Third, the perturbative anomaly coefficients vanish identically because there are no chiral spin-half fields; no hypercharge cancellation condition is imposed. Fourth, there is no Witten global anomaly because there are no chiral doublets. Fifth, there is no colour anomaly, colour theta term or colour instanton; the sphaleron winding is bosonic and carries no fermion number. Sixth, the physical content is a massless photon, massive $W^\pm$ and $Z$, and one Higgs, with twelve states. Seventh, the consequences listed above follow from the axioms and exhaust the structure of the model. These checks show that the axioms are tight and that the gauge identity and trivial anomaly are consistent with the complete density and the four-parameter counting.
"""
}

SIMP = {
"the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic": r"""
The one-loop gauge beta functions follow from the general formula with the pure-gauge Casimir, the scalar trace and no fermion trace. For $\mathrm{SU}(2)_L$, $-\frac{11}{3}C_2(\mathrm{SU}(2))=-\frac{22}{3}$ plus the single complex doublet's $\frac13\cdot\frac12=\frac16$ gives $16\pi^2\beta_g=-\frac{43}{6}g^3$; the parent fermion term $+4$ is absent. For hypercharge the abelian group has no self-interaction; the scalar trace is $\operatorname{Tr}Y^2=\frac12$, giving $16\pi^2\beta_{g_{\mathrm Y}}=\frac16g_{\mathrm Y}^3$, instead of the parent's $+41/6$. The quartic beta is $16\pi^2\beta_\lambda=24\lambda^2-(9g^2+3g_{\mathrm Y}^2)\lambda+\frac38[2g^4+(g^2+g_{\mathrm Y}^2)^2]$; the Yukawa terms $+12\lambda y_t^2-6y_t^4$ are absent. At $g\simeq0.652$, $g_{\mathrm Y}\simeq0.357$, $\lambda\simeq0.129$ the terms are $+0.400$, $-0.543$ and $+0.250$, summing to $+0.107$, so $\beta_\lambda>0$; numerically $\beta_g\simeq-0.01257$, $\beta_{g_{\mathrm Y}}\simeq4.82\times10^{-5}$ and $\beta_\lambda\simeq6.76\times10^{-4}$. There is no $g_s$, colour, Yukawa or independent $\theta_W$ beta function; $\theta_W$ runs only through $g_{\mathrm Y}/g$.
""",
"what-the-coefficient-is-for-in-the-bosonic-electroweak-model-the-running-of-g-and-g-y-and-the-stability-of-the-potential": r"""
Integrating the beta functions gives $1/g^2(\mu)=1/g^2(\mu_0)+\frac{43}{48\pi^2}\ln(\mu/\mu_0)$ and $1/g_{\mathrm Y}^2(\mu)=1/g_{\mathrm Y}^2(\mu_0)-\frac{1}{48\pi^2}\ln(\mu/\mu_0)$: $g$ decreases toward the ultraviolet (asymptotic freedom of $\mathrm{SU}(2)_L$), while $g_{\mathrm Y}$ grows very slowly. The Weinberg angle runs as $d\sin^2\theta_W/dt=2\sin^2\theta_W\cos^2\theta_W(\frac{43}{6}g^2+\frac16g_{\mathrm Y}^2)/(16\pi^2)>0$, numerically about $0.0069$ at the physical point. The quartic beta is positive there because the top-Yukawa term $-6y_t^4$ is absent; the three contributions $+0.400$, $-0.543$ and $+0.250$ sum to $+0.107$. Thus $\lambda$ remains positive under one-loop running and there is no instability scale. The only ultraviolet issue is triviality: the positive $24\lambda^2$ term drives a Landau pole at $\ln(\Lambda_{\mathrm L}/\mu_0)\sim16\pi^2/(24\lambda)\sim51$, exponentially far above the electroweak scale. The gauge terms slow the growth but do not remove the pole. No spin-half, colour or Yukawa contribution enters the running or the stability conclusion.
""",
"the-effective-theory-of-the-bosonic-electroweak-model-the-derivative-cut-the-electroweak-chiral-lagrangian-and-the-matching-at-m-w": r"""
The derivative cut removes $W^\pm$, $Z$ and (if heavy) $h$; the massless photon survives and the Goldstone directions form the chiral field $U=\exp(i\pi^a\tau_a/v)$. The leading chiral Lagrangian is $\frac{v^2}{4}\operatorname{Tr}[(D_\mu U)^\dagger D^\mu U]$ with $D_\mu U=\partial_\mu U+ig\tau_aW^a_\mu U-ig_{\mathrm Y}B_\mu U\tau_3$; expanding it reproduces the Goldstone kinetic term and the vector masses. With the Higgs retained, the linear form has $\frac{v^2}{4}(1+h/v)^2\operatorname{Tr}[(D_\mu U)^\dagger D^\mu U]$ plus the Higgs kinetic and potential terms, reproducing the $hVV$ and $h^2VV$ couplings. Matching at $M_W$ fixes the leading Wilson coefficients from $g,g_{\mathrm Y},v$ and $m_h$ if retained; the photon coupling is $e$, and there is no Fermi four-fermion operator because there are no spin-half fields. The photon has no tree-level self-interaction; the first $F^4$ term is a one-loop $W$ loop of order $\alpha^2/M_W^4$, analogous to Euler–Heisenberg with the $W$ replacing the electron. There are no spin-half, colour, Yukawa, CKM, PMNS or theta operators, and no gluon or colour matching. The lower-energy theory is pure electromagnetism plus Higgs interactions from a $W$ loop.
""",
"the-gauge-identity-the-anomaly-and-the-axioms-of-the-bosonic-electroweak-model": r"""
The axioms are $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections; one complex scalar doublet with $Y=1/2$; local Hermitian operators of dimension at most four; four parameters $(g,g_{\mathrm Y},v,m_h)$ or $(g,g_{\mathrm Y},\mu^2,\lambda)$; no spin-half fields and no colour group. The Slavnov–Taylor identity $\mathcal S(\Gamma)=0$ holds, the BRST charge is nilpotent, the physical Hilbert space is its ghost-number-zero cohomology, counterterms are gauge invariant, and physical amplitudes are independent of the gauge parameter $\xi$. The perturbative gauge anomaly is a local dimension-four polynomial with coefficients given by triangle sums over chiral spin-half fields; with none present all coefficients vanish identically, no hypercharge cancellation condition is imposed, and the Witten global $\mathrm{SU}(2)$ anomaly is absent because there are zero chiral doublets. Consequences include a massless photon protected by the unbroken $\mathrm{U}(1)_{\mathrm{em}}$, $M_W=gv/2$, $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$, $\rho=1$, twelve physical states, gauge self-interactions fixed by the two couplings, Higgs couplings fixed by $m_h$ and $v$, and a stable one-loop potential without a top loop. The sphaleron winding remains a bosonic topological saddle but carries no fermion number because no baryon or lepton current exists. There is no colour anomaly, colour theta term or colour instanton.
"""
}

for slug, extra in FULL.items():
    p = Path("articles_physics") / f"{slug}.md"
    t = p.read_text()
    marker = "## Standing" if "## Standing" in t else ("## Checks" if "## Checks" in t else "## Summary")
    assert marker in t, slug
    t = t.replace(marker, extra.strip() + "\n\n" + marker, 1)
    p.write_text(t)

for slug, extra in SIMP.items():
    p = Path("articles_physics_simplified") / f"{slug}_simplified.md"
    t = p.read_text()
    marker = "## Five-Sentence Summary"
    assert marker in t, slug
    t = t.replace(marker, extra.strip() + "\n\n" + marker, 1)
    t = t.rstrip() + "\n\n" + "The expanded full article also records the detailed field-by-field and operator-by-operator checks."
    p.write_text(t + "\n")
print("batch6 done")
