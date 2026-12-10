# __Criterion for a Fluid Equation: One Polar Coordinate's Euler–Lagrange Equation, Not a Combination (simplified)__

----> <a href="../articles_physics/criterion-for-a-fluid-equation-one-polar-coordinates-euler-lagrange-equation-not-a-combination.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** An equation is a fluid equation in this corpus when it is one coordinate's Euler–Lagrange equation in the polar chart of the field, and not a combination constructed out of the field's own equation — the phase $\theta_{\mathrm{pha}}$ is a coordinate, varying it is an act of the action principle, and its variation is the conservation of its conjugate momentum, so nothing is multiplied by $\tilde\Xi^{*}$ and no equation is manufactured; and this criterion, applied uniformly, is what makes the eight rungs one series rather than nine analogies.

## The Load-Bearing Ideas

### 1. The answer that is not an answer, and the one that is

Writing $\tilde\Xi=\varrho e^{i\theta}$ and calling $\varrho^{2}$ a density and $\nabla\theta/m$ a velocity is available for every complex field, including ones nobody calls a fluid, and it survives no test: the substitution exists whether or not the equation it produces is a transport law — a model laid over the theory, using every datum and constraining none. The criterion is instead about where an equation comes from: the fluid's equations are the Euler–Lagrange equations of the chart's coordinates, checkable line by line, because the phase is a coordinate of the word and its variation says its conjugate momentum is conserved.

Why the distinction is not pedantry: (i) a coordinate has a momentum, and only that tells you which current is the momentum of which variable, hence which charge a shift symmetry conserves; (ii) a coordinate's equation is one equation of a determined system — two coordinates, two equations, and the count closes — whereas a set of combinations may under- or over-determine the same data with neither fault showing; (iii) status differs invisibly in the formulas: an identity that follows from the field equation is a *consequence* of the dynamics, the same identity as a coordinate's Euler–Lagrange equation is *prior* to it — under the equation route the vorticity's vanishing is proved by eliminating a time derivative, under the action route it is a curl of a gradient plus a curl of a connection, true before any equation is imposed.

What it is not: not a derivation from first principles, and it adds no equation, since both roads reach the same equations; what it changes is which equation is prior, so its use is heuristic and structural. It is a filter, and it detects a failure mode: multiplying by $\tilde\Xi^{*}$ and taking the real part is nobody's Euler–Lagrange equation — at the scalar rung the imaginary part is continuity and the real part a combination assembled from two coordinate equations; that object is a consequence of two fluid equations, not one.

### 2. The six slots, and the bookkeeping of which are variations

An ordinary fluid carries five real data (density, three velocity components, a thermodynamic state) closed by three equations, the third a law of state rather than a transport law; read as a checklist for a field, it gives six slots — the five data and the equation transporting the first:

| slot | what it must supply | the ordinary fluid's version |
|---|---|---|
| density | a positive scalar with its own transport equation | $\rho_{\mathrm{num}}$, the marker count |
| continuity | the transport statement as a divergence | $\partial_{t'}\rho_{\mathrm{mass}}+\vec\nabla_{\Phi}\cdot(\rho_{\mathrm{mass}}\vec v)=0$ |
| velocity | a flow, read as a current $\rho V$ | $\vec v$, three components |
| vorticity | the antisymmetric part of the flow's derivative, with a stated status | $\vec\nabla\times\vec v$ |
| acceleration | a law relating the flow's derivative to a force | Euler, $\varrho\,\mathrm{D}\vec v/\mathrm{D}t=-\vec\nabla p$ |
| state | a pressure as a function of density alone, or a stated failure | $p=p(\rho_{\mathrm{mass}},s_{\mathrm{spc}})$ |

The checklist is not the criterion: a field can fill all six with objects and still fail if those objects are not the chart's coordinates.

| slot | supplied by | a coordinate's Euler–Lagrange equation? |
|---|---|---|
| density | the kinetic term's scale part and the potential | yes — the amplitude $\varrho$, or the eigenvalues $\rho_{k}$ |
| continuity | the kinetic term's phase part | yes where the word has a phase ($\theta_{\mathrm{pha}}$ cyclic); no at the vector and matrix rungs |
| velocity | read from the phase's or the boost's momentum | no — a ratio of momenta, nothing varies it |
| vorticity | an identity of the chart, or the connection's equation | no — a consequence, or a dynamical field in its own right |
| acceleration | the frame's equations projected along the flow | no — a projection; at no rung is there a coordinate whose equation is Euler |
| state | the algebraic term, varied in the density | no — algebraic by construction, read not transported |

At the gradient rungs two of six are coordinate equations and four are read; at the primordial rung a third acquires one — the vorticity's — but its coordinate is not a variable of the word: $\mathbb{F}$'s equation varies the connection $A_{\imath}$, a field in the action and not a factor of $U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$. So the count of coordinate equations rises to three while the count of word-coordinates stays at two: a fluid whose frame is a function of its densities has two coordinates, one whose frame is a dynamical field has three. The asymmetry is not a defect — it is what the ladder is, and where a projection fills a slot, it fills it only where the frame exists.

### 3. How the equations are built: five steps, and the bracket's types decide the slots

First, the Lagrangian: a pairing of the field's derivatives with itself plus an algebraic term. Second, the polar word: $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm{r}}$ (its collapses for scalar and vector; $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ with $P=\mathrm{diag}(\rho_{1},\dots,\rho_{4})$ at the primordial rung), a bijection on the invertibles, its real parameters the fluid's variables. Third, the action in the word, built from the logarithmic derivative

$$
\mathcal A_{\imath}=\tilde\Xi^{-1}\partial_{\imath}\tilde\Xi,
$$

one element per direction whose parts are of distinct algebraic types: real central (the density's logarithm), central imaginary (the phase's gradient), Hermitian traceless (the boost's connection), real traceless (the rotor's) — four types the scalar pairing does not mix. Fourth, the action separates by type and exactly: the parts being of different types and the pairing a scalar product within each, the kinetic term is a sum of squares with no cross terms, and the algebraic term is a function of the density alone because the invariants are. Fifth, one variation per coordinate, and the equation inherits the type of the term the coordinate appears in: a real central variation gives a real scalar equation (the density's transport), a central imaginary one a divergence (continuity), a frame variation the frame's transport. The type of the term decides which slot the equation can fill, which is why every rung has the same slots in the same order and why no rung can produce a spin equation from a scalar action.

Nothing in the recipe needs the action: the equation route multiplies by $\tilde\Xi^{-1}$ or $\tilde\Xi^{*}$, takes parts, and uses the bracket's identities, landing on the same equations — the two roads are equivalent in content and not in warrant, because one manipulation produces continuity, the energy equation and the vorticity identity together, and only the criterion says which are coordinates' equations.

One group up, the word is $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ and $\mathcal A_{\imath}$ is replaced by the covariant frame derivative

$$
\Omega_{\imath}=U^{\dagger}D_{\imath}U,
$$

whose parts are the eigenvalue splittings (central real, four in number) and the off-diagonal connection (the frame's velocity); the kinetic term separates into the eigenvalues' gradient energy and the frame's, the cross terms vanishing because diagonal and off-diagonal parts are orthogonal under the trace. The mechanism is the same, and it is why the primordial fluid has four densities and one frame.

### 4. Closure is a rank condition, not a count

The count and the closure are different tests: the Dirac rung has eight real equations for eight real coordinates and would pass a count, yet is the one rung the corpus calls under-determined. Closure asks whether the equations determine the rates, a question about the rank of the coefficient matrix of the highest time derivatives — the Hessian for a second-order action, the kinetic matrix for a first-order one:

$$
\text{closure}\iff\text{the highest-derivative form is nondegenerate on the physical subspace.}
$$

A degenerate form produces constraints, and a constraint is not an equation for a rate: where it has a null direction the corresponding rate does not appear and cannot be solved for, and the number of algebraic relations left is the corank.

| rung | coordinates | highest-derivative form | what it determines |
|---|---|---|---|
| Schrödinger | $2$: $\varrho$, $\theta_{\mathrm{pha}}$ | first order in time, invertible on both | both rates — closes |
| Klein–Gordon | $2$ | second order, invertible on both | both accelerations — closes |
| Dirac | $8$ | four vanishing momenta on $\varrho$, $\theta_{\mathrm{rpd}}$ and the boost axis | four rates, four algebraic relations instead |
| Proca | $4$ | rank three of four | three rates, one primary constraint |
| $\mathrm{SU}(4)$ | $60$ connection components plus the word's $16$ | fifteen first-class Gauss laws, each removing two | $30$ physical, and an elliptic constraint |

The Schrödinger rung is where a Hessian-only reading goes wrong: its action is first order, so its Hessian vanishes identically and says nothing; the matrix carrying the test is the kinetic one, invertible on both coordinates — the one place the object being inverted changes rather than its rank. The Dirac failure is exactly the four vanishing momenta: $p_{\varrho}=0$, $p_{\theta_{\mathrm{rpd}}}=0$, and the two conjugate to the boost axis vanish identically, so the eight equations are four evolutions and four constraints, each tying one algebraic type's rate to another's. The Proca rung closes on three, and the number is the helicities; the Lorenz condition is the secondary partner of the one primary constraint. The primordial rung closes on thirty, and thirty is not fifteen: fifteen connections of four components is sixty real data, each Gauss law is first class so removes two, and $60-2\times15=30$ — the fifteen is the constraints' number, not the unknowns'; separately, its constraint is *elliptic*, fixing the scalar potential from the charge at once, which is the rung's character, not its closure.

### 5. Where the fluid lives: base and fibre

A field is a section of a bundle: a base (the manifold of events), a fibre at each point, and a connection. The base is the material sector at every rung — the event is $\tilde R_{\Phi}=ir'_te_t+\vec r_{\Phi}\in\mathbb{B}_{\Phi}$ and $\tilde\nabla_{\Phi}$ is that sector's gradient, so the subscript names the base — and what changes up the ladder is the fibre.

| rung | fibre | the fluid's velocity | in the base, or on it? |
|---|---|---|---|
| Schrödinger | $\mathbb{B}_{\Phi}$: one complex scalar | $\vec\nabla_{\Phi}S/m$ | in |
| Klein–Gordon | $\mathbb{B}_{\Phi}$ | $\partial_{\imath}S/m$ | in |
| Proca | $\mathbb{B}_{\Phi}$: four real | $A_{\imath}/\varrho$ | in |
| Dirac | the bispinor ideal, eight real | $i\tilde U_{\Psi,\mathrm{b}}^{-2}$ | in — the variables are |
| $\mathrm{SU}(4)$ | $\mathrm{Herm}(4)$: sixteen real | $\Omega_{\imath}\in\mathfrak{u}(4)$ | on |

The test is one line: is the velocity a section of the base's own tangent bundle? At the four lower rungs yes; at the primordial rung no — $\Omega_{\imath}$ is $\mathfrak{u}(4)$-valued, and the fibre is twice the algebra's eight and not a sector of it. So the top rung is a fluid *on* the material sector, not *in* it, and that is not a demotion: its densities are scalars on the base with a base equation, its vorticity a curvature of the internal frame, and what is not a base vector is the flow — which is exactly what distinguishes a fluid from four scalar fields. The category error this repairs is "$\mathrm{SU}(4)$ acts on the field, that is to say on the material space": a gauge transformation is a fibre automorphism chosen independently at each point, its parameter depends on the point (hence the covariant derivative) and it does not move the point; the base never moves.

Continuity's degradation has one mechanism and two symptoms: the phase is cyclic at the gradient rungs and continuity its variation, and it stops being one twice — at Proca the charged word's $e^{i\theta_{\mathrm{pha}}}$ is collapsed to the real slice $\theta_{\mathrm{pha}}\in\{0,\pi\}$, and a two-valued parameter admits no variation because there is no path to differentiate along; at $\mathrm{SU}(4)$ the stabiliser $\mathrm{U}(1)^{4}$ ($U_{\mathrm{frm}}\mapsto U_{\mathrm{frm}}\,\mathrm{diag}(e^{i\theta_{k}})$) leaves $\Xi$ unchanged, and a quotiented parameter is not a coordinate. Neither word has a continuous phase coordinate, so in both the conservation survives as the divergence of the field equation.

One letter, three objects — the worst collision in the corpus: the polar frame $U_{\mathrm{frm}}$ (twelve physical parameters, sixteen before the stabiliser, a decomposition not a transformation, not in $D_{\imath}$, not a symmetry), the gauge transformation $U_{\mathrm{gau}}(x)$ (fifteen local generators, in $D_{\imath}$ through $A_{\imath}$, a symmetry), and the rigid $\mathrm{SU}(4)_{R}$ of the supersymmetric cousin (four, not in $D_{\imath}$, rigid). The razor is the covariant derivative: a local parameter does not pass through $\partial_{\imath}$ and forces a connection, a constant one passes through and forces nothing.

### 6. The count: one substitution, three untouched objects

Minimal coupling is $\vec v\mapsto\vec v_{\mathrm{mech}}$ and nothing else. Three objects stay free: the **gradient energy** (it carries the amplitude), the **quantum potential and stress** with $\partial_j\sigma_{Q,j\imath}=-\rho_{\mathrm{num}}\partial_{\imath}Q_{\mathrm{qnt}}$, and the **mass shell's right side** $-1-2Q_{\mathrm{qnt}}/m$. **The count is the content**: a term added to the action changes the number of objects, a substitution cannot — which is the difference between "the charge couples" and "the equation changed", and is invisible equation by equation.

### 7. The classical layer, and which columns move

The criterion's clauses have ordinary classical names, each with a classical violation known for two centuries: one coordinate's equation not a combination (the vorticity equation is the curl of Euler, never a third equation of motion); the velocity a gradient (a rotational flow needs three Clebsch functions, not one potential); every force a gradient (the baroclinic torque, $\vec\nabla\rho\times\vec\nabla p\neq0$); the potential's effect a function of density (a Korteweg stress making the wave equation nonlinear). The second generalises as a statement about rank: a two-form in four dimensions has rank $0$, $2$ or $4$ — rank zero needs one potential, rank two a pair and hence three functions, rank four two pairs; a classical fluid with no independent orientation is the rank-two case, a Cosserat medium reaches rank four, and the classical fluid is the *constrained* Cosserat case. So the clause is not "irrotational" but "the vorticity has a rank the potentials can carry". The fourth separates two things "fluid" runs together: whether the pressure is a function of density decides linearity, not fluidity.

Down the ladder only one column degrades, and that is the article's sharpest fact:

| slot | first rung | middle | top rung | direction |
|---|---|---|---|---|
| continuity | proper density, strict | charge density, still strict | identity, ordinary form fails | degrades, monotonically |
| vorticity | zero identically | derived: Maurer–Cartan, then a curl | fundamental: a curvature with an equation | strengthens |
| acceleration | the gradient of another equation | a projection of the frame's equations | a field equation whose subject is the vorticity | strengthens |
| density's equation | second order (guidance, mass shell) | algebraic (four vanishing momenta) | second order again, frame as source | reverses |
| velocity | a gradient, one function | a unit element, three parameters | a gauge-covariant frame derivative, twelve, internal | widens |

Continuity is the only slot whose warrant is strictly lost, and the loss is the price of the phase's disappearance; everything else is gain or lateral movement, which is why the primordial rung can be called the strong case. The density's column reverses for an internal reason: Klein–Gordon's amplitude equation is a mass shell because the action is second order in $\varrho$, the primordial eigenvalues obey wave equations for the same reason with the frame's velocity as a source, and the middle is the exception because the Dirac action is first order there. Vorticity's status is the record: zero identically at the gradient rungs (the antisymmetrised derivative of a gradient — and the three-curl's non-vanishing is a frame artefact, since $\gamma\vec v$ not $\vec v$ is a four-vector's spatial part); the frame's Maurer–Cartan form at the spinor rung, computed not solved, no equation of its own; $\varrho\,\omega=F-\mathrm{d}\varrho\wedge u$ at the vector rung, whose dynamics is the current's; and at the primordial rung the Yang–Mills equation is first order in $\mathbb{F}$ and not in $A$, so a field equation's subject is the vorticity — fifteen internal components with an equation none of the eight rungs prepares. So the test is not "is the vorticity a curl" but "is there an equation whose subject is the vorticity." The state slot comes from the algebraic term at every rung and is never a transport law: Klein–Gordon's mass term gives a Korteweg fluid, Proca's gives $\epsilon=p=\tfrac12m^{2}\varrho^{2}$ (stiff matter, the only rung barotropic in the strict sense), and the primordial potential gives one pressure per density — barotropic generalised only, four pressures and four sound speeds, the Hessian at the vacuum reducing to three distinct speeds and one mixing angle.

## What the Article Does Not Claim

- It does not claim the polar chart is the only correct chart, or that a field *really is* a fluid underneath: the criterion tests a derivation, not what exists.
- It does not claim a pass licenses the physics: the spinor rung needs constitutive structure beyond the derivation and the primordial rung's vorticity is given, never generated.
- It does not derive any equation: every display is a sibling article's, and the two routes' equivalence is asserted at the level of the chart, not proved rung by rung.
- It does not claim the spinor rung's closure is unique, nor settle the vorticity potential's global existence, nor the crossing of two eigenvalues.
- It does not claim a rung that fails the criterion is less real.

## Five-Sentence Summary

1. An equation is a fluid equation when it is one polar coordinate's Euler–Lagrange equation and not a combination, which is why a coordinate's momentum, a determined system and priority distinguish it from a manufactured divergence.
2. The six slots are the checklist but not the criterion: at the gradient rungs two are coordinate equations, four are read, and at the primordial rung the vorticity's equation varies a connection rather than a factor of the word.
3. The equations are built in five steps whose bracket types decide the slots, and closure is a rank condition, so the Dirac rung passes the count and fails with four vanishing momenta while the primordial rung closes on thirty of sixty after fifteen first-class Gauss laws.
4. The base is the material sector at every rung and only the fibre changes, so the lower rungs are fluids *in* the base and the top rung a stratification *on* it.
5. Only continuity degrades monotonically — the price of the phase's collapse at the vector and matrix rungs — while vorticity and acceleration strengthen, the density's equation reverses and the velocity widens.

## One-Sentence Version

In this corpus a field is a fluid exactly when its fluid equations are the Euler–Lagrange equations of the polar chart's coordinates rather than combinations of the field equation, and the ladder's shape records which of the count, derivation and closure tests fails where — only continuity's warrant being lost on the way up.

## What This Simplification Omits

- The introduction's survey of the three tests' nesting, the section-by-section movements (continuity, vorticity, Euler, state) in their full prose form, the discussion of what the criterion buys, the adds-and-relabels ledger, and the open questions, summary of notation and further reading.

Kept: the rejected substitution and the accepted criterion with its three reasons; the filter's failure mode; the six slots and the coordinate-equation table; the five-step recipe with $\mathcal A_{\imath}$ and $\Omega_{\imath}$; the closure definition with the five-row table and the fifteen-versus-thirty correction; the base-and-fibre table and the $U$ collision table; the classical four clauses; the movements table; and the state-slot summary with the Proca stiff-matter values.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
