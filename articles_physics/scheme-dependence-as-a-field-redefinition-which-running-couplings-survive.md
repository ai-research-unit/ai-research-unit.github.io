# __Scheme Dependence as a Field Redefinition: Which Running Couplings Survive a Change of Regulator__

----> <a href="../articles_physics_simplified/scheme-dependence-as-a-field-redefinition-which-running-couplings-survive_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A scheme is a choice of variables. This article states that identification precisely, derives from it a test for whether a computed quantity is physical, and applies the test to the numbers the corpus already quotes. The corpus has a rule — [the regulator article](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html) says that a number is quoted with its regulator's name attached — and the rule has never been given a justification. The justification is the subject here: a quantity that survives a change of regulator is a quantity of the theory, and a quantity that does not is a quantity of the calculation.

The finding is stated at the outset, in the shape the parents use.

- **What the algebra supplies.** Nothing that is specific to a change of scheme, and that is the honest starting point. Field redefinitions, the invariance of the S-matrix, and the equivalence of actions differing by a total derivative or by an equation-of-motion term are standard field theory. What the corpus supplies is a vocabulary in which the redefinition is a change of the element that represents a field, and a set of two regulators that agree on exactly one number.
- **What the framework adds.** A discipline. The corpus computes the same quantity twice, with a sharp shell and with dimensional regularisation, and the agreement of the two is treated in [the renormalization-group article](the-renormalization-group-in-biquaternionic-form.html) as a check on the regulator rather than as a result. This article says what that agreement is evidence *for*: it is evidence that the coefficient agrees with itself across one change of variables, and one change is a weak test that is nevertheless the only test the corpus can mount.
- **The gap, left visible.** The corpus has no third scheme, no lattice, and no non-perturbative regulator, so the family of variables it can vary is small. The test below is therefore sharp in principle and thin in practice, and the article says so rather than presenting two schemes as a survey.

## A Change of Regulator Is a Change of Variables

**The statement.** The Wilsonian effective action at scale $\Lambda$ is not a function of "the field". It is a function of a field that has been defined by a particular procedure: a particular cutoff, a particular subtraction, and a particular normalisation of the kinetic term. Change the procedure and the field changes,

$$
\xi \longmapsto \xi' = \xi + \epsilon\,F[\xi],
$$

with $F$ local and of the same quantum numbers as $\xi$, and the action changes with it. Two effective actions related by such a redefinition describe the same theory, because every correlation function of the redefined field computed from the redefined action reproduces the original correlation function of the original field.

**The consequence is a filter.** A quantity computed in a scheme is a number. If the number changes when the field is redefined, it is a property of the scheme; if it does not, it is a property of the theory. There is no third possibility, and the filter needs no assumption about which scheme is preferred.

**The filter is the classical one in a new place.** In classical field theory the same statement is familiar: an action and the action obtained from it by the substitution $\xi\to\xi+\epsilon F[\xi]$ have the same S-matrix, and the difference between them is a term proportional to the equations of motion plus a total derivative. The quantum statement is the same statement applied to the effective action, with the additional content that the field redefinition is now scale-dependent: the redefinition that relates two schemes is not one map but a one-parameter family of maps, one at each scale.

**This is why the running is not a property of the theory.** The beta functions are coefficients of the flow of the couplings under a change of scale, and the couplings are coefficients in a particular field's action. A change of the field's normalisation changes the couplings at every scale, so it changes the beta functions. What does not change is the statement that the theory has a fixed point, or the sign of the approach to it, or the coefficient of a logarithm that both schemes compute.

## The Test, Stated

The procedure has four steps and no free parameters.

1. **Choose the quantity.** A number the corpus quotes, with the regulator named.
2. **Write the most general field redefinition compatible with the symmetries**, to the order at which the quantity is computed. Local, with the quantum numbers of the field, with coefficients that may depend on the scale.
3. **Apply it** and recompute the quantity. This is a change of variables in a functional integral, so it is exact; at the order computed it is a finite computation.
4. **Read the answer.** Invariant: the quantity is physical. Changed: the quantity is a scheme constant, and the article that quotes it must say so.

**The test is never vacuous and it is never complete.** Any scheme supplies a family of field redefinitions — the identity plus a local operator of the right dimension — so the test can always be run. What it cannot do is prove that a quantity is physical; it can only fail to find a redefinition that moves it. A quantity that survives every redefinition one can write down to the order computed is physical *at that order*, and the qualification is the whole of the practical difficulty.

**The invariance criterion, in the form the corpus needs.** Two descriptions of a theory are the same theory when they are related by a transformation that leaves the observable content fixed, and the observable content is the set of correlation functions of the fields, or equivalently the S-matrix. A reparametrisation of the space of couplings is such a transformation. So "the coupling is tuned" can be a statement about a specific parametrisation, and "the theory has a large derivative of the matching function with respect to the high-scale mass" cannot, because the derivative is defined without a choice of parametrisation. That distinction is used in [the hierarchy article](the-hierarchy-problem-and-naturalness.html) and this section is its source.

## The Minimum Number of Schemes

**One scheme is enough for the test and not enough for a check.** A single regulator supplies the family of redefinitions the test needs, so the test is not blocked by having one. What one regulator cannot supply is an *independent* evaluation: applying the test within a scheme tells one which quantities are scheme-independent, and it does not tell one whether the computation was done correctly.

**Two regulators give a check, and the corpus has exactly two.** The sharp momentum shell and dimensional regularisation are structurally different: one imposes a bound on a central scalar and breaks local invariance, the other continues the loop measure to $d=4-\epsilon$ and preserves it. When they agree on a number, the agreement is evidence that the number is not an artefact of either. When they disagree, one of them has been misapplied.

**The corpus's one worked comparison is the coefficient of the logarithm.** The shell integration gives

$$
I_>(0) = \frac{1}{8\pi^2}\log b + O\!\left(\frac{m_0^2}{\Lambda^2}\right),
$$

and the massless bubble in $d=4-\epsilon$ gives

$$
\int\!\frac{d^dk}{(2\pi)^d}\frac{1}{(k^2)^2} = \frac{1}{8\pi^2}\cdot\frac{1}{\epsilon} + O(\epsilon^0).
$$

The two computations share no step: one is an integral over a shell of a regulated four-dimensional momentum, the other a pole in a continued dimension. They agree on $1/(8\pi^2)$, and that agreement is the corpus's evidence that the coefficient is physical. It is the only such comparison in the corpus, and it deserves to be called what it is.

## What Survives the Corpus's Own Comparison

The verdicts below are not new computations. They are the four-step test applied to numbers the corpus already has, and each verdict can be checked against the article that computes the number.

| quantity | survives a change of regulator? | where it is computed | why |
|---|---|---|---|
| the coefficient $1/(8\pi^2)$ of the logarithm | yes | RG article, both regulators | both schemes give it; it is the residue of the same short-distance physics |
| $b_0$, the one-loop coefficient | yes | [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) | a one-loop coefficient is the residue of a triangle and carries no scheme constant |
| $b_1$, the two-loop coefficient | yes, in a mass-independent scheme | the same article | the statement is scheme-dependent in a mass-dependent scheme and invariant in a mass-independent one |
| the signs of $\beta_{\varpi_{\mathrm{cpl}}}$, $\beta_e$, $\beta_g$ | yes | RG article | a sign is a statement about the approach to a fixed point, and fixed points are invariant |
| the existence of the Wilson–Fisher and Banks–Zaks fixed points | yes | RG article | existence is a property of the flow's geometry, not of a coefficient |
| the value of the Wilsonian action at a scale | no | — | it is the quantity the redefinition acts on first |
| any coefficient read from a derivative expansion at fixed order | no, unless the cutoff is physical | — | the expansion and the removal of the cutoff do not commute |
| the numerical value of $\Lambda$ | no | — | the cutoff is a parameter of the parametrisation |
| the numerical value of $\mu$ in a dimensional scheme | no | — | the subtraction point is a choice of where the constant is fixed |

**The pattern is worth naming.** The quantities that survive are the ones attached to a *dimensionless ratio* or to a *sign*: a residue, a coefficient of a logarithm, a sign, an existence statement. The quantities that do not survive are the ones attached to a *scale*: the value of an action at a scale, a coefficient of a fixed-order expansion, the cutoff itself. The filter separates dimensionless physics from dimensional bookkeeping, which is what one should expect, and the corpus's numbers fall on the right sides of the line.

## Why the Cutoff Does Not Survive, and Why That Is Not a Problem

**The cutoff is a parameter of the parametrisation.** A change of field definition with a scale-dependent coefficient changes which modes are called "high" and which are called "low", so it changes the surface at which the cut is made. That is a change of the description and not of the physics, and no experiment can report a value of $\Lambda$.

**A cutoff becomes physical only when something physical sits at it.** If a state of known mass exists at a scale, then a cutoff at that scale is a cutoff at the mass of a state, and a change of field definition cannot move the state. That is why the corpus's hierarchy article can speak of a cutoff at $M_{\mathrm{Pl}}$ as physical while this article says that a cutoff is a scheme parameter: the Planck scale is a threshold with a state behind it, and an arbitrary $\Lambda$ is not.

**This is also why the empty intersection of the regulator table is not a crisis.** The four regulators preserve different things, and the quantities that survive all four are exactly the ones the table's fourth column does not touch. The regulator article's rule — a number is quoted with its regulator's name attached — is the operational form of the filter, and the table above is the reason the rule is worth obeying: the reader can tell from the name whether the number is one of the surviving kind or one of the bookkeeping kind.

## Truncation and the Non-Commuting Limit

**An exact flow has no scheme dependence; a truncated one does.** The exact renormalization-group equation is equivalent to the functional integral, so a change of regulator changes the equation and not the solution. Truncate the equation — keep a finite set of operators, or a finite order of the derivative expansion — and the solution is no longer the exact one, so the truncation's error is now scheme-dependent. The scheme dependence of a truncated result is therefore not a property of the theory; it is a measure of what the truncation left out.

**The two limits do not commute.** Taking the derivative expansion to high order and then removing the cutoff is not the same as removing the cutoff and then expanding. The reason is that the expansion's coefficients are functions of the cutoff, and a coefficient that vanishes in one order of the limits need not vanish in the other. The practical consequence is that a number read from a truncated derivative expansion at finite order is scheme-dependent unless the cutoff is physical, which is the verdict already entered in the table.

**Where the corpus stands relative to this.** The corpus works at one loop, which is the first order at which the question can be asked and the order at which the answer is unambiguous: a one-loop coefficient is a residue, and residues survive. The corpus's two-loop statements — the two-loop coefficient $b_1$ and the Banks–Zaks fixed point — are quoted in a mass-independent scheme and are marked as such. Nothing in the corpus is computed at an order where the non-commutation of the limits would bite, and that is a consequence of the corpus's truncations being shallow rather than of its having avoided the problem.

## What a Change of Scheme Does Not Change: the State

**A field redefinition does not touch the state's information.** The channel structure of [the Wilsonian-step article](wilsonian-blocking-as-a-quantum-channel-fixed-points-are-isometries-and-entropy-is-not-monotone-in-scale.html) survives every change of regulator, because the data-processing inequality holds for every channel and the reduction is a channel in every scheme. What changes with the scheme is the *map* — the unitary part, the cut, the normalisation — and what does not change is the monotonicity of relative entropy under it.

**That is the sharpest form of the filter available to this corpus.** A quantity computed from the state is scheme-independent if it is a relative entropy against a state that is itself redefined consistently; a quantity computed from the action's coefficients is scheme-independent only if it is a residue or a sign. The two classes are different, and the second is where most of the corpus's numbers live.

**And it is why the two halves of this batch are one argument.** The channel article says what the RG step does to a state; this article says what a change of scheme does to a number. The state's monotone is invariant under the change; the number's is not, unless it is a residue. Neither statement needs the other, and together they say that the corpus's numbers should be trusted in proportion to how dimensionless they are.

## What the Algebra Supplies and What It Does Not

**Supplied.**

- **The representation of the field.** A field is an element of a module over $\mathbb{B}$, so a redefinition is a change of the element that represents it — $\tilde{Ξ}\to\tilde{Ξ}+\epsilon\tilde{F}$ with $\tilde F$ in the same module. The framework's vocabulary makes the statement grammatical; it does not make it true or false.
- **The two regulators.** The central cutoff and the dimensional continuation, with the sharp-shell computation and the $1/\epsilon$ pole that agree.
- **The invariance criterion's objects.** Correlation functions of module-valued fields and the S-matrix of [the S-matrix article](the-s-matrix-in-biquaternionic-form.html) are the observables the filter is defined against.

**Not supplied.**

- **A third scheme.** No lattice, no zeta-function comparison, no non-perturbative regulator. The filter is therefore run over one change of variables, and one change is a weak test.
- **A physical cutoff.** The corpus has no state at a known mass that could make a cutoff physical, so the surviving-kind analysis at a threshold is imported from the Standard Model.
- **The general field redefinition.** No article writes down the most general redefinition compatible with the framework's symmetries, so the test is applied only to the redefinitions the standard literature supplies.

**What is interpretation.** That a scheme is a choice of variables is not an interpretation; it is a theorem. That the corpus's two regulators constitute a check is an interpretation of what the corpus has, and the article states it as one.

## Open Questions

1. **A third scheme.** Would a zeta-function or a lattice evaluation of $1/(8\pi^2)$ add anything to the two-regulator agreement? The determinant article supplies the zeta-function machinery and no computation of the bubble.

2. **The general redefinition.** What is the most general local field redefinition compatible with the framework's central phase and with the two sectors, to operator dimension six? Without it, the test's fourth step is only as complete as the literature's list.

3. **Scheme dependence and the two sectors.** If the material and informational sectors could be renormalised differently, a change of scheme that mixes them would be allowed, and the filter would have a larger family to run over. The question is the same one that [the renormalization-group article](the-renormalization-group-in-biquaternionic-form.html) leaves open as sector-sensitive scales.

4. **The state's filter.** Is there a quantity computed from a state — a relative entropy, a Rényi divergence — that the corpus could compute and that would be scheme-independent by the argument of §*What a Change of Scheme Does Not Change: the State*? That would be a physical number of a different kind from the corpus's residues.

5. **Empirical content.** As everywhere, whether any of this distinguishes the framework from standard field theory. The filter is standard; the two regulators are standard; the corpus's contribution is the discipline of applying them.

## Summary

A scheme is a choice of variables, and a change of regulator is a scale-dependent field redefinition, $\xi\to\xi+\epsilon F[\xi]$. A quantity that changes under the redefinition is a scheme constant; a quantity that does not is physical. The test has four steps — choose the number, write the most general redefinition, apply it, read the answer — and it is never vacuous and never complete.

Applied to the corpus, the filter separates two classes. **What survives** is the coefficient $1/(8\pi^2)$ of the logarithm, obtained identically from the sharp shell, $I_>(0)=\frac{1}{8\pi^2}\log b$, and from the dimensional pole, $\frac{1}{8\pi^2}\cdot\frac{1}{\epsilon}$; the one- and two-loop coefficients $b_0$ and $b_1$; the signs of the three beta functions; and the existence of the Wilson–Fisher and Banks–Zaks fixed points. **What does not survive** is the value of the Wilsonian action at a scale, any coefficient of a derivative expansion at fixed order unless the cutoff is physical, and the numerical value of the cutoff — because the cutoff is a parameter of the parametrisation, and it becomes physical only when a state sits at it.

Two regulators are enough for a check and not for a survey: the corpus's agreement on $1/(8\pi^2)$ is one change of variables and the only one it can mount, and the article calls it what it is. The truncation adds a second layer — an exact flow has no scheme dependence and a truncated one does, and the derivative expansion and the removal of the cutoff do not commute — but the corpus computes at one loop and at two, where the residue is unambiguous and the non-commutation does not bite.

The sharpest statement is the one about the state: a field redefinition does not touch the channel structure, so the monotonicity of relative entropy survives every change of scheme while the coefficients of the action do not. The corpus's numbers should therefore be trusted in proportion to how dimensionless they are, and quoted with their regulator's name attached, which is the rule [the regulator article](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html) already states and this article is the reason for.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\xi$, $\tilde{Ξ}$ | The field and its biquaternionic representative |
| $\xi\to\xi+\epsilon F[\xi]$ | A local field redefinition; the change of variables the test uses |
| $\Lambda$ | Cutoff; a parameter of the parametrisation, physical only at a threshold |
| $\mu$ | Renormalisation or subtraction point; a scheme parameter |
| $I_>(0)$ | The shell integral; $\frac{1}{8\pi^2}\log b$ at one loop |
| $1/(8\pi^2)$ | The residue both regulators agree on; the corpus's one surviving coefficient |
| $b_0$, $b_1$ | One- and two-loop coefficients; scheme-independent in a mass-independent scheme |
| $\epsilon=4-d$ | Dimensional-regularisation parameter |
| $\beta_i$ | Beta functions; not invariant, and their signs are |
| Truncation | A finite set of operators, or a finite order of the derivative expansion |

## Further Reading

- J. C. Collins, *Renormalization* (Cambridge, 1984), for the equivalence of actions under field redefinitions and the invariance of the S-matrix.
- R. Haag, *Local Quantum Physics* (Springer, 1996), for the reconstruction of the theory from its correlation functions, which is what makes the redefinition a change of description.
- J. Polchinski, "Renormalization and effective Lagrangians," *Nuclear Physics B* **231** (1984) 269–295, for the exact flow with an arbitrary cutoff and the sense in which two cutoffs give two actions.
- C. Wetterich, "Exact evolution equation for the effective potential," *Physics Letters B* **301** (1993) 90–94, for the flow whose regulator is an explicit function.
- T. R. Morris, "Elements of the continuous renormalization group," *Progress of Theoretical Physics Supplement* **131** (1998) 395–414, for the derivative expansion and the scheme dependence of its coefficients.
- J. M. Pawlowski, "Aspects of the functional renormalisation group," *Annals of Physics* **322** (2007) 2831–2915, for the treatment of truncations and the modified identities.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 2 (Cambridge, 1996), for scheme dependence and the running of the couplings.
- Companion articles: [The Regulator and the Subtraction](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html); [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html); [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html); [Wilsonian Blocking as a Quantum Channel](wilsonian-blocking-as-a-quantum-channel-fixed-points-are-isometries-and-entropy-is-not-monotone-in-scale.html); [The Hierarchy Problem and Naturalness](the-hierarchy-problem-and-naturalness.html); [The S-Matrix in Biquaternionic Form](the-s-matrix-in-biquaternionic-form.html).
