# __Scheme Dependence as a Field Redefinition: Which Running Couplings Survive a Change of Regulator (simplified)__

----> <a href="../articles_physics/scheme-dependence-as-a-field-redefinition-which-running-couplings-survive.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A scheme is a choice of variables. A change of regulator is a scale-dependent field redefinition, $\xi\to\xi+\epsilon F[\xi]$, and it is a change of description and not of physics. So a computed number has a testable status: if it moves under the redefinition it is a property of the calculation, and if it does not move it is a property of the theory. Applied to the corpus, the test puts the residues — $1/(8\pi^{2})$, $b_{0}$, $b_{1}$ — the signs of the beta functions and the existence of fixed points on the physical side, and the value of the Wilsonian action at a scale, the coefficients of a fixed-order derivative expansion, and the numerical cutoff on the other.

## The Load-Bearing Ideas

### 1. The identification, and why it is exact

The Wilsonian effective action is not a function of "the field" but of a field defined by a procedure: a cutoff, a subtraction, a normalisation of the kinetic term. Change the procedure and the field changes,

$$
\xi\longmapsto\xi'=\xi+\epsilon\,F[\xi],
$$

with $F$ local and carrying the field's quantum numbers. Two actions related by such a redefinition have the same S-matrix and the same correlation functions of the redefined field, so they are two descriptions of one theory. In the quantum case the redefinition is scale-dependent — one map at each scale — which is why it moves the beta functions and not only the couplings.

### 2. The test, in four steps

1. Choose the number, with the regulator named.
2. Write the most general local redefinition compatible with the symmetries, to the order at which the number was computed.
3. Apply it and recompute.
4. Read the answer: invariant means physical, moved means a scheme constant.

The test is never vacuous, because every scheme supplies the family "identity plus a local operator of the right dimension", and it is never complete, because it can only fail to find a redefinition that moves the number. A number that survives every redefinition one can write down to the order computed is physical *at that order*, and that qualification is the whole practical difficulty.

### 3. One scheme is enough for the test; two are needed for a check

The test needs a family of redefinitions, and one regulator supplies it, so the test is never blocked. What one regulator cannot supply is an *independent* evaluation. The corpus has exactly two regulators — the sharp momentum shell, which imposes a bound on a central scalar and breaks local invariance, and dimensional regularisation, which continues the loop measure and preserves it — and they share no computational step. Their one agreement is on the coefficient of the logarithm:

$$
I_{>}(0)=\frac{1}{8\pi^{2}}\log b+O\!\left(\frac{m_{0}^{2}}{\Lambda^{2}}\right)
\qquad\text{and}\qquad
\int\!\frac{d^{d}k}{(2\pi)^{d}}\frac{1}{(k^{2})^{2}}=\frac{1}{8\pi^{2}}\cdot\frac{1}{\epsilon}+O(\epsilon^{0}).
$$

That agreement is the corpus's evidence that $1/(8\pi^{2})$ is physical, and it is the only such comparison the corpus has.

### 4. The verdicts

| quantity | survives? | why |
|---|---|---|
| $1/(8\pi^{2})$, the coefficient of the logarithm | yes | both regulators give it |
| $b_{0}$, $b_{1}$ | yes | residues of the same short-distance physics; $b_{1}$ in a mass-independent scheme |
| the signs of $\beta_{\varpi_{\mathrm{cpl}}}$, $\beta_{e}$, $\beta_{g}$ | yes | a sign is a statement about the approach to a fixed point |
| existence of the Wilson–Fisher and Banks–Zaks fixed points | yes | geometry of the flow, not a coefficient |
| the value of the Wilsonian action at a scale | no | it is what the redefinition acts on first |
| a coefficient of a fixed-order derivative expansion | no, unless $\Lambda$ is physical | the expansion and the removal of the cutoff do not commute |
| the numerical value of $\Lambda$, or of $\mu$ | no | parameters of the parametrisation |

The pattern: what survives is attached to a dimensionless ratio or a sign, and what does not is attached to a scale. The filter separates dimensionless physics from dimensional bookkeeping, which is the reason [the regulator article](../articles_physics/the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html) is right to insist that a number is quoted with its regulator's name attached: the name tells the reader which kind of number it is.

### 5. Why the cutoff is not physical, and when it becomes so

A redefinition with a scale-dependent coefficient changes which modes are called high and which low, so it moves the surface at which the cut is made. No experiment can therefore report a value of $\Lambda$. The cutoff becomes physical when something physical sits at it — a state of known mass — which is why the hierarchy article may speak of a cutoff at $M_{\mathrm{Pl}}$ and this article may not speak of a cutoff in general. The Planck scale is a threshold with a state behind it; an arbitrary $\Lambda$ is not.

### 6. Truncation adds a second layer

An exact flow has no scheme dependence, because it is equivalent to the functional integral; a truncated one does, because its error is scheme-dependent. The two limits — taking the derivative expansion to high order and removing the cutoff — do not commute, so a coefficient read at finite order is scheme-dependent unless the cutoff is physical. The corpus computes at one loop and at two, where the residue is unambiguous and the non-commutation does not bite; that is a consequence of its truncations being shallow rather than of its having solved the problem.

### 7. The filter on states

A field redefinition does not touch the channel structure: the step stays completely positive and trace preserving, and relative entropy stays monotone under it. What changes with the scheme is the map, not the monotonicity. So quantities computed from a state are scheme-independent when the reference state is consistently redefined, while quantities computed from the action's coefficients are scheme-independent only when they are residues or signs. That is the sharpest form of the filter available here, and it is why [the companion article](../articles_physics/wilsonian-blocking-as-a-quantum-channel-fixed-points-are-isometries-and-entropy-is-not-monotone-in-scale.html) and this one are one argument: the state's monotone is invariant, the action's coefficients are not.

## What the Article Does Not Claim

- That two regulators constitute a survey. They constitute one change of variables and one independent check, and the article says so.
- That a number which survives the test is proved physical. The test can fail to find a redefinition, and it cannot exhaust the family.
- That the framework supplies the field redefinition, the S-matrix's invariance, or the equivalence of actions. All three are standard field theory, transcribed.
- That the tuning of the hierarchy article is a convention. A derivative of a matching function is invariant under reparametrisation, which is why that article's number survives the objection this article states.

## Five-Sentence Summary

A scheme is a choice of variables, and a change of regulator is a scale-dependent field redefinition $\xi\to\xi+\epsilon F[\xi]$, so any computed number can be tested by asking whether it moves. The test has four steps and is never vacuous and never complete. Applied to the corpus, it separates the residues $1/(8\pi^{2})$, $b_{0}$ and $b_{1}$, the signs of the beta functions and the existence of fixed points, which survive, from the value of the action at a scale, the coefficients of a fixed-order derivative expansion and the numerical cutoff, which do not. The cutoff becomes physical only where a state sits, which is why a cutoff at $M_{\mathrm{Pl}}$ is a different object from a cutoff in general. And a field redefinition does not touch the channel structure, so the state's relative-entropy monotone survives every change of scheme while the action's coefficients do not.

## One-Sentence Version

A change of regulator is a field redefinition, so the numbers that survive it — residues, coefficients of logarithms, signs, and the existence of fixed points — are physical, and the numbers that do not — the action at a scale, fixed-order expansion coefficients, and the cutoff itself — are bookkeeping.

## What This Simplification Omits

- The discussion of why a beta function moves under a change of field normalisation while a fixed point does not, and the reading of the exact flow as scheme-free before truncation.
- The full statement of the invariance criterion and its use in the hierarchy article, beyond the one sentence retained.
- The open questions on a third scheme, the most general redefinition to dimension six, scheme mixing between the two sectors, and a state-based scheme-independent quantity.

Kept: the identification of a scheme with a field redefinition; the four-step test; the distinction between one scheme for the test and two for a check; the two-regulator agreement on $1/(8\pi^{2})$; the table of verdicts with its dimensionless-against-scale pattern; the cutoff's physical status; truncation and the two limits; and the state's filter.
