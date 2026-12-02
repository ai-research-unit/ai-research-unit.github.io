# __The Propagator Table and the Gauge Parameter: What an Amplitude May Depend On__

----> <a href="../articles_physics_simplified/the-propagator-table-and-the-gauge-parameter-what-an-amplitude-may-depend-on_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The model has **three propagators** and **one gauge parameter**. Only the photon's propagator carries the parameter, because only the photon's constraint is first class (1.3). Every physical amplitude is independent of it, and the independence is a theorem — the Ward identity applied twice — and not a cancellation between diagrams.

**Why the table is an article.** The three propagators are the whole of the free quantum theory's bookkeeping. Every diagram in §4 and §5 is built from them, and every counterterm in 6.1 is read off their poles. A reader who has the table has the free theory; a reader who does not has three articles to reconcile.

**Why the gauge parameter deserves its own section.** Because it is the model's only *unphysical* number. It multiplies a row of the gauge-fixed functional, it appears in every photon propagator, and it cancels in every physical quantity. That combination — present everywhere, observable nowhere — is the exact content of a gauge symmetry, and the article uses the parameter to make the statement precise.

**What the article does not do.** It does not derive the propagators from the functional in full — each has its own canonical-quantisation article that does. It assembles them, states the poles and residues, and proves the cancellation theorem.

**Standing.** The free theory of §3, with the gauge choice of 1.3.

## The Three Propagators

**The table.**

| carrier | propagator | pole | residue |
|---|---|---|---|
| photon | $\dfrac{-i g_{\mu\nu}}{k^{2}+i0}+(\xi-1)\dfrac{i k_\mu k_\nu}{(k^{2}+i0)^{2}}$ | $k^{2}=0$ | $1$ |
| fermion | $\dfrac{i(\slashed p+m_{1/2}c)}{p^{2}-m_{1/2}^{2}c^{2}+i0}$ | $p^{2}=m_{1/2}^{2}c^{2}$ | $1$ |
| scalar | $\dfrac{i}{k^{2}-4\pi^{2}\nu_0^{2}+i0}$ | $k^{2}=4\pi^{2}\nu_0^{2}$ | $1$ |

**Why the photon's has two pieces.** The first is the transverse part, the part that propagates the two physical polarisations. The second is the gauge part, proportional to $k_\mu k_\nu$, and its coefficient $(\xi-1)$ is the parameter's seat. At $\xi=1$ — Feynman gauge — the second piece vanishes and the propagator is $-ig_{\mu\nu}/k^{2}$; at $\xi=0$ — Lorenz gauge — the second piece is $-ik_\mu k_\nu/k^{4}$ and the propagator is transverse.

**Why the fermion's has a $\slashed p$ and a mass.** The Dirac propagator is the inverse of $\slashed p-m$, and multiplying by $\slashed p+m$ over $\slashed p^{2}-m^{2}$ gives the table's form. The $\slashed p$ is the spinor structure; the $m$ is the chirality flip; both are needed for the numerator's completeness.

**Why the scalar's is the simplest.** No spin structure, no gauge part: the inverse of $k^{2}-m^{2}$ is the whole propagator. The scalar is the calibration case, and its simplicity is why it is the one the corpus uses to introduce the Feynman rules.

**Why every residue is one.** The residue at the pole is the wavefunction renormalisation at tree level, and at tree level it is one by the canonical normalisation of 2.3. The one-loop corrections change the residues, and 6.1's $\delta Z$'s are exactly those changes. The table's "1" is therefore the statement that the fields are canonically normalised and not that the residues are unrenormalised.

## The Gauge Parameter

**Where it comes from.** The first-class constraint of 1.3 leaves the gauge free, and fixing it requires a condition. The corpus's *Canonical Quantization of the Biquaternion Maxwell Field* uses the family

$$
\tilde\nabla_\Phi\tilde A_\Phi^{\natural}=\omega ,
$$

with $\omega$ a fixed function; the Feynman gauge is $\omega=0$ with a particular weighting, and the general $\xi$ is the weighting's parameter. The condition is a *choice*, and $\xi$ is the choice's label.

**Why only the photon.** The fermion's second-class constraint leaves no gauge freedom (2.2), and the scalar's regular transform leaves none either. So only the photon's propagator has a $\xi$, and the table's asymmetry is the constraint inventory's asymmetry.

**What $\xi$ multiplies.** Only the longitudinal part of the photon propagator. The transverse part is $\xi$-independent. So a diagram's $\xi$-dependence is entirely in its longitudinal-photon exchanges, and the theorem below says those cancel.

**Why $\xi$ is not a parameter of 1.2's census.** Because it multiplies no row of the *unfixed* functional; it appears only after the gauge is fixed, and it multiplies a gauge-fixing term that is not part of the model's action. The census counts the model's rows, and the gauge-fixing term is not one of them.

## The Cancellation Theorem

**The statement.** For any physical amplitude $\mathcal{M}$, $\partial\mathcal{M}/\partial\xi=0$.

**The proof, in two steps.** Step one: the $\xi$-dependent part of every photon propagator is proportional to $k_\mu k_\nu$. Step two: the sum of all diagrams in which that propagator appears, contracted with $k_\mu$, vanishes by the Ward identity $k_\mu\mathcal{M}^{\mu}=0$ at each vertex the photon attaches to.

**Why the two steps are enough.** A diagram with $n$ photon propagators is a polynomial of degree $n$ in $(\xi-1)$. Each power of $(\xi-1)$ corresponds to choosing $k$ photon propagators to be longitudinal, and each such choice gives a factor $k_{\mu_1}\cdots k_{\mu_k}$ contracted into the rest of the diagram. The Ward identity kills each contraction, so each coefficient of $(\xi-1)^{k}$ vanishes, so the polynomial is zero.

**Why the theorem is not a cancellation.** A cancellation would be a sum of diagrams that happens to vanish; the theorem says each diagram's longitudinal part vanishes *by itself* once the Ward identity is used. The difference matters: a cancellation would require the full set of diagrams to be summed before the $\xi$-dependence disappeared, and the theorem says it disappears diagram by diagram.

**What the Ward identity is here.** The statement that the current is conserved (1.1's derivation). It is the model's $U(1)$ symmetry's consequence, and it is what makes the theorem hold. In a theory without a conserved current — the massive branch of 8.1 — the theorem fails, and the failure is the branch's cost.

## The Poles and What Lives at Them

**The photon's pole at $k^{2}=0$.** The residue is the transverse projector, and the pole's position is the statement that the photon is massless. A mass term would move the pole to $k^{2}=m_1^{2}$, and that is the massive branch's propagator: same structure, different pole.

**The fermion's pole at $p^{2}=m_{1/2}^{2}c^{2}$.** The residue is $\slashed p+m$, and on shell it is $2m$ times the spin sum. The pole's position defines the physical mass, and 5.2's self-energy article is the statement that the one-loop pole is the physical mass and the tree-level one is the parameter.

**The scalar's pole at $k^{2}=4\pi^{2}\nu_0^{2}$.** The residue is one, and the pole's position defines $m_0$. The scalar's self-energy is the same structure as the fermion's with the spin sum replaced by one.

**Why the poles are the counterterms' homes.** A counterterm is a local object, and a local object's momentum-space form is a polynomial. The propagators' poles are where the polynomials must cancel the divergences, and 6.1's list is the list of polynomials the three poles require.

## What an Amplitude May Depend On

**The list.** An amplitude may depend on the external momenta, on the masses, on $q$, on $\varpi_{\mathrm{cpl}}$ and on the renormalisation scale. It may not depend on $\xi$, on the gauge choice, or on the representation of the fields.

**Why the list is short.** Because the model has four parameters, two units and one gauge artefact. Everything an amplitude depends on is one of those or a kinematic variable, and the gauge artefact is the one item the theorem removes.

**What the list does not include.** It does not include a cutoff at physical values of the momenta — the renormalised amplitudes are cutoff-independent — and it does not include a second species, a colour index, or a generation label. Those are 1.1's absences, and they are absent from the amplitudes as they are from the functional.

## The Calculation Written Out

**The photon's propagator.** The gauge-fixed operator is $\Box g^{\mu\nu}-(1-1/\xi)\partial^{\mu}\partial^{\nu}$, and its momentum-space inverse is the table's two-piece expression. The transverse piece is the inverse on the divergence-free subspace; the longitudinal piece is the gauge artefact.

**The fermion's propagator.** Inverting $\slashed p-m$ over the spinor space gives $(\slashed p+m)/(p^{2}-m^{2})$, and the $i$ is the Feynman prescription's. The numerator's $\slashed p+m$ is the completeness relation of the two spin sums, and the denominator's pole is the mass shell.

**The scalar's propagator.** Inverting $p^{2}-m^{2}$ is the whole computation. The absence of a numerator is the statement that the scalar has no spin structure, and the pole's position is the mass shell's.

**The dressing's effect.** At one loop the photon's propagator gains $i\Pi^{\mu\nu}/k^{2}$ in the denominator's expansion, the fermion's gains $\Sigma$, and the scalar's gains $\Pi_0$. The dressed propagators' poles move, and 5.2's mass pole is the fermion's move.

**The residues' meaning.** A residue of one at tree level is the canonical normalisation. A residue different from one after loops is the field's anomalous dimension's statement, and 6.1's $\delta Z$'s are the differences.

**The table's completeness.** Every internal line of every diagram in §4 and §5 is one of the three. The table is the free theory, and the free theory is the diagrams' alphabet.

## The Gauge Parameter's Arithmetic

**Where $\xi$ enters.** Only in the longitudinal piece's coefficient. The transverse piece is $\xi$-free, so any $\xi$-dependence is in the longitudinal exchanges.

**The Ward identity's application.** Contracting a longitudinal propagator with the vertex gives $k_\mu\gamma^{\mu}=\slashed k$, which is the difference of two propagators. The difference telescopes, and the sum over attachments vanishes.

**The counting.** A diagram with $n$ photon propagators has $n+1$ coefficients in $(\xi-1)$, and the coefficient of $(\xi-1)^{m}$ is a sum of diagrams with $m$ longitudinal propagators. Each such sum vanishes by the identity, so the polynomial vanishes term by term.

**What the term-by-term vanishing requires.** That the external legs be on shell and that the current be conserved. Off shell and without conservation, the polynomial does not vanish, and the amplitude depends on $\xi$. The theorem's hypotheses are the model's structure, and the structure supplies them.

**The physical reading.** The gauge parameter is the choice of what to call "the photon's field". Different choices give different fields and the same photons, and the theorem is the statement that the difference is unobservable.

## The Three Poles in Detail

**The photon's pole.** At $k^{2}=0$, and its residue is the transverse projector. The pole's position is the masslessness; the residue's structure is the two polarisations. A mass term would move the pole to $m_1^{2}$ and add a third polarisation, and 8.1's branch is that theory.

**The fermion's pole.** At $p^{2}=m_{1/2}^{2}c^{2}$, and its residue is $\slashed p+m_{1/2}c$. On shell the residue is $2m$ times the spin sum, and the factor two is the spinor completeness's. The pole's width after loops is the decay rate, and the model's fermion has no decay channel at its own mass.

**The scalar's pole.** At $k^{2}=4\pi^{2}\nu_0^{2}$, with residue one. The scalar's pole is the simplest, and its residue's one is the statement that the scalar has no spin sum.

**The poles' relation to the counterterms.** Each pole's residue's divergence is a $\delta Z$, and each pole's position's divergence is a $\delta m$. The three poles give three $\delta Z$'s and two $\delta m$'s, and the missing third $\delta m$ is the protected zero.

## The Reader's Objections

**"Why is the gauge parameter not a parameter of the model?"** Because it multiplies a gauge-fixing term and not a term of the functional. The functional's parameter census (1.2) counts the functional's rows, and the gauge-fixing term is added to make the propagator invertible.

**"Does the theorem hold for the massive branch?"** No. The branch's current is not conserved, the Ward identity fails, and the longitudinal part survives. 6.5's third row is the failure's consequence, and the theorem's hypothesis is the model's $U(1)$.

**"Why does the photon's propagator have a double pole at $\xi=0$?"** Because the Lorenz-gauge propagator's longitudinal piece is $k_\mu k_\nu/k^{4}$, which is a double pole. The double pole is a gauge artefact, and the theorem is the statement that it cancels.

**"Is the table the same as QED's?"** The fermion's and the photon's are. The scalar's is QED's scalar electrodynamics' propagator, and the model's addition is that the scalar is a *carrier* and not a probe. The table is standard; the model's content is the use it makes of it.

## The Dressed Propagators

**The resummation.** Summing one-particle-irreducible insertions gives $i/(k^{2}-\Pi(k^{2}))$ for the photon, $i/(\slashed p-m-\Sigma(p))$ for the fermion and $i/(k^{2}-m_0^{2}-\Pi_0(k^{2}))$ for the scalar. The sum is geometric, and its denominator is the inverse propagator.

**The pole shift.** Each pole moves by the self-energy's value at the pole. The shift is the mass correction, and 5.2's pole condition is the fermion's case.

**The width.** Above a threshold the self-energy has an imaginary part, and the pole moves off the real axis. The imaginary part is the decay rate, and the model's carriers decay only into lighter carriers — which for the fermion means not at all.

**The residue.** The dressed propagator's residue at the pole is the field's $Z$. It is not one after loops, and the LSZ factors are its consequence.

**The gauge dependence.** The dressed photon propagator is gauge-dependent off shell and gauge-independent at the pole. The pole's position is physical; the residue's gauge dependence is a convention.

**The check.** The dressed propagator's pole must equal the physical mass computed from the self-energy's on-shell condition. The two computations agree, and the agreement is the resummation's validation.

## Summary

Three propagators, one gauge parameter, three poles, three unit residues. The parameter multiplies only the photon's longitudinal part, and the Ward identity kills that part diagram by diagram. Every amplitude depends on the momenta, the four parameters and the scale, and on nothing else. The table is the free theory and the poles are the counterterms' homes.

## Summary of Notation

| symbol | meaning |
|---|---|
| $g_{\mu\nu}$ | the metric |
| $\slashed p=\gamma^{\mu}p_\mu$ | the Dirac slash |
| $\xi$ | the gauge parameter |
| $\nu_0,\nu_{1/2}$ | $m_0c/h$, $m_{1/2}c/h$ |
| $i0$ | the Feynman prescription |
| residue | the coefficient of $1/(p^{2}-m^{2})$ at the pole |

## Further Reading

- *Canonical Quantization of the Biquaternion Maxwell Field*, where the gauge-fixing family is derived.
- *The Quantized Dirac Field in Biquaternionic Form* and *The Quantized Scalar Field in Biquaternionic Form*, the other two propagators.
- *The Counterterm Inventory: Seven, One Identity, and One Protected Zero*, the poles' consequences.
- *One Charge, Two Matter Carriers: The Vertex and Why It Is Universal*, the Ward identity at tree level.
