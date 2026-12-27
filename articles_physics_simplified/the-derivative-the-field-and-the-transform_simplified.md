# __The Derivative, the Field and the Transform (simplified)__

----> <a href="../articles_physics/the-derivative-the-field-and-the-transform.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The derivative of this algebra is an element, not a limit — $\tilde\nabla_\Phi=\sum_{\imath}e_{\imath}\partial/\partial R_{\imath}$, a sum of left multiplications by the four units — its square is the wave operator $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$, the field equation $\tilde\nabla_\Phi\tilde\Xi=0$ is nothing but the differentiability of a function of the algebra's own variable (on the material sector, the free Maxwell pair), and the same operator is elliptic or hyperbolic according to which real form it is restricted to.

## The Load-Bearing Ideas

### 1. The derivative is an element, and its symbol is the norm

The quotient definition fails twice — on non-commutativity and on the zero divisors — and the operator definition survives both because it takes no inverse. What is left is a single element whose four coefficients are the four coordinate derivatives, so the derivative is an element of the same algebra as the field it differentiates, and it acts by multiplication. Its symbol is

$$
S(\xi)=\sum_{\imath}\xi_{\imath}\mathsf M_2(e_{\imath}),\qquad \det S(\xi)=\sum_{\imath}\xi_{\imath}^{2}=N(\xi),
$$

so the characteristic set is the zero-divisor cone, and the operator is elliptic at a real covector exactly when the covector is not null.

### 2. The square is the wave operator, the root is the propagation

$$
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\sum_{\imath}\frac{\partial^{2}}{\partial R_{\imath}^{2}}=e_t\frac{\partial^{2}}{\partial R_t^{2}}+\Delta_\Phi=\Box_\Phi,
$$

the diagonal terms giving $e_t$ because $e_t^{\natural}=e_t$ and $\vec e_{\imath}\vec e_{\imath}^{\natural}=-\vec e_{\imath}^{2}=e_t$, the cross terms cancelling in pairs; on the material part $\partial/\partial R_t=-i\partial/\partial r'_t$, so $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial r_t'^{2}$ — a minus on the time term and a plus on the three space terms.

There is no first-order root inside the algebra from the four units alone: three generators exist ($i\vec e_x,i\vec e_y,i\vec e_z$, squaring to $e_t$ and anticommuting in pairs) and the fourth has no left multiplication to supply it, the obstruction being $\{\mathbf{g}_{\imath},\mathbf{g}_{\jmath}\}=2\delta_{\imath\jmath}I$ needing a carrier of complex dimension four while a minimal left ideal of $\mathbb{B}$ has complex dimension two. The root exists in the operator algebra of the regular module, $\operatorname{End}(\mathbb{B})\cong M_4(\mathbb{C})$: the ideals $S_\pm$ are exchanged by a $u$ with $u^{2}=e_t$, the grading $G=R_{\tilde\Pi_{\mathrm{id},++}}-R_{\tilde\Pi_{\mathrm{id},--}}$ anticommutes with $R_u$, and the two-sided generators $R_u$ and $L_{i\vec e_k}G$ satisfy the Clifford relation, giving a two-sided $\mathsf D$ with $\mathsf D^{2}=\Box_\Phi I$ and $\det\mathsf D=\Box_\Phi^{2}$. A parameter enters by shifting with the pseudoscalar,

$$
\mathsf D_{\imath}=\mathsf D+\varkappa\mathsf{V}_{\mathrm{vol}},\qquad \varkappa^{2}=-\eta,\qquad \det\mathsf D_{\imath}=(\Box_\Phi-\eta)^{2},
$$

and $\mathsf D_{\imath}\Xi_{\mathrm{wfn}}=0$ has the chiral form: two first-order equations in two components, each coupling one chiral value to the other through $\varkappa$.

The reading: the root is the propagation — a second-order wave equation says a disturbance propagates at a speed fixed by the symbol, a first-order root says the same as a transport, with the two values transported independently and the shift coupling them; the two halves are $S_\pm$, so the algebra states in one place why a massless field has two decoupled halves and a massive one two coupled halves. What the reading does not say: it does not identify $\varkappa$ with a mass, and the identification of the root's parameter with a mass is an input of the corpus, recorded as imported.

### 3. The regular field, and Maxwell without transcription

A field is regular when $\tilde\nabla_\Phi\tilde\Xi=0$. In a scalar part $F_0$ and a vector part $\vec F$ this is

$$
\frac{\partial F_0}{\partial R_t}=\operatorname{div}\vec F,\qquad \frac{\partial\vec F}{\partial R_t}=-\operatorname{grad}F_0-\operatorname{rot}\vec F,
$$

four complex equations for the four components; right regularity $\tilde\Xi\tilde\nabla_\Phi=0$ gives the same system with $+\operatorname{rot}\vec F$, and the two coincide exactly when the curl vanishes. The regular fields form a complex vector space, closed under right multiplication by constants and under no multiplication in general.

On the material sector the temporal derivative is $-i\partial/\partial r_t'$ and the spatial derivatives are ordinary, so the scalar part carries the two divergences and the vector part the two curls, and the one element equation is the free Maxwell pair; with a source, $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, whose scalar part is the constraint on the source and whose vector part the dynamical equation. This is the sharpest agreement in the corpus between the two routes: the equations transcribed into the algebra in the electromagnetism block are the differentiability condition of the material sector, written without a transcription. On the informational sector the $i$ moves from the time slot to the three space slots, and the condition is first order in real time and second order in the imaginary spatial coordinates — the algebraic shape of a Schrödinger equation, with no dimensioned constant and no identification of the rate with an energy.

Every regular field is harmonic ($\Box_\Phi\tilde\Xi=0$) because $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ and the factors commute, so regularity is strictly stronger than harmonicity and halves the local degrees of freedom: a harmonic field has two functions' worth of freedom per component, a regular one one. So "on shell" and "regular" are the same predicate, exactly rather than analogically — the gain being that the predicate is differentiability rather than a differential equation imposed from outside, the loss that it is linear, carrying no interaction and no scale. No mass (a mass is a shift, a constant term, not a derivative) and no charge (a coupling needs a second element and a product, and the condition is homogeneous).

### 4. The two-sided condition, and the integral as the only place a source enters

The second definition of the derivative, $dF=L\,dZ\,R$, takes no inverse either, but it is quadratic in the first derivatives and its solution set is not a vector space: it is equivalent componentwise to the rank of the two-by-two array of coordinate derivatives being at most one, and the determinant of that array is $\tfrac14N(\vec\nabla_\Phi\Sigma)$. It says every component's gradient is a zero divisor, that is, lies on the light cone; it is the eikonal, it has the same characteristic set as regularity, and neither condition contains the other — the second is the primary equation of the algebrodynamical programme, whose particle reading is the programme's and is recorded and not endorsed, its derived systems being weaker than the corpus's Maxwell equation.

The homogeneous condition has an infinite-dimensional solution space and no scale; the integral supplies both. The fundamental solution

$$
G_{\mathrm{fn}}(\tilde R)=\tilde R^{\natural}/\|\tilde R\|^{4},
$$

homogeneous of degree $-3$, has $\tilde\nabla_\Phi G_{\mathrm{fn}}=2\pi^{2}\delta_0e_t$ distributionally, and the Cauchy formula turns a field into boundary data plus the integral of its own failure to be regular: a regular field is fixed by its boundary, the interior has no freedom left, and the residue of the kernel is the only place where strength is counted. Its consequences on $\mathbb{B}_H$ are the mean value property, the maximum principle, Liouville's theorem, the identity theorem, the Cauchy estimates and a residue theorem. The Fueter construction makes $\Box_\Phi$ of the axial extension of a holomorphic function of one complex variable both left- and right-regular, injective modulo the affine functions, with the Fueter–Sce generalisation requiring the odd dimension — and it needs an axis: on $\mathbb{B}_H$ the axis is free, on $\mathbb{B}$ the roots of $-1$ are not a sphere and the slice must be chosen.

### 5. The four sign patterns: the type of the equation is the subspace

| subspace | $\dim_{\mathbb{R}}$ | inertia of the norm | type |
|---|---|---|---|
| centre $\mathbb{B}_C$ | $2$ | $(1,1)$ | elliptic |
| vector subspace $\mathbb{B}_V$ | $6$ | $(3,3)$ | not elliptic |
| quaternion subspace $\mathbb{B}_H$ | $4$ | $(4,0)$ | elliptic |
| anti-quaternion $\mathbb{B}_{iH}$ | $4$ | $(0,4)$ | elliptic |
| informational sector $\mathbb{B}_\Psi$ | $4$ | $(1,3)$ | hyperbolic |
| material sector $\mathbb{B}_\Phi$ | $4$ | $(3,1)$ | hyperbolic |

The restriction of $\Box_\Phi$ to a remarkable subspace is $e_t$ times the operator of the norm of that subspace, so the principal symbol of the restriction is the norm itself. The centre's $(1,1)$ and the vector subspace's $(3,3)$ are the inertias of the real part of a norm that is complex on those two complex subspaces; on the four real forms the norm is real and is its own inertia. Ellipticity, the absence of a zero divisor and the absence of an N-null set coincide on all six, for two different reasons: definiteness of the norm on the real forms, the field property on the centre — so ellipticity and invertibility of every nonzero element are one condition, and it fails on the other three, where any contour theory's domain must avoid a cone of real codimension one.

The sign pattern is the sector, and the sector is the world: the two subspaces carrying the corpus's physics are the two indefinite ones, and they are the only two on which a light cone exists, so a world with a causal structure is a world whose analysis is non-elliptic, and the ellipticity of the quaternion subspace — the classical Fueter setting — is exactly the property a relativistic world cannot have. The material $(3,1)$ and the informational $(1,3)$ differ by one sign, and that sign is the placement of the imaginary unit: on the material side on the temporal coefficient, on the informational side on the three spatial ones. The table does not select a dynamics, and the type is not negotiable: a hyperbolic equation on $\mathbb{B}_\Phi$ cannot be made elliptic by a change of variables staying inside the subspace, because the inertia is a property of the norm.

### 6. The group, the functions, and the six readings

$\mathbb{B}^{\times}$ is a real Lie group of dimension eight, $\mathbb{B}^{\times}_1$ of dimension six and $S^{3}$ of dimension three; the exponential is a local diffeomorphism at the identity and is not surjective onto $\mathbb{B}^{\times}_1$; the Killing form has inertia $(3,3)$ and radical the centre. Every direct elementary function of $\tilde Q$ lies in $\mathbb{C}[\tilde Q]$, with two regimes set by the complex norm of the vector part: the oscillatory regime with two eigenvalues, and the nilpotent regime where every series truncates; the identities of one variable survive, the addition formulas of two variables fail — that failure is non-commutativity, not an oversight.

The six readings, each a statement about the same operator read at a different order, sector or construction: the derivative is the field equation; the first-order root is the propagation; the regular function is the on-shell field; the characteristic cone is the light cone; the Fueter extension is the axial completion; the integral is the action and the kernel the propagator and the pole the shell; Liouville forces a singularity; the exponential is the flow; the two real directions are rotation and boost. The light cone is the zero-divisor cone, which is a set; the mass is a shift whose square is the negative of the parameter, which is an equation; the on-shell condition is a linear equation whose solutions are a module, which is a computation. What the entry does not do is select a dynamics.

## What the Article Does Not Claim

- No dynamics: no element is selected, no equation of motion imposed, no action principle stated; the six readings fix no Lagrangian, and the corpus records that it has none.
- The word action names an integral, not a variational principle: the representation formula is called the action because both integrate the field against a kernel and carry the strength; the volume term is not claimed to be a Lagrangian density.
- No constant is derived: no dimensioned constant enters, and the identifications of the root's shift with a mass, of the flow's rate with an energy and of the kernel's pole with a shell are inputs — the algebra supplies the shape of each identification and none of the numbers.
- The integral theory is stated on one subspace: the Cauchy formula, its consequences and the residue theorem are theorems on $\mathbb{B}_H$, where the norm is definite; on the indefinite sectors the kernel is not the Euclidean one, the domains must avoid the cone, and the integral theory is open.
- Fueter theory needs an axis: every statement is a statement about one slice at a time, and no axis-free version is claimed.
- The two-sided condition's particle reading is the programme's, recorded and not endorsed.
- The group is the algebra's group, not a symmetry group, and the localisation ceiling is untouched: $\mathfrak{su}(3)$ is reached by enlarging the carrier to $M_3(\mathbb{B})$, not by finding an octet inside $\mathbb{B}$.
- The transform here is not the Fourier transform: the exponential of a generator is the transform of this entry, and no inversion, Plancherel or convolution theorem is stated.
- The corpus's object has four real forms of four different inertias cut out of one complex algebra by one conjugation — the classical theory is the $\mathbb{B}_H$ row of the table.

## Five-Sentence Summary

1. The derivative is one element of the algebra, a sum of left multiplications, whose symbol has determinant equal to the norm, so its characteristic set is the zero-divisor cone and ellipticity is precisely non-nullness.
2. Its square is the d'Alembertian, which has no first-order root inside the algebra but does have one in the operator algebra of the regular module, with determinant $\Box_\Phi^{2}$ and a shifted version whose determinant is $(\Box_\Phi-\eta)^{2}$.
3. The regular condition is differentiability itself, four equations that on the material sector are the free Maxwell pair and on the informational sector have the shape of a Schrödinger equation, strictly stronger than harmonicity and carrying neither mass nor charge.
4. The two-sided condition is quadratic with a non-linear solution set and the same characteristic set, while the integral with kernel $\tilde R^{\natural}/\|\tilde R\|^{4}$ is the only place a source and a scale can enter, and the sign pattern table makes the equation's type a property of the subspace.
5. Ellipticity coincides with the absence of zero divisors on all six subspaces, so the two indefinite sectors are the only ones admitting a light cone, and the exponential, the two function regimes and the failure of addition formulas complete the algebraic inventory without selecting a dynamics.

## One-Sentence Version

The derivative is an element whose square is the wave operator and whose characteristic set is the light cone, so differentiability is the field equation, the integral is the only source, and the equation's type is the sector it is restricted to.

## What This Simplification Omits

- The ten-article source table, the detailed Fueter and function-theory sections, the twelve interpretation notes individually, the Summary of Notation and Further Reading.

Kept: both definitions' failure and survival; the symbol with its determinant; the square with all diagonal and cross-term reasons and the material-part form; the no-root argument with the dimension obstruction and the operator-algebra construction with grading, generators and determinant; the shift with $\varkappa^{2}=-\eta$ and the chiral form; the regular condition, both component equations, right regularity, the Maxwell identification, the sourced form, the informational shape; harmonicity and the halving of degrees of freedom; the on-shell identity and the absence of mass and charge; the two-sided condition with rank one, the $\tfrac14N$ determinant, the eikonal and the programme status; the kernel with degree $-3$ and $2\pi^{2}$, the Cauchy formula, boundary determination, the six consequences, Fueter with injectivity, odd dimension and the axis; the six-subspace table with all inertias; the ellipticity coincidence; the sign-placement reading and the non-negotiability; the group dimensions, the exponential's non-surjectivity, the Killing form; the two function regimes and the addition-formula failure; all listed limits.
