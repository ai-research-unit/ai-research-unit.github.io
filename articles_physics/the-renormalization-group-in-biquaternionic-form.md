# __The Renormalization Group in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-renormalization-group-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The **renormalization group** (RG) is the statement that the parameters of a quantum field theory are not constants but functions of the scale at which the theory is probed. Integrating out a shell of field modes between two momentum scales changes the effective action; the change is a flow in the space of couplings; and the zeros of that flow — the fixed points — organize the theory's behaviour at long and short distances. This article asks what, if anything, the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ adds to that structure.

The question is a fair one to ask of this framework, because the three read-list articles on which the RG rests have each already been written, and each has already located the algebra's contribution narrowly. *The Path Integral in Biquaternionic Form* found that the measure and the space of paths lie outside $\mathbb{B}$, while the central scalar imaginary supplies the phase and the Wick rotation supplies the Euclidean weight. *The Feynman Propagator in Biquaternionic Form* found that the algebra names the axis of the $i\epsilon$ deformation — the $i r'_t$ direction of the material sector $\mathbb{B}_{\Phi}$ — but does not choose its orientation. *The Partition Function in Biquaternionic Form* found that the reduction is a scalar extraction, $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)=2Q_{1,t}Q_{2,t}$, and that the imaginary-time circle lies along the $\mathbb{B}_{\Phi}$ time axis. The RG asks for the next thing: the dependence of all of this on a scale.

The finding is stated at the outset, and it has the same shape as the parents'.

- **What the algebra supplies.** A canonical home for the regulator. The **wave biquaternion** $\tilde{P}_{\Phi} = iE\,e_t + \vec p_\Phi$ of the propagator article has the **biquaternion norm** $\langle\tilde{P}_{\Phi}\rangle_{\natural} = \tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = -E^{2} + \vec p_\Phi^2 = N$, which is a *central* element of $\mathbb{B}$ — a complex scalar times $e_t$ — and which becomes the Euclidean momentum squared $\nu_{\mathrm{eu}}^2 \ge 0$ under the Wick rotation of the path-integral article. A cutoff is therefore naturally a condition on a central scalar, $|\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}| \le \Lambda^2$, which in the Euclidean case is the real scalar $\nu_{\mathrm{eu}}^2 \le \Lambda^2$. The positivity of that scalar is carried by the **Hermitian form** of the same material element, $4\pi^{2}\nu_{\mathrm{eu}}^2 = \langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*}$ with $\tilde{P}_{\Phi,E} = 2\pi i\nu_{\mathrm{eu},0}\,e_t+\vec p_\Phi\in\mathbb{B}_{\Phi}$ (elsewhere abbreviated $ik_{\mathrm{eu},0}e_t+\vec p$, with $k_{\mathrm{eu},0}=2\pi\nu_{\mathrm{eu},0}$), and the rotation is not needed for it: the form is definite, and the article uses it for the cutoff. Because the value is a *real* central scalar — an element of $\mathbb{R}e_t$, the only central direction that commutes with the projections onto $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ (the imaginary central direction $ie_t$ instead exchanges the sectors, $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$, $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$) — the natural regulator is **sector-blind** and does not mix the two sectors. The RG scale, the couplings, and the beta functions are likewise central scalars, and the whole flow is a flow of central elements.
- **What it does not supply, and what is therefore transcribed.** The effective action itself. None of the read-list articles supplies a biquaternionic action, a biquaternionic measure, or a biquaternionic regulator; the path-integral article says explicitly that the measure is an analytic construction outside the finite-dimensional algebra. The shell integration, the regularisation scheme, the one-loop coefficients, and the fixed points developed below are standard field theory, written in the biquaternion notation. They are **not** derived from $\mathbb{B}$.
- **The gap, left visible.** Whether the framework's regulator *respects* the two-sector structure is a framework-specific question with no inherited answer. The honest answer is partial: the central biquaternion-norm cutoff is diagonal in the two sectors and so does not mix them, which is one sense of respect; but it cannot assign the sectors different scales, and it is a sharp cutoff, which breaks local invariance. The symmetry-safe regulator — dimensional regularisation — is not a four-dimensional biquaternion construct at all. The two requirements are met by two different regulators, and no regulator supplied by the algebra meets both. This is stated as a gap, not smoothed over.

The article is organized as follows. The next section fixes what the RG is and states the exact flow equation, taking care to distinguish the *functional* trace from the biquaternion trace. The following section describes the regulator and the shell, and what each costs. Two sections then perform the shell integration explicitly — the scalar quartic coupling, and the non-abelian connection coupling — and fix the **sign** of each beta function. A section checks the fixed points against the flow equation on independent cases. A section addresses the two-sector question directly. A section separates what the algebra supplies from what it only transcribes. The article closes with open questions.

## The Scale Dependence of the Effective Action

The **effective action** $\Gamma[\xi]$ is the generating functional of one-particle-irreducible correlation functions: with $Z[J] = \int\mathcal{D}\xi\, \exp(-S[\xi] + \int J\xi)$ and $W[J] = \log Z[J]$ (the Euclidean case throughout this article), $\Gamma$ is the Legendre transform of $W$. Its expansion in powers of the field and of derivatives defines the couplings of the theory. In this article we work with the **Wilsonian** effective action $\Gamma_{\imath}$, defined at a sliding scale $k$: $\Gamma_{\imath}$ is obtained from the microscopic action by integrating out all modes with Euclidean momenta larger than $k$. The dependence of $\Gamma_{\imath}$ on $k$ is what the RG computes.

The exact statement of that dependence is the **Wetterich equation**,

$$
\boxed{\;k\,\partial_k \Gamma_{\imath}[\xi] = \tfrac12\,\mathrm{STr}\!\left[\Big(\Gamma_{\imath}^{(2)}[\xi] + R_{\imath}\Big)^{-1}\,k\,\partial_k R_{\imath}\right]\;},
$$

where $\Gamma_{\imath}^{(2)}$ is the second functional derivative of $\Gamma_{\imath}$ with respect to $\xi$, $R_{\imath}$ is a **regulator** that suppresses modes with $|p| < k$, and $\Lambda$ is the microscopic scale at which the flow is initialized. The flow is counted by the dimensionless variable

$$
\ell = \log\frac{\Lambda}{k},
\qquad k\,\partial_k = -\partial_\ell ,
$$

which increases as the cutoff is lowered, so that a shell step is $\delta\ell = \log b > 0$; the symbol is the RG time, and it is neither the corpus's time coordinate $r'_t$ nor the Mandelstam variable $t$. Two features of this equation are the whole subject of the article.

1. **The trace is a functional trace, not the fibre trace.** The symbol $\mathrm{STr}$ is the trace over the infinite-dimensional field space: it stands for $\int \frac{d^4p}{h^{4}}\,\mathrm{tr}$ with $\mathrm{tr}$ the trace over the fibre indices and a minus sign for every fermionic component. The factor $\tfrac12$ is the standard one; it is not a biquaternion factor and it is not supplied by the algebra. The symbol is **not** the biquaternion reduction $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ of the read list: that is the trace over *one* minimal left ideal of $\mathbb{B}$, a two-complex-dimensional space, and $4\,\mathrm{Sc}$ is the complex trace over the field's four-complex-dimensional fibre. The fibre trace is finite-dimensional and is the algebra's; the mode trace is infinite-dimensional and is analytic. When the flow equation is read in the biquaternion framework the two appear side by side, and they stay distinct: neither the $\tfrac12$ nor the supertrace sign comes from $\mathbb{B}$.
2. **The regulator is an input.** The equation is exact for any admissible $R_{\imath}$, but $R_{\imath}$ is not determined by the theory. Different choices give different *trajectories* $\Gamma_{\imath}$ and the same *physics* at the fixed point, up to scheme-dependent redefinitions of the couplings. The regulator is the analytic datum the algebra does not supply.

If $\Gamma_{\imath}$ is expanded in a basis of local operators with couplings $g_i(k)$,

$$
\Gamma_{\imath}[\xi] = \int d^4r \sum_i g_i(k)\, \mathcal{O}_i[\xi],
$$

then the flow equation is equivalent to a set of ordinary differential equations,

$$
\mu\frac{d g_i}{d\mu} = \beta_i(g),
$$

for the **beta functions**, where $\mu$ is the renormalization scale. A **fixed point** $g^*$ is a simultaneous zero, $\beta_i(g^*) = 0$, at which the couplings stop running. Linearizing about it, $\beta_i \approx \sum_j M_{ij}(g_j - g^*_j)$ with $M_{ij} = \partial\beta_i/\partial g_j|_{g^*}$, the eigenvalues of $M$ classify the directions as **relevant** (negative, growing toward the infrared), **irrelevant** (positive, shrinking toward the infrared), or **marginal**. The fixed points and their stability, not the trajectories, are the scheme-independent content of the RG.

**The scale is a central scalar.** In the biquaternion framework everything in the last two displays is a real number: the scale $\mu$, the couplings $g_i$ of a scalar or connection theory, and the beta functions are ordinary scalars, that is, real multiples of $e_t$, hence elements of the centre $\mathbb{B}_{C}$ and, being real, of the informational sector $\mathbb{B}_{\Psi}$. The flow therefore acts trivially on the algebra: it rescales central coefficients and does not by itself rotate one sector into the other. The reason is one line: each $\beta_i$ is a real number, so $\beta_i e_t\in\mathbb{R}e_t$, and $\mathbb{R}e_t$ commutes with the projections $P_\pm$; a flow $\dot g_i = \beta_i$ therefore rescales a central coefficient and never generates a component along $ie_t$, the only central direction that exchanges the sectors. This is the first place the two-sector question arises, and it is treated on its own in a later section.

## The Regulator and the Shell

### The shell in the biquaternion norm: the standard route

The propagation of a biquaternion field is organized by the wave biquaternion $\tilde{P}_{\Phi} = iE\,e_t + \vec p_\Phi$ and its **biquaternion norm**

$$
\langle\tilde{P}_{\Phi}\rangle_{\natural} = \tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = (iE)^2 + \vec p_\Phi^2 = -E^{2} + \vec p_\Phi^{\,2} = N .
$$

This is the object on which the mass shell is the single condition $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = -m^{2}$, as the propagator article records. It has a property that matters here and is verified in the companion: for a general biquaternion $\tilde{Q} = 2\pi\nu_t^{\prime}e_t + 2\pi\nu_{\Phi x}\vec e_x + 2\pi\nu_{\Phi y}\vec e_y + 2\pi\nu_{\Phi z}\vec e_z$ with complex coefficients, the product $\tilde{Q}\tilde{Q}^{\natural} = 4\pi^{2}\nu_t^{\prime\,2} + k_1^2 + k_2^2 + k_3^2$ is a **complex scalar times $e_t$** — it has no vector part — and therefore lies in the centre and commutes with every element of $\mathbb{B}$. The biquaternion norm is central. The sum carries plus signs because each coefficient is squared, not because the norm is non-negative: for the physical wave biquaternion, $q_0 = iE$, so the norm is $-E^{2} + \vec p^{\,2}$ and is negative for timelike momenta. The continuation that makes it positive is the Euclidean rotation of the next subsection, and the Hermitian form is the alternative that makes it positive without one.

**The standard route: the Wick rotation, quoted.** Under the Wick rotation $E \to i \nu_{\mathrm{eu},0}$ (equivalently the identification $\mathbb{B}_{\Phi} \to \mathbb{B}_{H}$ of the companion article), the biquaternion norm becomes

$$
\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} \;\longrightarrow\; (2\pi\nu_{\mathrm{eu},0})^2 + \vec p_\Phi^2 = 4\pi^{2}\nu_{\mathrm{eu}}^2 \;\ge\; 0 .
$$

A **sharp cutoff** at scale $\Lambda$ is therefore naturally written as the algebraic condition

$$
\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} \le \Lambda^2 \qquad(\text{Euclidean}), 
$$

a condition on a central scalar. Integrating out a shell means restricting the internal momentum of a loop to

$$
\frac{\Lambda}{b} < \sqrt{\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}} < \Lambda,
\qquad \log b = \delta\ell > 0,
$$

where $b > 1$ is the shell ratio and $\delta\ell$ is the RG step. This is the biquaternion transcription of the standard momentum shell, and it is exact: the biquaternion norm is the Euclidean momentum squared, and a shell in $\nu_{\mathrm{eu}}$ is a shell in $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}$.

### The shell in the Hermitian form: the same cutoff without the rotation

The rotation is not what makes the cutoff positive. The material wave biquaternion of the Euclidean shell is the same element read with its imaginary coefficient,
$$
\tilde{P}_{\Phi,E} = 2\pi i\nu_{\mathrm{eu},0}\,e_t + \vec p_\Phi \in \mathbb{B}_{\Phi} ,
$$
and its **Hermitian form** is
$$
\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} = \lvert 2\pi i\nu_{\mathrm{eu},0}\rvert^{2} + \lvert\vec p_\Phi\rvert^{2} = (2\pi\nu_{\mathrm{eu},0})^2 + \vec p_\Phi^2 = 4\pi^{2}\nu_{\mathrm{eu}}^2 \;\ge\; 0 ,
$$
positive because the form is definite and not because a metric was rotated. The two routes agree by an identity,
$$
\langle 2\pi i\nu_{\mathrm{eu},0}\,e_t+\vec p,\; 2\pi i\nu_{\mathrm{eu},0}\,e_t+\vec p\rangle_{*} = \langle -2\pi\nu_{\mathrm{eu},0}\,e_t+\vec p\rangle_{\natural} ,
$$
the identity holding because the rotated element has real coordinates, where the norm and the form coincide: the Hermitian form at the material element equals the biquaternion norm at the rotated one, so the two are one number written two ways. A sharp cutoff at scale $\Lambda$ is therefore equivalently the condition
$$
\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} \le \Lambda^2 ,
$$
and the shell is $\Lambda/b < \sqrt{\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*}} < \Lambda$. Two gains follow at once. The value is a **real scalar by construction**, so the sector-blindness established below needs no separate appeal to the vanishing vector part of $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}$. And the loop invariant, and the positivity it needs, live in $\mathbb{B}_{\Phi}$, the sector the propagator article and the partition-function article already name as the home of the imaginary-time direction, so no change of sector is made.

The limit of the alternative is stated plainly. It supplies the **invariant** and its positivity, and the form it names is the same definite form for which the Bochner theorem of the companion article is stated; it does not supply the Euclidean **signs** in which the Wetterich equation is written. That equation is Euclidean and this article continues to use it as it stands. What changes is that the loop invariant on which the cutoff is imposed is the Hermitian form of a material element, positive without a rotation. The standard route through the Wick rotation is correct and is what the literature does; the form route is the alternative, and it is the one used for the cutoff below.

### What the sharp cutoff costs

A sharp momentum cutoff is the easiest regulator to justify for a scalar theory, because the shell integration can be performed in closed form (the next section does so). Its cost is that it is **not invariant**. A local transformation of the connection is non-local in momentum space: it mixes modes of different $|p|$, so a condition of the form "retain only modes with $|p| < \Lambda$" is not preserved by the transformation, and the regulated action is not invariant. The Ward and Slavnov–Taylor identities that protect the invariant structure of the theory are violated at the cutoff scale, and the violations must be cancelled by counterterms that themselves break the symmetry. For the abelian case the breaking can be controlled; for the non-abelian case the cutoff is not a practical regulator.

The symmetry-safe alternative is **dimensional regularisation** (DR): the loop integrals are evaluated in $d = 4 - \epsilon$ dimensions, continued analytically, and the ultraviolet divergences appear as poles $1/\epsilon$. DR respects local invariance because it acts on the *dimension of the loop measure* and not on the mode content of the fields: there is no momentum threshold to violate the identity. Its divergences are logarithmic for the marginal couplings treated here, and the renormalization scale $\mu$ enters through the 't Hooft unit of mass, $\mu^{\epsilon}$, so that a dimensionless coupling runs as $\mu\, dg/d\mu = \beta(g)$. DR does not preserve supersymmetry and does not regulate power divergences; neither limitation matters for the couplings computed below.

**The framework-specific point.** Both regulators are external to the algebra in an important sense. The sharp cutoff is external because it lives on the **mode measure**, which the path-integral article already records as being outside finite-dimensional $\mathbb{B}$; the algebra supplies only the invariant $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}$ on which the cutoff is imposed. Dimensional regularisation is external because it continues the dimension away from $d = 4$, whereas $\mathbb{B}$ is a four-real-dimensional algebra with a fixed quaternion basis; there is no $d = 4-\epsilon$ biquaternion algebra in the corpus. The algebra hosts the invariant; it does not host the regulator. This is the same division the parents found for the measure and the $i\epsilon$, and it recurs in every section below.

## Integrating Out a Shell: The Scalar Quartic Coupling

The cleanest case is a single real scalar with a quartic self-interaction,

$$
S[\xi] = \int d^4r\left[\tfrac12(\partial\xi)^2 + \tfrac12 m_0^2\xi^2 + \frac{\varpi_{\mathrm{cpl}}}{4!}\xi^4\right],
$$

whose coupling $\varpi_{\mathrm{cpl}}$ is marginal in $d = 4$ and whose beta function is the textbook one. The mass enters as the invariant $m_0^{2}\equiv 4\pi^{2}\nu_m^{2}$ with $\nu_m = m$ — the corpus's wave-number form, never a bare $m^{2}$ beside a wave number — and $k$ is the wave number of the loop momentum, in the same units as the cutoff $\Lambda$. The point of redoing it here is to show the shell integration explicitly, since a beta function stated without it is exactly the failure mode this subject invites.

Split the field into slow and fast modes, $\xi = \xi_< + \xi_>$, where $\xi_>$ carries only momenta in the shell $\Lambda/b < |k| < \Lambda$. Integrating out $\xi_>$ at one loop gives the correction to the four-point function from the bubble diagram: with two vertices $-(\varpi_{\mathrm{cpl}})$ from $(\varpi_{\mathrm{cpl}}/4!)\xi^4$, the one-loop 1PI four-point function in the $s$, $t$, and $u$ channels is

$$
\Gamma^{(4)}_{\text{1-loop}}(p) = \frac{1}{2}\cdot 3\,(-\varpi_{\mathrm{cpl}})^2\, I_>(p),
\qquad
I_>(p) = \int_{\text{shell}}\!\frac{d^4k}{(2\pi)^4}\,\frac{1}{\big(k^2+m_0^2\big)\big((k+p)^2+m_0^2\big)},
$$

where the factor $3$ counts the channels and $1/2$ is the symmetry factor of the bubble. At zero external momentum the shell integral is elementary. Using $\int d^4k = 2\pi^2 k^3\,dk$ and $u = k^2$,

$$
I_>(0) = \frac{1}{16\pi^2}\int_{\Lambda^2/b^2}^{\Lambda^2} \frac{u\,du}{(u+m_0^2)^2}
= \frac{1}{16\pi^2}\left[\log\frac{\Lambda^2 + m_0^2}{\Lambda^2/b^2 + m_0^2} + m_0^2\!\left(\frac{1}{\Lambda^2 + m_0^2} - \frac{1}{\Lambda^2/b^2 + m_0^2}\right)\right].
$$

In the deep ultraviolet, $m_0^2 \ll \Lambda^2$, and the mass-dependent terms are suppressed:

$$
I_>(0) = \frac{1}{8\pi^2}\log b \;+\; O\!\left(\frac{m_0^2}{\Lambda^2}\right).
$$

The coefficient $1/(8\pi^2)$ of the logarithm is the whole content of the one-loop renormalization of the quartic coupling, and it is **mass-independent**: the mass appears only in the power-suppressed terms. This is why the beta function of the marginal coupling is universal and why it is insensitive to the detailed spectrum.

The effective coupling, defined from the 1PI function by $\varpi_{\mathrm{cpl},\text{eff}} = -\Gamma^{(4)}(0)$, therefore shifts by

$$
\delta\varpi_{\mathrm{cpl}} = -\frac{3}{2}\,\varpi_{\mathrm{cpl}}^2\, I_>(0) = -\frac{3\varpi_{\mathrm{cpl}}^2}{16\pi^2}\,\log b .
$$

Writing $\delta\ell = \log b$ and reading the equation as the change of $\varpi_{\mathrm{cpl}}$ as the cutoff is lowered from $\Lambda$ to $\Lambda/b$ — that is, toward the infrared — the flow is

$$
\boxed{\;\frac{d\varpi_{\mathrm{cpl}}}{d\ell} = -\frac{3\varpi_{\mathrm{cpl}}^2}{16\pi^2},
\qquad\text{equivalently}\qquad
\beta_{\varpi_{\mathrm{cpl}}} = \mu\frac{d\varpi_{\mathrm{cpl}}}{d\mu} = +\frac{3\varpi_{\mathrm{cpl}}^2}{16\pi^2}\;}.
$$

The relative sign is fixed by $\ell = \log(\Lambda/k)$: increasing $\ell$ lowers the cutoff, so $\mu\,d/d\mu = k\,d/dk = -d/d\ell$. The sign of the beta function is therefore **positive**, and its consequences are immediate. For $\varpi_{\mathrm{cpl}} > 0$, the coupling *grows* toward the ultraviolet and *shrinks* toward the infrared; the Gaussian fixed point $\varpi_{\mathrm{cpl}}^* = 0$ is infrared-attractive, and the coupling reaches a Landau pole at a finite ultraviolet scale, at $\ell = \ell_0 - 16\pi^2/(3\varpi_{\mathrm{cpl},0})$ measured from any reference point $\ell_0$. The one-loop formula is not to be continued past that pole toward the ultraviolet, and a careless continuation through it produces an artifact; toward the infrared the coupling decreases monotonically to zero, which is the same statement as the infrared-attractiveness of the Gaussian fixed point.

The same coefficient is obtained from **dimensional regularisation**, which is a useful cross-check of the regulator: the massless bubble in $d = 4-\epsilon$ is

$$
\int\!\frac{d^dk}{(2\pi)^d}\frac{1}{(k^2)^2}
= \frac{\Gamma(2-d/2)}{(4\pi)^{d/2}\Gamma(2)}
= \frac{1}{8\pi^2}\cdot\frac{1}{\epsilon} + O(\epsilon^0),
$$

so the $1/\epsilon$ pole carries the same coefficient $1/(8\pi^2)$ as the sharp-cutoff logarithm $\log b$. The two regulators agree on the universal part, as they must.

### The beta function in $d = 4-\epsilon$

In $d = 4 - \epsilon$ the coupling acquires a classical scaling dimension $[\varpi_{\mathrm{cpl}}] = \epsilon$, and the beta function acquires a term $-\epsilon\varpi_{\mathrm{cpl}}$ from the engineering dimension:

$$
\beta_{\varpi_{\mathrm{cpl}}} = -\epsilon\varpi_{\mathrm{cpl}} + \frac{3\varpi_{\mathrm{cpl}}^2}{16\pi^2} + O(\varpi_{\mathrm{cpl}}^3).
$$

Besides the Gaussian fixed point $\varpi_{\mathrm{cpl}}^* = 0$, this beta function has the **Wilson–Fisher fixed point**

$$
\boxed{\;\varpi_{\mathrm{cpl}}^* = \frac{16\pi^2}{3}\,\epsilon\;},
$$

at which the two competing terms balance. We check this in the next section, rather than assert it.

## The Non-Abelian Connection Coupling

The second case is the running of a non-abelian connection coupling, which is the independent case with the opposite sign. It must be treated with an invariant regulator, so we use dimensional regularisation and the standard one-loop coefficient; a sharp cutoff cannot be used here for the reason given above.

The one-loop beta function of a Yang–Mills theory with symmetry group $G$ and matter in representations $r$ is

$$
\boxed{\;\beta_g = \mu\frac{dg}{d\mu} = -\frac{g^3}{16\pi^2}\,b_0,
\qquad
b_0 = \frac{11}{3}\,C_2(G) - \frac{2}{3}\sum_{\text{Weyl}} T(r)\;},
$$

where $C_2(G)$ is the quadratic Casimir of the adjoint representation and $T(r)$ the Dynkin index of the matter representation. The **sign is negative** for a non-abelian symmetry group with sufficiently little matter: the coupling *decreases* toward the ultraviolet, which is asymptotic freedom. This is the opposite sign to the scalar quartic coupling, and the contrast is the point of computing both.

The group-theory ingredient is the adjoint Casimir, and it is worth checking rather than quoting. For $SU(N)$ the structure constants satisfy

$$
\sum_{c,d} f_{acd}f_{bcd} = C_2(G)\,\delta_{ab} = N\,\delta_{ab}.
$$

This was recomputed explicitly in the companion: from the antisymmetric symbol for $SU(2)$ one gets $2\,\delta_{ab}$, and from the Gell-Mann structure constants $f_{abc} = -\frac{i}{4}\mathrm{Tr}([\digamma_{\mathrm{gmn},a},\digamma_{\mathrm{gmn},b}]\digamma_{\mathrm{gmn},c})$ for $SU(3)$ one gets $3\,\delta_{ab}$. The two cases $N = 2$ and $N = 3$ agree with $C_2(G) = N$; the $SU(3)$ value is the one that motivates the formula in QCD, and the $SU(2)$ value was computed as an independent check, so that the formula is not tested only on the case that suggested it.

For pure $SU(N)$ Yang–Mills, $b_0 = \frac{11}{3}N > 0$, so

$$
\beta_g = -\frac{11N}{3}\frac{g^3}{16\pi^2} < 0 ,
$$

and the Gaussian fixed point $g^* = 0$ is **ultraviolet-attractive**: the theory is asymptotically free and the coupling is weak at short distances. For $SU(3)$ with $N_f$ Dirac quark flavours, each flavour contributes two Weyl fermions of index $T = \frac12$, so $b_0 = 11 - \frac{2}{3}N_f$, and asymptotic freedom requires

$$
N_f < \frac{33}{2} = 16.5,
\qquad\text{that is}\qquad N_f \le 16 .
$$

The beta function changes sign between $N_f = 16$ and $N_f = 17$: at $N_f = 16$ the theory is asymptotically free, at $N_f = 17$ the coupling grows in the ultraviolet and the theory is infrared-free. The half-integer value $33/2$ is the zero of the linear formula and is not a physical flavour number. This threshold is verified in the companion directly from the formula for $b_0$, on the values $N_f = 16$ and $N_f = 17$, not on the threshold itself.

The abelian case is the third sign, and it falls on the scalar side. For quantum electrodynamics with one Dirac fermion, $b_0 = -\frac{4}{3}$ in the same normalization, so $\beta_e = +e^3/(12\pi^2) > 0$: the abelian connection coupling grows in the ultraviolet, like the scalar quartic coupling and unlike the non-abelian one. The distinction is a property of the symmetry group's adjoint Casimir, not of the algebra $\mathbb{B}$: nothing in the biquaternion framework selects $SU(N)$ over $\mathrm{U}(1)$, and the beta-function signs are those of the symmetry groups one chooses to write down.

## Fixed Points and the Flow Equation

The fixed points must be checked against the flow equation, not asserted. We do it on the two independent cases just computed.

**Wilson–Fisher.** With $\beta_{\varpi_{\mathrm{cpl}}} = -\epsilon\varpi_{\mathrm{cpl}} + 3\varpi_{\mathrm{cpl}}^2/(16\pi^2)$, substituting the candidate fixed point gives

$$
\beta_{\varpi_{\mathrm{cpl}}}\!\left(\frac{16\pi^2}{3}\epsilon\right)
= -\epsilon\cdot\frac{16\pi^2}{3}\epsilon + \frac{3}{16\pi^2}\left(\frac{16\pi^2}{3}\epsilon\right)^2
= -\frac{16\pi^2}{3}\epsilon^2 + \frac{16\pi^2}{3}\epsilon^2 = 0 .
$$

The candidate is a fixed point. Its stability is fixed by the derivative, $\frac{d\beta_{\varpi_{\mathrm{cpl}}}}{d\varpi_{\mathrm{cpl}}}(\varpi_{\mathrm{cpl}}^*) = -\epsilon + 6\varpi_{\mathrm{cpl}}^*/(16\pi^2) = +\epsilon > 0$: because the eigenvalue is positive, the Wilson–Fisher fixed point is **infrared-attractive** in $d = 4-\epsilon$, while the Gaussian fixed point has eigenvalue $-\epsilon < 0$ and is ultraviolet-attractive. In exactly $d = 4$, $\epsilon = 0$, the Gaussian eigenvalue vanishes at one loop and the only fixed point of the one-loop flow is the Gaussian one, which is infrared-attractive for $\varpi_{\mathrm{cpl}} > 0$; this is the statement of triviality of $\xi^4$ in four dimensions.

**Banks–Zaks.** At two loops the beta function is

$$
\beta_g = -\frac{b_0}{16\pi^2}g^3 - \frac{b_1}{(16\pi^2)^2}g^5,
$$

with the standard coefficients. For $SU(3)$ with $N_f$ Dirac flavours, $b_0 = 11 - \frac{2}{3}N_f$ and $b_1 = 102 - \frac{38}{3}N_f$. In the window where $b_0 > 0$ and $b_1 < 0$ — which includes $N_f = 16$, for which $b_0 = \frac13$ and $b_1 = -\frac{302}{3}$ — the two terms balance at

$$
g^{*2} = -16\pi^2\frac{b_0}{b_1} = \frac{8\pi^2}{151},
\qquad
\alpha^* = \frac{g^{*2}}{4\pi} \approx 0.0416 ,
$$

a perturbatively small fixed point. Substitution confirms

$$
\beta_g(g^*) = -\frac{b_0}{16\pi^2}g^{*3} - \frac{b_1}{(16\pi^2)^2}g^{*5}
= g^{*3}\left(-\frac{b_0}{16\pi^2} - \frac{b_1}{(16\pi^2)^2}g^{*2}\right)
= g^{*3}\left(-\frac{b_0}{16\pi^2} + \frac{b_0}{16\pi^2}\right) = 0 ,
$$

where the last equality uses $g^{*2} = -16\pi^2 b_0/b_1$; the cancellation is exact in this two-loop truncation, and for $N_f = 16$ the slope $\frac{d\beta_g}{dg}(g^*) > 0$ makes the Banks–Zaks fixed point infrared-attractive, matching its standard role as the infrared end of the conformal window. The companion verified the cancellation symbolically for general $b_0, b_1$ and evaluated the $N_f = 16$ case numerically.

A zero of the beta function is a fixed point in the strong sense that $g(\mu) = g^*$ is a scale-independent solution of $\mu\,dg/d\mu = \beta(g)$, not merely a stationary point of a numerical iteration; what the loop truncation controls is the accuracy of the *location* of $g^*$, not the existence of the constant solution. Two independent beta functions, then, with opposite signs and two different non-trivial fixed-point mechanisms: the scalar quartic in $d = 4-\epsilon$ and the non-abelian connection coupling in four dimensions. Both fixed points satisfy the flow equation by direct substitution, and the Gaussian fixed points — the third case — satisfy it trivially, $\beta(0) = 0$, in every theory.

| Theory | One-loop beta function | Gaussian fixed point | Non-trivial fixed point |
|---|---|---|---|
| $\xi^4$, $d=4$ | $\beta_{\varpi_{\mathrm{cpl}}} = +\dfrac{3\varpi_{\mathrm{cpl}}^2}{16\pi^2}$ | $\varpi_{\mathrm{cpl}}^*=0$, IR-attractive | none (Landau pole in UV) |
| $\xi^4$, $d=4-\epsilon$ | $\beta_{\varpi_{\mathrm{cpl}}} = -\epsilon\varpi_{\mathrm{cpl}} + \dfrac{3\varpi_{\mathrm{cpl}}^2}{16\pi^2}$ | $\varpi_{\mathrm{cpl}}^*=0$, UV-attractive | $\varpi_{\mathrm{cpl}}^* = \dfrac{16\pi^2}{3}\epsilon$, IR-attractive |
| $\mathrm{U}(1)$ representative | $\beta_e = +\dfrac{e^3}{12\pi^2}$ | $e^*=0$, IR-attractive | none at one loop |
| non-abelian $SU(N)$ | $\beta_g = -\dfrac{11N}{3}\dfrac{g^3}{16\pi^2}$ | $g^*=0$, UV-attractive (asymptotically free) | Banks–Zaks at two loops |

The signs in the table are the physical content: a scalar quartic coupling and an abelian connection coupling grow toward the ultraviolet, a non-abelian connection coupling shrinks toward it, and the difference is a group-theoretic fact about the adjoint representation.

**A zero of the beta function is a fixed point; a merger is not.** Two zeros can approach one another as a parameter is varied, touch, and disappear. The quartic coupling in $d=4-\epsilon$ is the standard example: at two loops $\beta_{\varpi_{\mathrm{cpl}}}$ acquires a second zero for small $\epsilon$, the two zeros move together as $\epsilon$ grows, and above a critical value there are none. At the point where they merge the derivative of the beta function vanishes, the linear classification of directions gives zero for an eigenvalue instead of a sign, and the leading behaviour of the flow is cubic rather than exponential. Such a point is called a **quasi-fixed point**, and the distinction matters for this article's definition: a fixed point was defined as a simultaneous zero of $\beta_i$, which a merger is, and its stability was defined by the eigenvalues, which at a merger carries no information. The honest statement is that a zero at which the derivative vanishes is a zero of higher order, that the linear reading of the table above does not apply to it, and that its infrared behaviour must be read from the next term.

## Does the Regulator Respect the Two Sectors?

This is the framework-specific question, and it deserves a direct answer rather than an inherited one. The decomposition $\mathbb{B} = \mathbb{B}_{\Psi} \oplus \mathbb{B}_{\Phi}$ means that every biquaternionic field has a material part and an informational part. A regulator **respects** the decomposition if its mode suppression is diagonal in the two sectors, that is, if it commutes with the projections $P_\pm$ onto $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$; a regulator that mixed $\mathbb{B}_{\Psi}$ with $\mathbb{B}_{\Phi}$ would violate it.

**The natural cutoff does respect it, trivially.** The sharp cutoff is the condition $\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} \le \Lambda^2$ on the Hermitian form, equivalently $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} \le \Lambda^2$ on the biquaternion norm after the rotation, and its value is a real scalar: the biquaternion norm of a general biquaternion is central — verified in the companion, where $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}$ was shown to have vanishing vector part and to commute with $e_t, \vec e_x, \vec e_y, \vec e_z$ — and on a material element the Hermitian form is real by definition. The elements of the algebra that commute with the projections $P_\pm$ are exactly the **real** central scalars $\mathbb{R}e_t$: the imaginary central direction $ie_t$ exchanges the sectors, $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$ and $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$. The cutoff is of this real kind **by construction**, since the form of a material element is a real scalar, so the cutoff acts as the same real scalar factor on both sectors and the regulated mode measure factorizes as (sector-blind suppression) $\times$ (free sum over the fibers). In this minimal sense the framework's natural regulator respects the two-sector structure: it does not mix the sectors. Dimensional regularisation respects it in the same minimal sense, since it acts on the loop measure and not on the algebra.

**But respecting is not distinguishing.** A real central cutoff is the *same* cutoff for both sectors; it cannot assign $\mathbb{B}_{\Phi}$ a scale $\Lambda_-$ and $\mathbb{B}_{\Psi}$ a scale $\Lambda_+$ with $\Lambda_- \ne \Lambda_+$, because the only elements of the algebra that commute with $P_\pm$ are the real central scalars $\mathbb{R}e_t$, and these multiply both sectors by the same scalar; a regulator with unequal weights on the two sectors — for example $\Lambda_+^2P_+ + \Lambda_-^2P_-$, which is diagonal but not multiplication by an algebra element — would have to be an operator construction outside the algebra-as-multiplication picture used here. So the two-sector structure admits a *sector-blind* regulator but not one supplied by the algebra as a *sector-sensitive* multiplier, and the framework supplies no reason to want one. Whether the effective theory should have two independent scales is not answerable from the read-list articles, and we do not answer it here.

**The tension with local invariance.** The sharp biquaternion-norm cutoff is the regulator the algebra most naturally hosts, and it is the one that is sector-blind. It is also the one that breaks local invariance. The regulator that preserves local invariance, dimensional regularisation, is not a four-dimensional biquaternion object: it continues $d = 4 - \epsilon$, and there is no $\epsilon$-deformed biquaternion algebra in the corpus. The two desirable properties — living in the algebra's central structure and preserving local invariance — are therefore met by two different regulators, and no single regulator supplied by the framework meets both. A third possibility, a Pauli–Villars regulator, is invariant and lives in field space, but it too is external to the algebra and introduces auxiliary fields whose sector assignment is again a choice. The honest statement is that the framework's regulator is **sector-blind but not sector-distinguishing, and its algebraically natural choice conflicts with local invariance**; a genuinely biquaternionic, invariant regulator is an open problem, not a result.

There is one further framework-specific remark worth recording as a question rather than a claim. The framework makes the complex structure local: $c = 1/\sqrt{\epsilon\mu_{\mathrm m}}$ varies with the medium, and the $i r'_t$ direction varies with it. The RG scale $\mu$ is also a local structure in the sense of being a function of the probe. Whether the medium-dependent local complex structure and the RG scale are related — whether a renormalization of $c$ or of the local complex structure is even meaningful — is not addressed by any read-list article, and enters the open questions below. The suggestion is recorded as a question because that is what it is. The computations above take $c$ constant; where $c$ varies, the cutoff and the beta functions inherit a medium dependence that this article does not track.

## What the Algebra Adds and What It Does Not

**Standard field theory, transcribed.** The Wilsonian effective action and its exact flow equation; the regulator and the shell; the one-loop four-point bubble and its $1/(8\pi^2)$ logarithm; the one-loop beta functions of the quartic, abelian, and non-abelian couplings; the adjoint Casimir and the asymptotic-freedom threshold; the Wilson–Fisher and Banks–Zaks fixed points and their stability. None of this is derived from $\mathbb{B}$, and none of it would change if the algebra were replaced by any other notation for complexified four-dimensional spacetime.

**What the biquaternion notation provides.**

- **A central invariant for the cutoff.** The biquaternion norm $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}$ is central, and the sharp cutoff $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} \le \Lambda^2$ is a condition on a central scalar; equivalently it is the condition $\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} \le \Lambda^2$ on the Hermitian form, a real scalar by construction. Because the value is a real central scalar it is diagonal in the $\mathbb{B}_{\Psi}/\mathbb{B}_{\Phi}$ decomposition. This is the one place where the framework gives the regulator a canonical algebraic home.
- **The Euclidean direction, and the form that carries it.** The standard route to the Euclidean cutoff is the Wick rotation $\mathbb{B}_{\Phi} \to \mathbb{B}_{H}$ of the parents; the alternative route is the Hermitian form of the same material element, $\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} = 4\pi^{2}\nu_{\mathrm{eu}}^2 \ge 0$, which needs no rotation and keeps the element in $\mathbb{B}_{\Phi}$. The two agree by the identity of the regulator section. Either way the regulator inherits the same complex structure the parents located, and the form route makes the positivity a statement about $\mathbb{B}_{\Phi}$ alone.
- **A clean statement of where the flow acts.** The scale, the couplings, and the beta functions are central scalars; the flow rescales central coefficients and does not rotate the sectors. The two-sector question therefore has the sharp form given in the previous section.
- **Immunity from the noncommutative obstruction.** The biquaternion product is noncommutative, and noncommutative *spacetime* is the standard example of a deformation that destroys fixed points: a dimensionful noncommutativity parameter sets a scale that no rescaling removes, so the theory has no scale-invariant limit and none of the fixed points above survives. The algebra's noncommutativity is not of that kind. Its structure constants are dimensionless numbers, it is a fixed four-dimensional algebra with no deformation parameter, and the obstruction requires a dimensionful $\theta^{\mu\nu}$ that $\mathbb{B}$ does not possess. The objection — noncommutativity and fixed points are incompatible — is raised against this corpus regularly and the answer is that the two noncommutativities are different objects: one deforms the coordinates, the other deforms the multiplication of a fixed algebra whose dimension is a number and not a scale.

**What it does not provide.**

- **An action.** No read-list article supplies a biquaternionic action, so no biquaternionic beta function can be derived. Everything computed above is the standard flow of a standard action written in the algebra's notation.
- **A measure or a regulator.** The path-integral article records that the measure is analytic and outside finite-dimensional $\mathbb{B}$, and the same is true of the cutoff. The algebra supplies the invariant on which the cutoff is imposed, not the cutoff.
- **A scale or a spectrum.** The RG scale $\mu$, the number of fields, the symmetry group, the matter content, and the values of the couplings are all inputs. The algebra fixes none of them.
- **A selection among fixed points.** A fixed point is a property of a flow, and a flow is a property of an action and a regulator. The algebra does not select the flow, so it does not select the fixed point.

**A class the transcription is outside, and why the boundary is worth drawing.** The coefficient $\frac{1}{8\pi^{2}}$ derived above multiplies a genuine logarithm, $\log(\Lambda/k)$, and a beta function is nothing but the coefficient of that logarithm. There is a class of four-dimensional theories in which no such logarithm arises at all: the local holomorphic theories, whose correlators are analytic on $\mathbb{C}^{4}$ with singularities only on the complexified light cone, whose OPE coefficients are rational, and whose analytically continued couplings flow periodically with period $2\pi i$ — a circle in coupling space rather than a line, with no fixed point reached and no Landau pole. Membership of the class is decided group-theoretically, by the quartic trace identity $\mathrm{Tr}(X^{4})=\lambda_{\mathfrak{g}}^{2}\,\mathrm{tr}(X^{2})^{2}$ on the gauge algebra, and not by the regulator or the scheme (K. Costello, "Quantizing local holomorphic field theories on twistor space," arXiv:2111.08879, §2). The theory transcribed in this article is outside the class, and the $\log$ is the certificate, since it is exactly the object the class forbids. The boundary is a discriminator and not a deficiency: it says that the beta functions above are the ordinary ones of a normal local field theory, that no re-reading of the algebra can make them periodic, and that the corpus's rational-looking intermediate expressions are not evidence of membership — the periodicity descends from a local holomorphic object, and no read-list article supplies one. What the boundary does not say is that the algebra fails. The class is far narrower than the corpus's scope, and an ordinary local quantum field theory is outside it by construction.

**What is interpretation.** Reading the RG scale as a central scalar and the cutoff as a condition on the biquaternion norm is an interpretation of the algebra; the algebra is consistent with it and even suggests it, but it does not force it. The claim that the framework "explains" the renormalization group is not made and is not supported: the RG as presented here is a transcription, and the only algebraic content is the centrality of the invariant on which the cutoff is imposed. If that is all it adds, the article says so.

## Open Questions

1. **A biquaternionic action.** Does the framework admit a $\mathbb{B}$-valued action whose effective action has a beta function not obtainable from any scalar action? The path-integral article leaves the possibility of an $\mathbb{B}_{\Psi}$-valued action open; without an action, the question cannot be posed.

2. **A biquaternionic invariant regulator.** The natural central cutoff respects the two-sector decomposition but breaks local invariance, and dimensional regularisation is external to the four-dimensional algebra. Is there a regulator that lives in $\mathbb{B}$, preserves local invariance, and is diagonal in the sectors? [The regulator article](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html) records the four known repairs of a broken invariance — the modified identity, the cutoff on invariants, the deformed symmetry, and the gradient flow — and only the last is a plausible inhabitant of the algebra, because it is a diffusion on fields and the corpus already possesses dissipative evolution and a Laplacian on the module. The gradient flow regulates composite operators and is not a Wilsonian cutoff, so the question is whether the two can be identified within $\mathbb{B}$; nothing in the corpus suggests how.

3. **Sector-sensitive scales.** May the material and informational sectors renormalize at different rates, with $\Lambda_+ \ne \Lambda_-$? Any such regulator must be non-central, which would mix the sectors; whether the framework can accommodate that, and what it would mean, is unresolved.

4. **The local complex structure and the RG scale.** The framework's $c = 1/\sqrt{\epsilon\mu_{\mathrm m}}$ makes the complex structure local. Is there a meaningful renormalization of $c$ or of the local complex structure, and is it related to the RG scale? No read-list article addresses this.

5. **The mass and the cosmological-constant problems.** The shell integration produces quadratic divergences in the mass and, in a gravitational setting, in the vacuum energy. The biquaternion interpretation does not address them here; whether the central biquaternion norm gives any purchase on them is unknown.

6. **The functional trace and the fiber trace.** The flow equation's trace is over field space and the algebra's trace is over the two-dimensional fiber. Is there an intrinsic construction that pairs them — for instance a biquaternion-valued effective action whose fiber trace reduces to the functional trace — or are they irreducibly different? The parents leave the corresponding question for their own traces.

7. **Empirical content.** As everywhere in the framework, the unresolved question is whether any of this yields a prediction distinguishing it from standard field theory. The beta functions and fixed points above are the standard ones; nothing here changes them.

## Summary

The renormalization group describes how the effective action depends on scale. Integrating out a shell of modes, $\Lambda/b < \sqrt{\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*}} < \Lambda$, produces a flow in the couplings, $\mu\,dg_i/d\mu = \beta_i(g)$, whose zeros are the fixed points. In the biquaternion framework the **wave biquaternion** $\tilde{P}_{\Phi} = iE\,e_t + \vec p_\Phi$ has biquaternion norm $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = N$, which is central; its Hermitian form, $\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} = 4\pi^{2}\nu_{\mathrm{eu}}^2 \ge 0$ on the material element $\tilde{P}_{\Phi,E} = ik_{\mathrm{eu},0}\,e_t+\vec p_\Phi$, is the Euclidean momentum squared and is positive without a rotation. The standard route to it is the Wick rotation, the alternative the Hermitian form, and the two agree by the identity $\langle 2\pi i\nu_{\mathrm{eu},0}\,e_t+\vec p,\,2\pi i\nu_{\mathrm{eu},0}\,e_t+\vec p\rangle_{*} = \langle -2\pi\nu_{\mathrm{eu},0}\,e_t+\vec p\rangle_{\natural}$. The natural regulator is therefore the condition $\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} \le \Lambda^2$ on the form, equivalently the central condition $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} \le \Lambda^2$ on the norm; and because the value is a real central scalar the regulator is diagonal in the two-sector decomposition $\mathbb{B} = \mathbb{B}_{\Psi} \oplus \mathbb{B}_{\Phi}$: it is **sector-blind**, respects the decomposition in the minimal sense of not mixing the sectors, but cannot assign them different scales.

The beta functions are standard, and their signs are checked on independent cases. For the scalar quartic coupling, the explicit shell integration gives

$$
I_>(0) = \frac{1}{8\pi^2}\log b + O\!\left(\frac{m_0^2}{\Lambda^2}\right),
\qquad
\delta\varpi_{\mathrm{cpl}} = -\frac{3\varpi_{\mathrm{cpl}}^2}{16\pi^2}\log b,
\qquad
\beta_{\varpi_{\mathrm{cpl}}} = +\frac{3\varpi_{\mathrm{cpl}}^2}{16\pi^2} > 0,
$$

so the Gaussian fixed point is infrared-attractive and the ultraviolet flow ends at a Landau pole. Dimensional regularisation gives the same $1/(8\pi^2)$ coefficient from the $1/\epsilon$ pole, a cross-check of the regulator. In $d = 4-\epsilon$ the beta function acquires $-\epsilon\varpi_{\mathrm{cpl}}$, and the **Wilson–Fisher** fixed point $\varpi_{\mathrm{cpl}}^* = 16\pi^2\epsilon/3$ satisfies $\beta_{\varpi_{\mathrm{cpl}}}(\varpi_{\mathrm{cpl}}^*) = 0$ by direct substitution, with $\frac{d\beta_{\varpi_{\mathrm{cpl}}}}{d\varpi_{\mathrm{cpl}}}(\varpi_{\mathrm{cpl}}^*) = +\epsilon > 0$ making it infrared-attractive. For a non-abelian connection coupling the one-loop beta function is

$$
\beta_g = -\frac{g^3}{16\pi^2}\,b_0,
\qquad
b_0 = \frac{11}{3}C_2(G) - \frac{2}{3}\sum_{\text{Weyl}}T(r),
$$

which makes $\beta_g$ **negative** for pure $SU(N)$, where $C_2(G) = N$ was recomputed from the structure constants for $SU(2)$ and $SU(3)$. The Gaussian fixed point is then ultraviolet-attractive — asymptotic freedom — with the threshold $N_f < 33/2$ for $SU(3)$, and the two-loop **Banks–Zaks** fixed point $g^{*2} = -16\pi^2 b_0/b_1$ satisfies $\beta_g(g^*) = 0$ exactly, giving $\alpha^* \approx 0.0416$ for $N_f = 16$. The scalar quartic and the abelian connection coupling have one sign; the non-abelian coupling has the other.

Three gaps are left visible. First, the framework supplies no action, so the beta functions are transcribed rather than derived. Second, the regulator is external to the algebra: the algebra hosts the invariant, written $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}$ or equivalently $\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*}$, on which the cutoff is imposed, but not the cutoff, and dimensional regularisation leaves the four-dimensional algebra altogether. Third, the algebraically natural cutoff respects the two-sector decomposition but breaks local invariance, while the symmetry-safe regulator does not live in the algebra; a biquaternionic invariant regulator, and the question of whether the two sectors may run at different rates, are open.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$ | Centre of the algebra; home of the scale, couplings, and beta functions |
| $\mathbb{B}_{H}$ | Real-quaternion subspace; image of the standard (Wick) route |
| $\tilde{P}_{\Phi} = iE\,e_t + \vec p_\Phi$ | Wave biquaternion; material for real $E$ |
| $\tilde{P}_{\Phi,E} = 2\pi i\nu_{\mathrm{eu},0}\,e_t + \vec p_\Phi \in \mathbb{B}_{\Phi}$ | Euclidean wave biquaternion of the form route; $k_{\mathrm{eu},0}=2\pi\nu_{\mathrm{eu},0}$ |
| $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = N$ | Biquaternion norm; central; cutoff invariant |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*} = \mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*}) = \sum_{\imath} Q_{1,\imath}\,\overline{Q_{2,\imath}}$ | Hermitian form; $\mathrm{Sc}$ is half the $2\times2$ image trace; real and positive definite; carries the positivity of the cutoff |
| $4\pi^{2}\nu_{\mathrm{eu}}^2 = \langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} = \langle -2\pi\nu_{\mathrm{eu},0}\,e_t+\vec p_\Phi\rangle_{\natural}$ (Euclidean) | Euclidean momentum squared; the two routes agree |
| $\Lambda$, $b$, $\delta\ell = \log b$ | Cutoff, shell ratio, RG step toward the IR |
| $\mu$ | Renormalization scale |
| $\Gamma_{\imath}[\xi]$, $\Gamma_{\imath}^{(2)}$ | Wilsonian effective action and its second functional derivative |
| $R_{\imath}$ | Regulator function |
| $k\,\partial_k\Gamma_{\imath} = \tfrac12\,\mathrm{STr}[(\Gamma_{\imath}^{(2)}+R_{\imath})^{-1}k\,\partial_k R_{\imath}]$ | Wetterich exact flow equation; $\mathrm{STr}$ is the functional supertrace over field space, not the fibre trace $2\,\mathrm{Sc}$ |
| $\ell = \log(\Lambda/k)$, $k\partial_k = -\partial_\ell$ | RG time; increases toward the IR; not the time coordinate $r'_t$ |
| $\beta_i = \mu\,dg_i/d\mu$ | Beta function |
| $g^*$ | Fixed point, $\beta(g^*) = 0$ |
| $\varpi_{\mathrm{cpl}}$ | Scalar quartic coupling, $(\varpi_{\mathrm{cpl}}/4!)\xi^4$ |
| $m_0^2\equiv 4\pi^{2}\nu_m^{2}$, $\nu_m=m$ | Mass invariant in wave-number form; the mass term of the scalar action and of the bubble |
| $\epsilon = 4-d$ | Dimensional-regularisation parameter |
| $g$ | Non-abelian connection coupling |
| $b_0 = \tfrac{11}{3}C_2(G) - \tfrac{2}{3}\sum T(r)$ | One-loop representative coefficient |
| $b_1 = 102 - \tfrac{38}{3}N_f$ (QCD) | Two-loop representative coefficient |
| $C_2(G) = N$ for $SU(N)$ | Adjoint quadratic Casimir |
| $N_f$ | Number of Dirac quark flavours |
| $\varpi_{\mathrm{cpl}}^* = 16\pi^2\epsilon/3$ | Wilson–Fisher fixed point |
| $g^{*2} = -16\pi^2 b_0/b_1$ | Banks–Zaks fixed point |

## Further Reading

- K. G. Wilson and J. Kogut, "The renormalization group and the $\epsilon$ expansion," *Physics Reports* **12** (1974) 75–199, for the momentum-shell RG and the $\epsilon$ expansion.
- K. G. Wilson, "The renormalization group: critical phenomena and the Kondo problem," *Reviews of Modern Physics* **47** (1975) 773–840, for the conceptual foundations.
- J. Polchinski, "Renormalization and effective Lagrangians," *Nuclear Physics B* **231** (1984) 269–295, for the exact Wilsonian flow equation and the role of the regulator.
- C. Wetterich, "Exact evolution equation for the effective potential," *Physics Letters B* **301** (1993) 90–94, for the exact flow equation used in the text.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the one-loop beta functions, dimensional regularisation, and the RG.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 2 (Cambridge, 1996), for the renormalization of connection theory and the scheme dependence of the running couplings.
- J. Zinn-Justin, *Quantum Field Theory and Critical Phenomena* (Oxford, 2002), for the Wilson–Fisher fixed point and the renormalization group in $d = 4-\epsilon$.
- D. J. Gross and F. Wilczek, "Ultraviolet behavior of non-abelian gauge theories," *Physical Review Letters* **30** (1973) 1343–1346, and H. D. Politzer, "Reliable perturbative results for strong interactions?," *Physical Review Letters* **30** (1973) 1346–1349, for asymptotic freedom.
- T. Banks and A. Zaks, "On the phase structure of vector-like gauge theories with massless fermions," *Nuclear Physics B* **196** (1982) 189–204, for the two-loop fixed point.
- W. E. Caswell, "Asymptotic behavior of non-abelian gauge theories to two-loop order," *Physical Review Letters* **33** (1974) 244–246, for the two-loop coefficients.
- G. 't Hooft and M. Veltman, "Regularization and renormalization of gauge fields," *Nuclear Physics B* **44** (1972) 189–213, for dimensional regularisation.
- J. Cardy, *Scaling and Renormalization in Statistical Physics* (Cambridge, 1996), and N. Goldenfeld, *Lectures on Phase Transitions and the Renormalization Group* (Addison-Wesley, 1992), for the momentum-shell method used in the scalar computation.
- K. Costello, "Quantizing local holomorphic field theories on twistor space," arXiv:2111.08879 [hep-th] (2021), for the class of four-dimensional theories with rational correlators and a renormalization trajectory periodic with period $2\pi i$, and for the quartic trace identity on the gauge algebra that decides membership — the boundary drawn in *What the Algebra Adds and What It Does Not*.
- Companion articles: [The Path Integral in Biquaternionic Form](the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form.html); [The Feynman Propagator in Biquaternionic Form](the-feynman-propagator-in-biquaternionic-form.html); [The Partition Function in Biquaternionic Form](the-partition-function-in-biquaternionic-form.html); [The S-Matrix in Biquaternionic Form](the-s-matrix-in-biquaternionic-form.html); [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html); [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html); The Free Klein–Gordon Equation in Biquaternionic Form; [Interpretation of the Wick Rotation in the Biquaternion Universe](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html); [Four-Vectors and the Interval](four-vectors-and-the-interval.html); [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); [The KMS Condition and the Biquaternion Framework](the-kms-condition-and-the-biquaternion-framework.html); [The Four Products: Composition, Probability, Causality and the Indefinite Form](the-four-products-composition-probability-causality-and-the-indefinite-form.html), for the definite form named in the regulator section; [Wilsonian Blocking as a Quantum Channel](wilsonian-blocking-as-a-quantum-channel-fixed-points-are-isometries-and-entropy-is-not-monotone-in-scale.html), for the step read as a map on states and for the fixed-point isometry; [Scheme Dependence as a Field Redefinition](scheme-dependence-as-a-field-redefinition-which-running-couplings-survive.html), for which of the numbers above survive a change of regulator.
