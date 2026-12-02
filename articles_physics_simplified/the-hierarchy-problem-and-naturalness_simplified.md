# __The Hierarchy Problem and Naturalness (simplified)__

----> <a href="../articles_physics/the-hierarchy-problem-and-naturalness.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Higgs mass is the only dimensionful parameter of the Standard Model not protected by a symmetry, so every heavy state coupled to the Higgs shifts its mass by an amount proportional to that state's mass squared — a one-loop shift $\delta m_H^{2}=\frac{\Lambda^{2}}{16\pi^{2}}(2.49)$ that requires cancellation against the bare parameter to one part in $3.0\times10^{32}$ if the cutoff is the Planck scale — and the framework's only contribution is an exact reason for silence: it has no cutoff, hence no quadratic sensitivity, hence nothing to say.

Three claims are refused at the outset. The quadratic divergence is not the problem: it is a regulator artefact — in dimensional regularisation the Standard Model has no quadratic divergence in the scalar mass at all, because no invariant dimension-two operator other than the $\mu^{2}$ term itself exists. The framework has no solution, and the reason is exact. Naturalness is not a theorem: it is a heuristic with one success and at least one conspicuous failure.

Units: a mass is written in kilograms; a cutoff, a compositeness scale and a running scale are written in GeV, since they are energies and the corpus quotes energies in GeV.

## The Load-Bearing Ideas

### 1. The sensitivity is quadratic; the divergence is a convention

Coupling the Higgs to a heavy state of mass $M$ with coupling $c$ gives

$$
\delta m_H^{2}=\frac{c}{16\pi^{2}}\left[\Lambda^{2}-2M^{2}\ln\frac{\Lambda}{M}+\dots\right],
$$

and the same result follows from the heavy state's contribution to the vacuum energy, differentiated twice with respect to the Higgs field. The quadratic term is the problem; the logarithm is what survives in a cutoff-free scheme.

| Source | Coupling | Coefficient $c$ | Share |
|---|---|---|---|
| Connections | $\tfrac94 g^{2}$ | $0.239$ | $9.6\%$ |
| Top quark | $3y_t^{2}$ | $1.476$ | $59.3\%$ |
| Higgs quartic | $6\varpi_{\mathrm{cpl}}$ | $0.774$ | $31.1\%$ |
| Total | — | $2.489$ | $100\%$ |

The coefficients use $g=0.652$, $y_t=m_t/v=3.079\times10^{-25}/4.3893\times10^{-25}=0.7014$ (with $v$ the Higgs vacuum expectation value) and $\varpi_{\mathrm{cpl}}=0.1291$. The top supplies $59\%$ of the total — the same fact as in the running of $\varpi_{\mathrm{cpl}}$ and in the vacuum-stability condition: the top coupling dominates every question about the scalar sector.

In dimensional regularisation the one-loop result is

$$
\delta m_H^{2}=\frac{c}{16\pi^{2}}M^{2}\left[\frac{2}{\epsilon}-\gamma+\ln\frac{4\pi\mu^{2}}{M^{2}}\right],
$$

with no $\Lambda^{2}$ term at all, because the only invariant dimension-two operator that can renormalise the Higgs mass is $\xi_{\mathrm{pot}}^{\dagger}\xi_{\mathrm{pot}}$ itself (the Higgs doublet), so the divergence must be proportional to $\mu^{2}$ (the renormalisation scale). The two schemes describe the same physics, so the divergence is a convention. What is not a convention is the sensitivity: $m_H^{2}=m_{H,0}^{2}+\frac{c}{16\pi^{2}}M^{2}+\dots$ is a scheme-independent statement about the derivative of the Higgs mass with respect to a heavy mass, and that derivative is legitimately large. Naturalness is a criterion on the *spectrum* — $\delta m_H^{2}\lesssim m_H^{2}$ for all states actually integrated out — not on a divergence.

The cutoff reappears in one place: with gravity included, the Planck scale is a physical cutoff, because Planck-scale states couple to the Higgs with gravitational strength. That is why the problem is usually stated with $M_{\mathrm{Pl}}$ rather than an arbitrary $\Lambda$, and it is the version quoted here. With the total coefficient $2.489$,

$$
\delta m_H^{2}=\frac{2.489}{16\pi^{2}}\left(1.22\times10^{19}\right)^{2}=2.35\times10^{30}\ \mathrm{TeV^{2}},
$$

against $m_H^{2}/2=7.83\times10^{3}\ \mathrm{GeV^{2}}$: a ratio of $3.0\times10^{32}$.

### 2. The tuning is $\Lambda^{2}$-scaled, and the stable window is narrow

With $\mathcal{T}_{\mathrm{tune}}=\lvert\delta m_H^{2}\rvert/m_H^{2}$ (the tuning) and tuning fraction $1/\mathcal{T}_{\mathrm{tune}}$, the numbers are: at $\Lambda=1\ \mathrm{TeV}$, $\Lambda^{2}=160\ \mathrm{keV}$$^{2}$, $\delta m_H^{2}=2.53\ \mathrm{keV}$$^{2}$, so $\delta m_H^{2}/m_H^{2}=1.01$ and the tuning fraction is $0.99$ — new physics at that scale costs nothing. At $2\ \mathrm{TeV}$ the ratio is $4.03$; at $5\ \mathrm{TeV}$ it is $25.2$; at $10\ \mathrm{TeV}$ it is $101$ with fraction $9.9\times10^{-3}$ — one part in a hundred; at $100\ \mathrm{TeV}$ it is $1.01\times10^{4}$; at $1\times10^{8}\ \mathrm{TeV}$ it is $1.01\times10^{16}$; at $M_{\mathrm{Pl}}$, with $\Lambda^{2}=2.39\times10^{25}\ \mathrm{TeV}$$^{2}$ and $\delta m_H^{2}=3.76\times10^{23}\ \mathrm{TeV}$$^{2}$, it is $1.50\times10^{32}$ with fraction $6.7\times10^{-33}$.

The tuning is not a probability: a small $\mathcal{T}_{\mathrm{tune}}$ does not mean the value is unlikely, it means a small change of input produces a large change of output, and a theory producing $m_H$ from a cancellation is one whose parameters must be tuned. For comparison, the cosmological constant requires $10^{120}$ where this requires $10^{32}$; the two are recorded as different problems with different orders of magnitude, because the proposed mechanisms are not the same.

Setting the shift equal to the mass itself defines the radiative stability edge:

$$
\frac{2.489}{16\pi^{2}}\Lambda^{2}=m_H^{2}\quad\Longrightarrow\quad \Lambda=\sqrt{\frac{16\pi^{2}}{2.489}}\,m_H=8.0\,m_H=4.05\,v.
$$

The window is narrow: $\delta m_H^{2}=m_H^{2}/10$ needs $\Lambda=315\ \mathrm{GeV}$ (uncomfortably close to $m_H$); $\delta m_H^{2}=10\,m_H^{2}$ needs $3.15\ \mathrm{TeV}$ (one part in ten tuning); $\delta m_H^{2}=100\,m_H^{2}$ needs $9.99\ \mathrm{TeV}$. So new physics should lie within a factor of four of the weak scale, and a $10\%$ tuning allows at most a factor of thirteen. The window sits above LEP's exclusion of new physics below $99.9\ \mathrm{GeV}$ (by the $Z$ width) and below the few $6.2\ \mathrm{TeV}$ the LHC reaches. The LHC found the Higgs and nothing else: the natural window is now closed in the sense that no new state couples to the Higgs above about $1$–$2\ \mathrm{TeV}$ — the precise form of the hierarchy problem as it stands in 2026. States with small Higgs couplings (a hidden sector, a heavy singlet, a coupling suppressed by a symmetry) shift the mass less than the estimate and are not excluded: this is a real loophole, which is why the problem is a tension rather than a refutation.

### 3. The tuning is a derivative, and naturalness is not the hierarchy problem

Naturalness is a property of a matching condition inside one theory; the hierarchy problem is what a natural theory acquires when heavy states are added. They are independent, and the responses differ accordingly: supersymmetry and compositeness address the hierarchy, the landscape addresses the tuning.

The tuning itself is a logarithmic derivative and not a comparison of magnitudes,

$$
\mathrm{FT}=\frac{\partial\ln m_H^{2}}{\partial\ln M^{2}}=\frac{c}{16\pi^{2}}\frac{M^{2}}{m_H^{2}}=\frac{\delta m_H^{2}}{m_H^{2}},
$$

so every row of the table in item 2 is that derivative at the corresponding scale: $4.03$ at $1\ \mathrm{TeV}$, $101$ at $10\ \mathrm{TeV}$, $1.50\times10^{32}$ at $M_{\mathrm{Pl}}$. A derivative of a matching function is invariant under a reparametrisation of the high-scale coupling, which is what makes it a fact rather than a bookkeeping artefact.

Two cautions. Dimensional regularisation does not remove the tuning: it performs it at the matching step and leaves it uncomputed, since a purely dimensional scheme never compares a mass across a threshold. And no reading escapes the dilemma — if a Wilsonian action has no quadratic sensitivity, either the regulator is not unitary, so the two-point function must oscillate, or the theory contains fields beyond those written down.

### 4. Why only the scalar

A symmetry that forbids a mass term also forbids its radiative correction, because the correction must respect the symmetry of the Lagrangian. A fermion mass $m\bar\Xi_{\mathrm{wfn}}\Xi_{\mathrm{wfn}}$ is forbidden by chiral symmetry for a massless fermion, so its correction is $\delta m\propto m\ln\Lambda$ — proportional to the mass, and *technically natural*: setting it to zero is stable under renormalisation. A connection mass $\tfrac12 m^{2}\sum_{\imath}\varepsilon_{\imath}A_{\imath}A_{\imath}$ is forbidden by local symmetry while massless, hence natural in the same sense. The scalar term $m^{2}\xi_{\mathrm{pot}}^{\dagger}\xi_{\mathrm{pot}}$ is a singlet under every Standard Model symmetry, so nothing forbids it and nothing can forbid its correction: $\delta m^{2}\propto\Lambda^{2}$. This is the whole content of the hierarchy problem — a statement about the absence of a symmetry, exact in that form. The framework exhibits the asymmetry (the fermion mass is a chiral mixing, the vector mass a metric parameter, the scalar mass a potential parameter, and a potential is the one object with no derivational origin in the algebra) but does not explain it.

### 5. Three responses, and a fourth that failed

Supersymmetry pairs every state with a superpartner of opposite statistics, so the scalar's quadratic shift from a fermion loop is cancelled by the scalar loop: $\delta m_H^{2}\propto(m_B^{2}-m_F^{2})$, vanishing exactly when supersymmetry is unbroken and leaving $\delta m_H^{2}\sim\frac{c}{16\pi^{2}}(M_{\mathrm{SUSY}}^{2}-m_{\mathrm{SM}}^{2})$ when broken at $M_{\mathrm{SUSY}}$ — the tuning becomes a tuning on superpartner masses. Stops below about $1\ \mathrm{TeV}$ would keep the tuning under $10\%$, and the LHC has not found them.

Compositeness, with the Higgs a pseudo-Goldstone boson, needs $f\lesssim1\ \mathrm{TeV}$ for the same tuning, with the tuning scaling as $(f/v)^{2}$; the compositeness scale has been pushed above $1.5$–$2\ \mathrm{TeV}$.

The landscape makes the smallness a selection effect: many vacua with different Higgs mass parameters, selected by the requirement that structure forms — a much larger $m_H^{2}$ means a much larger $v$, and a $v$ far above the weak scale gives no stable nuclei or no atoms. It predicts no new particles, so the LHC cannot test it. It is not excluded (if the string landscape exists, $10^{32}$ is a probability, not a tuning); it is not a solution in the sense the other two are, explaining why we see the value rather than why it has it; and it needs a measure on the space of vacua, which is not known. It belongs here because the framework has no measure either, and for the same reason: a measure requires a space to integrate over.

The Veltman condition — the sum of quadratic-divergence coefficients vanishing — fails arithmetically: the sum is $2.489$, and satisfying it would need $3y_t^{2}=0.239+0.774=1.013$, hence $m_t=2.549\times10^{-25}$ kg against the measured $3.079\times10^{-25}$ kg, a failure of $20\%$ in the mass and $45\%$ in the squared coupling. So no hidden cancellation is already present, and this is the cleanest case of a naturalness proposal refuted arithmetically rather than merely unfound.

### 6. What the algebra says, and the one real contribution

The framework's silence has three parts. There is no measure: the path integral over $\mathbb{B}$-valued fields is a formal object, the fermionic measure is not an algebraic operation, and a cutoff is imposed from outside, so the loop integrals are undefined and the quadratic term cannot be computed. There is no second strong sector: compositeness needs a new confining dynamics at $f\sim1\ \mathrm{TeV}$, and the framework has exactly one strong sector — the imported $SU(3)$ — because no compact algebra of dimension above four exists. There is no vacuum selection: a landscape needs a space of vacua with a measure, and the algebra has one vacuum, the identity of the field algebra.

One structural observation is not silence, and it is the article's real contribution. A dimensionless algebra cannot generate a dimensionful parameter by itself. QCD generates its scale non-perturbatively, by dimensional transmutation, with an essential singularity at $\alpha_{s}=0$ (the strong coupling): $\Lambda_{\mathrm{QCD}}=195\ \mathrm{MeV}$, and the framework hosts the mechanism but cannot compute it. The electroweak scale $v=246\ \mathrm{GeV}$ is a parameter of a potential, tuned, and the framework hosts the potential but has no mechanism. The two look like the same problem and are not: QCD's scale *is* generated and the generation is understood in principle, while the electroweak scale is *not* generated, and the tuning is the statement that the model provides no generation. That is a sharper statement of the hierarchy problem than "the scalar mass is quadratically divergent".

## What the Article Does Not Claim

Naturalness is a heuristic, not a theorem, not a symmetry, and it does not follow from any axiom. A solution would be a mechanism (a symmetry, dynamics or selection principle fixing $m_H/v$), a relation ($m_H$ computed from another parameter), or a cancellation (an arithmetic condition on the spectrum, sufficient only with a reason for it). Five candidates have been weighed: supersymmetry (not found; natural region excluded for minimal models), compositeness (not found; $f$ above $1.5$–$2\ \mathrm{TeV}$), extra dimensions (Kaluza–Klein states not found), the landscape (untestable at colliders), and Veltman ($m_t=2.549\times10^{-25}$ kg against the measured $3.079\times10^{-25}$ kg). No statement making $m_H/v$ a function of quantities already known exists, in the framework or outside it; the question is open, and that is neither to the framework's credit nor to its discredit. Two things would change the picture: a new state coupled to the Higgs below a few $6.2\ \mathrm{TeV}$, reopening the natural window; or a demonstration that the landscape measure exists and is calculable.

## Five-Sentence Summary

1. The Higgs mass is the only dimensionful parameter with no symmetry to protect it, so heavy states shift it by $\frac{c}{16\pi^{2}}\Lambda^{2}$ with coefficients $0.239$ from connections, $1.476$ from the top and $0.774$ from the quartic, summing to $2.489$.
2. The quadratic divergence is a convention — dimensional regularisation gives no quadratic term at all — but the sensitivity is not, and the tuning it produces is the logarithmic derivative of the matching condition, $\partial\ln m_H^{2}/\partial\ln M^{2}=\delta m_H^{2}/m_H^{2}$, so the table reads: $1\ \mathrm{TeV}$ costs nothing, $10\ \mathrm{TeV}$ costs one part in a hundred, and $M_{\mathrm{Pl}}$ costs one part in $3.0\times10^{32}$.
3. Radiative stability requires new physics within $8.0$ Higgs masses, that is $\Lambda_{\mathrm{stable}}c^{2}=999\ \mathrm{GeV}$ or $\Lambda_{\mathrm{stable}}=4.05\,v$, and the LHC's null results have closed that window for Standard-Model-like couplings.
4. Supersymmetry, compositeness, the landscape and the Veltman condition have each been weighed, and only the last is arithmetically refuted, while the framework supplies no cutoff, no second confining sector and no family of vacua.
5. The framework's one real contribution is the contrast: QCD generates $\Lambda_{\mathrm{QCD}}=195\ \mathrm{MeV}$ by dimensional transmutation, while the electroweak scale $v=246\ \mathrm{GeV}$ is a tuned parameter of a potential with no generating mechanism — which is a sharper statement of the problem than the divergence.

## One-Sentence Version

The hierarchy problem is not the quadratic divergence but the quadratic sensitivity of a scalar mass unprotected by any symmetry, which costs one part in $3.0\times10^{32}$ at the Planck scale and which the biquaternion framework cannot address at all — having no measure, no cutoff and no second confining sector — beyond noting that QCD's scale is generated and the electroweak scale is not.

## What This Simplification Omits

- The full tuning table (seven rows of $\Lambda$, $\Lambda^{2}$, $\delta m_H^{2}$, ratio and fraction), the supersymmetric stop-tuning and composite-tuning tables, and the MSSM bound $m_h\le M_{Z}$ with $1.6258\times10^{-25}$ kg.
- The extended discussion of the landscape and anthropic measure, the naturalness-as-heuristic assessment, the grading of what a solution would look like, and the provenance table.
- The Summary of Notation and the Further Reading.

Numbers kept: $0.239$, $1.476$, $0.774$, $2.489$; $g=0.652$, $y_t=0.7014$, $\varpi_{\mathrm{cpl}}=0.1291$; $m_t=3.079\times10^{-25}$ kg and $v=4.3893\times10^{-25}$ kg; $3.76\times10^{23}\ \mathrm{TeV}$$^{2}$ against $1.25\ \mathrm{keV}$$^{2}$; $3.0\times10^{32}$ and $1.50\times10^{32}$; $8.0\,m_Hc^{2}=999\ \mathrm{GeV}$ $=4.05\,vc^{2}$, i.e. $\Lambda_{\mathrm{stable}}=8.0\,m_H=4.05\,v$; $5.05\times10^{-8}$, $5.05\times10^{-7}$, $9.99\ \mathrm{TeV}$; $99.9\ \mathrm{GeV}$, $6.2\ \mathrm{TeV}$, $1$–$2\ \mathrm{TeV}$; $10^{120}$ against $10^{32}$; $m_t=2.549\times10^{-25}$ kg with $20\%$ and $45\%$; $\Lambda_{\mathrm{QCD}}=195\ \mathrm{MeV}$ and $v=246\ \mathrm{GeV}$.
