# __The Renormalization Group in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-renormalization-group-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The renormalization group — couplings that run with the scale, and fixed points that organize the flow — is transcribed unchanged in the biquaternion framework, and what the algebra adds is exactly one thing: a *canonical home for the regulator*, because the biquaternion norm $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=N$ (the wave biquaternion's central scalar) becomes the Euclidean momentum squared $\nu_{\mathrm{eu}}^{2}\ge0$, making a sharp cutoff a condition on a central scalar — which is sector-blind, cannot give the two sectors different scales, and breaks local invariance.

## The Load-Bearing Ideas

### 1. The flow equation, and the two things it does not supply

The Wilsonian effective action $\Gamma_{\imath}$ at a sliding scale $k$ obeys the Wetterich equation,

$$
k\,\partial_{k}\Gamma_{\imath}[\xi]=\tfrac12\,\mathrm{STr}\Bigl[\bigl(\Gamma_{\imath}^{(2)}[\xi]+R_{\imath}\bigr)^{-1}k\,\partial_{k}R_{\imath}\Bigr],
$$

with $\Gamma_{\imath}^{(2)}$ the second functional derivative, $R_{\imath}$ a regulator suppressing modes with $\lvert p\rvert<k$, and the flow counted by $\ell=\log(\Lambda/k)$ so that $k\partial_{k}=-\partial_{\ell}$ and a shell step is $\delta\ell=\log b>0$; $\ell$ is the RG time, neither the corpus's time $r'_{t}$ nor the Mandelstam variable $t$.

Two features are the whole subject. First, $\mathrm{STr}$ is a functional trace, standing for $\int\tfrac{d^{4}p}{h^{4}}\mathrm{tr}$ with $\mathrm{tr}$ over fibre indices and a minus per fermionic component: it is not the biquaternion reduction $2\,\mathrm{Sc}(\tilde Q_{1}\tilde Q_{2})$, which is the trace over *one* minimal left ideal, while $4\,\mathrm{Sc}$ is the complex trace over the field's four-complex-dimensional fibre — the fibre trace is finite-dimensional and the algebra's, the mode trace infinite-dimensional and analytic, and neither the $\tfrac12$ nor the supertrace sign comes from $\mathbb{B}$. Second, $R_{\imath}$ is an input: the equation is exact for any admissible regulator, different choices give different trajectories $\Gamma_{\imath}$ and the same physics at the fixed point up to scheme-dependent redefinitions, and the algebra supplies none of it.

Expanding $\Gamma_{\imath}=\int d^{4}r\sum_{i}g_{i}(k)\mathcal{O}_{i}[\xi]$ turns the flow into $\mu\,dg_{i}/d\mu=\beta_{i}(g)$ for the beta functions; a fixed point $g^{*}$ is a simultaneous zero, and linearizing with $M_{ij}=\partial\beta_{i}/\partial g_{j}|_{g^{*}}$ classifies directions as relevant (negative eigenvalue, growing toward the infrared), irrelevant (positive, shrinking), or marginal. The fixed points and their stability, not the trajectories, are the scheme-independent content.

### 2. The scale is a central scalar, so the flow cannot mix the sectors

In this framework the scale $\mu$, the couplings $g_{i}$, and the beta functions are all ordinary real numbers, that is, real multiples of $e_{t}$: elements of the centre $\mathbb{B}_{C}$ and, being real, of $\mathbb{B}_{\Psi}$. Each $\beta_{i}e_{t}\in\mathbb{R}e_{t}$ commutes with the sector projections $P_{\pm}$, and the only central direction that exchanges the sectors is the imaginary $ie_{t}$ (since $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$, $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$). A flow $\dot g_{i}=\beta_{i}$ therefore rescales a central coefficient and never generates a component along $ie_{t}$: the flow is a flow of central elements and does not rotate one sector into the other. This is where the two-sector question first arises.

### 3. The regulator: two routes to the same positive cutoff

The biquaternion norm of a general $\tilde Q=2\pi\nu_{t}'e_{t}+2\pi\nu_{\Phi x}\vec e_{x}+2\pi\nu_{\Phi y}\vec e_{y}+2\pi\nu_{\Phi z}\vec e_{z}$ is $\tilde Q\tilde Q^{\natural}=4\pi^{2}\nu_{t}'^{2}+k_{1}^{2}+k_{2}^{2}+k_{3}^{2}$, a complex scalar times $e_{t}$ with no vector part — hence central, commuting with every element. The plus signs come from each coefficient being squared, not from positivity: for the physical wave biquaternion $\tilde P_{\Phi}=iE\,e_{t}+\vec p$ the norm is $-E^{2}+\vec p^{\,2}$, negative for timelike momenta.

The standard route makes it positive by the Wick rotation $E\to i\nu_{\mathrm{eu},0}$, giving $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}\to(2\pi\nu_{\mathrm{eu},0})^{2}+\vec p^{\,2}=4\pi^{2}\nu_{\mathrm{eu}}^{2}\ge0$, so a sharp cutoff at $\Lambda$ is $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}\le\Lambda^{2}$. The alternative route needs no rotation: the material element $\tilde P_{\Phi,E}=2\pi i\nu_{\mathrm{eu},0}e_{t}+\vec p\in\mathbb{B}_{\Phi}$ has Hermitian form

$$
\langle\tilde P_{\Phi,E},\tilde P_{\Phi,E}\rangle_{*}=\lvert2\pi i\nu_{\mathrm{eu},0}\rvert^{2}+\lvert\vec p\rvert^{2}=(2\pi\nu_{\mathrm{eu},0})^{2}+\vec p^{\,2}=4\pi^{2}\nu_{\mathrm{eu}}^{2}\ge0,
$$

positive because the form is definite, and the two routes agree by an identity — the Hermitian form at the material element equals the biquaternion norm at the rotated one, one number written two ways. The cutoff is then $\langle\tilde P_{\Phi,E},\tilde P_{\Phi,E}\rangle_{*}\le\Lambda^{2}$ with shell $\Lambda/b<\sqrt{\langle\tilde P_{\Phi,E},\tilde P_{\Phi,E}\rangle_{*}}<\Lambda$. Two gains follow: the value is a real scalar by construction, and the loop invariant with its positivity lives in $\mathbb{B}_{\Phi}$, the sector already named as the home of the imaginary-time direction, so no change of sector is made. What the form route does *not* supply is the Euclidean signs in which the Wetterich equation is written; the equation is used as it stands, and only the loop invariant on which the cutoff is imposed is changed.

### 4. What the sharp cutoff costs, and why it is still external to the algebra

A sharp momentum cutoff is the easiest regulator for a scalar theory because the shell integral can be done in closed form, but it is not invariant: a local transformation of the connection is non-local in momentum space, mixing modes of different $\lvert p\rvert$, so a condition retaining only modes with $\lvert p\rvert<\Lambda$ is not preserved, and the Ward and Slavnov–Taylor identities are violated at the cutoff scale and must be cancelled by symmetry-breaking counterterms. For the abelian case this can be controlled; for the non-abelian case the cutoff is not practical. The symmetry-safe alternative is dimensional regularisation in $d=4-\epsilon$, which acts on the *dimension of the loop measure* rather than the mode content, so there is no momentum threshold to violate the identity, with divergences logarithmic for marginal couplings and the scale entering through the 't Hooft unit $\mu^{\epsilon}$.

Both are external to the algebra: the sharp cutoff lives on the mode measure, which the path-integral article already places outside finite-dimensional $\mathbb{B}$ (the algebra supplying only the invariant on which the cutoff is imposed), and dimensional regularisation continues the dimension away from $d=4$ whereas $\mathbb{B}$ is a four-real-dimensional algebra with a fixed quaternion basis — there is no $d=4-\epsilon$ biquaternion algebra in the corpus. The algebra hosts the invariant; it does not host the regulator.

### 5. Two explicit shell integrations, with opposite beta-function signs

For a single real scalar with $S=\int d^{4}r[\tfrac12(\partial\xi)^{2}+\tfrac12m_{0}^{2}\xi^{2}+\tfrac{\varpi_{\mathrm{cpl}}}{4!}\xi^{4}]$, where the mass enters as the invariant $m_{0}^{2}\equiv4\pi^{2}\nu_{m}^{2}$ with $\nu_{m}=m$ (never a bare $m^{2}$ beside a wave number), splitting $\xi=\xi_{<}+\xi_{>}$ with $\xi_{>}$ in the shell $\Lambda/b<\lvert k\rvert<\Lambda$ and using two vertices $-(\varpi_{\mathrm{cpl}})$ from $(\varpi_{\mathrm{cpl}}/4!)\xi^{4}$ gives the one-loop 1PI four-point function

$$
\Gamma^{(4)}_{\text{1-loop}}(p)=\tfrac12\cdot3\,(-\varpi_{\mathrm{cpl}})^{2}I_{>}(p),\qquad
I_{>}(p)=\int_{\text{shell}}\frac{d^{4}k}{(2\pi)^{4}}\frac{1}{(k^{2}+m_{0}^{2})((k+p)^{2}+m_{0}^{2})},
$$

the $3$ counting the $s$, $t$, $u$ channels and the $\tfrac12$ the bubble's symmetry factor. At zero external momentum, with $\int d^{4}k=2\pi^{2}k^{3}dk$ and $u=k^{2}$,

$$
I_{>}(0)=\frac{1}{16\pi^{2}}\Bigl[\log\frac{\Lambda^{2}+m_{0}^{2}}{\Lambda^{2}/b^{2}+m_{0}^{2}}+m_{0}^{2}\Bigl(\frac{1}{\Lambda^{2}+m_{0}^{2}}-\frac{1}{\Lambda^{2}/b^{2}+m_{0}^{2}}\Bigr)\Bigr]=\frac{1}{8\pi^{2}}\log b+O\Bigl(\frac{m_{0}^{2}}{\Lambda^{2}}\Bigr),
$$

the last form in the deep ultraviolet $m_{0}^{2}\ll\Lambda^{2}$. The coefficient $1/(8\pi^{2})$ of the logarithm is the whole content of the one-loop renormalization and is mass-independent, the mass appearing only in power-suppressed terms — which is why the beta function of a marginal coupling is universal. With $\varpi_{\mathrm{cpl},\text{eff}}=-\Gamma^{(4)}(0)$, $\delta\varpi_{\mathrm{cpl}}=-\tfrac32\varpi_{\mathrm{cpl}}^{2}I_{>}(0)=-3\varpi_{\mathrm{cpl}}^{2}\log b/(16\pi^{2})$, and since increasing $\ell$ lowers the cutoff so that $\mu\,d/d\mu=k\,d/dk=-d/d\ell$,

$$
\frac{d\varpi_{\mathrm{cpl}}}{d\ell}=-\frac{3\varpi_{\mathrm{cpl}}^{2}}{16\pi^{2}},\qquad
\beta_{\varpi_{\mathrm{cpl}}}=\mu\frac{d\varpi_{\mathrm{cpl}}}{d\mu}=+\frac{3\varpi_{\mathrm{cpl}}^{2}}{16\pi^{2}}.
$$

The sign is positive: for $\varpi_{\mathrm{cpl}}>0$ the coupling grows toward the ultraviolet and shrinks toward the infrared, the Gaussian fixed point $\varpi_{\mathrm{cpl}}^{*}=0$ is infrared-attractive, and the coupling hits a Landau pole at $\ell=\ell_{0}-16\pi^{2}/(3\varpi_{\mathrm{cpl},0})$ measured from any reference point $\ell_{0}$ — past which the one-loop formula must not be continued, a careless continuation producing an artifact. Dimensional regularisation gives the same coefficient from $\int d^{d}k/(2\pi)^{d}(k^{2})^{-2}=\Gamma(2-d/2)/((4\pi)^{d/2}\Gamma(2))=(1/8\pi^{2})(1/\epsilon)+O(\epsilon^{0})$, the $1/\epsilon$ pole carrying $1/(8\pi^{2})$ as the sharp-cutoff logarithm does.

In $d=4-\epsilon$ the coupling gets engineering dimension $[\varpi_{\mathrm{cpl}}]=\epsilon$, so

$$
\beta_{\varpi_{\mathrm{cpl}}}=-\epsilon\varpi_{\mathrm{cpl}}+\frac{3\varpi_{\mathrm{cpl}}^{2}}{16\pi^{2}}+O(\varpi_{\mathrm{cpl}}^{3}),
$$

with the Wilson–Fisher fixed point $\varpi_{\mathrm{cpl}}^{*}=16\pi^{2}\epsilon/3$, checked by substitution: $-\epsilon\cdot16\pi^{2}\epsilon/3+(3/16\pi^{2})(16\pi^{2}\epsilon/3)^{2}=-16\pi^{2}\epsilon^{2}/3+16\pi^{2}\epsilon^{2}/3=0$. Its slope is $-\epsilon+6\varpi_{\mathrm{cpl}}^{*}/(16\pi^{2})=+\epsilon>0$, so it is infrared-attractive in $d=4-\epsilon$ while the Gaussian fixed point has eigenvalue $-\epsilon<0$ and is ultraviolet-attractive; at $\epsilon=0$ the Gaussian eigenvalue vanishes at one loop and the Gaussian point is the only one, infrared-attractive for $\varpi_{\mathrm{cpl}}>0$ — the triviality of $\xi^{4}$ in four dimensions.

For the non-abelian connection the one-loop beta function is

$$
\beta_{g}=-\frac{g^{3}}{16\pi^{2}}b_{0},\qquad b_{0}=\frac{11}{3}C_{2}(G)-\frac{2}{3}\sum_{\text{Weyl}}T(r),
$$

with $C_{2}(G)$ the adjoint Casimir and $T(r)$ the Dynkin index, negative for sufficiently little matter, which is asymptotic freedom. The Casimir was checked rather than quoted: for $SU(N)$ the structure constants satisfy $\sum_{c,d}f_{acd}f_{bcd}=C_{2}(G)\delta_{ab}=N\delta_{ab}$, giving $2\delta_{ab}$ from the antisymmetric symbol for $SU(2)$ and $3\delta_{ab}$ from the Gell-Mann constants $f_{abc}=-\tfrac{i}{4}\mathrm{Tr}([\digamma_{\mathrm{gmn},a},\digamma_{\mathrm{gmn},b}]\digamma_{\mathrm{gmn},c})$ for $SU(3)$ — the $SU(3)$ value being the one that motivates the QCD formula, the $SU(2)$ value an independent check so the formula is not tested only on the case that suggested it. For pure $SU(N)$, $b_{0}=11N/3>0$ and $\beta_{g}=-11Ng^{3}/(3\cdot16\pi^{2})<0$, so $g^{*}=0$ is ultraviolet-attractive; for $SU(3)$ with $N_{f}$ Dirac flavours, each contributing two Weyl fermions of index $T=\tfrac12$, $b_{0}=11-\tfrac23N_{f}$, and asymptotic freedom requires $N_{f}<33/2=16.5$, that is $N_{f}\le16$ — the beta function changing sign between $N_{f}=16$ and $N_{f}=17$, the half-integer $33/2$ being the zero of the linear formula and not a physical flavour number, and the threshold verified on those two values rather than at the threshold. The abelian case falls on the scalar side: for QED with one Dirac fermion $b_{0}=-\tfrac43$ in the same normalization, so $\beta_{e}=+e^{3}/(12\pi^{2})>0$. The distinction is a property of the symmetry group's adjoint Casimir, not of $\mathbb{B}$: nothing in the framework selects $SU(N)$ over $\mathrm{U}(1)$.

At two loops $\beta_{g}=-(b_{0}/16\pi^{2})g^{3}-(b_{1}/(16\pi^{2})^{2})g^{5}$, and for $SU(3)$ with $N_{f}$ flavours $b_{0}=11-\tfrac23N_{f}$, $b_{1}=102-\tfrac{38}{3}N_{f}$; in the window $b_{0}>0$, $b_{1}<0$ — which includes $N_{f}=16$, where $b_{0}=\tfrac13$ and $b_{1}=-302/3$ — the terms balance at $g^{*2}=-16\pi^{2}b_{0}/b_{1}=8\pi^{2}/151$ and $\alpha^{*}=g^{*2}/4\pi\approx0.0416$, a perturbatively small fixed point whose substitution gives $g^{*3}(-b_{0}/16\pi^{2}+b_{0}/16\pi^{2})=0$, the cancellation exact in this truncation, with slope $\frac{d\beta_{g}}{dg}(g^{*})>0$ making it infrared-attractive — the infrared end of the conformal window. A zero of the beta function is a fixed point in the strong sense that $g(\mu)=g^{*}$ solves $\mu\,dg/d\mu=\beta(g)$, the loop truncation controlling the accuracy of the *location*, not the existence of the constant solution.

| Theory | One-loop beta function | Gaussian fixed point | Non-trivial fixed point |
|---|---|---|---|
| $\xi^{4}$, $d=4$ | $\beta_{\varpi_{\mathrm{cpl}}}=+\dfrac{3\varpi_{\mathrm{cpl}}^{2}}{16\pi^{2}}$ | $\varpi_{\mathrm{cpl}}^{*}=0$, IR-attractive | none (Landau pole in UV) |
| $\xi^{4}$, $d=4-\epsilon$ | $\beta_{\varpi_{\mathrm{cpl}}}=-\epsilon\varpi_{\mathrm{cpl}}+\dfrac{3\varpi_{\mathrm{cpl}}^{2}}{16\pi^{2}}$ | $\varpi_{\mathrm{cpl}}^{*}=0$, UV-attractive | $\varpi_{\mathrm{cpl}}^{*}=\dfrac{16\pi^{2}}{3}\epsilon$, IR-attractive |
| $\mathrm{U}(1)$ representative | $\beta_{e}=+\dfrac{e^{3}}{12\pi^{2}}$ | $e^{*}=0$, IR-attractive | none at one loop |
| non-abelian $SU(N)$ | $\beta_{g}=-\dfrac{11N}{3}\dfrac{g^{3}}{16\pi^{2}}$ | $g^{*}=0$, UV-attractive (asymptotically free) | Banks–Zaks at two loops |

The signs are the physical content: a scalar quartic and an abelian connection coupling grow toward the ultraviolet, a non-abelian one shrinks, and the difference is a group-theoretic fact about the adjoint representation.

### 6. Two qualifications on the fixed points

**A merger is not a fixed point.** Two zeros of a beta function can approach, touch and disappear as a parameter varies; the quartic coupling in $d=4-\epsilon$ is the standard case, where a second zero appears at two loops, the two move together as $\epsilon$ grows, and above a critical value there are none. At the touch the derivative vanishes, so the eigenvalue classification of item 5 gives zero instead of a sign and the leading behaviour is cubic. Such a point is a **quasi-fixed point**: a zero of higher order, whose infrared behaviour must be read from the next term.

**The algebra is not noncommutative spacetime.** Noncommutative *spacetime* does destroy fixed points, because a dimensionful $\theta^{\mu\nu}$ sets a scale no rescaling removes. The biquaternion product is noncommutative in a different sense: its structure constants are dimensionless and it has no deformation parameter, so the obstruction does not apply. The objection is raised regularly against this corpus and the answer is that the two noncommutativities are different objects.

### 7. Does the regulator respect the two sectors?

A regulator *respects* the decomposition $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ if its mode suppression is diagonal in the two sectors, that is, commutes with $P_{\pm}$. The natural cutoff does so trivially: its value is a real scalar, and the elements commuting with $P_{\pm}$ are exactly the real central scalars $\mathbb{R}e_{t}$ (the imaginary $ie_{t}$ exchanges the sectors). The regulated mode measure therefore factorizes as (sector-blind suppression) × (free sum over the fibres), and dimensional regularisation respects it in the same minimal sense.

But respecting is not distinguishing. A real central cutoff is the *same* cutoff for both sectors and cannot assign $\Lambda_{-}\ne\Lambda_{+}$, because the only elements commuting with $P_{\pm}$ multiply both sectors by the same scalar; a regulator such as $\Lambda_{+}^{2}P_{+}+\Lambda_{-}^{2}P_{-}$ is diagonal but is not multiplication by an algebra element, so it lies outside the algebra-as-multiplication picture. The framework supplies a sector-blind regulator but not a sector-sensitive one, and gives no reason to want the latter. The tension with local invariance remains: the regulator the algebra most naturally hosts is the one that breaks it, while the invariant regulator is not a four-dimensional biquaternion object — a Pauli–Villars regulator being invariant too but external, with an auxiliary-field sector assignment that is again a choice. The honest statement is that the framework's regulator is sector-blind but not sector-distinguishing, and its algebraically natural choice conflicts with local invariance; a genuinely biquaternionic, invariant regulator is an open problem, not a result.

## What the Article Does Not Claim

- It does not derive the effective action, the measure, or the regulator from $\mathbb{B}$: the shell integration, the one-loop coefficients, the fixed points and their stability are standard field theory in biquaternion notation.
- It does not claim the regulator respects the two sectors in any stronger sense than not mixing them; it cannot give them different scales.
- It does not claim a single regulator meets both requirements (algebraic naturalness and local invariance); two different regulators meet one requirement each.
- It does not claim $\mathbb{B}$ selects any gauge group, so the beta-function signs are those of the groups chosen.
- It does not track the medium dependence: $c=1/\sqrt{\epsilon\mu_{\mathrm{m}}}$ varying with the medium and the RG scale varying with the probe are not related here, and the computations take $c$ constant.

## Five-Sentence Summary

1. The Wilsonian effective action flows by the exact Wetterich equation, in which the trace is the infinite-dimensional functional trace and the regulator is an input, neither supplied by the algebra.
2. The scale, the couplings and the beta functions are real central scalars, so the flow rescales central coefficients and never mixes the two sectors.
3. The biquaternion norm is central and becomes the positive Euclidean momentum squared either by the Wick rotation or by the Hermitian form of a material element, making a sharp cutoff a condition on a central scalar.
4. Integrating a shell gives $\beta_{\varpi_{\mathrm{cpl}}}=+3\varpi_{\mathrm{cpl}}^{2}/16\pi^{2}$ with $1/(8\pi^{2})$ as the universal coefficient, and the non-abelian coupling $\beta_{g}=-b_{0}g^{3}/16\pi^{2}$ with $b_{0}=11N/3$ at pure Yang–Mills, so $N_{f}\le16$ for asymptotic freedom in $SU(3)$.
5. The Wilson–Fisher and Banks–Zaks fixed points satisfy the flow by direct substitution, and the algebra's regulator is sector-blind but cannot distinguish the sectors and breaks local invariance.

## One-Sentence Version

The renormalization group runs unchanged through the biquaternion framework, whose only contribution is a central, sector-blind invariant on which to impose a sharp cutoff — positive without a rotation by the Hermitian form — at the price of breaking the local invariance that dimensional regularisation preserves.

## What This Simplification Omits

- The introduction's inventory of the parent results, the details of the equal-cutoff identity and the Bochner-theorem remark, the extended discussion of the two-sector question's open status, the section separating what the algebra adds from what it transcribes, the open questions, the summary, the summary of notation, and the further reading.

Kept: the flow equation with $\mathrm{STr}$ distinguished from $2\,\mathrm{Sc}$ and $4\,\mathrm{Sc}$, the RG time and the eigenvalue classification; the central-scalar argument and the $ie_{t}$ remark; the norm's centrality with the plus-sign caveat; both cutoff routes with the identity; the sharp-cutoff costs and both regulators' externality; the full shell integration with $1/(8\pi^{2})$, the sign convention and the Landau pole; the $d=4-\epsilon$ beta function and Wilson–Fisher check with its slope; the Casimir checks ($2\delta_{ab}$, $3\delta_{ab}$), pure $SU(N)$, the $N_{f}\le16$ threshold, QED's $+e^{3}/12\pi^{2}$, the two-loop $b_{1}=102-\tfrac{38}{3}N_{f}$, $g^{*2}=8\pi^{2}/151$, $\alpha^{*}\approx0.0416$; the four-theory table; the sector-blindness answer with its three-way tension; and the two qualifications on fixed points, the quasi-fixed point and the immunity from the noncommutative obstruction.
