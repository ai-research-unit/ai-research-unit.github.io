# __Degenerate Solutions of the Biquaternionic Dirac Equation (simplified)__

----> <a href="../articles_physics/degenerate-solutions-of-the-biquaternionic-dirac-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Degeneracy — $N(\tilde\Xi)=0$, the vanishing of the quaternionic norm — is not excluded by the Dirac pair: for a massive plane wave every element of $\mathbb{B}$ is the polarization of exactly one solution and the pair fixes only the split, while at $\nu_m=0$ every non-zero one-sided solution is degenerate, the cone carries exactly two non-zero strata $\Sigma_{01}$ (a scaled projection) and $\Sigma_{00}$ (a nilpotent), and the polar word is absent on both.

**The potency names.** The lightlike solutions are the **scaled idempotents** of $\Sigma_{01}$, with coefficient $\alpha=2Q_t$, and the **nilpotents** of $\Sigma_{00}$.

**Symbols:** $N(\tilde Q)=\tilde Q\tilde Q^{\natural}$ the quaternionic norm, the determinant of the matrix model and multiplicative; $\tilde Q=Q_te_t+\vec Q$ with $B^2=Q_x^2+Q_y^2+Q_z^2$ and $N=Q_t^2+B^2$; $\nu_m=m$; $\tilde\Upsilon_\Phi=i\nu_t^{\prime}e_t+\vec\nu_\Phi$ the wave biquaternion; $\theta_{\mathrm{pwp}}$ the plane-wave angle; $A=e_t+\frac{i}{2\pi\nu_m}\tilde\Upsilon_\Phi$ the factor; $\gamma=\nu_t^{\prime}/\nu_m$; $\eta$ the non-zero eigenvalue of a $\Sigma_{01}$ element, $\eta=2Q_t$; $\tilde Q_{\mathrm{id}}$ the idempotent; $\langle\cdot\rangle_*$ the definite norm.

## The Load-Bearing Ideas

### 1. Three things are called $L$ and $R$, and only one belongs in the pair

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

$\Sigma_{01}$ is a scaled projection — it selects a plane, scales it, and kills a transversal plane — and in components $\tilde\Xi=Q_t(e_t+\vec Z)=2Q_t\tilde Q_{\mathrm{id}}$ with $\tilde Q_{\mathrm{id}}=\frac12(e_t+\vec Z)$ and $\langle\vec Z\rangle_\natural=-1$, that is $\vec Z^2=e_t$. $\Sigma_{00}$ is a shift: it maps the algebra onto the plane it kills and annihilates its own output. There is no third sector: the two are the two ways for a quadratic to degenerate off the apex — two distinct roots with one of them zero, and a double root at zero — while the other two patterns belong to $N\neq0$, where the polar word exists.

The example with $2\pi\nu_m=1$ and $2\pi\vec\nu_\Phi=\sqrt3\vec e_z$, so $2\pi\nu_t^{\prime}=2$, $\gamma=2$ and $N(A)=-2$: with $\tilde\Xi_0=\tilde Q_{\mathrm{id}}=\frac12(e_t+i\vec e_z)$ and $A^{-1}=\frac12(e_t+i\sqrt3\vec e_z)$, the split is $\tilde\Xi_{0,R}=\frac{1+\sqrt3}{4}(e_t+i\vec e_z)$ and $\tilde\Xi_{0,L}=\frac{1-\sqrt3}{4}(e_t+i\vec e_z)$, both real multiples of the same idempotent, both of vanishing norm and both in $\Sigma_{01}$ with weights $\eta_R=(1+\sqrt3)/2$ and $\eta_L=(1-\sqrt3)/2$. The parts do not leave the ideal, because $A^{-1}$ multiplies on the left, so both lie in the left ideal $\mathbb{B}\tilde\Xi_0$, a minimal left ideal of complex dimension two.

On the sector the word fails and the state does not: the scale of the polar word is read from the norm, $N=\varrho^2e^{2i\theta_{\mathrm{pha}}}$, so with $N=0$ there is no scale; the two numbers the word would call amplitude and phase are the modulus and argument of $\eta$, $|\eta|=2|Q_t|$ and $\arg\eta=\arg Q_t$, and the reading drops to the trace, which is linear, where the companion's density is quadratic. Physically a non-trivial idempotent is a ray: the Hermitian members $\tilde Q_{\mathrm{id}}(\pm\vec u)=\frac12(e_t\pm i\vec u)$ are pure states, and the massless momentum itself sits in the sector, $i\kappa e_t+\kappa\vec n=2i\kappa\tilde Q_{\mathrm{id}}(-\vec n)$. The sector keeps a direction and a weight and has no frame, which is what makes it the sector of a ray and not of a transformation.

### 4. The massless case is degenerate by construction

At $\nu_m=0$ each line reduces to a kernel condition, $\tilde\Upsilon_\Phi\tilde\Xi_{0,R}=0$ and $\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_{0,L}=0$, and a non-zero solution requires $\tilde\Upsilon_\Phi$ to be null, $\nu_t^{\prime2}=\vec\nu_\Phi^2$, when each kernel has complex dimension two. Every non-zero solution of either one-sided equation is degenerate, because a non-zero element annihilated by a non-zero element is a zero divisor and the zero divisors are the elements of vanishing norm. This is the sharp difference from the massive case: for $m\neq0$ degeneracy is a codimension-two condition on a free polarization; for $m=0$ a one-sided solution is degenerate identically, at every momentum and every amplitude.

For $\tilde\Upsilon_\Phi=ike_t+k\vec e_z$, null for every $k$, the left kernel is spanned by $e_t+i\vec e_z\in\Sigma_{01}$ and $\vec e_x+i\vec e_y\in\Sigma_{00}$ — one ray of each sector — and a general element $a(e_t+i\vec e_z)+b(\vec e_x+i\vec e_y)$ has $Q_t=a$, so the sector is decided by the coefficient of the first line. The kernel is a right ideal of complex dimension two, a column in the matrix model, so a one-sided massless field is a point of a fixed ideal.

A two-sided massless field carries one component from each kernel, and the sum is generically invertible: taking $\vec e_y-i\vec e_x$ from one kernel and $\vec e_y+i\vec e_x$ from the other gives a sum off the cone. So masslessness does not put the field on the cone: the two parts are degenerate and their sum is not, and the field's norm is carried by their interference — the cross term the polar companion records as the mass of a sum. The lesson: for $m=0$ *degenerate solution* is the definition of a one-sided field, while for $m\neq0$ it is a condition on the polarization, of real codimension two, which the equation transports but does not impose.

### 5. What degeneracy is not

It is not a zero field: $N=0$ says nothing about the size, and the definite norm $\langle\tilde Q\rangle_*=|Q_t|^2+|\vec Q|^2$ is $2$ for the nilpotent $\vec e_x+i\vec e_y$. It is not a failure of the equation: the pair still holds, the current is still the bilinear of the field and the spin is still a bilinear, because each is an expression in the element and needs no word — what is lost is the reading in the word's coordinates. It is not a condition the mass imposes: for a massive plane wave degeneracy is a free choice of polarization, for a massless one-sided field it is forced. And it is not a single condition on the four components: the norm is one complex equation, two real equations on eight real numbers, so what vanishes is the determinant, not a chosen component.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. Three objects carry the letters $L$ and $R$, and the definite-value split cannot be the pair's split, because left multiplication preserves a value and forces both components to vanish.
2. For a massive plane wave the polarization is free — every element is the polarization of one solution — and the pair fixes only the split through the factor $A$.
3. Degeneracy is transported, not selected: $N(\tilde\Xi_0)=2(1-\gamma)N(\tilde\Xi_{0,R})$, so the degenerate polarizations are of real codimension two in the free field.
4. The cone carries exactly two non-zero sectors, $\Sigma_{01}$ a scaled projection with a plane and a weight and $\Sigma_{00}$ a nilpotent with a plane and no weight, both without a polar word.
5. At $\nu_m=0$ every non-zero one-sided solution is degenerate, while a two-sided massless field is generically invertible because its norm is the interference of its parts.

## One-Sentence Version

The Dirac pair does not forbid degenerate fields but only transports the cone — freely for massive plane waves, identically for massless one-sided fields — and the cone has exactly two non-zero sectors, a scaled projection and a nilpotent, neither of which admits the polar word.

## What This Simplification Omits

- The stratum $\Sigma_{00}$ derivations and its physical-interpretation paragraph, the sector-comparison commentary beyond the table, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the three-fold ambiguity of $L$ and $R$ with the separation theorem and its one-line proof; the corollary and the five-split check; the two-sided exception; the massive polarization proposition with both directions and the bijection; the norm $N(A)=2(1-\gamma)$ and its corollary; the codimension-two count; the rest-frame factor and the $+\nu_m$ cancellation with its sign-convention reading; the full twelve-row sector table; the $\Sigma_{01}$ component form with $\vec Z$ and $\tilde Q_{\mathrm{id}}$; the no-third-sector argument; the worked split with $1\pm\sqrt3$ weights and the left ideal; the trace-level reading of amplitude and phase; the ray reading with $\tilde Q_{\mathrm{id}}(\pm\vec u)$ and the null momentum identity; the massless kernel conditions and nullness; the every-one-sided-solution-is-degenerate proposition; the two-span kernel example; the right ideal; the invertible sum and the interference cross term; the lesson contrasting the two regimes; and the four things degeneracy is not with the definite norm $2$ for $\vec e_x+i\vec e_y$.
