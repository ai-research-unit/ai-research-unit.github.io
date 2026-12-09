# __The Spectral-Triple Obstruction: Why the Natural Candidate Fails__

----> <a href="../articles_physics_simplified/the-spectral-triple-obstruction-why-the-natural-candidate-fails_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A spectral triple is a triple $(\mathcal{A},\mathcal{H},D)$ consisting of an algebra $\mathcal{A}$ represented on a Hilbert space $\mathcal{H}$ together with a self-adjoint operator $D$ whose resolvent is compact and whose commutators with the algebra are bounded. The triple is the object from which Connes' non-commutative geometry recovers the data of a Riemannian spin manifold: the algebra generalises the functions, the Hilbert space generalises the fields on which those functions act, and the Dirac operator generalises both the metric and the differential structure. Two consequences of the definition are worth stating at once, because they are the reason the construction is of interest to this series: the **distance** on the state space is recovered from $D$ by a supremum over the algebra, and the **bosonic fields**, including the connections, appear as inner fluctuations of $D$, $D\mapsto D+\sum a_i[D,b_i]$. The construction and its axioms are standard (Connes 1995; Connes and Marcolli 2008).

This article asks whether the biquaternion algebra $\mathbb{B}$ supports such a triple, and what the framework's structures contribute to it. The scalar imaginary of the algebra satisfies $i^2=-1$ throughout; it is the central unit of the complexification, not a quaternion unit. **The answer is no, not as stated.** The natural candidate is assembled below, and it fails self-adjointness for the Hermitian form, bounded commutators for the non-central left action on the field-theoretic Hilbert space, the first-order condition outside a fixed subalgebra, and the grading of its own carrier. The article is therefore a candidate-and-obstruction analysis, not the construction of a spectral triple. The findings are the following.

1. **The algebra, the Hilbert space and the Dirac operator are already present.** The framework's algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$. The field is an element $\tilde{Ξ}$ of the algebra, and its chirality is a subscript with two values, $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$; only the zero element has both parts zero, so the notation costs nothing. The Hilbert space is the algebra completed in the Hermitian form $\langle\tilde{Ξ},\tilde{Ξ}\rangle_*=\mathrm{Sc}(\tilde{Ξ}^*\tilde{Ξ})$, and in the field-theoretic setting it is the square-integrable fields on spacetime. The operator is the framework's Dirac operator,
    $$
    \mathcal{D}=i\tilde\nabla_\Phi+D_{\mathrm{mass}},
    $$
    with $\tilde\nabla_\Phi=\sum_{\imath} e_{\imath}\,\partial/\partial R_{\imath}$ the biquaternion gradient, acting on the left, and $D_{\mathrm{mass}}$ the chirality-odd mass, which couples the two parts of the field through the conjugation. Self-adjointness for the Hermitian form is not automatic, $(i\tilde\nabla_\Phi)^{\dagger}=i(\tilde\nabla_\Phi)^{\natural}$, and the candidate fails it: the coefficient $ie_t$ is anti-Hermitian, as the criterion requires, and the three $i\vec e_{\imath}$ are Hermitian, so the operator is self-adjoint in the time direction and anti-Hermitian in the spatial ones. It is self-adjoint for the indefinite Dirac form instead. The algebra acts through its real form $\mathbb{B}_{\mathbb{R}}$, by the left action $\tilde{Ξ}\mapsto a\tilde{Ξ}$; the conjugate of a field is reached by the conjugation, and the conjugation is the only route to it. A candidate therefore exists as data: $(\mathbb{B}_{\mathbb{R}},L^2(\mathbb{B}),\mathcal{D})$ on the finite carrier, or $(C^\infty(M)\otimes\mathbb{B}_{\mathbb{R}},L^2(M)\otimes\mathbb{B},\mathcal{D})$ on the field-theoretic one. It is not a spectral triple. Four conditions fail: self-adjointness for the Hermitian form, because the three spatial coefficients are Hermitian rather than anti-Hermitian; the boundedness of the commutators with the non-central elements under the left action; the first-order condition wherever one of the two multipliers is not fixed by the conjugation; and the oddness of the operator under a grading of its own carrier. Self-adjointness and boundedness both trace to the gradient's coefficients: they are the four units, and the units are elements of the algebra. The finite mass is antilinear, so it is not a finite Dirac operator in the standard sense. What the article establishes is this candidate and this list of failures, not a spectral triple.

2. **The framework's real-form map $\flat$ is an antilinear square-one map, but it is not a $*$-involution, and it supplies only partial KO data.** The spectral triple's real structure $J$ is an antilinear operator whose sign $J^2=\pm1$, together with the two signs of its commutation with $D$ and with the chirality, gives the triple's **KO-dimension**. The framework's real-form map is $\flat=-{}^{*}$, and it was verified explicitly that
    $$
    \flat^2 = +1
    $$
on the algebra. It is not an involution of the ring: its product rule is
    $$
    (\tilde Q_1\tilde Q_2)^\flat=-\tilde Q_2^\flat\tilde Q_1^\flat,
    $$
with a minus sign that a $*$-involution does not have. So $(\mathbb{B}_{\mathbb{R}},\flat)$ is not a $*$-algebra, and $J_\flat$ is not a real structure in the sense of the axioms. What $\flat$ supplies is the sign $\epsilon=+1$ and nothing else: composed with the chirality it gives neither $+\xi$ nor $-\xi$, so $\epsilon''$ is not defined for it. The Euclidean frame's candidate charge conjugation is the left action $C:\tilde{Ξ}\mapsto-\vec e_z\tilde{Ξ}$; it is anti-self-adjoint for the Hermitian form, squares to $-1$, and commutes with the chirality, so $J_C=CK$ has $J_C^2=-1$ and $J_C\xi=-\xi J_C$, the partial pair $(\epsilon,\epsilon'')=(-1,-1)$. In Connes' table the even rows are $(+1,+1,+1)$ at $n\equiv0$, $(-1,+1,-1)$ at $n\equiv2$, $(-1,+1,+1)$ at $n\equiv4$, and $(+1,+1,-1)$ at $n\equiv6$. Thus four-dimensional Euclidean geometry is $n\equiv4$ with $\epsilon=-1$, and the Standard-Model finite geometry is $n\equiv6$ with $\epsilon=+1$. The pair $(\epsilon,\epsilon'')=(-1,-1)$ is the $n\equiv2$ pattern, not the $n\equiv4$ or $n\equiv6$ one; the sign $\epsilon'$ is not computed, so no KO-dimension is established. What is established is partial data: $\flat$ carries $\epsilon=+1$ alone, the sign the Standard-Model finite factor carries at $n\equiv6$; $J_C$ carries $\epsilon=-1$ alone among the signs of four-dimensional geometry, but not its $\epsilon''=+1$, and it carries $\epsilon''=-1$ instead. A central phase cannot change either sign, because $(\digamma_{\mathrm{cph}}\flat)^2=|\digamma_{\mathrm{cph}}|^2\flat^2=+1$. Stating this partial pattern precisely is the article's main contribution, and it is a genuine, checkable statement about the algebra rather than a re-description.

3. **The spectral dimension of the formal Euclidean-sector operator is four, and the framework's metric-as-output is the spectral triple's distance formula read backwards.** The triple's dimension is read from the eigenvalue growth of $D$: if the eigenvalues grow like $n^{1/d}$, the triple has dimension $d$. This computation presupposes a self-adjoint or at least elliptic linear operator. The candidate is neither: it is not self-adjoint for the Hermitian form, and it is not linear if the mass is antilinear. What is computed below is therefore the formal Euclidean-sector dimension of the gradient, not a property of the candidate triple. For the biquaternion Dirac operator on four-dimensional spacetime — that is, for the almost-commutative construction, the finite factor alone having spectral dimension zero — the eigenvalues grow like $n^{1/4}$ and the spectral dimension is four. The same Seeley–DeWitt data that control the heat-kernel coefficients of *The Functional Determinant in Biquaternionic Form* and *The Conformal Anomaly in Biquaternionic Form* control this growth: the exponent $d$ of the small-$r'_t$ expansion is the spectral dimension, and the coefficient that expansion marks as divergent is $a_{d/2}$, which at $d=4$ is $a_2$. The framework's claim that the Minkowski signs are an *output* of the level-1 form read on the material sector is the same shape of statement as the spectral triple's claim that the distance is an output of $D$: in both cases the geometric data is extracted from the algebraic one.

4. **The framework is not a non-commutative geometry of the Standard-Model kind.** Connes' and Chamseddine's spectral action program builds the Standard Model from an almost-commutative triple $\mathcal{A}=C^\infty(M)\otimes\mathcal{A}_F$ with a finite-dimensional factor $\mathcal{A}_F$, and it requires specific axioms — the first-order condition, orientability, Poincaré duality, and the KO-dimension — to select the finite geometry. The biquaternion algebra is a full complex matrix algebra, and its finite factor would have to be examined against those axioms; the boundedness and first-order conditions are examined in the body, and orientability, Poincaré duality, and the reproduction of the Standard Model's particle content are not. The Standard-Model spectral triple is therefore a neighbouring construction and not a result of this series. What this article establishes is the candidate, the list of axiom failures, the partial real-structure data, and the conditional dimension; the model-building is elsewhere.

5. **The article stands apart from the chain, and *Limits, Cost & Empirical Status* is where it belongs.** The spectral triple is a construction in non-commutative geometry, and its appearance is as the algebraic interpretation of the framework's objects. It is included because the biquaternion algebra's non-commutativity and its action on itself make the construction natural. It is not a step of any chain — it derives nothing a Lagrangian's variation produces and nothing the promotion imports — and it is a negative result: the natural candidate fails four of the axioms. It therefore sits with the limits articles, beside *What the Biquaternion Algebra Cannot Do: A Catalogue of Algebraic Obstructions*, whose longest worked case it is, and not among the structural results or the steps.

The sections that follow treat, in order: the definition and the axioms; the biquaternion candidate and its elementary properties; the real structure and the KO signs; the spectral dimension and the heat kernel; the distance formula and the metric as output; inner fluctuations and the spectral action; the almost-commutative construction and the finite geometry; the ledger of what is established and what is interpretation; a summary; Appendix A, *The Legacy Pauli Gamma Formulation*, where the two-sided frame is written out as gamma matrices; Appendix B, the explicit checks; and a table of notation.

## Spectral Triples and Their Axioms

The definition and the axioms are stated as the standard literature gives them.

**The definition.** A spectral triple $(\mathcal{A},\mathcal{H},D)$ consists of a unital $*$-algebra $\mathcal{A}$ of bounded operators on a separable Hilbert space $\mathcal{H}$, together with a self-adjoint operator $D$ on $\mathcal{H}$ such that $(1+D^2)^{-1/2}$ is compact and $[D,a]$ is bounded for every $a\in\mathcal{A}$. The last two conditions are the analytic content: the compactness of the resolvent is what makes the eigenvalue spectrum discrete and gives the triple a dimension, and the boundedness of the commutators is what makes $D$ a first-order operator.

**The axioms.** The axioms of a non-commutative spin geometry are, in outline: **dimension**, the eigenvalue growth of $D$ fixing an integer $d$; **regularity**, that the algebra and its commutators with $D$ lie in the smooth domain of the derivation $[D,\cdot]$; **finiteness**, that the smooth domain of the algebra is a finitely generated projective module; **reality**, the existence of an antilinear $J$ with
$$
J^2=\epsilon I,
\qquad
JD=\epsilon'DJ,
\qquad
J\xi=\epsilon''\xi J,
\qquad
\epsilon,\epsilon',\epsilon''\in\{\pm1\},
$$
whose signs give the **KO-dimension** of the triple, with $\xi$ the chirality operator in even dimensions; **first order**, $[[D,a],Jb^*J^{-1}]=0$; **orientability**, the existence of a Hochschild cycle representing the volume form; and **Poincaré duality**, the non-degeneracy of the intersection form on the $K$-theory. The list is standard (Connes 1995, 1996; Connes and Marcolli 2008) and is cited rather than re-derived. The sign convention is the one in which a closed spin manifold of dimension $m$ has KO-dimension $m\bmod8$. The even rows of the table are $(+1,+1,+1)$ at $n\equiv0$, $(-1,+1,-1)$ at $n\equiv2$, $(-1,+1,+1)$ at $n\equiv4$, and $(+1,+1,-1)$ at $n\equiv6$. Thus four-dimensional Euclidean geometry is $n\equiv4$ with $\epsilon=-1$, and the Standard-Model finite geometry is $n\equiv6$ with $\epsilon=+1$. The table of *Spectral Triples and Noncommutative Geometry* prints the same values, and the arithmetic below uses them. The convention and the Standard-Model row are the standard ones (Connes 1995; Chamseddine and Connes 2008).

**Which axioms are cheap and which are not.** For a commutative algebra of functions on a spin manifold all of them hold, and that is the theorem that the construction generalises the manifold. For a finite-dimensional non-commutative algebra some of them are algebraic and checkable directly — reality, first order, orientability — while dimension, finiteness and Poincaré duality require structure that a bare finite algebra does not supply. Boundedness is the exception in the other direction: it looks analytic and harmless, and it is the condition the biquaternion algebra fails, for a reason that is algebraic — the coefficients of its gradient are elements of the algebra. The biquaternion algebra is finite-dimensional, and this division is what the next section reports.

## The Biquaternion Candidate

The candidate is assembled from objects the rest of the series already uses, and the assembly is checked before any axiom is asserted.

**The setting, stated once.** The candidate comes on two carriers. On the finite carrier, $\mathcal{H}_F=\mathbb{B}\cong\mathbb{C}^4$ with the Hermitian form and $\mathcal{A}=\mathbb{B}_{\mathbb{R}}$, every operator is bounded and the resolvent is compact because the space is finite-dimensional; the analytic axioms are therefore vacuous there, and the failures below are not visible. On the field-theoretic carrier, $\mathcal{H}=L^2(M)\otimes\mathbb{B}$ and $\mathcal{A}=C^\infty(M)\otimes\mathbb{B}_{\mathbb{R}}$ acts by left multiplication, while $\mathcal{D}$ is a first-order differential operator with domain $H^1(M)\otimes\mathbb{B}\subset\mathcal{H}$. The commutator with a non-central element is first order by the principal-symbol computation below and is therefore unbounded on $\mathcal{H}$: it is densely defined on $H^1$ but not bounded. Because the candidate is not self-adjoint for the Hermitian form, and is not linear if the mass is antilinear, the analytic axioms are not merely failing; they are not well posed until a self-adjoint linear operator on a Hilbert space is specified. The obstruction below is conditional on the carrier and the frame, and the strongest statement it supports is that no frame makes the left action of the full algebra bounded.

**The three actions and what decides the grading.** An element $a$ acts on a field in three ways: on the left, $\tilde{Ξ}\mapsto a\tilde{Ξ}$; on the right, $\tilde{Ξ}\mapsto\tilde{Ξ} b$; and on both sides at once, $\tilde{Ξ}\mapsto a\tilde{Ξ} b$. The left and right actions commute, $(a\tilde{Ξ})b=a(\tilde{Ξ} b)$. Below, $a\cdot$ denotes the left action and $\cdot b$ the right action, and $K$ denotes the coefficient conjugation. The sixteen maps $\tilde{Ξ}\mapsto e_{\imath}\tilde{Ξ} e_{\jmath}$, one for each pair of invertibles, are the elementary two-sided actions, and every product action this article writes is one of them or a sum.

The grading then decides what a product can be. Because $\xi$ is a right action, every left action is even under it, and a two-sided action is even or odd according to its right factor alone: $\tilde{Ξ}\mapsto a\tilde{Ξ} b$ is odd exactly when $b$ anticommutes with $\vec e_z$, that is, exactly when $b$ lies in the span of $\vec e_x$ and $\vec e_y$. In words, $\cdot e_t$ and $\cdot\vec e_z$ keep each part of a field and $\cdot\vec e_x$, $\cdot\vec e_y$ exchange the two parts. The framework's mass is odd as well, and it is not a two-sided action: it is the conjugation composed with the mass scale, and its oddness is the conjugation's own, $\mathcal{Q}_{\mathrm{op}}\xi=-\xi\mathcal{Q}_{\mathrm{op}}$. That is the structural reason the mass sits apart from the gradient, and it is checked below on explicit elements.

**The algebra and the field.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ as a complex algebra, and its real form is $\mathbb{B}_{\mathbb{R}}$. The field is an element of the algebra,
$$
\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R},
$$
the two terms being its two chirality parts: $\tilde{Ξ}_{L}$ is the part of value $-1$ under the chirality and $\tilde{Ξ}_{R}$ the part of value $+1$, in the letters of the Dirac literature. The subscript is the whole of the definition, and the letters are not names of two carriers. The algebra acts on the left, $\tilde{Ξ}\mapsto a\tilde{Ξ}$, and the left action keeps the letter of the part it acts on; the conjugation exchanges the two letters.

**The Hilbert space.** The inner product is the Hermitian one,
$$
\langle\tilde{Ξ},\tilde{Ξ}\rangle_*
=\mathrm{Sc}\bigl(\tilde{Ξ}^*\tilde{Ξ}\bigr),
$$
which is positive definite,
$$
\langle\tilde{Ξ},\tilde{Ξ}\rangle_*=\sum_{\imath}\lvert\tilde{Ξ}_{\imath}\rvert^2>0
\quad(\tilde{Ξ}\neq0).
$$
It is the Hermitian form of *Norm and Pairing Conventions*, not the plain bilinear form: the plain form is indefinite, and it cannot be the Hilbert-space inner product. The completion of $\mathbb{B}$ in this form is the candidate $\mathcal{H}$, four-complex-dimensional in the finite case.

**The operator.** The Dirac operator is
$$
\mathcal{D}=i\tilde\nabla_\Phi+D_{\mathrm{mass}},
\qquad
\tilde\nabla_\Phi=\sum_{\imath} e_{\imath}\,\frac{\partial}{\partial R_{\imath}},
$$
with $D_{\mathrm{mass}}$ the mass of the next paragraph. The gradient is an element with derivative coefficients, and $\tilde\nabla_\Phi\tilde{Ξ}$ means its left action on $\tilde{Ξ}$; no other action is meant anywhere below. With respect to the Hermitian form the gradient's adjoint reverses its units,
$$
\tilde\nabla_\Phi^{\dagger}=-(\tilde\nabla_\Phi)^{\natural},
\qquad
(i\tilde\nabla_\Phi)^{\dagger}=i(\tilde\nabla_\Phi)^{\natural},
$$
so $i\tilde\nabla_\Phi$ is not self-adjoint for that form. The criterion is fixed by the derivative: since $(\partial/\partial R_{\imath})^{\dagger}=-\partial/\partial R_{\imath}$, an operator $\sum_{\imath} A_{\imath}\partial/\partial R_{\imath}$ with constant coefficients is self-adjoint exactly when every $A_{\imath}$ is anti-Hermitian. Here $ie_t$ is anti-Hermitian but the three $i\vec e_{\imath}$ are Hermitian, so the operator is self-adjoint on the time direction and anti-Hermitian on the three spatial ones, and the defect is the Minkowski sign pattern itself. The Euclidean frame of *The Legacy Pauli Gamma Formulation* is the opposite case, all four of its actions being Hermitian; there the coefficients $-iE_{\imath}$ are anti-Hermitian and $-i\sum_{\imath} E_{\imath}\partial/\partial R_{\imath}$ is self-adjoint for the same form, with square $-\Box_\Phi$, since $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\sum_{\imath}\partial^2/\partial R_{\imath}^2$ and the frame's four actions square to $+e_t$. That is Connes' normalisation, and it is the frame in which the signs are all of one kind. The framework's operator is self-adjoint for the Dirac (Krein) form, and whether the triple can use a positive-definite form and keep a self-adjoint $D$ is part of the open problem, not a consequence of the algebra.

**The Dirac equation in two forms.** The framework writes the Dirac equation in two forms, and the displays should be kept separate because they answer different questions. The defining form is the chiral pair,
$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R},
$$
with the gradient acting on the right-chirality part and its conjugate on the left-chirality part, and the mass coupling the two. The pair is two lines and no third object, and each line composed with the conjugate of the other is $\Box_\Phi$ acting on that part; the massive equation is the pair itself, one line per part. The two-sided form, from the two-sided operator theory of *The Feynman Propagator in Biquaternionic Form*, is
$$
\mathcal{N}\tilde{Ξ}=\Bigl(-(\tilde\nabla_\Phi)^{\natural}-2\pi\nu_mi\,\overline{\,\cdot}\,\vec e_z\Bigr)\tilde{Ξ}=0,
$$
with the mass acting on the right through conjugation. The three displays describe one physics: the first is the chirality form, the second the two lines written once each, and the third the two-sided form. The candidate operator is $\mathcal{D}=i\tilde\nabla_\Phi+D_{\mathrm{mass}}$: the gradient in the same chirality basis, with the chirality-odd mass added. Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

**The chirality.** The chirality is the right action by the element $-i\vec e_z$,
$$
\xi:\tilde{Ξ}\longmapsto-i\tilde{Ξ}\vec e_z=\tilde{Ξ}\,(-i\vec e_z),
$$
the second form holding because $i$ is central. It is self-adjoint for the Hermitian form, its square is $e_t$, and its spectrum is $+1,+1,-1,-1$: two values, which are the two letters. Its central form is the sign of the double,
$$
\chi=i\tilde{Ζ}_{\mathrm{ad}},
\qquad
\chi^2=e_t,
$$
and the two forms are one operator read in two ways — the right action on the algebra, and the sign of the complexification — not two gradings. There is no second grading in the algebra: a relabelling of two copies is not a chirality, and the only operator here that separates the field into two parts and squares to $e_t$ is $\xi$ itself.

**What $\xi$ does not grade.** The gradient is even under $\xi$ and the mass is odd, so $\mathcal{D}=i\tilde\nabla_\Phi+D_{\mathrm{mass}}$ is neither, and the reason is algebraic rather than a choice of signs: $\xi$ is a right action and the gradient a left action, so they commute whatever the coefficients. The operator that differentiates therefore cannot see the grading, and within $\mathcal{D}$ only the mass sees it. This is why a graded triple needs $\Gamma=G_M\otimes\xi$: the oddness of $D$ is carried by the manifold chirality $G_M$ and not by $\mathcal{D}$ alone. The finite candidate $(\mathbb{B}_{\mathbb{R}},D_{\mathrm{mass}})$ has an odd mass; the whole operator has no grading. This is the same collapse seen from the other side: the framework has one carrier where the construction has two factors.

**The mass.** The mass couples the two letters, and the framework writes it through the conjugation:
$$
D_{\mathrm{mass}}:\tilde{Ξ}\longmapsto m\,\overline{\tilde{Ξ}},
$$
equivalently $\xi D_{\mathrm{mass}}:\tilde{Ξ}\mapsto-\nu_mi\,\overline{\tilde{Ξ}}\,\vec e_z$, the chirality being a fixed right action. This is the framework's own mass, the one the two-sided Dirac equation carries. It is antilinear, it is not $\mathbb{B}_{\mathbb{R}}$-linear for $m\neq0$, and its square is the scalar
$$
D_{\mathrm{mass}}^2=\lvert m\rvert^2e_t,
\qquad
\xi D_{\mathrm{mass}}+D_{\mathrm{mass}}\xi=0 .
$$
Because it is antilinear it has no eigenvalues, and the spectrum statement of a finite Dirac operator has to be replaced by the square: the mass scale is $\lvert m\rvert$, and both parts of the field carry it. What the mass does to the Hermitian norm is fixed in the same way,
$$
\bigl\langle D_{\mathrm{mass}}\tilde{Ξ},D_{\mathrm{mass}}\tilde{Ξ}\bigr\rangle_*=\lvert m\rvert^2\bigl\langle\tilde{Ξ},\tilde{Ξ}\bigr\rangle_* .
$$
A finite Dirac operator in the standard sense is linear and self-adjoint; $D_{\mathrm{mass}}$ is neither, so it is a **candidate finite operator** and not a finite Dirac operator. Everything said below about its square, its oddness and its commutators is an algebraic statement about that candidate.

**The commutator with the algebra.** For $a\in\mathbb{B}_{\mathbb{R}}$ the mass term of the commutator is explicit and needs no array:
$$
[D_{\mathrm{mass}},a\cdot]\tilde{Ξ}
=\bigl(m\bar a-am\bigr)\bar{\tilde{Ξ}},
$$
where $\bar a$ is the coefficient conjugate. The asymmetry between $a$ and $\bar a$ is the whole content: the left action carries $a$ and the mass carries the conjugate, and it is because the two differ that the mass fails to commute with the algebra. The commutator vanishes exactly when $m\bar a=am$, that is, for $m\neq0$, exactly when $\bar a=a$. The elements fixed by the coefficient conjugation are those of the real sector $\mathbb{B}_{H}$, the elements whose four coefficients are real, and that set is not commutative: what the mass tolerates here is the real quaternion subalgebra and not an abelian one. The count differs from the one an array-based reading gives, where a dressed conjugation fixes a smaller set, and the difference is a property of the conjugation and not of the mass; the statement above is computed with the coefficient conjugation, which is the one the element formulation carries.

**The order of the gradient commutator.** The gradient term is *not* zeroth order, and this is the first place where the algebra meets its own coefficients. Because $a$ is a constant of the finite algebra, $\partial/\partial R_{\imath}(a\tilde{Ξ})=a\,\partial \tilde{Ξ}/\partial R_{\imath}$, so
$$
[i\tilde\nabla_\Phi,a\cdot]\tilde{Ξ}=i\sum_{\imath}[e_{\imath},a]\,\frac{\partial\tilde{Ξ}}{\partial R_{\imath}},
$$
which carries a derivative whenever $a$ fails to commute with the units. The principal symbol states the criterion exactly: the symbol of $\tilde\nabla_\Phi$ is multiplication by the element $\sum_{\imath}\zeta_{\imath} e_{\imath}$, so the commutator is bounded precisely when
$$
\Bigl[\sum_{\imath}\zeta_{\imath} e_{\imath},\,a\Bigr]=0\quad\text{for every }\zeta,
$$
that is, precisely when $a$ commutes with all four units. The centralizer of the units in $\mathbb{B}$ is the complex line $\mathbb{C}e_t$, and the three cases follow.

- A scalar multiplier $f$ commutes with the units, and the commutator is the zeroth-order $[i\tilde\nabla_\Phi,f\cdot]=i\,(\tilde\nabla_\Phi f)\cdot$, hence bounded. This is the classical statement for functions, and it is the reason the naive formula $[i\tilde\nabla_\Phi,a\cdot]=i\,(\tilde\nabla_\Phi a)\cdot$ holds for them and fails for the rest of the algebra.
- A non-central element $a\in\mathbb{B}_{\mathbb{R}}$ gives a first-order commutator, hence an unbounded one on the field-theoretic Hilbert space: the **bounded-commutator condition fails for the left action of the non-central elements**. On the finite carrier the condition is vacuous — every operator on a finite-dimensional space is bounded — so the failure is a statement about the square-integrable fields over spacetime, and not about the finite algebra. Note what makes it fail: in Connes' almost-commutative triple the continuum operator is $D_M\otimes I_F$ and carries no element of the finite algebra, so its commutators with the finite factor vanish. Here the coefficients of the gradient are themselves elements of the algebra and are four of them, and that is what turns the commutator first order.
- The right action passes: for a constant factor $[\tilde\nabla_\Phi,\cdot a]=0$ identically, and for a function the commutator is the bounded two-sided action $[\tilde\nabla_\Phi,\cdot f]\tilde{Ξ}=\sum_{\imath} e_{\imath}\tilde{Ξ}\,\partial f/\partial R_{\imath}$.

The asymmetry is the structural point. The four units are the coefficients of the gradient and elements of the algebra at once, so an action on the same side as the invertibles is seen by them; the side they do not see is the right one. The symbol check is exact and is read on the elements themselves: at $\zeta=(0.3,-0.7,1.1,0.4)$ the modulus of $[\sum_{\imath}\zeta_{\imath} e_{\imath},a]$, the square root of its quaternionic norm $\langle X\rangle_\natural=XX^{\natural}$, is $2.34$ for $a=\vec e_x$, $1.61$ for $a=\vec e_y$, and $2.61$ for $a=\vec e_z$ (the norms themselves are $5.48$, $2.60$, $6.80$), and exactly $0$ for $a=e_t$ and for the central scalars such as $ie_t$. The commutator is bilinear in $a$, so a general $a$ is a linear combination of these unit cases; the units are the meaningful scale-free comparison, and none of the three non-central units gives zero.

**The first-order condition.** With the candidate real structure read from $\flat$, written $J_{\flat}$ on the field, the condition is
$$
[[\mathcal{D},a\cdot],J_{\flat}b^{*}J_{\flat}^{-1}]=0.
$$
The two minus signs from $\flat=-{}^{*}$ cancel in the combination, so $J_{\flat}b^{*}J_{\flat}^{-1}$ is the right action $\cdot b$. The gradient then contributes nothing at all: its commutator with $a\cdot$ is again a left action, and a left action commutes with the right action $\cdot b$:
$$
\bigl[[i\tilde\nabla_\Phi,a\cdot],\cdot b\bigr]=0
$$
identically. Because $\flat$ is not a $*$-involution, this identity is an algebraic order-one condition with the right action, not the spectral-triple first-order axiom: the axiom requires $J$ to be a real structure, which $J_\flat$ is not. The condition is decided by the mass, and the mass gives one line,
$$
\bigl[[D_{\mathrm{mass}},a\cdot],\cdot b\bigr]\tilde{Ξ}
=\bigl(m\bar a-am\bigr)\bar{\tilde{Ξ}}\,\bigl(\bar b-b\bigr),
$$
so it holds exactly when one of the two multipliers is fixed by the conjugation — when $a$ or $b$ lies in the real sector $\mathbb{B}_{H}$. This is the element-level form of the axiom, and it differs from the array-based count in the size of the set and not in the shape of the failure: the condition isolates a proper subalgebra, and the subalgebra is the one the conjugation fixes.

The two candidates separate here, and they separate at different places.

- **The vector-like candidate** takes the mass to be $m$ times the identity action, with $m$ central and real, which is self-adjoint for the Hermitian form. Then $[mI,a\cdot]=0$ and
    $$
    \boxed{\;[[\mathcal{D},a\cdot],\cdot b]=0\quad\text{for all }a,b\in\mathbb{B}_{\mathbb{R}}\;}
    $$
    Both terms vanish exactly rather than approximately, so the condition holds for this candidate. The bounded-commutator condition of the previous paragraph still fails for its left action. Nor is the success free of charge: the mass is a multiple of the identity and commutes with the chirality, as does the gradient, so the whole operator is even, and this candidate has no odd part at all. The two candidates therefore fail different axioms: the vector-like one keeps the first-order condition and loses every grading, and the chiral one keeps the odd mass and loses the first-order condition outside the fixed subalgebra.
- **The chiral candidate** is the one above, with the mass through the conjugation. It keeps the odd finite part, $\{\xi,D_{\mathrm{mass}}\}=0$ exactly, and it satisfies the first-order condition whenever a multiplier is fixed by the conjugation. Its failure set is the complement of that subalgebra, and the failure is not a numerical accident: the mass is antilinear, so it can never commute with a left action that carries a complex scalar.

Neither candidate is a spectral triple. The vector-like candidate keeps a linear self-adjoint mass and satisfies the first-order condition, but it is even and has no odd part; the chiral candidate keeps the odd mass but its finite operator is antilinear and it fails first-order outside $\mathbb{B}_{H}$. The boxed identity is therefore not a solution of the axiom problem: it is what remains when the oddness that the finite geometry requires is discarded.

**What the candidate does not supply.** Five things are worth separating from what it does supply.

- The side on which the non-central elements can act is constrained. Bounded commutators hold for the right action and fail for the left, while the left action is the one a representation of the algebra uses. No single side carries both roles, and the obstruction in both cases is the same: the coefficients of the gradient are elements of the algebra.
- The operator has no grading on its own carrier. $\xi$ commutes with the gradient and anticommutes with the mass, so $\mathcal{D}$ is neither even nor odd under $\xi$; the grading of a full triple is $G_M\otimes\xi$, which grades the product of the manifold factor with the finite one, and not the finite factor alone.
- The candidate finite operator is antilinear. A spectral triple asks for a self-adjoint linear $D$. The algebra does carry linear odd actions, the two-sided ones whose right factor is $\vec e_x$ or $\vec e_y$, but their squares are negative multiples of the identity, since $\vec e_x^2=\vec e_y^2=-e_t$, so they cannot stand where a mass with a positive square stands. The framework's mass, whose square is $+|m|^2e_t$, is antilinear.
- The Hilbert space and the operator do not decide the finite geometry. In Connes' construction the finite algebra and the finite Dirac operator are constrained by the axioms and by the requirement that the spectral action reproduce the Standard Model; here the candidate finite operator is the framework's mass, and the finite algebra is $\mathbb{B}_{\mathbb{R}}$, but the constraints are not imposed and the particle content is not derived.
- The real structure is the algebra's real-form map rather than the carrier's quaternionic structure. The map is what the framework's $\flat$ gives, and the antilinear operator of square $-1$ is an additional datum; moreover $\flat$ is not a $*$-involution, so $J_\flat$ is not a real structure in the sense of the axioms. The next section states the difference and its consequence for the signs.

## The Real Structure and the KO-Dimension

The real structure is where the framework's algebra and the spectral triple's axioms meet, and the meeting is a sign.

**The real-form map.** The framework's real-form map is
$$
\flat=-{}^{*},
\qquad
\flat(\tilde Q)=-\tilde Q^{*},
$$
and its fixed space is the material sector $\mathbb{B}_{\Phi}$. It is conjugate-linear, because ${}^{*}$ is, and therefore an antilinear map on the algebra. Its square is computed directly:
$$
\flat(\flat(\tilde Q))
=\flat\bigl(-\tilde Q^{*}\bigr)
=-\bigl(-\tilde Q^{*}\bigr)^{*}
=\tilde Q,
$$
so
$$
\boxed{\;\flat^2=+1\;}.
$$
The map is therefore an involution of the underlying real vector space, so the candidate real structure has $\epsilon=+1$. It is **not** a $*$-involution of the algebra: the product rule carries a minus, as the next paragraph states, and a $*$-involution has no such sign. So $(\mathbb{B}_{\mathbb{R}},\flat)$ is not a $*$-algebra. The algebra's actual $*$-involution is ${}^{*}=\bar{\cdot}\circ{}^{\natural}$; the spectral-triple algebra, when one is specified, is $(\mathbb{B}_{\mathbb{R}},{}^{*})$, and $\flat$ is an additional antilinear map, not its involution. This was verified on explicit elements and is quoted in the established list below.

**The global minus and the order-one condition.** The map $\flat$ is $-1$ times the star anti-automorphism, and the product rule is
$$
(\tilde Q_1\tilde Q_2)^\flat
=-\tilde Q_2^\flat\tilde Q_1^\flat.
$$
On the field that map is the antilinear operator $J_{\flat}(\tilde{Ξ})=-\tilde{Ξ}^*$, of square $+1$, and the two minus signs cancel in the order-one combination:
$$
J_{\flat}b^{*}J_{\flat}^{-1}=\cdot b,
$$
the right action. The global minus is therefore immaterial for the first-order condition, but it must be kept in the signs of the algebra and in the product rule above. The identity $J_{\flat}b^{*}J_{\flat}^{-1}=\cdot b$ is an algebraic right-action identity. It is not the first-order axiom, because $J_{\flat}$ is not a real structure: $\flat$ is not a $*$-involution and $\epsilon''$ is not defined for it. The calculation is used below only in that algebraic sense.

**Two signs, and the one $\flat$ does not reach.** The sign of the square is $+1$. The sign of the commutation with the chirality is not available for $J_{\flat}$ at all: $\xi$ is a right action, while $J_{\flat}$ conjugates the coefficients by ${}^{*}$, which reverses that right action; the two compositions multiply the field on different sides, so $J_{\flat}\xi$ is neither $+\xi J_{\flat}$ nor $-\xi J_{\flat}$. A real structure must give a definite sign; $J_{\flat}$ gives none. The chirality-odd real structure therefore has to be built from an operator of the algebra that acts on the other side, and the Euclidean frame supplies one.

**The Euclidean candidate.** The Euclidean frame's four actions are
$$
E_4:\tilde{Ξ}\longmapsto i\tilde{Ξ}\vec e_x,
\qquad
E_{\imath}:\tilde{Ξ}\longmapsto-\vec e_{\imath}\tilde{Ξ}\vec e_y
\quad(k=1,2,3),
$$
and the four are not of one kind: $E_4$ is a right action, while the three $E_{\imath}$ act on both sides. All four are Hermitian, square to $+e_t$, and pairwise anticommute. Their product is the chirality,
$$
E_1E_2E_3E_4=\xi,
$$
a right action; the same four actions taken in the cyclic order $E_4E_1E_2E_3$ give $-\xi$, because moving $E_4$ past three anticommuting actions costs three signs. The sign of the product is the order and nothing else. The candidate for the charge conjugation is the left action
$$
C:\tilde{Ξ}\longmapsto-\vec e_z\tilde{Ξ}=E_1E_2,
\qquad
C^2=-e_t,
\qquad
[C,\xi]=0,
$$
which is anti-self-adjoint for the Hermitian form, $C^{*}=-C$.
The antilinear operator built from it is $J_C=CK$, with $K$ the coefficient conjugation, and because $C$ is coefficient-real,
$$
J_C^2=C\bar C=C^2=-1.
$$
The operator $C$ conjugates the four frame actions to themselves with a sign, and the signs are not uniform in this frame:
$$
CE_1C^{-1}=-E_1,
\quad
CE_2C^{-1}=-E_2,
\quad
CE_3C^{-1}=+E_3,
\quad
CE_4C^{-1}=+E_4.
$$
Two minus signs and two plus. Uniformity of those signs, not the sign of the square, is where this operator departs from the usual charge-conjugation convention.

Two of the three signs are reached here, and they come out as a pair. The chirality is a right multiplier by $-i\vec e_z$, so the coefficient conjugation sends it to its negative, $K\xi K^{-1}=-\xi$; and $C$ is coefficient-real, so $C\xi C^{-1}=\xi$ and
$$
J_C\xi J_C^{-1}=C\bar\xi C^{-1}=-\xi,
\qquad
\epsilon''=-1 .
$$
The sign is not an accident of the frame: an antilinear map changes frame by conjugating its defining action, $J\mapsto U^{-1}J\bar U$, and not by transforming its two factors separately, and with that rule $J_C^2$ and $J_C\xi J_C^{-1}$ are carried to themselves. Reading the sign off one factor alone, as though $J_C$ were a product of two linear maps, gives a different antilinear map and in general a different sign; that is why the sign is read from the operator's action and not from its factors.

Two properties of $J_C$ are then immediate. The operator $C$ preserves the Hermitian norm, so $J_C$ is an isometry; and $J_C^2=C\bar C=C^2=-1$ because $C$ is coefficient-real. A rescaling $J_C\mapsto\digamma_{\mathrm{cfm}} J_C$ with $\lvert\digamma_{\mathrm{cfm}}\rvert=1$ changes neither $J_C^2$, where the factor is $\lvert\digamma_{\mathrm{cfm}}\rvert^2=1$, nor $J_C\xi J_C^{-1}$, where the phase cancels. Both signs are therefore properties of the pair $(C,\xi)$, and the pair $(\epsilon,\epsilon'')=(-1,-1)$ is the $n\equiv2$ line of Connes' table, not the $n\equiv4$ one and not the $n\equiv6$ one, which has $\epsilon=+1$.

The data of $J_C$ are therefore partial: $(\epsilon,\epsilon'')=(-1,-1)$, while the sign $\epsilon'$ of $J_CD=\epsilon'DJ_C$ involves $D$ itself and is not computed. What is compared with the framework's $\flat$ is consequently $\epsilon$ alone, the sign of $J_C^2=C\bar C$, which for coefficient-real $C$ is the sign of $C^2$.

**The table.** The standard table, printed in *Spectral Triples and Noncommutative Geometry*, has the even rows

| $n\bmod8$ | $\epsilon=J^2$ | $\epsilon'$ in $JD=\epsilon'DJ$ | $\epsilon''$ in $J\xi=\epsilon''\xi J$ |
|---|---|---|---|
| $0$ | $+1$ | $+1$ | $+1$ |
| $2$ | $-1$ | $+1$ | $-1$ |
| $4$ | $-1$ | $+1$ | $+1$ |
| $6$ | $+1$ | $+1$ | $-1$ |

Four-dimensional Euclidean geometry is $n\equiv4$ with $(\epsilon,\epsilon',\epsilon'')=(-1,+1,+1)$, and the Standard-Model finite geometry is $n\equiv6$ with $(+1,+1,-1)$ (Chamseddine and Connes 2008). The rows are not interchangeable: $\epsilon$ alone separates the quaternionic four-dimensional row from the real Standard-Model row.

**What $C$ shows.** The pattern settles what $C$ is. $C$ has $C^2=-1$ and commutes with $\xi$, and its conjugation signs are not uniform; a charge conjugation proper is usually required to have a single sign for all four actions. In four dimensions the signs are $(\epsilon,\epsilon',\epsilon'')=(-1,+1,+1)$: the square is $-1$, and the chirality sign is $+1$. $C$ has the first but not the second, so it is not the four-dimensional charge conjugation. Its pair $(\epsilon,\epsilon'')=(-1,-1)$ is the $n\equiv2$ pattern, not the $n\equiv4$ or $n\equiv6$ one. The frame's $-1$ is therefore not a normalisation slip: it is a genuine quaternionic sign, but it belongs to the $n\equiv2$ row.

**The reconciliation.** The framework's $\flat^2=+1$ gives $\epsilon=+1$, which is the sign the Standard-Model finite factor carries at $n\equiv6$, not the quaternionic sign $\epsilon=-1$ that four-dimensional Euclidean geometry carries at $n\equiv4$. The difference is a fact about which object carries the conjugation rather than a relabelling. The algebra carries an antilinear operator of square $-1$ — the composition of $C$ with the coefficient conjugation — and it is this object, not the central circle, that supplies the minus. A central phase $\digamma_{\mathrm{cph}}$ cannot: composing $\flat$ with it gives
$$
(\digamma_{\mathrm{cph}}\flat)^2=\lvert\digamma_{\mathrm{cph}}\rvert^2\flat^2=+1.
$$
The exact relation between $\flat$ and the algebra's own antilinear operator of square $-1$ is not constructed here, and the article marks that as open. What is established is partial data: $\epsilon=+1$ for $\flat$, with $\epsilon''$ undefined, and $(\epsilon,\epsilon'')=(-1,-1)$ for $J_C$, with $\epsilon'$ not computed. Neither object is a KO-dimension.

**The consequence.** The biquaternion algebra's natural real-form map has the $+$ sign, the sign the Standard-Model finite factor carries; the quaternionic sign of four-dimensional geometry has to be carried by a second object, the left action $C$ composed with the conjugation, and even that object has the $n\equiv2$ chirality sign, not the $n\equiv4$ one. The algebra therefore supplies pieces of both patterns but no complete real structure of either. This is a precise statement about where the framework's data lives, and it is the kind of distinction the conventions article's separation of the levels is designed to keep straight: the algebra's map $\flat$, the antilinear operator of square $-1$, and the central phase are three different objects; the first supplies $\epsilon=+1$, the second supplies $\epsilon=-1$ and $\epsilon''=-1$, and the third supplies neither.

## The Spectral Dimension and the Heat Kernel

The triple's dimension is read from the operator's spectrum, and the framework's heat-kernel data are the same data. The computation is conditional: it presupposes an elliptic, self-adjoint (or at least symmetric) linear operator. The candidate is not self-adjoint for the Hermitian form and is not linear if the mass is antilinear, so what follows is the formal Euclidean-sector computation for the gradient, not a property of the candidate triple.

**Dimension from the spectrum.** If the eigenvalues $\eta_n$ of $D$ are ordered by magnitude, the spectral dimension is the $d$ for which the counting function grows as $N(\Lambda)\sim\Lambda^d$. The growth is a statement about the principal symbol, and the biquaternion gradient's is exact. The symbol of $\tilde\nabla_\Phi$ at real $\zeta$ is multiplication by the element $\sum_{\imath}\zeta_{\imath} e_{\imath}$, whose quaternionic norm is $\zeta_t^2+\zeta_x^2+\zeta_y^2+\zeta_z^2$: the four generators contribute $+\zeta_{\imath}^2$ each, because $e_t^2=+e_t$ and $\vec e_{\imath}^2=-e_t$ while $\vec e_{\imath}^{\natural}=-\vec e_{\imath}$. Hence
$$
\sigma\sigma^{\natural}=|\zeta|^2e_t,
$$
nonzero off $\zeta=0$, and the symbol is invertible there. Note that $\sigma^2$ is *not* a multiple of $e_t$ — its scalar part is $\zeta_t^2-|\vec\zeta|^2$ — so the ellipticity is read from the quaternionic norm, not from the square. It is the square that is scalar in the Euclidean frame, where the four actions anticommute: there $D=-i\sum_{\imath} E_{\imath}\partial/\partial R_{\imath}$ gives $D^2=-\sum_{\imath}\partial^2/\partial R_{\imath}^2$, of Laplace type, and the ${r'_t}^{-2}$ growth that gives $d=4$ is the symbol's and not an assumption. Equivalently the trace of the heat kernel grows as
$$
\boxed{\;\mathrm{Tr}\,\exp(-r'_t D^2)\;\sim\;{r'_{t}}^{-d/2}\quad(r'_t\to0^+)\;},
$$
and the coefficients of the small-$r'_t$ expansion are the Seeley–DeWitt coefficients $a_n$ of the determinant article, in its normalisation
$$
K(r'_t)\sim(4\pi r'_t)^{-d/2}\sum_{n\ge0}a_n\,{r'_{t}}^{n}.
$$
The dimension is the exponent of the prefactor $(4\pi r'_t)^{-d/2}$, of which $a_0$ is the constant part; the coefficient of the logarithmic divergence is $a_{d/2}$, which in four dimensions is $a_2$, the quantity the determinant and anomaly articles evaluate. So the two statements are one: the growth fixes $d=4$, and $d=4$ names which of their coefficients is the divergent one. The framework adds its multiplicity: the trace runs over the field, whose four complex dimensions multiply the density of eigenvalues, and the anisotropy of the level-2 metric does not enter because the heat-kernel statement is the Euclidean one, the Euclidean rotation being the framework's sector identification of the functional-integral article.

**What the framework contributes.** The dimension four is not derived from the algebra; it is the dimension of the manifold the operator differentiates. The framework's contribution is the same as in the determinant and anomaly articles: it names the space on which the trace is taken and counts its dimensions. It is worth saying plainly, because the spectral triple's literature sometimes reads a dimension out of a finite geometry, that here the finite carrier is four-complex-dimensional and the four-dimensionality comes from the differential operator in the Euclidean frame, where the square is Laplace-type.

**The finite part.** A finite spectral triple — one with finite-dimensional $\mathcal{H}$ and bounded $D$ — has a compact resolvent trivially and a spectral dimension zero, since its spectrum is finite. The biquaternion algebra's finite candidate therefore has spectral dimension zero. The zero is trivial; it is recorded only to separate the finite case from the continuum case. A *dimensionful* triple requires the algebra $C^\infty(M)\otimes\mathbb{B}$ and a first-order elliptic operator, and the framework's algebra alone does not give a four-dimensional spectral triple.

## The Distance Formula and the Metric as Output

The construction's most distinctive feature is that the metric is recovered from the operator, and the framework has its own version of the same move. The construction is stated for an admissible triple; the candidate does not supply one, so the comparison below is structural.

**The distance formula.** For a spectral triple with a commutative algebra the distance between two states is
$$
d(\xi_{\mathrm{alt}},\omega)
=\sup_{a\in\mathcal{A}}\bigl\{\lvert\xi_{\mathrm{alt}}(a)-\omega(a)\rvert:\lVert[D,a]\rVert\le1\bigr\},
$$
and for $\mathcal{A}=C^\infty(M)$ with $D$ the Dirac operator this reproduces the geodesic distance. The metric is therefore an *output* of the operator and the algebra, not an input. This is standard (Connes 1995; Connes and Marcolli 2008).

**The framework's analogous move.** The framework's metric is likewise an output: the Lorentzian sign pattern is not postulated but is the level-1 biquaternion norm read on the material sector with the time coefficient written $i r'_t$, and the minus sign comes from $i^2=-1$ alone. The two constructions are different — one recovers a distance from a non-commutative algebra, the other recovers a sign pattern from a biquaternion norm — but they have the same shape, and it is worth stating the similarity and its limit. The limit is that the framework's derivation is algebraic and finite-dimensional (the levels of the metric are the four complex coefficients of the biquaternion norm), whereas the spectral triple's is analytic and requires the operator's commutator norms. A reader should not conflate the two: the framework derives signs, not a distance, and the spectral triple derives a distance, not signs. The comparison is not an application of the distance formula to the candidate.

**The almost-commutative case.** If one takes $\mathcal{A}=C^\infty(M)\otimes\mathbb{B}_{\mathbb{R}}$, then the triple is almost commutative, and the distance formula recovers the product geometry $M\times F$ for a finite geometry $F$. Whether the biquaternion finite factor satisfies the axioms that select a physically interesting $F$ is the question of the next section, and this article does not answer it.

## Inner Fluctuations, Connections, and the Spectral Action

The model-building content of the construction is stated, and its status in this series is fixed. It is the standard neighbouring construction, not a computation for the candidate.

**Inner fluctuations.** A spectral triple admits a modification of the operator by an inner fluctuation,
$$
D\;\longrightarrow\;D_A=D+\sum_{\imath a_i\,[D,b_i],
$$
with $a_i,b_i\in\mathcal{A}$ and the sum self-adjoint, and the fluctuation is what plays the role of a connection. For $\mathcal{A}=C^\infty(M)$ it is a one-form and produces the Maxwell field; for an almost-commutative triple it produces the Yang–Mills fields and the Higgs field. The symmetry group is read off from the unitaries of the algebra modulo the central phase, which acts as a multiple of the identity and is not seen by the states. This is standard (Connes 1996; Chamseddine and Connes 1997) and is cited.

**The spectral action.** The bosonic action of the Chamseddine–Connes program is the spectral action
$$
S_{\mathrm{spec}}=2\,\mathrm{Sc}\,f\!\left(\frac{D_A}{\Lambda}\right),
$$
which expands in the heat-kernel coefficients as the sum of the volume term, the Einstein–Hilbert term, the Yang–Mills terms, and the scalar potential, with the coefficients read from the $a_n$ of the previous section; the expansion is the standard result of the Chamseddine–Connes program. This is the standard construction, cited. It is not a computation for the biquaternion candidate, because the spectral action presupposes an admissible triple and the candidate is not one. The framework's connection to it is exactly the heat-kernel connection: the same coefficients that the functional-determinant and conformal-anomaly articles evaluate expand the spectral action. This is a genuine structural link, and it is the reason the spectral triple is included among the limits articles at all.

**Two grounds for refusing it, and what they leave standing.** Boyle and Farnsworth decline the spectral action for two reasons. The relations it predicts among the Standard-Model couplings, the gravitational ones included, do not agree with the measured values; and the relations are not preserved by the renormalisation group, so they cannot be read as predictions of a low-energy theory. Both are statements about the trace as a functional on a space of operators. Neither is a statement about the heat-kernel coefficients. The coefficients used in [The Functional Determinant in Biquaternionic Form](the-functional-determinant-in-biquaternionic-form.html) and [The Conformal Anomaly in Biquaternionic Form](the-conformal-anomaly-in-biquaternionic-form.html) are the Seeley–DeWitt coefficients at a fixed background: they fix no ratio between two scales and predict no coupling. The objection removes the trace's use as a predictive principle and leaves the expansion intact, which is the only use this series makes of it.

**The framework's status regarding it.** The series does not construct the Standard Model from the biquaternion candidate, and this article does not either. The connection and particle-physics categories are the appropriate place for the symmetry group, the fermion content, and the anomaly-cancellation conditions, and the almost-commutative triple's axioms would have to be checked there. What this article establishes is that the framework's objects can be assembled into a candidate triple, that the algebra's real-form map has $\epsilon=+1$ while the quaternionic sign needs a second object, that no KO-dimension follows, and that the heat-kernel coefficients the framework already uses are the spectral action's coefficients.

## The Almost-Commutative Construction and the Finite Geometry

The physical form of a spectral triple is almost commutative, and the framework's mass term would sit where the finite geometry's operator belongs if it were admissible. It is not: it is antilinear, so the standard product geometry does not apply as stated. This section states the standard construction, then the conditional identification.

**The product geometry.** An almost-commutative triple takes the algebra, Hilbert space, and operator as
$$
\mathcal{A}=C^\infty(M)\otimes\mathcal{A}_F,
\qquad
\mathcal{H}=L^2(M)\otimes\mathcal{H}_F,
\qquad
D=D_M\otimes I_F+G_M\otimes D_F,
$$
with $D_M$ the Dirac operator of the manifold, $G_M$ the chirality of its manifold factor, written with a capital to distinguish it from the finite chirality $\xi$, $\mathcal{H}_F=\mathbb{B}$, $D_F$ the finite Dirac operator of the standard product geometry (the candidate finite operator would be $D_{\mathrm{mass}}$ if antilinearity were admitted), and the second term the only coupling to the finite geometry. The two gradings must not be confused: $G_M$ grades the manifold factor, while $\xi$ grades the two parts of the finite field, and it is $G_M$ that makes $D$ odd. The construction's content is in the two fluctuation channels: inner fluctuations of $D_M$ give the connections, and the off-diagonal part of $D_F$ gives the scalar (Higgs) field, while the spectral action of the previous section expands the whole in the heat-kernel coefficients. This is the standard almost-commutative framework (Connes 1996; Chamseddine and Connes 1997).

**The candidate finite operator is the framework's mass term.** For the biquaternion candidate, $\mathcal{A}_F=\mathbb{B}_{\mathbb{R}}$ and $\mathcal{H}_F=\mathbb{B}$, and the candidate finite operator is the mass of the section *The Biquaternion Candidate*,
$$
D_{\mathrm{mass}}:\tilde{Ξ}\longmapsto m\,\overline{\tilde{Ξ}},
\qquad
\xi D_{\mathrm{mass}}+D_{\mathrm{mass}}\xi=0 .
$$
The requirement that the candidate be odd under the chirality — that it anticommute with $\xi$ — is met, and it is met for the structural reason stated there: the mass acts through the conjugation, which anticommutes with the chirality, $\mathcal{Q}_{\mathrm{op}}\xi=-\xi\mathcal{Q}_{\mathrm{op}}$, and that is what makes it odd. This was verified explicitly: the anticommutator vanishes identically, and $D_{\mathrm{mass}}^2=\lvert m\rvert^2e_t$ gives one mass scale $\lvert m\rvert$, carried by both parts. The algebraic identification is exact: **the series' off-diagonal mass is the candidate finite operator in the almost-commutative construction**, and it is odd under the chirality because it couples the two chirality parts. It is not a finite Dirac operator in the standard sense, because it is antilinear; the identification is conditional on admitting an antilinear finite operator, which the standard formalism does not. It does **not** couple two copies of the algebra: a copy label is not a chirality, and the mass does not see one.

**Consequences.** Three consequences follow and are worth stating.

- The framework's mass term would not be an added ingredient; it would be the finite part, and the product structure would relate the mass to the chirality. The conditional is the point: the mass is a candidate, not an admissible finite operator.
- The connections are inner fluctuations of $D_M$ and the scalar field is the off-diagonal part of $D_F$, so the framework's connection and mass content sit in the two channels the construction provides, without a further postulate.
- The symmetry group would be the unitaries of the algebra modulo the central phase, which acts as a scalar and is invisible on states. The unitaries are taken with respect to the algebra's $*$-involution, which is ${}^{*}$, not $\flat$. Under ${}^{*}$ the unitaries of $\mathbb{B}$ are $\mathrm{U}(2)$, and the quotient by the central $\mathrm{U}(1)$ is $\mathrm{PU}(2)\cong\mathrm{SO}(3)$, which is not the Standard-Model group. The computation $u^{\flat}u=e_t$ is not the unitary condition of a $C^{*}$-algebra, because $\flat$ is not a $*$-involution; written out it reads $-u^{*}u=e_t$, that is $u^{*}u=-e_t$, which no element satisfies. It records only that $\flat$ has no positive-definite unitary group, and it reinforces that $(\mathbb{B}_{\mathbb{R}},\flat)$ is not a $C^{*}$-algebra. The group discussion is heuristic and belongs to the connection/model-building category, not to the obstruction analysis.

**The scale.** The finite operator's entries have the dimensions of mass, and the spectral action's expansion builds the scalar potential out of them, so the framework's $m$ is the finite geometry's scale. In the Standard-Model triple this is the mechanism that ties the scalar sector to the finite geometry instead of postulating it, and it produces, at tree level, a relation between the Higgs mass and the connection couplings at the unification scale. Whether the biquaternion factor produces a comparable relation is not computed here; what is established is only that $m$ is where a finite geometry's scale would sit. This paragraph is a comparison with the model-building literature, not a result about the candidate.

**One geometry or several, and where the framework stands.** The automorphism group of the product algebra decides how many geometries the construction carries. For $\mathcal{A}_F$ simple, $\mathrm{Aut}(\mathcal A)$ is $G\rtimes\mathrm{Diff}(M)$ with $G$ the group of maps from $M$ into $\mathrm{Aut}(\mathcal A_F)$: one diffeomorphism group, one metric, and a Yang–Mills theory with symmetry group $\mathrm{Aut}(\mathcal A_F)$ coupled to gravity. For $\mathcal{A}_F$ a sum of simple ideals, $\mathrm{Aut}(\mathcal A)$ contains one copy of $\mathrm{Diff}(M)$ per ideal, and the source that assembles the Standard Model this way records that as an open question about multi-metric gravity. The count is the number of simple ideals, and the framework is on the small side of it: $\mathbb{B}=M_2(\mathbb C)$ is simple, the operator layer $M_4(\mathbb C)$ is simple, and the Hermitian part of that layer is the single Jordan algebra $J_4(\mathbb C)$ of dimension sixteen, against the four ideals $J_3(\mathbb C)\oplus J_2(\mathbb C)\oplus S_2\oplus\mathbb{R}$ of the Standard-Model case and the three $J_{2,L}(\mathbb C)\oplus J_{2,R}(\mathbb C)\oplus J_4(\mathbb C)$ of the Pati–Salam case. The qualification is the one this series carries throughout: the framework does not obtain its group as $\mathrm{Aut}(\mathcal A_F)$, because the group acts on a declared copy of the carrier. It passes this count by not posing the question the count answers, and the single geometry is bought with that declaration. This is a count of simple ideals in the neighbouring constructions, not a construction of the framework's geometry.

### A Pseudo-Riemannian Structure, and What It Would Cost

**The object.** In the non-commutative-geometry literature a finite geometry may be equipped with a further structure $\beta$, an operator that fixes a *signature* on the finite Hilbert space — it says which directions are time-like and which space-like. It is not one of the axioms; it is an optional refinement, and it is very restrictive. The result reported there for Pati–Salam models is that on the full algebra $\mathbb H_L\oplus\mathbb H_R\oplus M_4(\mathbb C)$ no admissible $\beta$ exists unless the algebra is reduced, and the reduction removes the off-diagonal leptoquark directions together with the off-diagonal Yukawa block; on the reduced algebra exactly one $\beta$ survives, and it separates the lepton line from the three adjoint directions.

**Why this candidate cannot adopt it.** It has no admissible real structure, and it fails the first-order condition, so $\beta$ cannot be formulated here as the literature formulates it. The result is therefore recorded as a statement about the class of models this framework sits next to, not as a constraint on the framework.

**What can be stated, and needs none of that.** The carrier's compact group is $\mathrm{SU}(4)$, and $\mathfrak{su}(4)$ and $\mathfrak{su}(1,3)$ — the second preserving $\operatorname{diag}(1,-1,-1,-1)$ — are two real forms of $\mathfrak{sl}(4,\mathbb C)$ with the same dimension, $15$, and the same maximal compact subalgebra, $9$. The nine are the eight gluons and $B-L$; the remaining six are compact in $\mathfrak{su}(4)$ and non-compact in $\mathfrak{su}(1,3)$, where the non-compact part is $i$ times those six. So:

$$
\mathfrak{su}(4)=\underbrace{9}_{\text{compact in both}}\oplus\underbrace{6}_{\text{compact here only}},\qquad
\mathfrak{su}(1,3)=9\oplus i\cdot 6 .
$$

**Any structure that fixes a signature on this carrier selects the second real form, and selecting it is exactly the statement that the six are not made local.** In this language the leptoquark count is a compactness count: the leptoquarks are the directions that are compact in the compact real form and non-compact in the pseudo-unitary one.

**And the choice is not free.** The six halves lie in $\mathfrak{su}(4)$ but not in $\mathfrak{su}(1,3)$, and no scalar multiple of one does, because each is half spatial block and half leptoquark coset while the $i$-rotation that maps the coset into the pseudo-unitary form cannot map a mixture. A signature condition on this carrier would therefore remove the six halves as well as the leptoquarks. That is why the models in which $\beta$ is imposed place the weak generators on a different index from the spatial ones; on one $M_4(\mathbb C)$, with both actions on the same four coordinates, they overlap, and the overlap has a price.

**A parity theorem, and the declaration it defends.** A second result from the same literature: in almost-commutative Yang–Mills–Higgs models parity cannot be broken spontaneously, because Poincaré duality forbids it. If that holds, a left–right asymmetric fermion spectrum cannot come from a vacuum expectation value — it can only be declared. That is the shape of this framework's own move, since the chiral assignment is declared and not derived, and it is worth recording that in that class of models the declaration is not a shortcut but the only option. The caveat is the one above: this candidate's triple is not in that class, so the statement is an analogy and not a theorem about it.

## What Is Established and What Is Interpretation

**Established (framework and algebra).**

- The biquaternion candidate: algebra $\mathbb{B}_{\mathbb{R}}$ (or $C^\infty(M)\otimes\mathbb{B}_{\mathbb{R}}$), Hilbert space the completion of $\mathbb{B}$ in the Hermitian form, operator $\mathcal{D}=i\tilde\nabla_\Phi+D_{\mathrm{mass}}$. The Hilbert space and the operator are the series' own objects, and no new structure is introduced. **It is a candidate and not a spectral triple:** $\tilde\nabla_\Phi^{\dagger}=-(\tilde\nabla_\Phi)^{\natural}$, so $i\tilde\nabla_\Phi$ is not self-adjoint for the Hermitian form (the criterion asks for anti-Hermitian coefficients, which $ie_t$ is and the three $i\vec e_{\imath}$ are not), and the mass $D_{\mathrm{mass}}$ is antilinear.
- The framework's real-form map satisfies $\flat^2=+1$ exactly: $\flat(\tilde Q)=-\tilde Q^{*}$ gives $\flat(\flat(\tilde Q))=\tilde Q$; verified on explicit elements, so the candidate real structure $J_{\flat}$ has $\epsilon=+1$. The map is an involution of the underlying real vector space, not a $*$-involution: its product rule is $(\tilde Q_1\tilde Q_2)^\flat=-\tilde Q_2^\flat\tilde Q_1^\flat$, and a $*$-involution has no such minus. So $(\mathbb{B}_{\mathbb{R}},\flat)$ is not a $*$-algebra, and $J_\flat$ is not a real structure in the sense of the axioms. On the field the two minus signs cancel in $J_{\flat}b^{*}J_{\flat}^{-1}=\cdot b$, the right action; that is an algebraic order-one identity, not the first-order axiom. The chirality sign is not defined for $J_{\flat}$: $J_{\flat}\xi$ is neither $+\xi J_{\flat}$ nor $-\xi J_{\flat}$.
- The Euclidean frame's antisymmetric operator of square $-1$ is $C:\tilde{Ξ}\mapsto-\vec e_z\tilde{Ξ}=E_1E_2$ in the frame $E_4:\tilde{Ξ}\mapsto i\tilde{Ξ}\vec e_x$, $E_{\imath}:\tilde{Ξ}\mapsto-\vec e_{\imath}\tilde{Ξ}\vec e_y$. The four frame actions are Hermitian, square to $+e_t$, and pairwise anticommute; their product is the chirality, $E_1E_2E_3E_4=\xi$, while the other cyclic order gives $-\xi$, $E_4E_1E_2E_3=-\xi$; $C$ is anti-self-adjoint for the Hermitian form, $C^2=-e_t$, and $[C,\xi]=0$. $C$ conjugates each frame action to itself up to sign, and the signs are not uniform in this frame: $-,-,+,+$. The antilinear operator $J_C=CK$ therefore has $J_C^2=C^2=-1$ and $J_C\xi=-\xi J_C$, the partial pair $(\epsilon,\epsilon'')=(-1,-1)$. Both signs are fixed by the pair $(C,\xi)$ alone: they are invariant under a rescaling of $J$ and under a change of frame, so neither is a normalisation. $\epsilon'$ is not computed, because it involves $D$. The pair is the $n\equiv2$ pattern, not the $n\equiv4$ pattern (which is $(-1,+1,+1)$) and not the $n\equiv6$ pattern (which is $(+1,+1,-1)$). The framework's own sign is $\epsilon=+1$, the sign the Standard-Model finite factor carries at $n\equiv6$, not the quaternionic sign $\epsilon=-1$ of four-dimensional geometry; the quaternionic sign can come only from an antilinear operator of square $-1$, which the algebra carries as $C$ composed with the conjugation, not from a central phase, since composition with a central phase leaves $\epsilon=+1$. **No KO-dimension is established; the data are partial.**
- The order of the gradient commutator is decided by the algebra's own coefficients: $[i\tilde\nabla_\Phi,a\cdot]=i\sum_{\imath}[e_{\imath},a]\partial/\partial R_{\imath}$ is zeroth order exactly when $a$ commutes with all four units, so the left action of the non-central elements fails the bounded-commutator condition and only the central scalars and the functions pass it. The right action passes it identically for a constant factor and by a two-sided action for functions. The symbol check is exact: at $\zeta=(0.3,-0.7,1.1,0.4)$ the quaternionic norm $\langle X\rangle_\natural=XX^\natural=\sum_\imath X_\imath^2$ of $X=[\sum_{\imath}\zeta_{\imath} e_{\imath},a]$ is $137/25=5.48$ for $\vec e_x$, $13/5=2.60$ for $\vec e_y$, $34/5=6.80$ for $\vec e_z$, with square roots $2.34,1.61,2.61$, and exactly $0$ for $e_t$ and $ie_t$. The commutator is bilinear in $a$, so a general $a$ is a linear combination of these unit cases; only the units give a scale-free comparison.
- The first-order condition is decided by the mass, and the mass gives one line. The gradient contributes nothing, because its commutator is a left action and a left action commutes with a right one: $[[i\tilde\nabla_\Phi,a\cdot],\cdot b]=0$ identically. The mass contributes $[[D_{\mathrm{mass}},a\cdot],\cdot b]\tilde{Ξ}=(m\bar a-am)\bar{\tilde{Ξ}}(\bar b-b)$, so the condition holds exactly when $a$ or $b$ is fixed by the conjugation, that is, when one of the two lies in the real sector $\mathbb{B}_{H}$. The set is a subalgebra and it is not commutative. This is an algebraic condition, not the axiom: neither candidate is a spectral triple, the vector-like one because it has no odd part and the chiral one because its finite operator is antilinear.
- The mass, being the conjugation composed with the mass scale, is odd under the chirality: $\{\xi,D_{\mathrm{mass}}\}=0$ (verified, residual $0$); $\mathcal{D}$ on $\mathbb{B}$ is neither even nor odd under $\xi$, since the gradient is even and the mass odd. The finite candidate $(\mathbb{B}_{\mathbb{R}},D_{\mathrm{mass}})$ has an odd mass; the grading of a full triple would be $G_M\otimes\xi$ with $G_M$ the manifold chirality. The oddness of a two-sided action is decided by its right factor: $\xi$ commutes with $\cdot e_t$ and $\cdot\vec e_z$ and anticommutes with $\cdot\vec e_x$ and $\cdot\vec e_y$, while every left action is even. The framework's odd mass is not a two-sided action but the conjugation, and its oddness is $\mathcal{Q}_{\mathrm{op}}\xi=-\xi\mathcal{Q}_{\mathrm{op}}$.
- The series' off-diagonal mass is the **candidate finite operator**, not a finite Dirac operator in the standard sense: $D_{\mathrm{mass}}:\tilde{Ξ}\mapsto m\overline{\tilde{Ξ}}$ on $\mathbb{B}$ anticommutes with the chirality $\xi$ and satisfies $D_{\mathrm{mass}}^2=\lvert m\rvert^2e_t$, with the single mass scale $\lvert m\rvert$ carried by both parts, both by inspection in the element form. As an antilinear operator it has no eigenvalues, and the square is the invariant statement. The framework's mass would be the almost-commutative triple's finite part if antilinearity were admitted; in the standard formalism it is not.
- The finite carrier is four-complex-dimensional and its finite candidate has spectral dimension zero; the zero is trivial, and a dimension-four triple requires the almost-commutative algebra and a first-order elliptic operator. The spectral dimension is the exponent of the growth and $a_{d/2}$ the coefficient of the logarithmic divergence in one and the same small-$r'_t$ expansion.
- The framework's metric-as-output (the signs from the level-1 form on the material sector) and the triple's distance formula (a distance from $D$) are similar in shape and different in content; the framework derives signs, not a distance.

**Standard, and transcribed.**

- The definition of a spectral triple; the compact-resolvent and bounded-commutator conditions; the axioms of dimension, regularity, finiteness, reality, first order, orientability, and Poincaré duality.
- The KO-dimension table with the even rows $(+1,+1,+1)$ at $n\equiv0$, $(-1,+1,-1)$ at $n\equiv2$, $(-1,+1,+1)$ at $n\equiv4$, and $(+1,+1,-1)$ at $n\equiv6$, and the Standard-Model row at $n\equiv6$ (Chamseddine and Connes 2008).
- The requirement that a finite Dirac operator be linear and self-adjoint; the Euclidean frame's operator $C$ with $C^2=-1$, and $J_C=CK$ with $J_C^2=-1$ and $J_C\xi=-\xi J_C$.
- The spectral dimension as the heat-kernel growth; the Seeley–DeWitt expansion.
- The distance formula and the metric reconstruction theorem.
- Inner fluctuations, the symmetry group from the algebra's unitaries, the spectral action, and its heat-kernel expansion.
- Almost-commutative triples and product geometries; the two fluctuation channels (connections from $D_M$, the scalar from $D_F$); the oddness of $D_F$ under the chirality; the finite scale appearing in the scalar potential.

**Interpretation.**

- Reading the framework's metric-as-output and the triple's distance formula as analogous moves is the framework's presentation; the two constructions are different and the article says so.
- Regarding the biquaternion candidate as the algebraic interpretation of the framework's objects, rather than as a model-building tool, is this article's placement of the subject.
- The model-building comparisons — the $\mathrm{PU}(2)$ group, the pseudo-Riemannian $\beta$-structure, and the parity theorem — are heuristic and are not results about the candidate.

**Open.**

- Whether $C^\infty(M)\otimes\mathbb{B}_{\mathbb{R}}$ with the framework's Dirac operator satisfies orientability and Poincaré duality is not checked here. Orientability would require exhibiting a Hochschild cycle representing the volume form, and Poincaré duality the non-degeneracy of the intersection form on the $K$-theory — neither is attempted here.
- Which algebra and which side make a triple work is not settled. The functions pass the bounded-commutator condition and the non-central elements do not, in the left reading; the right reading is not a representation of the algebra on the field. The corpus's two-sided operator theory is the natural place to look for the algebra that acts on the side the units do not see, and no such algebra is constructed here.
- Whether the finite geometry selected by the biquaternion algebra is physically interesting — and whether the series' symmetry group content can be recovered as inner fluctuations — is a connection-category question and is not addressed.
- Whether the candidate can use a positive-definite form at all. The candidate operator is not self-adjoint for the Hermitian form — $ie_t$ is anti-Hermitian and the three $i\vec e_{\imath}$ are not anti-Hermitian — while it is self-adjoint for the Dirac form, which is indefinite. A spectral triple needs a self-adjoint $D$ on a Hilbert space, so either a different frame or a different form is needed, and the algebra does not decide which.
- Whether a finite operator that couples the two chirality parts can be linear. The algebra's linear odd actions exist, but they square to $-|m|^2e_t$; the framework's mass squares to $+|m|^2e_t$ and is antilinear. Whether a linear rewriting exists on some other carrier, and what it costs, is not settled here.
- The exact relation between the algebra's real-form map $\flat$ and the algebra's antilinear operator of square $-1$ is stated qualitatively and is not constructed explicitly. In particular, the sign $\epsilon'$ of $JD=\epsilon'DJ$ is not computed.
- Whether the candidate admits a real structure with a complete sign triple is not settled. The algebra does admit the $*$-involution ${}^{*}$, but $\flat$ is not a $*$-involution, and $J_C$ supplies only $(\epsilon,\epsilon'')=(-1,-1)$.

## Summary

The article assembles the candidate $(\mathbb{B}_{\mathbb{R}},\mathcal{H},\mathcal{D})$, with $\mathcal{H}$ the completion of the algebra under the Hermitian form
$$
\langle\tilde{Ξ},\tilde{Ξ}\rangle_*=\mathrm{Sc}\bigl(\tilde{Ξ}^*\tilde{Ξ}\bigr),
$$
and the operator is the framework's Dirac operator,
$$
\mathcal{D}=i\tilde\nabla_\Phi+D_{\mathrm{mass}},
$$
with the mass $D_{\mathrm{mass}}:\tilde{Ξ}\mapsto m\overline{\tilde{Ξ}}$, which couples the two chirality parts through the conjugation. The field is an element $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$, and the two letters are the whole of the chirality. **No spectral triple is obtained as stated.** The candidate fails self-adjointness for the Hermitian form, bounded commutators for the non-central left action, the first-order condition outside $\mathbb{B}_H$, and the grading of its own carrier; the mass is antilinear and is not a finite Dirac operator in the standard sense.

The algebra's real-form map is $\flat=-{}^{*}$, with
$$
\flat^2=+1,
$$
antilinear, so the candidate real structure $J_{\flat}$ has $J_{\flat}^2=+1$, that is $\epsilon=+1$. It is an involution of the underlying real vector space but not a $*$-involution: the product rule carries a minus, $(\tilde Q_1\tilde Q_2)^\flat=-\tilde Q_2^\flat\tilde Q_1^\flat$. So $J_\flat$ is not a full real structure, and its $\epsilon''$ is undefined. The Euclidean frame's operator gives $J_C=CK$ with $J_C^2=-1$ and $J_C\xi=-\xi J_C$, the partial pair $(\epsilon,\epsilon'')=(-1,-1)$. In the standard table, four-dimensional Euclidean geometry is $n\equiv4$ with $(-1,+1,+1)$ and the Standard-Model finite geometry is $n\equiv6$ with $(+1,+1,-1)$; the pair $(-1,-1)$ is the $n\equiv2$ pattern. The sign $\epsilon'$ is not computed, so **no KO-dimension is established**. What is established is partial data: $\flat$ supplies $\epsilon=+1$, the sign of the Standard-Model finite factor, while $J_C$ supplies the quaternionic sign $\epsilon=-1$ of four-dimensional geometry but not its $\epsilon''=+1$, supplying $\epsilon''=-1$ instead.

Three of the four failures have one reason: the coefficients of the gradient are elements of the algebra. The bounded-commutator condition holds for the functions and fails for the non-central elements under the left action, while the right action passes it but is not a representation on the field. The first-order condition holds for the vector-like candidate, whose mass is a multiple of the identity, but that candidate has no odd part; for the chiral candidate it holds exactly on the pairs in which one of the two multipliers is fixed by the conjugation, that is, on the real sector $\mathbb{B}_{H}$. Neither candidate is a spectral triple. The grading itself is the finite chirality $\xi$, the right action by $-i\vec e_z$, which commutes with the gradient and anticommutes with the mass, so the finite candidate has an odd mass while the whole operator on $\mathbb{B}$ is graded by nothing, and a graded triple would need $G_M\otimes\xi$. The fourth failure is self-adjointness: $\mathcal{D}$ is self-adjoint only for the indefinite Dirac form, not for the Hermitian one. The framework's mass is antilinear, so it is not a finite Dirac operator in the standard sense; the algebra's linear odd actions have negative squares, $-|m|^2e_t$, so they are not the mass.

The spectral dimension is read from the heat-kernel growth $\mathrm{Tr}\,\exp(-r'_t D^2)\sim {r'_{t}}^{-d/2}$ and coincides with the Seeley–DeWitt data of the determinant and anomaly articles, giving $d=4$ for the almost-commutative triple and $d=0$ for the bare finite algebra. The computation is conditional on an elliptic self-adjoint linear operator, which the candidate is not; it is the formal Euclidean-sector statement. The distance formula's metric-as-output is the spectral triple's counterpart of the framework's signs-as-output, similar in shape and different in content. Inner fluctuations, the symmetry group, and the spectral action $2\,\mathrm{Sc}\,f(D_A/\Lambda)$ are the standard neighbouring construction, cited and not developed here.

## Appendix A: The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. A gamma is an array in a chosen basis and not an object of the algebra; the arrays below are written in the basis of the four units, and no statement in this article depends on the choice.

This appendix is a comparison with the literature and is not load-bearing for the obstruction analysis. This article needs no gamma matrix, and they are collected here only for comparison, as a frame of $\mathrm{Cl}_{1,3}(\mathbb{C})=M_4(\mathbb{C})$ and not as a different algebra.

Each gamma is the array, in the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ of the algebra over $\mathbb{C}$, of one two-sided action:

$$
\gamma_0:\tilde{Ξ}\longmapsto ie_t\tilde{Ξ}\vec e_x,\qquad
\gamma_1:\tilde{Ξ}\longmapsto i\vec e_x\tilde{Ξ}\vec e_y,\qquad
\gamma_2:\tilde{Ξ}\longmapsto i\vec e_y\tilde{Ξ}\vec e_y,\qquad
\gamma_3:\tilde{Ξ}\longmapsto i\vec e_z\tilde{Ξ}\vec e_y,\qquad
\gamma_5:\tilde{Ξ}\longmapsto-ie_t\tilde{Ξ}\vec e_z.
$$

They satisfy $\gamma_0^2=I_4$, $\gamma_{\imath}^2=-I_4$, $\gamma_5^2=I_4$, $\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4$ with $\varepsilon=(1,-1,-1,-1)$, $\{\gamma_5,\gamma_{\imath}\}=0$, and $\gamma_0\gamma_1\gamma_2\gamma_3=-i\gamma_5$; $\gamma_0$ and $\gamma_5$ are Hermitian and the three vector generators anti-Hermitian, and the pattern of squares is the sign pattern $(+,-,-,-)$ of the corpus. All of it is checked in Appendix B.

$\gamma_5$ is the chiral right action written as an array. The chirality of the body is right multiplication by $-i\vec e_z$, and $\gamma_5$ multiplies by $-i\vec e_z$ as well, from the right; the factor $e_t$ in front changes nothing, $e_t$ being the identity of the algebra. The central grading is a different object, $\chi=i\tilde{Ζ}_{\mathrm{ad}}=e_+-e_-$, the difference of the two central idempotents of the complexified algebra, with $\chi^2=e_t$ while $\tilde{Ζ}_{\mathrm{ad}}$ itself is a root of $-1$.

The dictionary is complex-linear. Writing $c(M)$ for the coefficient array of $M$ in the basis of the sixteen products, a single product is a pure tensor, the products form the seven-dimensional cone $\operatorname{rank}c(M)\le1$, and a general element is a sum of at most four, with $\ell(M)=\operatorname{rank}c(M)$.

The four generators of the Euclidean frame all square to $+1$, so over $\mathbb{R}$ they generate $\mathrm{Cl}_{4,0}\cong M_2(\mathbb{H})$. The real operators of *The Majorana Equation in Biquaternionic Form* are right multiplication by $\vec e_x$ and the three maps $\tilde{Ξ}\mapsto\vec e_{\imath}\tilde{Ξ}\vec e_y$, one of square $-1$ and three of square $+1$, and those generate $\mathrm{Cl}_{3,1}\cong M_4(\mathbb{R})$; the Euclidean frame is that frame with the first multiplied by $i$ and the three spatial operators negated. The corpus's $\mathrm{Cl}_{1,3}$ generators are $i$ times those, with the opposite pattern of squares, and $\mathrm{Cl}_{1,3}\cong M_2(\mathbb{H})$. The gammas are the same operators with the powers of $i$ collected — $\gamma_0$ is $E_4$ and $\gamma_{\imath}$ is $-iE_{\imath}$ — so they carry the Minkowski pattern of squares: this is the frame of the body's $\xi$, not a second algebra.

## Appendix B: Explicit Checks

The checks are stated so that they can be repeated. The algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, the multiplication $\vec e_x\vec e_y=\vec e_z$ cyclic with $\vec e_{\imath}^2=-e_t$, coefficient conjugation $\bar{\cdot}$, quaternion conjugation ${}^{\natural}$, ${}^{*}=\bar{\cdot}\circ{}^{\natural}$, and $\flat=-{}^{*}$. The Hermitian form is $\langle X,Y\rangle_*=\mathrm{Sc}(X^*Y)=\sum_\imath \bar X_\imath Y_\imath$, and the quaternionic norm is $\langle X\rangle_\natural=XX^{\natural}=\sum_\imath X_\imath^2$.

| Check | Statement | Result |
|---|---|---|
| Involution | $\flat(\flat(\tilde Q))=\tilde Q$ | holds on the basis; random residual $<10^{-13}$ |
| Twisted product | $(\tilde Q_1\tilde Q_2)^\flat=-\tilde Q_2^\flat\tilde Q_1^\flat$ | holds on the basis; random residual $<10^{-13}$ |
| Charge conjugation | $C^2=-e_t$, $[C,\xi]=0$, $C^*=-C$ | residual $0$ |
| Frame squares | $E_{\imath}^2=e_t$, $E_4^2=e_t$, $E_{\imath}^*=E_{\imath}$ | residual $0$ |
| Frame anticommutation | $E_iE_j+E_jE_i=0$ for $i\ne j$ | residual $0$ |
| Frame product | $E_1E_2E_3E_4=\xi$, $E_4E_1E_2E_3=-\xi$ | residual $0$ |
| Conjugation signs | $CE_1C^{-1}=-E_1$, $CE_2C^{-1}=-E_2$, $CE_3C^{-1}=+E_3$, $CE_4C^{-1}=+E_4$ | $-, -, +, +$ |
| Mass square | $D_{\mathrm{mass}}^2=\lvert m\rvert^2e_t$ | residual $0$ |
| Mass oddness | $\xi D_{\mathrm{mass}}+D_{\mathrm{mass}}\xi=0$ | residual $0$ |
| Mass norm | $\langle D_{\mathrm{mass}}X,D_{\mathrm{mass}}X\rangle_*=\lvert m\rvert^2\langle X,X\rangle_*$ | random residual $<10^{-13}$ |
| Commutator | $[D_{\mathrm{mass}},a\cdot]X=m(\bar a-a)\bar X$ | random residual $<10^{-13}$ |
| Double commutator | $[[D_{\mathrm{mass}},a\cdot],\cdot b]X=m(\bar a-a)\bar X(\bar b-b)$ | random residual $<10^{-13}$ |

**The symbol check.** At $\zeta=(0.3,-0.7,1.1,0.4)$ and $\sigma=\sum_\imath\zeta_\imath e_\imath$, the commutator $X_a=[\sigma,a]$ has quaternionic norm
$$
\langle X_a\rangle_\natural=X_aX_a^{\natural}=\sum_\imath (X_a)_{\imath}^2 .
$$
For $a=\vec e_x,\vec e_y,\vec e_z,e_t,ie_t$ the values are

| $a$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ | $e_t$ | $ie_t$ |
|---|---|---|---|---|---|
| $\langle X_a\rangle_\natural$ | $137/25=5.48$ | $13/5=2.60$ | $34/5=6.80$ | $0$ | $0$ |
| $\sqrt{\langle X_a\rangle_\natural}$ | $2.34$ | $1.61$ | $2.61$ | $0$ | $0$ |

The square root is the modulus, and the numbers $2.34,1.61,2.61$ quoted in the text are these square roots; the quaternionic norms themselves are $5.48,2.60,6.80$. The element $a$ is a unit, so no normalisation is left free; a general $a$ is a linear combination of the units, and the commutator is bilinear in $a$.

**The gamma arrays.** In the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, the operators of Appendix A satisfy $\gamma_0^2=I_4$, $\gamma_{\imath}^2=-I_4$, $\gamma_5^2=I_4$, $\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4$ with $\varepsilon=(1,-1,-1,-1)$, $\{\gamma_5,\gamma_{\imath}\}=0$, and $\gamma_0\gamma_1\gamma_2\gamma_3=-i\gamma_5$; $\gamma_0$ and $\gamma_5$ are Hermitian and the three $\gamma_{\imath}$ anti-Hermitian. All residuals are zero in the coefficient representation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $(\mathcal{A},\mathcal{H},D)$ | Spectral triple: algebra, Hilbert space, Dirac operator |
| $\mathbb{B}_{\mathbb{R}}$ | Biquaternion algebra as a real algebra, the candidate $\mathcal{A}$ |
| $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$ | The field, an element of the algebra, and its two chirality parts; $L$ is the $-1$ part |
| $\mathcal{D}=i\tilde\nabla_\Phi+D_{\mathrm{mass}}$ | Biquaternion Dirac operator, the candidate $D$; not self-adjoint for the Hermitian form |
| $\langle\tilde{Ξ},\tilde{Ξ}\rangle_*=\mathrm{Sc}(\tilde{Ξ}^*\tilde{Ξ})$ | Hermitian inner product; positive definite, $\sum_{\imath}\lvert\tilde{Ξ}_{\imath}\rvert^2$ |
| $J$ | Real structure of a spectral triple; antilinear, with $J^2=\epsilon I$ |
| $J_{\flat}$ | The framework's candidate real structure, $J_{\flat}(\tilde{Ξ})=-\tilde{Ξ}^*$; $J_{\flat}^2=+1$, so $\epsilon=+1$; not a full real structure, since $\flat$ is not a $*$-involution and $\epsilon''$ is undefined |
| $J_C$ | The Euclidean frame's candidate, $J_C=CK$; $J_C^2=-1$ and $J_C\xi=-\xi J_C$, so $(\epsilon,\epsilon'')=(-1,-1)$, the $n\equiv2$ pattern; $\epsilon'$ not computed |
| $\epsilon,\epsilon',\epsilon''$ | Signs $J^2=\epsilon$, $JD=\epsilon'DJ$, $J\xi=\epsilon''\xi J$; they fix the KO-dimension. Even rows: $(+1,+1,+1)$ at $n\equiv0$, $(-1,+1,-1)$ at $n\equiv2$, $(-1,+1,+1)$ at $n\equiv4$, $(+1,+1,-1)$ at $n\equiv6$ |
| $\xi:\tilde{Ξ}\mapsto-i\tilde{Ξ}\vec e_z$, $\chi=i\tilde{Ζ}_{\mathrm{ad}}$ | Chirality, a right action of spectrum $+1,+1,-1,-1$; $\chi^2=e_t$ |
| $\tilde{Ξ}_{L}$, $\tilde{Ξ}_{R}$ | The two values of the chirality subscript, $-1$ and $+1$; left multiplication keeps the letter, right multiplication by $\vec e_x$ or $\vec e_y$ exchanges the two |
| $\flat=-{}^{*}$ | The framework's real-form map; $\flat^2=+1$, but $(\tilde Q_1\tilde Q_2)^\flat=-\tilde Q_2^\flat\tilde Q_1^\flat$, so it is not a $*$-involution |
| $\tilde\nabla_\Phi=\sum_{\imath} e_{\imath}\,\partial/\partial R_{\imath}$ | Biquaternion gradient; symbol the element $\sum_{\imath}\zeta_{\imath} e_{\imath}$ of quaternionic norm $\lvert\zeta\rvert^2$ |
| $D_{\mathrm{mass}}:\tilde{Ξ}\mapsto m\overline{\tilde{Ξ}}$ | The mass, the candidate finite operator; antilinear, so not a finite Dirac operator in the standard sense; $D_{\mathrm{mass}}^2=\lvert m\rvert^2e_t$, $\{\xi,D_{\mathrm{mass}}\}=0$ |
| $\mathbb{B}_{H}$ | The real sector, the elements with real coefficients; the fixed set of the coefficient conjugation, and the set on which the mass commutes with the left action |
| $d(\xi_{\mathrm{alt}},\omega)=\sup_{a\in\mathcal{A}}\{\lvert\xi_{\mathrm{alt}}(a)-\omega(a)\rvert:\lVert[D,a]\rVert\le1\}$ | Distance formula between two states |
| $\mathrm{Tr}\,\exp(-r'_t D^2)\sim {r'_{t}}^{-d/2}$ | Heat-kernel growth; the spectral dimension |
| $D_A=D+\sum a_i[D,b_i]$ | Inner fluctuation; the connection |
| $2\,\mathrm{Sc}\,f(D_A/\Lambda)$ | Spectral action |
| $\mathcal{A}_F,\mathcal{H}_F,D_F$ | Finite algebra $\mathbb{B}_{\mathbb{R}}$, finite Hilbert space $\mathbb{B}$, and the standard finite Dirac operator; the candidate would use $D_{\mathrm{mass}}$ in that slot if antilinearity were admitted |
| $D=D_M\otimes I_F+G_M\otimes D_F$ | Product geometry of an almost-commutative triple; $G_M$ the manifold chirality |
| $\Gamma=G_M\otimes\xi$ | Grading of a full triple; $D$ odd in it, while $\mathcal{D}$ alone is odd in neither factor |
| $a\cdot$, $\cdot b$ | Left action $\tilde{Ξ}\mapsto a\tilde{Ξ}$ and right action $\tilde{Ξ}\mapsto\tilde{Ξ} b$; they commute |
| $a\,\cdot\,b$ | Two-sided action $\tilde{Ξ}\mapsto a\tilde{Ξ} b$; the sixteen $\tilde{Ξ}\mapsto e_{\imath}\tilde{Ξ} e_{\jmath}$ span the endomorphisms |
| $E_4:\tilde{Ξ}\mapsto i\tilde{Ξ}\vec e_x$, $E_{\imath}:\tilde{Ξ}\mapsto-\vec e_{\imath}\tilde{Ξ}\vec e_y$ | Euclidean frame, four Hermitian actions with $E_{\imath}^2=e_t$ and $E_1E_2E_3E_4=\xi$ |
| $C:\tilde{Ξ}\mapsto-\vec e_z\tilde{Ξ}=E_1E_2$ | Euclidean candidate charge conjugation; anti-self-adjoint for the Hermitian form, $C^2=-e_t$, $[C,\xi]=0$ |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- A. Connes, *Noncommutative Geometry* (Academic Press, 1994), for the founding treatment of spectral triples.
- A. Connes, "Noncommutative geometry and reality," *Journal of Mathematical Physics* **36** (1995) 6194–6231, for the real structure, the axioms, the KO-dimension, and the sign convention.
- A. Connes, "Gravity coupled with matter and the foundation of non-commutative geometry," *Communications in Mathematical Physics* **182** (1996) 155–176, for inner fluctuations and the spectral action.
- A. Chamseddine and A. Connes, "The spectral action principle," *Communications in Mathematical Physics* **186** (1997) 731–750, for the spectral action and its heat-kernel expansion.
- L. D. Boyle and S. Farnsworth, "The standard model, the Pati–Salam model, and Jordan geometry," arXiv:1910.11888, for the two objections to the spectral action — the coupling relations and their failure under the renormalisation group — and for the multiple copies of $\mathrm{Diff}(M)$ that a finite algebra with several simple ideals produces.
- A. Connes and M. Marcolli, *Noncommutative Geometry, Quantum Fields and Motives* (American Mathematical Society, 2008), for the axiomatic treatment used here.
- A. Chamseddine and A. Connes, "Why the Standard Model," *Journal of Geometry and Physics* **58** (2008) 38–47, arXiv:0706.3688, for the Standard-Model finite geometry at KO-dimension $6$ with signs $(+1,+1,-1)$ and for the linear self-adjoint finite Dirac operator.
- J. M. Gracia-Bondía, J. C. Várilly, and H. Figueroa, *Elements of Noncommutative Geometry* (Birkhäuser, 2001), for the axioms and the distance formula.
- P. Gilkey, *Invariance Theory, the Heat Equation, and the Atiyah–Singer Index Theorem* (CRC Press, 1995), for the heat-kernel coefficients that give the spectral dimension.
- N. Berline, E. Getzler, and M. Vergne, *Heat Kernels and Dirac Operators* (Springer, 1992), for the Dirac operator's spectrum and the index-theoretic structure.
- D. V. Vassilevich, "Heat kernel expansion: user's manual," *Physics Reports* **388** (2003) 279–360, for the Seeley–DeWitt expansion shared with the determinant and anomaly articles.
- [Spectral Triples and Noncommutative Geometry](../articles_maths/spectral-triples-and-noncommutative-geometry.html), for the axioms and the KO sign table used here, and [Norm and Pairing Conventions](norm-and-pairing-conventions.html), for the Hermitian form.
- Companion articles: [The Functional Determinant in Biquaternionic Form](the-functional-determinant-in-biquaternionic-form.html), for the heat-kernel coefficients and the Seeley–DeWitt data; [The Conformal Anomaly in Biquaternionic Form](the-conformal-anomaly-in-biquaternionic-form.html), for the same data in its conformal interpretation; [The Feynman Propagator in Biquaternionic Form](the-feynman-propagator-in-biquaternionic-form.html), for the two-sided operator and the mass through the conjugation; [The Hermitian GNS Construction in the Biquaternion Framework](the-hermitian-gns-construction-in-the-biquaternion-framework.html), for the Hilbert-space structure the triple requires; [Conventions in the Biquaternion Universe](algebra-and-element-conventions.html), for the real-form involution $\flat$, the chirality subscripts, and the three metric levels.
