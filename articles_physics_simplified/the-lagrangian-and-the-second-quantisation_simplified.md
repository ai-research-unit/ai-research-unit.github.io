# __The Lagrangian and the Second Quantisation: From the Action to the Commutator (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-second-quantisation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The corpus's one-particle actions are classical — their fields are wavefunctions, not operators — and the route from such an action to a quantum field theory has four steps, of which this family of articles takes the first, inventories the second, and takes neither the third nor the fourth: the Peierls bracket from the action's Green functions, the Dirac bracket where constraints exist, the promotion $\{\,,\,\}\to\frac{1}{i\frac{h}{2\pi}}[\,,\,]$, and the representation of the resulting algebra on a Fock space.

## The Load-Bearing Ideas

| step | what it is | what the family does with it |
|---|---|---|
| 1 — Peierls bracket | the difference of retarded and advanced Green functions of the quadratic form, a classical bracket on the space of solutions | taken: derived from each action, e.g. the Pauli–Jordan function |
| 2 — Dirac bracket | the same construction after the constraints are solved or representatives fixed | half: the constraints are stated and counted, the bracket is not constructed |
| 3 — promotion | the bracket replaced by a commutator, $\{\,,\,\}\to\frac{1}{i\frac{h}{2\pi}}[\,,\,]$, the field becoming an operator | not taken: a postulate, Dirac's, stated elsewhere in the corpus |
| 4 — representation | the operator algebra represented on a Fock space, where particles, the vacuum and the $S$-matrix live | not taken |

### 1. The point of departure is a quadratic action

The family has ten actions, each of the form

$$
S[\xi_{\mathrm{pot}}]=\tfrac12\int\mathrm{d}^{4}r\;\xi_{\mathrm{pot}}\,\mathcal{D}\,\xi_{\mathrm{pot}}+\text{(linear terms in the sources)},
$$

with $\mathcal{D}$ (the differential operator of the action) equal to $\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}$ for the scalar, the first-order Dirac operator for the spinor, $\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}$ on the transverse part for the vector, and their coupled versions with the connection inside the covariant derivative. Quadratic is the whole of the classical content: a quadratic action has linear equations, so its solutions superpose; it has a Green function, so its response to a source is computable; and it has a bracket, so its symplectic structure is well defined. What it does not have is a scattering — with no interaction there is nothing to scatter — and it does not supply a Hilbert space, an operator algebra, a vacuum or a particle; those are the quantisation's.

### 2. The Peierls bracket is derived from the Green functions, not assumed

With $G_{R}$ (retarded: support in the forward cone) and $G_{A}$ (advanced: support in the backward cone) fixed by the condition that a source switched on at a time affects the field only after it or only before it,

$$
G=G_{R}-G_{A},\qquad \{\xi_{\mathrm{pot}}(x),\xi_{\mathrm{pot}}(y)\}=G(x,y)
$$

is the Peierls bracket; for a conjugate pair the same construction gives $\{\xi_{\mathrm{pot}}(x),\pi(y)\}=\partial_{y_{0}}G(x,y)$, a delta function at equal times. The hand check for the scalar: for $\mathcal{D}=\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}$ the difference of Green functions is the Pauli–Jordan function

$$
G(x,y)=\int\mathrm{d}^{3}\nu_{\Phi}\;\frac{\sin(\omega_{\mathrm{mode},m}\Delta r'^{0}/c)}{\omega_{\mathrm{mode},m}}\,e^{2\pi i\vec\nu_{\Phi}\cdot(\vec r-\vec r')},\qquad
\omega_{\mathrm{mode},m}=c\sqrt{4\pi^{2}\nu_{\Phi}^{2}+4\pi^{2}\nu_{m}^{2}},
$$

which vanishes at $\Delta r'^{0}=0$ and whose time derivative there is $\delta^{3}(\vec r-\vec r')$, so $\{\xi_{\mathrm{pot}}(\vec r),\xi_{\mathrm{pot}}(\vec r')\}=0$ and $\{\xi_{\mathrm{pot}}(\vec r),\pi(\vec r')\}=\delta^{3}(\vec r-\vec r')$ — the canonical bracket is *derived* from the action's Green functions, not assumed. The Peierls bracket is used rather than the naive Poisson bracket of the momenta because it is defined on solutions and not on initial data, so it is invariant under field redefinitions and exists even when the Legendre transform is degenerate — for the corpus's first-order actions that is a necessity, not a convenience, since the momenta are constrained and the naive bracket would be inconsistent.

### 3. Constraints force the Dirac bracket, and the count becomes a phase-space statement

When the action is first order or has a local symmetry, the Legendre transform does not invert and the naive bracket is inconsistent on the constraint surface; Dirac's construction replaces it: solve the constraints or fix their representatives, and define

$$
\{F,G\}_{D}=\{F,G\}-\{F,\chi_{a}\}(C^{-1})_{ab}\{\chi_{b},G\},
$$

with $\chi_{a}$ the constraints and $(C^{-1})_{ab}$ the inverse of their bracket matrix — a bracket consistent on the reduced space. The family's constraints sit in three places: the Proca field's Lorenz condition, a constraint on the longitudinal part that removes it; the Dirac field's first-order structure, whose conjugate momenta are bilinears of the field rather than its own derivative and whose bracket is therefore the Dirac bracket of the spinor's components; and every connection theory's Gauss law. The bracket removes the constrained pairs from phase space, so the count of degrees of freedom becomes the count the field articles state — two for the massless vector, three for the massive one, two for the graviton, one for the scalar — which makes the count a *phase-space* statement and not just a component count. The family states its constraints and counts with them but does not construct the bracket: the second step is half-taken, the inventory complete and the construction not performed.

### 4. The promotion is one substitution that changes every symbol it touches

The step from classical to quantum is the substitution of the bracket, applied to the fields themselves, and it is one line that changes what the symbols mean: a field that was a function of position becomes an operator-valued distribution, a bracket that was a classical product becomes a commutator, a solution becomes a state. The hand check takes the scalar's derived bracket and substitutes

$$
\{\xi_{\mathrm{pot}}(\vec r),\pi(\vec r')\}=\delta^{3}(\vec r-\vec r')\ \longrightarrow\ [\xi_{\mathrm{fop,pot}}(\vec r),\pi_{\mathrm{fop}}(\vec r')]=i\tfrac{h}{2\pi}\,\delta^{3}(\vec r-\vec r'),
$$

then expands $\xi_{\mathrm{fop,pot}}=\sum_{\imath}(a_{\imath}u_{\imath}+a_{\imath}^{\dagger}u_{\imath}^{*})$ in the free action's modes, and the commutator forces $[a_{\imath},a_{k'}^{\dagger}]=\delta_{kk'}$: the mode coefficients become creation and annihilation operators, the Fock space is the representation of that algebra, and the vacuum is the state annihilated by every $a_{\imath}$ — four lines, every one of them absent from the corpus. The substitution is a postulate and not a theorem: no classical statement forces it, since the bracket's algebraic properties are consistent with many deformations, and the promotion is selected by its agreement with experiment and its consistency, not by derivation from the action. It also does not by itself define the Hilbert space's inner product, order operators in an interacting theory, remove ultraviolet divergences, or produce the $S$-matrix — those are the fourth step's problems. And it forbids calling the family's articles quantum: an action whose bracket has not been promoted is classical however quantum its notation looks, a propagator that is a Green function of a classical operator is not a Feynman propagator until time ordering is imposed by the promotion, and a current that is a bilinear of a classical field is not an operator until the field is.

### 5. What promotion would do to the currents, and what it leaves unchanged

The charge $Q=\int\mathrm{d}^{3}r\,j_{r'_{t}}$ would become an operator on the Fock space with integer eigenvalues — for the complex scalar and the Dirac field, whose phase symmetry is compact — and the quantisation of the charge to integers would be a one-line consequence of the compactness of the phase symmetry and of the promotion, not an independent postulate; the corpus does not have it because the mode expansion is not there. The stress would become an operator whose expectation value in a state is the state's energy, and its normal ordering a new problem, because the vacuum's energy is infinite without it — the first of the renormalisation's problems, which the corpus does not have. And the sign of the charge stays a convention: the family fixes it in its conventions sections and never in a result, and after promotion the sign becomes a physical label while the convention that fixes it remains a convention — a reader who confuses the two will think the corpus derived a sign it merely fixed.

### 6. What the bridge adds is a name for the gap

Adds: a name for the gap, a four-step map of it, and the identification of the classical half the family actually completes — the Green functions, the constraints, the count — so that a reader can say exactly what is missing (the promotion and the representation) instead of saying the corpus "does not quantise". Relabels nothing: the classical brackets, once derived, are the same brackets the articles use implicitly when they state a conjugate pair; the constraints are the articles' constraints; the counts are the articles' counts. What a quantised theory would add is item by item the Fock space and its vacuum, the mode expansions with their creation and annihilation operators, the time-ordered propagators (which differ from the corpus's Green functions by the ordering), the interaction picture and perturbative expansion, the $S$-matrix, the ultraviolet divergences and their renormalisation, the running couplings, and for connection theories the ghosts and BRST structure — each item a chapter of a textbook and a sentence here, and the disproportion is the point. Two rungs lie outside the map: the Schrödinger action is first order in time and its promotion is the canonical one taken directly on the pair with no separate Peierls step, while the matrix rung's bracket is a Dirac bracket on a constrained surface whose promotion is written nowhere, since the fifteen Gauss laws make the constraint algebra non-abelian and the promotion would need a ghost sector.

## What the Article Does Not Claim

- It does not derive the promotion: the promotion is a postulate, and Dirac's, not this corpus's.
- It does not present a path integral, though the corpus's path integral is sketched elsewhere.
- It does not give a scattering amplitude: a bridge is not a destination.
- It does not claim the family's articles are quantum, nor that a Green function is a Feynman propagator, nor that a classical bilinear current is an operator.
- It does not claim the corpus lacks quantisation altogether: the promotion is stated as a postulate elsewhere and applied in the field bands, and the boundary drawn here is the variational series' boundary, not the corpus's.

## Five-Sentence Summary

1. Each of the family's ten actions is quadratic, so it supplies linear equations, Green functions, a bracket and constraints, but no Hilbert space, vacuum or particle.
2. The Peierls bracket is the difference $G_{R}-G_{A}$ of the action's Green functions, which for the scalar reproduces the canonical bracket from the Pauli–Jordan function rather than assuming it.
3. Constrained actions replace it by the Dirac bracket, which removes the constrained pairs and turns the degree-of-freedom counts into phase-space statements — inventoried here, constructed nowhere.
4. The promotion is a single substitution of a commutator for the bracket that changes every symbol it touches, is a postulate rather than a theorem, and forbids calling the unpromoted articles quantum.
5. The bridge adds a name and a map for the gap, listing what a quantised theory would still need, and relabels none of the family's classical results.

## One-Sentence Version

The corpus's one-particle actions complete the classical half of quantisation — Green functions, constraints, counts — and stop before the single postulated substitution that would make their fields operators, so their propagators are Green functions and their currents are bilinears, not operators.

## What This Simplification Omits

- The introduction's full framing of where the quantisation is stated elsewhere in the corpus and the internal-note reference, the conventions' coupling resolution $\kappa=\frac{2\pi\varkappa}{h}$, the rung-exclusion discussion in full, the closing display of the summary, the summary of notation, the summary section, and the further reading.

Kept: the four-step table with what is taken, half-taken and not taken; the quadratic action with $\mathcal{D}$'s four forms and the no-scattering remark; the Peierls construction with $G=G_{R}-G_{A}$, the Pauli–Jordan function, $\omega_{\mathrm{mode},m}$ and the derived canonical bracket, plus the degeneracy argument; the Dirac bracket formula, its three constraint sites and the four counts; the promotion with the substituted bracket, the mode expansion and $[a,a^{\dagger}]=\delta$, the postulate's status, its four omissions and its four prohibitions; the charge, stress and sign ledger; and the bridge's adds-and-relabels with the full list of what a quantised theory would need and the two excluded rungs.
