# __Remarkable Subspaces and the Analysis__

## Introduction

*Biquaternion Analysis* defines the gradient $\tilde\nabla_\Phi = \sum_\mu e_\mu\,\partial/\partial Q_\mu$ and its second-order companion

$$
\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = e_t\left(\frac{\partial^2}{\partial Q_t^2} + \Delta_\Phi\right),
$$

and studies them on a four-dimensional subspace; *Biquaternion Integration* carries the integral theory. This article reads both against the remarkable subspaces and asks what analysis each one carries. Two questions decide everything: **which variables** a function on the subspace depends on, and **which operator** the algebra provides there.

The remarkable subspaces fall into two classes.

**The two complex subspaces.** The centre $\mathbb{B}_{C} = \mathbb{C}e_t$ and the vector subspace $\mathbb{B}_{V} = \mathbb{C}\vec e_x \oplus \mathbb{C}\vec e_y \oplus \mathbb{C}\vec e_z$ are stable under multiplication by the central $i$: they are complex vector spaces, of complex dimension $1$ and $3$. Their coefficients are genuinely complex, so the analysis on them is **complex analysis**, in one and in three complex variables.

**The four real forms.** The quaternion subspace $\mathbb{B}_{H}$, the anti-quaternion subspace $\mathbb{B}_{iH}$ and the two Hermitian subspaces $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ are of real dimension four and are **not** stable under $i$; instead $i$ interchanges $\mathbb{B}_{H}$ with $\mathbb{B}_{iH}$ and $\mathbb{B}_{\Psi}$ with $\mathbb{B}_{\Phi}$. On each of them every complex coefficient $Q_\mu$ is real or purely imaginary, the partial derivative $\partial/\partial Q_\mu$ is an ordinary real derivative on a real coefficient and $-i$ times one on a purely imaginary coefficient, and the analysis is the real-variable analysis of *Biquaternion Analysis*, in one of four inertias.

The table gives the result. The N-null set is the set of $\tilde{Q}$ in the subspace with $\langle\tilde{Q}\rangle_{\natural} = 0$; the second-order operator is $\Box_\Phi$ restricted to the subspace.

| subspace | $\dim_{\mathbb{R}}$ | variables | gradient | second-order operator | null set |
|---|---|---|---|---|---|
| $\mathbb{B}_{C}$ | $2$ | $Q_t$ | $e_t\,\partial/\partial Q_t$ | $e_t\,\partial^2/\partial Q_t^2$ | $\{0\}$ |
| $\mathbb{B}_{V}$ | $6$ | $Q_x, Q_y, Q_z$ | $\sum_\mu \vec e_\mu\,\partial/\partial Q_\mu$ | $e_t\sum_\mu\partial^2/\partial Q_\mu^2$ | $\sum_\mu Q_\mu^2 = 0$ |
| $\mathbb{B}_{H}$ | $4$ | $q_t, q_x, q_y, q_z$ | $\sum_\mu e_\mu\,\partial/\partial q_\mu$ | $e_t\,\Delta_4$ | $\{0\}$ |
| $\mathbb{B}_{iH}$ | $4$ | $q'_t, q'_x, q'_y, q'_z$ | $-i\sum_\mu e_\mu\,\partial/\partial q'_\mu$ | $-e_t\,\Delta_4$ | $\{0\}$ |
| $\mathbb{B}_{\Psi}$ | $4$ | $q_t;\ q'_x, q'_y, q'_z$ | $e_t\partial/\partial q_t - i\sum_\mu \vec e_\mu\partial/\partial q'_\mu$ | $e_t\left(\frac{\partial^2}{\partial q_t^2} - \sum_\mu\frac{\partial^2}{\partial (q'_\mu)^2}\right)$ | $q_t^2 = \sum_\mu (q'_\mu)^2$ |
| $\mathbb{B}_{\Phi}$ | $4$ | $q'_t;\ q_x, q_y, q_z$ | $-ie_t\partial/\partial q'_t + \sum_\mu \vec e_\mu\partial/\partial q_\mu$ | $e_t\left(-\frac{\partial^2}{\partial (q'_t)^2} + \sum_\mu\frac{\partial^2}{\partial q_\mu^2}\right)$ | $(q'_t)^2 = \sum_\mu q_\mu^2$ |

Two statements organise the table, and both are proved in §*The Second-Order Operator and the Norm*.

**The second-order operator is the operator of the norm.** On each of the four real forms the restriction of $\Box_\Phi$ is $e_t$ times the differential operator obtained from the quadratic form $\langle\cdot\rangle_{\natural}$; the principal symbol of $\Box_\Phi$ on the subspace is therefore $\langle\cdot\rangle_{\natural}$ itself, of inertia $(4,0)$, $(0,4)$, $(1,3)$ and $(3,1)$.

**The operator is elliptic exactly where there is no zero divisor.** $\Box_\Phi$ is elliptic on the centre, on the quaternion subspace and on the anti-quaternion subspace — exactly the three of the remarkable subspaces that contain no zero divisor — and non-elliptic on the vector subspace and on the two Hermitian subspaces, where the N-null cone is non-empty.

The treatment is purely mathematical. The elements are written $\tilde{Q}$, their complex coefficients $Q_t, Q_x, Q_y, Q_z$, and the real and imaginary parts of a coefficient $Q_\mu = q_\mu + i q'_\mu$.

## The Centre Subspace

**The variable.** The centre is $\mathbb{B}_{C} = \mathbb{C}e_t$, isomorphic to $\mathbb{C}$, and an element is a single complex number $Q_t = q_t + i q'_t$.

**The operator.** On the centre the vector coordinates vanish identically, so $\partial/\partial Q_k = 0$ for $k = 1, 2, 3$ and the gradient is the single term

$$
\tilde\nabla_\Phi\big|_{\mathbb{B}_{C}} = e_t\,\frac{\partial}{\partial Q_t} .
$$

Because $Q_t$ is a genuine complex variable, $\partial/\partial Q_t$ is the complex derivative $\partial/\partial Q_t = \tfrac12(\partial/\partial q_t - i\,\partial/\partial q'_t)$, and the Cauchy–Riemann operator is its conjugate $\partial/\partial\bar z = \tfrac12(\partial/\partial q_t + i\,\partial/\partial q'_t)$: a coefficient $F_\nu$ is holomorphic exactly when $\partial/\partial\bar z\,F_\nu = 0$, and on holomorphic functions $\partial/\partial q'_t = i\,\partial/\partial q_t$. The second-order operator is the square of the complex derivative,

$$
\Box_\Phi\big|_{\mathbb{B}_{C}} = e_t\,\frac{\partial^2}{\partial Q_t^2} .
$$

It is not the Laplacian of the plane: the latter is $4\,\partial^2/\partial Q_t\partial\bar Q_t = \partial^2/\partial q_t^2 + \partial^2/\partial (q'_t)^2$, while the square of the complex derivative is the holomorphic operator $\partial^2/\partial Q_t^2$.

**The analysis.** A biquaternion-valued function $F$ on the centre has four coefficients, each a function of the single variable $Q_t$, and the analysis on the centre is **the analysis of one complex variable**: the Cauchy–Riemann equations, the holomorphic and the anti-holomorphic classes, and the contour theory. The equations $\tilde\nabla_\Phi F = 0$ reduce to $\partial F_\nu/\partial Q_t = 0$, so that the regular functions are the functions of $\bar Q_t$ alone; with the conjugate convention, that is the holomorphic class. This is the only one of the remarkable subspaces on which the "contour" of the integral theory is one-dimensional: a closed curve, not the three-dimensional boundary of the other five.

**The N-null set.** There is none. The norm is $\langle Q_t e_t\rangle_{\natural} = Q_t^2$, which vanishes only at $Q_t = 0$, so the centre is a field and the analysis on it is free of the obstruction the zero divisors create elsewhere. It is worth recording that the real part of the norm on the centre is indefinite, of inertia $(1,1)$: the freedom of the centre from zero divisors is the field property, not the positivity of a form.

## The Vector Subspace

**The variables.** An element is $Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z$ with three complex coefficients $Q_k = x_k + i y_k$; the vector subspace is $\mathbb{C}^3$ of complex dimension $3$, and of real dimension $6$.

**The operator.** On the vector subspace the scalar coordinate vanishes, so $\partial/\partial Q_t = 0$ and the gradient has no scalar term at all:

$$
\tilde\nabla_\Phi\big|_{\mathbb{B}_{V}} = \vec e_x\frac{\partial}{\partial Q_x} + \vec e_y\frac{\partial}{\partial Q_y} + \vec e_z\frac{\partial}{\partial Q_z} .
$$

The second-order operator is the **complex Laplacian** in three complex variables,

$$
\Box_\Phi\big|_{\mathbb{B}_{V}} = e_t\sum_{k=1}^{3}\frac{\partial^2}{\partial Q_k^2} .
$$

This is a sum of squares of complex derivatives and is not the Laplacian of $\mathbb{R}^6$; the real Laplacian in the six coordinates is $4\sum_k\partial^2/\partial Q_k\partial\bar Q_k$.

**The analysis.** The analysis on the vector subspace is complex analysis in three variables: for a biquaternion-valued function $F$ on the subspace, the coefficients are functions of $Q_x, Q_y, Q_z$, with the Wirtinger operators $\partial/\partial Q_k$ and $\partial/\partial\bar Q_k$ as the first-order operators, and the gradient of the subspace annihilates the functions of $\bar Q_x, \bar Q_y, \bar Q_z$ alone. The absence of the scalar term is the operator form of the vector subspace being the kernel of the scalar part.

**The N-null set.** The norm is $\langle\tilde{Q}\rangle_{\natural} = \sum_k Q_k^2$, whose vanishing set is the complex cone $\sum_k Q_k^2 = 0$. The cone is non-empty: $\vec e_x + i\vec e_y$ lies on it, since $1^2 + i^2 = 0$. Its points are exactly the zero divisors of the subspace, the pure ones of *The Centre Subspace and the Vector Subspace*, and the analysis degenerates on them.

**The operator is not elliptic.** The principal symbol of $\Box_\Phi$ on the vector subspace is $\tfrac14\sum_k(\zeta_k - i\eta_k)^2$, and it vanishes at the null covectors of the cone: for $(\zeta_x, \zeta_y, \zeta_z) = (1, 0, 0)$ and $(\eta_1, \eta_2, \eta_3) = (0, 1, 0)$ the sum is $1^2 + (-i)^2 = 0$. The same computation in one complex variable has no nonzero null covector, which is why the centre is the elliptic case among the two complex subspaces and the vector subspace is not.

## The Quaternion Subspace

**The variables.** All four coefficients are real, $Q_\mu = q_\mu$, and the quaternion subspace is $\mathbb{R}^4$.

**The operator.** The gradient is the Cauchy–Riemann–Fueter operator of *Biquaternion Analysis*,

$$
\tilde\nabla_\Phi\big|_{\mathbb{B}_{H}} = \sum_{\mu\in\{t,x,y,z\}} e_\mu\,\frac{\partial}{\partial q_\mu},
$$

and the second-order operator is the Euclidean Laplacian in the four real coordinates,

$$
\boxed{\; \Box_\Phi\big|_{\mathbb{B}_{H}} = e_t\left(\frac{\partial^2}{\partial q_t^2} + \frac{\partial^2}{\partial q_x^2} + \frac{\partial^2}{\partial q_y^2} + \frac{\partial^2}{\partial q_z^2}\right) = e_t\,\Delta_4 \;}.
$$

Its principal symbol is $\sum_\mu\zeta_\mu^2$, that is the norm $\langle\cdot\rangle_{\natural}$ restricted to the subspace, which is positive definite: the operator is **elliptic**.

**The analysis.** This is the case of *Biquaternion Analysis* and of *Biquaternion Integration* verbatim. The quaternion subspace is the one of the remarkable subspaces on which the Cauchy integral formula, the mean value property, the maximum principle, Liouville's theorem, the identity theorem, the Cauchy estimates and the residue theory are all stated in the house articles, and the reason is the one that makes $\mathbb{B}_{H}$ a division algebra: the norm is definite, hence there is no N-null element and no zero divisor, and the analysis meets no obstruction. The contour theory is the one of *Biquaternion Integration*, over a three-dimensional boundary, with the fundamental solutions $G_{\mathrm{fn}}(\tilde{Q}) = \tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ for the gradient and $G_{\Box_{\Phi}}(\tilde{Q}) = -e_t/(4\pi^2\|\tilde{Q}\|^2)$ for the second-order operator.

## The Anti-Quaternion Subspace

**The variables.** All four coefficients are purely imaginary, $Q_\mu = i q'_\mu$, and the independent variables are the four real numbers $q'_\mu$.

**The operator.** Each partial derivative carries the factor $-i$, since $\partial/\partial Q_\mu = \partial/(i\partial q'_\mu) = -i\,\partial/\partial q'_\mu$. Hence

$$
\tilde\nabla_\Phi\big|_{\mathbb{B}_{iH}} = -i\sum_{\mu\in\{t,x,y,z\}} e_\mu\,\frac{\partial}{\partial q'_\mu},
\qquad
\Box_\Phi\big|_{\mathbb{B}_{iH}} = -e_t\,\Delta_4 .
$$

The principal symbol is $-\sum_\mu\zeta_\mu^2$, that is $-N$ on the subspace, which is negative definite: the operator is **elliptic** as well.

**The analysis.** The substitution $\tilde{Q} = i\tilde{Q}'$ identifies $\mathbb{B}_{iH}$ with $\mathbb{B}_{H}$ and transports the whole analysis of the quaternion subspace to it, with two signs: the gradient is multiplied by $-i$ and the second-order operator by $-1$. Every statement of the quaternion case therefore has an anti-quaternion mirror, and the sign of the norm — positive definite on $\mathbb{B}_{H}$, negative definite on $\mathbb{B}_{iH}$ — is the only structural difference. There is no N-null element here either, and the contour theory is the one of the quaternion subspace carried by the substitution.

## The Hermitian Subspace

**The variables.** The scalar coefficient is real and the three spatial coefficients are purely imaginary: $Q_t = q_t$, $Q_k = i q'_k$.

**The operator.** The scalar partial is an ordinary real derivative and the three spatial ones carry $-i$:

$$
\tilde\nabla_\Phi\big|_{\mathbb{B}_{\Psi}} = e_t\,\frac{\partial}{\partial q_t} - i\sum_{\mu=1}^{3} \vec e_\mu\,\frac{\partial}{\partial q'_\mu},
\qquad
\Box_\Phi\big|_{\mathbb{B}_{\Psi}} = e_t\left(\frac{\partial^2}{\partial q_t^2} - \sum_{k=1}^{3}\frac{\partial^2}{\partial (q'_k)^2}\right).
$$

The principal symbol is $q_t^2 - \sum_k (q'_k)^2$, that is the norm $\langle\cdot\rangle_{\natural}$ on the subspace, of inertia $(1,3)$: the second-order operator on the Hermitian subspace is the **wave operator** in the four real variables. It is not elliptic, and a null covector is $(\zeta_t, \zeta_x, \zeta_y, \zeta_z) = (1, 1, 0, 0)$.

**The N-null set.** The norm vanishes on the cone $q_t^2 = \sum_k (q'_k)^2$, of real dimension $3$, and its points are exactly the zero divisors of the subspace, the non-pure ones of *The Hermitian Subspace and the Anti-Hermitian Subspace*, namely the nonzero real multiples of the Hermitian idempotents.

**The analysis.** Because the operator is of wave type, the natural problem on the Hermitian subspace is an initial-value problem on a level surface of $q_t$, not the Dirichlet problem that the quaternion subspace carries; and the fundamental solution of the wave operator is a distribution supported on the N-null cone, so that the representation formula of *Biquaternion Integration* becomes its Kirchhoff–Green form. The Jordan algebra carried by the subspace, from *Remarkable Subspaces and the Four General Products, Forms and Norms*, is the algebraic counterpart of this being the indefinite case.

## The Anti-Hermitian Subspace

**The variables.** The scalar coefficient is purely imaginary and the three spatial coefficients are real: $Q_t = i q'_t$, $Q_k = q_k$.

**The operator.** The scalar partial carries $-i$ and the three spatial ones are ordinary real derivatives:

$$
\boxed{\; \tilde\nabla_{\Phi} = -i e_t\,\frac{\partial}{\partial q'_t} + \sum_{\mu=1}^{3} \vec e_\mu\,\frac{\partial}{\partial q_\mu},
\qquad
\Box_\Phi\big|_{\mathbb{B}_{\Phi}} = e_t\left(-\frac{\partial^2}{\partial (q'_t)^2} + \sum_{k=1}^{3}\frac{\partial^2}{\partial q_k^2}\right) \;}.
$$

The principal symbol is $-(q'_t)^2 + \sum_k q_k^2$, that is the norm $\langle\cdot\rangle_{\natural}$ on the subspace, of inertia $(3,1)$: again the **wave operator**, with the imaginary scalar coordinate in the distinguished position. It is not elliptic.

**The N-null set and the mirror.** The norm vanishes on the cone $(q'_t)^2 = \sum_k q_k^2$, of real dimension $3$, and its points are the zero divisors of the subspace, the nonzero purely imaginary multiples of the Hermitian idempotents. The substitution $\tilde{Q} \mapsto i\tilde{Q}$ interchanges $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$; the analysis on the anti-Hermitian subspace is therefore the analysis on the Hermitian subspace with the scalar and the vector coordinates exchanged and the sign of the norm reversed, and its contour theory is the Kirchhoff–Green form of *Biquaternion Integration*.

## The Second-Order Operator and the Norm

**Theorem.** Let $V$ be one of the four real forms — $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}$ or $\mathbb{B}_{\Phi}$ — and let $\langle\partial\rangle_{\natural}$ denote the differential operator obtained from the quadratic form $\langle\cdot\rangle_{\natural}|_V$ by replacing each real coordinate by the corresponding partial derivative. Then

$$
\boxed{\; \Box_\Phi\big|_{V} = e_t\,\langle\partial\rangle_{\natural} \;}.
$$

**Proof.** Expanding the composition, $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = \sum_{\mu,\nu} e_\mu e_\nu^{\natural}\,\partial^2/\partial Q_\mu\partial Q_\nu$, with $e_t^{\natural} = e_t$ and $\vec e_\mu^{\natural} = -\vec e_\mu$. The diagonal coefficients are $e_\mu e_\mu^{\natural} = e_\mu(\pm e_\mu) = e_t$, and the off-diagonal ones cancel in pairs, $e_\mu e_\nu^{\natural} + e_\nu e_\mu^{\natural} = -e_\mu e_\nu - e_\nu e_\mu = 0$ for $\mu \neq \nu$. So the operator is $e_t$ times the scalar operator $\sum_\mu \partial^2/\partial Q_\mu^2$, whose restriction to a real form is $\sum_\mu \pm\partial^2/\partial q_\mu^2$ with a minus sign exactly on the purely imaginary coordinates. The sign pattern is the one of the norm in the real basis of the subspace, and the two agree coefficient by coefficient.

**Corollary (the type of the operator).** On a real form the principal symbol of $\Box_\Phi$ is the norm $\langle\cdot\rangle_{\natural}$ of the subspace, of inertia $(4,0)$ on $\mathbb{B}_{H}$, $(0,4)$ on $\mathbb{B}_{iH}$, $(1,3)$ on $\mathbb{B}_{\Psi}$ and $(3,1)$ on $\mathbb{B}_{\Phi}$. Hence $\Box_\Phi$ is elliptic on the quaternion and the anti-quaternion subspaces, where $\langle\cdot\rangle_{\natural}$ is definite, and of wave type on the two Hermitian subspaces, where $\langle\cdot\rangle_{\natural}$ is indefinite.

**The two complex subspaces.** On the centre and the vector subspace the operator is instead the square of a complex derivative, $e_t\,\partial^2/\partial Q_t^2$ and $e_t\sum_k\partial^2/\partial Q_k^2$, and its principal symbol is $\tfrac14(\zeta - i\eta)^2$ and $\tfrac14\sum_k(\zeta_k - i\eta_k)^2$. In one complex variable the symbol vanishes only at the origin, so the operator is elliptic; in three it vanishes on the complex N-null cone $\sum_k z_k^2 = 0$, so it is not. The real part of the symbol, read in the real coordinates, is $\sum_j s_j\zeta_j^2$ with $s_j = +1$ on the coordinate vectors $e_\mu$ and $s_j = -1$ on the vectors $ie_\mu$, and this is the real part of $\langle\cdot\rangle_{\natural}$; its inertias are $(1,1)$ on the centre and $(3,3)$ on the vector subspace, as in *Remarkable Subspaces under the General Quaternionic Algebra*.

**Corollary (ellipticity and the zero divisors).** $\Box_\Phi$ is elliptic exactly on the centre, the quaternion subspace and the anti-quaternion subspace — exactly the three of the remarkable subspaces that contain no zero divisor — and non-elliptic on the vector subspace, the Hermitian subspace and the anti-Hermitian subspace, whose N-null cones are non-empty. On the four real forms the criterion is the definiteness of $\langle\cdot\rangle_{\natural}$; on the two complex subspaces it is the vanishing of the complex symbol, which holds in one variable and fails in three. The three subspaces without a zero divisor are therefore also the three on which the second-order analysis is of elliptic type, though for two different reasons: definiteness of the norm on $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$, and the field property of the centre.

## Summary

The analysis on the remarkable subspaces is decided by two questions, which variables a function on the subspace depends on and which operator the algebra provides there, and the remarkable subspaces fall into two classes. The centre and the vector subspace are the two complex subspaces, of complex dimension $1$ and $3$; on them the coefficients are genuinely complex and the analysis is complex analysis, in one and in three variables, with the complex derivative $\partial/\partial Q_t$ and the complex Laplacian $\sum_\mu\partial^2/\partial Q_\mu^2$ as the operators. The quaternion subspace, the anti-quaternion subspace and the two Hermitian subspaces are the four real forms, of real dimension $4$; on them every coefficient is real or purely imaginary, the partial derivatives are ordinary real derivatives up to the factor $\pm i$, and the analysis is the real-variable analysis of *Biquaternion Analysis*, the gradient taking the form $\sum_\mu e_\mu\partial/\partial q_\mu$ on $\mathbb{B}_{H}$, $-i\sum_\mu e_\mu\partial/\partial q'_\mu$ on $\mathbb{B}_{iH}$, $e_t\partial/\partial q_t - i\sum_\mu \vec e_\mu\partial/\partial q'_\mu$ on $\mathbb{B}_{\Psi}$ and $-ie_t\partial/\partial q'_t + \sum_\mu \vec e_\mu\partial/\partial q_\mu$ on $\mathbb{B}_{\Phi}$.

On each real form the second-order operator is the operator of the norm, $\Box_\Phi = e_t \langle\partial\rangle_{\natural}$: its principal symbol is the norm $\langle\cdot\rangle_{\natural}$ of the subspace, so its type is read off the inertia of $\langle\cdot\rangle_{\natural}$, which is $(4,0)$, $(0,4)$, $(1,3)$ and $(3,1)$ on $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$. The operator is elliptic on the quaternion and the anti-quaternion subspaces, where the norm is definite, and of wave type on the two Hermitian subspaces, where it is indefinite; the N-null cones $q_t^2 = \sum_k (q'_k)^2$ and $(q'_t)^2 = \sum_k q_k^2$ are the sets on which the analysis degenerates, and their points are the zero divisors of the two subspaces. On the two complex subspaces the operator is the square of the complex derivative; it is elliptic on the centre and not elliptic on the vector subspace, where the complex N-null cone $\sum_k Q_k^2 = 0$ carries the pure zero divisors and $\vec e_x + i\vec e_y$ is a witness. The operator is therefore elliptic exactly on the centre, the quaternion subspace and the anti-quaternion subspace, which are exactly the three of the remarkable subspaces that contain no zero divisor.

The contour theory follows the same division: on the centre it is the classical one-dimensional theory of one complex variable, over a closed curve, and it is the only one of the remarkable subspaces on which the contour is one-dimensional; on the other five it is the theory of *Biquaternion Integration* over a three-dimensional boundary, in its Cauchy form on the quaternion subspace and its wave form on the two Hermitian subspaces. The operators themselves and the integral theory on a four-dimensional subspace are the business of *Biquaternion Analysis* and *Biquaternion Integration*; what is added here is the restriction to the remarkable subspaces, the operator of the norm and the elliptic dichotomy.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra |
| $\mathbb{B}_{C}, \mathbb{B}_{V}$ | the centre and the vector subspace, the two complex subspaces |
| $\mathbb{B}_{H}, \mathbb{B}_{iH}, \mathbb{B}_{\Psi}, \mathbb{B}_{\Phi}$ | the four real forms |
| $\tilde{Q} = \sum_\mu Q_\mu e_\mu$ | an element, with $Q_\mu = q_\mu + i q'_\mu$ |
| $\tilde\nabla_\Phi = \sum_\mu e_\mu\,\partial/\partial Q_\mu$ | the gradient, the Cauchy–Riemann operator of the algebra |
| $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = e_t(\partial^2/\partial Q_t^2 + \Delta_\Phi)$ | the second-order operator |
| $\Delta_4$ | the Laplacian in the four real coordinates of a real form |
| $\langle\cdot\rangle_{\natural}$, $\langle\partial\rangle_{\natural}$ | the norm, and the operator obtained from it |
| $\partial/\partial Q$ | $\partial/\partial q$ or $-i\,\partial/\partial q'$ on the real forms, the complex derivative on the complex subspaces |

## Further Reading

- [Biquaternion Analysis](biquaternion-analysis.html), for the gradient, the d'Alembertian and the operators on a four-dimensional subspace
- [Biquaternion Integration](biquaternion-integration.html), for the Cauchy integral formula, its consequences and the fundamental solutions on the quaternion subspace
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html) and [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the remarkable subspaces themselves and for the N-null elements on which the analysis degenerates
- [Quaternion Analysis](quaternion-analysis.html), for the real quaternion case of the same operators
- R. Fueter, "Die Funktionentheorie der Differentialgleichungen $\Delta_\Phi u = 0$ und $\Delta_\Phi\Delta_\Phi u = 0$ mit vier reellen Variablen", *Commentarii Mathematici Helvetici* **7** (1934–35) 307–330, for the quaternion-valued analysis of four real variables.
- F. Brackx, R. Delanghe and F. Sommen, *Clifford Analysis* (Pitman, 1982), for the general Clifford setting of the same first- and second-order operators.
