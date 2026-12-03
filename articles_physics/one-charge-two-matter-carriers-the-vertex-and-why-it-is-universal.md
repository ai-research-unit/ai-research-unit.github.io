# __One Charge, Two Matter Carriers: The Vertex and Why It Is Universal__

----> <a href="../articles_physics_simplified/one-charge-two-matter-carriers-the-vertex-and-why-it-is-universal_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The fermion's vertex is $-iq\gamma^{\mu}$ and the scalar's is $-iq(p+p')^{\mu}$, and the $q$ in the two is the **same number** — not the same up to a convention, not related by a rescaling, but the identical coefficient, because both come from the one covariant derivative of 1.1. That is what "one charge" means at the level of an amplitude.

**Why the vertices are the article's subject.** The vertex is the smallest object in which the charge appears as a *number*. The action contains $q$ inside a derivative; the current contains it inside a bilinear; the vertex contains it as a factor. The article's job is to show that the factor is one factor appearing twice, and that its consequences — the seagull, the Ward identity, the sign in pair creation — follow from that.

**Why the two vertices differ in form.** Because the two carriers have different kinetic terms. The fermion's is first order, so its vertex is a matrix $\gamma^{\mu}$ with no momentum dependence. The scalar's is second order, so its vertex is a momentum factor $(p+p')^{\mu}$ and a contact term (the seagull) is required. The *difference* is the carriers'; the *charge* is not.

**What the article does not do.** It does not compute cross sections — 4.3–4.6 do. It derives the vertices, proves their universality, and states the tree-level Ward identity that the universality buys.

**Standing.** The functional of 1.1 and the propagators of 3.8, at tree level.

## The Fermion's Vertex

**The derivation.** Expand the fermion's kinetic term:

$$
\bar\psi\,i\tilde\nabla_{\mathrm{gco}}\psi
=\bar\psi\,i\tilde\nabla_\Phi\psi
-\frac{2\pi q}{h}\,\bar\psi\,\tilde A_\Phi\psi .
$$

The second term is the interaction. In the corpus's spinor notation $\tilde A_\Phi$ contracts with $\gamma^{\mu}$, and the vertex is read off as

$$
-iq\gamma^{\mu}\quad\text{(with the }2\pi/h\text{ absorbed into }q\text{'s definition)} .
$$

**Why the vertex is a matrix.** The fermion's field is a spinor, the interaction is a bilinear, and the object that couples the two is a matrix. The $\gamma^{\mu}$ is that matrix, and it is the same $\gamma^{\mu}$ that appears in the propagator's $\slashed p$. The vertex and the propagator share their spin structure, which is the statement that the interaction is minimal.

**Why there is no momentum dependence.** The fermion's kinetic term is first order, so the interaction contains no derivative of the fermion. A derivative would give a momentum factor; there is none, so the vertex is momentum-independent. That is the structural difference from the scalar, and it is the reason the fermion's vertex is simpler.

**Why there is no seagull.** A seagull would be a term $\bar\psi\tilde A\tilde A\psi$, which would require a second-order fermion kinetic term to arise from the covariant derivative. The fermion's is first order, so no seagull is generated, and any seagull added by hand would break the gauge symmetry.

## The Scalar's Vertex

**The derivation.** Expand the scalar's kinetic term:

$$
(\tilde\nabla_{\mathrm{gco}}\tilde\Xi)^{\natural}(\tilde\nabla_{\mathrm{gco}}\tilde\Xi)
=(\tilde\nabla_\Phi\tilde\Xi)^{\natural}(\tilde\nabla_\Phi\tilde\Xi)
+\frac{2\pi iq}{h}\Bigl[\tilde\Xi^{\natural}\tilde A_\Phi^{\natural}\tilde\nabla_\Phi\tilde\Xi-(\tilde\nabla_\Phi\tilde\Xi)^{\natural}\tilde A_\Phi\tilde\Xi\Bigr]
+\Bigl(\frac{2\pi q}{h}\Bigr)^{2}\tilde\Xi^{\natural}\tilde A_\Phi^{\natural}\tilde A_\Phi\tilde\Xi .
$$

The middle line is the three-point vertex; the last line is the seagull.

**The three-point vertex.** With the derivative acting on the external legs, the vertex is

$$
-iq\,(p+p')^{\mu},
$$

where $p$ is the incoming and $p'$ the outgoing scalar momentum. The momentum sum is the statement that the vertex is a two-derivative object: one derivative from each of the two factors in the bilinear.

**Why the momentum sum and not a difference.** A difference $p-p'$ would be the vertex of a *vector* current; the sum is the vertex of a *scalar* current, because the scalar's bilinear is symmetric in the two derivatives. The symmetry is the reason the scalar's vertex is even in the momenta and the fermion's is odd in the spin.

**Why the seagull is forced.** The last line of the expansion is quadratic in $\tilde A$ and comes from the *same* covariant derivative as the three-point term. It cannot be omitted without breaking the gauge symmetry, and 4.6 shows that omitting it makes the tree amplitude non-invariant.

## Universality

**The statement.** The $q$ in the fermion's vertex equals the $q$ in the scalar's vertex equals the $q$ in the covariant derivative equals the $q$ in the current.

**The proof.** All four are the coefficient of the same term in the same functional. The derivative contains one $q$; the vertex is the derivative's expansion's coefficient; the current is the derivative's variation's coefficient; and the vertex is the current's tree-level matrix element. There is no step at which a second $q$ could enter.

**Why universality is not automatic.** In a theory with two independent couplings — two covariant derivatives, say — the two vertices would carry two $q$'s and universality would fail. The model has one derivative, so it has one $q$, so universality holds *by construction* and not by a fine-tuning.

**What universality buys.** The Ward identity, and therefore the transversality of 5.1, the cancellation of 3.8, and the seagull's necessity. Every one of those is a consequence of the one $q$, and the article's chain is: one derivative $\to$ one $q$ $\to$ universality $\to$ Ward identity $\to$ the rest.

**What would break it.** A Pauli term $\bar\psi[\gamma^\mu,\gamma^\nu]F_{\mu\nu}\psi$ would carry an independent coefficient — the anomalous magnetic moment's — and would break the universality of the *magnetic* coupling while leaving the electric one intact. The corpus's anomalous-moment article is the statement that the model's magnetic moment is not independent: it is generated by loops from the electric one, and $g=2$ at tree level is the universality's tree-level face.

## The Tree-Level Ward Identity

**The statement.** $k_\mu\mathcal{M}^{\mu}=0$ for any amplitude with one external photon of momentum $k$.

**The proof, at tree level.** Replace the photon's polarisation $\epsilon_\mu$ by $k_\mu$. The amplitude becomes a sum of diagrams in which the photon attaches to an external leg or to an internal line. For an external leg, the attachment gives $k_\mu\gamma^{\mu}=\slashed k$, which is the difference of the two fermion propagators on either side of the leg — the Ward identity's "seagull" for external legs. For an internal line, the attachment gives the difference of the two propagators, and the sum telescopes. The scalar's case is the same with $(p+p')\cdot k=p^{2}-p'^{2}$ the difference of the two scalar denominators.

**Why it holds diagram by diagram.** The telescoping is exact for each diagram, so the identity is not a cancellation between diagrams. That is the same structure as 3.8's theorem, and the two are the same identity used at different places.

**What the identity is not.** It is not a symmetry of the *gauge-fixed* functional; it is a consequence of the *unfixed* functional's $U(1)$. The gauge-fixing term breaks the symmetry explicitly, and the Ward identity survives because it is a statement about the current's conservation, which the fixing does not touch.

## Why the Gauge Check Is a Check: The Channel That Does Not Cancel

**The test, and the trap in it.** Replace $\epsilon_\mu$ by $k_\mu$ and require the amplitude to vanish. A test of that form proves nothing by itself: if every diagram annihilated its own contraction, the amplitude would vanish with **no seagull at all**, and the check would pass while establishing nothing. The seagull's necessity is therefore not a consequence of the check succeeding — **it is a consequence of one channel failing**.

**The $s$-channel cancels on its own.** In the annihilation channel the vertex's momentum sum is $2p+k-k'$, and contracting it with $k$ collapses the diagram: the on-shell conditions make $k\cdot(p+p')=0$, and the $s$-channel dies identically with no help from the seagull. Structurally, the $s$-channel's two vertex sums enter with the photon momenta **in one order**, and that order is what the contraction kills.

**The $u$-channel does not.** In the exchange channel the same sum is built with the photon momenta **in the opposite order**, $2p-k'+k$, and the contraction no longer vanishes: $k\cdot(p-p')=2k\cdot p=s-m^{2}$ up to the mass terms, against a propagator $u-m^{2}$, and the two do not cancel. **The two channels differ by nothing but the ordering of the two photon momenta, and the ordering is the whole difference between a diagram that proves something and one that proves nothing.**

**The residual is exactly the seagull's negative.** The seagull contributes $2iq^{2}k\cdot\epsilon'$, and

$$
\mathcal{M}_u\big|_{\epsilon\to k}+\mathcal{M}_{\mathrm{seagull}}\big|_{\epsilon\to k}=0 .
$$

So the seagull is fixed by a term the rest of the amplitude cannot remove, and its coefficient is the gauge invariance's and not a choice's.

**The methodological point, stated once because it generalises past this process.** *A gauge check tests a contact term only through the diagrams that fail to cancel on their own.* A check in which every diagram vanishes individually is a check of the vertex and not of the contact term, and it would be satisfied by a theory that had the contact term wrong or missing. **The failure is the evidence**: the $s$-channel's success is what the vertex already guarantees, and the $u$-channel's failure is what only the seagull can repair. The asymmetry between the two channels — symmetric vertex structure in one, antisymmetric in the other — is the reason the check is a check and not a tautology.

**What this asks of any other article claiming a contact term forced.** The demonstration must exhibit a diagram that survives $\epsilon\to k$ and is killed only by the contact term. A corpus that shows a total cancellation and calls it a proof has shown the opposite of what it claims. This is the discriminator to apply to every "the contact term is required by gauge invariance" sentence in the category.

## The Charge Sign

**Where the sign is visible.** In the vertex, the sign of $q$ distinguishes a particle from an antiparticle: the fermion's vertex is $-iq\gamma^{\mu}$ and the antifermion's is $+iq\gamma^{\mu}$. The sign is a convention for what "particle" means, and it is fixed once.

**Where the sign is not visible.** In vacuum polarisation (5.1), because the loop multiplies two vertices' signs and the result is independent of the convention. In the running (6.2), for the same reason. In the Euler–Heisenberg coefficients (6.3), again.

**Where the sign is visible again.** In pair creation (7.4), because the rate is proportional to $(qE)^{2}$ and the sign of $qE$ is physical — a field that accelerates one charge decelerates the other, and the pair's production depends on the field's magnitude and not on a convention for the charge's sign. The corpus's Schwinger article is where the sign's survival is stated.

**The rule.** The sign survives wherever an odd number of vertices enters a *rate*, and it cancels wherever an even number enters an *amplitude*. That is the general statement, and 4.6, 5.1 and 7.4 are its three instances.

## The Calculation Written Out

**The fermion's vertex's normalisation.** The interaction term is $-\frac{2\pi q}{h}\bar\psi\tilde A_\Phi\psi$, and the corpus's spinor notation writes $\tilde A_\Phi$ as $\gamma^{\mu}A_\mu$. The vertex is the term's coefficient with the $2\pi/h$ absorbed into $q$'s definition, and the result is $-iq\gamma^{\mu}$.

**The scalar's three-point term.** Expanding the covariant derivative's square gives two cross terms, and the derivative's action on the external legs gives the sum $p+p'$. The factor is $-iq$ times the sum, and the factor of two is the binomial's.

**The seagull's coefficient.** The square term gives $(\frac{2\pi q}{h})^{2}\tilde A^{2}\tilde\Xi^{2}$, whose vertex is $2iq^{2}g^{\mu\nu}$. The two is the two ways the two photons can attach, and the $g^{\mu\nu}$ is the metric's contraction.

**The Ward identity's check.** Replacing $\epsilon_\mu$ by $k_\mu$ at the fermion's vertex gives $\slashed k$, and $\slashed k$ is the difference of the two fermion propagators. The difference telescopes along the fermion line, and the identity holds diagram by diagram.

**The scalar's check.** Replacing $\epsilon_\mu$ by $k_\mu$ gives $(p+p')\cdot k=p^{2}-p'^{2}$, which is the difference of the two scalar denominators. The difference cancels one propagator, and the residual is the seagull's term.

**Why the two checks are the same check.** Both are the statement that the derivative's action produces a difference of propagators. The fermion's difference is in the spinor space and the scalar's in the momentum space, and the structure is one.

## The Universality's Consequences

**The charge's uniqueness.** One $q$ in the derivative, one in the vertex, one in the current. A theory with two derivatives would have two, and the model's one derivative is what makes the vertex's charge the same as the current's.

**The anomalous moment's status.** At tree level $g=2$, and the loops generate the deviation. The deviation is not an independent coupling; it is a computed consequence, and the corpus's anomalous-moment article computes it. Universality is what makes the deviation a prediction.

**The seagull's necessity, restated.** The scalar's tree amplitude is not gauge-invariant without the seagull, and the seagull's coefficient is fixed by the same derivative. So the seagull is not a new coupling; it is the derivative's second-order term, and its coefficient is universality's.

**The Thomson limit, and the one thing it does not show.** At $|\vec p|\ll m$ the scalar's vertex $(p+p')^{\mu}\to2p^{\mu}$ and the seagull, being $O(q^{2})$ where the exchanges are $O(q)$, drops to subleading order. The amplitude then reduces to the scalar's Thomson limit, which is the fermion's Thomson formula with the spin sum's factor removed. **What it shows:** the two carriers' tree levels agree in the regime where their spin structure cannot be seen, so the agreement is the tree-level face of universality. **What it does not show:** that the two carriers are the same particle. They are not — one is a fermion and one is a scalar, and the loops are where the difference is measurable. A correspondence exported from a limit is a statement about the limit and about nothing beyond it, and the two-carrier article's temptation is to read it as an identity.

**The sign's rule.** An odd number of vertices in a rate leaves the sign; an even number in an amplitude cancels it. The rule follows from the vertex's $q$ and the amplitude's bilinearity, and 7.4's alternation is the statistics' version of the same counting.

## The Reader's Objections

**"Aren't the two vertices different, so why call them one?"** The vertices' *forms* differ because the carriers' kinetic terms differ. The vertices' *charges* are one because the derivative is one. Universality is a statement about the coefficient and not about the form, and the article's first sentence states it that way.

**"Why is the scalar's vertex momentum-dependent and the fermion's not?"** Because the scalar's kinetic term is second order and the fermion's is first. A first-order term's derivative acts on the field once, and the vertex has no momentum factor; a second-order term's acts twice, and the vertex has a sum.

**"Is the seagull's coefficient really fixed?"** Yes, by the gauge invariance of the amplitude. A different coefficient would leave the $u$-channel's residual uncancelled, and 4.6's computation is the demonstration.

**"Does the Ward identity hold off shell?"** It holds for the Green functions with the external legs' propagators attached, which is the form the renormalisation uses. For truncated amplitudes it holds on shell, and the two statements are the same identity in different clothes.

**"What breaks universality in the display?"** Nothing in the gauge sector: the display's gauge couplings are universal too. What differs is the number of them, and the display's three are three derivatives with three charges.

## Against the Display

**The display's vertices.** The quark–gluon, quark–photon and quark–$Z$ vertices each carry the corresponding coupling, and each is universal within its own gauge group. The model's single vertex is the display's abelian corner, and the corner's simplicity is the model's scope.

**What the display adds.** The non-abelian three-gluon and four-gluon vertices, which have no analogue here because the group is abelian. Their absence is the reason the model's diagrams have at most one matter loop, and 4.2's consequence is the absence's arithmetic.

**What the model adds.** The scalar's vertex and seagull, which the display has only for the Higgs. The model's charged scalar is elementary and stable, and its vertex is the display's scalar vertex without the symmetry-breaking background. The comparison is exact at the level of the vertex and different at the level of the spectrum.

## Summary

Two vertices, one charge. The fermion's is $-iq\gamma^{\mu}$ and momentum-independent; the scalar's is $-iq(p+p')^{\mu}$ plus a forced seagull. The one $q$ comes from the one covariant derivative, and universality is a consequence of the functional's structure rather than a fine-tuning. Universality buys the Ward identity, and the identity buys the transversality, the gauge cancellation and the seagull's necessity. The charge's sign survives in rates and cancels in amplitudes.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\gamma^{\mu}$ | the Dirac matrices |
| $p,p'$ | incoming and outgoing scalar momenta |
| $\epsilon_\mu$ | the photon polarisation |
| $k_\mu$ | the photon momentum |
| $\mathcal{M}^{\mu}$ | the amplitude with the polarisation stripped |
| $q$ | the one charge, in every vertex |

## Further Reading

- *The Model: One Lagrangian, Three Carriers, and One Charge*, the one derivative.
- *Scalar Electrodynamics at Tree Level: The Seagull and the Charge Sign*, the scalar's amplitudes.
- *Vacuum Polarisation for One Abelian Charge*, where the sign cancels.
- *The Schwinger Effect: Vacuum Persistence in a Constant Field*, where the sign survives.
