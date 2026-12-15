# __The Lagrangian of a Model: Four Declarations Fix One Density (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-lagrangian-of-a-model-four-declarations-fix-one-density.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A model in this corpus is four declarations and then a density — the carrier roster it uses, the group and what that group accepts, the field content with its reality type, and the coefficients — after which the filters cut the candidate terms down to one real scalar density of one shape with a ceiling of two derivatives, and the rest of the article works the case every member of the category inherits: the relativistic particle and the second-order field, in the scalar column.

## The Load-Bearing Ideas

### 1. Four declarations, three filters, one density

| declaration | what it fixes |
|---|---|
| the carrier roster it uses | which of the three carriers appear: the line $\mathbb{R}e_{t}$, the plane $\Sigma(\vec u)$, the vector part $\mathfrak{k}$ |
| the group, and what it accepts | which carriers the group acts on, in what dimension and reality type |
| the field content and its reality type | the fields, their slots, and what each of the four conjugations does to them |
| the coefficients | forced by the basis, required from outside invariance, or declared |

The fourth row is the one that is not a choice, and the three words are the corpus's whole account of where a number comes from: *forced* when the basis fixes it (a trace, a determinant, a normalisation the algebra already carries), *required* when something other than invariance demands it and states the demand (unitarity, a quantum, a measured mass), *declared* when nothing in the corpus fixes it and the coefficient is labelled as one — a coefficient that cannot be given one of the three labels has not been understood. Then three filters run: invariance as a linear condition on a graded candidate space, returning a subspace and not a list; the closure count, which makes that space finite (dimension, locality and the count end the search); and the residue, the coefficients invariance cannot fix, which is the fourth declaration's declared class. The output is one real scalar density $\mathcal{L}$ on the material frame and that is all a model supplies — no model declares its own integral, measure, dimension or zero; and a model that cannot fill a row does not have that row's object, so the failing row is the obstruction.

### 2. One shape, and only two things vary across rungs

$$
\mathcal{L}=\underbrace{\text{the pairing of the field's derivatives against itself}}_{\text{kinetic}}\;-\;\underbrace{\text{one algebraic term}}_{\text{potential, mass, quartic}} .
$$

Two parts, and the minus is the whole of the physics: the first part is the gradient of the field contracted against itself through the pairing the transformation law selects — the Hermitian form $\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ for a complex field, the quaternionic form $\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$ for a real one — and the second carries no derivative at all, being a function of the field's value at the point. Across the five rungs only two things change: the order of the equation the kinetic term produces (second order at Klein–Gordon, Proca and the matrix rung, first order at Schrödinger and Dirac) and the content of the algebraic term (a potential, a mass, a quartic). Everything else is invariant — the minus, the pairing's role, the gradient only in the kinetic part, exactly one algebraic term — so a reader with one rung's density can write another's by answering those two questions. The sign convention is fixed once and inherited: the kinetic term enters with the sign making the pairing positive on the Euclidean slice, the algebraic term with the opposite sign, and every rung then agrees on the sign of its own energy — a declaration the corpus makes once for all rungs rather than once per model. The one place the shape is not a single term is the coupling: a gauge rung replaces the gradient by a covariant one, so the expansion produces the cubic and quartic terms a gauge theory needs, and the shape is unchanged.

### 3. The order bound is a theorem, not a habit

A density carrying a second derivative of the field returns, by the Legendre transform, a conjugate momentum depending on the field's acceleration; the Hamiltonian is then linear in the momentum conjugate to the field's velocity, and a Hamiltonian linear in a momentum is unbounded below, so the theory has no ground state — a defect of the order and not of a coefficient. That is Ostrogradsky's theorem, and its consequence here is that the category has five rungs and not more: every density in it carries at most one derivative of the field (the Klein–Gordon kinetic term is a product of first derivatives, and its equation comes out second order because the variation moves one derivative onto the other factor), so every equation is at most second order, and a sixth rung built on a second derivative would have no ground state. The higher-derivative terms the corpus does write are not admitted by relaxing the bound: each is written with the scale that suppresses it, so the extra mode sits far above the energies at which the truncation is read — the bound is not evaded, it is made irrelevant at the scale of the truncation.

### 4. The particle: the action is the biquaternion norm of the displacement

$$
S=-m\int\sqrt{-d\tilde R_{\Phi}\,d\tilde R_{\Phi}^{\natural}}=-m\int\sqrt{-\langle d\tilde R_{\Phi}\rangle_{\natural}},
$$

with $\tilde R_{\Phi}=ir'_{t}e_{t}+r_{x}\vec e_{x}+r_{y}\vec e_{y}+r_{z}\vec e_{z}$ the four-position biquaternion, so that the integrand is the invariant interval; parametrising by coordinate time gives

$$
S=-m\int\frac{dr'_{t}}{\cosh\theta_{\mathrm{rap}}}=\int\mathrm{Lag}\,dr'_{t},\qquad \mathrm{Lag}=-m\sqrt{1-\tanh^{2}\theta_{\mathrm{rap}}}=-m\operatorname{sech}\theta_{\mathrm{rap}},\qquad \cosh\theta_{\mathrm{rap}}=\frac{1}{\sqrt{1-\tanh^{2}\theta_{\mathrm{rap}}}} .
$$

The reduction from the invariant to the standard Lagrangian was checked at three velocities, the two expressions agreeing to six decimal places in each case; the action is a Lorentz scalar because a rotor acts on $d\tilde R_{\Phi}$ and its conjugate in the same way and $\langle d\tilde R_{\Phi}\rangle_{\natural}$ is invariant. Parametrised by proper time with $\tilde V_{\Phi}=d\tilde R_{\Phi}/d\tau$, the four-velocity obeys $\tilde V_{\Phi}=\gamma(i\,e_{t}+\vec v)\in\mathbb{B}_{\Phi}$ and

$$
\langle\tilde V_{\Phi}\rangle_{\natural}=\cosh^{2}\theta_{\mathrm{rap}}(-1+\tanh^{2}\theta_{\mathrm{rap}})=-1 :
$$

the normalisation is the algebraic content of the free action — the worldline is the level set $\langle\tilde V_{\Phi}\rangle_{\natural}=-1$, and the variation is a variation of the biquaternion norm along that level set.

### 5. The field: the same norm with the gradient inserted

For the complex field $\tilde\Xi=\xi\,e_{t}\in\mathbb{B}_{C}$ the framework uses the Hermitian pairing, and

$$
S[\tilde\Xi]=\int_{\Omega}\mathcal{L}\,d^{4}r_{\Phi},\qquad
\mathcal{L}=+\,\mathrm{Sc}\bigl[((\tilde\nabla_{\Phi})^{\natural}\tilde\Xi^{*})(\tilde\nabla_{\Phi}\tilde\Xi)\bigr]+(2\pi\nu_{m})^{2}\,\mathrm{Sc}\bigl[\tilde\Xi^{*}\tilde\Xi\bigr],
$$

which expands to $\mathcal{L}=-|\partial\xi/\partial r'_{t}|^{2}+|\vec\nabla\xi|^{2}+(2\pi\nu_{m})^{2}|\xi|^{2}$, the standard relativistic scalar Lagrangian, with the time-like kinetic term carrying the sign the $ir'_{t}$ convention gives it — the $i$ of the temporal coordinate, spent twice, making the temporal term negative in the real coordinates. The overall sign is not free once the energy is asked for: it is the sign for which the canonical energy density is a sum of squares, and the opposite sign leaves the equation unchanged while reversing the signs of the canonical tensor and the Noether current, so the corpus uses one sign and not two. Its Euler–Lagrange equation is the biquaternionic Klein–Gordon equation,

$$
\bigl(\Box_{\Phi}-(2\pi\nu_{m})^{2}\bigr)\tilde\Xi=0,\qquad \Box_{\Phi}=\tilde\nabla_{\Phi}(\tilde\nabla_{\Phi})^{\natural}=\Delta_{\Phi}-\partial^{2}/\partial {r'_{t}}^{2},
$$

with $m_{0}=m$ the mass parameter (inverse length) and $\nu_{m}=m_{0}/(2\pi)$ the mass wave number. The check was performed on the discrete Lagrangian in $1+1$ dimensions against $\mathcal{E}=-\partial^{2}_{r'_{t}}\xi+\partial^{2}_{x}\xi-m_{0}^{2}\xi$ for a smooth test field on $[0,1]^{2}$ with $m_{0}=1$, central differences of spacing $h$ and the outermost three ring points discarded: the relative residuals were $2.2\times10^{-2}$, $5.6\times10^{-3}$, $1.4\times10^{-3}$ and $3.5\times10^{-4}$ on grids of $21$, $41$, $81$ and $161$ points (spacings $1/20$, $1/40$, $1/80$, $1/160$), the successive ratios $3.99$, $3.98$ and $4.00$ — the error falling by four on each doubling of the grid, as a second-order scheme applied to the exact Euler–Lagrange operator must, so the agreement is the disappearance of the difference at the predicted rate and not the few per cent of a coarse grid.

### 6. The five rungs, as a dictionary of kinds

The article is general and the worked case is the scalar, so one table says what each general symbol denotes at the other four rungs: the field, the invariant density, the flow, the conjugate momentum, the Legendre transform, the constraint count, the bracket, the pressure, the chemical potential, the thermal data, the force slot and the pairing, at Schrödinger, Klein–Gordon, Dirac, Proca and $\mathrm{SU}(4)$. The entries state the kind of object and not its formula — a reader substitutes a rung into any general display and the display either parses or fails, and the failure is the information, naming the object that rung does not have: the Proca rung cannot fill the unconstrained-momentum row, and the matrix rung cannot fill the base-valued-flow row, where the flow is internal, a connection and not a velocity, and what the substitution produces is a balance. What the table does not decide: the matrix rung's thermodynamics (four densities and a frame, named, not an equation of state), the unification of Proca and Dirac spin (two different polarizations, the rotor's and the vector's), the groups the algebra contains, and the coefficients, which are the band articles'.

## What the Article Does Not Claim

- It does not claim the Lagrangian at any rung is unique: the normalisation of the field and the overall sign are conventions, and two densities differing by either are the same physics.
- It does not claim the shape is deduced from anything more primitive than the symmetries the corpus asks of the density.
- It does not claim one algebraic term is all a rung could have — it is what each rung in this category has, and the closure count makes the claim checkable in each case rather than assumed.
- It does not supply the integral's measure, dimension or zero, which belong to the companion article.
- It does not fix the coefficients, the matrix rung's thermodynamics, the Proca/Dirac spin unification, or which groups the algebra contains.

## Five-Sentence Summary

1. A model is four declarations — carrier roster, accepted group, field content with reality type, and coefficients — after which three filters leave one real scalar density.
2. That density always has one shape, kinetic pairing of derivatives against itself minus one algebraic term, and only the equation's order and the algebraic term's content vary across the five rungs.
3. The kinetic term carries at most one derivative because Ostrogradsky's theorem gives any second-derivative density a Hamiltonian linear in a momentum and hence no ground state.
4. The particle action is $-m\int\sqrt{-\langle d\tilde R_{\Phi}\rangle_{\natural}}$, reducing to $-m\sqrt{1-\vec v^{2}}$ and checked at three velocities to six decimal places, with the four-velocity normalised to $\langle\tilde V_{\Phi}\rangle_{\natural}=-1$.
5. The scalar field density $\mathrm{Sc}[((\tilde\nabla_{\Phi})^{\natural}\tilde\Xi^{*})(\tilde\nabla_{\Phi}\tilde\Xi)]+(2\pi\nu_{m})^{2}\mathrm{Sc}[\tilde\Xi^{*}\tilde\Xi]$ varies to the Klein–Gordon equation, as a grid check converging at ratio four confirms.

## One-Sentence Version

Four declarations and three filters yield one real scalar density of fixed shape — kinetic pairing minus one algebraic term, with at most one derivative — and that density varies to the particle's worldline, the Klein–Gordon equation, the Maxwell action and the first-order actions alike.

## What This Simplification Omits

- The conventions section (algebra, the four conjugations, the sectors, the coordinate conventions, both pairings' inertia, units and the wave number definitions), the stationary-action principle's derivation including the biquaternionic Euler–Lagrange equation, the boundary term and Green's function discussion, the worldline Euler–Lagrange equation, the coupling to an external potential and the canonical momentum, the general biquaternion field and dispersion relation, the Maxwell action and the first-order actions, the full five-by-five rung dictionary, the symmetry and rotor-invariance sections, the biquaternion-structure section, the companion-article list, the summary of notation, the summary, and the further reading.

Kept: the four declarations with the three coefficient labels, the three filters and the failing-row test; the shape with its two varying items, the sign convention and the covariant-gradient case; the order bound with its Ostrogradsky consequence and the suppression remark; the particle action with the interval, the standard Lagrangian, the three-velocity check, the four-velocity and its $-1$ normalisation; the field action with its expansion, the sign argument, the Klein–Gordon equation and the full convergence table; the rung dictionary's purpose with its two failing rows and three limits; and the disclaimers.
