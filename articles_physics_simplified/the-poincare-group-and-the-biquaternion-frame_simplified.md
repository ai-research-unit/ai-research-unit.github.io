# __The Poincaré Group and the Biquaternion Frame (simplified)__

----> <a href="../articles_physics/the-poincare-group-and-the-biquaternion-frame.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra $\mathbb{B}$ contains the homogeneous part of the Poincaré group exactly — its unit-norm elements are $SL(2,\mathbb{C})$, the double cover of $SO_{+}(1,3)$ — but contains the translation not as a rotation, since a rotor conjugation is linear and fixes the origin while a shift is affine, so the translation must be carried as an extra additive datum beside the rotor.

## The Load-Bearing Ideas

### 1. What is at stake

The biquaternion description of a Lorentz transformation describes the *homogeneous* part of relativistic kinematics: it reorients a frame and changes its state of motion, but holds the origin fixed. A change of inertial frame also shifts the origin, and the group containing both operations is the *Poincaré group*, the ten-parameter group of transformations $x_{\imath}\mapsto\sum_{\jmath}\Lambda_{\imath\jmath}x_{\jmath}+a_{\imath}$ of Minkowski space. The question is how much of that group the algebra contains. The homogeneous factor is contained exactly: the unit-norm biquaternions are $SL(2,\mathbb{C})$, and rotor conjugation by the Lorentz rotor $\tilde U_{\mathrm{lor}}$ (a unit-norm element),

$$
\tilde{Q}\longmapsto\tilde U_{\mathrm{lor}}\,\tilde{Q}\,\tilde U_{\mathrm{lor}}{}^{*},\qquad \tilde{Q}\in\mathbb{B}_{\Phi},\quad \tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t,
$$

is that group's action on the material sector $\mathbb{B}_{\Phi}$ (the anti-Hermitian subspace, where the four-vectors live); the map $\mathrm{Ad}(\tilde U_{\mathrm{lor}}):\tilde Q\mapsto\tilde U_{\mathrm{lor}}\tilde Q\tilde U_{\mathrm{lor}}{}^{*}$ is a surjective two-to-one homomorphism onto $SO_{+}(1,3)$ with kernel $\{\pm e_t\}$. The homomorphism property $\mathrm{Ad}(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1})=\mathrm{Ad}(\tilde U_{\mathrm{lor},2})\circ\mathrm{Ad}(\tilde U_{\mathrm{lor},1})$ is what makes the product of rotors compose Lorentz transformations.

Three rotor families are distinguished by subspace: a pure boost along the unit direction $\vec u_{\mathrm b}$ with rapidity $\theta_{\mathrm{rap}}$ is $\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$, Hermitian and of unit norm; a pure spatial rotation about $\vec u_{\mathrm r}$ by angle $\theta_{\mathrm{rot}}$ is the unit real quaternion $\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$; and a general rotor has the Cartan decomposition $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, boosts being closed under inverse but not under multiplication (the product of two non-collinear boosts is a boost times a Thomas–Wigner rotation).

### 2. The group is a group of pairs

A Poincaré transformation acts on the material sector by the affine map

$$
\tilde{Q}\longmapsto\tilde U_{\mathrm{lor}}\,\tilde{Q}\,\tilde U_{\mathrm{lor}}{}^{*}+\tilde{R}_{\Phi,0},\qquad \tilde U_{\mathrm{lor}}\in SL(2,\mathbb{C}),\quad \tilde{R}_{\Phi,0}\in\mathbb{B}_{\Phi},
$$

written as the pair $(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})$; the displacement $\tilde{R}_{\Phi,0}$ is a four-vector and lives in the same subspace as the four-position, which is the only subspace available to it and is the additive data the rotor cannot supply. Composing two such maps, the first applied first, gives

$$
(\tilde U_{\mathrm{lor},2},\tilde{R}_{\Phi,0,2})\circ(\tilde U_{\mathrm{lor},1},\tilde{R}_{\Phi,0,1})=\bigl(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1},\ \tilde U_{\mathrm{lor},2}\tilde{R}_{\Phi,0,1}\tilde U_{\mathrm{lor},2}{}^{*}+\tilde{R}_{\Phi,0,2}\bigr),
$$

because $\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1}$ is unit-norm and $\tilde U_{\mathrm{lor},2}\tilde{R}_{\Phi,0,1}\tilde U_{\mathrm{lor},2}{}^{*}$ lies in $\mathbb{B}_{\Phi}$. The rotors multiply, but the translations are *not* simply added: the first displacement is carried through the second rotor before the second displacement is added, so the translation slot of the product is $\mathrm{Ad}(\tilde U_{\mathrm{lor},2})\tilde{R}_{\Phi,0,1}+\tilde{R}_{\Phi,0,2}$. The identity is $(e_t,0)$; the inverse is

$$
(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})^{-1}=\bigl(\tilde U_{\mathrm{lor}}{}^{\natural},\ -\tilde U_{\mathrm{lor}}{}^{\natural}\,\tilde{R}_{\Phi,0}\,\overline{\tilde U_{\mathrm{lor}}}\bigr),
$$

the inverse rotor being the quaternion conjugate and the displacement carried back through it; associativity is inherited from composition of maps on $\mathbb{B}_{\Phi}$ and was also checked on concrete elements.

This is a group of *pairs*, not of biquaternions: the first slot uses the algebra's multiplication and the second the vector-space addition — the algebra appears twice in different roles, and the group structure joins them.

### 3. Three reasons the translation is not a rotation

A rotor conjugation cannot shift. Conjugation fixes the origin, $\tilde U_{\mathrm{lor}}\,0\,\tilde U_{\mathrm{lor}}{}^{*}=0$ for every rotor, while a shift by $\tilde{R}_{\Phi,0}\neq0$ sends $0$ to $\tilde{R}_{\Phi,0}$; since both maps are linear-plus-constant and disagree at one point, no rotor conjugation equals a nonzero translation.

Conjugation preserves the biquaternion norm pointwise; a shift does not. For any rotor $\langle\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}\rangle_{\natural}=\langle\tilde{Q}\rangle_{\natural}$, whereas

$$
\langle\tilde{Q}+\tilde{R}_{\Phi,0}\rangle_{\natural}=\langle\tilde{Q}\rangle_{\natural}+\mathrm{Sc}\bigl(\tilde{Q}\tilde{R}_{\Phi,0}^{\natural}+\tilde{R}_{\Phi,0}\tilde{Q}^{\natural}\bigr)+\langle\tilde{R}_{\Phi,0}\rangle_{\natural},
$$

and the correction terms vanish for all $\tilde{Q}$ only when $\tilde{R}_{\Phi,0}=0$. The biquaternion norm of a four-vector is origin-dependent; only the norm of a *difference* is intrinsic — which is why the affine map, and not a linear one, is the physically correct transformation: the interval $(\tilde{Q}_1-\tilde{Q}_2)(\tilde{Q}_1-\tilde{Q}_2)^{\natural}$ is unchanged by the shift, since the displacements cancel, and a Poincaré transformation preserves it.

No homomorphism into $SU(2)$ can be faithful. Suppose every Poincaré element were assigned a unit-norm biquaternion whose conjugation gives the Lorentz part; the homogeneous part would then be a Lie-group homomorphism from the restricted Poincaré group into $SL(2,\mathbb{C})$. The restricted Poincaré group is connected of real dimension $10$; $SL(2,\mathbb{C})$, as a real Lie group, has dimension $6$ (equivalently $8$ for $\mathbb{B}^{\times}\cong GL(2,\mathbb{C})$). A homomorphism from a connected group of dimension $10$ to one of dimension $6$ has a kernel of dimension at least $4$, so it cannot be injective: a subgroup of dimension at least four acts trivially, and the ten parameters cannot all be distinguished — the group of unit-norm biquaternions is simply too small.

The infinitesimal statement is different from the finite one: the translation generators $P_{\imath}$ do belong to the Lie algebra, the semidirect sum $\mathrm{P}=\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}}\ltimes\mathbb{R}^{4}$ with $[P_{\imath},P_{\jmath}]=0$, where the Lorentz generators act on $P_{\imath}$ through the vector representation and the boosts do not close among themselves. On fields the finite translation is the Taylor operator $\exp(\sum_{\imath}a_{\imath}\partial/\partial R_{\imath})$, and on a plane wave it is multiplication by the central phase $\exp(i\theta_{\mathrm{pwp}})$ with the translation angle $\theta_{\mathrm{pwp}}=\mathrm{Sc}(\tilde K_\Phi\tilde R_{\Phi,0})$, $\tilde K_\Phi$ the four-wavevector. That is a unit-modulus *scalar* in the algebra, not a biquaternion factor multiplying the field; and the pairing is $\mathrm{Sc}(\tilde P_\Phi\tilde R_{\Phi,0})=\langle\tilde P_\Phi,\tilde R_{\Phi,0}\rangle$, not $\mathrm{Sc}(\tilde P_\Phi\tilde R_{\Phi,0}^{\natural})=\langle\tilde P_\Phi,\tilde R_{\Phi,0}\rangle_{\natural}$, because the latter equals $-(p_0a_0)+\vec p\cdot\vec a$, real, so its exponential is a positive real number rather than a unit-modulus phase, while a translation multiplier must have unit modulus. So the translation is present in the infinitesimal algebra and acts finitely on field space, but is not an element of the finite-dimensional $SU(2)$.

### 4. The semidirect product

The pure translations

$$
N=\{(e_t,\tilde{R}_{\Phi,0}):\tilde{R}_{\Phi,0}\in\mathbb{B}_{\Phi}\}\cong(\mathbb{B}_{\Phi},+)\cong\mathbb{R}^{4}
$$

form an abelian *normal* subgroup: conjugating by $g=(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,1})$ gives

$$
(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,1})\,(e_t,\tilde{R}_{\Phi,0})\,(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,1})^{-1}=\bigl(e_t,\ \tilde U_{\mathrm{lor}}\tilde{R}_{\Phi,0}\tilde U_{\mathrm{lor}}{}^{*}\bigr),
$$

the residual translations cancelling and what survives being exactly the rotor conjugation of $\tilde{R}_{\Phi,0}$. So the homogeneous factor acts on the translation subgroup by the *vector representation* $\mathrm{Ad}$ on $\mathbb{B}_{\Phi}$ — the same action that defines four-vectors — and

$$
P_{+,\uparrow}\cong SL(2,\mathbb{C})\ltimes_{\mathrm{Ad}}\mathbb{R}^{4},
$$

the double cover of $SO_{+}(1,3)\ltimes\mathbb{R}^{4}$. The whole structure is determined by data already in $\mathbb{B}$: the group $SL(2,\mathbb{C})$ of unit-norm biquaternions and the conjugation action $\mathrm{Ad}$ on $\mathbb{B}_{\Phi}$; the algebra need not be told what a translation is, only that there is one, as an additive copy of $\mathbb{B}_{\Phi}$.

The product is *not* direct: $(\tilde U_{\mathrm{lor}},0)\circ(e_t,\tilde{R}_{\Phi,0})=(\tilde U_{\mathrm{lor}},\tilde U_{\mathrm{lor}}\tilde{R}_{\Phi,0}\tilde U_{\mathrm{lor}}{}^{*})$ while $(e_t,\tilde{R}_{\Phi,0})\circ(\tilde U_{\mathrm{lor}},0)=(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})$, which agree only when $\tilde{R}_{\Phi,0}$ is fixed by $\mathrm{Ad}(\tilde U_{\mathrm{lor}})$; equivalently the commutator of a pure Lorentz transformation with a pure translation is the pure translation by $\mathrm{Ad}(\tilde U_{\mathrm{lor}})\tilde R_{\Phi,0}-\tilde R_{\Phi,0}$. For the boost along $\vec e_x$ with rapidity $\theta_{\mathrm{rap}}=0.9$ and displacement $\tilde R_{\Phi,0}=0.4\,ie_t+0.25\vec e_x-0.35\vec e_y+0.15\vec e_z$ this is $-0.0834\,ie_t-0.3023\,\vec e_x$: translations are not merely added because a change of frame drags the origin with it.

### 5. The law checked on a case chosen for the check

Take $g_1=(\tilde u_{\mathrm r},\tilde{R}_{\Phi,0,1})$ with $\tilde u_{\mathrm r}=\cos(0.4)+\sin(0.4)\vec e_z$ — a rotation about $\vec e_z$ by $\theta_{\mathrm{rot}}=0.8$ — and $g_2=(\tilde U_{\Psi,\mathrm b},\tilde{R}_{\Phi,0,2})$ with $\tilde U_{\Psi,\mathrm b}=\cosh(0.45)+i\sinh(0.45)\vec e_x$ — a boost along $\vec e_x$ by rapidity $\theta_{\mathrm{rap}}=0.9$ — and displacements $\tilde{R}_{\Phi,0,1}=0.5\,ie_t+0.7\vec e_x$, $\tilde{R}_{\Phi,0,2}=-0.3\,ie_t+0.6\vec e_y$. The law predicts $g_2\circ g_1=(\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r},\ \tilde U_{\Psi,\mathrm b}\tilde{R}_{\Phi,0,1}\tilde U_{\Psi,\mathrm b}^{*}+\tilde{R}_{\Phi,0,2})$ with

$$
\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}=1.0159+0.4286\,i\vec e_x-0.1812\,i\vec e_y+0.4295\,\vec e_z,
$$

$$
\tilde U_{\Psi,\mathrm b}\tilde{R}_{\Phi,0,1}\tilde U_{\Psi,\mathrm b}^{*}+\tilde{R}_{\Phi,0,2}=-0.3020\,ie_t+0.4899\,\vec e_x+0.6000\,\vec e_y,
$$

and applying the two maps in turn to $\tilde{Q}=0.2\,ie_t+0.3\vec e_x+0.4\vec e_y+0.5\vec e_z$ and the composed map to the same point gives identical results.

Two features make the structure visible. First, the boost acting on the displacement changed both its time and its spatial component: the pair $(0.5i,0.7,0,0)$ became $(-0.0020i,0.4899,0,0)$ — a shift of origin is itself a four-vector, and its components mix under a boost, which is the relativity of simultaneity appearing as a statement about composing frame transformations; the second displacement is then simply added, as the law requires. Second, the composite rotor is not symmetric in the two factors: reversing the order gives $\tilde u_{\mathrm r}\tilde U_{\Psi,\mathrm b}=1.0159+0.4286\,i\vec e_x+0.1812\,i\vec e_y+0.4295\vec e_z$ — the same angle, the opposite sign on the $i\vec e_y$ term — which is the Thomas–Wigner rotation, entering through the sign of one component, and the group law reproduces it without being told to.

### 6. The frame reading, and what it does and does not capture

A biquaternion *frame* is an orientation and a state of motion together with an origin: a rotor $\tilde U_{\mathrm{lor}}$ carrying the reference frame to the frame in question and a displacement $\tilde{R}_{\Phi,0}$ carrying the reference origin to its origin; a Poincaré transformation is a change of frame, and the pair is exactly that change. The two slots have distinct jobs — the rotor is a multiplicative object, an element of the unit-norm group, while the displacement is an additive object, an element of the vector space $\mathbb{B}_{\Phi}$ — and the group law says that frame changes compose as expected: orientations compose multiplicatively, origins transform as four-vectors and then add. The rotor is not independent of the state of motion: for a frame with four-velocity $\tilde{V}_{\Phi}=\gamma(i\,e_t+\vec v)$ the boost rotor carrying the rest frame to it is $\tilde U_{\Psi,\mathrm b}=\sqrt{-\tfrac{i}{c}\tilde{V}_{\Phi}^{\natural}}$, the square root multivalued by sign with the branch selected by $\mathrm{Sc}(\tilde U_{\Psi,\mathrm b})>0$. The limitation is felt here: the rotor is a biquaternion, the origin is not.

| status | content |
|---|---|
| captured exactly | $SL(2,\mathbb{C})$ as the unit-norm elements, the vector representation $\mathrm{Ad}$ on $\mathbb{B}_{\Phi}$, the two-to-one cover of $SO_{+}(1,3)$ with kernel $\{\pm e_t\}$, the interval and the light cone as the zero-divisor set |
| not captured as rotors | the translation (additive, not a conjugation, no faithful homomorphism by the dimension count), and the discrete inversions — spatial inversion is quaternion conjugation $\tilde Q\mapsto\tilde Q^{\natural}$, an algebra *anti*-automorphism, which is why it lies outside $SL(2,\mathbb{C})$ |
| beyond the frame | the physically realised $*$-unitary representations — Wigner's classification by mass and spin — are infinite-dimensional; the algebra carries only the finite-dimensional ones, and its informational sector is the algebra of a single qubit, not of a field |

So the frame captures the connected homogeneous group and its action; the cover is a cover of the connected part, and an extension by spatial inversion requires that anti-automorphism as well.

### 7. Covariance of the biwave equation

The gradient is a material four-vector of operators, $\tilde\nabla_\Phi=\sum_{\imath}e_{\imath}\partial/\partial R_{\imath}$; under the rotor action the derivative is untouched and the basis is transported, so the conjugated operator is the gradient in the rotated basis,

$$
\tilde\nabla_{\mathrm{Ad},\Phi}:=\sum_{\imath}\bigl(\tilde U_{\mathrm{lor}}\,e_{\imath}\,\tilde U_{\mathrm{lor}}{}^{-1}\bigr)\partial/\partial R_{\imath},
$$

and conjugation by a constant rotor is an automorphism commuting with the constant-coefficient derivatives, so

$$
\tilde\nabla_{\mathrm{Ad},\Phi}\bigl(\tilde U_{\mathrm{lor}}\tilde\Xi\tilde U_{\mathrm{lor}}{}^{*}\bigr)=\tilde U_{\mathrm{lor}}\bigl(\tilde\nabla_\Phi\tilde\Xi\bigr)\tilde U_{\mathrm{lor}}{}^{*},
$$

checked on random rotors and random fields $\tilde\Xi$. Hence the first-order biwave equation $\tilde\nabla_\Phi\tilde\Xi=\tilde Q_{\mathrm{bws}}$ maps to $\tilde\nabla_{\mathrm{Ad},\Phi}\tilde\Xi_{\mathrm{Ad}}=\tilde Q_{\mathrm{bws},\mathrm{Ad}}$: the equation is *form-invariant*, its form unchanged although its basis has moved.

Three facts make this a theorem rather than a tautology: the rotated elements are again a basis with the same multiplication table, so the rotated equation is of the same kind; the map $\tilde U_{\mathrm{lor}}\mapsto\mathrm{Ad}$ is the two-to-one cover onto $SO_{+}(1,3)$; and a central shift or second-order factor is carried along unchanged. Translations complete the statement rather than complicating it: they act additively on the argument, and an operator with constant coefficients is unchanged by a shift of its argument, so the full Poincaré statement is the semidirect extension of the homogeneous one. Two restrictions: it is about the *free* operator and needs constant coefficients — it does not extend to coupled nonlinear systems, whose charge–current conservation fails to be invariant — and it is a covariance, not a construction: a solution transforms to a solution of the equation in the new basis, which is what makes the equation well posed on Minkowski space, and it says nothing about which solutions exist.

## What the Article Does Not Claim

- The translation is not a rotor in this algebra, and no enlarged algebra is chosen here; whether a Lorentzian analogue of the dual quaternions can absorb it multiplicatively is stated as open.
- The group is not embedded in $\mathbb{B}^{\times}$: the dimension count settles that.
- The discrete inversions are not inner, and the infinite-dimensional Wigner representations are not in the frame.
- The covariance statement is not a claim about coupled nonlinear systems, nor a construction of solutions.

## Five-Sentence Summary

1. The Poincaré group is the ten-parameter group of affine isometries of Minkowski space, whose restricted connected form is $SO_{+}(1,3)\ltimes\mathbb{R}^{4}$ with double cover $SL(2,\mathbb{C})\ltimes\mathbb{R}^{4}$.
2. The algebra contains the homogeneous factor exactly, the unit-norm biquaternions being $SL(2,\mathbb{C})$ acting on the material sector by rotor conjugation, two-to-one onto $SO_{+}(1,3)$ with kernel $\{\pm e_t\}$.
3. The translation is not a rotation: conjugation fixes the origin and preserves the norm pointwise, and the dimension count $10$ against $6$ forbids a faithful assignment of rotors.
4. The correct object is the pair $(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})$ acting affinely and composing with the first displacement carried through the second rotor, giving the semidirect product $SL(2,\mathbb{C})\ltimes_{\mathrm{Ad}}\mathbb{R}^{4}$.
5. The resulting frame captures the connected homogeneous group, its action and the form-invariance of the free biwave equation, but not the translation as a rotor, not the discrete inversions, and not the infinite-dimensional representations.

## One-Sentence Version

The biquaternion frame is the pair of a rotor and an additive origin shift, which is the semidirect product $SL(2,\mathbb{C})\ltimes_{\mathrm{Ad}}\mathbb{R}^{4}$ — the algebra supplying the first factor and the action on the second, but not the second as a rotation.

## What This Simplification Omits

- The survey of conventions and the subsections on the reduction formula and the two-sector structure, the discussion of candidate enlargements (dual quaternions, nilpotent generators, conformal extensions), the d'Alembertian-shift remark in detail, and the Summary of Notation and Further Reading.

Kept: the affine definition of the Poincaré group with $\Lambda$ and $a$; the rotor conjugation with the unit-norm condition; $\mathrm{Ad}$ as a surjective two-to-one homomorphism with kernel $\{\pm e_t\}$ and its homomorphism property; the three rotor families with both explicit rotors and the Cartan decomposition plus the Thomas–Wigner remark; the affine action and the pair notation; the full composition law with the carried displacement and the identity and inverse; the associativity remark; the pairs-versus-biquaternions statement; all three obstruction arguments, including the norm expansion with $\mathrm{Sc}(\tilde Q\tilde R^{\natural}+\tilde R\tilde Q^{\natural})$ and the interval argument; the dimension count $10$, $6$, $8$ and the kernel of dimension at least $4$; the Lie algebra $\mathrm{P}=\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}}\ltimes\mathbb{R}^{4}$ with $[P_{\imath},P_{\jmath}]=0$; the Taylor operator, the translation phase $\theta_{\mathrm{pwp}}=\mathrm{Sc}(\tilde K_\Phi\tilde R_{\Phi,0})$ and the $\mathrm{Sc}$ versus $\mathrm{Sc}(\cdot^{\natural})$ distinction; $N$ with $(\mathbb{B}_{\Phi},+)\cong\mathbb{R}^{4}$, its normality, the conjugation computation, the semidirect law and the non-directness; the commutator example with $\theta_{\mathrm{rap}}=0.9$ and $-0.0834$, $-0.3023$; the whole composition check with both composite components, the point $0.2ie_t+0.3\vec e_x+0.4\vec e_y+0.5\vec e_z$, $(-0.0020i,0.4899,0,0)$ and the $+0.1812$ reversal; the frame reading with the square-root rotor and its branch; the three-row capture table with the anti-automorphism and the qubit remark; the gradient covariance with its boxed identity and the three supporting facts; the two restrictions; and all four disclaimers.
