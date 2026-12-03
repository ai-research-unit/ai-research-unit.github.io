# __The Model: One Lagrangian, Three Carriers, and One Charge__

----> <a href="../articles_physics_simplified/the-model-one-lagrangian-three-carriers-and-one-charge_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** The object the whole category is about, written once: one functional, five terms, three carriers, one abelian charge, four free numbers. Every term of the functional already has an article of its own elsewhere in the corpus — the field term in *Biquaternion Universe Quantum Electrodynamics*, the fermion term in *Biquaternion Universe Relativistic Quantum Theory*'s spin-$\tfrac12$ block, the scalar's kinetic, mass and quartic terms in *The Lagrangian and the Interacting Scalar Field*. What is new is not a term. What is new is that the category is *about this object* rather than about three carriers that happen to share a notation.

**The answer in five sentences.** The functional is the Maxwell term, the minimally coupled Dirac term, and the minimally coupled complex scalar with its quartic. The one charge $q$ appears in the covariant derivative, in the conserved current, and therefore in every vertex, and nowhere else. The vector is the Maxwell field and therefore exactly massless; the two matter carriers are massive and carry that same $q$. The scalar's quartic coupling $\varpi_{\mathrm{cpl}}$ is a free number and has no counterpart in the other two carriers. Four numbers multiply rows of this functional, two constants multiply none.

**Why one article and not three.** A reader who meets the three carriers in three sections meets three *theories* and has to discover for himself that they share a derivative, a charge and a parameter count. The corpus's own structural claim — that the three spins are three blocks of one object rather than three objects — is invisible in the three-section presentation. This article is that object, and the rest of the category is its parts.

**Why the union is the category's own step.** Neither parent supplies the functional. The electromagnetic projection supplies the charge and the field term, and it supplies them for one species; the free layer supplies the two matter carriers, and it supplies them without a coupling. Each parent is a *limit* of something else, and neither limit produces the union. The union is a step taken between them, and the category exists to take it in the open.

**What this article is not.** It is not a derivation of the Standard Model. It has one species, one abelian group, dimension four and no Yukawa matrix, and each of those is a named move rather than an unfinished programme. It is not a new action: every term below is quoted from an article that already owns it. And it is not a quantised theory: nothing on this page is an operator, and the promotion is two sections away.

**Standing.** The algebra, the conjugations and the pairing are the corpus's throughout. The dimensions are the corpus's: action over $h$, so that every exponent is dimensionless from the start. Where a term's coefficient is not fixed by an existing article, the article says so.

## Conventions

**The algebra.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with the time unit $e_t=1$ and the three space units $\vec e_{\imath}$ satisfying $\vec e_{\imath}^{2}=-e_t$. An element is $\xi=\xi_t e_t+\vec\xi$, with $\xi_t$ its scalar part and $\vec\xi$ its vector part.

**The two projections.** $\mathrm{Sc}(\xi)=\xi_t$ is the scalar part and $\mathrm{Vect}(\xi)=\vec\xi$ the vector part. Every term of the action below is the scalar part of a product, so that the functional is real by construction and not by a later symmetrisation.

**The two conjugations.** $\xi^{*}$ is the quaternion conjugation composed with complex conjugation, and $\xi^{\natural}$ is the reversion. They agree on the real subspace and differ by a sign on the vector part's square; the corpus's *Fundamental and Derived Elements* derives both, and the action below uses $\natural$ on bosonic bilinears and $*$ on fermionic ones, as the parent articles do.

**The gradient.** $\tilde\nabla_\Phi$ is the corpus's four-gradient in the $\Phi$-gauge, with $\tilde\nabla_\Phi\tilde\nabla_\Phi^{\natural}=\Box$. The d'Alembertian's sign convention is the one fixed in the Klein–Gordon article: a plane wave $e^{i(\vec k\cdot\vec r-\omega t)}$ solves $(\Box+\omega^{2}/c^{2}-\vec k^{2})\phi=0$.

**The covariant derivative.** With $q$ the charge and $h$ the action quantum,

$$
\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi i\,q}{h}\tilde A_\Phi ,
$$

where $\tilde A_\Phi$ is the central connection and the coefficient is the corpus's standard $2\pi q/h$, chosen so that the phase of a charged field advances by $2\pi$ when the potential's line integral equals $h/q$.

**The field strength.** $\tilde F=c\,\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)$, with the $c$ carrying the dimensions the corpus's electromagnetism articles fix. Its scalar part vanishes identically, which is the algebraic statement that $\tilde F$ is a two-form.

**The measure and the frequencies.** $\mathrm{d}^{4}r$ is the four-volume element and $\nu_m=\frac{mc}{h}$ is the frequency associated with a mass $m$. Below, $\nu_0=\frac{m_0c}{h}$ for the scalar and $\nu_{1/2}=\frac{m_{1/2}c}{h}$ for the fermion.

**The pairing.** $\mathrm{Sc}(\xi^{*}\xi)$ for the fermionic bilinears and $\mathrm{Re}\,\mathrm{Sc}(\xi\xi)$ for the bosonic ones. The difference is the one the corpus's Dirac and Maxwell articles already use, and it is what makes the fermionic kinetic term first order and the bosonic one second order.

## The Action

**The functional.**

$$
S=\int\mathrm{d}^{4}r\;\mathrm{Sc}\Bigl[-\tfrac14\tilde F\tilde F^{\natural}
+\bar\psi\,\bigl(i\tilde\nabla_{\mathrm{gco},\Phi}-2\pi\nu_{1/2}\bigr)\psi
+(\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi)^{\natural}(\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi)
-4\pi^{2}\nu_0^{2}\,\tilde\Xi^{\natural}\tilde\Xi
-\tfrac{\varpi_{\mathrm{cpl}}}{4}\bigl(\mathrm{Sc}(\tilde\Xi^{\natural}\tilde\Xi)\bigr)^{2}\Bigr].
$$

**Five terms, and the count is the article's first claim.** The field term, the fermion's kinetic term with its mass, the scalar's kinetic term, the scalar's mass term, and the scalar's quartic. No term is a correction to another; each is a separate structure with its own coefficient, and the coefficient inventory is what 1.2 counts.

**The dimensions, term by term.** Every term has dimension of action density, because every term is multiplied by $\mathrm{d}^4r$ inside a functional whose exponential is $e^{iS/h}$. The field term's $\tilde F\tilde F^{\natural}$ has dimension $(\text{field})^{2}(\text{length})^{-4}$ after the $c$ is accounted for; the fermion's $\bar\psi\tilde\nabla\psi$ has dimension $(\text{field})^{2}(\text{length})^{-1}$, and the $\nu_{1/2}$ term restores the missing length because $\nu$ is an inverse length. The scalar's terms are the same bookkeeping one power of the field higher. Nothing in the five terms is dimensionally anomalous, and that is the statement that the functional is power-counting renormalisable in four dimensions — a claim 6.5 tests at one loop.

**Order in the coupling.** Expand the covariant derivative: $\tilde\nabla_{\mathrm{gco}}=\tilde\nabla_\Phi+\frac{2\pi iq}{h}\tilde A_\Phi$. The functional therefore contains terms of order $q^{0}$ (the free actions), $q^{1}$ (the three-point vertices) and $q^{2}$ (the seagull). It contains no term of order $q^{3}$ or higher, and that is the statement that the coupling is minimal: every higher power of the connection in the action is a power of the *same* two terms, not a new structure.

## The Three Carriers

**The table.**

| carrier | term of the functional | spin | mass | charge | polarisations on shell |
|---|---|---|---|---|---|
| the photon | $-\tfrac14\tilde F\tilde F^{\natural}$ | $1$ | $0$ | $0$ | two, transverse |
| the fermion | $\bar\psi(i\tilde\nabla_{\mathrm{gco}}-2\pi\nu_{1/2})\psi$ | $\tfrac12$ | $m_{1/2}$ | $q$ | two, the two helicities |
| the scalar | $(\tilde\nabla_{\mathrm{gco}}\tilde\Xi)^{\natural}(\tilde\nabla_{\mathrm{gco}}\tilde\Xi)-4\pi^2\nu_0^2\tilde\Xi^{\natural}\tilde\Xi$ | $0$ | $m_0$ | $q$ | two, the particle and its antiparticle |

**Why the photon is massless.** The field term contains no $\tilde A\tilde A^{\natural}$ piece. In the corpus's classification the vector is therefore the Maxwell field and not the Proca field, and the two are different theories rather than two normalisations of one. The difference is not cosmetic: a mass term breaks the local phase symmetry, destroys the Ward identity, gives the photon a third polarisation and makes the theory non-renormalisable. §8.1 is that theory, written for the record and not taken.

**Why the fermion and the scalar carry the same charge.** The covariant derivative is one object, applied to both matter fields, and it contains one $q$. There is no second charge anywhere in the functional. So "one charge" is not an assumption about the world; it is a property of the object, and it is visible in the functional rather than asserted after it.

**Why the two masses are independent.** Nothing in the functional relates $m_0$ to $m_{1/2}$. A relation would be a new structure — a symmetry or a dynamical mechanism — and the functional has neither: there is no Yukawa coupling and no Higgs field, so each mass is a number put in by hand. That is the honest reading of a two-mass model with no mass-generating sector, and 1.2 counts both.

**Why the scalar has a quartic and the others do not.** A quartic in the scalar is the only renormalisable self-interaction available to a complex scalar in four dimensions: $\tilde\Xi^{6}$ has dimension six and is non-renormalisable, and $\tilde\Xi^{3}$ is not invariant under the phase symmetry. The fermion has no renormalisable self-interaction at all — a four-fermion term has dimension six — and the photon's self-interactions are absent because the group is abelian. So the quartic's presence and its uniqueness are both consequences of dimension and symmetry, not choices.

## Why One Charge

**The local phase symmetry.** Replace $\tilde\Xi\mapsto e^{i\Lambda}\tilde\Xi$ and $\psi\mapsto e^{i\Lambda}\psi$ with $\Lambda$ a function of $r$. The kinetic terms shift by a term in $\partial\Lambda$:

$$
\tilde\nabla_\Phi\bigl(e^{i\Lambda}\tilde\Xi\bigr)=e^{i\Lambda}\bigl(\tilde\nabla_\Phi\tilde\Xi+i\tilde\Xi\,\partial\Lambda\bigr).
$$

**The cancellation.** The shift is exactly cancelled by

$$
\tilde A_\Phi\longmapsto\tilde A_\Phi-\frac{h}{2\pi q}\,\partial\Lambda ,
$$

because the covariant derivative's connection term shifts by $+i\tilde\Xi\,\partial\Lambda$ and the two cancel. Nothing else cancels it.

**Why the placement is unique.** A coupling outside the derivative would leave a term in $\partial\Lambda$ that no shift of $\tilde A_\Phi$ can absorb, because the shift can only enter through the derivative. A coupling with a different power of $\tilde A_\Phi$ would leave a mismatch at order $q^{2}$. So minimal coupling is the unique local choice, and $q$ is the constant that appears in both the shift and the current.

**The three appearances of $q$.** It appears (i) in the derivative, (ii) in the conserved current that varying $\tilde A_\Phi$ produces, and (iii) in each vertex when the derivative is expanded. The three appearances are one number, and the equality is the Ward identity's content at tree level: the same $q$ that sources the field is the $q$ that couples to it. 4.1 makes this the subject of an article; 5.1 makes it the reason the photon's self-energy is transverse.

## What the Functional Does Not Contain

**The absences, each with its named move.**

| absent | the move that removes it |
|---|---|
| a second fermion species | one species |
| a mixing matrix, a $\theta$ angle, $CP$ phases | one species: there is nothing to mix |
| a Yukawa coupling, a Higgs, fermion mass generation | one scalar with no Yukawa: masses are parameters |
| $W^{\pm}$, $Z$, weak isospin | one abelian group, not $\mathrm{SU}(2)$ |
| colour, gluons, the QCD $\theta$ | one abelian group, not $\mathrm{SU}(3)$ |
| generations | one species |
| a gravitational term | no spin-2 carrier |
| higher-dimension operators, a cutoff, an EFT ledger | dimension four only |
| a photon mass | the massless branch |

**Why the table is not a confession.** Each row is one move, and each move is defensible on its own: one species because the projection supplies one, one abelian group because the centre of $\mathbb{B}$ is one-dimensional, dimension four because the corpus's renormalisation articles are four-dimensional. A category that had all the Standard Model's content would not be a *particular case* of anything; it would be the display itself. The absences are what make this a case.

**What the corpus gains by the table.** A reader can check any claim in this category against the table in one step. If an article seems to require colour, the table says it cannot; if an article seems to need a second species, the table says it has none. The absences are a specification, not an apology.

## The Union of Two Parents

**What the electromagnetic projection supplies.** The charge, the field term, and the Ward identity that comes with them. The projection is a particular case of the display: it specialises the group to $U(1)$ and the field content to one species, and in doing so it produces exactly the QED action for that species. 9.1 quotes the parent's own statement of this.

**What the free layer supplies.** The two matter carriers with their masses. The display has no abelian charged scalar and no abelian charged fermion as such — its $W$ is $\mathrm{SU}(2)$ and its $H$ a doublet — so the carriers that the projection needs have to be taken from the free layer, where they exist as free fields with free masses.

**Why neither parent is a limit of the other.** The projection approaches one species by making the coupling hierarchy $e\le\min(g,g_{\mathrm Y})$; the free layer approaches by switching the coupling off entirely. The two approaches are different limits, and neither produces the other. The functional is the union taken *after* both limits, and taking a union after two incompatible limits is the category's own step.

**What the union costs.** Nothing in either parent forbids the union, but nothing in either parent produces it either. That is the honest status: the functional is consistent with both parents and derivable from neither, which is why the category needs its own article to state it.

## Summary

One functional, five terms, three carriers, one charge, four free numbers. The photon is the Maxwell field and therefore massless; the two matter carriers are massive and share the one $q$ from the one covariant derivative; the scalar's quartic is the only renormalisable self-interaction available. The absences are nine named moves and not nine unfinished programmes. The functional is the union of two parents taken after two incompatible limits, and the union is this category's own step.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $\mathrm{Sc},\ \mathrm{Vect}$ | scalar and vector parts |
| $^{*},\ ^{\natural}$ | the two conjugations |
| $\tilde\nabla_\Phi$ | the four-gradient in the $\Phi$-gauge |
| $\tilde\nabla_{\mathrm{gco},\Phi}$ | the covariant derivative, $\tilde\nabla_\Phi+\frac{2\pi iq}{h}\tilde A_\Phi$ |
| $\tilde A_\Phi$ | the central connection, the photon |
| $\tilde F$ | $c\,\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)$ |
| $\psi$ | the charged Dirac field |
| $\tilde\Xi$ | the charged complex scalar field |
| $q$ | the one charge |
| $m_{1/2},\ m_0$ | the fermion and scalar masses |
| $\nu_{1/2},\ \nu_0$ | $m_{1/2}c/h$, $m_0c/h$ |
| $\varpi_{\mathrm{cpl}}$ | the quartic coupling |
| $h,\ c$ | the action quantum and the speed of light |

## Further Reading

- *Relativistic Quantum Theory as a Particular Case of the SMEFT Lagrangian: The Corner With Nothing Cut, the Four Quadrants, and the Union of Two Parents*, the article the category is built on.
- *The Lagrangian and Quantum Electrodynamics*, the two-carrier case that this article extends by one.
- *Four Numbers, Two Units, and the Fifth Number the Other Branch Needs*, the count that follows from the functional.
- *The Lagrangian and the Interacting Scalar Field*, where $\varpi_{\mathrm{cpl}}$ is introduced in its own right.
- *The Lagrangian and the Electromagnetic Field*, the field term's own article.

## The Current, Derived

**Why derive it here.** The current is the third of the three appearances of $q$, and it is the one a reader can check against the functional with no further import. It is also the object that makes the Ward identity a statement about this action and not about quantum field theory in general.

**The variation.** Vary $\tilde A_\Phi\mapsto\tilde A_\Phi+\delta\tilde A_\Phi$ and keep only the terms linear in $\delta\tilde A_\Phi$. The field term contributes $-\tfrac12\mathrm{Sc}(\tilde F\,\delta\tilde F^{\natural})$, and $\delta\tilde F=c\,\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\delta\tilde A_\Phi\bigr)$. Integrating by parts moves the derivative off $\delta\tilde A_\Phi$ and produces the divergence of $\tilde F$.

**The matter contribution.** Each covariant derivative contributes

$$
\delta\bigl(\tilde\nabla_{\mathrm{gco}}\tilde\Xi\bigr)=\frac{2\pi iq}{h}\,\delta\tilde A_\Phi\,\tilde\Xi ,
$$

so the scalar's kinetic term contributes $\frac{2\pi iq}{h}\bigl[\tilde\Xi^{\natural}\delta\tilde A_\Phi^{\natural}\tilde\nabla_{\mathrm{gco}}\tilde\Xi-\text{h.c.}\bigr]$ before integration by parts, and the fermion's contributes the same structure with $\bar\psi\gamma\psi$ in place of the scalar bilinear. Collecting the two gives one current:

$$
\tilde J_\Phi=\tilde J_\Phi^{\text{(fermion)}}+\tilde J_\Phi^{\text{(scalar)}} ,
$$

with the two pieces carrying the *same* $q$ and opposite internal structures — the fermion's a vector bilinear and the scalar's a two-derivative expression.

**What the derivation establishes.** That one variation produces one current, that the current's normalisation is the same $2\pi q/h$ as the derivative's, and that no second charge enters. The three appearances of $q$ are therefore one appearance, seen three times.

## The Field Equation and the Conservation

**The variation of the connection.** $\tilde\nabla_\Phi\tilde F^{\natural}=-Z\tilde J_\Phi^{\natural}$, with $Z$ the source normalisation the electromagnetism articles fix. Taking the scalar part and using that the divergence of a curl vanishes identically gives

$$
(\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi=0 ,
$$

which holds for every configuration and not only for solutions.

**Why the identity matters for the count.** The current's conservation is not an equation of motion that could fail; it is an identity that the functional's structure guarantees. It is what makes the charge a conserved quantity and therefore what makes "one charge" a meaningful statement rather than a normalisation of a coupling that could drift.

**The matter equations.** Varying the two matter fields gives the coupled Dirac equation and the coupled Klein–Gordon equation, each with $\tilde\nabla_{\mathrm{gco}}$ and therefore with $q$ in the same place. The pair of equations and the field equation are three equations in three unknowns, and the identity above is the compatibility condition that makes the system consistent.

## The Stress and the Energy

**Why the functional's stress is worth one paragraph.** A reader who has the action can compute the stress, and the stress's positivity is a check that the signs in the functional are right. A wrong sign in the mass term, for example, produces a stress that is not positive for any configuration, and the error is visible without quantising anything.

**The result.** The stress of the five-term functional is the sum of the three carriers' stresses: the Maxwell stress, the Dirac stress with the covariant derivative, and the scalar's stress with the quartic's contribution. Each is positive for the physical sign of its mass term, and the quartic contributes a positive term because $\varpi_{\mathrm{cpl}}>0$ is required for the potential to be bounded below.

**What a negative $\varpi_{\mathrm{cpl}}$ would do.** The potential $\tfrac{\varpi}{4}(\tilde\Xi^{\natural}\tilde\Xi)^{2}$ would be unbounded below, the vacuum would not exist, and the functional would have no ground state. The sign of the quartic is therefore not free even though its magnitude is, and that is the one constraint 1.2's count does not remove.
