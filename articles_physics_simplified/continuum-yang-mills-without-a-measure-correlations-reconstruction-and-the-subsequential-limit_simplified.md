# __Continuum Yang–Mills Without a Measure: Correlation Functions, Reconstruction, and the Subsequential Limit (simplified)__

----> <a href="../articles_physics/continuum-yang-mills-without-a-measure-correlations-reconstruction-and-the-subsequential-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Continuum Yang–Mills can be defined without a measure on the space of connections: the theory is defined by its Euclidean correlation functions of gauge-invariant local polynomials, taken as a limit of lattice correlations, and the Hilbert space is recovered from those correlations by reconstruction — the measure is not written at any step, and none is produced at the end.

The title says what is done, not what is impossible: a probability measure for continuum Yang–Mills is an open problem, and what is established is that the theory does not need one to exist.

What the construction delivers, in the order it is used: at fixed physical volume the lattice correlations converge along a chosen sequence of spacings with the coupling tuned so the inverse coupling grows as the logarithm of the inverse spacing; a subsequence of volumes then converges by compactness, one subsequence serving every observable at once; that limit decomposes into component theories indexed by a compact space, each of which clusters; and each component satisfies the Osterwalder–Schrader axioms and reconstructs to a relativistic theory satisfying the Wigner–Wightman conditions.

## The Load-Bearing Ideas

### 1. The formal integral fails for four independent reasons

| Failure | Content |
|---|---|
| no measure on the space | a product of uncountably many differentials is not a measure; there is no translation-invariant $\sigma$-finite measure on an infinite-dimensional locally convex space, so the flat reference does not exist |
| no Gaussian reference | a Gaussian defines a measure only when the exponent is quadratic, and the Yang–Mills exponent is quartic in the connection because the curvature carries $[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$ |
| infinite orbit volume | the integrand is invariant under $\mathcal{A}\mapsto\mathcal{A}-D\Gamma$, so the integral contains the volume of the orbit at every point, and the orbit stays infinite even at finite lattice volume |
| the limit of measures need not be a measure | the space on which the lattice measure lives depends on the regulator, and no projective family joins the two |

The abelian case escapes the first two: for the Maxwell field the curvature is linear in the potential, the action is quadratic, and the Gaussian measure exists on the space of tempered distributions — the free electromagnetic field is a genuine measure and its correlations are moments in the strict sense, which is why the phrase "without a measure" is a statement about the non-abelian case.

The four failures do not make the theory undefined; they make one definition unavailable, and the route below replaces the object that does not exist — the measure — by one that does: the family of correlation functions, taken as a limit of a family that does.

### 2. The ultraviolet limit at fixed volume

The first limit removes the spacing at fixed physical volume, and its content is a choice of sequence: with the inverse squared coupling $\beta=1/g_0^2$ and spacing $a$, the construction chooses

$$
\frac{\beta}{\log a^{-1}}\longrightarrow\frac{11\,C_g}{24\pi^2},
$$

with $C_g$ the Casimir constant of the Lie algebra in the trace normalisation — the asymptotic-freedom statement written as a condition on the sequence, the coefficient fixed by the one-loop beta function.

The counterterms are the content of the convergence theorem: the lattice representative of a label of weight $d$ is a lattice polynomial rescaled by $a^{-d}$ and mixed with coefficients $c_j(N,p;v)$ depending on spacing and volume that diverge in the limit, and the theorem says such coefficients exist. For every label list and every smooth test function supported away from coincident points, the smeared lattice correlation converges along the chosen sequence, with a smooth kernel away from coincidences — convergence asserted along the sequence the proof chooses, with no universality statement.

The coefficient matches the corpus's $b_0$, the two normalisations differing by a factor $16\pi^2$: $b_{\mathrm{assessment},0}=11C_g/48\pi^2$, so for $\mathrm{SU}(2)$ with $C_g=2$ the assessment's coefficient is $0.046439$ and sixteen times $\pi^2$ times it is $7.3333333333$, the corpus's $b_0=22/3$ to ten digits; for $\mathrm{SU}(3)$, $C_g=3$ gives $11.0000000000$, the corpus's pure-glue $b_0$.

### 3. The infinite-volume limit is only subsequential

For a fixed label list and every compact set of configurations with distinct points there is a volume beyond which the correlations are uniformly bounded and uniformly equicontinuous, $\sup_{p\ge p_0}\sup_{x\in K}|S_p(v;x)|\le M_K$ and $|S_p(v;x)-S_p(v;y)|\le\omega_K(|x-y|)$ with $\omega_K(r)\to0$, both bounds holding in fixed boxes uniformly in the volume — and they come from reflection positivity, chessboard estimates, the transfer-matrix representation and Cauchy estimates on the analytic continuation.

By Arzelà–Ascoli there is then a subsequence of volumes along which every label list and every test function converge simultaneously, smooth away from coincident points; the theorem holds for an arbitrary increasing sequence, so every sequence has a convergent subsequence.

Nothing selects one of them: two subsequences may converge to two different correlation functions, and the construction does not exclude it — a limit obtained by compactness is existence without identification.

The shape of that non-uniqueness is computable in a mean-field magnet, $m=\tanh\bigl((m+h)/T\bigr)$ at $T=0.8$ below its critical temperature $1$, which has one nonzero root per sign of the field and three roots at zero: with $h=10^{-1}$, $10^{-2}$, $10^{-3}$, $10^{-6}$ the magnetisation is $0.8161560325$, $0.7257488884$, $0.7120275770$, $0.7104134091$, so the one-sided limits as the field is removed are $\pm0.7104118$, while the state at exactly zero field is the symmetric half-and-half mixture with magnetisation zero. The order of limits is not interchangeable: remove the field first and the state is the mixture; remove the volume first and the state is one of the two.

What would restore uniqueness: a clustering statement on the infinite-volume correlations would identify the components of any one subsequential limit but not the limit itself, a uniform mass gap would give clustering, and a measure on connections would give a projective family — none of the three is available.

### 4. Reconstruction replaces the measure

Reflection positivity gives a positive semidefinite form on the algebra of fields supported at positive Euclidean time; quotienting by its null space and completing gives a Hilbert space; time translation on the lattice becomes a self-adjoint operator, bounded below, and the fields become operator-valued.

The output is a relativistic quantum field theory with a positive energy spectrum, a vacuum, Poincaré covariance, local commutativity, and analytic continuation back to the Euclidean correlations — one theory for each component of the decomposition and one for each subsequential limit, the latter not proved to have a unique one.

And the measure is not recovered: reconstruction gives a Hilbert space and a net of fields, not a probability measure on connections, and it does not claim to — the open question of defining such a measure on an appropriate space, leading to these Schwinger functions, is separate and remains open.

### 5. What is not delivered

The infinite-volume limit is not proved unique, no measure on connections is constructed, and no mass gap is claimed: these are the three open questions that separate the construction from the Millennium statement.

What the carrier supplies: the gauge group as the compact factor — for $\mathrm{SU}(2)$ the unit quaternions, the only gauge group the algebra carries natively — and the trace as twice the scalar part, which makes the Wilson action a real bounded function on the group; the rest, including the Wilson action, the regulator, the Haar measure, the tuning map, the compactness argument, the Osterwalder–Schrader theorem and the Gelfand decomposition, is imported and left visible. And only $\mathrm{SU}(2)$ is native: a general simple compact group enters as an imported matrix algebra, which is why $\mathrm{SU}(3)$ is imported rather than derived.

## Five-Sentence Summary

1. Continuum Yang–Mills is defined by correlation functions of gauge-invariant local polynomials rather than by a measure, because the formal integral fails in four independent ways — no measure on the space, no Gaussian reference, infinite orbit volume, and a limit of measures that need not be a measure.
2. The abelian Maxwell case escapes the first two failures and is the control case, which is what makes "without a measure" a statement about the non-abelian theory.
3. At fixed volume the spacing is sent to zero along a sequence tuned so that $\beta/\log a^{-1}\to11C_g/24\pi^2$, matching $b_0=22/3$ to ten digits for $\mathrm{SU}(2)$, with counterterms that exist.
4. At fixed labels a subsequence of volumes converges by Arzelà–Ascoli from reflection positivity and its relatives, giving existence without uniqueness, as the three-root mean-field magnet illustrates.
5. Reflection positivity and reconstruction then yield a relativistic theory with a Hilbert space, but not a measure, and neither uniqueness nor a mass gap is claimed.

## One-Sentence Version

Continuum Yang–Mills is defined as a subsequential limit of lattice correlation functions of gauge-invariant local polynomials, reconstructed into a relativistic theory without any measure on connections — existence, but neither uniqueness nor a mass gap.

## What This Simplification Omits

- The introduction's companion-article map, the observables section on gauge-invariant local polynomials, the regulator section, the free-field control's momentum comparison, the explicit counterterm formula, the discussion of what the algebra supplies in full, the summary, the notation table and the further reading.

Kept: the claim with what the construction does and does not deliver; the four-failure table; the abelian escape and its role; the replacement strategy; the UV tuning with $11C_g/24\pi^2$; the counterterm existence statement and the away-from-coincidence qualification; the ten-digit $b_0$ match for $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$ with $16\pi^2$; both uniform estimates and their four sources; the Arzelà–Ascoli subsequence and the existence-without-identification reading; the mean-field magnet with every quoted number and the order-of-limits point; the three unavailable uniqueness routes; the reconstruction chain and its output; the non-recovery of the measure; the three open questions; and the $\mathrm{SU}(2)$-only caveat.
