# __The Generating Functional of the Primordial Model: Sources for the Quartet, the Eight and the Fifteen__

----> <a href="../articles_physics_simplified/the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The primordial block has a density, an action and a vacuum. What is its generating functional, and what does the model add to the general object?

**The answer.**

$$
\boxed{\;\text{one integral, six measures, one source per carrier: }J_{\Xi}\text{ on the sixteen, }J_{\xi},\bar J_{\bar\xi}\text{ on the eight, }J_{A}\text{ on the fifteen, }J_{c},\bar J_{\bar c}\text{ on the fifteen ghosts; nothing new.}\;}
$$

**Two statements, and the second is the article's work.** The integral is the general one — the phase $2\pi S/h$, the source pairing, the Faddeev–Popov insertion, the Berezin measure for the odd fields — written in this model's carriers. And the roster is *forced*: a source is defined by the pairing it enters, the pairing is the model's real form on each carrier, and the index structure and statistics of the source are therefore the field's and not a choice. A reader who can name the carrier can name its source, and the fifteen sources of the fifteen connections are fifteen because the connection is an algebra element and its source is the same algebra element.

**The scope.** Above $M_{\mathrm{VR}}$, at the vacuum $\Xi=0$, with the eleven rows of the density, the fifteen constants and no field integrated out. The gauge is fixed with one parameter $\zeta$ and the ghosts are carried. Nothing below $M_{\mathrm{VR}}$ is claimed here.

**Position.** The first article of the chain that follows *The Complete Action of the Primordial Model*, and the model's instantiation of step 6. The general statements it uses — that a source is an external probe, that $Z[0]$ is the vacuum amplitude, that derivatives of $Z$ are correlators — are [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html)'s, together with the division by $Z[0]$ and the Taylor expansion. This article cites them and does not restate them. What is kept here is the roster, the measure, the three entries the density writes and does not count, and the one sentence that bounds the result.

## The Source Roster

A source is an external, non-dynamical field that multiplies a carrier in the density. The roster is read off the content, and the content is fifteen massless connections, eight Weyl fields and one Hermitian $4\times4$ scalar in sixteen real components — sixty-two real degrees of freedom before any constraint, which is the count *The Census Above $M_{\mathrm{VR}}$* fixes.

| source | multiplies | statistics | real components | what its derivative gives |
|---|---|---|---:|---|
| $J_{\Xi}$ | the Hermitian scalar $\Xi$ | even | $16$ | $\langle\Xi\rangle_{\tilde J}$, the matrix one-point function |
| $J_{\xi}$, $\bar J_{\bar\xi}$ | the eight Weyl fields $\xi$, $\bar\xi$ | odd | $16$ | $\langle\xi\rangle$, $\langle\bar\xi\rangle$, and the odd correlators |
| $J_{A}$ | the fifteen connections $A_{a}$ | even | $15$ | $\langle A_{a}\rangle_{\tilde J}$, the connection's one-point function |
| $J_{c}$, $\bar J_{\bar c}$ | the fifteen ghosts $c_{a}$, $\bar c_{a}$ | odd | $30$ | the ghost correlators, and nothing that shifts the vacuum |

**The arithmetic of the table is a check and not a decoration.** The even sources are $16+15=31$ real slots; the odd sources are $16+30=46$. The sum is $77$, and it is the number of source slots a reader should be able to reconstruct from the content without counting any row: the four carriers, each with a source of its own index structure, one for one.

**Why the ghosts are in the roster at all.** A generating functional that carries a fixing must carry the ghosts, because the Faddeev–Popov identity that removes the gauge volume is an insertion and not a division, and the determinant it inserts is written as an integral over Grassmann fields. The ghost source is therefore not an extra object; it is the source of the field that the gauge condition already put in the action. Its expectation value vanishes identically, because ghost number is a symmetry of the fixed action, and that is why a ghost source generates correlators and never a shift of the vacuum.

## Why a Source Is the Conjugate of Its Row

**The pairing decides.** The density's rows are bilinear in the carriers, and a bilinear needs a pairing to be a number. For the even carriers the pairing is the model's real form,

$$
\langle \tilde Q,\tilde Q_{1}\rangle=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_{1}),
$$

which is the form the effective action is convex in. The source term is $\langle J,\Xi\rangle$ for the scalar and $\operatorname{tr}(J_{A}A)$ for the connection, and the second uses the trace the machinery fixes: the cyclic trace with its two normalisations, the factor $\tfrac14$ of the display and the Gram matrix of the fifteen, whose one off-diagonal entry is why the printed basis is not orthogonal either.

**Statistics are complementary.** An even field takes an even source; an odd field takes an odd source, and the product is even. This is not a convention of notation: a commuting source multiplying a Grassmann field would give a nilpotent term in the exponent whose exponential terminates for the wrong reason, and the series in the source would stop at degree one. The general article states the rule and the fermionic path-integral article uses it; here it fixes the two odd rows of the table.

**The connection's source is fifteen.** The connection lives in the Lie algebra of $\mathrm{SU}(4)$, which is a fifteen-dimensional real vector space, so its source is a vector in the same space. There is no sense in which $J_{A}$ could be a matrix of the defining representation: the pairing $\operatorname{tr}(J_{A}A)$ with $A=A_{a}t_{a}$ is a pairing of algebra elements, and a source outside the algebra would not be gauge covariant. The same statement read on the field rather than on the source: a connection is a point of an affine space whose translations are algebra elements, so the difference of two connections is an element of the algebra and the split $A=A_{\mathrm{bkg}}+a$ is exact and not an expansion. That is why [the background-field article](the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action.html) treats the split as a decomposition here before it is a convenience anywhere else.

**The scalar's source is Hermitian.** $\Xi$ is Hermitian, so $\langle J_{\Xi},\Xi\rangle$ is real for Hermitian $J_{\Xi}$ and complex otherwise; the physical source is the Hermitian one, sixteen real components. Its dimension is $M^{3}$ — a density's dimension minus the field's — and the dimension is the same for every entry of the table, which is the statement that a source is one thing seen on four carriers.

## What a Source Probes, and What No Source Probes

**The three responses, one per derivative.** The functional carries the sources in $\theta_{\mathrm{src}}=\frac{2\pi}{h}\langle \tilde J,\phi\rangle$, so its derivatives are the correlators:

$$
\frac{\delta\ln Z}{\delta \tilde J}=\frac{2\pi}{h}\langle\phi\rangle_{\tilde J},
\qquad
\frac{\delta^{2}\ln Z}{\delta \tilde J\,\delta \tilde J}
=\Bigl(\frac{2\pi}{h}\Bigr)^{2}\Bigl[\langle\phi\phi\rangle-\langle\phi\rangle\langle\phi\rangle\Bigr],
\qquad
\frac{\delta\Gamma}{\delta\langle\phi\rangle}=-\tilde J .
$$

The first line is the one-point function, the second the connected two-point function, and the third the Legendre pair's defining relation. Nothing else is available: a source is a linear probe, and every statement it makes is a derivative at $\tilde J=0$ of one of these three.

**The free case, worked, because it is the one place the roster's arithmetic is visible in a number.** At $\Xi=0$ with $g_{4}$ and the Yukawas switched off, the scalar's kernel is the one the density's trace term produces, and it is diagonal in the trace/traceless split:

$$
K_{\Xi}=\begin{pmatrix}\mu_{\Xi} & 0\\ 0 & \mu_{\Xi}+4\mu_{s}\end{pmatrix}
\quad\text{on}\quad
\bigl(\text{traceless fifteen}\bigr)\oplus\bigl(\text{trace}\bigr),
\qquad
\langle\Xi\rangle_{\tilde J}=K_{\Xi}^{-1}\tilde J_{\Xi}.
$$

Two eigenvalues and not sixteen, and the difference between them is the whole content of the trace term: a source along the identity is answered by the second entry, a source in any traceless direction by the first. A reader who expects sixteen distinct responses has mistaken the algebra's invariants for its components.

**The connection's response is degenerate and that is a statement about the vacuum.** At $\Xi=0$ the fifteen connections are massless and their kernel is $p^{2}\delta_{ab}$ up to the mixing the Gram matrix introduces, so the free response is the same in all fifteen directions. The degeneracy is not an accident of the free limit: it is the unbroken $\mathrm{SU}(4)$, and it is what makes the fifteen a single multiplet and not fifteen fields that happen to share a mass.

**Three things no source probes.**

- **The angle.** $\theta_{4}$ multiplies the winding number of the connection and not a carrier, so it enters $\theta_{\mathrm{act}}$ and not $\theta_{\mathrm{src}}$; no derivative with respect to a source can reach it. It is a parameter of $Z$ and not a response of $Z$, which is why the article treats it as a phase and not as a coupling.
- **The gauge orbit.** A source couples to the connection and not to its equivalence class, so $Z$ depends on a representative until the fixing removes the orbit. The dependence is the fixing's and it is what the ghosts are for; the response along an orbit is a pure gauge artefact and not a correlator.
- **The overall normalisation.** A constant multiplying $Z$ cancels in every ratio of derivatives, so the absolute value of $\langle\Xi\rangle$ carries the normalisation and every normalised correlator does not. The corpus quotes normalised correlators for this reason and never the constant.

**What the roster is therefore for.** It is the list of directions in which the functional can be differentiated. The sixty-two field components give thirty-one even and forty-six odd source slots, and the whole of $Z$'s content is the set of derivatives in those directions at $\tilde J=0$ — which is why the roster closes the question of what this article has to compute and what it can cite.

## The Measure

**Six measures, and only one of them needs an argument.**

$$
Z[\tilde J]=\int\mathcal{D}\Xi\,\mathcal{D}A\,\mathcal{D}\xi\,\mathcal{D}\bar\xi\,\mathcal{D}c\,\mathcal{D}\bar c\;\exp\bigl(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\bigr),
\qquad
\theta_{\mathrm{act}}:=\frac{2\pi\,\mathrm{Re}\,S[\Xi,A,\xi]}{h},
$$

with $\theta_{\mathrm{src}}$ the sum of the four pairings over the same $\frac{h}{2\pi}$. One factor of $\frac{h}{2\pi}$ per exponent, never two, and the two angles are real by the reality of the action and of the form.

**The connection's measure is flat, and that is a theorem about the configuration space.** The space of connections on a fixed bundle is an affine space: the difference of two connections is an algebra-valued one-form, and the set of one-forms is a vector space. There is therefore a translation-invariant measure on it, and no metric is needed to write one. This is the measure the general article uses and it is the same here; the gauge volume is not divided out of it but removed by the Faddeev–Popov insertion, which is the next section's subject.

**The scalar's measure is the flat one on sixteen real components**, and the Weyl and ghost measures are Berezin. The scalar's is the only one whose flatness is a statement about a parametrisation rather than about a space: $\Xi$ is a matrix, the sixteen components are a basis, and a change of basis in the algebra of Hermitian matrices is a rotation of the integration variables with unit Jacobian only for the orthogonal ones. That is the same ceiling the trace carries, and it is stated once in the machinery and not again here.

## Three Entries the Density Writes and Does Not Count

The ledger counts eleven rows. The exponent of a phase counts thirteen. The difference is two entries and one angle, and each does something different to $Z$.

**The fixing.** One parameter $\zeta$, one functional per generator, and a Gaussian weight $-\frac{1}{2\zeta}G_{a}^{2}$. It enters $Z$ as a factor that depends on $\zeta$ and on the background, and its effect on a physical quantity cancels against the longitudinal part of the vector propagator — but only after the ghosts are counted, which is the content of the Ward identity the general article states. In $Z$ itself the $\zeta$-dependence is present and explicit; it is not a symmetry of the integrand.

**The ghosts.** Fifteen Grassmann pairs in the adjoint, with the Faddeev–Popov operator $G_{ab}=\partial_{\imath}D_{\imath,ab}$ for the ordinary Lorenz condition and one insertion per generator of the fifteen. At the identity background the operator's eigenvalues do not depend on $\rho$, because the identity commutes with every generator, so the ghost determinant is a field-independent constant and drops out of every ratio of $Z$'s. That is a consequence of the vacuum and not an assumption, and it fails at any background not proportional to the identity.

**The angle.** $\theta_{4}$ multiplies no row, which is why the ledger has fifteen constants and not sixteen, and it enters the exponent through the integral of a total derivative: a winding number $n$, and a phase $e^{i\theta_{4}n}$. It is a parameter whose entire effect is a phase, and the phase is removable above $M_{\mathrm{VR}}$ by a chiral rotation of the sixteen — the same rotation that makes the parameter absent from the physical list. The article that states this is [The Complete Action of the Primordial Model](the-complete-action-of-the-primordial-model-the-integral-of-the-density.html); what is added here is where the angle sits in $Z$: in the exponent, as a phase multiplying each winding sector, and not in the measure.

**What the three have in common, and what they do not.** All three are written in the density and none is a row of the ledger, and the reason is one: the ledger counts invariants of the unbroken group built from the fields, and these three are not that. The fixing and the ghosts are what makes an integral over a gauge orbit well defined; the angle is the one parameter whose integral is topological. Two are machinery and one is a parameter, and a count that adds them to the eleven is a count of a different thing.

## What the Four Determinants Do to $Z$

At one loop the integral is a Gaussian and $Z$ is the exponential of a sum of four determinants, one per carrier. Their behaviour at $\Xi=0$ is the model's whole one-loop content, and all of it is [the machinery](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html)'s; the point of listing them here is what each does to $Z$ rather than what each computes.

| determinant | at the identity background | its effect on $Z$ |
|---|---|---|
| connection (Faddeev–Popov) | field-independent | a constant; drops from every ratio |
| ghost | field-independent, same commutator | a constant; drops from every ratio |
| fermion | one mass $\frac{y\rho}{2}$ for each of four Dirac fields | a $\rho$-dependent factor, coefficient $-\frac{y^{4}}{64\pi^{2}}$ |
| scalar | the Hessian at $\Xi_{0}=\frac{\rho}{2}\mathbb 1$, diagonalised exactly | a $\rho$-dependent factor, coefficient $\frac{9\lambda_{1}^{2}}{16\pi^{2}}$ |

**The two that drop out are the gauge sector's, and the reason is one commutator.** $M^{2}_{ab}\propto\operatorname{tr}([\Xi_{0},t_{a}][\Xi_{0},t_{b}])$ vanishes at $\Xi_{0}\propto\mathbb 1$, so no vector mass depends on $\rho$ and neither determinant does. This is why the one-loop potential of this phase can be computed at all with one background: the background is the only one at which the gauge sector is silent.

**The two that do not drop out are the matter sector's, and their signs differ.** The scalar's coefficient is positive and the fermion's is negative, so the total is

$$
\mathcal{C}_{\mathrm{tot}}=\frac{1}{16\pi^{2}}\Bigl(9\lambda_{1}^{2}-\frac{y^{4}}{4}\Bigr),
\qquad
\mathcal{C}_{\mathrm{tot}}>0\iff y^{4}<36\lambda_{1}^{2},
$$

and the scalar-only coefficient $0.0570\lambda_{1}^{2}$ is a ceiling and not the number. A generating functional that quoted the ceiling as the model's one-loop content would be quoting a bound as a value.

**What this section is not.** It is not a computation of $Z$. The one-loop value of $Z$ is the exponential of the sum of these determinants at the saddle, and the determinants' coefficients are quoted from the articles that compute them; what is stated here is the roster's consequence — that two of the four carriers contribute nothing to the $\rho$-dependence and two contribute with opposite signs.

## The Expansion Point, and Why It Is $\Xi=0$

**The phase has no vacuum expectation.** $\Xi=0$ is the minimum of the primordial potential, the sixteen scalars are massive about it at $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$, and the connection and the fermions are massless there. The perturbation theory of this category is therefore an expansion about a symmetric point, and the masses of the expansion are the two quadratic coefficients of [the two masses](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html) and not expectation values of anything.

**Three consequences, each a place a reader can go wrong.**

- **A source on the scalar does not shift the vacuum, it probes it.** With $J_{\Xi}\neq0$ the saddle moves, and the one-point function $\langle\Xi\rangle_{\tilde J}$ is the response; the vacuum is the $J\to0$ limit of that response and not a background chosen by hand.
- **The gauge sector is silent only here.** At any $\Xi_{0}$ not proportional to the identity the connection and ghost determinants acquire $\rho$-dependence, and the one-loop potential acquires a gauge-sector term the machinery does not compute. The restriction to the identity direction is a restriction of the model's one-loop results and not of the model.
- **The fermions are massive at the symmetric point and massless at $\Xi=0$ only because $y\rho\to0$.** The two statements are the same statement read at $\rho=0$ and at $\rho\neq0$: the Yukawa is one complex number, its phase invisible to every vertex, and it is the only place the mass of a fermion can come from in this phase.

## Where This Article Stops

**Below $M_{\mathrm{VR}}$ this $Z$ is not this pack's object.** The same integral with the same carriers is the generating functional of the *restructuring*, where the group is different, the expansion point is the broken vacuum, and the fields are the ones that survive. Three of the four sections of that object are written elsewhere in the corpus, and none of them is this one. The boundary is stated here in one sentence because a reader who carries this $Z$ across $M_{\mathrm{VR}}$ will find that the measure, the roster and the expansion point all change at once, and that is the definition of a different object.

**What is left to the pack's other members.** The connected functional, with the free Gaussian and the tree-level classical limit, is [the next article](the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit.html). The effective action and its derivative expansion are [the third](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html). The reduction at the matrix rung, which is this pack's one obstruction, is [the fourth](lsz-at-the-matrix-rung-fifteen-constraints-and-why-amputation-and-the-mass-shell-do-not-commute.html).

## Checks

1. **The roster closes.** Even slots $16+15=31$, odd slots $16+30=46$, total $77$; and the same content gives $30+16+16=62$ degrees of freedom before constraints, which is the census's number. $\checkmark$
2. **The dimensions agree.** $[\Xi]=[A]=M$, $[\xi]=M^{3/2}$, $[J]=M^{3}$ for each source; the ghost is $M$ and its source $M^{3}$. Four carriers, one source dimension. $\checkmark$
3. **The phase has one $\frac{h}{2\pi}$.** $\theta_{\mathrm{act}}=2\pi\,\mathrm{Re}\,S/h$ and $\theta_{\mathrm{src}}$ the pairings over the same constant; no exponent in this article carries a second one. $\checkmark$
4. **The two silent determinants are silent for one reason.** Both vanish because $[\mathbb 1,t_{a}]=0$; the ghost's vanishing is the same commutator through the Faddeev–Popov operator. $\checkmark$
5. **The count $13=11+2$.** The exponent carries the eleven ledger rows, the fixing and the ghosts; the angle is not a row and is not in the count of rows, it is a phase on each winding sector. $\checkmark$

## Summary

The primordial generating functional is the general one written on this model's carriers: a Hermitian scalar with sixteen real sources, eight Weyl fields with sixteen odd ones, fifteen connections with fifteen, fifteen ghosts with thirty. The measure is flat on the connection because connections form an affine space, and the gauge volume is removed by an insertion and not a division, which is why the ghosts are in the roster. Three entries are written and not counted — the fixing, the ghosts, the angle — and each does something different: the first two make the integral well defined and the third is a phase on each winding sector, removable by a chiral rotation. At one loop two determinants drop out and two do not, with opposite signs, and the scalar-only coefficient is a ceiling. The expansion point is $\Xi=0$, and below $M_{\mathrm{VR}}$ the object is someone else's.

## Summary of Notation

| symbol | meaning |
|---|---|
| $J_{\Xi}$ | Hermitian source on the sixteen real scalar components |
| $J_{\xi},\bar J_{\bar\xi}$ | odd sources on the eight Weyl fields |
| $J_{A}$ | source in the Lie algebra, on the fifteen connections |
| $J_{c},\bar J_{\bar c}$ | odd sources on the fifteen ghosts and antighosts |
| $\theta_{\mathrm{act}},\theta_{\mathrm{src}}$ | the action angle and the source angle, both over $\frac{h}{2\pi}$ |
| $\theta_{4}$ | the vacuum angle, no row, a phase per winding |
| $\zeta$ | the one gauge parameter of the fixing |
| $\mathcal{C}_{\mathrm{tot}}$ | the one-loop coefficient of $\rho^{4}\ln\rho^{2}$ |

## Further Reading

- [The Generating Functional: The Source, the Vacuum Subtraction and the Taylor Expansion](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html), the general statement this article instantiates.
- [The Complete Action of the Primordial Model: The Integral of the Density](the-complete-action-of-the-primordial-model-the-integral-of-the-density.html), for the thirteen rows, the angle and the zero of the action.
- [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html), for the trace, the curvature, the ghosts and the four determinants.
- [The Census Above $M_{\mathrm{VR}}$](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html), for the content and the eleven written structures.
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html), for the expansion point's masses.
- [The Biquaternion Vacuum as a Minimal Idempotent](the-biquaternion-vacuum-as-a-minimal-idempotent.html), for $Z[0]$ read at the algebraic level.
