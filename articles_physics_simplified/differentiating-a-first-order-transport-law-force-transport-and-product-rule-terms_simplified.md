# __Differentiating a First-Order Transport Law: Force, Transport and Product-Rule Terms (simplified)__

----> <a href="../articles_physics/differentiating-a-first-order-transport-law-force-transport-and-product-rule-terms.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every force in this corpus is obtained by differentiating a first-order transport law once, and that single differentiation produces exactly three kinds of term — the acceleration (the second derivative of the transported quantity $\mathcal Q$), the transport (the quantity's rate carried by the flow $u_{\imath}$), and the product rule (a term that exists because the differentiation was applied to a product and both factors vary) — and the third kind is the one that gets mislabelled, which is why the corpus's one recorded error was a naming error and why three tests exist to separate the kinds.

## The Load-Bearing Ideas

### 1. One differentiation, three kinds, forced by the product rule

The transport law of a quantity $\mathcal Q$ is

$$
\partial_{t'}\mathcal Q+\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\mathcal Q\,u_{\imath})=\mathcal S,
$$

a divergence equal to a source $\mathcal S$ (zero where the rung's law is a strict conservation), first order in $\mathcal Q$. Differentiating once with respect to $t'$ and using the flow's own equation to eliminate $\partial_{t'}\mathcal Q$ gives

$$
\partial^{2}_{t'}\mathcal Q+\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\partial_{t'}\mathcal Q\,u_{\imath})+\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\mathcal Q\,\partial_{t'}u_{\imath})=\partial_{t'}\mathcal S,
$$

and the middle two terms are of different kinds even though they look alike: the first carries the quantity's *rate* along the flow, the second carries the flow's *own variation* multiplied by the quantity.

| kind | where it comes from | its content |
|---|---|---|
| acceleration | the second derivative of $\mathcal Q$ | the rate of the rate; the only term second order in $\mathcal Q$ |
| transport | $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\partial_{t'}\mathcal Q\,u_{\imath})$ | the quantity's rate carried by the flow; at the matrix rung the commutator |
| product rule | $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\mathcal Q\,\partial_{t'}u_{\imath})$ | the flow's own variation times the quantity; at the matrix rung $\Omega_{kl}\partial_{\imath}q_{kl}$ |

The acceleration term is the only one that makes the equation second order, so a term that is not second order in the quantity is not the acceleration. The transport term is genuinely dynamical: it vanishes when the quantity's rate is uniform in space but not when the flow is uniform, because the flow's *carrying* is what it records — and at the matrix rung it is the commutator $[\Omega,\mathsf{P}]$, the exact form the transport takes when the quantity is matrix-valued and the chart is non-abelian, the flow carrying the momentum and rotating it as it carries. The product-rule term is named by its origin rather than its appearance: its size is set by how fast the flow's own derivative changes, multiplied by the quantity; where that derivative is uniform the term is a total derivative and integrates away, and where it is not the term is nonzero and carries no dynamical information about $\mathcal Q$ at all. The two derivatives that matter are the partial $\partial_{t'}$ (at fixed position) and the material derivative $\mathrm{D}/\mathrm{D}t=\partial_{t'}+\sum_{\imath}\varepsilon_{\imath}u_{\imath}\partial_{\imath}$ (along the flow); the convective term $\sum_{\imath}\varepsilon_{\imath}u_{\imath}\partial_{\imath}$ is their difference, and it is where the second kind of term is born.

### 2. Three tests, and only three

A term that sits on the left-hand side where a force could sit is not thereby a force; each test is one a genuine force passes and the product-rule term fails, and they are independent.

- The vanishing test. Set the field's source to zero and ask whether the term survives. A force term is built from the source — the field strength, the potential's gradient, the curvature — so it vanishes when the source does; the product-rule term is built from the transported quantity and the flow's variation, neither of which is the source, so at a configuration with no source and a non-uniform flow it is nonzero while the force is zero. This is the cleanest test and the one the corpus's error would have failed; its limitation is that it needs such a configuration to exist, and where it cannot be run the other two still apply.
- The uniform-inertia test. At the matrix rung the product-rule term is $\Omega_{kl}\partial_{\imath}q_{kl}$, with $q_{kl}=\rho_{k}-\rho_{l}$ the pair's inertia. If the four densities are equal, $q_{kl}=0$ for every pair and the term vanishes identically (and so does the guidance relation's denominator, the rung's singular locus, a separate matter); if the densities differ but their differences are uniform, $\partial_{\imath}q_{kl}=0$ and the term vanishes while the force need not. Its content is that the term is a derivative of the inertia and not of the state — at scalar rungs, set the density uniform and ask.
- The uniform-flow test. Set the flow constant in space and time; the convective term vanishes and the product-rule term vanishes with it, both being built from derivatives of $u$ — while a force term does not vanish in a uniform flow, since a charged particle in a uniform electric field accelerates. The transport term also survives a uniform flow, so this test separates the three kinds pairwise: acceleration (survives, second order in $\mathcal Q$), transport (survives, first order), product rule (vanishes).

The natural fourth test — gauge invariance — does not discriminate, and the corpus's verification shows why: the connection $\Omega_{\imath}$ is gauge-covariant under a relabelling of the frame (checked and found unchanged to $10^{-8}$), so $\Omega_{kl}\partial_{\imath}q_{kl}$ is as gauge-invariant as the curvature term beside it, and the test passes both and separates neither. The invariance argument fails structurally, because the product-rule term is built from gauge-covariant objects; the three tests that do distinguish it use its *origin* rather than its transformation.

### 3. The matrix rung, where the correspondence is exact

The corpus's sharpest case is the matrix rung, with the balance

$$
\partial_{\jmath}\mathsf{P}_{\imath,kl}+[\Omega_{\jmath},\mathsf{P}_{\imath}]_{kl}+\Omega_{\jmath,kl}\,\partial_{\imath}q_{kl}=-[U_{\mathrm{frm}}D_{\jmath}D_{\imath}\Xi\,U_{\mathrm{frm}}^{\dagger}]_{kl},
$$

where $\mathsf{P}$ (the pair momentum $M_{kl}$ in the notation of the conventions) is carried, $\Omega_{\imath,kl}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$ is the internal velocity, and $q_{kl}$ is the inertia:

| the term | its kind | the test it passes |
|---|---|---|
| $\partial_{\jmath}\mathsf{P}_{\imath,kl}$ | acceleration | second order in the pair momentum; survives uniform inertia and uniform flow |
| $[\Omega_{\jmath},\mathsf{P}_{\imath}]_{kl}$ | transport | first order; survives uniform flow; vanishes when the momentum commutes with the connection |
| $\Omega_{\jmath,kl}\partial_{\imath}q_{kl}$ | product rule | vanishes at uniform inertia |
| $-[U_{\mathrm{frm}}D_{\jmath}D_{\imath}\Xi U_{\mathrm{frm}}^{\dagger}]_{kl}$ | force | vanishes when the field's second covariant derivative vanishes |

The correspondence is exact — the three kinds at the matrix rung are the three kinds of the scalar law under $\mathcal Q\to\mathsf{P}$, $u\to\Omega$, $\partial\to D$ — so the classification is not a scalar-only device. The commutator is the general form of the transport: in an abelian chart it vanishes and the transport reduces to the scalar $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\mathcal Q u_{\imath})$, so the scalar case is its abelian limit. The force term is the only one built from the field rather than from the pair: it vanishes when the field is covariantly constant, it carries the field's curvature, and setting the field flat leaves the other three terms and removes it.

### 4. The corpus's error, and why it looked right

The corpus's primordial force law's derivation produced a display with four terms: three assigned correctly — the derivative of the pair momentum, the commutator, the curvature — and the fourth, the product-rule term, displayed on the same side as the force and read as part of it. It looked right because the product-rule term is nonzero in exactly the configurations where the force is nonzero: a field with a spatially varying eigenvalue splitting also has a spatially varying inertia, so the two terms appear together and their sum looks like a single force — the error was not visible in any one configuration, only in the classification, so a reader checking the display against a solution would find agreement while a reader checking the *kind* of each term would find the misassignment. It was caught by the three tests in order: with the curvature set to zero the equation still holds with the product-rule term nonzero, so that term cannot be part of the force; with $\partial_{\imath}q_{kl}=0$ the term vanishes and the force does not, so it is a function of the inertia's variation; and it vanishes in a chart where $\Omega$ is uniform while the force does not. The repair puts the product-rule term on the left with the acceleration and the transport, leaving the force alone on the right; verification check F is the repaired display's numerical witness — a residual of $4.5\times10^{-8}$ on data of order $0.6$ with the term on the left, and no such agreement with it on the right — and the check is not what caught the error, being written after, but what keeps the repair from regressing. The general lesson: a term's position in a display is a claim about its kind, and a claim about its kind is testable independently of any solution.

### 5. The checklist, and what it cannot do

| step | the question | the failure it prevents |
|---|---|---|
| 1 | which term is second order in the transported quantity? | calling a first-order term the acceleration |
| 2 | which term vanishes when the source vanishes? | calling the force something that is not the force |
| 3 | which term vanishes at uniform inertia? | calling the product-rule term a force |
| 4 | which term vanishes at uniform flow? | confusing the transport with the product rule |
| 5 | has each term's kind been *stated*, and not only its position? | the corpus's error |

Line 5 is the methodological rule and worth more than the other four: a display that puts a term somewhere has made an implicit claim, while one that labels it has made an explicit claim that can be checked — which is why the corpus's house style asks for the labels. The checklist does not tell you whether the display is *correct*, only whether its terms are correctly classified; a display can classify every term correctly and still be wrong, and the numerical checks are for that — the checklist and the checks are complementary. And the classification has a boundary: the three kinds are the kinds a transport law of the divergence form produces, and a law of another form produces others, so the classification is not to be applied where it does not hold.

## What the Article Does Not Claim

- It does not claim a term on the force side is a force: position is not kind.
- It does not claim gauge invariance is a usable fourth test, and does not offer a fourth test at all: the connection is gauge-covariant to $10^{-8}$, so the test passes both the force and the product-rule term.
- It does not claim the numerical check caught the error: check F was written after the repair and prevents regression.
- It does not claim the checklist replaces verification, nor that the three kinds exhaust transport laws of other forms.

## Five-Sentence Summary

1. Differentiating a first-order transport law once produces three kinds of term — acceleration, transport, product rule — and the split is forced by the product rule acting on two varying factors.
2. Only the acceleration term is second order in the quantity, the transport term is the flow carrying and (at the matrix rung) rotating the quantity, and the product-rule term is the flow's own variation times the quantity.
3. Three independent tests separate them: vanishing source, uniform inertia, uniform flow; a fourth, gauge invariance, fails because the connection is itself gauge-covariant.
4. The matrix rung displays the correspondence exactly, with the commutator as the general transport form and the field's second covariant derivative as the only force term.
5. The corpus's error put the product-rule term on the force side, was caught by the tests, and is now prevented from regressing by check F's $4.5\times10^{-8}$ residual.

## One-Sentence Version

A term's position in a display is a claim about its kind, and the three tests — vanishing source, uniform inertia, uniform flow — check that claim on the term's origin rather than on its appearance.

## What This Simplification Omits

- The introduction's framing of why a product-rule article is needed, the worked scalar checklist application to the Schrödinger rung's transport law, the "what this article adds and what it relabels" section, the open questions, the summary of notation, the summary, and the further reading.

Kept: the transport law, the differentiated display, the three kinds with the table and the material-derivative remark; the three tests with their limitations, the uniform-inertia mechanics with $q_{kl}=\rho_{k}-\rho_{l}$ and the singular locus, and the gauge test's $10^{-8}$ failure; the matrix rung balance and its four-term table with the abelian-limit remark and the force-term reading; the corpus's error with why it looked right, the three-test diagnosis, the repair and check F's $4.5\times10^{-8}$ on data of order $0.6$; and the five-line checklist with line 5's rule and the boundary statement.
