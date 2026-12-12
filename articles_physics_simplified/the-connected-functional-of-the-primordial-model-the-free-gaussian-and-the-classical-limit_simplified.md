# __The Connected Functional of the Primordial Model: The Free Gaussian and the Classical Limit (simplified)__

----> <a href="../articles_physics/the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The connected functional of the primordial phase is a sum of three Gaussians with no mixing between them, and at tree level it is the sourced classical action at the solution of the model's own field equations — so the classical limit of $W$ is not a separate computation but the Legendre transform of $S$, and the tree part of $\Gamma$ is $S$ itself.

## The Load-Bearing Ideas

### 1. The kernel is block diagonal, and that is a census statement

No admissible two-point row of this phase pairs a connection with a scalar or a fermion with a connection: the first would need a derivative and is a three-point structure, the second is forbidden by the content's quantum numbers. So the quadratic part separates,

$$
\mathcal{L}^{(2)}=\tfrac12 A_{a}\bigl(\Box\,\delta_{ab}\bigr)A_{b}+\bar\xi_{\alpha}\bigl(i\mathbf{g}_\mu\partial_\mu\bigr)_{\alpha\beta}\xi_{\beta}-\mu_{\Xi}\operatorname{tr}\Xi^{2}-\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2},
$$

and $W$ is three Gaussians with three kernels $K_{A}$, $K_{\xi}$, $K_{\Xi}$.

The proof of no mixing is the census read at two points. A term pairing $A$ with $\Xi$ would have to be a Lorentz scalar and an $\mathrm{SU}(4)$ invariant built from one connection and two scalars — that is $A_{\imath}\operatorname{tr}(\Xi D_{\imath}\Xi)$, which carries a derivative and is therefore a three-point structure. At two points a derivative is a momentum factor, and a momentum factor is not a mass mixing. The same argument forbids $\bar\xi\xi A$ and pushes $\bar\xi\xi\Xi$ to the Yukawa vertex, where it belongs.

### 2. The inverses are the propagators, and the masses are two

Fifteen massless connections, eight massless Weyl fields, sixteen scalars: fifteen at $m^{2}=\mu_{\Xi}$ and the trace direction at $m^{2}=\mu_{\Xi}+4\mu_{s}$. The $4$ is $\operatorname{tr}\mathbb 1$: along $\Xi=\mathbb 1$, $\operatorname{tr}\Xi^{2}=4$ and $(\operatorname{tr}\Xi)^{2}=16$, so the two invariants separate on the identity and there is no third mass. The propagators are the apparatus article's and are cited, not recounted.

What this article adds to the list is a statement about it: those sixteen masses are the eigenvalues of one block, and the block has two values and not sixteen. The count is fifteen at $\mu_{\Xi}$ and one at $\mu_{\Xi}+4\mu_{s}$, which is the whole of the scalar spectrum at this rung and the reason no third mass appears in anything quoted from it.

### 3. The pair, checked in closed form

$$
W[J]=\tfrac12\langle J,K^{-1}J\rangle\ \Longrightarrow\ \Gamma[\phi_{\mathrm{cl}}]=\tfrac12\langle\phi_{\mathrm{cl}},K\phi_{\mathrm{cl}}\rangle,
$$

with $\Gamma^{(2)}=K$ and $W^{(2)}=K^{-1}$: an involution, exact at the Gaussian order, which is what $\Gamma_{\mathrm{tree}}=S$ means when the action is its own quadratic part. The kernel is the mass matrix, the inverse is taken block by block because no two-point row pairs two carriers, and the sign of the form is the stability.

The transform is written as a difference of two bilinears, $\Gamma=\langle J,\phi_{\mathrm{cl}}\rangle-\tfrac12\langle J,K^{-1}J\rangle$; that it equals $\tfrac12\langle\phi_{\mathrm{cl}},K\phi_{\mathrm{cl}}\rangle$ is the Gaussian's identity and not a second definition. Three readings follow and each is used later: the kernel's poles are the particles, so the propagator table is a statement about $W^{(2)}$; the inverse is a direct sum because the census pairs no two carriers at two points, and a mixing would have made the transform a matrix inversion; and $W$ concave with $\Gamma$ convex is one inequality read twice.

What the pair does not do is renormalise. $K^{-1}$ is the bare propagator, its loop integrals diverge in four dimensions, and the divergence is why the second derivative at coincidence is a distribution and not a function. The subtraction is the next article's.

### 4. Tree level: the saddle is the field equation

$$
Z[\tilde J]\to\exp\Bigl(i\,2\pi\bigl(S[\Xi_{\mathrm{cl}}]+\langle J,\Xi_{\mathrm{cl}}\rangle\bigr)\Bigr),
\qquad
W_{\mathrm{tree}}=S[\Xi_{\mathrm{cl}}]+\langle J,\Xi_{\mathrm{cl}}\rangle,
\qquad
\Gamma_{\mathrm{tree}}=S .
$$

The stationary condition $\delta S+\langle J,\delta\Xi\rangle=0$ is the sourced system of this phase — one sourced Yang–Mills equation, one covariant matrix wave equation, sixteen first-order Weyl systems — and the current in the connection's equation is the same object as $\delta W/\delta J_{A}$.

Three consequences: the classical limit does not linearise the model, because the Yang–Mills equation stays sourced and nonlinear; the four exact families (trace direction, constant background, force-free limit, eikonal corner) make $W_{\mathrm{tree}}$ exact at those configurations; and the source is what makes the saddle unique modulo the gauge, which is why the fixing belongs in $Z$.

The classical limit is a saddle and not a series, and the difference matters: the $J^{2}$ term is the Gaussian, and everything above it is the interaction resummed into the solution. That is why $W_{\mathrm{tree}}$ is not a Gaussian in the sources even though its quadratic part is — the Yang–Mills equation stays sourced, nonlinear and coupled at every order.

### 5. Stability is convexity, and convexity is the two masses

The scalar Hessian at $\Xi=0$ has eigenvalues $\mu_{\Xi}$ on the fifteen and $\mu_{\Xi}+4\mu_{s}$ on the trace, so

$$
\Gamma\text{ convex}\iff\mu_{\Xi}>0\ \text{and}\ \mu_{\Xi}+4\mu_{s}>0,
$$

with the corpus's $\mu_{s}>0$ sufficient. Convexity is taken in the positive-definite real form and not in the indefinite one; the sector signs of the latter do not enter. What it buys is a unique saddle for each source, hence a Legendre transform that is a function; what it does not buy is stability of the broken phase, or validity where the one-loop logarithm overtakes the quartic.

The last clause is quantitative: at $\lambda_{1}=1$ the logarithm overtakes the quartic around $\rho\gtrsim9\mu$, and a potential read beyond that is a potential read outside its expansion. Convexity at the symmetric point says nothing about the broken phase, where the minimum has moved and the Hessian is a different matrix.

## What to Remember

Three blocks, three kernels, two scalar masses split by $\operatorname{tr}\mathbb 1=4$; $W$ at tree level is the sourced action at the sourced solution; $\Gamma$'s tree part is $S$; and stability is the positivity of the two masses, which is the symmetric minimum read as a property of the connected functional.
