# __The Covariant Derivative and Connection in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The covariant derivative $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_{\Phi}+i\kappa\tilde A_{\Phi}$ is a first-order differential operator and a derivation whose difference from the ordinary gradient *is* the connection, and covariance does not merely hold for it but determines it — the transformation law $\tilde A_{\Phi,2}=\tilde A_{\Phi}-\tilde\nabla_{\Phi}\Gamma$ is forced — so the connection has no invariant local value, only its curvature obstructs removing it on a neighbourhood, and the covariant square splits exactly into a covariant d'Alembertian plus $i\kappa\tilde F$.

## The Load-Bearing Ideas

### 1. The derivative is an operator, not an element

With $\tilde A_{\Phi}=\sum_{\imath}A_{\imath}e_{\imath}$ and abelian (complex-scalar) coefficients,

$$
\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_{\Phi}+i\kappa\tilde A_{\Phi}=\sum_{\imath\in\{t,x,y,z\}}e_{\imath}\Bigl(\frac{\partial}{\partial R_{\imath}}+i\kappa A_{\imath}\Bigr)=:\sum_{\imath}e_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath},
$$

a first-order differential operator and not an element of $\mathbb{B}$; it is a derivation on the algebra of fields, and the connection is precisely the difference between $\tilde\nabla_{\mathrm{gco},\Phi}$ and $\tilde\nabla_{\Phi}$, since $[\tilde\nabla_{\mathrm{gco},\Phi,\imath},f]=\partial f/\partial R_{\imath}$ for a scalar function $f$. The coupling $\kappa$ is real, so the derivative reads $\tilde\nabla_{\Phi}+i\kappa\tilde A_{\Phi}$; the relation of $\kappa$ to a charge is fixed where the action quantum is declared, not here. The article adds no derivative letter of its own: every derivative is the gradient, its quaternion conjugate, the d'Alembertian, the Laplacian, or the covariant derivative built on them and its conjugate.

### 2. Covariance forces the connection

Suppose only that the field transforms as $\tilde\Xi\mapsto\digamma_{\mathrm{cph}}\tilde\Xi$ and that a derivative $\tilde\nabla_{\Phi}+\Omega_{2}$ (with $\Omega_{2}$ multiplication by an element) is required to be covariant for all $\tilde\Xi$. Expanding with the Leibniz rule and comparing leaves $\Omega_{2}\digamma_{\mathrm{cph}}=\digamma_{\mathrm{cph}}\Omega-\tilde\nabla_{\Phi}\digamma_{\mathrm{cph}}$, that is

$$
\Omega_{2}=\digamma_{\mathrm{cph}}\Omega\digamma_{\mathrm{cph}}^{-1}-(\tilde\nabla_{\Phi}\digamma_{\mathrm{cph}})\digamma_{\mathrm{cph}}^{-1}=\Omega-(\tilde\nabla_{\Phi}\digamma_{\mathrm{cph}})\digamma_{\mathrm{cph}}^{-1},
$$

the second form needing centrality so that $\digamma_{\mathrm{cph}}$ passes through $\Omega$; with $\tilde\nabla_{\Phi}\digamma_{\mathrm{cph}}=i\kappa(\tilde\nabla_{\Phi}\Gamma)\digamma_{\mathrm{cph}}$ this is $\Omega_{2}=\Omega-i\kappa\tilde\nabla_{\Phi}\Gamma$, which with $\Omega=i\kappa\tilde A_{\Phi}$ is the inherited law — so the compensating field is not an assumption added to the theory: once the phase is localized, covariance leaves no freedom in the connection's transformation. Centrality is what makes the law *additive*: left and right multiplication by $\digamma_{\mathrm{cph}}$ agree, no conjugation appears, the group is abelian, and it is the centre's one complex dimension that supplies $\mathrm{U}(1)$. The forcing is stated within the left-action convention the minimal coupling produces; with a right action the same argument gives the mirror derivative, and a mixed insertion is not covariant at all — the left action being the natural one for the charged massive field, since the linear mass term passes the central phase through. A real $\Gamma$ keeps $\tilde A_{\Phi}$ in the material sector, since $\tilde\nabla_{\Phi}\Gamma$ has an imaginary scalar coefficient and real vector coefficients, exactly the membership condition of $\mathbb{B}_{\Phi}$; a complex $\Gamma$ would move the connection out. The chain rule's specialization to the exponential was checked by finite differences at a point not used to motivate it, and the algebraic form was checked exactly on random central phases in a truncated ring.

### 3. The connection is an orbit, and only curvature obstructs

The connection is not invariant: its entire orbit is $\{\tilde A_{\Phi}-\tilde\nabla_{\Phi}\Gamma\}$. Its scalar part $S=\mathrm{Sc}((\tilde\nabla_{\Phi})^{\natural}\tilde A_{\Phi})=\partial A_{t}/\partial R_{t}+\mathrm{div}\,\vec A$ transforms as $S_{2}=S-\Box_{\Phi}\Gamma$, so $S$ is a pure gradient quantity and the Lorenz condition $S=0$ is a choice, not a condition. Pure connections are flat: if $\tilde A_{\Phi}=\tilde\nabla_{\Phi}\Gamma$ then $\tilde F=\mathrm{Vect}((\tilde\nabla_{\Phi})^{\natural}\tilde\nabla_{\Phi}\Gamma)=0$, because $(\tilde\nabla_{\Phi})^{\natural}\tilde\nabla_{\Phi}\Gamma=\Box_{\Phi}\Gamma\,e_{t}$ is a pure scalar with no vector part (checked for complex as well as real $\Gamma$). A single point can always be made connection-free: given $\tilde A_{\Phi}$ and any $\tilde Q_{0}$, the affine function $\Gamma=-a\,r'_{t}+A_{x}(\tilde Q_{0})r_{x}+A_{y}(\tilde Q_{0})r_{y}+A_{z}(\tilde Q_{0})r_{z}$ with $a=-iA_{t}(\tilde Q_{0})=\xi(\tilde Q_{0})\in\mathbb{R}$ gives $\tilde A_{\Phi,2}(\tilde Q_{0})=0$ — and no factor of $c$ enters, since $R_{t}=ir'_{t}$ gives $\partial\Gamma/\partial R_{t}=ia=i\xi=A_{t}$, while writing $-icA_{t}$ would give $c\xi$ and leave the connection unremoved by that factor. So the connection has no invariant value at a point, and whatever invariant content it has must be built from derivatives; the curvature is the obstruction to doing this on a neighbourhood — $\tilde F=0$ means $F_{\imath\jmath}=0$, the Poincaré lemma supplies a local $\Gamma$ with $\tilde A_{\Phi}=\tilde\nabla_{\Phi}\Gamma$, and $\tilde F$ therefore measures exactly what cannot be removed by a local transformation (the lemma is invoked, not recomputed). The connection one-form $\sum_{\imath}A_{\imath}dx_{\imath}=-\xi\,dr'_{t}+\vec A\cdot d\vec r$ is a real quaternion — the time term real because $d(ir'_{t})=i\,dr'_{t}$ and $A_{t}=ia'_{t}$ give $i^{2}a'_{t}dr'_{t}$ — the same double spending of the $i$ that makes the charge density real; around a closed path its integral is invariant since $d\Gamma$ integrates to zero, and reading its exponential as a holonomy is interpretation, with the real-quaternion character recorded as an open question.

### 4. The covariant square splits into d'Alembertian plus curvature

With the quaternion conjugate of the operator, $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}:=(\tilde\nabla_{\Phi})^{\natural}+i\kappa\tilde A_{\Phi}^{\natural}$ — the basis conjugated, the central coefficients passing through — the exact identity is

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}=\sum_{\imath\in\{t,x,y,z\}}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}+i\kappa\tilde F,
$$

whose scalar part is the covariant d'Alembertian $\sum_{\imath}(\partial/\partial R_{\imath}+i\kappa A_{\imath})^{2}$ and whose vector part is the curvature; it was checked on random connections and random fields, constant and non-constant potentials, and reduces to $(\tilde\nabla_{\Phi})^{\natural}\tilde\nabla_{\Phi}=\Box_{\Phi}$ when $\tilde A_{\Phi}=0$. The diagonal terms give $e_{t}\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}$ because $e_{\imath}^{\natural}e_{\imath}=e_{t}$; for each off-diagonal pair the symmetric parts cancel and the antisymmetric parts sum to $i\kappa F_{\imath\jmath}e_{\imath}^{\natural}e_{\jmath}$, which is $i\kappa\tilde F$. A caution: the quaternion conjugate is *not* charge conjugation — $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}$ and the operator that would act on $\tilde\Xi^{*}$ differ by $\lambda(\tilde A_{\Phi}^{\natural}+\tilde A_{\Phi})=2\lambda\,ia'_{t}e_{t}$ with $\lambda:=i\kappa$, agreeing on the three spatial components and disagreeing on the time component alone, because $\lambda\tilde A_{\Phi}$ is fixed by $^{*}$ (the conjugation negates $\lambda$ and negates $\tilde A_{\Phi}$, and the two signs cancel) — so the algebra's own conjugation cannot flip a charge. Consequence: if $\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=0$ then the field satisfies the covariant wave equation $(\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2})\tilde\Xi+i\kappa\tilde F\tilde\Xi=0$; and a purely scalar field cannot satisfy $((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}-4\pi^{2}\nu_{m}^{2})\tilde\Xi=0$ in a region of nonzero curvature, since the second term is a pure vector — only the scalar projection acts on scalars, or the scalar must acquire vector components. The resemblance to "the square of a Dirac operator is a Laplacian plus curvature" is an interpretation, not a claim that this is the standard Dirac operator.

### 5. The action decides: the projection, and the operation it still needs

| factor on the conjugate field | what the functional is |
|---|---|
| same charge, $+\lambda A_{\imath}\xi^{*}$ | not real — under $^{*}$ the derivative flips sign at the time index (since $\partial/\partial R_{t}=-i\partial/\partial r'_{t}$) while $\lambda\tilde A_{\Phi}$ does not, so the factor is neither the conjugate of the other nor its negative |
| opposite charge, $-\lambda A_{\imath}\xi^{*}$ | real, $-\lvert D_{t}\xi\rvert^{2}+\sum_{\imath\in\{x,y,z\}}\lvert D_{\imath}\xi\rvert^{2}+m_{0}^{2}\lvert\xi\rvert^{2}$ with $D_{\imath}=\partial/\partial R_{\imath}+\lambda A_{\imath}$, $m_{0}=2\pi\nu_{m}$ — the standard gauged scalar Lagrangian, invariant because the conjugate field carries the inverse phase |

The opposite-charge functional's Euler–Lagrange equation, from one derivative and one integration by parts, is $(\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}-m_{0}^{2})\xi=0$ — the scalar projection, not the full square. Both displays were checked at a point with a non-constant potential: the opposite-charge functional is real to machine precision and equals the modulus form, while the same-charge one has a nonzero imaginary part there. What this settles: the framework's action never produces the inconsistent full-square equation for a scalar, because a scalar has no vector component for the curvature term to act on — $i\kappa\xi\tilde F$ is then not an equation the field must satisfy but the statement that a scalar is not an eigenfield of the covariant square, and the difference *is* the curvature. What it leaves is an operation rather than an equation: the conjugate factor needs the opposite charge, and $^{*}$ does not supply it, so a gauged scalar action here has to name a charge-conjugation insertion; whether the algebra supplies one as an involution — negating $\lambda\tilde A_{\Phi}$ while leaving $i$ alone — is open, and it is the same operation a charged antiparticle would require.

### 6. Why the mass couples two fields

A first-order equation on a single field does not close on a second-order equation for that field: writing $\tilde\nabla_{\Phi}\tilde\Xi=2\pi\nu_{m}\tilde\Xi$ and applying $(\tilde\nabla_{\Phi})^{\natural}$ gives $\Box_{\Phi}\tilde\Xi=m(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi$, an equation in two different objects, and nothing reduces it to $\Box_{\Phi}\tilde\Xi=4\pi^{2}\nu_{m}^{2}\tilde\Xi$, because $(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi=2\pi\nu_{m}\tilde\Xi$ is a second equation and not a consequence of the first. If both members were imposed on one field their difference would give $2\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\partial\tilde\Xi/\partial R_{\imath}=0$, so the field would not vary in space and the time equation would be exponential rather than oscillatory: no wave survives. Two fields close the system instead — the chiral pair $\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi_{R}=2\pi\nu_{m}\tilde\Xi_{L}$, $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\Xi_{L}=2\pi\nu_{m}\tilde\Xi_{R}$, both acting from the left, the second the first written on the conjugate field — and squaring gives $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi_{R}=4\pi^{2}\nu_{m}^{2}\tilde\Xi_{R}$, which is the boxed identity. And the bare square of the gradient is not $\Box_{\Phi}$: $\tilde\nabla_{\Phi}^{2}=\partial^{2}/\partial R_{t}^{2}-\Delta_{\Phi}+2\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\partial^{2}/\partial R_{t}\partial R_{\imath}$, which is $\Box_{\Phi}$ with the sign of $\Delta_{\Phi}$ reversed plus a vector part — checked with residual $0$ on random polynomial scalar functions — so writing $\tilde\nabla_{\Phi}^{2}=\Box_{\Phi}$ would be wrong by $2\Delta_{\Phi}$ in the scalar part and by that vector part.

### 7. A central connection multiplies no rate

A rate is a pairing of two parameters of the word. The connection enters as $\mathcal A^{\mathrm{gco}}=\mathcal A+\frac{2\pi i\varkappa}{h}A$, which in the time slot is a **central** imaginary — commuting with everything, it **cannot pair two parameters**. So the rate list is the free one and exactly **one object** changes: the velocity.

## What the Article Does Not Claim

- It does not claim the connection or the derivative is new: the transformation law, the covariance and the curvature identity are inherited from the minimal coupling article, which this one does not rederive, rename or correct.
- It does not claim the quaternion conjugate is charge conjugation: they differ on the time component, and $^{*}$ cannot flip a charge.
- It does not claim the bundle, parallel-transport and holonomy readings are forced: they are geometric interpretations of algebraic content.
- It does not claim the algebra supplies the charge-conjugation insertion the gauged action needs, nor the non-abelian reality and compactness conditions.
- It does not claim $\tilde\nabla_{\Phi}^{2}=\Box_{\Phi}$.

## Five-Sentence Summary

1. The covariant derivative is a first-order derivation whose difference from the gradient is the connection, and covariance forces its transformation law rather than merely permitting it.
2. Because the phase is central the law is additive, the group is the centre's $\mathrm{U}(1)$, and a real $\Gamma$ preserves the material sector.
3. The connection is an orbit with no invariant value at a point, pure connections are flat, and the curvature is exactly the obstruction to removing it on a neighbourhood.
4. The covariant square is the covariant d'Alembertian plus $i\kappa\tilde F$, so a massless solution obeys a wave equation with a curvature term and a scalar field is not an eigenfield of the square.
5. The gauged scalar action selects the scalar projection but requires the conjugate factor to carry the opposite charge, an insertion the algebra's conjugation does not supply.

## One-Sentence Version

Covariance forces the connection, whose only invariant content is its curvature, and the covariant square separates cleanly into a d'Alembertian and a curvature term — at the cost, for a gauged scalar action, of a charge-conjugation insertion the algebra does not provide.

## What This Simplification Omits

- The notation preamble, the component expansion of the derivative, the full derivation of the square's off-diagonal terms in expanded form, the section relating this connection to the gravitational connection, the "what the algebra supplies, transcribes and interprets" list, the open questions, the summary of notation, the summary, and the further reading.

Kept: the operator/derivation statement with the commutator identity and the $\kappa$ remark; the forcing computation with both forms of $\Omega_{2}$, the chain rule, the centrality, the left/right action remark, the reality of $\Gamma$ and the finite-difference and truncated-ring checks; the orbit, the $S_{2}$ law, the flatness, the point-wise removal with the $c$-free coefficient, the Poincaré step, the real-quaternion one-form and the holonomy note; the square identity with its derivation summary, the charge-conjugation caution with $2\lambda ia'_{t}e_{t}$, both consequences and the Dirac-operator interpretation; the two-functionals table with the equation, the machine-precision check and the charge-conjugation gap; and the chiral-pair closure argument with the bare square $\tilde\nabla_{\Phi}^{2}$.
