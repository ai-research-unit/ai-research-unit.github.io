# __The Field Equation of the Massless-Scalar Case: Sixteen Zero Modes and a Quartic Only (simplified)__

----> <a href="../articles_physics/the-field-equation-of-the-massless-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** With both quadratics deleted the scalar equation has no linear term at all, so it linearises at
$\Xi=0$ to a free massless equation on all sixteen components — no $15+1$ split, no gap — and, because the
potential is homogeneous, it has no constant solution with $\phi\neq0$ inside the boundedness cone. The
connection and fermion equations are the parent's.

## The Load-Bearing Ideas

### 1. The scalar equation, and what is missing

$$
D^{2}\Xi+2\lambda_{1}\Xi^{3}+2\lambda_{2}\operatorname{tr}(\Xi^{2})\Xi
+\lambda_{3}\bigl[\operatorname{tr}\Xi\,\operatorname{tr}(\Xi^{2})\mathbb 1+(\operatorname{tr}\Xi)^{2}\Xi\bigr]
+2\lambda_{4}(\operatorname{tr}\Xi)^{3}\mathbb 1=0 .
$$

The parent's two linear terms $+\mu_{\Xi}\Xi$ and $+\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$ are gone. Every
non-derivative term is cubic: $\Xi^{3}$, $\operatorname{tr}(\Xi^{2})\Xi$,
$\operatorname{tr}\Xi\operatorname{tr}(\Xi^{2})\mathbb 1$, $(\operatorname{tr}\Xi)^{2}\Xi$,
$(\operatorname{tr}\Xi)^{3}\mathbb 1$.

### 2. At the symmetric point

All cubic terms vanish at first order, so

$$
D^{2}\delta\Xi=0\quad\text{on all sixteen components},
$$

one equation rather than two, with no trace mass and no trace–traceless mixing. In the sibling case the
surviving $\mu_{s}$ left the trace at $4\mu_{s}$; here nothing does.

### 3. The other two equations do not move

The connection equation $D_{\imath}F_{\imath\jmath}=g_{4}J_{\jmath}$ is the parent's character for character, the scalar
current vanishes at $\Xi=0$ and no Proca mass appears. The fermion equation is the parent's and its mass matrix
$\mathbb M=yvD+4y't\,\mathbb 1$ vanishes at $\Xi=0$ because both structures are proportional to the scalar.

### 4. Component by component

Contracting with $t_{a}$ (and using $\operatorname{tr}t_{a}=0$) gives

$$
\partial^{2}\chi_{a}+4\lambda_{1}\operatorname{tr}\bigl(\Xi^{3}t_{a}\bigr)
+\Bigl(4\lambda_{2}\operatorname{tr}\Xi^{2}+2\lambda_{3}(\operatorname{tr}\Xi)^{2}\Bigr)\operatorname{tr}\bigl(\Xi t_{a}\bigr)=0,
$$

homogeneous; the trace projection gives

$$
\partial^{2}s+2\lambda_{1}\operatorname{tr}\Xi^{3}
+\bigl(2\lambda_{2}+4\lambda_{3}\bigr)s\operatorname{tr}\Xi^{2}
+\bigl(\lambda_{3}+8\lambda_{4}\bigr)s^{3}=0,
$$

whose only inhomogeneous term is the source $2\lambda_{1}\operatorname{tr}\Xi^{3}$. The trace is driven by a
non-zero traceless background and is not restored by any mass.

### 5. The constant-configuration problem

Homogeneity gives $\Xi\cdot\partial V/\partial\Xi=4V$, so a constant solution with $\partial V/\partial\Xi=0$ has
$V=0$, which inside the cone happens only at $\Xi=0$. The tree therefore has no condensate. At fixed amplitude
the stationarity condition is a single cubic matrix relation,

$$
4\lambda_{1}\Xi^{3}+\bigl(4\lambda_{2}\operatorname{tr}\Xi^{2}+2\lambda_{3}(\operatorname{tr}\Xi)^{2}-\nu\bigr)\Xi
+\bigl(2\lambda_{3}\operatorname{tr}\Xi\,\operatorname{tr}\Xi^{2}+4\lambda_{4}(\operatorname{tr}\Xi)^{3}\bigr)\mathbb 1=0,
$$

so every eigenvalue obeys the same cubic and each stationary direction has at most three distinct eigenvalues.

### 6. The dilatation as a family of solutions

If $\Xi(x)$ solves the equation so does $e^{\omega}\Xi(e^{\omega}x)$, term by term. The solution set is
therefore a one-parameter family with no preferred amplitude: no classical solution carries a scale, so the
condensate's scale must come from the loop.

## What This Simplification Omits

- The fluctuation operator and its symbol table, the checks list, the notation table, the chart remark on the
  canonical normalisation of $s$, and further reading.

Kept: the equation with its two missing terms and the cubicity of everything that remains; the linearisation;
the two unchanged equations; both component projections with the cubic source; the homogeneity argument and the
cubic matrix relation; and the dilatation as a family of solutions.
