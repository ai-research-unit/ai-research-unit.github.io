# __Hamiltonian Field Theory in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/hamiltonian-field-theory-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A field's conjugate momentum is not a number but an element of the dual module, the Legendre transform $\mathcal{H}=\langle\mathsf{P},\partial_{t}X\rangle-L$ is the same display at every rung, and the transform is regular exactly when the Hessian $\mathbb{H}=\delta^{2}L/\delta(\partial_{t}X)\delta(\partial_{t}X)$ is an isomorphism of modules — so the Hamiltonian density and the field Poisson bracket transcribe to a field theory, and the scalar column is the one where nothing is constrained and the bracket is standard.

## The Load-Bearing Ideas

### 1. The generic transform, and where it can fail

At every rung the field takes values in a module $\mathcal{M}$ over the algebra — the centre for the scalar rungs, the spinor module for Dirac, the complex vector space for Proca, the Hermitian matrices for the matrix rung — and the Lagrangian density is a real function of the field, its four derivatives and the position. The conjugate momentum is then an element of the dual module, $\mathsf{P}=\delta L/\delta(\partial_{t}X)\in\mathcal{M}^{*}$, defined by $\langle\mathsf{P},\delta X\rangle=\frac{d}{d\epsilon}L[X,\partial_{t}X+\epsilon\,\delta X]|_{\epsilon=0}$ with $\langle\cdot,\cdot\rangle$ the pairing the rung supplies — the Hermitian form for the scalar rungs, the spinor form for Dirac, the weighted sum for Proca, the trace for the matrix rung. The transform is $\mathcal{H}=\langle\mathsf{P},\partial_{t}X\rangle-L$ with Hamilton equations $\partial_{t}X=\delta H/\delta\mathsf{P}$ and $\partial_{t}\mathsf{P}=-\delta H/\delta X$; what differs between rungs is only the Hessian $\mathbb{H}:\mathcal{M}\to\mathcal{M}^{*}$, and the transform is regular when $\mathbb{H}$ is an isomorphism — at the central rung $\mathbb{H}$ is the identity on $\mathbb{C}$ and regularity is invisible, while at four of the five rungs it is not, and the failure is the constraint.

### 2. The regularity table, and four different failures

| rung | value space $\mathcal{M}$ | conjugate momentum | Hessian | constraint structure | bracket |
|---|---|---|---|---|---|
| Schrödinger | $\mathbb{C}$ | $i\tilde\Xi^{*}$ | rank zero: first order in the velocity | none; four word momenta vanish identically | the canonical bracket on $(\tilde\Xi,\tilde Q_{\mathrm{id}})$ |
| Klein–Gordon | $\mathbb{C}$ | $\pi=(\partial\xi/\partial r'_{t})^{*}$ | the identity: regular | none | the field Poisson bracket |
| Dirac | the spinor module | the first-order bilinear; $\pi-i\tilde\Xi^{\dagger}\approx0$ | rank zero | eight second-class, four degrees of freedom | the Dirac bracket, then the anticommutator |
| Proca | the complex vector part | $\pi_{0}=0$; $\pi_{\imath}=-F_{0\imath}^{*}$ | rank three of four | two second-class, three degrees of freedom | the Dirac bracket |
| $\mathrm{SU}(4)$ | Hermitian $4\times4$ and the connection | $\mathsf{P}=(D_{t}\Xi)^{\dagger}$; the connection's momenta constrained | regular on the sixteen matter directions, singular on the fifteen connection directions | fifteen first-class Gauss laws, fifteen degrees of freedom | the bracket with the trace pairing, projected by the Gauss laws |

Read by column, the four failures are four different things and only one is a gauge symmetry: the Schrödinger rung's vanishing Hessian is a first-order action whose Legendre transform is carried by the kinetic matrix instead of the second variation (which is why the Schrödinger articles speak of a kinetic metric); the Dirac rung's vanishing Hessian is also first order but its consequence is a genuine constraint pair, since the spinor's conjugate is not free to be eliminated and the four components carry eight real second-class conditions; the Proca rung's rank-three Hessian is a second-class constraint of the same kind, with $\pi_{0}=0$ and the Gauss law, which is why the Proca fluid's Euler equation is two components and not four; and the connection's rank-three Hessian is the one first-class failure — its kernel is the gauge orbit, the Gauss laws generate the gauge transformations, and no gauge-invariant quantity depends on the eliminated direction. A reader who treats all four as "the Legendre transform is singular" has the right formal statement and the wrong physics.

### 3. The scalar column: momentum, density, equations

With $\mathcal{L}=-(\partial/\partial r'_{t}\xi^{*})(\partial/\partial r'_{t}\xi)+\sum_{\imath}|\partial_{\imath}\xi|^{2}-4\pi^{2}\nu_{m}^{2}|\xi|^{2}$ up to the overall sign convention of the sources, the conjugate momentum field is

$$
\pi=\frac{\partial\mathcal{L}}{\partial(\partial\xi/\partial r'_{t})}=\Bigl(\partial\xi/\partial r'_{t}\Bigr)^{*},\qquad \pi^{\dagger}=\partial\xi/\partial r'_{t},
$$

both formulas needed because the field is complex; the transform is regular, since $\pi$ determines $\partial\xi/\partial r'_{t}$ and conversely ($\partial\xi/\partial r'_{t}=\pi^{\dagger}$), so the phase space is the full space of pairs $(\xi,\pi)$ at each position with no constraint — the point at which the scalar field differs from the Dirac field's second-class $\pi-i\tilde\Xi^{\dagger}\approx0$ and from the Maxwell field's two first-class constraints. The Hamiltonian density is

$$
\mathcal{H}=\pi\,\partial\xi/\partial r'_{t}+\pi^{\dagger}\Bigl(\partial\xi/\partial r'_{t}\Bigr)^{*}-\mathcal{L}=|\partial\xi/\partial r'_{t}|^{2}+|\vec\nabla_{\Phi}\xi|^{2}+4\pi^{2}\nu_{m}^{2}|\xi|^{2},
$$

a sum of three squares — and it is *not* minus the Lagrangian density, since $-\mathcal{L}$ differs from $\mathcal{H}$ by the kinetic term again, because the Legendre transform of a complex field pairs $\pi$ with $\partial\xi/\partial r'_{t}$ *and* $\pi^{\dagger}$ with its conjugate. It is the energy density: exactly the $T_{00}$ of the Noether article, positive because it is a sum of squares — the Hamiltonian and the energy are the same functional, which is the content of the Legendre transform for a Lagrangian with no explicit time dependence. Hamilton's equations, $\partial\xi/\partial r'_{t}=\delta H/\delta\pi^{\dagger}=\pi^{\dagger}$ and $\partial\pi/\partial r'_{t}=-\delta H/\delta\xi^{\dagger}=-(\Delta_{\Phi}\xi-4\pi^{2}\nu_{m}^{2}\xi)$, eliminate to $\partial^{2}\xi/\partial{r'_{t}}^{2}=(\Delta_{\Phi}\xi-4\pi^{2}\nu_{m}^{2}\xi)$, the Klein–Gordon equation — the Hamiltonian equations and the Euler–Lagrange equation are the same equations, the only new feature being that the conjugate equation is a PDE for a density rather than an ODE for a number.

### 4. The field bracket is the finite bracket applied at every point

For functionals $A[\xi,\pi]$, $B[\xi,\pi]$,

$$
\{A,B\}=\int d^{3}r\Bigl(\frac{\delta A}{\delta\xi}\frac{\delta B}{\delta\pi}+\frac{\delta A}{\delta\xi^{*}}\frac{\delta B}{\delta\pi^{\dagger}}-\frac{\delta A}{\delta\pi}\frac{\delta B}{\delta\xi}-\frac{\delta A}{\delta\pi^{\dagger}}\frac{\delta B}{\delta\xi^{*}}\Bigr),
$$

so that $\{\xi(\vec r),\pi(\vec y)\}=\delta^{3}(\vec r-\vec y)$ and the pairs $(\xi,\xi)$ and $(\pi,\pi)$ vanish, the conjugates carrying the mirrored signs. The bracket is antisymmetric and satisfies the Jacobi identity *locally*: the Jacobi sum of three functionals is an integral of terms each of which is the Jacobi sum of the corresponding local expression in $(\xi,\pi)$ at a point, which vanishes because the finite-dimensional bracket of the canonical pair vanishes — so the field bracket is not a new algebraic structure but the same bracket applied at every point and integrated, the delta functions being the statement that distinct points do not interact through the bracket. The flow of the total Hamiltonian along it is the field equation: $\partial A/\partial r'_{t}=\{A,H\}$.

### 5. Energy conservation, and the flux

Differentiating $\mathcal{H}$ and using the equation of motion gives the local conservation law

$$
\frac{\partial}{\partial r'_{t}}\mathcal{H}+\vec\nabla_{\Phi}\cdot\vec S=0,\qquad \vec S=-\Bigl(\Bigl(\partial\xi/\partial r'_{t}\Bigr)^{*}\vec\nabla_{\Phi}\xi+\partial\xi/\partial r'_{t}\vec\nabla_{\Phi}\xi^{*}\Bigr)=-\bigl(\pi\nabla\xi+\pi^{\dagger}\nabla\xi^{*}\bigr),
$$

the mass terms cancelling between the time derivative of $\nu_{m}^{2}|\xi|^{2}$ and the equation of motion and the surviving terms forming a divergence; $\vec S$ is the energy flux, and for a single plane wave $\xi=\xi_{0}\exp(i\theta_{\mathrm{pwp}})$ one has $\vec S=2\omega\,2\pi\vec\nu_{\Phi}|\xi_{0}|^{2}$, directed along the wavevector, so the energy travels the way the wave travels. Integrating over a volume with vanishing flux at infinity makes $P_{\jmath}=\int T_{t\jmath}\,d^{3}r$ time-independent — the flux of the stress–energy article is a conserved current.

### 6. What the algebra gives here, and what it does not

The Hamiltonian density is a Hermitian form: the kinetic, gradient and mass contributions are each the scalar part of a form built from the field and its gradient, assembled as $\mathrm{Sc}[(\tilde\nabla_{\Phi}\tilde\Xi)^{*}(\tilde\nabla_{\Phi}\tilde\Xi)]+4\pi^{2}\nu_{m}^{2}\mathrm{Sc}[\tilde\Xi^{*}\tilde\Xi]$ — the algebra's own pairing, not a transcription of a foreign object, with the $ir'_{t}$ convention making the kinetic term positive. The energy density and the flux are one sector element, the scalar and vector parts of the Hermitian biquaternion $\tilde\Sigma_{\Psi}=\mathcal{H}e_{t}+i\vec S\in\mathbb{B}_{\Psi}$ with $\tilde\nabla_{\Phi}\tilde\Sigma_{\Psi}=0$ on shell — the same element, in the same sector and arrangement, that the electromagnetic field's energy–momentum occupies. What the algebra does not give is a modification of the bracket: the scalar field is central, its conjugate central, and the bracket standard, with the Jacobi identity holding for the same local reason as in a finite system and no algebraic anomaly — the brackets where the algebra's non-commutativity is load-bearing are those of the fields that carry an index, the Dirac field and the connections, whose momenta are constrained. The formalism is the instantaneous one: in the covariant (De Donder–Weyl) formalism the conjugate is a quadruple of momenta $p_{\imath}=\partial\mathcal{L}/\partial(\partial\xi/\partial R_{\imath})$ and the Hamiltonian is $\sum_{\imath}p_{\imath}\partial_{\imath}\xi-\mathcal{L}$, with no covariant Poisson bracket because no single time is singled out; the instantaneous density is the time component of the conserved multimomentum current, $\mathcal{H}=J_{00}$, which is why the two descriptions agree on the energy.

## What the Article Does Not Claim

- It does not claim the algebra changes the bracket in the scalar column: the transcription is complete and uninteresting there, which is exactly why the classical canonical structure can be handed to the quantization article untouched.
- It does not claim the four singular Hessians are one failure: only the connection's is a gauge symmetry, and the other three are first-order actions or second-class constraints.
- It does not claim $\mathcal{H}=-\mathcal{L}$: for a complex field the two differ by the kinetic term.
- It does not develop the covariant formalism, whose geometry and hyperregularity theorem belong to the mathematical corpus; only the point of contact $\mathcal{H}=J_{00}$ is recorded.

## Five-Sentence Summary

1. The conjugate momentum is an element of the dual module, the Legendre transform is $\mathcal{H}=\langle\mathsf{P},\partial_{t}X\rangle-L$ at every rung, and regularity is invertibility of the Hessian $\mathbb{H}$.
2. Of the five rungs only Klein–Gordon is regular; Schrödinger and Dirac have rank-zero Hessians, Proca rank three of four, and the connection is singular exactly on the gauge directions, which is the only first-class failure.
3. For the scalar field $\pi=(\partial\xi/\partial r'_{t})^{*}$ and $\mathcal{H}=|\partial\xi/\partial r'_{t}|^{2}+|\vec\nabla_{\Phi}\xi|^{2}+4\pi^{2}\nu_{m}^{2}|\xi|^{2}$, a sum of three squares equal to $T_{00}$ and not minus $\mathcal{L}$.
4. The field Poisson bracket is the finite-dimensional bracket applied at every point and integrated, with delta-function canonical relations and a local Jacobi identity, and Hamilton's equations reproduce the Klein–Gordon equation.
5. $\partial_{t}\mathcal{H}+\vec\nabla_{\Phi}\cdot\vec S=0$ with $\vec S=-(\pi\nabla\xi+\pi^{\dagger}\nabla\xi^{*})$, and the energy density with the flux are the scalar and vector parts of one Hermitian biquaternion $\tilde\Sigma_{\Psi}$.

## One-Sentence Version

The Legendre transform, its regularity condition and the field Poisson bracket transcribe to biquaternionic field theory rung by rung, with the scalar column regular and standard, its density a sum of three squares equal to $T_{00}$, and its energy and flux packaged as one sector element.

## What This Simplification Omits

- The companion-article list, the finite-dimensional preamble, the algebra's sector reading of the density, the other four columns' detailed derivations, the contraction of the covariant formalism with the multisymplectic corpus, the summary of notation, the summary, and the further reading.

Kept: the generic transform with the dual-module momentum, the pairing list, Hamilton equations and the Hessian statement; the full five-row regularity table with the four-way reading; the scalar momentum, its invertibility, the density as three squares, the not-minus-$\mathcal{L}$ remark, Hamilton's equations and the Klein–Gordon recovery; the functional bracket with its canonical relations and local Jacobi argument; the conservation law with the flux, the plane-wave value and the four-momentum; and the Hermitian-form density, the $\tilde\Sigma_{\Psi}$ packaging, the bracket statement and the covariant contrast with $\mathcal{H}=J_{00}$.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the Legendre transform's momentum, and the projection read is the canonical pair.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde{\mathsf{P}}_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde{\mathsf{P}}_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec{\mathsf{P}}_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec{\mathsf{P}}_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec{\mathsf{P}}_{\mathrm{nil},+-}^{2}=0,\quad \vec{\mathsf{P}}_{\mathrm{nil},-+}^{2}=0$ and $\vec{\mathsf{P}}_{\mathrm{nil},+-}\vec{\mathsf{P}}_{\mathrm{nil},-+}=\tilde{\mathsf{P}}_{\mathrm{id},++},\quad \vec{\mathsf{P}}_{\mathrm{nil},-+}\vec{\mathsf{P}}_{\mathrm{nil},+-}=\tilde{\mathsf{P}}_{\mathrm{id},--}$, and $\{\vec{\mathsf{P}}_{\mathrm{nil},+-},\vec{\mathsf{P}}_{\mathrm{nil},-+}\}=\tilde{\mathsf{P}}_{\mathrm{id},++}+\tilde{\mathsf{P}}_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde{\mathsf{P}}_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde{\mathsf{P}}_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde{\mathsf{P}}_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
