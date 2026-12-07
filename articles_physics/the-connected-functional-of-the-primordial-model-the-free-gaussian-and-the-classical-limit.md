# __The Connected Functional of the Primordial Model: The Free Gaussian and the Classical Limit__

----> <a href="../articles_physics_simplified/the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The model's $Z$ is one integral. What is its logarithm, and what does the tree-level part of it say?

**The answer.**

$$
\boxed{\;W[\tilde J]=\tfrac12\bigl\langle J,\;K^{-1}J\bigr\rangle+\mathcal{O}\bigl(y,\lambda\bigr),
\qquad
K=\mathrm{diag}\bigl(K_{A},\,K_{\xi},\,K_{\Xi}\bigr),
\qquad
W_{\mathrm{tree}}=S[\Xi_{\mathrm{cl}}]+\langle J,\Xi_{\mathrm{cl}}\rangle;\;}
$$

three kernels, no mixing between them, and the tree-level connected functional is the sourced classical action read at the solution of the sourced field equations.

**Two statements.** The Gaussian factorises over the three carriers because the quadratic part of the primordial density does not mix a connection with a fermion or a scalar with a connection at two points — the content's quantum numbers forbid it and the census says so. And the classical limit of $W$ is not a separate computation: it is the Legendre transform of the classical action, which is what makes the tree-level field equations of this phase the stationary conditions of the connected functional.

**The scope.** Above $M_{\mathrm{VR}}$, at $\Xi=0$, at loop order zero for the second half of the article and at one loop only where the determinants are quoted. The propagators are cited and not recounted.

**Position.** The second article of the pack, after [the generating functional](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html). The general statements are [the general article](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html)'s — the logarithm, the connected correlators, the exponential formula — and the convexity is [the effective action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html)'s condition read on this potential.

## The Gaussian About $\Xi=0$

**One integral, three blocks.** The quadratic part of the primordial density is a sum of three terms, one per carrier, and no term pairs two carriers:

$$
\mathcal{L}^{(2)}=\tfrac12 A_{a}\bigl(\Box\,\delta_{ab}\bigr)A_{b}+\bar\xi_{\alpha}\bigl(i\slashed\partial\bigr)_{\alpha\beta}\xi_{\beta}-\mu_{\Xi}\operatorname{tr}\Xi^{2}-\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}.
$$

The first term is the connection's, with the fifteen generators' Killing form in the trace normalisation the machinery fixes; the second is the eight Weyl fields', one first-order operator each; the third is the scalar's, with two coefficients and not one.

**Why no mixing is a statement and not a convenience.** A two-point term pairing $A$ with $\Xi$ would have to be a Lorentz scalar, invariant under $\mathrm{SU}(4)$, built from one connection and two scalars — that is, a term of the form $A_{\imath}\operatorname{tr}(\Xi D_{\imath}\Xi)$, which carries a derivative and is a three-point structure, not a two-point one. The census's row list is the proof: no admissible row pairs a connection with one scalar without a derivative, and a derivative at two points is a momentum factor and not a mass mixing. The same argument forbids a $\bar\xi\xi A$ mass term and a $\bar\xi\xi\Xi$ term at two points beyond the Yukawa, which is a three-point vertex.

**So the kernel is block diagonal and the Gaussian is three Gaussians.** Writing $K$ for the quadratic operator and $K^{-1}$ for its inverse on each block,

$$
W[\tilde J]=\tfrac12\bigl\langle J_{\Xi},K_{\Xi}^{-1}J_{\Xi}\bigr\rangle+\tfrac12\bigl\langle J_{A},K_{A}^{-1}J_{A}\bigr\rangle+\bigl\langle \bar J_{\bar\xi},K_{\xi}^{-1}J_{\xi}\bigr\rangle+\mathcal{O}\bigl(y,\lambda_{1},\dots,\lambda_{4}\bigr),
$$

with the fermionic term carrying the Berezin pairing and the sign that goes with it. The $\mathcal{O}$ is not small in the model — the quartics are not parametrically weak — it is the loop order, and it is the expansion in $\frac{1}{2\pi}$ and not in a coupling.

**The inverse kernels are the propagators, and they are the band's.** Fifteen massless connections, eight massless Weyl fields, sixteen scalars: fifteen at $m^{2}=\mu_{\Xi}$ and the trace direction at $m^{2}=\mu_{\Xi}+4\mu_{s}$. The list is [the tree-level apparatus](the-tree-level-quantum-apparatus-above-m-vr-seven-vertices-sixteen-scalar-propagators-and-no-loop-to-use-them-in.html)'s, and this article cites it rather than writing sixteen propagators again: what the connected functional adds is the statement that these sixteen masses are the eigenvalues of one block, and that the block's two values are the two masses of [the mass article](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html).

**The four is $\operatorname{tr}\mathbb 1$.** The trace direction is one real field, and its mass differs from the fifteen by $4\mu_{s}$ because $\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{2}$ separate on the identity: along $\Xi=c\,\mathbb 1$, $\operatorname{tr}\Xi^{2}=4c^{2}$ and $(\operatorname{tr}\Xi)^{2}=16c^{2}$, so the coefficient along the trace is $\mu_{\Xi}+4\mu_{s}$ and the $4$ is the dimension of the defining representation. That is the only numerical statement the Gaussian makes that a reader cannot read off the density.

## The Classical Limit

**$W$ at tree level is a Legendre transform, and the transform of the action is the action.** At order zero in $\frac{1}{2\pi}$ the integral is its saddle,

$$
Z[\tilde J]\;\longrightarrow\;\exp\Bigl(i\frac{2\pi}{h}\bigl(S[\Xi_{\mathrm{cl}}]+\langle J,\Xi_{\mathrm{cl}}\rangle\bigr)\Bigr),
\qquad
W_{\mathrm{tree}}[\tilde J]=S[\Xi_{\mathrm{cl}}]+\langle J,\Xi_{\mathrm{cl}}\rangle,
$$

where $\Xi_{\mathrm{cl}}$ solves $\delta S+\langle J,\delta\Xi\rangle=0$. The two statements to keep apart are that $S[\Xi_{\mathrm{cl}}]$ is the action evaluated at the sourced solution, and that $\Gamma_{\mathrm{tree}}$ — the Legendre transform of $W_{\mathrm{tree}}$ — is $S$ itself. The first is a number for each source; the second is the statement that the effective action's tree part is the classical action, which is why the loop expansion of $\Gamma$ begins at one loop and not at zero.

**The stationary conditions are the model's field equations.** $\delta S+\langle J,\delta\Xi\rangle=0$ is the sourced system of [The Tree-Level Field Equations Above $M_{\mathrm{VR}}$](the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html): one sourced Yang–Mills equation, one covariant matrix wave equation, sixteen first-order Weyl systems. The identification is line by line and not by analogy — the connection's equation carries the current built from the fermions and from the scalar's covariant derivative, and that same current is what a derivative of $W$ with respect to $J_{A}$ returns.

**Three consequences, each worth a line.**

- **The classical limit does not linearise the model.** The Yang–Mills equation is sourced, nonlinear and coupled, so $W_{\mathrm{tree}}$ is not a Gaussian in the sources even though its quadratic part is. The Gaussian of the previous section is the $J^{2}$ term; the rest of $W_{\mathrm{tree}}$ is the interaction, resummed into the solution.
- **The four exact families survive the transform.** The trace direction, the constant background, the force-free limit and the eikonal corner are exact solutions of the sourced system, so at those configurations $W_{\mathrm{tree}}$ is exact and not a truncation. That is the sentence that makes the classical limit of this model more than a definition.
- **The source is what makes the saddle unique.** Without a source the saddle is a family — the gauge orbit of $\Xi=0$ — and the Legendre transform is not defined. With an external source in each of the four carriers the saddle is unique modulo the gauge, and the transform is taken after the fixing, which is why the fixing sits in $Z$ and not in $W$ alone.

## The Second Derivative, and the Legendre Pair

**The check that ties $W$ to $\Gamma$ without a loop.** In the Gaussian the Legendre transform is computable in closed form, and it is worth doing once because the result is the statement every later rung uses:

$$
W[J]=\tfrac12\langle J,K^{-1}J\rangle
\quad\Longrightarrow\quad
\phi_{\mathrm{cl}}=K^{-1}J,\qquad
\Gamma[\phi_{\mathrm{cl}}]=\langle J,\phi_{\mathrm{cl}}\rangle-\tfrac12\langle J,K^{-1}J\rangle=\tfrac12\langle \phi_{\mathrm{cl}},K\phi_{\mathrm{cl}}\rangle .
$$

The transform is a difference of two bilinears and returns one half of the first: the two functionals are one quadratic form read in two variables, and the second derivatives are $\Gamma^{(2)}=K$ and $W^{(2)}=K^{-1}$, which is the involution stated in derivatives. This is the exact content of the sentence $\Gamma_{\mathrm{tree}}=S$, at the order where the action *is* its quadratic part.

**Where the two differ off the Gaussian, and by how much.** Beyond the quadratic term the transform is implicit: $\phi_{\mathrm{cl}}$ solves $\phi+\partial V/\partial\phi=J$ rather than $\phi=K^{-1}J$, and the transform's value is no longer one half of a bilinear. The difference is the interaction's, and it is not small in this model — $\lambda_{1}$ is not a perturbation parameter — which is why the corpus writes the classical limit as a saddle and not as a series.

**Three readings of the pair, each used later in the pack.**

- **The kernel is the mass matrix.** $W^{(2)}$'s poles are the particles, so the propagator table is a statement about the second derivative of the connected functional and not an independent object.
- **The inverse is taken block by block.** Because no two-point row pairs two carriers, $K^{-1}$ is the direct sum of three inverses, and $\Gamma$'s quadratic part is the sum of three terms. A mixing would make the transform a matrix inversion of a coupled system; the census's silence on cross-carrier two-point rows is what makes it three.
- **The sign of the quadratic form is the stability.** $W$ is concave and $\Gamma$ convex in the same variable, and the eigenvalues' signs are the same statement read twice. That is the next section's condition, and it is a property of $K$ and not of the potential's shape at large field.

**What the pair does not do at this rung.** It does not renormalise. The Gaussian's $K^{-1}$ is the bare propagator, and its loop integrals diverge in four dimensions; the subtraction is [the third article](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html)'s, and the divergence is why the second derivative is a distribution rather than a function at coincidence.

## Stability as Convexity

**The condition is positivity of a Hessian, and the Hessian is the mass matrix.** $\Gamma^{(2)}$ at $\Xi=0$ is the quadratic operator of the density, whose scalar block is

$$
\bigl(K_{\Xi}\bigr)_{ij,kl}=\mu_{\Xi}\bigl(\delta_{il}\delta_{jk}-\tfrac14\delta_{ij}\delta_{kl}\bigr)+\bigl(\mu_{\Xi}+4\mu_{s}\bigr)\tfrac14\delta_{ij}\delta_{kl},
$$

in the basis that separates the traceless part from the trace. Its eigenvalues are $\mu_{\Xi}$ on the fifteen and $\mu_{\Xi}+4\mu_{s}$ on the one, so

$$
\Gamma\text{ convex at }\Xi=0\iff \mu_{\Xi}>0\ \text{and}\ \mu_{\Xi}+4\mu_{s}>0,
$$

and the corpus's stronger pair $\mu_{\Xi}>0$, $\mu_{s}>0$ is sufficient and is what the potential's own article assumes.

**Convexity is convexity in the real form.** The comparison of two module elements is made through $\langle\cdot,\cdot\rangle$, the positive-definite Hilbert–Schmidt form, and on the sixteen real components this is ordinary convexity of a function of sixteen variables. The sector signs belong to the indefinite form and not to this one; a reader who confuses the two will conclude that a positive Hessian is not positive, which is the one error this section exists to prevent.

**What convexity does and does not buy.** It buys a unique saddle for each source, hence a well-defined Legendre transform, hence $W$ and $\Gamma$ as functions rather than as correspondences. It does not buy stability of the *broken* phase, does not survive to a background where the potential's minimum moves, and says nothing about the region where the one-loop term overtakes the tree term — at $\rho\gtrsim9\mu$ at $\lambda_{1}=1$, where the logarithm is already larger than the quartic and the expansion is not an expansion.

**The physical reading, in one sentence.** $\mu_{\Xi}>0$ and $\mu_{\Xi}+4\mu_{s}>0$ say that the symmetric point is a minimum of the primordial potential, which is [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html)'s statement, read here as a property of the connected functional rather than of the potential alone.

## What This Article Does Not Do

**It does not compute the interacting $W$.** Every statement above the Gaussian is either exact (the Legendre transform, the stationary conditions, the four families) or one loop (the determinants quoted in the previous article). There is no resummation, no large-$N$ limit and no mean-field approximation here; the mean-field series is a truncation of the effective action and its place is [the third article](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html).

**It does not re-derive a propagator.** The sixteen scalar propagators, the fifteen massless connections and the eight massless Weyl fields are the apparatus article's, and their masses are the mass article's. This article's contribution is the block structure and the identification of the tree-level connected functional with the sourced solution.

**It does not cross $M_{\mathrm{VR}}$.** Below the restructuring the expansion point is the broken vacuum, the kernel has five types of propagator and not three, and the two masses are not $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$. The boundary is [the previous article](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html)'s sentence, and it holds here too.

## The Four Families, Read on the Connected Functional

**Why the families matter here and not only in the field-equation article.** A tree-level $W$ is exact when the sourced solution is exact. The field-equation article names four families of exact solutions; each of them is therefore a configuration at which $W_{\mathrm{tree}}$ is the whole of $W$ and not a truncation, and each says something different about the functional.

| family | what is exact | what it says about $W$ |
|---|---|---|
| the trace direction, $\Xi=c\,\mathbb 1$ | every commutator with $A$ vanishes | $W$ reduces to a function of one real source, $J_{\mathrm{tr}}$ |
| the constant background | the covariant derivative acts as a constant matrix | $W$ is a polynomial in the sources at uniform $J$ |
| the force-free limit, $g_{4}=0$ | the system decouples into fifteen copies of one | $W$ factorises over the algebra, one factor per generator |
| the eikonal corner | the phase is the line integral of the potential | $W$'s leading term is one integral along the path |

**The trace direction is the one that is exact for a structural reason.** Every commutator with the identity vanishes, so the covariant derivative flattens, the transport term in the Yang–Mills equation disappears, and the sixteen scalars separate into the fifteen traceless directions and the trace. A source along the trace therefore probes a sector that is exactly linear in the connection, which is why $W$'s dependence on $J_{\mathrm{tr}}$ is the Gaussian's plus nothing: the interactions along the trace are the potential's and not the connection's.

**The constant background is exact and is not a solution of the interacting theory.** At constant $\Xi$ and constant $A$ the field strengths vanish but the potential's gradient does not, so the configuration solves the equations only where the potential is stationary. What is exact is the *derivative* structure: $W$ at uniform sources is a polynomial of finite degree in the sources, with the degree set by the potential's quartic. That is the statement the one-loop potential uses when it treats the background as constant.

**The force-free limit is the check that the functional factorises.** At $g_{4}=0$ the fifteen connections decouple, and $W$ becomes fifteen copies of one Abelian functional times the scalar's and the fermions'. A computation at $g_{4}\neq0$ that does not reduce to this limit is wrong, and the limit is the cheapest check the pack offers.

**The eikonal corner is where $W$'s nonlocality is visible.** In the corner the phase is the line integral of the potential along the path, and $W$'s leading term is a functional of the path and not of a field. That is the one place in this article where $W$ is written as an integral rather than as a solution, and it is the corner the corpus's WKB article computes.

## Checks

1. **The blocks close.** $30+16+16=62$ degrees of freedom, the same sixty-two the census fixes and [the first article](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html) counts, and the kernel is block diagonal in the carrier index: no two-point row of the census pairs two different carriers. $\checkmark$
2. **The two masses are the two eigenvalues.** On the traceless part the coefficient is $\mu_{\Xi}$; on the trace it is $\mu_{\Xi}+4\mu_{s}$; the $4=\operatorname{tr}\mathbb 1$ and there is no third eigenvalue. $\checkmark$
3. **The tree identity.** $\Gamma_{\mathrm{tree}}=S$ and $W_{\mathrm{tree}}=S[\Xi_{\mathrm{cl}}]+\langle J,\Xi_{\mathrm{cl}}\rangle$ satisfy $W+\Gamma=\langle J,\Xi_{\mathrm{cl}}\rangle$ identically. $\checkmark$
4. **The stationarity is the equation.** $\delta W/\delta J=\Xi_{\mathrm{cl}}$ at the saddle reproduces the sourced system's three equations, one per carrier. $\checkmark$
5. **The convexity is the mass condition.** $\mu_{\Xi}>0$ and $\mu_{\Xi}+4\mu_{s}>0$ are the leading principal minors of the scalar block's two eigenvalues. $\checkmark$

## Summary

The connected functional of the primordial phase is three Gaussians and one interaction. The kernel is block diagonal because no admissible two-point row pairs two carriers; its inverses are the fifteen massless connections, the eight massless Weyl fields and the sixteen scalars at $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$. At tree level $W$ is the sourced classical action at the solution of the model's own field equations, and the Legendre transform of that is the classical action itself, which is why the loop expansion of the effective action starts at one loop. Stability is convexity, convexity is positivity of the two masses, and both are the potential's symmetric minimum read as a property of $W$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $K_{A},K_{\xi},K_{\Xi}$ | the three blocks of the quadratic kernel |
| $\mu_{\Xi}$ | the common mass of the fifteen traceless scalar directions |
| $\mu_{\Xi}+4\mu_{s}$ | the mass of the trace direction |
| $W_{\mathrm{tree}}$ | $S[\Xi_{\mathrm{cl}}]+\langle J,\Xi_{\mathrm{cl}}\rangle$ |
| $\Gamma_{\mathrm{tree}}$ | $S$, the classical action |

## Further Reading

- [The Generating Functional of the Primordial Model](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html), for the roster and the measure.
- [The Tree-Level Quantum Apparatus Above $M_{\mathrm{VR}}$](the-tree-level-quantum-apparatus-above-m-vr-seven-vertices-sixteen-scalar-propagators-and-no-loop-to-use-them-in.html), for the sixteen scalar propagators and the seven vertex types.
- [The Tree-Level Field Equations Above $M_{\mathrm{VR}}$](the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html), for the sourced system and the four exact families.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html), for the minimum whose positivity this article reads as convexity.
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html), for the eigenvalues.
