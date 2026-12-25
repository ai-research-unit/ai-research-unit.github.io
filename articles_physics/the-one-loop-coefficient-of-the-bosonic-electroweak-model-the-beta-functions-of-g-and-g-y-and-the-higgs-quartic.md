# __The One-Loop Coefficient of the Bosonic Electroweak Model: The Beta Functions of $g$ and $g_{\mathrm Y}$ and the Higgs Quartic__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** At one loop the bosonic electroweak model has beta functions for the two gauge couplings $g$, $g_{\mathrm Y}$ and the Higgs quartic $\lambda$. With one scalar doublet and no spin-half fields or colour gauge group, the gauge coefficients are $-(43/6)$ for $g$ and $+(1/6)$ for $g_{\mathrm Y}$. There is no top-Yukawa term and no colour contribution anywhere.

**The answer.**

$$
\boxed{\;
16\pi^2\frac{dg}{dt}=-\frac{43}{6}g^3,\qquad
16\pi^2\frac{dg_{\mathrm Y}}{dt}=+\frac16g_{\mathrm Y}^3,
\qquad t=\ln\mu ;
\;}
$$

$$
\boxed{\;
16\pi^2\frac{d\lambda}{dt}
=24\lambda^2-\bigl(9g^2+3g_{\mathrm Y}^2\bigr)\lambda
+\frac{3}{8}\Bigl[2g^4+\bigl(g^2+g_{\mathrm Y}^2\bigr)^2\Bigr] .\;}
$$

The gauge terms in $\beta_\lambda$ are the only gauge-boson contributions; the Yukawa terms $+12\lambda y_t^2-6y_t^4$ of the parent Standard Model are absent.

## The Gauge Couplings

For $\mathrm{SU}(2)_L$ the one-loop coefficient is the sum of the gauge-boson and scalar pieces:

$$
-\frac{11}{3}C_2(\mathrm{SU}(2))=-\frac{22}{3},
\qquad
+\frac13 T(\text{doublet})=+\frac13\cdot\frac12=+\frac16,
$$

$$
-\frac{22}{3}+\frac16=-\frac{44}{6}+\frac16=-\frac{43}{6}.
$$

The fermion contribution $+4$ of the parent Standard Model is absent because there are no spin-half doublets. The pure Yang–Mills part gives asymptotic freedom, while the single scalar doublet screens only weakly; the net coefficient remains negative.

For hypercharge the abelian gauge boson has no self-interaction. The only contribution is the scalar doublet:

$$
16\pi^2\beta_{g_{\mathrm Y}}
=\frac13\operatorname{tr}_{\text{scalar}}Y^2\,g_{\mathrm Y}^3
=\frac13\left(\frac12\right)g_{\mathrm Y}^3
=\frac16 g_{\mathrm Y}^3 .
$$

The large $+41/6$ of the Standard Model is replaced by the small $+1/6$ because the chiral fermion hypercharge trace is absent. Hypercharge is still screened, but very weakly.

## The Higgs Quartic

The scalar loop gives $24\lambda^2$; the gauge-boson loops give the negative term $-(9g^2+3g_{\mathrm Y}^2)\lambda$ and the positive quartics

$$
\frac38\left[2g^4+(g^2+g_{\mathrm Y}^2)^2\right].
$$

This is the parent formula with the fermionic terms deleted. At a scale where $\lambda\simeq0.129$, $g\simeq0.652$, $g_{\mathrm Y}\simeq0.357$,

$$
16\pi^2\beta_g\simeq-1.984,\quad
\beta_g\simeq-0.01257,
$$

$$
16\pi^2\beta_{g_{\mathrm Y}}\simeq0.00761,\quad
\beta_{g_{\mathrm Y}}\simeq4.82\times10^{-5},
$$

$$
16\pi^2\beta_\lambda\simeq0.1068,\quad
\beta_\lambda\simeq6.76\times10^{-4}.
$$

The positive quartic beta means the quartic grows toward the ultraviolet, the bosonic truncation's triviality direction. The gauge contributions oppose it; in the full Standard Model the top Yukawa would reverse the sign at low scales.

## The Absent Terms

There is no $y_t$ or other Yukawa term in any beta function because there is no Yukawa block. There is no $g_s$ or colour contribution because there is no colour gauge group and no gluon. There is no fermion contribution to the gauge beta functions, so the coefficients $-(43/6)$ and $+1/6$ differ from the Standard Model's $-(19/6)$ and $+41/6$.

There is no beta function for a mixing angle independent of $g,g_{\mathrm Y}$: $\theta_W$ runs only through $g$ and $g_{\mathrm Y}$, as in the relation $\tan\theta_W=g_{\mathrm Y}/g$. There is no beta function for $v$ at one loop in the unbroken normalisation beyond the field anomalous dimension; the physical mass ratio is fixed by $v$.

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

In the parent Standard Model there are additional Yukawa terms $+12\lambda y_t^2-6y_t^4$ (and smaller terms from other fermions). The $-6y_t^4$ term is negative and large because $y_t\approx1$; it drives $\lambda$ negative at a scale of order $3.2676\times10^{-10}$–$3.2676\times10^{-8}$. In the bosonic model there is no top quark, no Yukawa coupling and no spin-half field, so these terms are absent. The beta function is the purely bosonic part.

The numerical evaluation at the physical point illustrates the balance. With rationalized amplitude couplings $\hat g=2\sqrt2\pi g\simeq0.65174$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}\simeq0.35742$ (corpus charges $g\simeq0.07335$, $g_{\mathrm Y}\simeq0.04022$), $\lambda\simeq0.129085$, and $8\pi^2$ absorbed in the $16\pi^2$ normalization shown:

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

First, the $\mathrm{SU}(2)_L$ coefficient is $-\tfrac{43}{6}=-\tfrac{22}{3}+\tfrac16$, with the pure-gauge antiscreening and the single-doublet screening; there is no fermion $+4$ term. Second, the hypercharge coefficient is $+\tfrac16$, from the scalar trace $\operatorname{tr}Y^2=\tfrac12$; there is no fermion trace. Third, the quartic beta has the scalar $24\lambda^2$, the mixed $-(9g^2+3g_{\mathrm Y}^2)\lambda$ and the pure gauge $\tfrac38[2g^4+(g^2+g_{\mathrm Y}^2)^2]$ terms, with no Yukawa terms. Fourth, at the quoted physical couplings the numerical values are $16\pi^2\beta_g\simeq-1.984$, $16\pi^2\beta_{g_{\mathrm Y}}\simeq0.00761$ and $16\pi^2\beta_\lambda\simeq0.1068$, corresponding to $\beta_g\simeq-0.01257$, $\beta_{g_{\mathrm Y}}\simeq4.82\times10^{-5}$ and $\beta_\lambda\simeq6.76\times10^{-4}$. Fifth, there is no $g_s$, colour, Yukawa or independent $\theta_W$ beta function. Sixth, $\beta_g<0$ gives asymptotic freedom of $\mathrm{SU}(2)_L$ and $\beta_{g_{\mathrm Y}}>0$ gives weak screening. These checks verify the coefficients and their physical interpretation.

## Standing

The parent one-loop article is [The One-Loop Coefficient of the Electroweak Model](the-one-loop-coefficient-of-the-electroweak-model-the-beta-functions-of-g-and-g-y-the-top-yukawa-and-the-higgs-quartic.html). The counterterms are [The Regulator and the Subtraction of the Bosonic Electroweak Model](the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html). The running of the angle is [What the Coefficient Is For in the Bosonic Electroweak Model](what-the-coefficient-is-for-in-the-bosonic-electroweak-model-the-running-of-g-and-g-y-and-the-stability-of-the-potential.html).

## Checks

1. $16\pi^2\beta_g=-\frac{43}{6}g^3$: pure gauge $-22/3$ plus scalar $+1/6$; no fermion $+4$.
2. $16\pi^2\beta_{g_{\mathrm Y}}=+\frac16g_{\mathrm Y}^3$: scalar trace $1/6$; no fermion trace.
3. $16\pi^2\beta_\lambda=24\lambda^2-(9g^2+3g_{\mathrm Y}^2)\lambda+\frac38[2g^4+(g^2+g_{\mathrm Y}^2)^2]$: no Yukawa.
4. Numerical values $\beta_g\simeq-0.01257$, $\beta_{g_{\mathrm Y}}\simeq4.82\times10^{-5}$, $\beta_\lambda\simeq6.76\times10^{-4}$ at the quoted scale.
5. No $g_s$, colour, Yukawa or independent $\theta_W$ beta function.
6. $\beta_g<0$ (asymptotic freedom of $\mathrm{SU}(2)_L$), $\beta_{g_{\mathrm Y}}>0$ (weak screening).

## Summary

The bosonic electroweak one-loop beta functions are $\beta_g=-\frac{43}{6}g^3/(16\pi^2)$, $\beta_{g_{\mathrm Y}}=+\frac16g_{\mathrm Y}^3/(16\pi^2)$ and the bosonic part of the Higgs quartic beta. The gauge coefficients differ from the Standard Model because the spin-half contributions are absent.

The quartic beta is positive at the quoted scale, the triviality direction, with gauge loops opposing the scalar loop. There are no Yukawa, colour or independent mixing-angle beta functions.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $t=\ln\mu$ | RG time |
| $g,g_{\mathrm Y}$ | $\mathrm{SU}(2)_L$ and hypercharge couplings |
| $\lambda$ | Higgs quartic |
| $\beta_x$ | $16\pi^2\,dx/dt$ for the displayed variable |

## Further Reading

- [The One-Loop Coefficient of the Electroweak Model](the-one-loop-coefficient-of-the-electroweak-model-the-beta-functions-of-g-and-g-y-the-top-yukawa-and-the-higgs-quartic.html). The parent including Yukawa and colour.
- [What the Coefficient Is For in the Bosonic Electroweak Model](what-the-coefficient-is-for-in-the-bosonic-electroweak-model-the-running-of-g-and-g-y-and-the-stability-of-the-potential.html). The running of the angle from these couplings.
- [The Regulator and the Subtraction of the Bosonic Electroweak Model](the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html). The counterterms.
