# __The Regulator and the Subtraction of QCD: The Lattice, the Slavnov–Taylor Identity, and the Gribov Question__

----> <a href="../articles_physics_simplified/the-regulator-and-the-subtraction-of-qcd-the-lattice-the-slavnov-taylor-identity-and-the-gribov-question_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The regulator and the subtraction are the generic construction of the corpus with two additions that only
a non-abelian theory needs: the Slavnov–Taylor identity in place of the Ward identity, and a statement about what the
Gribov ambiguity does and does not spoil. This article states the four regulatory schemes, what each preserves, and
where the subtraction point sits in this category.

**Why a short article.** Because the construction is the same in every category. What is worth saying here is which
scheme respects which symmetry and why the lattice is the only one that sidesteps the ambiguity rather than managing it.

**The one-line statement.** Four regulators, four lists of preserved symmetries, and one ambiguity that the lattice
never meets.

## The Four Regulators

**Dimensional.** $d=4-2\epsilon$, with the divergences as poles in $\epsilon$ and the counterterms absorbing them. It
preserves the gauge symmetry and the Slavnov–Taylor identities, which is why it is the regulator every perturbative
number in this category is quoted in.

**The cutoff.** A hard momentum cutoff breaks the gauge symmetry explicitly and requires counterterms that are not of
the same form as the divergences. It is usable and it is not used, because the first scheme is cleaner.

**The lattice.** The compact link variables on a hypercubic lattice with the Wilson plaquette action. It preserves the
gauge symmetry exactly — the links are group elements and the Haar measure is invariant — and it breaks Lorentz
invariance to the hypercubic subgroup, which is restored in the continuum limit.

**The $\overline{\mathrm{MS}}$ subtraction.** Not a regulator but a subtraction convention: the poles plus the constant
$-\gamma_E+\ln4\pi$ are removed. It is the convention the measured $\alpha_s$ values are quoted in, and a number
quoted without it is not comparable to any other.

## What Each Preserves

| Scheme | Gauge symmetry | Lorentz | The Slavnov–Taylor identities | The Gribov ambiguity |
|---|---|---|---|---|
| Dimensional | yes | yes | yes | present, not reached perturbatively |
| Cutoff | broken | broken | broken | present |
| Lattice | yes, exactly | hypercubic only | not needed | absent: no fixing |
| $\overline{\mathrm{MS}}$ | — | — | — | — |

**The two entries that carry the section.** The dimensional scheme keeps the identities and lives with the ambiguity;
the lattice loses exact Lorentz invariance and never sees the ambiguity. There is no scheme that has all four.

## The Slavnov–Taylor Identity in Place of the Ward Identity

**What changes.** The Ward identity relates the vertex to the propagator with a derivative of the fermion inverse. In a
non-abelian theory the analogous relation involves the ghost: the divergence of a gluon amplitude equals a difference
of ghost-inserted amplitudes. It is the same statement — the longitudinal part cancels — with a more complicated
bookkeeping.

**What it protects, in this category.** The transversality of the vacuum polarisation, hence the gauge-independence of
$b_0$; the relation $Z_1/Z_3=\tilde Z_1/\tilde Z_3$, which keeps one coupling renormalising three vertices; and the
cancellation of the unphysical polarisations in every physical amplitude.

**The subtraction point.** Chosen at a spacelike momentum, with the vertex normalised by the identity above. That
choice is what makes the renormalised coupling a single number, and the scheme dependence of the result is the
statement that the number changes when the choice does.

## The Beta Function as a Residue

**The statement.** The coefficient of the counterterm, the coefficient of $\ln\mu$ in the renormalised self-energy, and
the coefficient in the running equation are one number. This identity is the reason the one-loop article can compute
$b_0$ from a divergent diagram and the scale dependence follows without a second calculation.

**Why it is a residue and not an integral.** The divergence is local, so the counterterm is a polynomial in the
momentum and its coefficients are the residues of the poles. That is what makes the beta function computable from the
short-distance part of the loops alone.

## The Gribov Question, Stated as a Question

**What the ambiguity is.** The representative condition does not cut every orbit once for large fields. The
Faddeev–Popov derivation assumed it did, so the derivation is valid inside the Gribov region.

**What it does not spoil.** Nothing perturbative. The region's boundary is at field strengths the loop expansion never
reaches, so every number in this category is unaffected.

**What it does spoil.** The claim that the gauge-fixed functional integral is the theory. The lattice's answer is to
integrate over the compact links without fixing, which is why the non-perturbative definition is the lattice's.

## Dimensional Regularisation, in Practice

**The move.** Continue the loop integrals to $d=4-2\epsilon$, where they converge, and read the divergences as poles in
$\epsilon$. The continuation is a prescription and not a limit: the theory at $d\neq4$ is not QCD, and the statement is
that the poles' coefficients are the physical ones.

**The integrals that appear.** Two are enough for the whole one-loop article:

$$
\int\frac{\mathrm d^dk}{(2\pi)^d}\frac{1}{(k^2-\Delta)^2}=\frac{i}{(4\pi)^{d/2}}\frac{\Gamma(2-d/2)}{\Gamma(2)}
\Delta^{d/2-2},
\qquad
\int\frac{\mathrm d^dk\,k_{\imath} k_{\jmath}}{(k^2-\Delta)^2}=\frac{i\,g_{\imath\jmath}}{d}\frac{\Delta^{d/2-1}}
{(4\pi)^{d/2}}\Gamma(1-d/2).
$$

The first gives $i/(4\pi)^2\,(1/\epsilon-\gamma+\ln4\pi-\ln\Delta)$ at $d=4-2\epsilon$; the second is the first times
$g_{\imath\jmath}/d$, and the $1/d$ is where the trace over the loop momentum's Lorentz index enters.

**The $1/d$ and the four dimensions.** The factor $1/d=1/(4-2\epsilon)$ expands to $\tfrac14(1+\tfrac{\epsilon}{2})$, and
the $\epsilon$ piece matters when it multiplies a pole. This is the single most common place a hand computation goes
wrong, and the check is that the final coefficient is scheme-independent.

**The chirality-operator problem.** The chirality operator $-iR_{\vec e_z}$ has no consistent definition in $d$ dimensions that preserves all its
four-dimensional properties. The 't Hooft–Veltman prescription keeps it four-dimensional and breaks the cyclicity of the
trace; the naive prescription keeps the cyclicity and breaks the anticommutation. The anomaly's coefficient is the same
in both, which is why the gauge-identity article can state it without choosing.

**Why QCD's one-loop coefficient is safe.** The three diagrams of the next article contain no chirality operator. The
coefficient $b_0$ is therefore free of the prescription's ambiguity, and this is part of why it is the category's most
quoted number.

**The finite parts.** The prescription's arbitrariness is confined to the finite pieces, which are absorbed into the
scheme. The category's predictions are scheme-independent only when expressed in terms of measured quantities, and the
article's ending states that.

## The Counterterms, Enumerated

**The four renormalisations.** The gluon's wavefunction $Z_3$, the quark's $Z_2$, the quark's mass $Z_m$, and the
coupling $Z_{g_s}$. The ghost's $Z_3^{c}$ and the vertex renormalisations $Z_1$ (quark–gluon), $Z_{1}^{3g}$
(three-gluon) and $Z_{1}^{4g}$ (four-gluon) complete the list.

**The identities that reduce the list.** The Slavnov–Taylor identities force
$\dfrac{Z_1}{Z_3}=\dfrac{Z_{1}^{3g}}{Z_3}=\dfrac{Z_{1}^{4g}}{Z_3}$ and $\dfrac{Z_1}{Z_2}=\dfrac{\tilde Z_1}{\tilde Z_3}$,
so the coupling's renormalisation is fixed by the wavefunction ones. This is the non-abelian version of the Ward
identity's $Z_1=Z_2$, and it is why the coupling runs at all orders with a single $Z_{g_s}$.

**What the identities buy.** The statement that $g_s$ renormalises the same way in every vertex, which is the
statement that there is one coupling and not four. An abelian theory has the same property through $Z_1=Z_2$; the
non-abelian case has it through the Slavnov–Taylor identities, and the ghost is what makes them hold.

**The mass renormalisation.** $Z_m$ is fixed by the quark's self-energy and is independent of the gauge at one loop in
the $\overline{\mathrm{MS}}$ scheme. Its anomalous dimension $\gamma_m$ enters the trace anomaly and the running mass,
and the trace anomaly article quotes it.

**The counterterm action.** $S_{\mathrm{t}}=-\tfrac14(Z_3-1)G^2+(Z_2-1)\bar q \mathbf{D}_{\partial} q-(Z_2Z_m-1)m\bar qq -(Z_{g_s}-1)g_s\bar q\,i\sum_{\mu}G_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}q+\dots$,
with the ellipsis the gluon's and ghost's self-interactions. The list is
finite because the theory is renormalisable, and its finiteness is the statement the regulator article is about.

**The check that the list is complete.** Every divergence in every diagram must be absorbable by one of the
counterterms. At one loop the check is the four diagrams' poles, all of which match; at two loops it is a
multi-year computation and the answer is that the list suffices.

## The Slavnov–Taylor Identity, Written

**The identity for the quark–gluon vertex.** In a general covariant gauge,
$k^{\imath}\Gamma_{a,\imath}(p,p-k)=g_sT_a\bigl[S^{-1}(p)-S^{-1}(p-k)\bigr]$ up to the ghost's contribution. The
statement is that the vertex's longitudinal part is the difference of inverse propagators, exactly as in QED, with the
extra ghost term.

**Why the extra term exists.** Because the gauge transformation's parameter is not a function but a field: the ghost
carries it, and the identity is the statement that the ghost's contribution restores what the non-abelian structure
would otherwise break. In the abelian limit the ghost decouples and the identity reduces to the Ward identity.

**The identity for the three-gluon vertex.**
$k^{\imath}\Gamma^{3g}_{\imath\jmath\rho}=g_sf_{abc}\bigl[\Pi_{\jmath\rho} (k_2)-\Pi_{\jmath\rho}(k_3)\bigr]$ with
$\Pi$ the gluon's inverse propagator. The longitudinal part of the vertex is the
difference of the transverse projections, which is why the vacuum polarisation's longitudinal part cancels.

**What the identities protect.** The transversality of the vacuum polarisation, hence the gauge-independence of the
one-loop coefficient; the equality of the couplings in different vertices, hence the existence of one $g_s$; and the
cancellation of the gauge parameter $\zeta$ in physical amplitudes.

**What they do not protect.** The gauge-fixing term's own renormalisation, which is $\zeta$-dependent and unphysical,
and the ghost's wavefunction, which is gauge-dependent. The identities relate the physical combinations and leave the
unphysical ones free.

**The check on the coefficients.** The ratio $Z_1/Z_3=1+\mathcal O(g_s^4)$ at one loop in the $\overline{\mathrm{MS}}$
scheme, which is the statement that the vertex's divergence equals the wavefunction's. The equality is the
Slavnov–Taylor identity's simplest consequence and the one-loop article's arithmetic uses it.

## Scheme Dependence, and What "the Coupling" Means

**Four schemes in use.** $\overline{\mathrm{MS}}$, which subtracts the pole plus $\gamma-\ln4\pi$; momentum
subtraction, which fixes the vertex at a spacelike point; the $V$ scheme, which fixes the static potential; and the
lattice's, which fixes a short-distance quantity.

**What changes between them.** The finite parts of the counterterms, hence the relation between $\alpha_s$ in one
scheme and another. The relation is a power series whose first term is the scheme's conversion constant, and it is
known to several orders in the schemes the category uses.

**What does not change.** The coefficient $b_0$, which is the same in every mass-independent scheme. The two-loop
coefficient is scheme-dependent only through the scheme's conversion, and the invariance of the physical predictions is
the statement that the scheme's arbitrariness cancels.

**$\Lambda$'s scheme dependence.** $\Lambda$ is defined by the one-loop solution and therefore depends on the scheme and
on the number of flavours. Quoting $\Lambda$ without both is meaningless, and the article's convention is to quote
$\Lambda_{\overline{\mathrm{MS}}}$ with the flavour number as a subscript.

**The lattice's contribution.** The lattice computes a short-distance quantity and converts it to
$\alpha_s^{\overline{\mathrm{MS}}}$ through a perturbative matching. The conversion's truncation is the dominant
uncertainty in the lattice's determination, and the category states the fact rather than hiding it.

**Why the scheme business is not a defect.** Because the theory's predictions are relations among measured quantities,
and those relations are scheme-independent. A reader who wants a number with a scheme attached should read
$\alpha_s^{\overline{\mathrm{MS}}}(M_Z)=0.1179$, which is the number the category quotes and the one the world
averages.

## The Regulator and the Axioms

**What the axioms require.** A Euclidean measure that is reflection positive, invariant under the symmetries, and
normalisable. The lattice supplies all three at finite spacing; the continuum's regulator supplies them order by order
and not as a construction.

**Where the lattice is stronger.** Reflection positivity holds exactly at finite $a$, so the lattice theory is a
quantum theory for every spacing. The continuum limit is then a statement about a sequence of theories, and its
existence is what the axioms' verification requires.

**Where the lattice is weaker.** Chiral symmetry is hard to preserve at finite spacing, and the solutions — domain wall
fermions, overlap fermions, staggered fermions with rooting — each preserve a different subset. The category states the
trade rather than pretending one is canonical.

**The Gribov question in the axioms' language.** The gauge-fixed continuum measure is not a measure on the orbit space;
it is a measure on a section. Whether the section is a fundamental domain is the question the previous article states,
and the lattice avoids it by integrating over the group rather than the algebra.

**What the regulator article therefore claims.** That the category's perturbation theory is well defined in four
schemes, that the non-perturbative definition is the lattice's, and that the two agree order by order in the regime
where both apply. The claim is the standard one and the article's honesty is in stating where it stops.

## Checks

**The pole check.** Each of the three one-loop diagrams produces a $1/\epsilon$ pole whose coefficient matches the
corresponding counterterm. The check is the counterterm list's completeness at one loop.

**The identity check.** $Z_1/Z_3=1$ at one loop in $\overline{\mathrm{MS}}$, and the same for the three-gluon and
four-gluon vertices. The check is the Slavnov–Taylor identity's simplest case.

**The $\zeta$-independence check.** The $\zeta$-dependent part of the gluon's self-energy cancels against the ghost's in
the physical combination. The check is that the coefficient $b_0$ has no $\zeta$ in it.

**The scheme check.** $b_0$ is the same in $\overline{\mathrm{MS}}$ and in momentum subtraction, and the conversion
constant between the couplings is the only difference. The check is the one-loop coefficient's scheme independence.

**The lattice check.** The Wilson action reproduces $-\tfrac14G^2$ plus $\mathcal O(a^2)$ terms, and $\beta=2N_c/g_s^2$
is the coefficient the expansion fixes. The check is dimensional.

**The flavour-threshold check.** Each quark contributes to the running only above its mass, so the effective $N_f$ is
piecewise and the thresholds are mass thresholds. The check is that the coefficient changes by $2/3$ at each threshold
and that the changes are visible in the measured $\alpha_s$'s slope.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\epsilon$ | $2-d/2$ in dimensional regularisation |
| $\overline{\mathrm{MS}}$ | modified minimal subtraction |
| $Z_3$, $Z_2$, $Z_m$, $Z_{g_s}$ | renormalisation constants |
| $Z_1$, $Z_1^{3g}$, $Z_1^{4g}$ | vertex renormalisations |
| $\gamma_m$ | mass anomalous dimension |
| $\Lambda_{\overline{\mathrm{MS}}}$ | the scale in the modified scheme |
| $a$ | lattice spacing |
| $\beta$ | $2N_c/g_s^2$ |
| $\zeta$ | gauge parameter |
| $N_f$ | effective flavour number at the scale |

## Summary

Four schemes and no scheme that preserves everything: dimensional regularisation keeps the identities and lives with
the ambiguity, the lattice keeps the symmetry exactly and loses exact Lorentz invariance, and neither is wrong. The
Slavnov–Taylor identity does the Ward identity's work with ghosts in the bookkeeping, the beta function is the residue
of a counterterm, and the Gribov ambiguity is a large-field question that perturbation theory never reaches.

## Further Reading

- [The Regulator and the Subtraction: What a Divergence Is and What Removing It Costs](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html) — the generic construction.
- [The Beta Function as the Residue of a Counterterm: Scheme Dependence and the Running Coupling](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html) — the identity in full.
- [Lattice Connection Theory and the Biquaternion Path Integral](lattice-connection-theory-and-the-biquaternion-path-integral.html) — the Wilson action and the compact links.
- [Continuum Yang–Mills Without a Measure: Correlations, Reconstruction and the Subsequential Limit](continuum-yang-mills-without-a-measure-correlations-reconstruction-and-the-subsequential-limit.html) — what the continuum limit is, and what it is not.
- [Wilson Loops in Biquaternionic Form](wilson-loops-in-biquaternionic-form.html) — the observable the lattice computes and the area law.
- [The Regulator and the Subtraction of Electrodynamics](the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html) — the same construction where the ghost is absent.
