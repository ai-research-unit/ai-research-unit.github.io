# __The Background-Field Method: The Split, the Background Covariant Derivative and the Gauge-Invariant Effective Action__

----> <a href="../articles_physics_simplified/the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The problem the method solves.** The effective action of a gauge theory is not a gauge-invariant object. $\Gamma[\tilde A]$ is computed by fixing a gauge, and the fixing breaks the symmetry: at one loop $\Gamma$ depends on the gauge parameter $\xi$, and at every order it depends on the gauge choice. That is not an error — the effective action is the Legendre transform of a functional of a source, and the source is not gauge-covariant either — but it makes $\Gamma$ a poor object to compute, because a number extracted from it must be shown to be $\xi$-independent afterwards. The **background-field method** is the technique that computes a *different* effective action, one which is invariant by construction, with one diagram where the ordinary quantisation needs three.

**What the article is.** The general statement of the technique, in the corpus's objects, with the existing computation kept where it is. [The Background-Field Gauge: $11C_A/3$ in One Self-Energy](the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.html) is the corpus's one use of the method — 1,320 words, one number — and it is correct and it is an *instance*. This article is the technique that the instance applies: the split, the background covariant derivative, the invariance, the Ward identity, and the general reason a single self-energy suffices. **Nothing here recomputes $11C_A/3$**; the instance is cited for the number and the article supplies what the instance assumes.

**The four statements**, in the order the article argues them.

- **The split is available because a connection lives on an affine space.** $\tilde A=\tilde B+\tilde a$ is not an approximation and not a choice of coordinates on a group; it is the statement that the difference of two connections is a tensor. In the algebra this is literal: $\mathfrak{k}$ is a vector space, so the sum of two of its elements is one of its elements, and the split needs no exponential.
- **The gauge fixing is of the fluctuation, against the background's derivative.** Fixing $\frac{1}{2\xi}\big(\tilde D(\tilde B)\tilde a\big)^{2}$ breaks the *quantum* gauge symmetry and preserves the *background* one, and this trade is the whole of the method.
- **$\Gamma[\tilde B]$ is invariant under background transformations; $\Gamma[\tilde A]$ is not invariant under any.** The two objects are different functionals and the difference is not a technicality — it is the reason the method's numbers are easier to trust and the reason they are not the ordinary ones.
- **The Ward identity that follows makes the coupling's renormalisation the background field's wavefunction renormalisation**, $Z_{g}=Z_{B}^{-1/2}$, so one self-energy gives the one-loop coefficient with no vertex constant. That is what the instance does for $\frac{11}{3}C_A$.

**What the article is not.** It is not a derivation of the instance's number, which the instance derives. It is not the theory of the gauge dependence of the ordinary $\Gamma$, which is [The Gauge Promotion, the Anomaly and the Axioms](../physics.html)'s and, at the Standard Model's rung, the Nielsen identity's. And it does not claim that the background-field effective action is *the* effective action: it is a different functional, related to the ordinary one by a field redefinition, and §*What the Method Does Not Do* says exactly how.

## The Split, and Why It Is Available

**Two connections, and their difference.** A connection is not an element of a vector space; the set of connections on a bundle is an affine space, and the difference of two connections is a section of the adjoint bundle — a tensor. The practical consequence is that
$$
\tilde A=\tilde B+\tilde a
$$
is exact and global: $\tilde B$ is the **background**, $\tilde a$ the **fluctuation**, and no exponential, no geodesic and no perturbative expansion is involved in writing the sum. The split is a choice of origin in an affine space, and a choice of origin is always available.

**In the algebra this is literal.** The corpus's connection is a $\mathfrak{k}$-valued object — [The Covariant Derivative and Connection](the-covariant-derivative-and-connection-in-biquaternionic-form.html) and [Non-Abelian Connections in Biquaternionic Form](non-abelian-connections-in-biquaternionic-form.html) state the structure — and $\mathfrak{k}$, the vector part, is a real vector space of dimension three per generator slot. The sum of two of its elements is an element of it, so the split is an equation in the algebra and not a statement about a manifold. **This is one of the places where the framework is simpler than the general theory and the simplicity is real**: the affine structure of the connection space is invisible in the abstract treatment and immediate here, because the algebra is a vector space and every linear combination of connections is a connection.

**What the split is not.** It is not a split of the *gauge group*: $\tilde B$ and $\tilde a$ are not a subgroup and a coset element, and the split does not require the group to be a product. It is also not a split of the field into a classical and a quantum part in the sense of [The Generating Functional and the Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html)'s classical field: $\tilde B$ is a *fixed external* configuration, not the source-derivative of a functional, and the integration at the end will be over $\tilde a$ alone with $\tilde B$ held. The two uses of the word "background" are different and the article keeps them apart, because a reader who confuses them will look for a Legendre transform where there is none.

**What the split costs.** The split breaks the manifest covariance of the *quantum* field: $\tilde a$ transforms homogeneously and not as a connection, so a vertex with one $\tilde a$ and one $\tilde B$ is not the same object as a vertex with two $\tilde a$'s. The cost is paid in the Feynman rules, which now carry two kinds of leg, and it is repaid in the invariance of the result. **The method is a trade of manifest symmetry in the intermediate steps for manifest symmetry in the answer**, and that is the sentence that makes the rest of the article intelligible.

## The Background Covariant Derivative

**The object.** With the split, there are two derivatives and they must not be confused:

$$
\tilde D(\tilde A)=\partial+\mathrm{ad}_{\tilde A},
\qquad
\tilde D(\tilde B)=\partial+\mathrm{ad}_{\tilde B},
\qquad
\tilde D(\tilde A)=\tilde D(\tilde B)+\mathrm{ad}_{\tilde a},
$$

where $\mathrm{ad}$ is the inner derivation of [A Matrix-Valued Charge Cannot Be Contracted](a-matrix-valued-charge-cannot-be-contracted-three-couplings-and-the-operation-the-matrix-rung-uses-instead.html), and the third relation is exact because $\mathrm{ad}$ is linear. The **background covariant derivative** is $\tilde D(\tilde B)$: covariant with respect to the background alone, and it treats the fluctuation as a matter field in the background's representation.

**Why the distinction is forced.** The gauge-fixing term must be a function of $\tilde a$ alone, or it would fix the background's gauge as well and destroy the invariance the method exists to preserve. But a term built from $\partial\tilde a$ alone is not background-covariant: under $\tilde B\to\tilde B_{\tilde U}$ it transforms inhomogeneously. The only combination that is a function of $\tilde a$ alone and transforms homogeneously is $\tilde D(\tilde B)\tilde a$, and the gauge-fixing term is therefore
$$
\mathcal L_{\mathrm{gf}}=\frac{1}{2\xi}\Big\langle\tilde D(\tilde B)\tilde a,\ \tilde D(\tilde B)\tilde a\Big\rangle ,
$$
with the pairing the rung's. **The term's form is forced by two requirements that pull in opposite directions**, and the resolution is the background derivative. This is the technical heart of the method and it is worth stating as such: the gauge fixing is not chosen for convenience; it is the unique term of the required type.

**The ghost term follows the same rule.** The Faddeev–Popov determinant of the fixing is a determinant of $\tilde D(\tilde B)\tilde D(\tilde A)$, and the ghost action it produces is background-covariant by construction. At the matrix rung the ghosts are the representative-plus-ghost structure of [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html), and the count is the rung's: fifteen at $\mathrm{SU}(4)$. **The article records the ghost's share of the number without computing it** — the instance computes it, $\frac16C_A$ — and it records the general fact that the ghost's coupling to the background is fixed by the same covariance that fixed the gauge-fixing term.

**One consequence worth naming.** Because $\tilde D(\tilde B)$ is the only derivative in the fluctuation's quadratic part, the fluctuation's propagator is the inverse of an operator built from the background, $\big(-\tilde D(\tilde B)^{2}+\cdots\big)^{-1}$, and it therefore depends on $\tilde B$. That dependence is what makes the one-loop determinant a functional of the background rather than a number, and it is what makes the method's computation a computation of $\Gamma[\tilde B]$ rather than of a constant.

## What Is Invariant and What Is Not

**The background transformation.** Under a gauge transformation with parameter $\tilde\theta$, the background and the fluctuation transform as
$$
\tilde B\ \longmapsto\ \tilde B_{\tilde U}=\tilde U\tilde B\tilde U^{-1}+\tilde U\partial\tilde U^{-1},
\qquad
\tilde a\ \longmapsto\ \tilde U\tilde a\tilde U^{-1},
$$
the first as a connection and the second as a tensor. The pair of rules is exactly what the split can support, and it is what the gauge-fixing term above was built to respect.

**The invariance statement, and its precise scope.** The generating functional is
$$
Z[\tilde B]=\int\mathcal{D}\tilde a\;\exp\big(i\theta_{\mathrm{act}}[\tilde B+\tilde a]+i\theta_{\mathrm{gf}}+i\theta_{\mathrm{ghost}}\big),
$$
and because the measure, the action, the gauge fixing and the ghost term are all invariant under the simultaneous transformation above, $Z[\tilde B]$ is invariant and so is its logarithm:
$$
\Gamma[\tilde B]=-i\frac{1}{2\pi}\log Z[\tilde B]
\qquad\text{is invariant under}\qquad
\tilde B\longmapsto\tilde B_{\tilde U}.
$$
This is the method's claim, and its scope has to be stated with the same care as the claim: $\Gamma[\tilde B]$ is invariant under **background gauge transformations**, which act on $\tilde B$ and on $\tilde a$ together, and not under transformations of $\tilde B$ alone. The distinction is not pedantic — a transformation of $\tilde B$ alone is not a symmetry of the integrand, since the gauge fixing depends on $\tilde B$ — and it is the difference between the method's statement and a false one.

**The ordinary effective action is not invariant under anything.** $\Gamma[\tilde A]$ is the Legendre transform of a functional of a source, and the source is not gauge-covariant, so $\Gamma[\tilde A]$ depends on the gauge: explicitly on $\xi$, and implicitly on the gauge choice through the ghost sector. **The corpus must not write "the effective action is gauge invariant"**; the correct sentence is that the background-field effective action is invariant under background transformations, and that the ordinary one is not invariant at all. [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html)'s conventions list this as a trap and this section is the trap's content.

**Why the two functionals differ, and by what.** They are related by a field redefinition: the ordinary $\Gamma$ evaluated at $\tilde A=\tilde B$ is not $\Gamma[\tilde B]$, and the difference is a term proportional to the equation of motion, which vanishes on shell. So the *on-shell* values agree and the off-shell functionals do not. This is the reason the method's numbers are trustworthy for $S$-matrix elements and the reason its effective potential is *not* the ordinary one: the potential is an off-shell object, and a reader who substitutes one for the other will get a gauge-dependent answer from one route and a gauge-independent one from the other. **The article states the relation because it is the one place where the method's convenience could be mistaken for the method's result.**

**A statement about the algebra's own structure.** The invariance above is an invariance of the *matrix rung's* trace, because it is the trace that must be invariant for the action to be. At the matrix rung the trace is fifteen-plus-sixteen — the representative and the ghost — and the invariance of that trace under conjugation is cyclicity itself, $\operatorname{tr}(gXg^{-1})=\operatorname{tr}X$, the statement of *Algebra and Element Conventions*. So the method's invariance has an algebraic witness in the corpus, and the witness is the cyclicity of the rung's trace. The article records it because a reader who wants to check the invariance without a diagram can check it there.

## The Ward Identity, and Why One Diagram Is Enough

**The identity.** The invariance of $\Gamma[\tilde B]$ under background transformations is, differentiated once, a Ward identity relating the two-point function to the three-point function of the background field. In the language of the renormalisation constants it says that the coupling's constant, the background field's constant and the vertex's constant are not independent:
$$
Z_{g}\,Z_{B}^{1/2}=1
\qquad\Longleftrightarrow\qquad
Z_{g}=Z_{B}^{-1/2}.
$$
The relation is the statement that a single constant normalises the $F^{2}$ term: the invariance forbids a separate vertex renormalisation, because a separate one would be a term the identity excludes.

**Why that is the whole of the method's economy.** In the ordinary quantisation the coupling's constant is $Z_{g}=Z_{1}Z_{3}^{-3/2}$, with $Z_{1}$ the triple vertex's and $Z_{3}$ the gluon's, and the beta function is assembled from a combination of three constants plus a Slavnov–Taylor relation. In the background method it is one constant, and the one constant is the background field's wavefunction. **The economy is not a labour-saving device; it is a statement about which objects the symmetry ties together**, and the instance's 1,320 words are what the economy looks like when it is spent: one self-energy, one pole, one number.

**What the identity does not say.** It does not say the ordinary vertex correction is zero, and it does not say the ordinary and background self-energies are equal. They are not: the ordinary self-energy's transverse part is $-\frac53C_A$ and the background one is $\frac{11}{3}C_A$, and the difference is exactly the $2C_A$ that the ordinary quantisation supplies from the vertex. **The identity says that the *sum* which the ordinary route assembles is a single object in the background route** — the vertex's share is absorbed into the field strength's by the invariance — and the instance's §*The Reconciliation* is the arithmetic of that absorption, done once, side by side.

**The consequence for reading the corpus.** The corpus publishes both computations and both are correct. A reader who notices the two numbers differ by $2C_A$ has found the article the corpus needed and did not have: the difference is not an error and not a convention, it is the difference between a self-energy that carries the vertex's share and one that does not. **The general statement is that the background self-energy is the whole coefficient and the ordinary one is a proper part of it**, and the part is fixed by the identity above.

## The Instance, Cited

**What the instance contains.** [The Background-Field Gauge](the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.html) states the identity, computes the one-loop $BB$ two-point function, obtains
$$
\Pi_{BB}\Big|_{\mathrm{pole}}=\frac{11}{3}C_A\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon},
\qquad
Z_{B}=1-\frac{11}{3}C_A\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon},
\qquad
b_0=\frac{11}{3}C_A,
$$
and reconciles the result with the ordinary route's $\frac53C_A$ plus $2C_A$. It records the ghost's $\frac16C_A$ share and the transparence and $\xi$-independence of the sum.

**What this article adds, and what it does not.** It adds the four statements above — the split's affine origin, the gauge fixing's forced form, the invariance's scope, and the identity's content — which the instance uses and does not state. It adds the algebraic witness, the trace's cyclicity at the rung. It does **not** add the number, the topology of the three diagrams, or the reconciliation; all three are the instance's and are cited. **The division of labour is the article's own claim about how the corpus should read the pair**: the instance is what the method costs, and the article is what the method is.

**What a reader should take from the pair.** Three things. First, that the coefficient $\frac{11}{3}C_A$ has now been obtained by three independent routes — the ordinary quantisation's sum, the background field's single self-energy, and the NSVZ exact theorem of [The Gauge Coefficient from NSVZ](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html) — and that the three agreeing is the strongest check the corpus has on any one-loop number. Second, that the method is *general*: it applies to any gauge theory, at any rung, and the corpus's other coefficients are computable the same way even where it has not done so. Third, that the method's invariance is not the ordinary effective action's, so a reader who wants the effective *potential* must not take it from here.

## What the Method Does Not Do

**It does not make the ordinary effective action gauge invariant.** It computes a different functional. The ordinary $\Gamma[\tilde A]$ remains $\xi$-dependent and remains the object a Legendre transform of a source produces; the method's $\Gamma[\tilde B]$ is invariant and is not that object off shell. The relation between them is a field redefinition plus an equation-of-motion term, and §*What Is Invariant and What Is Not* states it.

**It does not remove the gauge dependence of physical quantities' intermediate steps.** The background computation has its own $\xi$, and the $\xi$-independence of the *result* is the Ward identity's statement and not a triviality: it happens because the $\xi$-dependent parts of the quantum-gluon and ghost loops cancel, and the cancellation is exactly what the identity enforces. An article that wrote "the background field removes the gauge dependence" would be writing the conclusion without the mechanism.

**It does not extend to a background that is not a connection.** The split needs $\tilde B$ to be a connection, because the gauge-fixing term needs a covariant derivative of the fluctuation and the covariance needs $\tilde B$'s transformation law. A background that is a scalar or a spinor does not support the method, and the corpus's scalar computations are ordinary ones for that reason.

**It does not give the effective potential's gauge dependence, and that is a real gap.** The effective potential is the off-shell part of $\Gamma$ at constant field, and its gauge dependence is governed by the **Nielsen identity**, which is a different identity from the background Ward identity and is the Standard Model pack's subject. **The article names the gap and points at it** rather than closing it, because closing it here would duplicate an article that owns it.

## What Is Established and What Is Interpretation

**Established.** The availability of the split as a consequence of the affine structure of the connection space, and its literal form in the algebra; the forced form of the gauge-fixing term; the invariance of $\Gamma[\tilde B]$ under background transformations and the non-invariance of $\Gamma[\tilde A]$ under any; the Ward identity $Z_{g}=Z_{B}^{-1/2}$ and the absorption of the vertex's share; the relation between the two functionals; and the algebraic witness at the rung's trace.

**Standard, transcribed.** The background-field method itself — DeWitt's and 't Hooft's — its one-loop application, the Faddeev–Popov ghost of the background fixing, and the Nielsen identity that governs the ordinary $\Gamma$'s gauge dependence. The corpus imports all four and the article names them as imports.

**Interpretation.** The reading of the method as "a trade of manifest symmetry in the intermediate steps for manifest symmetry in the answer", and the reading of the instance and the article as "what the method costs" and "what the method is". Both are readings of a technique, and the technique is standard.

## Summary

The background-field method splits the connection into a fixed background and a fluctuation, fixes the fluctuation's gauge against the background's covariant derivative, and computes a functional $\Gamma[\tilde B]$ that is invariant under background transformations where the ordinary $\Gamma[\tilde A]$ is invariant under none. The split is available because connections live on an affine space — literally so in the algebra, where $\mathfrak{k}$ is a vector space — and the gauge-fixing term's form is forced by the requirement that it be a function of the fluctuation alone and still covariant. The invariance yields a Ward identity that makes the coupling's renormalisation the background field's wavefunction renormalisation, so one self-energy gives the coefficient whole; the corpus's instance spends that economy on $\frac{11}{3}C_A$ and reconciles it with the ordinary route's $\frac53C_A$ plus $2C_A$. The method does not make the ordinary effective action invariant, does not remove gauge dependence from intermediate steps, does not apply to a non-connection background, and does not give the effective potential's gauge dependence — which is the Nielsen identity's and is named here rather than duplicated.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde B$ | the background connection, fixed and not integrated |
| $\tilde a$ | the fluctuation, integrated over |
| $\tilde D(\tilde B)$ | the background covariant derivative, $\partial+\mathrm{ad}_{\tilde B}$ |
| $\xi$ | the gauge parameter of the fluctuation's fixing |
| $\Gamma[\tilde B]$ | the background-field effective action, invariant under background transformations |
| $Z_{B}$, $Z_{g}$ | the background field's and the coupling's constants, with $Z_{g}=Z_{B}^{-1/2}$ |
| $\Pi_{BB}$ | the background two-point function |

## Further Reading

- [The Background-Field Gauge: $11C_A/3$ in One Self-Energy and the $2C_A$ the Vertex Supplies](the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.html), the corpus's instance.
- [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html), for the derivative the method splits.
- [The Gauge Promotion, the Anomaly and the Axioms](../physics.html), for the ordinary effective action's gauge dependence, and the Nielsen identity in the Standard Model's pack.
- [The Chain After the Action: From the Integral to the Cross Section](the-chain-after-the-action-from-the-integral-to-the-cross-section.html), for the rungs this article serves.
