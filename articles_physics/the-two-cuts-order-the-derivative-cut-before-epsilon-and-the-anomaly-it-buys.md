# __The Two Cuts' Order: $p/\Lambda$ Before $\varepsilon_{\mathrm{cls}}$ and the Anomaly It Buys__

----> <a href="../articles_physics_simplified/the-two-cuts-order-the-derivative-cut-before-epsilon-and-the-anomaly-it-buys_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *Regulator and the Subtraction* slot of the low-energy corner, and its question is the
order of the two operations. The corner takes $p/\Lambda\to0$ and then does its loops; the two operations do not
commute. The loop cut is written $\varepsilon_{\mathrm{cls}}\to0$ throughout, with $\varepsilon_{\mathrm{cls}}\equiv\frac{h/(2\pi)}{S}$ the action of the loop in units of the quantum and $S$ that action; the bounded scalar $\varepsilon_{\mathrm{cls}}$ is not the four-index symbol $\varepsilon_{\mu\nu\rho\sigma}$ that the standing paragraph uses for the antisymmetric tensor. The article asks which order is correct, and what the wrong order buys.

**The claim.** The derivative cut must be taken before the loop cut. Taken in that order the tower's coefficients
are the matched ones — the Pauli coefficient $a_e=\alpha/2\pi=1.1614\times10^{-3}$ and the anomaly's
$e^{2}/4\pi^{2}$ — and $\varepsilon_{\mathrm{cls}}\to0$ afterwards deletes the loop's dynamics but not the numbers, which survive as
matched coefficients. Taken in the reverse order the loop is gone before it is ever cut, the anomaly is zero, and
there is nothing to return to; the difference between the two answers is the whole anomalous moment.

**The answer.**

$$
\boxed{\;
\frac{p}{\Lambda}\to0\ \text{then}\ \varepsilon_{\mathrm{cls}}\to0:\ \ \
a_e=\frac{\alpha}{2\pi}=1.1614\times10^{-3},
\quad
\partial_\mu j^{\mu}_{5}=\frac{e^{2}}{4\pi^{2}}F\tilde F
\qquad\text{the matched numbers},
\;}
$$
$$
\boxed{\;
\varepsilon_{\mathrm{cls}}\to0\ \text{then}\ \frac{p}{\Lambda}\to0:\ \ \
a_e=0,
\quad
\partial_\mu j^{\mu}_{5}=0
\qquad\text{the classical answer, with nothing to return to},
\;}
$$

**What this article is not.** It is not the anomaly's derivation, which the relativistic article carries; it is not
the matching's calculation, which is the next article's; and it is not a claim that the anomaly is an artefact. It is
the order of the two cuts, and the anomaly that the order buys or manufactures.

**Standing.** The cutoff is $\Lambda=m_e$, the derivative expansion's parameter is $p/m_e$, and the anomaly's
coefficient is $e^{2}/4\pi^{2}=\alpha/\pi=2.32\times10^{-3}$ in the normalisation of the corner-2 article, where
$F\tilde F=\tfrac14\varepsilon_{\mu\nu\rho\sigma}F^{\mu\nu}F^{\rho\sigma}$. The regulator's coefficient
$c_{\mathrm{reg}}$ is zero for a symmetry-preserving regulator and non-zero for a hard cutoff.

## The Regulator and the Subtraction

The two cuts are the derivative expansion and the deletion of the loop, and their order is a choice with
consequences.

**The derivative cut.** Replacing the full theory by its local operators at order $(p/\Lambda)^{n}$ is a truncation
of the momentum dependence. The truncation preserves every symmetry that the full theory has, because each operator
is built from the full theory's fields and symmetries.

**The loop cut.** The loop cut is $\varepsilon_{\mathrm{cls}}\to0$: the closed fermion line is removed, and with it the triangle that
supplies both $a_e$ and the anomaly's coefficient. The cut is exact — it removes a whole class of diagrams and not
a correction — which is why the ordered pair $(\frac{p}{\Lambda}\to0,\ \varepsilon_{\mathrm{cls}}\to0)$ and its reverse give
two different theories and not two truncations of one. Where the loop is computed before the cut, rather than
merely deleted, its regulator enters: a regulator that preserves the symmetry gives the same anomaly as the full
theory, and a regulator that breaks it gives an extra term, because the would-be anomalous Ward identity is
violated by the regulator itself.

**The two answers.** Taking the derivative cut first, the Pauli term and the $F\tilde F$ term are already in the
operator list when the loop is deleted; their coefficients were matched while the antiparticle still existed at
$\Lambda=m_e$, so $\varepsilon_{\mathrm{cls}}\to0$ leaves $a_e=\alpha/2\pi$ and $e^{2}/4\pi^{2}$ behind as numbers. Taking the loop cut
first, the coefficient of $F\tilde F$ is zero in the classical theory, $a_e$ is zero, and the derivative cut that
follows has nothing to match them against: the numbers cannot be recovered, because the classical theory has no
process that fixes them. The difference between the two answers is $\alpha/\pi=2.32\times10^{-3}$ for the moment
and $e^{2}/4\pi^{2}$ for the anomaly — the whole content of the loop, bought by the order.

**Why the order matters.** If the derivative cut is taken first, the coefficients are matched while the loop is
still present — the matching compares the full theory at $\Lambda$ with the truncated one — and the loop cut then
removes the loop from a theory that already carries the numbers. If the loop cut is taken first, the coefficients
are matched against a theory that has no loop, so the matching returns zero for every coefficient the loop had
produced. Where a regulated loop is computed before the cut, the regulator's symmetry breaking is the full
theory's, and the derivative cut cannot afterwards remove the spurious term, because the term is a local operator
of the same dimension as the ones the list carries.

**The anomaly's status.** The anomaly is exact and regulator-independent when the regulator preserves the symmetry.
The article's claim is therefore not that the order changes the anomaly's true value in a consistent scheme; it is
that the wrong order either deletes the number (no loop, no coefficient to match) or manufactures an extra term the
right order never produces (a symmetry-breaking regulator acting before the cut).

**The bought term's size.** Where a loop is computed with a hard cutoff before the derivative cut, the spurious
term's coefficient $c_{\mathrm{reg}}$ is of order one times $e^{2}/4\pi^{2}$: it is not small, and it is not the
theory's. That artefact is a second and separate consequence of the wrong order; the first is the loss of the
numbers above. The article states the size because the term is a
first-order error and not a correction.

**The subtraction's place.** The matching at $\Lambda$ removes the regulator's term if it is done after the
derivative cut, because the matching fixes the coefficients by comparing the two theories' $S$-matrices, and the
regulator's term is not in either. The article states the place because the matching is the order's enforcement.

## The Gauge Promotion, the Anomaly and the Axioms

The anomaly is the corner's one exact number, and the order decides whether it is bought or lost.

**The exact anomaly.** The vector current's Ward identity and the axial current's anomaly are the full theory's. The
anomaly's coefficient is $e^{2}/4\pi^{2}$, and the coefficient is exact by Adler–Bardeen.

**The regulator's anomaly.** A hard cutoff breaks the gauge invariance at the cutoff scale, and the breaking
produces a term proportional to $F\tilde F$ whose coefficient depends on the cutoff's details. The term is the
regulator's, and it cancels against the regulator's other artefacts only if the regulator is used consistently.

**The order's enforcement.** Taking the derivative cut first means the regulator never acts on the full theory's
high-momentum modes; it acts on the truncated theory's, and the truncation's symmetries are the full theory's. The
anomaly is then the matched one, and no regulator term appears.

**The axiom the order protects.** The axiom is the gauge current's conservation, and the order protects it by
keeping the regulator away from the modes where it would break it. The article states the protection because it is
the order's purpose.

**The corner's bookkeeping.** The corner's coefficients are the matched ones, and the anomaly is carried as the
exact number of the corner-2 article. The order's statement is the reason the carrying is legitimate.

## The Effective Theory

The effective theory's construction is the derivative cut, and the loops are its corrections.

**The construction's order.** The operator list is built first, at each order in $p/\Lambda$; the coefficients are
matched second; the loops of the listed operators are computed third. The order is the standard one, and the article
states it because the reverse order is a common error.

**The loops' role.** The loops of the effective theory are the corrections to the matched coefficients, and they are
computed with the effective theory's regulator. The regulator's symmetry is the effective theory's, and the
effective theory's symmetry is the full theory's, so no spurious anomaly appears.

**The matching's position.** The matching is between the full theory's $S$-matrix and the effective theory's, at
momenta of order $\Lambda$. The matching's subtraction is the coefficients' definition, and it is done after the
derivative cut by construction.

**The effective theory's anomaly.** The effective theory's anomaly is the matched one, and its coefficient is the
full theory's. The article's claim is that the order is what makes the two coincide, the reverse order is what
leaves the coefficient at zero, and a regulated loop taken before the cut is what makes them differ by the
regulator's term.

**The check.** The effective theory's anomaly's coefficient equals the full theory's, and the equality is the check
that the order was right. A non-zero $c_{\mathrm{reg}}$ in the check is the signal of the wrong order.

## The Applications

The order is applied in every effective-theory calculation.

**The Euler–Heisenberg coefficients.** The four-photon coefficients are matched after the derivative cut, and their
loops are the effective theory's. The application is the corner's, and the anomaly does not appear in it.

**The axial anomaly's low-energy realisation.** The anomaly's coefficient in the low-energy theory is the matched
one, and the order is what makes the realisation exact. The application is the anomaly's, and it is the corner-2
statement in the low-energy language.

**The regulator's choice.** Dimensional regularisation preserves the gauge symmetry and gives $c_{\mathrm{reg}}=0$;
a hard cutoff gives $c_{\mathrm{reg}}\neq0$ unless the cutoff is gauged. The application is the regulator's, and the
order makes the choice safe.

**The error's diagnosis.** A calculation with a spurious $F\tilde F$ term is diagnosed by its coefficient's
dependence on the cutoff's details. The application is the diagnosis, and the article states it because the
diagnosis is the order's test.

**The two cuts' composition.** On-shell schemes compose the two cuts differently from off-shell ones, and the
composition's order is the scheme's. The application is the composition, and the article states it because the
corner's bookkeeping is on-shell.

## The Matching

**What the derivative cut's matching does.** It equates the full theory's amplitude with the truncated one at
$p\sim\Lambda$, order by order in $p/\Lambda$, and it fixes every coefficient including the anomalous ones. The
matching is where the loop's numbers are read before the loop is removed.

**The matching's output at order zero.** $a_e=\alpha/2\pi$ and the anomaly $e^{2}/4\pi^{2}$ enter the coefficient
list, and they enter as exact numbers because the one-loop coefficient is exact. The matching's output is therefore
finite and complete, and the loop cut that follows has nothing to change.

**The matching in the reverse order.** With the loop cut first, the full theory's amplitude already has the loop
deleted, so the matching's left side and right side are both classical and the difference is zero. The matching
returns zero for every anomalous coefficient, and no later step can restore it.

**The matching's scale.** The matching is performed at $\Lambda=m_e$, the scale of the lightest omitted state, and
the coefficients' logs are logs of the ratio of $\Lambda$ to the matrix element's scale. The scale choice is
therefore part of the order's statement and not an independent convention.

## Neighbouring Objects, Deformations and Branches Not Taken

**The deformation that reverses the cuts.** Reversing them gives a classical theory with no anomalous coefficient and
no anomaly, and the deformation is exact rather than approximate: the reverse order loses both numbers entirely. The
deformation is the article's contrast case and the reason the order is a claim rather than a convention.

**The deformation that adds a regulator.** Inserting a Pauli–Villars regulator between the cuts restores the anomaly's
coefficient and adds the regulator's own term, whose coefficient is $c_{\mathrm{reg}}$. The deformation shows that
the order's protection is a statement about the regulator's placement, and not about the regulator's existence.

**The branch with a chiral fermion.** A single chiral fermion's triangle gives a coefficient that cannot be cancelled
by any local counterterm, and the branch is the one where the anomaly is a consistency condition rather than a
number. The branch leaves the abelian group's corner and is cited for the contrast.

**The branch not taken.** One could keep the loop and take the derivative cut to all orders, which gives the full
theory with its anomalous coefficients and no cut to order. The branch is the parent theory, and the corner's claim is
that its numbers survive a deletion the parent theory does not perform.

## Checks

1. The order. Derivative cut, then loop cut; the reverse order gives zero for both $a_e$ and the anomaly.
2. The anomaly's coefficient. $e^{2}/4\pi^{2}=\alpha/\pi=2.32\times10^{-3}$.
3. The exactness. Adler–Bardeen.
4. The regulator's coefficient. $c_{\mathrm{reg}}=0$ for a symmetry-preserving regulator.
5. The reverse order's term. $c_{\mathrm{reg}}\sim1\times e^{2}/4\pi^{2}$.
6. The derivative expansion's parameter. $p/m_e$.
7. The truncation's symmetry. The full theory's.
8. The matching's position. After the derivative cut.
9. The effective theory's anomaly. The matched one.
10. The check. Equality of the coefficients.
11. The wrong order's symptom. A cutoff-dependent $F\tilde F$ coefficient.
12. The dimensional regularisation. $c_{\mathrm{reg}}=0$.
13. The hard cutoff. $c_{\mathrm{reg}}\neq0$ unless gauged.
14. The corner's bookkeeping. The exact anomaly carried.
15. The order's purpose. Protecting the gauge axiom.

## Summary

The two cuts do not commute, and the derivative cut must come first. In the right order the coefficients are
matched while the loop exists, so $a_e=\alpha/2\pi$ and the anomaly $e^{2}/4\pi^{2}$ survive as numbers; in the
reverse order both are zero, and a regulated loop taken before the cut adds a spurious $F\tilde F$ term whose
coefficient is the regulator's.

| statement | derivative cut first | loop cut first |
|---|---|---|
| $a_e$ | $\alpha/2\pi=1.1614\times10^{-3}$ | $0$ |
| anomaly's coefficient | $e^{2}/4\pi^{2}$ | $0$, or $e^{2}/4\pi^{2}+c_{\mathrm{reg}}$ with a regulated loop |
| $c_{\mathrm{reg}}$ | $0$ | order one |
| coefficients | matched | nothing to match |
| symmetry | protected | broken at the cutoff |
| check | exact equality | cutoff dependence |

The article's point is that the order of the two cuts decides whether the loop's numbers are bought or lost, and
that the difference is the whole anomalous moment and not a correction to it.

## Summary of Notation

| symbol | meaning |
|---|---|
| $p/\Lambda$ | the derivative expansion's parameter |
| $\varepsilon_{\mathrm{cls}}$ | the loop cut's coordinate; $\varepsilon_{\mathrm{cls}}\to0$ deletes the loop |
| $a_e$ | $\alpha/2\pi$, the coefficient the order buys or loses |
| $c_{\mathrm{reg}}$ | the regulator's anomalous coefficient |
| $F\tilde F$ | the pseudoscalar invariant |
| Adler–Bardeen | the exactness theorem |
| dimension | the regularisation's, $d=4-\varepsilon_{\mathrm{cls}}$ |

## Further Reading

- [The Anomaly the Corner Cannot Compute](the-anomaly-the-corner-cannot-compute-a-triangle-that-needs-the-deleted-antiparticle.html). The exact number this article protects.
- [Matching the Electron Out](matching-the-electron-out-the-wilson-coefficients-at-inverse-m.html). The matching the order requires.
- [$\Lambda=m_e$ Against the Projection's $M_W$](lambda-equals-the-electron-mass-against-the-projections-m-w-two-cuts-that-must-not-be-confused.html). The other cut's identity.
- [The Cutoff at $m_e$](the-cutoff-at-m-e-the-positron-threshold-as-the-corners-own-error-bar.html). The matching's scale.
- [The Effective Theory](the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html). The derivative cut's construction.
- [The Gauge Identity, the Anomaly and the Axioms](the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.html). The anomaly in the relativistic theory.
