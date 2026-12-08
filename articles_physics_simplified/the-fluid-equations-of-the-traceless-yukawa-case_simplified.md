# __The Fluid Equations of the Traceless-Yukawa Case (simplified)__

----> <a href="../articles_physics/the-fluid-equations-of-the-traceless-yukawa-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The fluid equations are the parent's. The scalar's four densities and fifteen vorticities come from the eigenvalue chart, which contains no Yukawa coefficient, and continuity is an identity because the phase is quotiented. The fermionic moments contain $y$, and their one change is that the mass correction carries $\Xi_{0}$. The only bilinear that ever saw the trace is $\bar\xi\xi$, and the case removes that coupling.

## The Load-Bearing Ideas

### 1. The scalar's fluid has no $y$ in it

$$
\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger},
\qquad
P=\operatorname{diag}(\rho_{1},\dots,\rho_{4}),
$$

with twelve frame parameters and the fifteen vorticities

$$
\Omega_{\imath,kl}=\frac{\bigl[U_{\mathrm{frm}}^{\dagger}D_{\imath}\Xi\,U_{\mathrm{frm}}\bigr]_{kl}}{\rho_{l}-\rho_{k}},
\qquad k\neq l.
$$

The chart is a decomposition of $\Xi$; $y$ is not in $\Xi$. So the four density equations and the fifteen vorticity equations are untouched.

Continuity is an identity, not an equation: the phase is quotiented by $\mathrm{U}(1)^{4}$, so there is no phase coordinate to vary.

### 2. The fermionic moments

| moment | contains $y$ | change |
|---|---|---|
| $\xi^{\dagger}\xi$ (density) | no | none |
| $\bar\xi\mathbf{g}_{\imath}\xi$ (current) | yes, mass correction | $\Xi_{0}$ for $\Xi$ |
| spin bilinear | yes | same substitution |
| $\bar\xi\xi$ (scalar density) | yes | trace coupling removed |

The scalar density is the only bilinear that ever coupled to the trace direction; the case removes that one coupling.

### 3. What "fermion-blind" means

It does not mean the trace direction has no fluid. It means no fermionic moment — density, current, spin — contains a term in which the trace direction appears. The trace's own fluid is the scalar's, and it is present.

### 4. What is untouched

The scalar's four density equations, the fifteen vorticity equations, the fermion density, and the multi-fluid rule. What is touched: the current's mass correction, the stress's fermion contribution, and the fermionic source of the trace direction, which is absent.

### Where the trace enters the chart

Only through the density differences $\rho_{l}-\rho_{k}$: a shift of $t$ moves all four equally and changes none of them, while a change of $v$ does. So the vorticities are blind to the trace exactly as the mass matrix is — the same projector, seen in a different chart.

## At a Glance

| object | the parent | the case |
|---|---|---|
| scalar densities | $4$ | $4$ |
| vorticities | $15$ | $15$ |
| continuity | identity | identity |
| fermion density | no mass term | no mass term |
| fermion mass correction | $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ | $y\Xi_{0}$ |
