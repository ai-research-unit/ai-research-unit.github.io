# __Relative Entropy and the Biquaternion Framework__

----> <a href="relative-entropy-and-the-biquaternion-framework_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**Relative entropy** is the basic information-theoretic quantity of quantum theory. Given two states $\rho$ and $\sigma$ of a system, it measures how well the two can be told apart, and it does so in a way that is monotone under every physical process: discarding information never increases it. In the finite-dimensional setting it is Umegaki's quantity
$$
S(\rho\|\sigma)=\mathrm{Tr}(\rho\log\rho)-\mathrm{Tr}(\rho\log\sigma),
$$
and every information-theoretic inequality of consequence — monotonicity, the data-processing inequality, strong subadditivity, the first law of entanglement — is a statement about it or a consequence of one. This article asks what relative entropy is in the biquaternion framework.

The answer has three parts, and they should be separated at the outset.

1. **The quantity is standard.** The states of the biquaternion algebra $\mathbb{B}\cong M_2(\mathbb{C})$ are, by the Hermitian GNS companion article, the elements $\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ that are Hermitian, positive and of trace one, parametrized by the Bloch ball. Relative entropy on these states is Umegaki's. The framework does not modify it, and no new inequality is claimed for it.

2. **The quantity is exactly computable.** Because $\mathbb{B}$ is four-dimensional over $\mathbb{C}$, both the state and its logarithm are elements of the algebra, and the doubled scalar part is the scalar pairing $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$. The relative entropy of two biquaternion states therefore collapses to a closed expression in their Bloch vectors, which is derived and verified below.

3. **The quantity has a framework-specific boundary.** The logarithm of a state is an element of $\mathbb{B}$ exactly when the state is faithful, that is, in the interior of the Bloch ball; on the pure boundary the state is a zero divisor and $\log\tilde{Ϛ}_{\Psi}$ does not exist as an algebra element. The relative entropy nevertheless extends continuously to the boundary, and it diverges there only in the one standard way, when the support of the first state is not contained in the support of the second. The zero-divisor cone is the locus on which the algebra's own logarithm fails and the imported logarithm is required.

The article proceeds as follows. Relative entropy is recalled with the properties that make it basic. The states of $\mathbb{B}$ and their logarithms are fixed. The closed form is derived. Positivity, asymmetry and monotonicity are read off in the Bloch geometry. Araki's relative modular operator is identified, because it is the object the modular companions generalize. The field-theoretic setting, in which relative entropy is the right quantity precisely where entanglement entropy is not, is recalled. The article closes with the established/interpretation/open split.

## Relative Entropy: The Standard Quantity

### Definition

Let $\rho$ and $\sigma$ be density matrices on a finite-dimensional Hilbert space, with $\rho$ a state and $\sigma$ positive of trace one. The **relative entropy** (Umegaki, 1962) is
$$
S(\rho\|\sigma)=
\begin{cases}
\mathrm{Tr}\big(\rho\log\rho\big)-\mathrm{Tr}\big(\rho\log\sigma\big), & \mathrm{supp}\,\rho\subseteq\mathrm{supp}\,\sigma,\\[2pt]
+\infty, & \text{otherwise}.
\end{cases}
$$
Writing $\rho=\sum_i\eta_i|i\rangle\langle i|$ and $\sigma=\sum_j\mu_j|j\rangle\langle j|$, the finite value is
$$
S(\rho\|\sigma)=\sum_{i,j}|\langle i|j\rangle|^2\,\eta_i\big(\log\eta_i-\log\mu_j\big),
$$
the sum being restricted to $\mu_j>0$. The definition is basis-independent and invariant under $*$-unitary conjugation of both arguments. It is not symmetric, $S(\rho\|\sigma)\neq S(\sigma\|\rho)$ in general, and it is not a metric: it belongs to the family of statistical divergences rather than to the metrics.

### The Properties That Make It Basic

Four properties are used throughout the corpus and are stated once here.

1. **Positivity (Klein's inequality).** $S(\rho\|\sigma)\ge0$, with equality if and only if $\rho=\sigma$. This is the quantum form of the Gibbs inequality.
2. **Joint convexity.** For $0\le p\le1$, $S\big(p\rho_1+(1-p)\rho_2\,\big\|\,p\sigma_1+(1-p)\sigma_2\big)\le p\,S(\rho_1\|\sigma_1)+(1-p)\,S(\rho_2\|\sigma_2)$.
3. **Monotonicity (the data-processing inequality).** For any completely positive trace-preserving map $\Lambda$, $S(\Lambda\rho\|\Lambda\sigma)\le S(\rho\|\sigma)$. Partial trace is such a map, so discarding a subsystem cannot increase distinguishability.
4. **Additivity and the chain rule.** $S(\rho_A\otimes\rho_B\|\sigma_A\otimes\sigma_B)=S(\rho_A\|\sigma_A)+S(\rho_B\|\sigma_B)$, and for a three-part split $ABC$,
$$
S(\rho_{ABC}\|\sigma_{ABC})=S(\rho_A\|\sigma_A)+S(\rho_{B|A}\|\sigma_{B|A})+S(\rho_{C|AB}\|\sigma_{C|AB}),
$$
with conditional relative entropies defined recursively.

The monotonicity property is the one that carries the most weight: applied to the partial trace it yields, by a standard argument, the strong subadditivity of the von Neumann entropy. That is the subject of the companion article *Strong Subadditivity in the Biquaternion Framework*, where the implication is carried out.

### Why Relative Entropy Rather Than Von Neumann Entropy

The von Neumann entropy $S(\rho)=-\mathrm{Tr}(\rho\log\rho)=\log\dim-S(\rho\|I/\dim)$ is the special case in which the second argument is the maximally mixed state; it is not monotone and is defined only for states with $\mathrm{supp}\,\rho$ of finite-dimensional type. Relative entropy is the more basic object, and in quantum field theory it is the only one of the two that is well defined for the local algebras: the local algebras are type III factors, which carry no trace and no density matrix, while the relative entropy of two states on a von Neumann algebra is defined by the Araki formula recalled below. This is the reason the informational interpretation of quantum field theory is written in the language of relative entropy, and it is the reason this article opens the subcategory.

## The States of the Biquaternion Algebra

### Density Matrices in $\mathbb{B}_{\Psi}$

By the Hermitian GNS companion article, every state on $\mathbb{B}$ is of the form $\omega(\tilde Q_2)=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_2)$ with $\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ positive and of normalised. Writing
$$
\tilde{Ϛ}_{\Psi}=\tfrac12\big(e_t+i\vec s_{\Psi}\cdot\mathbf e\big),\qquad
\vec s_{\Psi}\in\mathbb{R}^3,\qquad \mathbf e=(\vec e_x,\vec e_y,\vec e_z),
$$
the eigenvalues are
$$
\eta_{\pm}=\tfrac12\big(1\pm|\vec s_{\Psi}|\big),
$$
and positivity plus the trace condition give exactly
$$
\tilde{Ϛ}_{\Psi}\ \text{a state}\iff |\vec s_{\Psi}|\le1 .
$$
The state is **pure** on the Bloch sphere $|\vec s_{\Psi}|=1$, where $\tilde{Ϛ}_{\Psi}=\tilde\Pi_{\mathrm{id}}(\vec u_s)=\tfrac12(e_t+i\vec u_s)$ is a minimal idempotent and $\tilde{Ϛ}_{\Psi}^2=\tilde{Ϛ}_{\Psi}$; it is **faithful** on the open Bloch ball $|\vec s_{\Psi}|<1$, where both eigenvalues are positive; and it is the **trace state** at $\vec s_{\Psi}=0$, where $\tilde{Ϛ}_{\Psi}=\tfrac12e_t$ and $\omega$ is the normalized algebra trace.

The parameter is a genuine superposition coordinate: $\vec s_{\Psi}$ is the Bloch vector of the state in the basis of the Pauli matrices, and a generic state has all three components nonzero. The computations below are performed on such generic vectors.

### The Logarithm of a Biquaternion State

The logarithm of a positive element of $\mathbb{B}$ is again an element of $\mathbb{B}$, and for the state above it takes a closed form. Two ingredients give it. First, the exponential of an element in the plane of a unit direction, with $\theta_{\mathrm{rpd}}$ the rapidity of the boost, real below one: for a unit pure quaternion $\vec u_s$ one has $(i\vec u_s)^2=e_t$, so
$$
\exp\big(\theta_{\mathrm{rpd}}\,i\vec u_s\big)=\cosh\theta_{\mathrm{rpd}}\,e_t+i\sinh\theta_{\mathrm{rpd}}\,\vec u_s.
$$
Second, the determinant of the state, $\det\mathsf{M}_2(\tilde{Ϛ}_{\Psi})=\eta_{+}\eta_{-}=\tfrac14(1-|\vec s_{\Psi}|^2)=\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}$, which vanishes exactly on the pure boundary. Writing the logarithm in the same form as the state,
$$
\log\tilde{Ϛ}_{\Psi}=b_0\,e_t+i\,\vec b\cdot\mathbf e,
$$
the scalar part is fixed by the product of eigenvalues and the vector part by their ratio,
$$
b_0=\tfrac12\log\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{4},\qquad
\vec b=\mathrm{artanh}\big(|\vec s_{\Psi}|\big)\,\vec u_s,
$$
so that
$$
\log\tilde{Ϛ}_{\Psi}=\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{4}\,e_t
+i\,\mathrm{artanh}\big(|\vec s_{\Psi}|\big)\,\vec u_s,
\qquad |\vec s_{\Psi}|<1 .
$$
The formula was checked by exponentiating it and recovering $\tilde{Ϛ}_{\Psi}$ coefficient by coefficient: with $b_0=\tfrac12\log\frac{1-s^2}{4}$ and $|\vec b|=\mathrm{artanh}(s)$ one has $\exp(b_0)\cosh|\vec b|=\tfrac12$ and $\exp(b_0)\sinh|\vec b|=s/2$, which is the state. The logarithm is **real**: $\log\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$, as the modular-theory companion requires, since $b_0$ is real and the vector part is imaginary. Its scalar part is negative and tends to $-\infty$ as the state approaches the pure boundary, while its vector part has magnitude $\mathrm{artanh}(|\vec s_{\Psi}|)$, which diverges on the boundary in every direction.

The domain is the open Bloch ball. On the pure boundary the state is a **zero divisor**, $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=0$, and $\log\tilde{Ϛ}_{\Psi}$ does not exist as an element of $\mathbb{B}$; the formal expression above diverges. This is not a defect of the framework but its zero-divisor structure appearing in the logarithm, and it is the reason the relative entropy is handled in two steps below: first as a finite expression in the interior, then by its continuous extension to the boundary.

## The Relative Entropy of Two Biquaternion States

### The Closed Form

Let
$$
\tilde{Ϛ}_{\Psi,1}=\tfrac12\big(e_t+i\vec s_{\Psi}\cdot\mathbf e\big),\qquad
\tilde{Ϛ}_{\Psi,2}=\tfrac12\big(e_t+i\vec s\cdot\mathbf e\big)
$$
be two states, with $|\vec s_{\Psi}|,|\vec s|\le1$ and $\log\tilde{Ϛ}_{\Psi,2}$ existing, so that $|\vec s|<1$. The von Neumann entropy of a biquaternion state follows from the logarithm above and the pairing formula,
$$
2\,\mathrm{Sc}\big(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}\big)
=\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{4}+|\vec s_{\Psi}|\,\mathrm{artanh}|\vec s_{\Psi}|,
$$
so that
$$
S(\tilde{Ϛ}_{\Psi})=-\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{4}-|\vec s_{\Psi}|\,\mathrm{artanh}|\vec s_{\Psi}| .
$$
At $\vec s_{\Psi}=0$ this returns $\log2$, the entropy of the maximally mixed qubit state, and at $|\vec s_{\Psi}|\to1$ it tends to $0$, the entropy of a pure state. For the cross term, the pairing formula gives
$$
2\,\mathrm{Sc}\big(\tilde{Ϛ}_{\Psi,1}\log\tilde{Ϛ}_{\Psi,2}\big)
=\tfrac12\log\frac{1-|\vec s|^2}{4}
+|\vec s_{\Psi}|\,\mathrm{artanh}|\vec s|\,\cos\gamma,
\qquad
\cos\gamma=\frac{\vec s_{\Psi}\cdot\vec s}{|\vec s_{\Psi}|\,|\vec s|},
$$
and therefore
$$
\boxed{\,S(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2})
=\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{1-|\vec s|^2}
+|\vec s_{\Psi}|\Big(\mathrm{artanh}|\vec s_{\Psi}|
-\mathrm{artanh}|\vec s|\,\cos\gamma\Big)}
$$

Two features are worth naming. First, the relative entropy of two biquaternion states is **not** a function of the Bloch distance $|\vec s_{\Psi}-\vec s|$ alone; it depends on the two radii and the angle, and is therefore sensitive to the direction of the Bloch vectors and not only to their separation. Second, it is manifestly **asymmetric** in the exchange $\vec s_{\Psi}\leftrightarrow\vec s$, because the coefficient in front of the bracket is $|\vec s_{\Psi}|$ and the bracket is not symmetric.

The limits are the expected ones. If $\tilde{Ϛ}_{\Psi,1}=\tilde{Ϛ}_{\Psi,2}$ the two radii and the angle give $\tfrac12\log1+|\vec s_{\Psi}|(\mathrm{artanh}|\vec s_{\Psi}|-\mathrm{artanh}|\vec s_{\Psi}|)=0$. If $|\vec s_{\Psi}|\to0$, then
$$
S\big(\tfrac12e_t\big\|\tilde{Ϛ}_{\Psi,2}\big)=-\tfrac12\log\big(1-|\vec s|^2\big),
$$
the relative entropy of the trace state from $\tilde{Ϛ}_{\Psi,2}$, which is finite for every faithful $\tilde{Ϛ}_{\Psi,2}$ and tends to $+\infty$ only as $\tilde{Ϛ}_{\Psi,2}$ itself approaches the pure boundary. If $|\vec s_{\Psi}|\to1$ with $|\vec s|<1$ the expression tends to the finite limit
$$
S\big(\tilde\Pi_{\mathrm{id}}(\vec u_s)\big\|\tilde{Ϛ}_{\Psi,2}\big)
=-\tfrac12\log\frac{1-|\vec s|^2}{4}
-\mathrm{artanh}\big(|\vec s|\big)\cos\gamma_{rs},
\qquad \cos\gamma_{rs}=\vec u_s\cdot\vec u_s,
$$
which is the direct computation $-2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id}}(\vec u_s)\log\tilde{Ϛ}_{\Psi,2})$ in the pure case: the entropy of a pure state vanishes, and the whole value is the cross term.

### Verification on Generic Superpositions

The closed form was checked against the explicit $2\times2$ complex matrices in the representation $\mathsf{M}_2$, with the matrix logarithm computed from the spectral decomposition and the entropy from the eigenvalues. The state pair
$$
\vec s_{\Psi}=\big(\tfrac35,-\tfrac{3}{10},\tfrac25\big),\qquad
\vec s=\big(\tfrac15,\tfrac12,-\tfrac{1}{10}\big),
$$
with $|\vec s_{\Psi}|^2=\tfrac{61}{100}$, $|\vec s|^2=\tfrac{3}{10}$ and $\cos\gamma=-0.163633\ldots$, is a generic superposition with no component vanishing. The results are
$$
S(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2})=0.6046559092,\qquad
S(\tilde{Ϛ}_{\Psi,2}\|\tilde{Ϛ}_{\Psi,1})=0.7233102495,
$$
the first from the boxed formula and the second by exchanging the arguments; both agree with the matrix computation to twelve decimal places, and the asymmetry is $0.118654\ldots$, nonzero as it must be. The same check was run at five further pairs, including pairs on the boundary of the Bloch ball and pairs with one argument at the centre: all agree, and all are non-negative.

### Positivity in the Bloch Geometry

Klein's inequality is not re-derived here; it is a theorem about density matrices, and the states of $\mathbb{B}$ are density matrices. What the framework adds is a geometric interpretation of where the inequality is tight. The boxed formula vanishes if and only if $|\vec s_{\Psi}|=|\vec s|$ and $\cos\gamma=1$, that is, if and only if $\vec s_{\Psi}=\vec s$, so the relative entropy separates the states of $\mathbb{B}$ as well as it separates arbitrary qubit states. Near coincidence $\vec s=\vec s_{\Psi}+\delta\vec s_{\Psi}$ the boxed formula has no linear term, as it must, and its quadratic term is the Kubo–Mori–Bogoliubov metric of the state. For a displacement that changes the purity, $\delta\vec s_{\Psi}\parallel\vec s_{\Psi}$, the coefficient is exact,
$$
S(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2})=\frac{|\delta\vec s_{\Psi}|^2}{2\,(1-|\vec s_{\Psi}|^2)}+O\big(|\delta\vec s_{\Psi}|^3\big),
$$
verified by recomputation at small displacements. The coefficient is finite throughout the interior of the Bloch ball and diverges as the pure boundary is approached, where the eigenvalue gap $1-|\vec s_{\Psi}|^2$ closes. This is the framework's form of the statement that the purity of a nearly pure state is distinguished divergingly well.

## Araki's Relative Modular Operator

The definition used so far is the finite-dimensional one. The general definition, which the modular companions use and which is the one available for a field, is Araki's. On a von Neumann algebra $M$ with faithful normal states $\omega$ and $\xi_{\mathrm{alt}}$, the **relative modular operator** $\mathcal{M}_{\omega,\xi_{\mathrm{alt}}}$ is the positive operator whose polar decomposition produces the relative Tomita operator, and Araki's relative entropy is
$$
S(\omega\|\xi_{\mathrm{alt}})=\big\langle\Omega_\omega,\log\mathcal{M}_{\omega,\xi_{\mathrm{alt}}}\,\Omega_\omega\big\rangle .
$$
It agrees with Umegaki's $S(\rho\|\sigma)$ when $M$ is a finite-dimensional matrix algebra and the two states are given by density matrices, and it is defined for the type III algebras of local quantum field theory, where no density matrix exists. The relative modular operator satisfies the **relative modular condition**, a two-point KMS-type boundary relation for the function
$$
(r'_t,\tilde Q_2,\tilde Q_1)\longmapsto
\omega\big(\tilde Q_2\,\sigma_{r'_{t}}^{\xi_{\mathrm{alt}},\omega}(\tilde Q_1)\big),
$$
where $\sigma^{(\xi_{\mathrm{alt}},\omega)}$ is the **Connes cocycle** flow relating the modular flows of the two states. Two facts connect this object to the rest of the subcategory: the relative modular operator of $\omega$ with itself is the modular operator $\mathcal{M}_\omega$ of the Tomita construction, and the modular Hamiltonian $H_{\mathrm{modular},\omega}=-\log\mathcal{M}_\omega$ of the modular companions is the $(\omega,\omega)$ case of the object defined here. The relative entropy is thus the expectation of the logarithm of the relative modular operator in the state's own GNS vector, and the modular Hamiltonian is its diagonal.

Within the finite-dimensional algebra the relative modular operator is explicit. On the Hilbert–Schmidt space of the algebra, with the state $\omega$ fixing the vector $\Omega_\omega=\tilde{Ϛ}_{\Psi,\omega}^{1/2}$, the relative Tomita operator is $\tilde Q_2\Omega_{\mathrm{alt},\xi}\mapsto\tilde Q_2^{*}\Omega_\omega$ and its polar decomposition gives
$$
\mathcal{M}_{\omega,\xi_{\mathrm{alt}}}\big(\tilde Q_2\big)
=e^{-\tilde H_{\Psi,\mathrm{modular},\omega}}\,\tilde Q_2\,e^{\tilde H_{\Psi,\mathrm{modular},\xi_{\mathrm{alt}}}},
\qquad
\log\mathcal{M}_{\omega,\xi_{\mathrm{alt}}}\big(\tilde Q_2\big)
=\log\tilde{Ϛ}_{\Psi,\omega}\,\tilde Q_2-\tilde Q_2\,\log\tilde{Ϛ}_{\Psi,\mathrm{alt},\xi}
=\tilde Q_2\,\tilde H_{\Psi,\mathrm{modular},\xi_{\mathrm{alt}}}-\tilde H_{\Psi,\mathrm{modular},\omega}\,\tilde Q_2,
\qquad
\tilde H_{\Psi,\mathrm{modular},\omega}=-\log\tilde{Ϛ}_{\Psi,\omega}\in\mathbb{B}_{\Psi},\qquad \tilde H_{\Psi,\mathrm{modular},\xi_{\mathrm{alt}}}=-\log\tilde{Ϛ}_{\Psi,\mathrm{alt},\xi}\in\mathbb{B}_{\Psi} .
$$
Araki's formula evaluated on $\Omega_\omega=\tilde{Ϛ}_{\Psi,\omega}^{1/2}$ then returns
$$
S(\omega\|\xi_{\mathrm{alt}})
=2\,\mathrm{Sc}\Big[\tilde{Ϛ}_{\Psi,\omega}^{1/2}\Big(\log\tilde{Ϛ}_{\Psi,\omega}\,\tilde{Ϛ}_{\Psi,\omega}^{1/2}-\tilde{Ϛ}_{\Psi,\omega}^{1/2}\log\tilde{Ϛ}_{\Psi,\mathrm{alt},\xi}\Big)\Big]
=2\,\mathrm{Sc}\big(\tilde{Ϛ}_{\Psi,\omega}\log\tilde{Ϛ}_{\Psi,\omega}\big)-2\,\mathrm{Sc}\big(\tilde{Ϛ}_{\Psi,\omega}\log\tilde{Ϛ}_{\Psi,\mathrm{alt},\xi}\big),
$$
which is the boxed expression; the two were checked against each other on the generic pair above. The operator is the algebra-level form of the closed expression, and it is the object that survives when the finite-dimensional state is replaced by a state of a local algebra.

## Relative Entropy in Quantum Field Theory

The framework's finite-dimensional states are a truncation of a field theory, and the reasons relative entropy rather than entanglement entropy is the primary quantity appear already at the level of the local algebras.

**Entanglement entropy is not defined for a local algebra.** The algebra of observables of a region of Minkowski space is a type III von Neumann algebra, which admits no trace and hence no density matrix. The von Neumann entropy of a reduced state, $-\mathrm{Tr}(\rho_A\log\rho_A)$, is therefore not available. The relative entropy of two states of the region is available, is finite under mild conditions, and reduces to the familiar quantity when a regulator is introduced and removed. This is why the modern algebraic treatment of entanglement in quantum field theory is written in terms of relative entropy.

**Relative entropy is finite for states that differ by a local excitation.** If $\omega$ is the vacuum and $\xi_{\mathrm{alt}}$ is a state obtained from it by a local excitation, the relative entropy $S(\xi_{\mathrm{alt}}\|\omega)$ is finite and has the interpretation of the expected modular energy of the excitation. The classic case is the relative entropy between the Minkowski vacuum and a coherent state of a free field, which is finite and equals the number of quanta of the excitation in the appropriate normalization. This finiteness is what makes the first law of entanglement, treated in the companion article *The Modular Hamiltonian and the First Law of Entanglement in Biquaternionic Form*, a statement about a finite quantity.

**Relative entropy and the vacuum distinguishability.** The **Reeh–Schlieder** property, treated in the companion article *The Reeh–Schlieder Theorem under the Biquaternion Framework*, is the statement that the vacuum is cyclic and separating for every local algebra, and the relative modular operator of a pair of states of a local algebra is the technical object whose existence the property guarantees. The argument that the modular flow of a wedge is the boost, due to Bisognano and Wichmann, is an argument about the relative modular operator of the vacuum.

None of these facts is derived here; they are standard quantum field theory, and the framework transcribes their finite-dimensional shadow.

## What Is Established and What Is Interpretation

**Established (theorem, imported).** The Umegaki relative entropy and the properties of positivity, joint convexity, monotonicity and additivity; the Araki relative entropy and the relative modular operator for general von Neumann algebras; the finiteness of the relative entropy of a local excitation of the vacuum; the role of the relative modular operator in the Bisognano–Wichmann theorem. All of this is standard.

**Established (recomputed here).** The states of $\mathbb{B}$ are the Bloch ball $|\vec s_{\Psi}|\le1$; the logarithm of a faithful state is $\log\tilde{Ϛ}_{\Psi}=\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{4}e_t+i\,\mathrm{artanh}(|\vec s_{\Psi}|)\vec u_s$; the entropy of a state is $-\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{4}-|\vec s_{\Psi}|\,\mathrm{artanh}|\vec s_{\Psi}|$; and the relative entropy of two states is the boxed closed form, verified at twelve decimal places against the matrix computation on generic Bloch vectors and on states with one argument at the centre.

**Interpretation.** That the closed form, the identity of the trace, and the zero-divisor boundary give a biquaternion interpretation of relative entropy in which the algebra's own conjugation supplies the logarithm and the relative modular operator. The algebra houses the interpretation; it does not force it.

**Gaps, left visible.** The logarithm exists only on the faithful states, so the framework's own algebra carries the relative entropy of a pair only when the second state is in the interior; on the pure boundary the quantity is an imported limit. The framework supplies no state selection and no dynamics, and the field-theoretic relative entropy lives on a module over $\mathbb{B}$ and not in $\mathbb{B}$. No empirical consequence is derived.

## Open Questions

**1. The relative entropy of a field state.** The biquaternion module carries the one-mode truncation of a field. Is there a preferred modular structure on the module, in the sense of a faithful state of the module algebra, whose relative entropy reproduces the finite field-theoretic answer?

**2. The boundary value.** The relative entropy extends continuously to the pure boundary only when the second state is faithful. Is there a framework interpretation of the divergent case, in which the supports fail to nest, in terms of the zero-divisor cone? The divergent case is the one in which the second state is pure and differs from the first: a pure $\tilde{Ϛ}_{\Psi,2}$ has one-dimensional support, which contains the support of $\tilde{Ϛ}_{\Psi,1}$ only when $\tilde{Ϛ}_{\Psi,1}=\tilde{Ϛ}_{\Psi,2}$, and the antipodal pair $\vec s_{\Psi}=-\vec s$ on the sphere is its extreme instance.

**3. The cocycle.** The Connes cocycle flow, which governs the relative modular operator, has a finite-dimensional realization as the flow that multiplies by $\tilde{Ϛ}_{\Psi,\omega}^{i \nu_m r'_t}\tilde{Ϛ}_{\Psi,\xi_{\mathrm{alt}}}^{-i \nu_m r'_t}$, the modular parameter being the dimensionless $\nu_m r'_t$ since $r'_t$ is a material length and an exponent must be a number. Whether that flow has an $\mathbb{B}_{\Psi}$-valued generator in the framework, as the modular flow does, is not worked out here.

**4. The relation to the first law.** The expansion of the relative entropy near coincidence, which is the quantum Fisher information, is the quadratic form whose vanishing controls the first law of entanglement. Whether the framework's closed form makes that law exact, rather than asymptotic, is the subject of the companion article on the modular Hamiltonian.

**5. Empirical contact.** As everywhere in the subcategory, no prediction distinguishing the interpretation from standard quantum information theory is derived.

## Summary

Relative entropy is Umegaki's $S(\rho\|\sigma)=\mathrm{Tr}(\rho\log\rho)-\mathrm{Tr}(\rho\log\sigma)$, extended to general von Neumann algebras by Araki's relative modular operator. It is the basic quantity of the information-theoretic interpretation of quantum theory because it is monotone under every physical process, and in quantum field theory it is the only one of the two entropic quantities that is defined, the local algebras being type III and carrying no density matrix.

The states of the biquaternion algebra are the elements of $\mathbb{B}_{\Psi}$ of the form $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi}\cdot\mathbf e)$ with $|\vec s_{\Psi}|\le1$, and the logarithm of a faithful state is the biquaternion element $\log\tilde{Ϛ}_{\Psi}=\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{4}e_t+i\,\mathrm{artanh}(|\vec s_{\Psi}|)\vec u_s$. The relative entropy of two biquaternion states is therefore a closed expression in their Bloch vectors,
$$
S(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2})
=\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{1-|\vec s|^2}
+|\vec s_{\Psi}|\Big(\mathrm{artanh}|\vec s_{\Psi}|-\mathrm{artanh}|\vec s|\,\cos\gamma\Big),
$$
verified against the explicit matrix computation on generic superpositions and non-negative throughout the Bloch ball. The quantity is asymmetric, reduces to $-\tfrac12\log(1-|\vec s|^2)$ when the first argument is the trace state, tends to $-\tfrac12\log\frac{1-|\vec s|^2}{4}-\mathrm{artanh}(|\vec s|)\cos\gamma_{rs}$ when the first state becomes pure, and has the Kubo–Mori–Bogoliubov metric as its second-order expansion near coincidence.

The framework-specific feature is the boundary. The logarithm is an element of $\mathbb{B}$ exactly on the faithful states; on the pure boundary the state is a zero divisor and $\log\tilde{Ϛ}_{\Psi}$ is not an algebra element, while the relative entropy itself remains finite and continuous. Araki's relative modular operator, whose $(\omega,\omega)$ case is the modular operator of the Tomita–Takesaki companions, is the algebra-level object of which the boxed formula is the finite-dimensional value.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, central, $i^2=-1$ |
| $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$ | Informational (Hermitian) and material (anti-Hermitian) subspaces |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Scalar-part reading of the plain form; $2\,\mathrm{Sc}(e_t)=2$ |
| $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf{M}_2(i)=iI_2$ | Matrix isomorphism $\mathbb{B}\cong M_2(\mathbb{C})$ |
| $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi}\cdot\mathbf e)$ | State of $\mathbb{B}$; Bloch vector $\vec s_{\Psi}$ |
| $\eta_{\pm}=\tfrac12(1\pm|\vec s_{\Psi}|)$ | Eigenvalues of the state |
| $S(\tilde{Ϛ}_{\Psi})=-\tfrac12\log\frac{1-|\vec s_{\Psi}|^2}{4}-|\vec s_{\Psi}|\,\mathrm{artanh}|\vec s_{\Psi}|$ | von Neumann entropy of a biquaternion state |
| $S(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2})$ | Relative entropy; boxed closed form |
| $\cos\gamma=\vec s_{\Psi}\cdot\vec s/(|\vec s_{\Psi}||\vec s|)$ | Bloch-vector angle |
| $\mathcal{M}_{\omega,\xi_{\mathrm{alt}}}$ | Araki relative modular operator |
| $\log\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ | Biquaternion logarithm of a faithful state |
| $|0\rangle\langle0|=\tilde\Pi_{\mathrm{id},1}$ | Vacuum idempotent (pure state) |
| $\tfrac12 e_t$ | Trace state (maximally mixed) |

## Further Reading

- H. Umegaki, "Conditional expectation in an operator algebra. IV. Entropy and information," *Kodai Mathematical Seminar Reports* **14** (1962) 59–85, for the original definition of relative entropy for density matrices.
- H. Araki, "Relative entropy of states of von Neumann algebras," *Publications of the Research Institute for Mathematical Sciences* **11** (1976) 809–833, and "Relative entropy for states of von Neumann algebras II," **13** (1977) 173–192, for the general definition and the relative modular operator.
- M. Ohya and D. Petz, *Quantum Entropy and Its Use* (Springer, 1993), for relative entropy, the data-processing inequality, and the quantum Fisher information.
- G. Lindblad, "Completely positive maps and entropy inequalities," *Communications in Mathematical Physics* **40** (1975) 147–151, for the monotonicity of relative entropy under completely positive maps.
- E. H. Lieb and M. B. Ruskai, "Proof of the strong subadditivity of quantum-mechanical entropy," *Journal of Mathematical Physics* **14** (1973) 1938–1941, for the inequality that monotonicity of relative entropy implies.
- M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the finite-dimensional theory and the Bloch-ball picture.
- R. Haag, *Local Quantum Physics: Fields, Particles, Algebras* (Springer, 1996), for the algebraic setting and the type III character of local algebras.
- H. Araki, "Relative entropy of states of von Neumann algebras," and E. Witten, "Notes on some entanglement properties of quantum field theory," *Reviews of Modern Physics* **90** (2018) 045003, for the finiteness of the relative entropy of a local excitation of the vacuum.
- M. Takesaki, *Theory of Operator Algebras II* (Springer, 2003), for the Connes cocycle and the relative modular condition.
- Companion article [The Hermitian GNS Construction in the Biquaternion Framework](../../../articles_physics/the-hermitian-gns-construction-in-the-biquaternion-framework.html), for the states of $\mathbb{B}$, the Bloch ball, and the modular Hamiltonian.
- Companion article [The Hermitian Tomita–Takesaki Theory under the Biquaternion Framework](../../../articles_physics/the-hermitian-tomita-takesaki-theory-under-the-biquaternion-framework.html), for the modular operator $\mathcal{M}_{\mathrm{mod}}$ and the modular flow.
- Companion article [States, Observables and the Born Weight](../../../articles_physics/states-observables-and-the-born-weight.html), for the state space, the pairing formula, and the pure-state idempotents.
- Companion article [Four-Vectors and the Interval](../../../articles_physics/four-vectors-and-the-interval.html), for the material sector and its zero-divisor cone.
