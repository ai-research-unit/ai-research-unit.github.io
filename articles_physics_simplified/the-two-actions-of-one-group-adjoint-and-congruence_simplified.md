# __The Two Actions of One Group: Adjoint and Congruence (simplified)__

----> <a href="../articles_physics/the-two-actions-of-one-group-adjoint-and-congruence.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One group carries two different actions — the adjoint $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{-1}$, which is an automorphism of the algebra and preserves the product, and the congruence $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$, which is an isometry of the indefinite form and preserves the two Hermitian sectors — and a boost is invisible to the adjoint and visible to the congruence, so a frame change is the congruence.

## The Load-Bearing Ideas

### 1. Two maps, and a notation warning

The adjoint is defined on the group of invertibles, where the inverse exists; on the unit-norm group the inverse is the quaternion conjugate, so it reads $\tilde U\tilde Q\tilde U^{\natural}$. The congruence uses the corpus's star — the anti-involution that fixes the Hermitian sector — and is defined for every $\tilde U$, invertible or not; when $\tilde U$ is of unit norm it is what the block calls rotor conjugation. A reader must not read $\tilde U^{*}$ as $\tilde U^{-1}$: they agree only when $\tilde U$ is $*$-unitary.

### 2. What each preserves

| | adjoint $\tilde U\tilde Q\tilde U^{-1}$ | congruence $\tilde U\tilde Q\tilde U^{*}$ |
|---|---|---|
| preserves the product | yes | no |
| preserves the two Hermitian sectors | no | yes |
| preserves the indefinite form | yes, because it preserves the norm | yes, because $\langle\tilde U\tilde Q\tilde U^{*}\rangle_{\natural}=\lvert\langle\tilde U\rangle_{\natural}\rvert^{2}N(\tilde Q)$ |
| preserves the trace | yes | only for $*$-unitary $\tilde U$ |
| defined on the group of invertibles | yes | yes |
| defined on all elements | no | yes |
| kernel on $G$ | $\{\pm e_t\}$ | $\{\pm e_t\}$ |
| blind to | any nonzero complex factor | a unit-modulus factor only |

The adjoint is an automorphism in one line: $\mathrm{Ad}_{\tilde U}(\tilde Q\tilde P)=(\tilde U\tilde Q\tilde U^{-1})(\tilde U\tilde P\tilde U^{-1})$, with the identity fixed and inverses carried to inverses; and $\mathrm{Ad}_{\tilde U\tilde V}=\mathrm{Ad}_{\tilde U}\circ\mathrm{Ad}_{\tilde V}$, so the adjoint is a representation of the group of invertibles, of real dimension eight on the eight-dimensional algebra, not irreducible — it is the six-dimensional adjoint of the Lorentz algebra plus two trivial central directions.

The congruence preserves each sector separately, since the star is an anti-involution, $(XY)^{*}=Y^{*}X^{*}$, hence $(\tilde U\tilde Q\tilde U^{*})^{*}=\tilde U\tilde Q^{*}\tilde U^{*}$: Hermitian goes to Hermitian, anti-Hermitian to anti-Hermitian, and this holds for every $\tilde U$, invertible or not. On the Hermitian slice, writing $\tilde Q=q_t+\sum_{\imath}iq_{\imath}\vec e_{\imath}$, $\det\mathsf M_2(\tilde U\tilde Q\tilde U^{*})=\lvert N(\tilde U)\rvert^{2}(q_t^{2}-\lvert\vec q\rvert^{2})$, so on the group of invertibles the congruence preserves the interval exactly, with $\lvert N\rvert^{2}=1$, and is its isometry group — the statement that the congruence is the Lorentz action. What it does not preserve is the product: $\mathrm{Cg}_{\tilde U}(\tilde Q\tilde P)=\tilde U\tilde Q(\tilde U^{*}\tilde U)\tilde P\tilde U^{*}$, which differs from $\tilde U\tilde Q\tilde P\tilde U^{*}$ unless $\tilde U^{*}\tilde U=e_t$. It is an isometry of the form and not an automorphism of the algebra, and the two properties are different properties — which is the whole algebraic content of the distinction between a rotation and a boost.

### 3. The two actions coincide only on the rotations

If $\tilde U$ is $*$-unitary then $\tilde U^{*}=\tilde U^{-1}$ and $\mathrm{Ad}_{\tilde U}=\mathrm{Cg}_{\tilde U}$. The $*$-unitary elements of the unit-norm group are the rotations, $SU(2)$, which is why this is the coincidence on the compact slice. Algebraically, $\tilde U^{*}=\tilde U^{-1}$ holds on $SU(2)$ and nowhere else in $G$; geometrically, a rotation is an automorphism and an isometry at once, while a boost is only the second, and the intersection of the automorphism group with the isometry group of the form is the rotation group. Checked: on a quarter turn about $\vec e_z$ and a random element the two images agree to $10^{-16}$; on a boost of rapidity $0.8$ and the same element they differ in the second decimal place and the difference is not small — so a computation that uses the adjoint where the congruence is meant passes every rotation test and fails every boost test, the worst possible failure mode.

### 4. Kernel and scale: what each map is blind to

For $\tilde U\in G$, both actions are the identity exactly when $\tilde U$ is central, i.e. $\tilde U=\pm e_t$, so both have kernel $\{\pm e_t\}$ and both factor through the Lorentz group, $G/\{\pm e_t\}\cong SO^{+}(1,3)$. On the group of invertibles they differ in what they are blind to:

- The adjoint is blind to any nonzero complex factor, since $\mathrm{Ad}_{k\tilde U}=\mathrm{Ad}_{\tilde U}$ for $k\in\mathbb{C}^{\times}$ — its true kernel is the whole centre $\mathbb{C}^{\times}e_t$, of real dimension two.
- The congruence is blind to a unit-modulus factor only: $\mathrm{Cg}_{k\tilde U}=\lvert k\rvert^{2}\mathrm{Cg}_{\tilde U}$, so a phase cancels and a real scale does not.

So a scale $r$ is invisible to the adjoint and is a genuine dilatation of the congruence: the congruence sees the modulus and the adjoint does not. For a central phase $\tilde U=e^{i\theta_{\mathrm{pha}}}e_t$ the congruence is the identity on four-vectors, and the phase is invisible to the whole geometry of the block — a factor outside $SL(2,\mathbb{C})$, irrelevant to a frame change.

### 5. Why a boost is invisible to the adjoint and visible to the congruence

Under the adjoint, $ie_t$ is central, so

$$
\mathrm{Ad}_{\tilde U_{\mathrm b}}(ie_t)=\tilde U_{\mathrm b}\,ie_t\,\tilde U_{\mathrm b}^{-1}=ie_t,
$$

and the adjoint fixes the boost axis too, since a boost lies in the Cartan direction of its own axis. Verified: the adjoint of $ie_t$ by a boost of rapidity $0.8$ returns $ie_t$ to machine precision, and the adjoint of $\vec e_x$ by the same boost returns $\vec e_x$. This is the precise sense of invisible: a boost is an inner automorphism that moves almost nothing a four-vector reading cares about — it moves the null directions of its own plane, and it fixes the axis and the time direction.

Under the congruence, with $\tilde U_{\mathrm b}$ Hermitian,

$$
\mathrm{Cg}_{\tilde U_{\mathrm b}}(ie_t)=ie_t\tilde U_{\mathrm b}\tilde U_{\mathrm b}^{*}=i\cosh\theta_{\mathrm{rpd}}\,e_t-\sinh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b},
$$

which is the four-velocity of a frame moving with speed $c\tanh\theta_{\mathrm{rpd}}$ along $-\vec u_{\mathrm b}$ — the sign being the passive reading, the frame boosted along $+\vec u_{\mathrm b}$ with the coordinate velocity of the original rest frame reversed. Verified at rapidity $0.8$: the image is $1.337435\,ie_t-0.888106\,\vec u_{\mathrm b}$, against $\cosh 0.8=1.337435$ and $\sinh 0.8=0.888106$.

The hidden premise is that $ie_t$ is a four-vector and must stay one, and the adjoint does not keep it — it keeps it only because $ie_t$ is central. On a spatial vector the adjoint of a boost does not even preserve the sector ($\vec u_{\mathrm b}=\vec e_x$, so $\tilde U_{\mathrm b}\vec e_y\tilde U_{\mathrm b}^{-1}$ is neither Hermitian nor anti-Hermitian), and a map that takes four-vectors out of the four-vector sector cannot be the action of a frame change, whatever it does to the time axis.

### 6. Which action a frame change uses

A frame change must carry four-vectors to four-vectors (preserve the sector), preserve the interval (be an isometry), and compose (be a homomorphism). The congruence satisfies all three; the adjoint satisfies the third and fails the first two on boosts. So a frame change is $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ with $\tilde U\in G$, the formula the whole block uses.

The adjoint is not idle: it is the action on the algebra's own structure — the map under which the multiplication table, the structure constants and the spectrum are invariant, and the map that gives the eight-dimensional representation of the invertibles. When the block asks what a frame change does to an algebra element it uses the congruence; when it asks how the algebra's own symmetries act it uses the adjoint. The two questions are different and the answers are different maps.

## What the Article Does Not Claim

- It does not claim the congruence is an automorphism: it is an isometry of the form and not of the algebra, and the two are different properties.
- It does not claim the two actions agree anywhere but on the $*$-unitary elements, that is on the rotations.
- The congruence by a non-invertible element is a conformal map, which is a further article's subject; and the claim that the congruence sees the modulus is a statement about the invertibles and not about $G$, where the modulus is one.
- The adjoint's failure on boosts is a failure of the sector and of the form, not of the homomorphism property.

## Five-Sentence Summary

1. The adjoint conjugates by the inverse and preserves the product, the commutator, the norm, the trace and the spectrum, being an automorphism of the algebra.
2. The congruence conjugates by the star, preserves each Hermitian sector separately and preserves the interval on the invertibles up to $\lvert N\rvert^{2}$, being an isometry of the indefinite form, and it does not preserve the product.
3. The two coincide exactly on the $*$-unitary elements, the rotations, agreeing to $10^{-16}$ on a quarter turn while differing in the second decimal place on a boost of rapidity $0.8$.
4. Both have kernel $\{\pm e_t\}$ on the unit-norm group, but on the invertibles the adjoint is blind to any complex factor while the congruence is blind only to a unit-modulus one, so the scale is a dilatation of the congruence.
5. A boost fixes the time axis and its own axis under the adjoint and moves the time axis under the congruence to $1.337435\,ie_t-0.888106\,\vec u_{\mathrm b}$ at rapidity $0.8$, taking four-vectors out of their sector under the adjoint, so a frame change is the congruence and the adjoint is reserved for the algebra's own symmetries.

## One-Sentence Version

One group, two actions: the adjoint is the algebra's automorphism and cannot move a four-vector, the congruence is the interval's isometry and is the frame change, and they meet only on the rotations.

## What This Simplification Omits

- The proofs of the individual table rows in full, the derivation of the eight-dimensional representation's decomposition, the conformal continuation, and the Summary of Notation and Further Reading.

Kept: both definitions with the domain difference; the $\tilde U^{*}\neq\tilde U^{-1}$ warning; the full comparison table; the automorphism proof and homomorphism property with the six-plus-two decomposition; the anti-involution argument for the sectors, valid for every $\tilde U$; the determinant computation and the interval statement; the failure on products and the rotation-versus-boost sentence; the coincidence with both reasons and both numerical checks with the failure-mode warning; the kernel statements and $G/\{\pm e_t\}$; the blindness contrast with the centre of dimension two; the phase statement; both computations of the time axis with the sign reading and all four numbers; the sector failure on a spatial vector; the three requirements and the answer; the division of labour.
