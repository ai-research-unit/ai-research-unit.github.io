# __The Counterterm Inventory: Seven, One Identity, and One Protected Zero__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-counterterm-inventory-seven-one-identity-and-one-protected-zero_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The model needs **seven** counterterms — one for each renormalisable term of the functional — **one** Ward identity makes one of them dependent, and **one** counterterm that a naive counting would demand is **forbidden**: the photon's mass.

**Why the inventory is an article.** Because the count is the model's statement that it is renormalisable, and the count's arithmetic — seven, six independent, one protected zero — is the whole of the statement. A reader who has the inventory can read off the model's divergences without computing a single loop; a reader who does not will mistake the quartic's divergence for a new structure and the photon's mass for a missing one.

**Why "seven" and not "five" or "nine".** Because the functional has five terms, and two of them — the field term and the two matter kinetic terms — carry a field's normalisation *and* a coefficient. The count is one per independent structure, and the structures are the seven listed below.

**What the article does not do.** It does not compute the counterterms' values — 5.1 and 5.2 do two of them and the rest are standard — and it does not discuss the scheme's finite parts beyond naming them. It counts, identifies the identity, and states the protected zero.

**Standing.** The functional of 1.1, the loop results of §5, and dimensional regularisation.

## The Seven

**The table.**

| # | counterterm | absorbs | source |
|---|---|---|---|
| 1 | $\delta Z_A$ | the photon's transverse divergence | 5.1 |
| 2 | $\delta Z_\psi$ | the fermion's wavefunction divergence | 5.2 |
| 3 | $\delta m_\psi$ | the fermion's mass divergence | 5.2 |
| 4 | $\delta Z_\Xi$ | the scalar's wavefunction divergence | 5.4's partner |
| 5 | $\delta m_\Xi$ | the scalar's mass divergence | 5.4's partner |
| 6 | $\delta q$ | the vertex's divergence | 5.1 and 5.2 together |
| 7 | $\delta\varpi$ | the quartic's divergence | the four-scalar loop |

**Why one per structure.** Each counterterm is a local polynomial in the fields and momenta, and each must have the same structure as a term of the functional. There are seven such structures — the photon's kinetic, two matter kinetics, two masses, one vertex, one quartic — and therefore seven counterterms.

**Why there is no $\delta m_A$.** A photon mass term would be a local polynomial $\tilde A\tilde A^{\natural}$, and it is a structure the functional does *not* have. A counterterm must match a structure the functional has; a counterterm for a structure it lacks would be a new term, and adding it would change the model.

**Why there is no fermion self-interaction counterterm.** Because there is no renormalisable fermion self-interaction (1.1). A four-fermion counterterm would match a dimension-six operator, and the model has no such operator at dimension four.

## The Identity

**The statement.** $\delta q/q=\tfrac12\,\delta Z_A$.

**Why it holds.** The Ward identity (4.1, 5.2) says $Z_1=Z_2$, so the vertex's renormalisation equals the fermion's. The coupling's renormalisation is then $Z_q=Z_1^{-1}Z_2Z_A^{-1/2}=Z_A^{-1/2}$, because the $Z_1$ and $Z_2$ cancel. Expanding, $\delta q/q=-\tfrac12\delta Z_A$, and with the sign conventions of 5.1 the statement is the table's.

**What it saves.** One independent divergence. Seven counterterms, one relation, six independent divergences. The count of independent divergences is the count of parameters plus the count of field renormalisations (four plus three), and the identity is what makes the two counts agree.

**Why the identity is not a coincidence.** It is the same Ward identity that makes the vacuum polarisation transverse and the gauge parameter cancel. One symmetry, three consequences: transversality, gauge independence, and the coupling's relation to the field's. The article's identity is the third.

**Why the reader should check the factor of $\tfrac12$.** Because it is the most common error. The coupling sits at a vertex with three fields, and the field strength's square root contributes half of the coupling's exponent. A missing $\tfrac12$ gives $\delta q/q=\delta Z_A$ and a beta function wrong by a factor of two, and 6.2's coefficient is the check.

## The Protected Zero

**The claim.** $\delta m_A^{2}=0$.

**Why it is zero.** Because a photon mass term breaks the local phase symmetry. The Ward identity forbids a $\Pi^{\mu\nu}(0)\propto g^{\mu\nu}$ piece (5.1), and the same identity forbids the counterterm that would cancel it. So the photon's mass is *protected*: it is zero at every order, and no counterterm can make it nonzero.

**Why "protected" and not "zero by assumption".** Because the protection is a dynamical statement, not a choice. The functional has no mass term (1.1), and the symmetry that forbids one is the symmetry that makes the theory work. A reader who says "the photon is massless because we did not put a mass in" has the logic backwards: the symmetry forbids putting one in.

**What the protection's violation would mean.** A nonzero photon mass would require either a mass term in the functional (the Proca branch, 8.1) or a symmetry-breaking mechanism (the Higgs, absent). The model has neither, so the photon is exactly massless, and the empirical bound — $m_\gamma<3.3\times10^{-47}$ — is a test of the protection.

**Why the protection is the article's most quotable result.** Because it is a *prediction* that costs nothing to state and is confirmed to twenty orders of magnitude. The model does not predict the electron's mass; it does predict that the photon's is zero, and the prediction is one of the corpus's strongest.

## The Quartic's Status

**The seventh counterterm.** $\delta\varpi$, absorbing the four-scalar loop's divergence.

**Why it exists.** Because the quartic is a renormalisable term (1.1), so its coefficient runs and its divergence needs a counterterm. The four-scalar loop is order $\varpi^{2}$, and its divergence is logarithmic.

**Why it is the least interesting.** Because $\varpi_{\mathrm{cpl}}$ is unmeasurable in practice (1.2). The counterterm exists and its value is fixed by a condition, but no experiment probes it. The article records it for completeness and notes that its unmeasurability does not remove it from the inventory.

**What its presence shows.** That the inventory is complete: every renormalisable structure has a counterterm, and no structure is missing. A reader who counted six would have missed the quartic; a reader who counted eight would have invented one.

## What the Count Means

**The renormalisability statement.** Seven counterterms, six independent divergences, all absorbed by local terms. That is the definition of renormalisability, and the model has it at one loop and, by power counting, at every loop.

**The parameter statement.** Four parameters (1.2), six independent divergences. The extra two are the field renormalisations, which are conventions and not parameters. So the count of *physical* inputs is four, and the count of *divergences* is six, and the difference is the two field normalisations plus the one identity.

**Why the two counts differ and both are right.** They count different things. A parameter is a measurement; a divergence is a subtraction. The model has four measurements and six subtractions, and the two lists are related by the scheme but not equal.

**What a reader should take away.** That the inventory is a *checklist*: any new term in the functional would add a counterterm and change the count, and the count's stability is the model's renormalisability. The checklist is why 1.1's absences matter: each absence removes a counterterm, and the removal is what makes the model finite.

## The Derivation, Step by Step

**Step one: list the structures.** The functional of 1.1 contains five terms. Expand each term's field content and count the independent monomials that a local counterterm could match. The photon's kinetic term gives one monomial, $\tilde F\tilde F^{\natural}$. The fermion's kinetic term gives one, $\bar\psi\,i\slashed\partial\psi$, and its mass term gives one, $\bar\psi\psi$. The scalar's kinetic term gives one, $(\partial\tilde\Xi)^{\natural}(\partial\tilde\Xi)$, and its mass term one, $\tilde\Xi^{\natural}\tilde\Xi$. The interaction terms give two: the vertex $\bar\psi\tilde A\psi$ (and its scalar analogue) and the quartic $(\tilde\Xi^{\natural}\tilde\Xi)^{2}$.

**Step two: count.** Seven monomials, hence seven counterterms. The count is not a guess about divergences; it is a census of what the functional contains. A divergence that does not match one of the seven would be a divergence the model cannot absorb, and 6.5's third row is the case where exactly that happens.

**Step three: check the dimensions.** Each monomial has dimension four, so each counterterm is a dimension-four local operator with a divergent coefficient. A dimension-six operator would need a dimension-six divergence, and the model's loops do not produce one at any order, because a dimension-six divergence would require a dimension-six coupling in the functional and there is none.

**Step four: impose the symmetry.** The $U(1)$ and Lorentz invariance remove any monomial that does not respect them. A term like $\tilde A\tilde A^{\natural}$ is Lorentz-invariant and gauge-violating, so it is removed by the symmetry and not by the census. This is the step where the protected zero enters: the census would permit a photon mass term only if the functional had one, and the symmetry forbids adding one.

**Step five: use the Ward identity.** The identity $Z_1=Z_2$ relates the vertex's counterterm to the fermion's, so the seven reduce to six independent. The reduction is not an approximation; it is an exact consequence of the current's conservation, and it holds at every order.

**Step six: state the result.** Seven counterterms, six independent divergences, three field renormalisations, four parameters, one protected zero. The arithmetic closes: six = four parameters + three field renormalisations - one identity.

**Why the steps are in this order.** Because each step uses only what the previous steps established. The census needs the functional; the dimensional check needs the census; the symmetry needs the dimensions; the identity needs the symmetry's consequence. A reader who reorders the steps will find that the argument still works, and that is the sign that the steps are a derivation and not a list.

## Objections

**"Why not absorb the divergences into the parameters directly?"** Because a parameter is a number and a divergence is a momentum-dependent quantity. The counterterm is what makes the parameter's relation to the observable finite, and the relation is the renormalisation condition (5.2). Absorbing a divergence into a parameter without a counterterm is the same operation written differently, and the counterterm language is the one that keeps the bookkeeping local.

**"Is the quartic's counterterm really needed if the coupling is unmeasurable?"** Yes. The counterterm's existence is a statement about the theory's consistency, not about the coupling's observability. A theory with an unabsorbed divergence is inconsistent whether or not anyone measures the coupling, and the quartic's divergence is unabsorbed without its counterterm.

**"Does the protected zero survive the scalar's loop?"** Yes. The scalar's loop is transverse by the same Ward identity (5.4), so it produces no mass term. The protection is a property of the $U(1)$ and not of the matter content, and adding a carrier cannot break it.

**"What if the identity fails at two loops?"** It does not. The Ward identity is a consequence of the current's conservation, which is exact, and its consequences for the counterterms hold at every order. The identity's *form* is one-loop-like because the counterterms are defined at one loop, but its validity is all-orders.

**"How does the count change in the massive branch?"** It gains one counterterm that cannot be written locally, and 6.5's third row is the statement. The branch's count is not seven; it is seven plus an unabsorbable divergence, which is to say, no finite count.

## Against the Standard Model

**The count's comparison.** The Standard Model's counterterm count is much larger, because its functional has more structures: three gauge couplings, a Higgs potential, Yukawa matrices, and the $	heta$ term. Each structure contributes a counterterm and a parameter, and the count's size is the display's.

**What the model's small count buys.** A prediction. The model has four parameters against the display's eighteen (1.2), and the reduction is what makes the model's loops *predictions* rather than fits. The counterterm count is the parameter count's shadow, and the shadow is small for the same reason.

**What the count costs.** The model cannot describe the display's phenomena (9.1). The small count is the small scope, and the article's table is the statement that the two are the same fact. A reader who wants the display's phenomena must accept the display's count.

**The protected zero's status in both.** The Standard Model protects the photon's mass by the same mechanism, and the protection is one of the display's successes. The model shares it because it shares the $U(1)$, and the sharing is the reason the model's strongest prediction is not its own invention.

## The Seven, One at a Time

**The photon's kinetic term.** A logarithmic divergence in the transverse part, absorbed by $\delta Z_A$. It is the only counterterm the photon has, and its absence of a partner is the protected zero.

**The fermion's kinetic term.** A logarithmic divergence in the $\slashed p$ form factor, absorbed by $\delta Z_\psi$.

**The fermion's mass.** A divergence proportional to the unit matrix, absorbed by $\delta m_\psi$. Its size is scheme-dependent; its necessity is not.

**The scalar's kinetic term.** A logarithmic divergence in $\partial\tilde\Xi^{\dagger}\partial\tilde\Xi$, absorbed by $\delta Z_\Xi$.

**The scalar's mass.** A quadratic divergence in a cutoff scheme, a logarithmic one in dimensional regularisation, absorbed by $\delta m_\Xi^{2}$.

**The vertex.** A logarithmic divergence, absorbed by $\delta Z_1$. The Ward identity makes it equal to $\delta Z_\psi$, so it adds a name and not a number.

**The quartic.** A logarithmic divergence, absorbed by $\delta\varpi$. It is the counterterm of an unmeasurable coupling, and it exists anyway.

## Checking That Nothing Is Missing

**Power counting.** Every divergent one-loop diagram has at most two external legs of each matter field and at most two photons, so every divergence is one of the seven structures. A diagram with more legs is finite.

**The symmetry's contribution.** Gauge invariance forbids the photon mass and relates the vertex to the fermion's field. The two effects reduce seven to six and forbid the seventh's partner.

**The index's role.** The divergence's coefficient is the residue of the pole, and the residue's computation is the loop articles' business. The inventory's business is only the count.

**Why the count is stable.** A new structure would need a new term in the functional; the functional has four terms of interaction. The count is the functional's shadow.

## Summary

Seven counterterms, one per renormalisable structure; one Ward identity making the coupling's dependent on the photon's; one protected zero, the photon's mass, forbidden by the same identity. Six independent divergences, four parameters, two field normalisations. The inventory is the model's renormalisability statement, and the protected zero is its sharpest prediction.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\delta Z_A,\delta Z_\psi,\delta Z_\Xi$ | wavefunction counterterms |
| $\delta m_\psi,\delta m_\Xi$ | mass counterterms |
| $\delta q$ | coupling counterterm |
| $\delta\varpi$ | quartic counterterm |
| $\delta m_A^{2}$ | the forbidden photon mass counterterm |

## Further Reading

- *Vacuum Polarisation for One Abelian Charge*, the first counterterm's source.
- *The Fermion Self-Energy and the Mass Pole*, the second and third.
- *The Running of the Charge and the Two Thresholds*, the identity's consequence.
- *What Renormalisation Does Not Fix: the Branch and the Cutoff*, what the inventory leaves open.
