# __The Machinery Under the Primordial Action: The Trace, the Curvature, the Ghosts and the One-Loop Determinant (simplified)__

----> <a href="../articles_physics/the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every step between the primordial block's field content and its numbers is derived in the block's own notation — the cyclic trace that fixes the $\tfrac14$, the curvature identity that gives the fifteen Gauss laws, the Faddeev–Popov ghosts, and the one-loop determinant — and only the first of the four inherits the ceiling, because the trace runs on $\mathbb{C}^4$ while $\mathbb{B}\cong M_2(\mathbb{C})$ holds $\mathbb{C}^2$.

## The Load-Bearing Ideas

### 1. The trace, and why the coefficient is a quarter

The action needs a density that no local transformation moves, and one functional supplies invariance, reality and positivity at once: $\operatorname{tr}(\mathbb{F}^2)$ is invariant because a trace is cyclic — $\operatorname{tr}(U\mathbb{F}^2U^{\dagger})=\operatorname{tr}(\mathbb{F}^2)$ — real because $\mathbb{F}$ is Hermitian when $t_a$ is Hermitian and $F_{a,\imath\jmath}$ real, and positive because the trace of the square of a nonzero Hermitian matrix is positive.

The printed arrays are anti-Hermitian and their trace norms take two values, and the difference is a factor of six: $12$ planes and the two spatial diagonals have $\operatorname{tr}(G^{\dagger}G)=2$ and $\operatorname{tr}(G^2)=-2$, while the corner $iD$ has $12$ and $-12$. So a single normalisation constant cannot serve, and the normalisation is $t_a=iG_a/\sqrt{2n_a}$ with $n_a$ the array's own norm — $t_a=iG_a/2$ on the fourteen of norm $2$ and $t_{15}=iG_{15}/\sqrt{24}$ on the corner; the factor six is why a vertex read off $G_a$ instead of $t_a$ is wrong by $\sqrt6$ on the corner and by $1$ on the planes, a mismatch no overall rescaling repairs.

The condition $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ is a condition on the basis and not only on the normalisation: a norm fixes length and not angle, and on the set built from the printed rows exactly two pairs fail — both pairing the corner with a spatial diagonal — and the rotation of the two spatial diagonals into an orthogonal pair removes them. With sixteen such generators the density identity is one line,

$$
\operatorname{tr}\Bigl(\sum_{\imath,\jmath}\mathbb{F}_{\imath\jmath}\mathbb{F}_{\imath\jmath}\Bigr)=\tfrac12\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}\quad\Longrightarrow\quad -\tfrac12\operatorname{tr}\Bigl(\sum\mathbb{F}\mathbb{F}\Bigr)=-\tfrac14\sum_aF_aF_a,
$$

so the $\tfrac14$ is not a convention: it is the coefficient the normalisation forces, and it moves if the normalisation does. The sign is a second trap in the same place: $\operatorname{tr}(G_a^2)=-2$ and $-12$ on the printed arrays, so a density written on $G_a$ has the wrong sign for all fifteen — two knobs, one number, which is why the block writes every vertex in $t_a$. And the density is a trace and not a second invariant because the block's one pairing on $\mathbb{B}$, the scalar part $2\operatorname{Sc}(\tilde Q_1\tilde Q_2)$, *is* the trace on $M_2(\mathbb{C})$ — the three imaginary units are traceless, so $\operatorname{tr}\tilde Q=2\operatorname{Sc}\tilde Q$ — and its cyclicity is not in question, its dimension is: the generators are $4\times4$ and the biquaternion is $2\times2$, so the algebra's pairing has no argument on which to act.

### 2. The curvature: covariance, the commutator, Bianchi, and the fifteen Gauss laws

The connection transforms inhomogeneously and the curvature homogeneously — $A'_{\imath}=UA_{\imath}U^{\dagger}+\tfrac{i}{g_4}U\partial_{\imath}U^{\dagger}$ gives $D'_{\imath}=UD_{\imath}U^{\dagger}$, the inhomogeneous term exactly cancelling the derivative of $U$, so the covariant derivative is covariant by construction and not by a check. The commutator of two covariant derivatives is the curvature up to the coupling:

$$
[D_{\imath},D_{\jmath}]=-ig_4\Bigl(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-ig_4[A_{\imath},A_{\jmath}]\Bigr)=-ig_4\mathbb{F}_{\imath\jmath},
$$

the product rule applied twice, with second derivatives cancelling and the mixed terms cancelling; the $i$ in the definition of $\mathbb{F}$ is what makes it Hermitian, since $[A_{\imath},A_{\jmath}]$ is anti-Hermitian for Hermitian $A$. The Bianchi identity $D_{\imath}\mathbb{F}_{\jmath\kappa}+D_{\jmath}\mathbb{F}_{\kappa\imath}+D_{\kappa}\mathbb{F}_{\imath\jmath}=0$ is the Jacobi identity in disguise, holds for every connection including the ones that solve nothing, and uses no equation of motion.

The Gauss law: the $\imath=t$ component of the field equation holds no second time derivative of $A_{a,t}$, because $\mathbb{F}_{tt}=0$ identically, so it fixes $A_{a,t}$ in terms of the other fields rather than propagating it — one first-class constraint per generator, fifteen in all; $4\times15=60$ components less two per constraint gives $30$. Covariant conservation: the ordinary divergence of $\varepsilon_{\imath}D_{\imath}\mathbb{F}_{\imath\jmath}$ does not vanish, so the conserved object is the covariant divergence — and above $M_{\mathrm{VR}}$ there is no charge, only a current, because charge needs a residual symmetry and the symmetry is broken. And no component of $\mathbb{F}_{\imath\jmath}$ is a number: the six components mix under the adjoint action, so a statement about one is a statement in one representative — which is what forces every vertex and every mass to be read from invariants.

### 3. The ghosts: one parameter and fifteen Grassmann fields

The action fixes nothing about the representative, so the path integral needs a fixing insert and a determinant: $\delta(F_a-\omega_a)$ averaged over $\omega$ with a Gaussian of width $\zeta$, and the determinant represented by Grassmann fields in the adjoint, gives

$$
\mathcal{L}_{\mathrm{gf}}=-\frac{1}{2\zeta}\sum_a\Bigl(\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}A_{a,\imath}\Bigr)^2,\qquad \mathcal{L}_{\mathrm{gh}}=\sum_a\bar c_a\Bigl(-\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}D_{\imath}\Bigr)c_a .
$$

One $\zeta$ and not four, because the group is simple and the number of fixing parameters is the number of independent invariants the orbit admits: one factor means one; four factors would mean four plus the mixings between them, which is the difference between this block and the electroweak one — a reader who carries four $\zeta$'s over has changed the theory. The ghosts are complex Grassmann scalars in the adjoint, fifteen fields, thirty real components; a Grassmann field contributes minus one degree of freedom per real component in a loop and nothing on shell, so the pair subtracts two per generator — exactly the two polarisations a first-class constraint removes, the same subtraction counted twice in two ways.

| field | components | on shell |
|---|---|---|
| the fifteen $A_{a,\imath}$ | $60$ | $30$ |
| the sixteen $\xi_f$ | $64$ real | $32$ states |
| $\Xi$ | $16$ real | $16$ |
| the ghosts $c_a$, $\bar c_a$ | $30$ Grassmann | $0$, loops only |
| total | | $\mathbf{78}$ |

A table that subtracts the ghosts from the on-shell vectors subtracts twice and leaves no vector at all; the $78$ counts this phase only. The ghost operator is field-dependent, and the Faddeev–Popov determinant at the identity background is not — that asymmetry is used below.

### 4. The determinants: three drop out and one does not

$$
V_{\mathrm{eff}}(\Xi_0)=V(\Xi_0)+\frac{1}{64\pi^2}\operatorname{STr}\Bigl[M^4\Bigl(\ln\frac{M^2}{\mu^2}-\frac32\Bigr)\Bigr],
$$

one factor of $1/64\pi^2$ per real bosonic degree of freedom and minus one per fermionic; the $-\tfrac32$ is the scheme's, absorbed into $\mu$ by a finite renormalisation, and the coefficient of the logarithm is the only part that survives a change of scheme — which is why every effective-potential article quotes a coefficient of $\rho^4\ln\rho^2$ and none quotes a constant. Three assumptions, each named: the background is constant, so the result is a potential and not an action; only the scalar has a background; the expansion is one loop.

The connection and ghost determinants drop out, and the reason is one commutator: $M^2_{ab}\propto\operatorname{tr}([\Xi_0,t_a][\Xi_0,t_b])=(\tfrac{\rho}{2})^2\operatorname{tr}([\mathbb{1},t_a][\mathbb{1},t_b])=0$ for $\Xi_0=\tfrac{\rho}{2}\mathbb{1}$, because the identity commutes with every generator — so no vector acquires a $\rho$-dependent mass, the Faddeev–Popov determinant is a field-independent constant, and the ghost determinant is too, through the same commutator. The one-loop article's assumption is therefore a consequence of the background it chooses, and it fails at any background not proportional to the identity. The same commutator is why a shift $\Xi_0\mapsto\Xi_0+c\mathbb{1}$ costs nothing in the sector.

The fermion determinant does not drop out: with the Yukawa $\mathcal{L}_{\mathrm{Yuk}}=y_{\alpha\beta}\bar\xi_\alpha\Xi\xi_\beta$ and the identity background, each of the sixteen Weyl fields acquires a mass $m_i=y_i\rho/2$ for the two eigenvalues of the $2\times2$ matrix $y_{\alpha\beta}$, each carried by four copies — eight Dirac fields in all — so no fermion condenses, but every fermion is massive once $\Xi_0\ne0$, and the same coupling that gives the leptoquarks their masses in the broken phase gives the sixteen theirs in the symmetric one.

$$
V_1^f=-\frac{4}{64\pi^2}\sum_{i=1}^2 4m_i^4\ln\frac{m_i^2}{\mu^2}=-\frac{\rho^4}{64\pi^2}\bigl(y_1^4+y_2^4\bigr)\ln\frac{\rho^2}{\mu^2},
$$

the $4$ inside from the Dirac trace and the $4$ outside from the copies, and with $y_1=y_2=y$ the coefficient is $-y^4/32\pi^2$.

$$
\mathcal{C}_{\mathrm{tot}}=\frac{1}{16\pi^2}\Bigl(9\lambda_1^2-\frac{y^4}{2}\Bigr),\qquad \mathcal{C}_{\mathrm{tot}}>0\iff y^4<18\lambda_1^2,\qquad y_{\mathrm{crit}}=1.456\sqrt{\lambda_1}.
$$

So the scalar-only $\dfrac{9\lambda_1^2}{16\pi^2}$ is a ceiling and not the number: the fermion loop subtracts, and for $y\gtrsim1.5\sqrt{\lambda_1}$ the total turns negative, reversing the stability conclusion drawn from the scalar sector alone — the condition is stated here so that the conclusion carries its warrant. What the negative sign does not mean: at large $\rho$ a negative $\rho^4\ln\rho^2$ drives the potential down without bound, but the logarithm already exceeds the tree term there, at $\rho\gtrsim9\mu$ at $\lambda_1=1$ — so the region where the sign matters is the region where the one-loop potential is not a potential; the statement is about the neighbourhood of $\mu$, and about a sign and not a minimum.

### 5. The ceiling, restated for the machinery

Four steps, and the ceiling cuts through two of them. The trace: invariance, reality and positivity are properties of a trace on any matrix algebra; what the block cannot have is the algebra's own pairing, because that pairing is the trace on $\mathbb{C}^2$ and the field lives on $\mathbb{C}^4$ — the cost is a representation, not a structure. The curvature identities: $[D,D]=-ig_4\mathbb{F}$ and Bianchi are theorems about connections, not transcribed — they hold on $\mathbb{C}^4$ for the same reason they hold on $\mathbb{C}^2$, and no coefficient from a table enters them. The ghosts: the Faddeev–Popov construction fixes the representative of any theory with a first-class algebra; fifteen is a number inside it, not a hypothesis of it. The one-loop formula: mode counting and one momentum integral, transcription-free, with the Hessian the block's only input.

So the machinery is not the weak part of the block: the transcribed objects are the fifteen arrays, the structure constants read from the table, and the topological charge whose integrality needs a bundle — everything between the arrays and the numbers is ordinary field theory, which is what makes the arithmetic checkable by anyone who never opens the corpus. The numerical checks, with fields bandlimited to three modes (a white-noise field aliases and breaks the product rule on a grid, reporting errors of order the field): $[D_{\imath},D_{\jmath}]=-ig_4\mathbb{F}$ on a $32$-point periodic grid to $4.6\times10^{-14}$ at scale $18.3$; $F'=U\mathbb{F}U^{\dagger}$ to $5.5\times10^{-9}$ with unitarity error $2.2\times10^{-15}$; the density invariant to $2.3\times10^{-13}$; Bianchi to $6.5\times10^{-14}$; $[\mathbb{1},t_a]=0$ for all fifteen; the density identity agreeing to ten digits.

## Five-Sentence Summary

1. The density is a cyclic trace, real and positive because the curvature is Hermitian, normalised so that $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$, which forces the $\tfrac14$ in front of $\sum_aF_aF_a$ and makes the printed arrays wrong by $\sqrt6$ on the corner if used directly.
2. The covariant derivative is covariant by construction, its commutator is $-ig_4\mathbb{F}$, and Bianchi is Jacobi; the $\imath=t$ equation is fifteen first-class Gauss constraints, so sixty components give thirty on shell, and no single $\mathbb{F}$ component is a number.
3. One gauge-fixing parameter suffices because the group is simple, and fifteen Grassmann ghosts subtract two per generator in loops and nothing on shell, giving the phase count $78=30+32+16$.
4. At the identity background the connection and ghost determinants vanish by $[\mathbb{1},t_a]=0$, while the fermion determinant does not: each Weyl field gets $m_i=y_i\rho/2$, the total coefficient is $(9\lambda_1^2-y^4/2)/16\pi^2$, positive only for $y<1.456\sqrt{\lambda_1}$.
5. Only the trace inherits the ceiling, the curvature identities, ghosts and one-loop formula being ordinary field theory, so the block's arithmetic is checkable from the arrays alone.

## One-Sentence Version

The block's four pieces of machinery are all derived in its own notation — a cyclic trace forced to $\tfrac14$, $[D,D]=-ig_4\mathbb{F}$ with Bianchi and fifteen Gauss laws, one gauge-fixing parameter with fifteen ghosts giving the count $78$, and a one-loop determinant in which only the fermions survive the identity background and can flip the stability sign at $y=1.456\sqrt{\lambda_1}$ — and only the trace's pairing is transcribed.

## What This Simplification Omits

- The introduction's table of which article uses which step, the derivation of the $1/64\pi^2$ constant-field integral, the checks table in full, and the summary, notation table and further reading.

Kept: the trace's three properties with the norm table and the two failing pairs; the $\tfrac14$ identity and the sign trap; the curvature section with $[D,D]$, Bianchi, the Gauss count and covariant conservation; the ghost construction with $\mathcal{L}_{\mathrm{gf}}$, $\mathcal{L}_{\mathrm{gh}}$, the one-$\zeta$ argument and the 78 table; the master formula with its scheme remark; both dropouts by the identity commutator; the fermion masses and the critical $y$; and the ceiling's four-way accounting.
