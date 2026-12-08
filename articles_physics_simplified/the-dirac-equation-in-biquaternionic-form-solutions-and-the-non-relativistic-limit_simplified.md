# __The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit (simplified)__

----> <a href="../articles_physics/the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On one element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ of $\mathbb{B}$, the equation $\mathcal{D}(\tilde{\mathcal P})\tilde\Xi=2\pi\nu_m\tilde\Xi$ — with $\mathcal{D}$ an action of two right multiplications and three left ones — has explicit plane-wave solutions in two branches, a twisted Dirac pairing that normalizes them to $\pm2m$, bilinears whose vector part is the conserved current, and a non-relativistic limit that eliminates the small part and yields the Pauli equation with $g=2$.

**Symbols:** $\mathcal{D}(\tilde{\mathcal P})\tilde Q=iE\tilde Q\vec e_x-\sum_\imath ip_\imath\vec e_\imath\tilde Q\vec e_y$ for the wave element $\tilde{\mathcal P}=iEe_t+p_1\vec e_x+p_2\vec e_y+p_3\vec e_z$; $\langle\tilde\Xi,\tilde\Xi\rangle_{\mathrm D}=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\,i\vec e_x)$ the twisted pairing, conjugate-linear in the first argument; $\vec u_p=\vec p/|\vec p|$; $\mathcal H(\tilde Q)=i\vec u_p\tilde Q$ the helicity; $\tilde\zeta_{R\pm}$, $\tilde\zeta_{L\pm}$ normalized spin elements; $\tilde w_\pm$, $\tilde v_\pm$ the positive- and negative-frequency amplitudes with $a_\pm^2=E\pm|\vec p|$ and $b_\pm^2=E\mp|\vec p|$; $\mathcal O$ the odd part of $\mathcal D$; $ϙ$ the charge; $g$ the $g$-factor.

## The Load-Bearing Ideas

### 1. The action, its square, and the exchange of values

$\mathcal D$ has two properties, each a computation of products: it squares to the mass shell, $\mathcal{D}(\tilde{\mathcal P})^2\tilde Q=(E^2-\vec p^2)\tilde Q$ (the first term squared gives $+E^2\tilde Q$ since $\vec e_x^2=-e_t$ and the two factors of $i$ give $-1$; the spatial part squared gives $-\vec p^2\tilde Q$); and it exchanges the two values, since its two right multiplications are by $\vec e_x$ and $\vec e_y$, each of which exchanges them, while the left multiplications keep the value.

Read on the two values the equation is the pair $\mathcal D\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $\mathcal D\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, each line one equation inside one value. The action rather than the gradient is used because at fixed momentum the gradient is one fixed left multiplier, whereas the action is written with products and units only: two right multiplications and three left ones, and no object other than $\tilde Q$, the invertibles and the numbers $E$ and $\vec p$.

The Dirac pairing $\langle\tilde\Xi,\tilde\Xi\rangle_{\mathrm D}=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\,i\vec e_x)$ is conjugate-linear in the first argument, linear in the second, and real on the diagonal; the twist on the right by the timelike unit is what makes it pair the two values.

### 2. Plane-wave solutions: helicity, the two branches, and the spin sums

For $|\vec p|\neq0$, $\mathcal H(\tilde Q)=i\vec u_p\tilde Q$ commutes with $\mathcal D$ — left multiplications commute with one another and with right multiplications — so it carries solutions into solutions; it squares to the identity and has the two values $\pm1$. With $\mathcal H\tilde\zeta_{R\pm}=\pm\tilde\zeta_{R\pm}$, $2\,\mathrm{Sc}(\tilde\zeta_{R\pm}^{*}\tilde\zeta_{R\pm})=1$ and $\tilde\zeta_{L\pm}=\frac{1}{E\mp|\vec p|}\mathcal D\tilde\zeta_{R\pm}$, the laws are $\mathcal D\tilde\zeta_{R\pm}=(E\mp|\vec p|)\tilde\zeta_{L\pm}$ and $\mathcal D\tilde\zeta_{L\pm}=(E\pm|\vec p|)\tilde\zeta_{R\pm}$.

Positive branch: $\tilde w_\pm=a_\pm\tilde\zeta_{R\pm}+b_\pm\tilde\zeta_{L\pm}$ with $a_\pm^2=E\pm|\vec p|$ and $b_\pm^2=E\mp|\vec p|$, and $\mathcal D\tilde w_\pm=m\tilde w_\pm$, because on the $L$ part the action returns $a_\pm b_\pm^2\tilde\zeta_{L\pm}$, which is $mb_\pm\tilde\zeta_{L\pm}$ since $a_\pm b_\pm=m$. Negative branch: $\tilde v_\pm=a_\pm\tilde\zeta_{R\pm}-b_\pm\tilde\zeta_{L\pm}$ with $\mathcal D\tilde v_\pm=-m\tilde v_\pm$; the relative minus sign is the standard one and it makes $\langle\tilde v,\tilde v\rangle_{\mathrm D}$ negative. The fields are these amplitudes times the phase $\exp(\mp i\theta_{\mathrm{pwp}})$ with $\theta_{\mathrm{pwp}}=2\pi Er_t^{\prime}-\vec p\cdot\vec r $, both with $E=+\sqrt{\vec p^{2}+m^{2}}$: the negative-frequency solution is the same construction with the opposite phase, not a different object.

At rest $\vec p=0$, $E=m$ and $\vec u_p$ is undefined, so the label is carried by any two orthonormal elements of the $R$ value. The ratio of the two parts in the split by the timelike unit is $\frac{\|\tilde\Xi_R\|}{\|\tilde\Xi_L\|}=\sqrt{\frac{E+m}{E-m}}$ for a normalized positive-frequency solution. The spin sums close: $\sum_\pm\tilde w_\pm\langle\tilde w_\pm,\cdot\rangle_{\mathrm D}=\mathcal D(\tilde{\mathcal P})+m$ and $\sum_\pm\tilde v_\pm\langle\tilde v_\pm,\cdot\rangle_{\mathrm D}=\mathcal D(\tilde{\mathcal P})-m$, each an element times a scalar.

### 3. Orthogonality and normalization

| quantity | value |
|---|---|
| $\langle\tilde w_\pm,\tilde w_{\pm'}\rangle_{\mathrm D}$ | $2m\,\delta_{\pm\pm'}$ |
| $\langle\tilde v_\pm,\tilde v_{\pm'}\rangle_{\mathrm D}$ | $-2m\,\delta_{\pm\pm'}$ |
| $\langle\tilde w_\pm,\tilde v_{\pm'}\rangle_{\mathrm D}$ | $0$ |
| $2\,\mathrm{Sc}(\tilde w_\pm^{*}\tilde w_{\pm'})$ | $2E\,\delta_{\pm\pm'}$ |
| $2\,\mathrm{Sc}(\tilde v_\pm^{*}\tilde v_{\pm'})$ | $2E\,\delta_{\pm\pm'}$ |

The minus sign of the negative branch is the standard sign, and the vanishing of the cross terms at equal momentum is the statement that the two branches are orthogonal under the twisted pairing. Three normalization conventions are in common use — $\langle\tilde w,\tilde w\rangle_{\mathrm D}=2m$, $\langle\tilde w,\tilde w\rangle_{\mathrm D}=1$ and $2\,\mathrm{Sc}(\tilde w^{*}\tilde w)=1$ — and they differ by momentum-dependent factors. The conserved current is the vector bilinear, $j_0=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ and $j_\imath=2\,\mathrm{Sc}(\tilde\Xi^{*}\vec e_\imath\tilde\Xi\vec e_z)$.

### 4. The bilinears

The scalar is $S=\langle\tilde\Xi,\tilde\Xi\rangle_{\mathrm D}=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\,i\vec e_x)$ and the pseudoscalar is $P=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\,\vec e_y)$; $S$ is real and $P$ purely imaginary, so the pseudoscalar is $iP$ with an explicit factor of $i$. Both are blind to a single value: $S$ pairs the two values, so a field of one value has no scalar and no Dirac mass, and $P$ vanishes for a helicity eigenstate.

On a normalized positive-frequency solution $j_0=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=2E$ — positive, a sum of squared moduli of the four coefficients — and $j_\imath=2\,\mathrm{Sc}(\tilde\Xi^{*}\vec e_\imath\tilde\Xi\vec e_z)=2p_\imath$, real and equal to twice the momentum. There is a second bilinear of a different kind, the spin state of one part: with $\vec u$ a unit vector, $\tilde\rho=\frac12(e_t+i\vec u)$ is Hermitian with $\tilde\rho^2=\tilde\rho$ and $2\,\mathrm{Sc}\,\tilde\rho=1$, and $2\,\mathrm{Sc}(\tilde\rho\,i\vec e_\imath)=u_\imath$ reads its Bloch vector back. The axial and tensor families are one product deeper and are not used here; the vector bilinear's split into convection and spin parts is the Gordon decomposition, treated elsewhere.

### 5. The non-relativistic limit: elimination, Pauli, $g=2$

The unit that separates rest energy from kinetic part is $\vec e_x$: right multiplication by $i\vec e_x$ takes the two values $\pm1$, and the field splits into a large and a small part. $\mathcal D$ is not of one value under that unit — its first term is that same right multiplication, so it keeps the value, while its spatial part reverses it — hence $\mathcal D\tilde Q=Ei\tilde Q\vec e_x+\mathcal O(\tilde Q)$ with $\mathcal O(\tilde Q)=-i\sum_\imath p_\imath\vec e_\imath\tilde Q\vec e_y$ odd, $i(\mathcal O\tilde Q)\vec e_x=-\mathcal O(i\tilde Q\vec e_x)$, carrying the large part onto the small one and back.

With minimal coupling $E\to E-ϙΞ$ and $p_\imath\to\pi_\imath=p_\imath-ϙA_\imath$ ($A_\imath=(Ξ,-\vec A)$), the two lines are $(E-ϙΞ-m)\tilde\Xi=-\mathcal O\tilde\Xi$ and $(E-ϙΞ+m)\tilde\Xi=\mathcal O\tilde\Xi$; the second gives the small part from the large one, $\tilde\Xi=\frac{1}{E-ϙΞ+m}\mathcal O\tilde\Xi\approx\frac{1}{2m}\mathcal O\tilde\Xi$, the approximation being the one in which kinetic energy and potential are small against the rest energy — and it is the only step of the limit that discards anything.

Substituting back eliminates the small part: $(E-ϙΞ-m)\tilde\Xi=-\frac{1}{2m}\mathcal O^2\tilde\Xi$. Evaluating $\mathcal O^2$ on a large part, the sum over the two indices symmetrizes, the symmetric part giving the kinetic square and the antisymmetric part the magnetic term: $\mathcal O^2\tilde\Xi=-\vec\pi^2\tilde\Xi+iϙ\vec B\tilde\Xi$ with $\vec B=\vec\nabla_\Phi\times\vec A$. With $E\to i\frac{1}{2\pi}\partial/\partial r_t^{\prime}$ and the rest energy factored out by $\tilde\Xi=e^{-ir_t^{\prime}/(1/\nu_m)}\tilde\Xi^{\prime}$, this is the Pauli equation $i\frac{1}{2\pi}\frac{\partial\tilde\Xi^{\prime}}{\partial r_t^{\prime}}=[\frac{(\vec p-q\vec A)^2}{2m}+ϙΞ-\frac{ϙ}{4\pi m}i\vec B]\tilde\Xi^{\prime}$, whose first two terms are the ordinary non-relativistic Hamiltonian and whose third is the spin–magnetic coupling, the unknown being one element of two complex dimensions.

The $g$-factor: writing the spin term as $-\vec\mu\cdot\vec B$ and comparing with $\vec\mu=g\frac{ϙ}{2m}\vec S$, with $\vec S=\frac{1}{4\pi}i\vec e_\imath$ per component and $\vec\mu\cdot\vec B=\frac{ϙ}{m}\vec S\cdot\vec B=\frac{ϙ}{4\pi m}i\vec B$, identifies $g=2$. The factor is not put in by hand: it is the coefficient $1/2m$ that the elimination produced.

### 6. The massless case: Weyl equations and the helicity–chirality lock

Setting $m=0$ decouples the values into $\mathcal D\tilde\Xi_R=0$ and $\mathcal D\tilde\Xi_L=0$, each of one value and each with a one-dimensional solution space at fixed momentum: the first solved by $\tilde\zeta_{R+}$, the helicity $+1$ element of the $R$ value, the second by $\tilde\zeta_{L-}$, the helicity $-1$ element of the $L$ value. The first carries a single value — no part of the other value appears in it, which is what "chirality is conserved at $m=0$" states. The locking of chirality to helicity is that counting: one solution per value, of opposite helicity. The mass term is the only term relating the two parts and the reason the locking fails at $m\neq0$.

## The Explicit Solutions of the Biquaternionic Dirac Equation

#### 1. Massless plane waves: the polarization is annihilated by the wave biquaternion

$\tilde\Xi(\tilde R_\Phi)=\tilde\Xi_0\exp(i\,\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural}))=\tilde\Xi_0\exp(i(2\pi\vec\nu_\Phi\cdot\vec r-2\pi\nu_t^{\prime}r_t^{\prime}))$ solves the massless member written $R$, because $\tilde\nabla_\Phi\tilde\Xi=2\pi i\tilde\Upsilon_\Phi\tilde\Xi$ and the equation $\tilde\nabla_\Phi\tilde\Xi=0$ becomes $\tilde\Upsilon_\Phi\tilde\Xi_0=0$.

Nonzero solutions exist only when $\tilde\Upsilon_\Phi$ is a zero divisor, that is null: $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=\tilde P_\Phi\tilde P_\Phi^{\natural}/(h^2/4\pi^2)=0$ — the light cone. The kernel has complex dimension two, and the basis operator acts on it with the two eigenvalues $+1$ and $-1$, one state each.

### 2. Massive plane waves: the shell condition

The same single central-phase wave with $\tilde\Xi_0=\tilde\Xi_0^L+\tilde\Xi_0^R$ solves the pair, the gradient acting as left multiplication by $2\pi i\tilde\Upsilon_\Phi$ and its conjugate by $2\pi i\tilde\Upsilon_\Phi^{\natural}$, so $2\pi i\tilde\Upsilon_\Phi\tilde\Xi_0^R=2\pi\nu_m\tilde\Xi_0^L$ and $2\pi i\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_0^L=2\pi\nu_m\tilde\Xi_0^R$.

Eliminating $\tilde\Xi_0^L$ gives $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_0^R=-\nu_m^2\tilde\Xi_0^R$, so a nonzero solution requires $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^2$, that is $-\nu_t^{\prime2}+\|\vec\nu_\Phi\|^2=-\nu_m^2$, the standard relation $\nu_t^{\prime2}=\|\vec\nu_\Phi\|^2+\nu_m^2$ with $E=\frac{1}{2\pi}\,2\pi\nu_t^{\prime}$.

### 3. The field as the shifted gradient of a scalar potential

With the shifted gradient $\tilde\nabla_\Phi+\kappa$, $(\tilde\nabla_\Phi+\kappa)((\tilde\nabla_\Phi)^{\natural}+\kappa)=\Box_\Phi-2i\kappa e_t\partial/\partial r_t^{\prime}+\kappa^2$, because the spatial parts cancel in the sum $\tilde\nabla_\Phi+(\tilde\nabla_\Phi)^{\natural}=-2ie_t\partial/\partial r_t^{\prime}$. So a scalar solution of that operator produces a field of the algebra: $(\Box_\Phi-2i\kappa e_t\partial/\partial r_t^{\prime}+\kappa^2)u=0$ implies $(\tilde\nabla_\Phi+\kappa)(((\tilde\nabla_\Phi)^{\natural}+\kappa)u)=0$ — one element built from another by differentiation, with no column and no second carrier. At $\kappa=0$ this is the completion $\tilde\Xi\mapsto(\tilde\nabla_\Phi)^{\natural}\tilde\Xi$.

Why the elementary field is null: for the plane-wave potential $\xi_{\mathrm{scl}}=\exp(-i\theta_{\mathrm{pwp}})$ the field is $((\tilde\nabla_\Phi)^{\natural}+\kappa)\xi_{\mathrm{scl}}=((\kappa-\omega)e_t-2\pi i\nu_x\vec e_x-2\pi i\nu_y\vec e_y-2\pi i\nu_z\vec e_z)\xi_{\mathrm{scl}}$, whose quaternion norm is the shifted symbol $(\omega-\kappa)^2-\|2\pi\vec\nu_\Phi\|^2$. The norm vanishes exactly when the potential solves the shifted scalar equation, so the field is a zero divisor on the shifted cone, as the massless plane-wave fields are on the light cone.

The completion is exhaustive and the mass takes the place of the shift: in the massive pair $\tilde\Xi_L=\frac{1}{\nu_m}\tilde\nabla_\Phi\tilde\Xi_R$ and $\tilde\Xi_R=\frac{1}{\nu_m}(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L$, so a free Dirac field carries nothing that one part does not already carry, and the consistency of the pair is the Klein–Gordon equation $\Box_\Phi\tilde\Xi_R=4\pi^2\nu_m^2\tilde\Xi_R$.

The potential is defined only up to a constrained shift: $u\mapsto((\tilde\nabla_\Phi)^{\natural}+\kappa)u$ is not injective, since any $u'$ with $((\tilde\nabla_\Phi)^{\natural}+\kappa)u'=0$ leaves the field unchanged, and such $u'$ come from the scalars — every $u\mapsto u+(\tilde\nabla_\Phi+\kappa)\zeta$ with $(\Box_\Phi-2i\kappa e_t\partial/\partial r_t^{\prime}+\kappa^2)\zeta=0$ leaves the field unchanged, checked on both branches of the shifted cone. The phase function is constrained by the scalar equation, which separates this freedom from a local phase: no arbitrary function, no connection, no curvature.

### 4. Spherical and cylindrical solutions by completion

Spherical solutions are built by the completion of scalar harmonic functions, but the construction is more involved than for Maxwell, because $\tilde\nabla_\Phi^2=\partial^2/\partial R_t^2-\Delta_\Phi+2\frac{\partial}{\partial R_t}\vec\nabla_\Phi$ has a non-vanishing first-order cross term, so $\tilde\nabla_\Phi^2\neq\Box_\Phi$. It is the conjugate gradient that squares to the d'Alembertian, $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Box_\Phi$, so the completion operator is $(\tilde\nabla_\Phi)^{\natural}$: if $\Box_\Phi\tilde\Xi=0$ then $\tilde\nabla_\Phi((\tilde\nabla_\Phi)^{\natural}\tilde\Xi)=\Box_\Phi\tilde\Xi=0$, a solution of the massless equation. Hence the massless spherical solutions are the completed spherical harmonics and form a basis of the solution space; the massive case combines the completed harmonics with the mass shell. The spherical solutions describe the angular-momentum states of a relativistic fermion, with $(n,\ell,m)$ the radial, orbital and magnetic quantum numbers; the cylindrical ones are constructed the same way from cylindrical harmonics and describe waveguide modes, with the transverse-electric and transverse-magnetic modes corresponding to the two spin states.

## The Degenerate Solutions of the Biquaternionic Dirac Equation

#### 1. Three things are called $L$ and $R$, and only one belongs in the pair

The three are the operator label, the decomposition by a declared unit, and the pair's two components; the third cannot be the second, and the reason is one associativity step. Let $u$ be a scalar-free element with $u^2=-e_t$ and let the two parts be definite values under it, $R_u\tilde\Xi_L=i\tilde\Xi_L$ and $R_u\tilde\Xi_R=-i\tilde\Xi_R$; then for $\nu_m\neq0$ the pair holds only for $\tilde\Xi_L=\tilde\Xi_R=0$, because left multiplication keeps a value — if $\tilde Xu=-i\tilde X$ then $(\tilde A\tilde X)u=\tilde A(\tilde Xu)=-i\tilde A\tilde X$ — and the gradient multiplies on the left.

The corollary is the useful form: inserting the $u$-split into the pair returns the zero field, for every $u$ and for either assignment of signs, so the $u$-split is not a parametrisation of the pair's two components. A check: the momentum-space system with the $u$-split substituted becomes four complex equations on the single unknown $\tilde\Xi_0$, with solution space of complex dimension zero, and five candidate splits return the same answer. Where the declared unit does work is the two-sided form, $-(\tilde\nabla_\Phi)^{\natural}F-i\bar F\vec e_zk_m=0$, whose mass term multiplies on the right and conjugates the coefficient, and the conjugation reverses the value. The letters below are the pair's components: no unit is declared and no value is tested except in a counterexample.

### 2. Massive plane waves: the field is free, the split is fixed

For $\tilde\Xi=\tilde\Xi_0\exp(i\theta_{\mathrm{pwp}})$ the gradient acts as left multiplication by $2\pi i\tilde\Upsilon_\Phi$, so $2\pi i\tilde\Upsilon_\Phi\tilde\Xi_{0,R}=2\pi\nu_m\tilde\Xi_{0,L}$ and $2\pi i\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_{0,L}=2\pi\nu_m\tilde\Xi_{0,R}$, and eliminating one component gives the mass shell $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^2$.

With $A=e_t+\frac{i}{2\pi\nu_m}\tilde\Upsilon_\Phi$ and $N(A)\neq0$, the solutions are exactly $\tilde\Xi_{0,R}=\tilde X$, $\tilde\Xi_{0,L}=\frac{i}{2\pi\nu_m}\tilde\Upsilon_\Phi\tilde X$ for $\tilde X\in\mathbb{B}$, with $\tilde\Xi_0=A\tilde X$, and $\tilde X\mapsto\tilde\Xi_0$ is a bijection. So every element of the algebra is the polarization of exactly one massive plane-wave solution: the pair constrains the split completely and the field not at all, which is the opposite of the natural guess that a degenerate polarization is a special solution.

With $\gamma=\nu_t^{\prime}/\nu_m$ the norm of the factor is $N(A)=2(1-\gamma)$, since $A=(1-\gamma)e_t+i\vec\nu_\Phi/\nu_m$ and the norm is the sum of the squares; multiplicativity then gives $N(\tilde\Xi_0)=2(1-\gamma)N(\tilde\Xi_{0,R})$. So a massive plane wave is degenerate exactly when its right component is, and, since $\gamma\neq1$, exactly when its polarization is a zero divisor: the equation neither selects nor forbids the degenerate solutions, it transports the cone. The polarization is eight real parameters and the cone is six, so the degenerate polarizations are of real codimension two inside the free field.

At rest the branches are $\nu_t^{\prime}=\pm\nu_m$ and $\gamma=\pm1$: the factor is $0$ on $+\nu_m$ and $2e_t$ on $-\nu_m$. On the first branch the polarization vanishes although its two components are separately non-zero and opposite, $\tilde\Xi_{0,L}=-\tilde\Xi_{0,R}$ — an asymmetry of the pair's sign convention, not of the physics, and exactly where the hypothesis $N(A)\neq0$ fails.

### 3. The two sectors of the cone

| | $\Sigma_{01}$ | $\Sigma_{00}$ |
|---|---|---|
| algebraic condition | $\tilde\Xi^2=\eta\tilde\Xi$, $\eta\neq0$ | $\tilde\Xi^2=0$, $\tilde\Xi\neq0$ |
| trace, $2Q_t$ | $\eta\neq0$ | $0$ |
| spectrum | $\{\eta,0\}$, distinct | $\{0\}$ |
| minimal polynomial | $X(X-\eta)$, squarefree | $X^2$ |
| components | $Q_x^2+Q_y^2+Q_z^2=-Q_t^2$, $Q_t\neq0$ | $Q_t=0$, $Q_x^2+Q_y^2+Q_z^2=0$ |
| matrix model | rank one, non-zero trace | rank one, zero trace |
| image against kernel of $L_{\tilde\Xi}$ | complementary | equal |
| what survives | a plane and a weight $\eta$ | a plane and no weight |
| real parameters | six | four |
| polar word | absent | absent |
| reading | a ray with a direction and a weight | a null direction with neither |

$\Sigma_{01}$ is a scaled projection — it selects a plane, scales it, and kills a transversal plane — and in components $\tilde\Xi=Q_t(e_t+\vec Z)=2Q_t\tilde\Pi_{\mathrm{id}}$ with $\tilde\Pi_{\mathrm{id}}=\frac12(e_t+\vec Z)$ and $\langle\vec Z\rangle_\natural=-1$, that is $\vec Z^2=e_t$. $\Sigma_{00}$ is a shift: it maps the algebra onto the plane it kills and annihilates its own output. There is no third sector: the two are the two ways for a quadratic to degenerate off the apex — two distinct roots with one of them zero, and a double root at zero — while the other two patterns belong to $N\neq0$, where the polar word exists.

The example with $2\pi\nu_m=1$ and $2\pi\vec\nu_\Phi=\sqrt3\vec e_z$, so $2\pi\nu_t^{\prime}=2$, $\gamma=2$ and $N(A)=-2$: with $\tilde\Xi_0=\tilde\Pi_{\mathrm{id}}=\frac12(e_t+i\vec e_z)$ and $A^{-1}=\frac12(e_t+i\sqrt3\vec e_z)$, the split is $\tilde\Xi_{0,R}=\frac{1+\sqrt3}{4}(e_t+i\vec e_z)$ and $\tilde\Xi_{0,L}=\frac{1-\sqrt3}{4}(e_t+i\vec e_z)$, both real multiples of the same idempotent, both of vanishing norm and both in $\Sigma_{01}$ with weights $\eta_R=(1+\sqrt3)/2$ and $\eta_L=(1-\sqrt3)/2$. The parts do not leave the ideal, because $A^{-1}$ multiplies on the left, so both lie in the left ideal $\mathbb{B}\tilde\Xi_0$, a minimal left ideal of complex dimension two.

On the sector the word fails and the state does not: the scale of the polar word is read from the norm, $N=\varrho^2e^{2i\theta_{\mathrm{pha}}}$, so with $N=0$ there is no scale; the two numbers the word would call amplitude and phase are the modulus and argument of $\eta$, $|\eta|=2|Q_t|$ and $\arg\eta=\arg Q_t$, and the reading drops to the trace, which is linear, where the companion's density is quadratic. Physically a non-trivial idempotent is a ray: the Hermitian members $\tilde\Pi_{\mathrm{id}}(\pm\vec u)=\frac12(e_t\pm i\vec u)$ are pure states, and the massless momentum itself sits in the sector, $i\kappa e_t+\kappa\vec n=2i\kappa\tilde\Pi_{\mathrm{id}}(-\vec n)$. The sector keeps a direction and a weight and has no frame, which is what makes it the sector of a ray and not of a transformation.

### 4. The massless case is degenerate by construction

At $\nu_m=0$ each line reduces to a kernel condition, $\tilde\Upsilon_\Phi\tilde\Xi_{0,R}=0$ and $\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_{0,L}=0$, and a non-zero solution requires $\tilde\Upsilon_\Phi$ to be null, $\nu_t^{\prime2}=\vec\nu_\Phi^2$, when each kernel has complex dimension two. Every non-zero solution of either one-sided equation is degenerate, because a non-zero element annihilated by a non-zero element is a zero divisor and the zero divisors are the elements of vanishing norm. This is the sharp difference from the massive case: for $m\neq0$ degeneracy is a codimension-two condition on a free polarization; for $m=0$ a one-sided solution is degenerate identically, at every momentum and every amplitude.

For $\tilde\Upsilon_\Phi=ike_t+k\vec e_z$, null for every $k$, the left kernel is spanned by $e_t+i\vec e_z\in\Sigma_{01}$ and $\vec e_x+i\vec e_y\in\Sigma_{00}$ — one ray of each sector — and a general element $a(e_t+i\vec e_z)+b(\vec e_x+i\vec e_y)$ has $Q_t=a$, so the sector is decided by the coefficient of the first line. The kernel is a right ideal of complex dimension two, a column in the matrix model, so a one-sided massless field is a point of a fixed ideal.

A two-sided massless field carries one component from each kernel, and the sum is generically invertible: taking $\vec e_y-i\vec e_x$ from one kernel and $\vec e_y+i\vec e_x$ from the other gives a sum off the cone. So masslessness does not put the field on the cone: the two parts are degenerate and their sum is not, and the field's norm is carried by their interference — the cross term the polar companion records as the mass of a sum. The lesson: for $m=0$ *degenerate solution* is the definition of a one-sided field, while for $m\neq0$ it is a condition on the polarization, of real codimension two, which the equation transports but does not impose.

### 5. What degeneracy is not

It is not a zero field: $N=0$ says nothing about the size, and the definite norm $\langle\tilde Q\rangle_*=|Q_t|^2+|\vec Q|^2$ is $2$ for the nilpotent $\vec e_x+i\vec e_y$. It is not a failure of the equation: the pair still holds, the current is still the bilinear of the field and the spin is still a bilinear, because each is an expression in the element and needs no word — what is lost is the reading in the word's coordinates. It is not a condition the mass imposes: for a massive plane wave degeneracy is a free choice of polarization, for a massless one-sided field it is forced. And it is not a single condition on the four components: the norm is one complex equation, two real equations on eight real numbers, so what vanishes is the determinant, not a chosen component.

## Five-Sentence Summary

1. The action $\mathcal D$ squares to $E^2-\vec p^2$ and exchanges the two values, and the twisted pairing reads those values against each other.
2. Helicity commutes with $\mathcal D$, so the plane waves come in two branches built from normalized spin elements, with amplitudes $a_\pm^2=E\pm|\vec p|$ and $b_\pm^2=E\mp|\vec p|$.
3. The pairing normalizes the positive branch to $+2m$, the negative to $-2m$, with zero cross terms, and the spin sums close to $\mathcal D\pm m$.
4. The bilinears give a real scalar, a purely imaginary pseudoscalar, the current $j_0=2E$ with $j_\imath=2p_\imath$, and the pure spin state $\tilde\rho$.
5. Eliminating the small part in the non-relativistic limit yields the Pauli equation and $g=2$ as the coefficient $1/2m$ the elimination produced, while at $m=0$ the values decouple into two Weyl equations of opposite helicity.

## One-Sentence Version

The biquaternionic Dirac equation is solved explicitly by two plane-wave branches normalized to $\pm2m$ under a twisted pairing, its vector bilinear is the conserved current, and its non-relativistic elimination gives the Pauli equation with $g=2$ from the mass term alone.

## What This Simplification Omits

- The introductions to the field and the pairing, the spin-label discussion beyond the helicity computation, the Gordon decomposition and the axial/tensor families, the transition to the legacy Pauli gamma formulation, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the action's two properties with their computations; the pair reading and the reason for the action over the gradient; the pairing and its twist; the helicity definition, commutation, square and the four laws; both branches with the amplitudes and the $a_\pm b_\pm=m$ step; the relative minus sign and its consequence; the phases with $\theta_{\mathrm{pwp}}$ and the single $E$; the rest-frame degeneracy of $\vec u_p$; the amplitude ratio; the two spin sums; the five-row orthogonality table; the three normalization conventions; the current's definition; $S$ and $P$ with their reality and single-value blindness; $j_0=2E$ and $j_\imath=2p_\imath$; the pure spin state with its Bloch vector; the $\vec e_x$ split and the odd part $\mathcal O$; minimal coupling and the small-part elimination with its one approximation; the $(E-ϙΞ-m)$ equation; $\mathcal O^2=-\\vec\pi^2+iϙ\vec B$ with the symmetric/antisymmetric split; the boxed Pauli equation; the $g=2$ identification and its non-hand-inserted character; and the massless decoupling with the one-dimensional kernels and the helicity–chirality lock.
