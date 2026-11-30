# __The Index Theorem and the Zero-Mode Count in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-index-theorem-and-the-zero-mode-count-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Atiyah–Singer index of the biquaternionic Dirac operator — the difference $n_{+}-n_{-}$ between positive- and negative-chirality zero modes — is $2T(R)Q$ (twice the Dynkin index of the representation times the instanton charge), so the charge that classifies the field and the number of zero modes it supports are the same number up to a representation-theoretic factor: $n_{+}=k$ in the defining module and $n_{+}=4k$ in the adjoint, one and four modes for the unit self-dual instanton.

## The Load-Bearing Ideas

### 1. The operator, its ellipticity, and its two gradings

The derivative is the biquaternionic gradient

$$
\tilde\nabla_{\Phi}=\sum_{\imath\in\{t,x,y,z\}}e_{\imath}\frac{\partial}{\partial R_{\imath}},
\qquad
(\tilde\nabla_{\Phi})^{\natural}=\sum_{\imath}\varepsilon_{\imath}e_{\imath}\frac{\partial}{\partial R_{\imath}},
\qquad
\Box_{\Phi}=\mathrm{Sc}\bigl((\tilde\nabla_{\Phi})^{\natural}\tilde\nabla_{\Phi}\bigr)=\frac{\partial^{2}}{\partial R_{t}^{2}}+\Delta_{\Phi},
$$

with $\varepsilon=(1,-1,-1,-1)$, each term a left multiplication by one frame unit. The twisted operator in the representation $R$ is the covariant gradient $\tilde D_{R}=\sum_{\imath}e_{\imath}D_{\imath}$ with $D_{\imath}\tilde\Xi=\partial\tilde\Xi/\partial R_{\imath}+i\kappa\mathcal{A}_{\imath}\tilde\Xi$ ($\mathcal{A}_{\imath}$ the algebra-valued connection, multiplying from the left), and

$$
[D_{\imath},D_{\jmath}]\tilde\Xi=i\kappa F_{\imath\jmath}\tilde\Xi,\qquad
F_{\imath\jmath}=\frac{\partial\mathcal{A}_{\jmath}}{\partial R_{\imath}}-\frac{\partial\mathcal{A}_{\imath}}{\partial R_{\jmath}}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}].
$$

The principal symbol at a covector $\zeta$ is left multiplication by $\sum_{\imath}\zeta_{\imath}e_{\imath}$, invertible for every real $\zeta\neq0$ because its norm is $\sum_{\imath}\zeta_{\imath}^{2}\neq0$ — so the operator is elliptic and its kernel and cokernel are finite-dimensional on a closed manifold. Its square is not a multiple of the identity, $(\sum\zeta_{\imath}e_{\imath})^{2}=\zeta_{t}^{2}-\sum_{\imath\in\{x,y,z\}}\zeta_{\imath}^{2}+2\zeta_{t}\sum_{\imath\in\{x,y,z\}}\zeta_{\imath}\vec e_{\imath}$, since $e_{t}$ commutes with the spatial units (mixed time–space terms add), the spatial units anticommute (their mixed terms vanish) and each spatial square is $-e_{t}$; ellipticity needs invertibility of the symbol, not of its square, so the vector term changes nothing. Only the composition with the conjugate is scalar.

Two gradings must be kept apart. The frame's chirality is right multiplication by $-i\vec e_{z}$; its eigenvalues $\pm1$ label $\tilde\Xi_{L}$ (the minus value) and $\tilde\Xi_{R}$ (the plus), the split being unique, and since right multiplication commutes with every left multiplication the gradient commutes with it and preserves each value — the frame's chirality is even on the operator and does not grade it. The grading the index uses is not the algebra's: it is $G_{M}$, belonging to the spinor factor of the twisted operator, anticommuting with the manifold Dirac operator while the algebra commutes with it. The two sides carry $\tilde D_{R,+}$ and $\tilde D_{R,-}$ with $n_{+}=\dim\ker\tilde D_{R,+}$, $n_{-}=\dim\ker\tilde D_{R,-}$; the two are adjoints in the Hermitian form (the conjugate of the gradient being $(\tilde\nabla_{\Phi})^{\natural}$, the integration-by-parts sign moving no kernel), and nothing forces the dimensions to agree — that asymmetry is what the index measures.

The massive equation is the chiral pair $\tilde\nabla_{\Phi}\tilde\Xi_{R}=2\pi\nu_{m}\tilde\Xi_{L}$, $(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi_{L}=2\pi\nu_{m}\tilde\Xi_{R}$, with $\nu_{m}=mc/h$ the mass wave number; there is no one-field first-order massive form because $\tilde\nabla_{\Phi}^{2}$ is not scalar. The mass does not move the index: the index of an elliptic first-order operator is fixed by its symbol, which the mass leaves untouched.

### 2. The index is $2T(R)$ times the charge

The index $\mathrm{ind}\,\tilde D_{R}=n_{+}-n_{-}$ is an integer and locally constant in the connection and the metric, hence a topological invariant. Atiyah–Singer:

$$
\mathrm{ind}\,\tilde D_{R}=\int_{M}A_{\mathrm{aro}}(TM)\wedge\mathrm{ch}(E_{R}),
$$

with $A_{\mathrm{aro}}(TM)$ the A-roof genus of the tangent bundle and $\mathrm{ch}(E_{R})$ the Chern character of the twisting bundle — standard, transcribed, not derived; its power here is that the right-hand side is purely topological. On the flat four-dimensional slice the tangent bundle is trivial, $A_{\mathrm{aro}}=1-p_{1}/24+\cdots$ and $p_{1}$ vanishes, so only the degree-four part of the Chern character survives, proportional to $\mathrm{Tr}_{R}(F\wedge F)$ with constant $1/(8\pi^{2})$, the overall sign being fixed by the orientation of $M$ and the naming of positive chirality:

$$
\mathrm{ind}\,\tilde D_{R}=\frac{1}{8\pi^{2}}\int_{\mathbb{R}^{4}}\mathrm{Tr}_{R}\bigl(F\wedge F\bigr)=2T(R)\,Q,
$$

where $T(R)$ is the Dynkin index, normalised so that the defining representation of $\mathrm{SU}(2)$ has $T=\tfrac12$ (equivalently $2\,\mathrm{Sc}(T_{a}T_{b})=\tfrac12\delta_{ab}$ there), and $Q$ the integer topological charge of the instanton article, defined with the trace in the defining representation. Two statements are read from it: the index is proportional to the charge, and the constant of proportionality is a representation-theoretic number.

From the Casimir relation $T(R)=\dim R\,C_{2}(R)/\dim G$ with $C_{2}(\text{defining})=\tfrac34$, $C_{2}(\text{adjoint})=2$, $\dim G=3$:

$$
T(\text{defining})=\frac{2\cdot\tfrac34}{3}=\frac12,\qquad T(\text{adjoint})=\frac{3\cdot2}{3}=2,
\qquad\text{so}\qquad
\mathrm{ind}\,\tilde D_{\text{defining}}=Q,\quad \mathrm{ind}\,\tilde D_{\text{adjoint}}=4Q.
$$

Both follow from the same commutation relations $[T_{a},T_{b}]=\varepsilon_{abc}T_{c}$ with $T_{a}=\tfrac12\vec e_{a}$ that define $\mathfrak{su}(2)\subset\mathbb{B}_{\Phi}$ — the group theory here is the framework's own. For a self-dual configuration of charge $Q=k>0$ (the convention in which the self-dual unit instanton has $Q=+1$) all zero modes carry one chirality: $n_{+}=k$, $n_{-}=0$ in the defining representation, and $n_{+}=4k$, $n_{-}=0$ in the adjoint. A single BPST instanton supports one fermion zero mode in the doublet and four in the triplet.

The abelian specialisation on the two-sphere is $\mathrm{ind}\,\tilde D_{n}=\frac{1}{2\pi}\int_{S^{2}}F=n$, the Chern number, which is $1$ for the Hopf bundle; because a $\mathrm{U}(1)$ curvature is a definite multiple of the area form, one kernel is empty and the index is the total number of zero modes, $\lvert n\rvert$, with the sign of $n$ naming the chirality that carries them.

With a boundary the theorem takes the Atiyah–Patodi–Singer form

$$
\mathrm{ind}\,\tilde D_{R}=\int_{M}A_{\mathrm{aro}}(TM)\wedge\mathrm{ch}(E_{R})-\frac{h+\varsigma_{\mathrm{aPS}}(0)}{2},
$$

with $h$ the dimension of the boundary zero-mode space and $\varsigma_{\mathrm{aPS}}(0)$ the eta invariant of the boundary Dirac operator — a boundary term, and the reason a background with nontrivial boundary can support zero modes not counted by the bulk integral alone. The framework's instanton boundary is the Hopf three-sphere, and the eta invariant's evaluation is a standard analytic computation, not an algebraic statement about $\mathbb{B}$.

### 3. The density is a total derivative, so the count is the charge

The reason the index is topological is that its density is a total derivative: the companion article established

$$
\mathrm{Tr}(F\wedge F)=d\,\Omega_{\mathrm{CS}},\qquad
\Omega_{\mathrm{CS}}=\mathrm{Tr}\Bigl(\mathcal{A}\wedge d\mathcal{A}+\tfrac23 i\kappa\,\mathcal{A}\wedge\mathcal{A}\wedge\mathcal{A}\Bigr),
\qquad
Q=\frac{1}{8\pi^{2}}\oint_{\partial\mathbb{R}^{4}}\Omega_{\mathrm{CS}},
$$

a surface integral over the three-sphere at infinity. The coefficient $\tfrac23 i\kappa$ is exactly what makes the identity hold: the derivative of the cubic term contributes $3\cdot\tfrac23 i\kappa=2i\kappa$ times $\mathrm{Tr}(d\mathcal{A}\wedge\mathcal{A}\wedge\mathcal{A})$, the cross term of $\mathrm{Tr}(F\wedge F)$, and the quartic term vanishes because the trace is cyclic and the wedge graded antisymmetric — moving one of four factors past the other three multiplies by the sign of a four-cycle, which is $-1$. So the theorem's integral and the instanton's charge are the same integral computed twice: as the bulk index density, and as the Chern–Simons flux through the boundary. They agree in the defining representation and differ by $2T(R)$ otherwise.

In the abelian case the density collapses to the framework's own invariant. With $\epsilon_{0123}=+1$ in the Lorentzian ordering and $\epsilon_{4123}=+1$ in the Euclidean one, and $F_{0k}=iE_{\imath}/c$, $F_{j\imath}=\epsilon_{j\imath l}B_{l}$ (Lorentzian) or $F_{4k}=E_{\imath}$ (Euclidean),

$$
\frac14\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=
\begin{cases}\dfrac{2i}{c}I_{2} & (\text{Lorentzian}),\\[1mm] 2I_{2} & (\text{Euclidean}),\end{cases}
\qquad I_{2}=\vec E\cdot\vec B,
$$

so the abelian index density is the framework's invariant $I_{2}$ up to a constant.

### 4. A worked abelian case: one mode per unit charge

Take the two-sphere with a $\mathrm{U}(1)$ connection of first Chern number $n$ (the Hopf bundle being $n=1$). Then $\mathrm{ind}\,\tilde D_{n}=\int_{S^{2}}A_{\mathrm{aro}}(TS^{2})\wedge\mathrm{ch}(L)=\int_{S^{2}}c_{1}(L)=n$, since the A-roof genus of a surface is $1$; the count of zero modes is $\lvert n\rvert$ with the sign selecting the chirality, and for $n=1$ exactly one zero mode — a charge-$n$ background binds one fermion mode per unit charge. The modes are explicit: in the patch with $a=\tfrac12(1-\cos\theta)d\theta_{\mathrm{azm}}$, $\tilde\Xi_{n}^{(m)}=f_{n}(\theta)\exp(im\theta_{\mathrm{azm}})$ with $n_{\mathrm{mag}}=-j,\dots,j$ and $j=(n-1)/2$, numbering $2j+1=n$; for $n=1$ the single mode is the constant section allowed where the connection is regular. The count is not the scalar lowest-Landau-level degeneracy $n+1$ in the same flux: the Dirac operator counts spin-half harmonics, and the shift by one is the spin.

### 5. The adjoint index is the moduli dimension

For a self-dual background of charge $k$ in the adjoint, $n_{+}=4k$, $n_{-}=0$, and the framed moduli space has real dimension $8k$ — for $\mathrm{SU}(2)$ a smooth hyperkähler manifold of real dimension $8k$ and complex dimension $4k$ in each complex structure. The $4k$ adjoint zero modes of one chirality are counted as complex objects and match that complex dimension, while the $8k$ real collective coordinates are the tangent space:

$$
\mathrm{ind}\,\tilde D_{\text{adjoint}}=4k=\tfrac12\dim_{\mathbb{R}}\mathcal{M}_{\imath}=\dim_{\mathbb{C}}\mathcal{M}_{\imath}.
$$

Two consequences: the adjoint zero modes are the infinitesimal deformations of the background, tangent to the moduli space, so integrating over the moduli in the semiclassical expansion is integrating over collective coordinates and the Grassmann integral over the zero modes fills that measure mode for mode; and the number of zero modes is a topological invariant and cannot change under deformation within its charge sector.

### 6. What the framework supplies, and the rank-two limitation

The framework's contribution is not the theorem but the identification of its ingredients: the operator is the covariant gradient with scalar composition $\Box_{\Phi}$; the carrier is $\mathbb{B}$ as a module over itself, with chiral halves $\mathbb{B}_{L}$ and $\mathbb{B}_{R}$; the adjoint representation is $\mathfrak{su}(2)=\mathrm{span}_{\mathbb{R}}\{\vec e_{x},\vec e_{y},\vec e_{z}\}\subset\mathbb{B}_{\Phi}$, the algebra's own commutator algebra; and the Dynkin indices come from $[\vec e_{a},\vec e_{b}]=2\varepsilon_{abc}\vec e_{c}$. So $k$ and $4k$ are statements about the algebra's modules: the defining module gives one mode per unit charge, and the adjoint, being the algebra acting on itself, gives four.

What it does not supply is the *invariant* expression of the non-abelian index density. $\mathrm{Tr}(F\wedge F)$ needs the matrix trace over the group factor and the wedge of two algebra-valued two-forms, while the biquaternion norm pairs a *single* algebra element with its conjugate and returns one scalar — it has one algebra slot, and the index density needs two. This is the same rank-two limitation found for the topological density and for the stress tensor. The consequence is precise: the framework can write the index density in components with the matrix trace and identify its integral as the topological charge, but the density is not an object of the biquaternion-norm invariant calculus — the zero-mode count is expressible, the non-abelian invariant whose integral computes it is not one of the framework's invariants.

## What the Article Does Not Claim

- It does not derive the Atiyah–Singer theorem; it transcribes it and derives the specialisations the framework uses.
- It does not supply an invariant non-abelian index density: the biquaternion norm is rank-two and single-slot.
- It does not identify the counted modes with fermionic states by algebra: that identification is standard quantum field theory, and the axial-anomaly statement belongs to the spin-half programme.
- It does not evaluate the eta invariant algebraically: it is an analytic computation.
- It does not claim the index counts the scalar Landau degeneracy $n+1$; the Dirac count is $n$, the shift being the spin.

## Five-Sentence Summary

1. The index of the twisted biquaternionic Dirac operator is the difference of the graded kernel dimensions, and it equals the integral of $A_{\mathrm{aro}}\wedge\mathrm{ch}(E_{R})$.
2. On the flat slice the A-roof genus is trivial, so the index is $2T(R)Q$, proportional to the instanton charge with a representation-theoretic constant.
3. The Dynkin indices are $T(\text{defining})=\tfrac12$ and $T(\text{adjoint})=2$, giving $n_{+}=k$ and $n_{+}=4k$ for a self-dual charge-$k$ background.
4. The density $\mathrm{Tr}(F\wedge F)$ is a total derivative, so the bulk count and the Chern–Simons flux through the boundary are the same integral, and in the abelian case the density is the framework's $I_{2}=\vec E\cdot\vec B$.
5. The zero-mode counts are statements about the algebra's modules, but the non-abelian density itself lies outside the single-slot biquaternion-norm calculus — the rank-two limitation.

## One-Sentence Version

In biquaternion form the index theorem says the number of Dirac zero modes a topological background supports is its charge times $2T(R)$ — one mode per unit charge in the defining module, four in the adjoint — and the algebra supplies the operator, the modules and the Dynkin indices, but not an invariant expression of the non-abelian density.

## What This Simplification Omits

- The introduction's inventory of the framework's three entry points and the list of companion articles, the conventions discussion of the frame and of right- versus left-acting multiplications, the detailed treatment of the pure-connection covariant derivative, the full derivation of the Chern–Simons identity, the summary, the summary of notation, and the further reading.

Kept: the gradient, its conjugate, $\Box_{\Phi}$ and the twisted operator with its curvature; ellipticity and the symbol's square; both gradings with the adjoint relation; the chiral pair and the mass's invariance of the index; the index definition; Atiyah–Singer with the flat-slice reduction and the sign conventions; $T(R)$ with both computed values and the $[T_{a},T_{b}]$ relation; the counts $k$ and $4k$ and the BPST remark; the abelian reduction to $n$ and the Patodi–Singer boundary form; the total-derivative chain with the $\tfrac23i\kappa$ arithmetic and the $I_{2}$ table; the worked Hopf case with $j=(n-1)/2$ and the $n+1$ contrast; the moduli identity $4k=\tfrac12\dim_{\mathbb{R}}=\dim_{\mathbb{C}}$; and the rank-two limitation.
