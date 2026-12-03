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
