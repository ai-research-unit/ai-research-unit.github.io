# __The Two-Sided Derivative and the Star Eigenvalue (simplified)__

----> <a href="../articles_physics/the-two-sided-derivative-and-the-star-eigenvalue.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Because the rotor acts on the material sector by conjugation, $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$, a covariant derivative must compensate on both sides, $D_{\imath}\tilde Q=\partial_{\imath}\tilde Q+\vec\Gamma_{\imath}\tilde Q+\tilde Q\vec\Gamma_{\imath}^{*}$; and since the star acts on the six-dimensional scalar-free subspace with eigenvalues $-1$ on rotations and $+1$ on boosts, that two-sided derivative is exactly a commutator on the rotation half plus an anticommutator on the boost half.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ the biquaternion algebra with basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$ ($\vec e_{\imath}^{2}=-e_t$), $\mathrm{Sc}$ the scalar part, $^{*}$ the star (quaternion conjugation, negating the vector and conjugating the coefficient), $^{\natural}$ the other conjugation used for norms; $\mathrm{SL}(2,\mathbb C)_{\mathbb R}=\{\vec G:\mathrm{Sc}(\vec G)=0\}$ the six-real-dimensional scalar-free subspace, with rotations $\vec e_{\imath}$ and boosts $i\vec e_{\imath}$; $\tilde U$ a unit-norm rotor, $\tilde Q$ a material element with coordinates $(q'_t,q_x,q_y,q_z)$, $\partial_{\imath}$ a partial derivative, $\vec\Gamma_{\imath}=\vec\omega_{\imath}+\vec b_{\imath}$ the connection with rotation part $\vec\omega_{\imath}$ and boost part $\vec b_{\imath}$, $D_{\imath}$ the covariant derivative; $\xi_{\mathrm{pot}}$ a rotation angle, $\theta_{\mathrm{rap}}$ a rapidity, $\vec u_{\mathrm{rap}}$ a unit spatial vector; $g_{\jmath\rho}$ the Gram metric, $\vec F_{\imath\jmath}$ the curvature two-form.

## The Load-Bearing Ideas

### 1. The Lie algebra of the frame, and the action that forces the shape

The frame's local freedom is a copy of $SL(2,\mathbb C)$ at each point, with Lie algebra the scalar-free subspace $\{\vec G:\mathrm{Sc}(\vec G)=0\}$ spanned by $\vec e_x,\vec e_y,\vec e_z$ (rotation generators, anti-Hermitian, closing on $\mathfrak{su}(2)$) and $i\vec e_x,i\vec e_y,i\vec e_z$ (boost generators, Hermitian); it is closed under multiplication modulo the scalar, and every element of it is invertible. The counting: six real generator dimensions times four coordinate directions gives twenty-four real connection components, which is twelve complex — the spin coefficients. To first order $\tilde U=e_t+\epsilon\vec G$ gives $(e_t+\epsilon\vec G)\tilde Q(e_t+\epsilon\vec G^{*})=\tilde Q+\epsilon(\vec G\tilde Q+\tilde Q\vec G^{*})$, so the infinitesimal generator is $\vec G\tilde Q+\tilde Q\vec G^{*}$ — two products, which a connection must subtract on both sides. The separating test: for the boost $\vec G=i\vec e_x$ and $\tilde Q=iq'_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$, $\vec G\tilde Q+\tilde Q\vec G^{*}=(-2q_x)ie_t+(-2q'_t)\vec e_x$, i.e. $\delta q'_t=-2q_x$ and $\delta q_x=-2q'_t$, the standard infinitesimal boost with both coordinates moving. The two is not decoration: it is the factor by which a bivector acts twice on a vector, once through each of its two vector factors.

### 2. The star eigenvalue splits the connection

Applying the star to the basis gives $\vec e_{\imath}^{*}=-\vec e_{\imath}$ and $(i\vec e_{\imath})^{*}=+i\vec e_{\imath}$, because conjugation reverses the sign of $i$ and negates the vector, so the two signs cancel on $i\vec e_{\imath}$. Hence the scalar-free subspace is a direct sum of two three-dimensional eigenspaces, $\mathrm{SL}(2,\mathbb C)_{\mathbb R}=\mathrm{span}\{\vec e_x,\vec e_y,\vec e_z\}_{\sigma=-1}\oplus\mathrm{span}\{i\vec e_x,i\vec e_y,i\vec e_z\}_{\sigma=+1}$, and every connection value splits as $\vec\Gamma_{\imath}=\vec\omega_{\imath}+\vec b_{\imath}$ with $\vec\omega_{\imath}^{*}=-\vec\omega_{\imath}$ and $\vec b_{\imath}^{*}=+\vec b_{\imath}$ — the rotation and boost parts. The eigenvalues are real and the decomposition is canonical, an eigenspace decomposition and not a choice of basis. The identity: for scalar-free $\vec G$ with $\vec G^{*}=\sigma\vec G$, $\sigma=\pm1$, $\vec G\tilde Q+\tilde Q\vec G^{*}=\vec G\tilde Q+\sigma\tilde Q\vec G$, which is the commutator $[\vec G,\tilde Q]$ for $\sigma=-1$ and the anticommutator $\{\vec G,\tilde Q\}$ for $\sigma=+1$. Component by component, $D_{\imath}\tilde Q=\partial_{\imath}\tilde Q+[\vec\omega_{\imath},\tilde Q]+\{\vec b_{\imath},\tilde Q\}$, checked on a hundred random connections and material elements with no residual. The anticommutator is not optional: a commutator-only derivative preserves the scalar part identically, since $\mathrm{Sc}([\vec G,\tilde Q])=0$ for every $\vec G$, but a boost does not preserve it.

### 3. The rotor-level twin

A rotation rotor $\tilde U=\cos(\xi_{\mathrm{pot}}/2)e_t+\sin(\xi_{\mathrm{pot}}/2)\vec u$ with unit spatial $\vec u$ satisfies $\tilde U^{*}=\tilde U^{-1}$; a boost rotor $\tilde U=\cosh(\theta_{\mathrm{rap}}/2)e_t+i\sinh(\theta_{\mathrm{rap}}/2)\vec u_{\mathrm{rap}}$ satisfies $\tilde U^{*}=\tilde U$. These are the rotor-level twin of the eigenvalue split: the compact half satisfies $\tilde U^{*}=\tilde U^{-1}$, the noncompact half satisfies $\tilde U^{*}=\tilde U$, and no element of the group does both except the identity. Consequently an action written with $\tilde U^{-1}$ agrees with rotor conjugation on rotations and disagrees on boosts.

### 4. Why the commutator prescription fails, and what it is right for

The commutator prescription is the covariant derivative of the adjoint action: correct, and the right derivative, for a field transforming in the adjoint representation — a bivector, a connection. The failure on the frame is therefore not an algebraic slip a factor could repair but a representation-theoretic mismatch: the commutator derivative belongs to the adjoint representation and the frame is in the vector representation.

| Field | Transformation | Correct derivative |
| --- | --- | --- |
| frame $\tilde E_{\Phi,\imath}$, four-vector | $\tilde U\tilde E\tilde U^{*}$ | $\partial_{\imath}\tilde E+\vec\Gamma_{\imath}\tilde E+\tilde E\vec\Gamma_{\imath}^{*}$ |
| bivector, connection | $\tilde U\tilde Q\tilde U^{-1}$ | $\partial_{\imath}\tilde Q+[\vec\Gamma_{\imath},\tilde Q]$ |
| rotation-only field | $\tilde U\tilde Q\tilde U^{-1}$, $\tilde U$ compact | $\partial_{\imath}\tilde Q+[\vec\omega_{\imath},\tilde Q]$ |

The third line is a special case of the second and is not available for a boost. The one-sided alternative has a defensible core and an indefensible extension: on the rotation subgroup the two-sided and commutator derivatives coincide, because $\tilde U^{*}=\tilde U^{-1}$ for compact $\tilde U$, but a boost is a Lorentz transformation and the frame's covariance group contains it, so requiring covariance under the full local Lorentz group makes the commutator form fail on the boost half. The proposal keeps recurring because the commutator form is shorter, is the standard expression for the adjoint representation, and agrees with the two-sided form on every rotation-only example.

### 5. The logarithmic derivative, and where the framework stops

For a frame built from a rotor field, $\tilde E_{\Phi,\imath}=\tilde U\vec e_{\imath}\tilde U^{*}$ with $\vec e_0=ie_t$, the candidate connection is the rotor's logarithmic derivative, and it is scalar-free: differentiating $\tilde U^{\natural}\tilde U=e_t$ gives $(\partial_{\imath}\tilde U^{\natural})\tilde U+\tilde U^{\natural}\partial_{\imath}\tilde U=0$, so $\vec A=\tilde U^{\natural}\partial_{\imath}\tilde U$ satisfies $\vec A^{\natural}=-\vec A$ and has zero scalar part. The same holds for $\partial_{\imath}\tilde U\,\tilde U^{\natural}$, and the two are related by conjugation, so both one-sided logarithmic derivatives live in the six-dimensional Lie subspace, which is exactly what a connection needs; the numerical check along a one-parameter rotation rotor with a finite-difference derivative gave a scalar part at the $10^{-11}$ level, the finite-difference noise floor. But the logarithmic derivative is not a connection for an arbitrary frame, only for a frame that is a pure rotor of the rigid frame. Four statements in sequence: the shape is a consequence of the conjugacy of the action, with no alternative for a four-vector; the values are not determined — $\vec\Gamma_{\imath}$ is an independent field with six real components per direction, and the algebra supplies the space but does not choose a point of it; metric compatibility, $D_{\imath} g_{\jmath\rho}=0$, is a condition on the values that forces antisymmetry in the frame's index pair, reducing the sixty-four components of a general connection; and torsion-freedom is a second, separate condition, which the framework has no action to prefer or forbid. The curvature is the ordinary one, $\vec F_{\imath\jmath}=\partial_{\imath}\vec\Gamma_{\jmath}-\partial_{\jmath}\vec\Gamma_{\imath}+[\vec\Gamma_{\imath},\vec\Gamma_{\jmath}]$, a $\mathbb B$-valued two-form; and the path-ordered exponential is the one operation in the chain connection–curvature–holonomy that $\mathbb B$ does not generate.

## What the Article Does Not Claim

It does not claim the two-sided derivative is an unnecessary complication: it is forced by the conjugacy of the action, and the external summary calling it one is a misreading. It does not claim two-sidedness is a convention: nothing is assumed and no alternative is available for a four-vector. It does not claim the algebra determines the connection's values, metric compatibility, torsion-freedom, or a dynamics. It does not claim the commutator prescription is wrong in general: it is correct for the adjoint representation. It does not claim the one-sided alternative is without merit: it is right on the rotation subgroup and wrong on boosts. It does not claim the logarithmic derivative is a general connection: it works only for a pure-rotor frame. It does not claim the algebra generates holonomy.

## Five-Sentence Summary

1. The rotor's conjugated action forces a derivative with two products, one on each side.
2. The star splits the six scalar-free generators into rotations with eigenvalue $-1$ and boosts with eigenvalue $+1$.
3. Hence the two-sided derivative is a commutator on the rotation half plus an anticommutator on the boost half, and a commutator alone would wrongly preserve the scalar part.
4. At the rotor level this is $\tilde U^{*}=\tilde U^{-1}$ for rotations and $\tilde U^{*}=\tilde U$ for boosts, so the commutator prescription is the adjoint derivative and mismatches the frame's vector representation.
5. The logarithmic derivative of a pure-rotor frame is scalar-free and lies in the Lie subspace, but the connection's values, metric compatibility, torsion-freedom and holonomy remain outside the algebra's reach.

## One-Sentence Version

The two-sided derivative is forced by conjugate rotor action and splits by the star eigenvalue into a commutator on rotations plus an anticommutator on boosts, which is why a commutator-only connection cannot be covariant for the frame.

## What This Simplification Omits

- The full proof of the logarithmic-derivative claim; the component-counting argument for one-sidedness; the summary of notation and further reading.

Kept: the claim; the symbol list; the Lie algebra and the boost test case; the eigenvalue split and the identity with its hundred-run check; the rotor-level twin; the table; the logarithmic derivative with its $10^{-11}$ check; the four sequential statements; every non-claim.
