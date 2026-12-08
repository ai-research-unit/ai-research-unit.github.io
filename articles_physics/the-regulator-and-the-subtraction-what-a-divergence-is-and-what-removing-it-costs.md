# __The Regulator and the Subtraction: What a Divergence Is and What Removing It Costs__

----> <a href="../articles_physics_simplified/the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The two steps.** The chain of [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html) has, after the amplitude, two operations that make a computed number finite and one that records the residue: the **regulator**, which gives a divergent expression a provisional meaning, and the **subtraction**, which removes the divergent part and leaves a finite remainder that depends on a scale. The corpus performs both, in sections of other articles, and names neither. The regularization is a section of [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html); the shell is a section of [The Renormalization Group](the-renormalization-group-in-biquaternionic-form.html); the counterterm is a section of [The Beta Function as the Residue](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html); the coefficient that the residue produces is twelve articles in [The One-Loop Coefficient](../physics.html). A reader who wants to know what a divergence *is*, why its removal is legitimate rather than a trick, and what the removal costs, has four articles to assemble and no article that assembles them.

**The five statements**, in the order the article argues them.

- **A divergence is a property of the counting and not of a term.** The determinant is an infinite product of finite factors; the integral is a sum over infinitely many modes; every factor and every summand is finite and their number is not. This is why a divergence is not evidence that the theory is wrong, and it is also why the divergence has a shape — it is the shape of the counting.
- **No regulator preserves every symmetry, and the anomaly exists because of it.** Four regulators are tabulated by what each preserves and what each costs, and the table's diagonal statement is that the intersection of the preserved sets is empty. A symmetry that no regulator can preserve is a symmetry the quantum theory cannot keep, and that is a theorem about regulators rather than a nuisance about a computation.
- **The counterterm is a local density of the Lagrangian's own form, and the closure of the term list is what makes the subtraction possible.** This is the article's load-bearing sentence. [The Closure of the Term List](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html) closed the term list at dimension four; a subtraction needs a place to go; the closure is the place, and it is finite.
- **The subtraction point is a choice and the physics is not.** The scheme is the choice of what is subtracted where; the running is the statement that the point can be moved without moving any observable; the renormalization group equation is the bookkeeping of that statement.
- **The renormalised correlator is the bare one times a wavefunction constant and plus a counterterm, and what the coefficient buys without the subtraction is the running and only the running.** This is the one sentence the corpus has never written, and §*What $b_0$ Buys Without the Subtraction* is its argument.

**What the article is not.** It does not compute a divergent integral; every such computation in the corpus is an article's and each is cited. It does not derive the Seeley–DeWitt expansion, the zeta function's definition, the shell integration, or $b_0$; the four are named, used, and left where they are. It does not claim that renormalisation is a procedure without cost, and the last section says what the cost is.

## The Divergence Is in the Counting

**The one-loop term, and where its infinity sits.** The first quantum correction to the effective action is [The Generating Functional and the Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html)'s
$$
\Gamma_1[\tilde\Xi_{\mathrm{cl}}]=\frac{1}{4\pi}\,\mathrm{Tr}\log S^{(2)}[\tilde\Xi_{\mathrm{cl}}],
$$
and $\mathrm{Tr}\log S^{(2)}$ is a sum over the operator's spectrum. For the free scalar column the spectrum is labelled by the momentum, and a momentum is continuous: the sum is an integral over $\mathbb{R}^{4}$, of a logarithm of a polynomial in the momentum, and the integral diverges at large momentum. Each term of the sum is finite. The number of terms is not.

**The shape of the counting.** Two features of the counting fix the shape of the divergence, and both are structural.

*The degree.* A term at momentum $k$ contributes $\log(k^{2})$ in four dimensions, and the four-dimensional measure contributes $k^{3}dk$, so the integral behaves as $\int^{\Lambda}k^{3}\log k^{2}\,dk$. The degree of the divergence is read off the powers: it is the operator's mass dimension minus the dimension of the spacetime, and it is a property of the *term* and of the *measure* together. A divergence's degree is therefore the amount by which the counting exceeds the geometry, and it is not a property of the integrand alone.

*The locality.* The divergence is not spread over the momentum: it comes from the region where every loop momentum is large simultaneously, and in that region the integrand's dependence on the external momenta is a polynomial. A polynomial in the external momenta is a *local* functional of the field, and this is the fact that makes the whole of renormalisation work. It is the statement that the infinite part of a quantum correction is a term of the classical action's own type, and §*The Counterterm Is Local, and the Term List Is Why* is its consequence.

**The carrier of the divergence.** The precise object is a coefficient of the heat kernel, and the corpus already has it: the small-proper-time expansion
$$
G_{\mathrm{prop}}(r'_t)=\mathrm{Tr}\,\exp(-r'_tS^{(2)})\sim(4\pi r'_t)^{-d/2}\sum_{n}a_{n}{r'_{t}}^{n}
$$
of [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html), whose coefficients $a_n$ are local curvature polynomials of the operator. The divergence in $d=4$ is carried by $a_{2}$, and the statement that the one-loop divergence is local is the statement that $a_{2}$ is a polynomial in the field's derivatives and not a functional of the field's global shape. **The article uses this and does not derive it**: what it adds is the reading — $a_{d/2}$ is the *address* of the divergence in the term list, and §*The Counterterm Is Local, and the Term List Is Why* is the statement that this address is always occupied.

**Two consequences, stated once.** First, a divergence's degree is a *power counting* statement and not an analytic one: it counts dimensions and says nothing about whether the coefficient is zero. A theory may have a divergence of a given degree and a zero coefficient for it, and the corpus's own gauge coefficient has exactly that structure — the quadratic divergence the naive counting permits is absent, and its absence is a symmetry's statement, not a regulator's. Second, the divergence's locality is what distinguishes a *renormalisable* divergence from a non-renormalisable one: a local divergence can be absorbed into a term of the action and a non-local one cannot. Every divergence in a theory whose term list closes is local, and that is not a coincidence; it is the same closure read from the other side.

**Why this is worth stating first.** The alternative reading — that a divergence means the theory has failed — is available and is wrong, and the corpus's own texts invite it by apologising for the infinity. The infinity is the count of the modes exceeding the count the geometry allows, and the count's excess is finite in degree and local in form. Both properties are positive: they say that the unmanageable part of the calculation is small, in the precise sense of being spanned by finitely many terms of a list the theory already had.

## Four Regulators and What Each Preserves

**What a regulator is.** A regulator is a rule that replaces the infinite count by a finite one and is removed at the end. It is not a physical object and it is not unique; the physical statements are those that survive its removal, and a statement that depends on which regulator was used is a statement about the regulator.

**The table.** Four regulators are in use in the corpus and in the literature it transcribes. The entries are the standard ones and the article states them because they are the input to the diagonal statement below.

| regulator | what it does | preserves | costs |
|---|---|---|---|
| **sharp cutoff** | restricts the loop momentum to $\lvert k\rvert<\Lambda$, or a shell $\Lambda/b<\lvert k\rvert<\Lambda$ | unitarity, causality, the operator's reality | Lorentz invariance (the bound is not a scalar unless imposed on a scalar), gauge invariance in a gauge theory, and it generates power divergences that a dimensional scheme hides |
| **Pauli–Villars** | adds heavy regulator fields whose loops cancel the divergent ones | Lorentz invariance, gauge invariance at one loop, and the shift symmetry of the measure | unitarity, if the regulator fields carry the wrong-sign kinetic term or an indefinite metric; chiral symmetry, if the regulator mass is a Dirac mass; and the cancellation is a fine-tuning of the regulator's masses |
| **dimensional** | continues the loop integral to $d=4-2\epsilon$ and keeps the pole $\frac{1}{\epsilon}$ | Lorentz invariance, gauge invariance, and — with the 't Hooft–Veltman or Breitenlohner–Maison prescription — chiral invariance at one loop | supersymmetry, in general; the definition of the chirality operator $\mathsf{V}_{\mathrm{vol}}$ beyond one loop; the four-dimensional $\epsilon$ tensor; and power divergences are set to zero by construction, so a quadratic divergence is invisible rather than absent |
| **zeta function** | defines the product through the analytic continuation of $\zeta_{S^{(2)}}(s)$, as [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html) states | diffeomorphism invariance, gauge invariance, and the operator's spectral geometry | power divergences, again invisible; the notion of a mass shell, since the definition is spectral and not on shell; and the finite part is a scheme constant that must be fixed by hand |

**The diagonal statement.** Read the *preserves* column: no regulator preserves all of Lorentz invariance, gauge invariance, unitarity, chiral symmetry and supersymmetry at once. Read the *costs* column: each preserves what the others cost, and the costs are not commensurable — a broken unitarity is a theory whose probabilities do not add to one, and a broken gauge invariance is a theory that cannot be quantised as it stands. **The intersection of the preserved sets is empty**, and this is a fact about the four rules and not about the theories they regulate. The gauge entry is the one that is repairable, and the next section states the four repairs and their prices.

**Why that is a theorem and not a complaint.** Suppose a classical symmetry $G$ is such that no regulator preserving the rest can also preserve $G$. Then every regulated computation breaks $G$ by a term proportional to the regulator's parameter, and the term does not vanish as the regulator is removed — because if it did, the regulator could have been chosen to preserve $G$ after all. The surviving term is the **anomaly**, and its coefficient is physical precisely because it is the *same* in every regulator that breaks $G$. The corpus's two anomalies — the trace anomaly of [The Trace Anomaly](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html) and the conformal anomaly of [The Conformal Anomaly](the-conformal-anomaly-in-biquaternionic-form.html) — are the two faces of this argument, and the reason they are coefficients rather than ambiguities is that the breaking's residue is regulator-independent even though the breaking is not.

**The consequence for reading the corpus.** An article that computes a divergent quantity must say which regulator it used, and the corpus's articles do, unevenly. The zeta function appears in the determinant article; the sharp shell appears in the RG article; dimensional regularisation appears wherever a $\frac{1}{\bar\epsilon}$ is written, which is most of [The One-Loop Coefficient](../physics.html); and Pauli–Villars appears where a chiral symmetry is being preserved at one loop. **The article's rule is that a number is quoted with its regulator's name attached**, because a number without one is a number whose scheme dependence is unknown, and §*The Subtraction Point and the Scheme* is the reason that matters.

## Four Repairs of a Broken Invariance

**The empty intersection is not the end of the story for the gauge entry.** A cutoff that breaks a local invariance makes the regulated theory non-invariant, and a non-invariant regulated theory cannot be quantised *as it stands*. Four repairs are on record, each keeps the regulator, each restores the invariance in a different sense, and each has a price. This section states them because the corpus's own cutoff is a sharp momentum shell — the regulator that breaks local invariance — and a reader who is told only that the breaking is fatal will conclude, wrongly, that the corpus's regulator is unusable.

| repair | what is preserved, and in what sense | price |
|---|---|---|
| **Modified identity** | the effective average action satisfies a Slavnov–Taylor identity deformed by a term proportional to the cutoff insertion; the deformation vanishes as $k\to0$, so the ordinary identity is recovered in the infrared | every truncation must satisfy the modified identity at every scale; the symmetry is exact only at the endpoint of the flow |
| **Cutoff on invariants** | the regulator is built from a covariant Laplacian, or from the metric on the space of fields in the Vilkovisky–DeWitt construction, so the cutoff is a function of invariant data | the effective action becomes background-dependent, and the dependence is controlled by Nielsen identities rather than by the ordinary identity |
| **Deformed symmetry** | the regulated theory has an *exact* symmetry whose transformation depends on the regulator: nilpotent, but not a derivation, and with a Jacobian that is not one | the full field–antifield formalism, and a transformation that is no longer the naive one |
| **Gradient flow** | the fields are evolved by a gauge-covariant diffusion in an auxiliary flow time; the flowed correlators are finite and the Ward identities hold in their ordinary form | the flow is not a coarse-graining in the Wilsonian sense — it smears in the flow time rather than integrating out a shell — and the original theory is recovered only in the limit |

**The first repair is the one the corpus can use today.** A momentum cutoff with a modified identity is the standard construction of the effective average action: the flow equation is exact, the identity holds with a regulator term, and the regulator term is the price. Nothing in it is foreign to the corpus, whose renormalization-group article already writes the flow with an arbitrary regulator $R_{\imath}$ and already notes that the regulator is an input. What the modified identity adds is that the input is constrained: a truncation that violates it has broken the symmetry in a way that will not be repaired by the flow.

**The second repair is already in the corpus's vocabulary.** Imposing the cutoff on invariants moves the gauge dependence from the identity into the Nielsen identities, which state how the effective action responds to a change of the background or of the gauge-fixing condition. The corpus has an article on exactly that object, [The Nielsen Identity](the-nielsen-identity-and-the-gauge-dependence-of-the-effective-action-of-the-standard-model.html), so this repair needs no new machinery — only the observation that the gauge dependence it controls is the residue of a regulator that was chosen to be invariant.

**The third repair is the strongest statement and the most expensive.** If the transformation itself is allowed to depend on the regulator, the symmetry does not break at all: it survives exactly, and the regulated action plus the Jacobian of the transformation is invariant. The transformation that does this is nilpotent but does not satisfy the Leibniz rule, and its Jacobian is not one, so it is not a symmetry in the naive sense — it is a symmetry of the pair (action, measure) in the field–antifield formalism. The corpus has [BRST Symmetry in Biquaternionic Form](brst-symmetry-in-biquaternionic-form.html) and no antifield construction, so this repair is recorded here and is not available within the framework.

**The fourth repair is not a repair of the same kind, and saying so matters.** A gradient flow regulates composite operators: it defines a smeared field by a diffusion equation, shows that its correlators are finite, and leaves the ordinary Ward identities intact because the diffusion is gauge covariant. It is not a Wilsonian cutoff, and it does not integrate out anything; the connection between the two was established later, by exhibiting the flow as a particular exact renormalization-group equation. Its interest for this corpus is that a diffusion on fields is the one construction of the four that could plausibly be written *inside* the algebra, since the corpus already possesses dissipative evolution and a Laplacian on the module. That is a possibility and not a result.

**The diagnosis that unifies the first three.** In each of them the terms on the right-hand side of the modified identity are called *symmetry-breaking* terms, and they are not. They are the Jacobian of the change of variables from the ultraviolet fields to the infrared fields; the action's variation and the measure's variation cancel in the master equation, and what remains is the measure's share of the transformation. The practical consequence is a rule: **a non-vanishing remainder at finite cutoff is tested for being a Jacobian before it is called an anomaly.** An anomaly is a remainder that survives the removal of the regulator; a Jacobian is a remainder that does not.

**What this section changes in the corpus.** One sentence. the paragraph *The diagonal statement* said that a broken gauge invariance is a theory that cannot be quantised; it is a theory that cannot be quantised as it stands, and the four repairs are the ways it can be. The corpus's own sharp cutoff is therefore not disqualified by the empty intersection; it is disqualified only from being *the* cutoff at which a computation is finished, which is what the corpus's renormalization-group article already says when it pairs the sharp shell with a dimensional-regularisation cross-check.

## The Two Regulators the Algebra Can State

**What the algebra contributes.** The four regulators above are standard and none of them is the algebra's. Two of them, however, admit a statement in the corpus's own objects, and the statement is sharper than "the cutoff is a scalar".

**The biquaternion-norm cutoff is central.** The sharp cutoff is usually written as a condition on a Lorentz scalar, and the corpus has one: the biquaternion norm $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}$, which [The Renormalization Group](the-renormalization-group-in-biquaternionic-form.html) states is a **central** element — the product of a biquaternion with its conjugate is a complex scalar times $e_t$ and therefore commutes with everything. A cutoff is then the algebraic condition
$$
\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}\le\Lambda^{2},
$$
and its centrality is what makes it a *condition* rather than a frame-dependent inequality: a bound on a central scalar is the same bound in every frame of the algebra.

**It preserves the sector split, and the four standard regulators do not necessarily.** This is the algebra's one contribution to the article, and it is checkable. A regulator that is a condition on a central scalar commutes with the sector projections, so it acts on $\mathbb{B}_{\Phi}$ and on $\mathbb{B}_{\Psi}$ in the same way and cuts the same shell from each. A regulator imposed as a condition on one sector's components — a cutoff on the material momentum alone, or a Pauli–Villars field assigned to one sector — does not, and the asymmetry it introduces is a breaking of the split that no symmetry forbids and that therefore survives. **The rule is that a regulator must be stated centrally if the split is to be preserved**, and the corpus's own cutoff is, which is why the RG article's shell computation can factorise over the sectors at all.

**The Hermitian form's version of the same cutoff.** The second statement is that the cutoff need not pass through the Euclidean rotation. [The Renormalization Group](the-renormalization-group-in-biquaternionic-form.html) shows that the material wave biquaternion's Hermitian form is positive on the shell and gives the same bound without the continuation $\mathbb{B}_{\Phi}\to\mathbb{B}_{H}$. This matters for the article's subject in one way only: **a regulator that requires the Wick rotation in order to be defined is a regulator that does not exist for a Lorentzian theory**, and the Hermitian-form version is the same cutoff without that dependence. The corpus's Euclidean articles are therefore not the only place the cutoff can be written, and the distinction is worth keeping because the axioms of [The Wightman Axioms](the-wightman-axioms-fields-as-distributions-the-spectrum-condition-and-the-reconstruction.html) are stated on the Lorentzian side.

**The zeta function's version.** The second regulator the corpus states algebraically is the zeta function of a module operator, and its algebraic content is the one [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html) records: the determinant on the module is a determinant on eight real dimensions, and the zeta function's value is a *number* only after the operator's spectrum is fixed, which for a module operator means after the carrier's rung is fixed. The regulator is therefore rung-relative, exactly as the trace is, and an article that writes a zeta-regularised number without saying which rung produced it has written a number without a subject.

## The Counterterm Is Local, and the Term List Is Why

**The load-bearing sentence.** The subtraction removes the divergent part of a correction by adding to the action a term that cancels it, and the term must be **local** and of the **density's own form**. Both adjectives are consequences of §*The Divergence Is in the Counting*: the divergence is local because it comes from the large-momentum region where the external dependence is polynomial, and it is of the density's form because a polynomial in the fields and their derivatives is what a density is.

**The four declarations, and which one the counterterm must satisfy.** [The Lagrangian of a Model: Four Declarations](the-lagrangian-of-a-model-four-declarations-fix-one-density.html) fixes a density by four declarations — the carrier roster, the group and its representations, the field content and its reality type, the coefficients — and three filters: invariance, the closure count, and the residue. A counterterm is a density and must satisfy the same four declarations:

- **the carrier roster**, unchanged: a counterterm introduces no new carrier, because it is built from the fields the model already has;
- **the group and its representations**, unchanged: a counterterm that broke the gauge group would not cancel a divergence of a gauge-invariant theory, since the divergence itself is invariant;
- **the field content and its reality type**, unchanged: the counterterm is Hermitian because the action is and the divergence is real, and it carries each field in the slot the model gave it;
- **the coefficients**, and here it differs: the coefficient is neither forced, nor required, nor declared — it is *computed*. It is the residue of the divergence, and it is the one coefficient in a model that the theory computes rather than choosing.

**The closure is what makes this possible.** [The Closure of the Term List](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html) ends the search for density terms at dimension four, and its argument is dimension, locality and count. The consequence for the counterterm is immediate and is the reason the article exists:

> Because the term list is finite and closed, the set of possible counterterms is finite and closed. The subtraction therefore has *a place to go*, and it has only finitely many places. That is what makes renormalisation a procedure rather than an infinite regress.

**What the alternative looks like.** A theory whose term list does not close needs a new counterterm at every order — a term of dimension six at one loop, eight at two, and so on — and each new counterterm carries a coefficient that must be measured. The theory then makes no prediction beyond the order at which its coefficients have been measured, and the failure is not that it is divergent but that its divergence has nowhere finite to go. This is the precise sense in which gravity and the four-fermion interaction are non-renormalisable and the Standard Model is not, and it is a statement about the closure of a list and not about the size of a divergence.

**The counterterm is not a fudge, and the article says why in three steps.** (i) The divergent part is local and the term list is closed, so the counterterm is a term the model could have written from the beginning; (ii) the coefficient is the residue, so the counterterm is determined and not chosen; (iii) the *finite* part of the correction is not removed, and it is the finite part that carries the physics. A subtraction that removed the finite part as well would be a subtraction that removed the prediction, and no scheme does that — which is the statement §*The Subtraction Point and the Scheme* makes precise.

**One thing the counterterm cannot do.** It cannot restore a symmetry that the regulator broke and that the divergence broke with it. If the regulator breaks a chiral symmetry, the divergence contains a term that violates it, the counterterm that cancels the divergence violates it too, and the coefficient of the violation is the anomaly. **A counterterm restores a divergence's cancellation and never a symmetry's preservation** — the two are different problems, and the corpus's anomaly articles are about the second. Keeping them apart is what stops "the theory is renormalisable, so its symmetries survive" from being read off §*The Counterterm Is Local, and the Term List Is Why*; the inference is invalid and the anomaly is the counter-example.

## The Subtraction Point and the Scheme

**The subtraction point.** The counterterm is fixed by a condition at a scale. The simplest statement is that a correlation function at a chosen momentum configuration takes its tree-level value there,
$$
\Gamma^{(2)}(p)\Big|_{p^{2}=\mu^{2}}=\text{the tree value},
$$
and the scale $\mu$ is the **subtraction point**. The condition is a choice: nothing in the theory picks $\mu$, and the theory must therefore be independent of it. That independence is the content of the next paragraph.

**The scheme.** A **scheme** is the rule that says what is subtracted where. The corpus uses three without always naming them: *momentum subtraction*, which is the condition above; *minimal subtraction*, which removes the pole $\frac{1}{\epsilon}$ and nothing else; and *modified minimal subtraction*, which removes the pole together with the constant $\log4\pi-\gamma_{E}$ that always accompanies it in dimensional regularisation. The three differ by a finite local term, and the difference is a reparametrisation of the coupling: a coupling in one scheme is a power series in the coupling of another, with no dimensionful parameter, which is the relation [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) uses in its four-line argument.

**The running.** Because the subtraction point is a choice, a change of $\mu$ must be compensated by a change of the coupling, and the compensation defines the beta function:
$$
\beta_{g}=\mu\frac{dg}{d\mu}.
$$
The statement is not that the coupling depends on the scale — a coupling is a parameter and parameters do not run — but that the *parametrisation* of a fixed physics by a scale-dependent number is the only way to keep the counterterm's finite part at zero. **The physics does not run; the description does**, and the article says so because the opposite reading is common and it makes the running look like a physical process.

**What the scheme fixes and what it cannot.** The scheme fixes the finite part of every counterterm, and therefore the value of every renormalised coupling at every scale in that scheme. It cannot fix the *residue*: the first two coefficients of the beta function are the same in every mass-independent scheme, as [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) proves in four lines, and the third is not. So a scheme-dependent statement is a statement about a coefficient's value, and a scheme-independent one is a statement about the first two residues — and **the article's rule is that a claim which survives only in one scheme is quoted as such**, which is the same rule as §*Four Regulators and What Each Preserves*'s, applied one level up.

**The equation.** The independence of the physics from $\mu$ is the **renormalization group equation**, and it is an equation rather than a slogan:
$$
\Big(\mu\frac{\partial}{\partial\mu}+\beta_{g}\frac{\partial}{\partial g}+n\gamma\Big)G_n^{\mathrm{ren}}(p;g,\mu)=0,
$$
with $\gamma$ the field's anomalous dimension — the residue of the wavefunction counterterm. The equation is the statement that $G_n$ as a function of $(p;g,\mu)$ is constant along a curve in the $(g,\mu)$ plane, and the curve is the running. **The article does not solve it**: [The Renormalization Group](the-renormalization-group-in-biquaternionic-form.html) does, and §*What $b_0$ Buys Without the Subtraction* is about what the solution means.

**One statement about the algebra.** The equation factorises over the sectors exactly when the counterterms do, which is exactly when the regulator is central — §*The Two Regulators the Algebra Can State*'s condition, one level up. A non-central regulator introduces a sector-mixing counterterm, and the factorised equation is then an approximation whose error is the mixing. **The corpus's chain is therefore consistent only if its regulator is central**, and this is the one place in the second half where the sector split constrains a computational choice rather than a structural one.

## The Renormalised Correlator

**The definition.** The renormalised correlator is the bare one, computed with the regulator, with the wavefunction constants divided out of each leg and the counterterm added:
$$
G_n^{\mathrm{ren}}(x_1,\ldots,x_n;g,\mu)=Z_{\phi}^{-n/2}\,G_n^{\mathrm{bare}}(x_1,\ldots,x_n;g_{0};\Lambda)\Big|_{\text{+ counterterm}},
$$
and the finite limit as $\Lambda\to\infty$ (or $\epsilon\to0$) exists by construction, because the counterterm was chosen to cancel the divergence exactly. Three statements about this definition matter and the article states them in order.

*It is finite.* The limit exists for every $n$ at every order in the loop expansion, provided the term list closes. The proof is the induction: the one-loop divergence is local and closed (that is $a_{2}$ and the closure), so one subtraction makes the one-loop correlators finite; the two-loop divergence is then local in the *renormalised* theory, so the same argument applies; and the induction terminates because the term list does.

*It is not unique.* A different scheme is a different finite part of the same counterterm, and therefore a different $G_n^{\mathrm{ren}}$ at the same $(g,\mu)$. The difference is a local term multiplied by a power of the coupling, and it vanishes at the order at which the scheme's first difference appears. **The non-uniqueness is a statement about the finite part and not about the divergence**, which remains the same object in every scheme once the regulator is fixed.

*It is the object the amplitude was already using.* The chain's rung 6 amputation divides out the external propagators, and those propagators are $G_2^{\mathrm{ren}}$: the wavefunction constant $Z_{\phi}$ is exactly what amputation's residue removes, which is why [The Expectation Value and the Correlation Function](the-expectation-value-and-the-correlation-function-from-the-vacuum-expectation-to-g-n.html) records that the residue at the pole is $\sqrt{\mathcal Z}$ per leg and that the amplitude does not depend on it. **The article's contribution here is the identification: the $\mathcal Z$ that LSZ divides out and the $Z_{\phi}$ that the subtraction fixes are one constant**, and the amplitude's independence of the scheme is the statement that the two cancel.

**What "finite" does not mean.** A finite correlator is finite at each order in the loop expansion and at each order in the momentum. It is not finite as a function of momentum — it has poles and cuts, and the poles are the particles — and it is not finite uniformly in $n$, since the loop expansion is asymptotic. The corpus's articles use "finite" in the first sense, and the article says which sense is meant because the three are routinely confused. **A renormalised theory is a theory whose perturbative coefficients are finite**, and the statement says nothing about the convergence of the series they form.

**The one place the count shows.** For the central scalar column the trace in $\Gamma_1$ is over eight real dimensions, so the per-mode contribution to $\mathrm{Tr}\log S^{(2)}$ carries the factor that [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html) computes, and the divergence inherits it. **The counterterm's coefficient therefore carries the module's dimension**, and a computation that quotes a residue without it has silently used a different column. This is the same warning as the trace rule of [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html)'s conventions, applied to the subtraction rather than to the action.

## What $b_0$ Buys Without the Subtraction

**The question.** [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) shows that $b_0$ and $b_1$ are the same in every mass-independent scheme, and the corpus quotes $b_0$ in a dozen places. The question the article has to answer is what a number that survives every scheme actually tells you, given that the subtraction has not been performed.

**The answer, in one sentence.** $b_0$ gives the *running* and only the running: it fixes how the coupling varies with the scale, and it does not fix the value of the coupling at any scale. The first is a scheme-independent statement and the second is a measurement.

**The running, exactly.** At one loop the equation integrates to
$$
\frac{1}{g^{2}(\mu)}=\frac{1}{g^{2}(\mu_0)}+\frac{b_0}{8\pi^{2}}\log\frac{\mu}{\mu_0},
$$
or, in the form the corpus quotes, with $\alpha=g^{2}/4\pi$,
$$
\alpha(\mu)=\frac{\alpha(\mu_0)}{1+\frac{b_0}{2\pi}\alpha(\mu_0)\log\frac{\mu}{\mu_0}} .
$$
The equation has one free constant, and the constant is $\alpha(\mu_0)$ — one number, measured once, at one scale. Everything the equation says about *other* scales follows from $b_0$ and from that one number, and nothing else does. **$b_0$ is the coefficient of the approach and $\alpha(\mu_0)$ is the starting point**; a theory with $b_0$ and no measurement has a direction and no position.

**Why this is the sentence the corpus has never written.** The corpus's running articles state $b_0$, integrate, and quote the resulting line — correctly. What they do not say, in one place, is that the line's *slope* is a prediction and its *intercept* is not, so that a reader can come away believing the one-loop line predicts the coupling. [One Measurement, One Line](one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase.html) is the article that says the measurement is imported; this section says the same thing from the coefficient's side, and the two statements are one.

**What $b_0$ does buy, itemised.** Three things, and they are all statements about structure.

- **The sign, and therefore the direction.** $b_0>0$ is asymptotic freedom and $b_0<0$ is a Landau pole, and the sign is scheme-independent, so the statement "this coupling weakens at short distance" is a prediction of the coefficient alone. [The Direction of the Running](the-direction-of-the-running-what-the-sign-of-b-zero-says-and-what-it-does-not.html) states it and its limits.
- **The existence and location of a fixed point**, when $b_0$ vanishes and $b_1$'s sign decides; the two-loop fixed point is read from $b_1$, which is also scheme-independent, and the corpus's conformal articles use it that way.
- **The size of the truncation.** A one-loop line differs from a two-loop line by a term of relative order $b_1\alpha/b_0$, which is the "two per cent" that [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) explains is an estimate and not a computation. The estimate is a statement about the expansion's first neglected term and is therefore available without the subtraction — but it is an estimate and is labelled one.

**What it does not buy.** The value, at any scale, including the one at which it was defined; the number of decades over which the one-loop line is accurate, which requires the estimate above and a tolerance; and any statement at all about a quantity that is not the coupling — a mass, a mixing angle, a cross section — since those run with their own anomalous dimensions and are not governed by $b_0$. **The article's rule: a $b_0$ without a measurement is a direction, and a direction is not a prediction of a number.**

## What Is Established and What Is Interpretation

**Established.** The reading of a divergence as a property of the counting, with its degree and its locality; the Seeley–DeWitt coefficient $a_{d/2}$ as the divergence's address in the term list; the emptiness of the intersection of the regulators' preserved sets, and the anomaly as its residue; the centrality of the corpus's cutoff and its preservation of the sector split; the counterterm's satisfaction of the four declarations with a computed coefficient; the finiteness of the renormalised correlator and its non-uniqueness in the finite part; the identification of LSZ's $\mathcal Z$ with the subtraction's $Z_{\phi}$; and the one-loop integrated running, with $b_0$'s three purchases and its one non-purchase.

**Standard, transcribed.** The four regulators and their properties; the Seeley–DeWitt expansion; the zeta function's definition; the Callan–Symanzik equation; the scheme-independence of the first two coefficients; and the induction that makes the renormalised correlators finite. The corpus imports all six and the article names them as imports.

**Interpretation.** The reading of the running as a statement about a description rather than about a physical process, and the reading of the counterterm as "a term the model could have written from the beginning". Both are readings: the mathematics needs a scale-dependent parametrisation and a local subtraction, and the physical language is what the article adds.

**The cost, stated plainly.** Renormalisation costs three things and the article ends by naming them, because a section that removed a divergence without saying what it cost would be the kind of article this one exists to replace. It costs **a finite number of measurements** — one per coefficient of the closed term list, which is the theory's whole predictive budget; it costs **a scale**, which is a choice and must be carried through every prediction; and it costs **the symmetries the regulator could not keep**, which appear as anomalies and are not removable. The first is the price of predictivity, the second the price of a scheme, and the third the price of quantising a classical symmetry at all.

## Summary

A divergence is the count of modes exceeding the count the geometry allows: each term is finite, their number is not, the excess has a degree read off the dimensions and a locality read off the large-momentum region. No regulator preserves every symmetry — the four tabulated here each preserve what the others cost — and the empty intersection is why an anomaly is a theorem rather than a nuisance. The corpus's own cutoff is a condition on a central scalar, which is what makes it preserve the sector split, and its Hermitian-form version needs no Euclidean rotation. The counterterm is local and of the density's own form, and it is the closure of the term list that gives the subtraction a finite place to go; that closure, and not the smallness of any divergence, is what makes a theory renormalisable. The subtraction point is a choice, the scheme is what is subtracted where, and the physics is independent of both — which is the renormalization group equation. The renormalised correlator is finite, scheme-dependent in its finite part, and the same object LSZ already divides by. And what $b_0$ buys without the subtraction is the running and only the running: a direction, not a position.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Lambda$ | the regulator's scale; $\Lambda/b$ the inner edge of a shell |
| $a_{n}$ | the Seeley–DeWitt coefficients of $S^{(2)}$; $a_{d/2}$ carries the $d=4$ divergence |
| $\mu$ | the subtraction point |
| $Z_{\phi}$, $\mathcal Z$ | the wavefunction constant of the subtraction, and the residue LSZ divides out — one constant |
| $\beta_{g}$ | $\mu\,dg/d\mu$, the beta function |
| $\gamma$ | the anomalous dimension, the residue of $Z_{\phi}$ |
| $b_0,b_1$ | the first two beta-function coefficients, scheme-independent |
| $G_n^{\mathrm{ren}}$ | the renormalised correlator |

## Further Reading

- [The Functional Determinant in Biquaternionic Form](the-functional-determinant-in-biquaternionic-form.html), for the zeta function and the heat-kernel coefficients used here.
- [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html), for the shell, the integration of a mode, and the solution of the equation.
- [The Second Coefficient: Why $b_0$ and $b_1$ Are Scheme-Independent](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html), for the four-line argument and the "two per cent".
- [The Beta Function as the Residue of a Counterterm](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html), for the residue and the running in the corpus's chart.
- [The Chain After the Action: From the Integral to the Cross Section](the-chain-after-the-action-from-the-integral-to-the-cross-section.html), for where these two rungs sit.
