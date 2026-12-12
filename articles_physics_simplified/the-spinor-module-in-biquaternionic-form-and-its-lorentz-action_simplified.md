# __The Spinor Module in Biquaternionic Form and Its Lorentz Action (simplified)__

----> <a href="../articles_physics/the-spinor-module-in-biquaternionic-form-and-its-lorentz-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra is simple and has one simple module, and the Lorentz group acts on that module by multiplication on one side — $\tilde X\mapsto\tilde U_{\mathrm{lor}}\tilde X$ — an action which is faithful, which is therefore a representation of the double cover, and which differs from the two-sided Hermitian pair $\tilde Q\mapsto\tilde U_{\mathrm{lor}}\tilde Q\tilde U_{\mathrm{lor}}{}^{*}$ precisely in that $\pm\tilde U_{\mathrm{lor}}$ act oppositely on a field and identically on a four-vector.

## The Load-Bearing Ideas

### 1. The algebra, its module, and the two values

$\mathbb{B}\cong M_2(\mathbb{C})$, so it is simple: no two-sided subspace is carried into itself by every product except zero and the whole. A finite-dimensional module of a simple algebra is a direct sum of copies of one simple module, and that module has complex dimension two. The algebra acts on itself by left multiplication — $\tilde a(\tilde b\tilde X)=(\tilde a\tilde b)\tilde X$ by associativity — so the algebra read this way is the *regular module*, a direct sum of two copies of the simple module; it is the carrier of this article, and the field is an element of it. Every element is the sum of one part of each value (the two labels $L$ and $R$, read from the frame), each part has complex dimension two, and only the zero element is both; a product takes the value of its right factor, and a left multiplication keeps the value. The action is the product $\tilde a\tilde X$, and its two properties — $\mathbb{C}$-linearity in the field and $(\tilde a\tilde b)\tilde X=\tilde a(\tilde b\tilde X)$ — are the bilinearity and associativity of the product. No basis and no array enter either line.

### 2. One side or two: the double cover in one table

| Question | One-sided action | Hermitian pair |
|---|---|---|
| Object acted on | $\tilde X\in\mathbb{B}$ | $\tilde Q\in\mathbb{B}_\Phi$ |
| Action | $\tilde X\mapsto\tilde U_{\mathrm{lor}}\tilde X$ | $\tilde Q\mapsto\tilde U_{\mathrm{lor}}\tilde Q\tilde U_{\mathrm{lor}}{}^{*}$ |
| Factors of $\tilde U_{\mathrm{lor}}$ | one | two |
| Action of $-e_t$ | $-\mathrm{id}$ | $+\mathrm{id}$ |
| Kernel | $\{e_t\}$ | $\{\pm e_t\}$ |
| Image group | $SL(2,\mathbb{C})$ | $SO^{+}(1,3)$ |
| Descends to $SO^{+}(1,3)$ | no | yes |

The entries are not a list of conventions; they are the content of the double cover. The two-sided operator is well defined because the Hermitian conjugate of an anti-Hermitian element is anti-Hermitian, it preserves the quaternionic norm, and it is a homomorphism because the star reverses the order; its kernel is $\{\pm e_t\}\cong\mathbb{Z}/2\mathbb{Z}$, since $(-\tilde U_{\mathrm{lor}})\tilde Q(-\tilde U_{\mathrm{lor}})^{*}=\tilde U_{\mathrm{lor}}\tilde Q\tilde U_{\mathrm{lor}}{}^{*}$. On the module, $(-e_t)\tilde X=-\tilde X$, so $\tilde U_{\mathrm{lor}}$ and $-\tilde U_{\mathrm{lor}}$ act differently on every field: the defining representation is a genuine representation of the double cover. The elements $\tilde U_{\mathrm{lor}}$ and $-\tilde U_{\mathrm{lor}}$ describe the same Lorentz transformation of every four-vector and opposite transformations of every field; a representation of $SO^{+}(1,3)$ cannot see the sign, a representation of $SL(2,\mathbb{C})$ can.

The subgroups: a pure boost $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{bst}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$, with $\theta_{\mathrm{bst}}=\theta_{\mathrm{rap}}$ and $\vec u_{\mathrm b}=\vec u_{\mathrm{rap}}$ for the particle's own boost is Hermitian of norm one, in $\mathbb{B}_\Psi$, and boosts do not form a subgroup, the product of two non-collinear boosts being a boost and a rotation; a pure rotation $\tilde u_{\mathrm r}=\cos\tfrac{\theta_{\mathrm{rot}}}{2}e_t+\sin\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ is a real quaternion of norm one, in $\mathbb{B}_H$, and the rotations form $SU(2)=SL(2,\mathbb{C})\cap U(2)$; a general element is the product. Each is the exponential of its generator because the generator squares to the unit, $(i\vec u_{\mathrm b})^{2}=e_t$, or to minus the unit, $\vec u_{\mathrm r}^{2}=-e_t$: the two displays are the two signs of the square, and neither needs an array. A rotation by $2\pi$ gives $-e_t$ — the identity by the two-sided operator and minus the identity on the module — and a rotation by $4\pi$ is the identity on both. The Lie algebra is $\mathfrak{sl}(2,\mathbb{C})=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}\oplus\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\}$, the first summand the compact part (three elements squaring to $-e_t$), the second the non-compact part (three squaring to $+e_t$): rotations and boosts.

### 3. The two halves are not the two values

The group has two inequivalent two-dimensional complex modules: the simple module of the algebra, labelled $(\tfrac12,0)$, and its conjugate, labelled $(0,\tfrac12)$, both carried by the same complex vector space. On the conjugate module the group acts through the coefficient bar, $\tilde X\mapsto\bar{\tilde U}_{\mathrm{lor}}\tilde X$ — the bar being an automorphism of the algebra that conjugates the norm, and *not* the Hermitian star, which composes the bar with the quaternion sign — so the assignment is a group automorphism and the action a genuine representation. The field's two parts are the two values, and both carry the same action: a left multiplication multiplies both by $\tilde U_{\mathrm{lor}}$, so the two parts are two copies of one module. The inequivalence of the two labels belongs to the pair $(S,\bar S)$, not to the two values of one element. The algebra cannot see the difference: being simple it has one simple module, both values are copies of it, and no subspace of the algebra carries the distinction; the conjugate module is not a module for the algebra at all, since $\tilde U_{\mathrm{lor}}\mapsto\bar{\tilde U}_{\mathrm{lor}}$ conjugates the scalar $i$ and is not $\mathbb{C}$-linear in the algebra element. The direct sum $S\oplus\bar S$ is a module for the group of complex dimension four, not for the algebra; the field of this article also carries four complex numbers, but as one element of $\mathbb{B}$ — same dimension, different structure. Parity, a transformation of the full Lorentz group and not of its restricted component, exchanges the two labels, so no transformation of the restricted group does.

### 4. The four invariant forms

The quaternionic form $\langle\cdot,\cdot\rangle_{\natural}$ is the invariant bilinear form of the module: $\langle\tilde U\tilde X,\tilde U\tilde Y\rangle_{\natural}=\langle\tilde X,\tilde Y\rangle_{\natural}$, because the quaternion sign reverses the order and $\tilde U^{\natural}\tilde U=e_t$ — invariant under the whole group, which none of the other forms is. It vanishes on each value identically: it pairs one value with the other, nondegenerately, so the dual of one value is the other, and since the two values are isomorphic as modules, each value is self-dual — self-duality is not self-conjugacy: the dual of a value is a module for the algebra, the conjugate module is a module for the group alone.

The Hermitian form $h(\tilde X,\tilde Y)=2\operatorname{Sc}(\tilde X^{*}\tilde Y)$, positive definite on each value, $\mathbb{C}$-linear in the second argument and conjugate-linear in the first, is invariant exactly when $\tilde U^{*}\tilde U=e_t$ — one line: the star reverses the order, so the product carries $\tilde U^{*}\tilde U$ between the fields and the scalar part is unchanged only when that factor is the unit. It is therefore invariant on the compact $SU(2)$ and on no boost: it selects the maximal compact subgroup and does not define an invariant structure under the whole group.

The indefinite form $[X\,|\,Y]=2\operatorname{Sc}(\tilde X^{*}\tilde U_{\mathrm{ax}}\tilde Y)$ with $\tilde U_{\mathrm{ax}}=i\vec e_z$ a fixed Hermitian element squaring to the unit (the declared direction of the frame) is Hermitian with inertia $(1,1)$ on a value — one positive direction, one negative — and is invariant exactly under $\tilde U^{*}\tilde U_{\mathrm{ax}}\tilde U=\tilde U_{\mathrm{ax}}$, a stabiliser of real dimension three containing the rotations about the direction and the two transverse boosts, the group $SU(1,1)$. The definite and indefinite forms therefore select the two real forms of the same complex group, compact and non-compact, and neither is a change of basis of the other.

The mixed pairing $h(\tilde U\tilde X,\bar{\tilde U}\tilde Y)=h(\tilde X,\tilde Y)$ holds because $\tilde U^{*}\bar{\tilde U}=e_t$ for every unit-norm element, the bar being an automorphism and $\tilde U^{*}=\overline{\tilde U^{\natural}}$: invariant between the defining module and its conjugate, it is the scalar bilinear that pairs the two labels — read with the same action on both factors it is not invariant, and that difference is what separates the labels.

### 5. The map to the Hermitian sector

For two elements of one value the Hermitian part of their product lands in the Hermitian sector, $\tilde H_\Psi=\tfrac12(\tilde X\tilde Y^{*}+\tilde Y\tilde X^{*})\in\mathbb{B}_\Psi$, and the two-sided operator carries it to the two-sided operator of the transformed pair, so the map is equivariant under the whole group: it is the algebraic form of the map from a pair of fields to a four-vector, and the four-vector is $i\tilde H_\Psi$. A single field gives a null element: $\tilde X\tilde X^{*}$ is Hermitian and null (a product of two zero divisors is a zero divisor), its scalar part is half the Hermitian norm of the field, $\operatorname{Sc}(\tilde X\tilde X^{*})=\tfrac12h(\tilde X,\tilde X)$, its three spatial coefficients are purely imaginary with squares summing to minus the square of the scalar part — so

$$
\bigl(\operatorname{Sc}\tilde X\tilde X^{*}\bigr)^{2}+\bigl(\tilde X\tilde X^{*}\bigr)_x^{2}+\bigl(\tilde X\tilde X^{*}\bigr)_y^{2}+\bigl(\tilde X\tilde X^{*}\bigr)_z^{2}=0,
$$

the statement that the four-vector of one field lies on the light cone. The level set $h(\tilde X,\tilde X)=2r$ is the set of fields whose Hermitian image has scalar part $r$, the spatial coefficients forming the sphere of radius $r$; with the indefinite form the same construction gives the two-sheeted hyperboloid — these are the two models of the source, and the sphere, the two-sheeted and the single-sheeted hyperboloid are the images of the level sets of the three forms read with the three inertias.

### 6. A point and an operator: the doubling the algebra builds in

**A basis operator of a matrix algebra is at once a point and an operator**: a unit quaternion is a point of $S^3$ and the rotation by conjugation; a unit Lorentz rotor is a point of $SL(2,\mathbb{C})$ and the map $Q\mapsto \tilde U_{\mathrm{lor}}Q\tilde U_{\mathrm{lor}}{}^{*}$. **The representation is not an action added from outside**: it is an element of the algebra read as a map, which is why the module's structure is the algebra's and not a choice.

**The Hermitian split is the reflection count**: a boost rotor is Hermitian and collapses to $\tilde U_{\mathrm b}Q\tilde U_{\mathrm b}$, a spatial rotation is unitary, and the two are one operator read in two sectors — **reflection and rotation are not two operations**. What is fixed is the *form* of every admissible transformation; what a Lagrangian supplies is which element.

### 7. Why the action is one-sided

A two-sided operator has three factors and a module action has two: the difference is the difference between an endomorphism of a module and an endomorphism of the algebra, and the two are not the same object. Each action has its own invariant subspace: the two-sided operator carries $\mathbb{B}_\Phi$ into itself, the one-sided action carries each value into itself. Equal real dimension, different kind: the vector action is a real form, real four-dimensional, whose complexification is $S\otimes\bar S=(\tfrac12,\tfrac12)$ of complex dimension four, while the one-sided action is genuinely complex two-dimensional and carries no invariant real structure, since such a structure would be an isomorphism $S\cong\bar S$ and the two labels are inequivalent. A common mistake is to "fix" the one-sided action by composing it with the two-sided operator: that composition changes the representation, multiplying the factors by two and carrying the field into the algebra — the field transforms in $(\tfrac12,0)$, while $\tilde U_{\mathrm{lor}}\tilde Q\tilde U_{\mathrm{lor}}{}^{*}$ transforms in $(\tfrac12,0)\otimes(0,\tfrac12)=(\tfrac12,\tfrac12)$, the complexified vector representation, whose Hermitian slice is the four-vector. The one-sided action is therefore not a vector action in disguise; it is the fundamental action from which the vector action is built by tensor product.

### 8. The spinor as an s-vector

The field here is an element of $\mathbb{B}$ with the Lorentz group acting from the left. There is a second representation of the same group, on the complex four-vector $G_{\imath}=B_{\imath}+iN_{\imath}$ made from the real and imaginary coefficient four-vectors — the **s-vector**. It is built on Chevalley's neutral elements: a timelike $u_{\imath}$, an orthogonal spacelike $j_{\imath}$, and two neutral elements $u,v$, with $u\cdot u=1$, $j\cdot j=-1$, $u\cdot j=0$. The four generator actions are $C_{\imath}:\tilde{\Xi}\mapsto i\,a_{\imath}\tilde{\Xi}\,b_{\imath}$, and the dictionary they build reproduces the composition law of the complexified quaternions, with the normed condition on $G$ the image of $\tilde{\Xi}\tilde{\Xi}^{\natural}$. What it costs is a preferred timelike direction: the choice of $u_{\imath}$ is a presentation the metric does not supply, so the representation is invariant only up to rotations of $u_{\imath}$.

### 9. Triality has no four-dimensional analogue

$\mathrm{Spin}(8)$ has three eight-dimensional real representations — $8_v$, $8_s$, $8_c$ — permuted by an outer automorphism of order three. $\mathrm{Spin}(1,3)$ has three four-dimensional spaces but **no** order-three outer automorphism, so the equal dimensions buy nothing. What replaces it is extra data: a trilinear form built from the four generator operators and the timelike neutral vector, and an order-three map $J$ — the **ding** construction, with the biquaternion algebra in place of the octonions. Two invariants must be kept apart: the trilinear form $\varepsilon$, which is the triality invariant, and the cubic form $C$, which is an interaction. The order-three permutation survives; the invariance does not, and the neutral element is the price.

## What the Article Does Not Claim

- The one-sided action does not descend to $SO^{+}(1,3)$, and the two-sided operator does; the difference is the double cover, not a convention.
- The two values are not the two halves $(S,\bar S)$, and the algebra cannot see the distinction.
- Self-duality is not self-conjugacy, and the conjugate module is not a module for the algebra.
- The Hermitian form is not invariant under the whole group, only under $SU(2)$; the indefinite form is invariant only under $SU(1,1)$.
- The composition of the one-sided action with the two-sided operator is not a repair; it changes the representation.

## Five-Sentence Summary

1. The simple algebra has one two-dimensional simple module and its regular module splits into two copies of it, the two values on which left multiplication acts without mixing them.
2. The Lorentz group acts on that module by one-sided left multiplication, faithfully, so $\pm\tilde U_{\mathrm{lor}}$ act oppositely on a field while they act identically on a four-vector.
3. The group's two inequivalent two-dimensional modules, the defining one and its conjugate under the bar, are not the two values of one element, and the algebra cannot tell them apart.
4. Four forms sort the structure: the quaternionic form is invariant under the whole group and pairs the two values; the Hermitian form is invariant only on $SU(2)$; the indefinite form only on $SU(1,1)$; and the mixed pairing pairs the two labels.
5. The one-sided action is two factors against the two-sided operator's three, and the Hermitian part of a product of two fields lands in $\mathbb{B}_\Psi$ as a four-vector, with a single field mapping to the light cone.

## One-Sentence Version

The Lorentz group acts on the algebra's unique simple module by one-sided multiplication, faithfully and therefore only on the double cover, and that action — not the two-sided four-vector operator — is the fundamental one from which the vector representation is built.

## What This Simplification Omits

- The convention-citation apparatus, the open questions on the informational sector and the free-field covariance, and the Summary of Notation and Further Reading.

Kept: the simplicity of the algebra and the one-simple-module statement; the regular module as two copies; the two values with the product and left-multiplication rules; the seven-row comparison table; the well-definedness, norm preservation and kernel of the two-sided operator; the faithful one-sided action with $-\tilde X$; the boost, rotation and general elements with their sectors and the non-subgroup status of boosts; both exponential displays with their squares; the $2\pi$/$4\pi$ readings; the Lie algebra split with both square signs; both labels and the bar action with the star distinction; the copies-of-one-module argument; the non-linearity of the conjugate action; the four-dimensional group module against the algebra element; the parity remark; all four forms with their invariance conditions and each warrant; the self-duality-versus-self-conjugacy warning; the inertia $(1,1)$ and the dimension-three stabiliser; the $SU(1,1)$ and compact real-form contrast; the mixed-pairing identity; the equivariant map with its formula; the null single field with the scalar-part identity and the light-cone equation; the level-set sphere and hyperboloid readings; the three-factor versus two-factor argument; the invariant-subspace and dimension arguments; the composition mistake with the two labels; and the status of the one-sided action as fundamental.
