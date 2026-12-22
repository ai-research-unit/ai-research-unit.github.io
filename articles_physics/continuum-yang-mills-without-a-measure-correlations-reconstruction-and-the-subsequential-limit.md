# __Continuum Yang–Mills Without a Measure: Correlation Functions, Reconstruction, and the Subsequential Limit__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/continuum-yang-mills-without-a-measure-correlations-reconstruction-and-the-subsequential-limit_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The continuum Yang–Mills theory can be defined without a measure on the space of connections. The theory is defined by its Euclidean correlation functions of gauge-invariant local polynomials, taken as a limit of lattice correlations, and the Hilbert space is recovered from those correlations by reconstruction. The measure is not written at any step, and none is produced at the end.

The title says what is done, not what is impossible. A probability measure for continuum Yang–Mills is an open problem. What is established is that the theory does not need one to exist: a family of correlation functions with the right positivity, together with the reconstruction theorem, is enough to define a relativistic quantum field theory.

**What the construction delivers.** Four results, in the order they are used.

1. At fixed physical volume, the lattice correlations of gauge-invariant local observables converge along a chosen sequence of lattice spacings, with the couplings tuned so that the inverse coupling grows as the logarithm of the inverse spacing.
2. At fixed labels and test functions, a subsequence of volumes converges, by compactness, to an infinite-volume correlation function. One subsequence serves every observable at once.
3. That limit decomposes into component theories indexed by a compact space, each of which clusters.
4. Each component satisfies the Osterwalder–Schrader axioms and reconstructs to a relativistic theory satisfying the Wigner–Wightman conditions.

**What it does not deliver.** The infinite-volume limit is not proved unique. No measure on connections is constructed. No mass gap is claimed. These are the three open questions that separate the construction from the Millennium statement.

**Why the article is here.** *The Functional Integral in Biquaternionic Form* names the measure as the algebra's largest gap and states what the gap contains: the space of field configurations, the action beyond its quadratic part, the regulator, and the continuum measure. *Lattice Connection Theory and the Biquaternion Path Integral* supplies the regulator and then says that the continuum limit is the standard one and is not derived. The two statements leave a hole, and the hole is exactly where the continuum theory should be. This article fills it with the only thing that has been shown to fill it: correlations and a reconstruction, with a limit that is only subsequential.

The companion articles divide the work. This one states the route and the two limits. *The Osterwalder–Schrader Axioms in Biquaternionic Form* states the axioms and the reconstruction on the algebra's own Euclidean slice. *Phases Without a Centre: Extremal States and the Gelfand Decomposition* states what the non-uniqueness of the limit means for the state space.

## The Formal Integral and the Four Reasons It Fails

The formal object is

$$
Z=\int\mathcal{D}\mathcal{A}\;\exp\left(-\frac{1}{2g_0^{2}}\int d^{4}r\sum_{\imath<\jmath}\big\lVert F_{\imath\jmath}\big\rVert^{2}\right),
$$

with $\mathcal{A}$ a connection, $F$ its curvature, and $\mathcal{D}\mathcal{A}$ a product of one differential per component per point. Four things are wrong with it, and they are independent.

**No measure on the space.** A product of uncountably many differentials is not a measure. There is no translation-invariant $\sigma$-finite measure on an infinite-dimensional locally convex space, so the flat reference at which the product would be taken does not exist. *The Functional Integral in Biquaternionic Form* writes the regulated product as $\prod_{x}\prod_{\imath}d\Xi_{\imath}(x)\,d\Xi_{\imath}^{*}(x)$ and states that it is a volume form on a finite-dimensional fibre, not a measure on a space of fields. The same sentence holds here with $\mathcal{A}$ in place of $\Xi$.

**No Gaussian reference.** A measure can be defined by a Gaussian one only when the exponent is quadratic. The Yang–Mills exponent is quartic in the connection because the curvature carries the commutator $[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$. There is therefore no reference Gaussian whose density the weight could be, and the perturbative expansion of the integral is a formal series and not an integral.

**The integral along each orbit is infinite.** The integrand is invariant under $\mathcal{A}\mapsto\mathcal{A}-D\Gamma$, so the integral contains the volume of the orbit at every point. At finite lattice volume the orbit is still infinite, because a gauge transformation is a function and the group of functions is infinite-dimensional. The quotient by the orbit is not a manifold: for the non-abelian case there is no global slice and the Gribov copies obstruct one, as *The Connection Path Integral in Biquaternionic Form* records.

**The limit of measures need not be a measure.** Even where a regulated measure exists at each spacing, its limit as the spacing goes to zero need not exist as a measure on a fixed space. The space on which the lattice measure lives depends on the regulator, and no projective family joins the two.

**The abelian case escapes the first two.** For the Maxwell field the curvature is linear in the potential, the action is quadratic, and the Gaussian measure exists on the space of tempered distributions. The free electromagnetic field is a genuine measure, and its correlations are moments in the strict sense. This is the control case and it is the reason the phrase "without a measure" belongs to the non-abelian theory and not to field theory in general.

The four failures do not make the theory undefined. They make one definition unavailable. The route below replaces the object that does not exist — the measure — by an object that does: the family of correlation functions, taken as a limit of a family that does exist.

## The Observables: Gauge-Invariant Local Polynomials

An observable is a gauge-invariant polynomial in the curvature and its covariant derivatives, at one point, smeared in the test functions of its arguments. Nothing is integrated over configurations to define it.

**The grading.** The curvature has weight two, a covariant derivative raises the weight by one, and a product adds the weights. The labels of weight at most $d$ span a finite-dimensional space $V_d$, and the correlation functions are indexed by lists of labels and tested against smooth functions supported away from coincident points. The set of labels is linearly dependent: the Bianchi identities are relations among them, and the observable content is the quotient $F_d=V_d/N_d$ by the space $N_d$ of relations.

**Why the quotient and not the labels.** Two polynomials that agree on every curvature satisfying the source-free equations and the Bianchi identities have the same correlations in every phase. The quotient is therefore the observable, and the label space is a convenient over-complete presentation of it. The construction proves that the quotient at each degree is linearly isomorphic to a space of gauge-invariant polynomials of a free Maxwell field, which is what makes the free-field comparison at short distances possible at all.

**The algebra's chart.** In the corpus's notation the invariant polynomials are the scalar parts,

$$
\mathrm{S}\big(\tilde F\tilde F\big),\qquad
\mathrm{S}\big((\tilde D\tilde F)(\tilde D\tilde F)\big),\qquad\ldots
$$

and the matrix trace is twice the scalar part,

$$
\mathrm{Tr}\,\mathsf M_2(\tilde Q)=2Q_t=2\,\mathrm{S}\,\tilde Q ,
$$

so that every trace of a product of curvatures is a scalar extraction and nothing else. The weight of $\mathrm{S}(\tilde F\tilde F)$ is four, of $\mathrm{S}((\tilde D\tilde F)(\tilde D\tilde F))$ is six, and a term of weight $d$ is accompanied by the power $a^{-d}$ of the spacing in the lattice representative.

**Why invariance is not an extra condition.** The orbit carries no information about the state, as *Redundancy and the Information in the Orbit in Biquaternionic Form* states: the quotient by the orbit is the physical content, and a polynomial that is not invariant is a function of the representative and not of the field. Restricting the observables to invariants is therefore not a loss, and it is what makes the correlation functions well defined on the quotient.

## The Regulator: Haar Measure on the Link

The one place where a measure is written is the lattice, and there it exists for a reason that has nothing to do with the continuum.

**The link.** The lattice assigns to each oriented edge a group element, and to the reversed edge its inverse. The group is the compact gauge group. For the corpus's group it is the group of unit quaternions, the compact real form carried by the algebra without an imported matrix representation; for a general simple compact group it is a closed subgroup of $U(m)$ and is imported.

**The measure.** The measure on each link is the normalized Haar measure of the group. For the unit quaternions it is the uniform measure on the three-sphere, and it is finite, invariant, and normalized. The measure on a configuration is the product over the finitely many edges, and on a finite lattice this product is a genuine probability measure. The gap of the continuum integral is not present at any finite spacing.

**The action.** The plaquette is the product of the four links around an elementary square, $\tilde U_{\imath\jmath}$, and the Wilson action is the sum of the plaquette deficits,

$$
S_W[\tilde U]=\beta\sum_{n}\sum_{\imath<\jmath}\left(1-\frac{2}{N}\mathrm{Re}\,\mathrm{S}\,\tilde U_{\imath\jmath}(n)\right),
\qquad
\beta=\frac{2N}{\kappa^{2}} ,
$$

with the weight $\exp\big(-2\pi\,S_W\big)$ and the coupling $\kappa=2\pi q$ of the companion articles. The action is real, bounded below, and invariant, because twice the scalar part of a unit quaternion lies in $[-2,2]$ and the scalar part of a plaquette is invariant under the congruence action.

**The continuum limit of the plaquette.** On a smooth link $U_{\imath}=\exp(ia\kappa\mathcal{A}_{\imath})$, the plaquette is $\exp(ia^{2}\kappa F_{\imath\jmath})$ to leading order, and the deficit is the curvature squared:

$$
\frac{1}{a^{4}}\Big(1-\mathrm{Re}\,\mathrm{S}\,\tilde U_{\imath\jmath}\Big)\;\longrightarrow\;-\frac{1}{2}\,\mathrm{S}\big(F_{\imath\jmath}^{2}\big).
$$

The identity is exact in the limit and its approach is quartic in the spacing. On a constant curvature whose eigenvalues are $\pm ir$ the two sides are $a^{-4}\big(1-\cos(a^{2}r)\big)$ and $r^{2}/2$, and their ratio is

| spacing $a$ | ratio to $r^{2}/2$ |
|---|---|
| $0.5$ | $0.9948025053$ |
| $0.25$ | $0.9996745215$ |
| $0.125$ | $0.9999796551$ |
| $0.0625$ | $0.9999987284$ |

The deviation falls by a factor $16$ at each halving, which is the $a^{4}$ of the expansion. Four values, computed from the closed form and not from a lattice simulation.

**What the regulator buys.** A finite-dimensional integral with a compact measure, a bounded action, and a well-defined transfer matrix. It buys nothing else, and in particular it does not by itself converge: the spacing and the coupling must be sent to their limits together, and the way they are sent is the subject of the next section.

## The Ultraviolet Limit at Fixed Volume

The first limit removes the spacing at fixed physical volume. Its content is a choice: which sequence of spacings, and which coupling at each spacing.

**The tuning.** With the inverse squared coupling $\beta=1/g_0^{2}$ and the spacing $a$, the construction chooses a sequence with

$$
\frac{\beta}{\log a^{-1}}\;\longrightarrow\;\frac{11\,C_g}{24\pi^{2}},
$$

where $C_g$ is the Casimir constant of the Lie algebra in the normalization of the trace. This is the asymptotic-freedom statement written as a condition on the sequence: the lattice coupling diverges logarithmically as the spacing shrinks, and the coefficient is fixed by the one-loop beta function.

**The counterterms.** The lattice representative of a label of weight $d$ is a lattice polynomial rescaled by $a^{-d}$ and then mixed with coefficients $c_j(N,p;v)$ that depend on the spacing and on the volume and that diverge in the limit. The content of the convergence theorem is that such coefficients exist. They are given by the renormalization-group map of the proof and are not written as sums or integrals; this is the point at which the construction is a theorem about existence and not a formula.

**The result.** For every label list and every smooth test function supported away from coincident points, the smeared lattice correlation converges along the chosen sequence, and the limit is a smooth kernel away from coincidences. Convergence is asserted along the sequence the proof chooses. There is no universality statement over sequences of spacings, and that absence is the first of the two places where the limit is weaker than one would want.

**The coefficient is the corpus's $b_0$.** The two normalizations differ by a factor $16\pi^{2}$:

$$
b_{\mathrm{corpus},0}=16\pi^{2}\,b_{\mathrm{assessment},0},
\qquad
b_{\mathrm{assessment},0}=\frac{11\,C_g}{48\pi^{2}} .
$$

For $SU(2)$, with $C_g=2$, the assessment's coefficient is $0.046439$ and sixteen times $\pi^{2}$ times it is $7.3333333333$, which is the corpus's $b_0=22/3$ to ten digits. For $SU(3)$, with $C_g=3$, the same arithmetic gives $11.0000000000$, which is the corpus's pure-glue $b_0$. The corpus's beta function and the assessment's tuning condition are one statement in two units.

**The running laws are one equation.** The corpus writes $\beta_\kappa=-\kappa^{3}b_0/16\pi^{2}$; integrating, $\kappa^{2}\log(1/r)\to 8\pi^{2}/b_0$. The assessment writes $\log(1/r)\,g_W^{2}\to/(2b_{\mathrm{assessment},0})$. The two constants are equal identically, since $8\pi^{2}/b_0=1/(2b_{\mathrm{assessment},0})$ follows from $b_0=16\pi^{2}b_{\mathrm{assessment},0}$, and numerically they are $10.7668411648$ for $SU(2)$ and $7.1778941099$ for $SU(3)$, in both cases to ten digits. The assessment's running coupling is the corpus's $\kappa$, and the two articles that compute the running — *The Renormalization Group in Biquaternionic Form* and *Asymptotic Freedom and the Running of the Strong Coupling* — are computing the same number.

**The free-field control.** The only case where the limit can be checked by hand is the free field, and it shows the mechanism without the counterterm problem. The lattice symbol converges to the continuum one with an error quadratic in the spacing: on twenty momenta between $0.1$ and $2.0$, the largest relative error of $\frac{4}{a^{2}}\sin^{2}(ap/2)$ against $p^{2}$ is $3.329\times10^{-3}$ at $a=0.1$, $8.331\times10^{-4}$ at $a=0.05$, and $2.083\times10^{-4}$ at $a=0.025$. The one-dimensional propagator converges to $\exp(-mx)/(2m)$ in the same way: at $m=1$ and $x=1$ the relative error is $-1.998\times10^{-2}$, $-5.153\times10^{-3}$, $-1.299\times10^{-3}$, $-3.253\times10^{-4}$ and $-8.137\times10^{-5}$ at $a=0.5$, $0.25$, $0.125$, $0.0625$ and $0.03125$, falling by four at each halving. The continuum limit is the continuum propagator, and in this case a measure exists behind it as well.

## The Infinite-Volume Limit Is Only Subsequential

The second limit sends the physical volume to infinity at fixed labels. It is the step where existence is established and uniqueness is not.

**The two estimates.** For a fixed label list and every compact set of configurations with distinct points, there is a volume beyond which the correlations are uniformly bounded and uniformly equicontinuous,

$$
\sup_{p\ge p_0}\sup_{x\in K}\big|S_p(v;x)\big|\le M_K,
\qquad
\big|S_p(v;x)-S_p(v;y)\big|\le \omega_K\big(|x-y|\big),
$$

with $\omega_K(r)\to0$. Both bounds hold in fixed boxes uniformly in the volume.

**Where the estimates come from.** From reflection positivity, chessboard estimates, the transfer-matrix representation and Cauchy estimates on the analytic continuation. The assessment states that these mechanisms are general and not specific to Yang–Mills; the construction-specific input is the uniform control of the renormalized lattice observables, which is what the ultraviolet limit supplied. This division is worth keeping in view: the compactness argument is a theorem about reflection-positive Euclidean theories, and the gauge theory enters only through the estimates that feed it.

**The subsequence.** By Arzelà–Ascoli there is a subsequence of volumes along which every label list and every test function converge simultaneously, and the limit is smooth away from coincident points. The theorem is stated for an arbitrary increasing sequence of volumes: every sequence has a convergent subsequence. Nothing selects one.

**What that means.** Two different subsequences may converge to two different correlation functions, and the construction does not exclude it. The assessment says so in one sentence, and the sentence is the whole content of the word *subsequential* in the title. A limit obtained by compactness is existence without identification.

**The shape of the non-uniqueness, in a model where it can be computed.** The mean-field magnet with a field, $m=\tanh\big((m+h)/T\big)$ at $T=0.8$ below its critical temperature $1$, has one nonzero root for each sign of the field and three roots at zero. The numbers are

| field $h$ | magnetization $m$ |
|---|---|
| $10^{-1}$ | $0.8161560325$ |
| $10^{-2}$ | $0.7257488884$ |
| $10^{-3}$ | $0.7120275770$ |
| $10^{-6}$ | $0.7104134091$ |

so that the one-sided limits as the field is removed are $\pm0.7104118$, while the state at exactly zero field is the symmetric half-and-half mixture and has magnetization zero. The order of the two limits is not interchangeable: remove the field first and the state is the mixture; remove the volume first and the state is one of the two pure phases. This is not a statement about Yang–Mills. It is the smallest model in which the same two limits fail to commute, and it shows that the failure is a property of the limit and not of the gauge group.

**What would restore uniqueness.** Three things, none of which is available. A clustering statement on the infinite-volume correlations would identify the components of any one subsequential limit, but it would not by itself identify the limit. A uniform mass gap would give clustering. A measure on connections would give a projective family and hence a limit. The first is theorem 6.2 of the assessment and is stated in *The Osterwalder–Schrader Axioms in Biquaternionic Form*; the second and third are open questions.

## What the Reconstruction Replaces the Measure With

The two limits produce a family of Euclidean correlation functions, and the family is turned into a theory by reconstruction. The step is worth stating because it is where the measure would have been.

**The form.** Reflection positivity gives a positive semidefinite form on the algebra of fields supported at positive Euclidean time. Quotienting by its null space and completing gives a Hilbert space. Time translation on the lattice becomes a self-adjoint operator on that space, bounded below, and the fields become operator-valued distributions on a common dense domain. The vacuum is the image of the empty word.

**The output.** A relativistic quantum field theory, with a positive energy spectrum, a vacuum, Poincaré covariance, local commutativity, and analytic continuation back to the Euclidean correlations. One theory for each component of the decomposition, and one for each subsequential limit, with the latter not proved to have a unique vacuum.

**The measure is not recovered.** Reconstruction gives a Hilbert space and a net of fields. It does not give a probability measure on connections, and it does not claim to. The open question "define a probability measure for the continuum theory on an appropriate space, leading to these Schwinger functions" is separate and remains open. The theory is defined without a measure; a measure is not produced.

This is the precise sense in which the title is a statement of method. The measure is one way to present a Euclidean field theory. It is not the only way, and for the non-abelian connection it is the way that is not available.

## What the Algebra Supplies

The carrier, and the one place where the algebra decides something the general construction leaves open.

**Supplied, and checkable.** The gauge group as the compact factor: for $SU(2)$ it is the group of unit quaternions, the only gauge group the algebra carries natively, and the trace is twice the scalar part, which is what makes the Wilson action a real bounded function on the group. The Euclidean slice as the real-quaternion subspace, where the norm is definite and the Gaussian and the reflection-positive form are the same object. The reflection that the axioms need, which is minus the natural conjugation, $\mathrm{J}_{\mathrm{rfl}}=-\natural$; it negates the time coefficient and fixes the three spatial ones, and it is stated with its check in *The Osterwalder–Schrader Axioms in Biquaternionic Form*. The scalar extraction that turns every invariant polynomial into a number.

**Imported, and left visible.** The Wilson action, the lattice regulator, the Haar measure, the renormalization-group map that tunes the coupling, the compactness argument, the Osterwalder–Schrader theorem and the reconstruction, the phase decomposition by Gelfand duality, and every estimate that makes the two limits work. The algebra supplies the carrier and the chart; the analysis is standard.

**The one decision the carrier makes.** Only $SU(2)$ is native. A general simple compact group is a closed subgroup of $U(m)$ and enters as an imported matrix algebra, which is why *Quantum Chromodynamics as the Residual of SU(4)* imports $SU(3)$ rather than deriving it. The construction above is stated for a general group, and the corpus can follow it for $SU(2)$ in its own elements and for the others only in an imported representation. That is a limitation of the carrier and not of the construction, and it is the same limitation the whole strong-force band records.

## Summary

The continuum Yang–Mills theory is defined by correlation functions of gauge-invariant local polynomials, not by a measure on connections. The formal integral fails for four independent reasons: there is no measure on an infinite-dimensional space, the exponent is not quadratic, the orbit has infinite volume, and the limit of regulated measures need not be a measure. The abelian case escapes the first two, which is why the free field is the control.

The construction proceeds in two limits. At fixed volume, the lattice spacing is sent to zero along a sequence whose coupling is tuned so that $\beta/\log a^{-1}\to 11C_g/24\pi^{2}$; the counterterms exist and the correlations converge away from coincident points. At fixed labels, a subsequence of volumes converges by compactness, uniformly and equicontinuously, and one subsequence serves every observable. The limit is not proved unique, and the non-commutation of the two limits is visible in the smallest model that has them.

Reconstruction turns the correlations into a relativistic theory per component, with a Hilbert space in place of a measure. The measure is not recovered and is not claimed. What the algebra supplies is the carrier — the unit quaternions for $SU(2)$, the trace as twice the scalar part, the Euclidean slice, the reflection $-\natural$ — and what it imports is everything analytic. The gap the functional-integral article names is closed in the only way it has been closed: by replacing the object that does not exist with a family of correlations and a reconstruction, and by taking the last limit only along a subsequence.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{A}_{\imath}=\sum_a\mathcal{A}_{\imath a}T_a$ | Connection, Hermitian generators $T_a=\tfrac12ie_a\in\mathbb{B}_{\Psi}$ |
| $F_{\imath\jmath}=\partial_{\imath}\mathcal{A}_{\jmath}-\partial_{\jmath}\mathcal{A}_{\imath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$ | Curvature |
| $\kappa=2\pi q$ | Coupling of the companion articles |
| $\tilde U_{\imath}=\exp(ia\kappa\mathcal{A}_{\imath})$ | Link variable; unit quaternion for $SU(2)$ |
| $\tilde U_{\imath\jmath}$ | Plaquette, product of four links around an elementary square |
| $S_W=\beta\sum(1-\frac{2}{N}\mathrm{Re}\,\mathrm{S}\,\tilde U_{\imath\jmath})$, $\beta=2N/\kappa^{2}$ | Wilson action and its normalization |
| $a$ | Lattice spacing |
| $V_d$, $F_d=V_d/N_d$ | Labels of weight $\le d$; observable quotient by the Bianchi relations |
| $S_p(v;x)$ | Fixed-volume correlation kernel at volume index $p$ |
| $S_{\mathrm{mix}}(v;x)$ | Subsequential infinite-volume correlation |
| $C_g$ | Casimir constant of the gauge algebra in the trace normalization |
| $b_0$ | One-loop coefficient: $22/3$ for $SU(2)$, $11$ for $SU(3)$; $b_0=16\pi^{2}b_{\mathrm{assessment},0}$ |
| $\mathrm{J}_{\mathrm{rfl}}=-\natural$ | Euclidean time reflection: $r'_t\mapsto-r'_t$, spatial coefficients fixed |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{\mathbb{R}}=2\,\mathrm{Re}\,\mathrm{S}(\tilde Q_1^{*}\tilde Q_2)$ | Real bilinear form of the Euclidean action |

## Further Reading

- K. Osterwalder and R. Schrader, "Axioms for Euclidean Green's functions," *Communications in Mathematical Physics* **31** (1973) 83–112, for the axioms and the reconstruction theorem used at the end.
- J. Glimm and A. Jaffe, *Quantum Physics: A Functional Integral Point of View* (Springer, 1987), for the constructive programme, the role of reflection positivity, and the reasons a continuum measure is difficult.
- T. Balaban, "Space-time renormalization in phase space," in *Critical Phenomena, Random Systems, Gauge Theories* (Les Houches 1984), for the renormalization-group analysis of lattice gauge theory on which the ultraviolet limit rests.
- A. Jaffe and E. Witten, "Quantum Yang–Mills theory," in *The Millennium Prize Problems* (Clay Mathematics Institute, 2006), for the statement of the problem and the requirement of a positive mass gap.
- K. G. Wilson, "Confinement of quarks," *Physical Review D* **10** (1974) 2445–2459, for the lattice formulation, the plaquette action and the strong-coupling expansion.
- M. Creutz, *Quarks, Gluons and Lattices* (Cambridge, 1983), for the lattice gauge theory, the transfer matrix and the continuum limit.
- J. Fröhlich, "Some results and speculations on the existence of a phase transition in lattice gauge theories," in *Recent Developments in Gauge Theories* (Cargèse 1979), for the compactness and reflection-positivity arguments behind the subsequential limit.
- R. Haag, *Local Quantum Physics* (Springer, 1996), for the quasi-local algebra, the net of local algebras and the inequivalence of representations in the infinite-volume limit.
- R. F. Streater and A. S. Wightman, *PCT, Spin and Statistics, and All That* (Benjamin, 1964), for the Wightman conditions recovered by reconstruction.
- *Yang–Mills equations assessment* (assessment document held with the project), for the theorem statements summarized here — the ultraviolet limit at fixed volume, the subsequential infinite-volume limit, the phase decomposition and the reconstruction — and for the list of open questions. The results are transcribed and not re-proved in this article.
- Companion articles: [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html), for the measure, the Gaussian evaluation and the gap that this article closes; [The Osterwalder–Schrader Axioms in Biquaternionic Form](the-osterwalder-schrader-axioms-in-biquaternionic-form.html), for the five axioms, the reflection $-\natural$ and the reconstruction; [Phases Without a Centre: Extremal States and the Gelfand Decomposition](the-informational-sector-in-the-primordial-model-the-grading-the-gelfand-route-and-the-three-densities.html), for what the non-uniqueness of the limit means; [Lattice Connection Theory and the Biquaternion Path Integral](lattice-connection-theory-and-the-biquaternion-path-integral.html), for the regulator and the Wilson action; [The Connection Path Integral in Biquaternionic Form](the-connection-path-integral-in-biquaternionic-form.html), for the Gribov obstruction to a global slice; [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html) and [Asymptotic Freedom and the Running of the Strong Coupling](asymptotic-freedom-and-the-running-of-the-strong-coupling.html), for the coefficient $b_0$ that tunes the spacing sequence.
