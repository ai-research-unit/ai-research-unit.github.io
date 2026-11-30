# __The Spectral Triple of the Biquaternion Algebra (simplified)__

----> <a href="../articles_physics/the-spectral-triple-of-the-biquaternion-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra supports a candidate spectral triple — the algebra, the Hilbert space and the Dirac operator are already the framework's own objects — but three axioms fail and self-adjointness fails with them, while the framework's real-form involution $\flat=-{}^{*}$ supplies the sign $\flat^{2}=+1$ that four-dimensional Euclidean geometry has and not the quaternionic sign the Standard-Model finite geometry needs.

## The Load-Bearing Ideas

### 1. What a spectral triple is, and why the series cares

A spectral triple $(\mathcal{A},\mathcal{H},D)$ is a $*$-algebra $\mathcal{A}$ (an algebra closed under the Hermitian conjugation ${}^{*}$) of bounded operators on a Hilbert space $\mathcal{H}$, with a self-adjoint operator $D$ (the Dirac operator) whose resolvent $(1+D^{2})^{-1/2}$ is compact and whose commutators $[D,a]$ with the algebra are bounded. Two consequences make it interesting here: the distance on the state space is recovered from $D$ by a supremum over the algebra, and the bosonic fields, connections included, appear as inner fluctuations $D\mapsto D+\sum_i a_i[D,b_i]$. The axioms are standard: dimension (eigenvalue growth fixing an integer $d$), regularity, finiteness, reality (an antilinear $J$ with $J^{2}=\epsilon I$, $JD=\epsilon' DJ$, $J\xi=\epsilon''\xi J$, whose signs $\epsilon,\epsilon',\epsilon''\in\{\pm1\}$ give the KO-dimension), first order ($[[D,a],Jb^{*}J^{-1}]=0$), orientability and Poincaré duality. A closed spin manifold of dimension $m$ has KO-dimension $m\bmod 8$.

### 2. The candidate exists, and it fails on the operator

- The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, acting through its real form $\mathbb{B}_{\mathbb{R}}$ by the left action $\tilde{\Xi}\mapsto a\tilde{\Xi}$.
- The field is an element $\tilde{\Xi}=\tilde{\Xi}_{L}+\tilde{\Xi}_{R}$ of the algebra, its chirality a two-valued subscript; only the zero element has both parts zero, so the notation costs nothing.
- The Hilbert space is the algebra completed in the Hermitian form $\langle\tilde{\Xi},\tilde{\Xi}\rangle_{*}=\mathrm{Sc}(\tilde{\Xi}^{*}\tilde{\Xi})$ (with $\mathrm{Sc}$ the scalar part), or the square-integrable fields on spacetime.
- The operator is $\mathcal{D}=i\tilde\nabla_{\Phi}+D_F$, with $\tilde\nabla_{\Phi}=\sum_{\imath}e_{\imath}\partial/\partial R_{\imath}$ the biquaternion gradient acting on the left and $D_F$ the chirality-odd mass coupling the two parts through the conjugation.

Self-adjointness for the Hermitian form is not automatic: $(i\tilde\nabla_{\Phi})^{\dagger}=i(\tilde\nabla_{\Phi})^{\natural}$ (with ${}^{\natural}$ the quaternion conjugation), and the criterion asks for anti-Hermitian coefficients. The coefficient $ie_t$ is anti-Hermitian, as required, but the three $i\vec e_{\imath}$ are Hermitian, so the operator is self-adjoint in the time direction and anti-Hermitian in the spatial ones. It is self-adjoint for the indefinite Dirac form instead. A candidate triple therefore exists — $(\mathbb{B}_{\mathbb{R}},L^{2}(\mathbb{B}),\mathcal{D})$, or its almost-commutative generalisation $C^{\infty}(M)\otimes\mathbb{B}_{\mathbb{R}}$ — but three axioms fail: boundedness of the commutators with the non-central elements under the left action, the first-order condition wherever one of the two multipliers is not fixed by the conjugation, and the oddness of the operator under a grading of its own carrier. Self-adjointness fails too, for a reason of the same kind: the gradient's coefficients are the four units, and the invertibles are elements of the algebra.

The boundedness failure is decided by the algebra's own coefficients: $[i\tilde\nabla_{\Phi},a\cdot]=i\sum_{\imath}[e_{\imath},a]\,\partial/\partial R_{\imath}$ is zeroth order exactly when $a$ commutes with all four units, so the left action of the non-central elements fails and only the central scalars and the functions pass. The symbol check is exact: at $\zeta=(0.3,-0.7,1.1,0.4)$ the quaternionic norm of $[\sum_{\imath}\zeta_{\imath}e_{\imath},a]$ is $2.34$ for $\vec e_x$, $1.61$ for $\vec e_y$, $2.61$ for $\vec e_z$, and exactly $0$ for $e_t$ and $ie_t$. The first-order condition is decided by the mass in one line: the gradient contributes nothing, because a left action commutes with a right one, and the mass contributes $[[D_F,a\cdot],\cdot b]\tilde{\Xi}=(m\bar a-am)\bar{\tilde{\Xi}}(\bar b-b)$, so the condition holds exactly when $a$ or $b$ is fixed by the conjugation, that is, when one lies in the real sector $\mathbb{B}_{H}$.

### 3. The real structure: $\flat$ gives $+1$, and that is not the quaternionic sign

The framework's real-form involution is $\flat=-{}^{*}$, $\flat(\tilde Q)=-\tilde Q^{*}$, whose fixed space is the material sector $\mathbb{B}_{\Phi}$. It is conjugate-linear, hence antilinear, and its square is computed directly: $\flat(\flat(\tilde Q))=-\bigl(-\tilde Q^{*}\bigr)^{*}=\tilde Q$, so $\flat^{2}=+1$ exactly, verified on explicit elements. The candidate real structure $J_{\flat}(\tilde{\Xi})=-\tilde{\Xi}^{*}$ therefore has $\epsilon=+1$. Its product rule is $(\tilde Q_1\tilde Q_2)^{\flat}=-\tilde Q_2^{\flat}\tilde Q_1^{\flat}$, and the two minus signs cancel on the field, $J_{\flat}b^{*}J_{\flat}^{-1}=\cdot b$ (the right action), so the global minus is immaterial for the first-order condition but must be kept in the algebra's signs.

The chirality sign $\epsilon''$ is not available for $J_{\flat}$ at all: $\xi$ is a right action and the conjugation is taken coefficient by coefficient, so $J_{\flat}\xi$ is neither $+\xi J_{\flat}$ nor $-\xi J_{\flat}$ — the two compositions multiply the field on different sides, and a real structure must give a definite sign.

The Euclidean frame supplies the operator that does: with $E_4:\tilde{\Xi}\mapsto i\tilde{\Xi}\vec e_x$ and $E_{\imath}:\tilde{\Xi}\mapsto-\vec e_{\imath}\tilde{\Xi}\vec e_y$, all four Hermitian, squaring to $+e_t$ and pairwise anticommuting, and $E_1E_2E_3E_4=\xi$ (the other cyclic order gives $-\xi$). The map $C:\tilde{\Xi}\mapsto-\vec e_z\tilde{\Xi}=E_1E_2$ is anti-self-adjoint for the Hermitian form, $C^{2}=-e_t$, and $[C,\xi]=0$; it conjugates each frame action to itself up to the non-uniform signs $-, -, +, +$. So $J_C=CK$ has $J_C^{2}=-1$ and $J_C\xi=-\xi J_C$.

| Real structure | $\epsilon$ ($J^{2}$) | $\epsilon''$ (chirality) | KO class |
|---|---|---|---|
| $J_{\flat}=-\tilde{\Xi}^{*}$ | $+1$ | not defined | $\epsilon=+1$, the four-dimensional Euclidean sign |
| $J_C=CK$ | $-1$ | $-1$ | quaternionic, $n\equiv2$ (equivalently $n\equiv6$) |
| Four-dimensional Euclidean geometry | $+1$ | $+1$ | $n\equiv4$, $(+1,+1,+1)$ |

So $\flat$ supplies the sign of the square that four-dimensional geometry has, and what it cannot supply is the quaternionic sign the Standard-Model finite geometry needs. The minus is carried by an antilinear operator of square $-1$, which the algebra carries as $C$ composed with the conjugation, and a central phase cannot supply it, because $(\digamma_{\mathrm{cph}}\flat)^{2}=\lvert\digamma_{\mathrm{cph}}\rvert^{2}\flat^{2}=+1$. Both signs of $J_C$ are fixed by the pair $(C,\xi)$ alone and are invariant under rescaling $J$ and under a change of frame, so neither is a normalisation; $\epsilon'$ is not reached, because it involves $D$. The article notes that the corpus's *Spectral Triples and Noncommutative Geometry* prints rows 4 and 6 of its table the other way round.

### 4. The spectral dimension is four, and the metric-as-output is the distance formula read backwards

The dimension is read from the spectrum: if the eigenvalues grow like $n^{1/d}$, the triple has dimension $d$; equivalently $\operatorname{Tr}\exp(-r'_t D^{2})\sim {r'_{t}}^{-d/2}$ as $r'_t\to0^{+}$. The biquaternion gradient's symbol at $\zeta$ is multiplication by $\sum_{\imath}\zeta_{\imath}e_{\imath}$, whose quaternionic norm is $\zeta_t^{2}+\zeta_x^{2}+\zeta_y^{2}+\zeta_z^{2}$, so $\sigma\sigma^{\natural}=\lvert\zeta\rvert^{2}e_t$ — nonzero off $\zeta=0$, hence elliptic. Note that $\sigma^{2}$ is not a multiple of $e_t$ (its scalar part is $\zeta_t^{2}-\lvert\vec\zeta\rvert^{2}$), so ellipticity is read from the quaternionic norm and not from the square; the square is scalar only in the Euclidean frame, where $D=-i\sum_{\imath}E_{\imath}\partial/\partial R_{\imath}$ gives $D^{2}=-\sum_{\imath}\partial^{2}/\partial R_{\imath}^{2}$, of Laplace type, and the ${r'_{t}}^{-2}$ growth that gives $d=4$ is the symbol's and not an assumption. The small-$r'_t$ expansion $K(r'_t)\sim(4\pi r'_t)^{-d/2}\sum_{n\ge0}a_n{r'_{t}}^{n}$ has as its prefactor the dimension $d=4$, and the coefficient of the logarithmic divergence is $a_{d/2}$, which in four dimensions is $a_2$ — the quantity the determinant and anomaly articles evaluate.

Two qualifications. The dimension four is not derived from the algebra; it is the dimension of the manifold the operator differentiates, and the framework's contribution is naming the space on which the trace is taken. And a finite spectral triple has spectral dimension zero, so the biquaternion algebra alone does not give a four-dimensional triple: only the almost-commutative version with $C^{\infty}(M)\otimes\mathbb{B}$ and a first-order elliptic operator does.

The framework's metric-as-output is the same shape of statement: the Lorentzian signs are the level-1 norm read on the material sector with the time coefficient $i r'_t$, not a postulate. The limit must be stated: the framework's derivation is algebraic and finite-dimensional and derives signs, while the triple's distance formula is analytic, requires the commutator norms, and derives a distance. A reader should not conflate them.

### 5. It is not a Standard-Model non-commutative geometry

The spectral action program builds the Standard Model from an almost-commutative triple $\mathcal{A}=C^{\infty}(M)\otimes\mathcal{A}_F$ with a finite factor and needs specific axioms — first order, orientability, Poincaré duality, KO-dimension — to select the finite geometry. The biquaternion algebra is a full complex matrix algebra, and its finite factor would have to be examined against those axioms. The boundedness and first-order conditions are examined here; orientability, Poincaré duality and the reproduction of the Standard-Model particle content are not, and the exact sign $\epsilon'$ of $JD=\epsilon'DJ$ is not computed. The Standard-Model spectral triple is therefore a neighbouring construction and not a result of this series. The article's own contribution is the candidate, the real-structure obstacle, the dimension and the three axiom failures; it is a structural result, not a step of any chain, since it derives nothing a Lagrangian's variation produces.

## What Is Interpretation, and What Is Open

Interpretation: reading the framework's metric-as-output and the triple's distance formula as analogous moves is the series' presentation, and treating the triple as the algebraic interpretation of the framework's objects rather than a model-building tool is this article's placement. Open: whether $C^{\infty}(M)\otimes\mathbb{B}_{\mathbb{R}}$ satisfies orientability and Poincaré duality; which algebra and which side make the triple work; whether the finite geometry is physically interesting; whether the triple can use a positive-definite form at all, since a spectral triple needs a self-adjoint $D$ on a Hilbert space and the candidate is self-adjoint only for the indefinite Dirac form; and whether a finite operator coupling the two chirality parts can be linear, since the algebra's linear odd actions square to $-\lvert m\rvert^{2}e_t$ while the framework's mass squares to $+\lvert m\rvert^{2}e_t$ and is antilinear.

## Five-Sentence Summary

1. A spectral triple is an algebra, a Hilbert space and a Dirac operator, and the biquaternion framework already carries all three, with $\mathcal{D}=i\tilde\nabla_{\Phi}+D_{F}$.
2. The candidate fails boundedness, first order, grading oddness and self-adjointness — the last because $ie_t$ is anti-Hermitian while the three $i\vec e_{\imath}$ are Hermitian.
3. The framework's involution $\flat=-{}^{*}$ is antilinear with $\flat^{2}=+1$, giving $\epsilon=+1$, while the quaternionic pattern $(\epsilon,\epsilon'')=(-1,-1)$ of $J_C=CK$ is the one the Standard-Model finite geometry uses and $\flat$ cannot supply it.
4. The spectral dimension is four, read from $\operatorname{Tr}\exp(-r'_t D^{2})\sim{r'_{t}}^{-d/2}$ with $a_2$ the divergent coefficient, and only the almost-commutative version is dimensionful.
5. The construction is a neighbouring one, not a Standard-Model non-commutative geometry, and the article's contribution is the candidate, the real-structure obstacle, the dimension and the axiom failures.

## One-Sentence Version

The biquaternion algebra naturally supplies a spectral triple whose involution and KO signs are computable and checkable but whose axioms fail on the operator itself, and whose spectral dimension is four only in the almost-commutative version — an algebraic interpretation of the framework's objects, not a derivation of the Standard Model.

## What This Simplification Omits

- The full axiom-by-axiom derivation of the three failures, the grading analysis of two-sided actions, and the treatment of inner fluctuations, the spectral action and the almost-commutative finite geometry.
- The pseudo-Riemannian variant and its cost, the ledger of established results in full, and the legacy Pauli gamma formulation.
- The Summary of Notation and the Further Reading.

Numbers and signs kept: the symbol-check values $2.34$, $1.61$, $2.61$ and $0$ at $\zeta=(0.3,-0.7,1.1,0.4)$; the frame signs $-, -, +, +$; $\flat^{2}=+1$; $(\epsilon,\epsilon'')=(-1,-1)$; the classes $n\equiv2$, $n\equiv4$, $n\equiv6$ with $(+1,+1,+1)$ for four-dimensional Euclidean geometry; and $d=4$ with $a_2$ the logarithmic coefficient.
