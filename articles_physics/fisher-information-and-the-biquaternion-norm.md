# __Fisher Information and the Biquaternion Norm__

----> <a href="../articles_physics_simplified/fisher-information-and-the-biquaternion-norm_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Fisher information is the geometric measure of information. For a family of probability distributions labelled by a parameter, it measures how sharply the parameter can be resolved by sampling the distribution, and the Cramér–Rao bound turns it into a limit on the precision of any estimator. Read as a quadratic form, it is the metric of the family: the statistical distance between two nearby members, and the second derivative of the relative entropy.

This article develops the Fisher information of the informational sector $\mathbb{B}_{\Psi}$ of the biquaternion algebra, and its relation to the sector's biquaternion norm. The result is a **reciprocity**. The classical Fisher information of the state's own (spectral) two-outcome family, with respect to the Bloch radius, is the reciprocal of the biquaternion norm,

$$
g_{rr} = \frac{1}{1-|\vec s_{\Psi}|^2} = \frac{1}{4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}},
$$

where $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tilde{Ϛ}_{\Psi}\tilde{Ϛ}_{\Psi}^{\natural} = \tfrac{1}{4}(1-|\vec s_{\Psi}|^2)e_t$ is the biquaternion norm of the state. The two interpretations of a state are therefore reciprocal: the biquaternion norm measures how far the state lies inside the future cone, and the Fisher information measures how sharply a displacement of that position can be detected. The Fisher information is minimal at the maximally mixed state, where the biquaternion norm is largest, and it diverges on the boundary, where the biquaternion norm vanishes.

The boundary is the **zero-divisor cone**. The reciprocity therefore says that the states of maximal information — the states in which an arbitrarily small change of the Bloch radius is detected with arbitrarily high precision — are exactly the pure states, that is, the non-invertible elements of the algebra. The analytic singularity of the logarithm used in the companion article *Coarse-Graining and the Biquaternion Entropy Functional*, the vanishing of the biquaternion norm, and the divergence of the Fisher information are three descriptions of the same locus.

The article proceeds as follows. First the biquaternion norm is set down as a quadratic form on states, together with the Hermitian pairing and the Hilbert–Schmidt distance that it induces. Then the classical Fisher information is defined and evaluated for two families: the **spectral family**, whose distribution is the pair of eigenvalues of the state, and the **measurement family** obtained by reading the state along a fixed axis. The spectral family gives the metric $g_{ij} = \vec{u_s}_i\vec{u_s}_j/(1-|\vec s_{\Psi}|^2)$, of rank one, whose nonzero eigenvalue is the reciprocal of the biquaternion norm; the measurement family gives the general formula. The Fisher information is then identified as the Hessian of the relative entropy, and the Fisher–Rao geometry of the Bloch ball is worked out. The article closes with the bound supplied by the quantum Fisher information, cited from the standard literature and assigned to the sibling quantum category, and with a statement of what the framework derives and what it imports.

The treatment is **classical**. The Fisher information used here is the classical one of a family of probability distributions, and the distributions are the outcomes of a fixed classical measurement on the state. The quantum Fisher information appears only at the end, as the upper bound over all measurements; it is a standard result, it is cited as such, and its biquaternion development belongs to the sibling quantum category rather than here.

The conventions are those of the companion articles. The biquaternion algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; the quaternion basis is $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$; the scalar imaginary is $i$ and is central; the informational sector is the Hermitian subspace $\mathbb{B}_{\Psi}$ and the material sector is the anti-Hermitian subspace $\mathbb{B}_{\Phi}$; the reduction is $2\,\mathrm{Sc}(\tilde{Q}) = 2Q_t$, with $2\,\mathrm{Sc}(e_t) = 2$; and a state is $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t + i\vec s_{\Psi})$ with $|\vec s_{\Psi}|\le 1$.

## The Biquaternion Norm on States

### The State and Its Quadratic Form

A state of the informational sector is

$$
\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}\left(e_t + i\,\vec s_{\Psi}\right), \qquad \vec s_{\Psi} \in \mathbb{R}^3, \quad |\vec s_{\Psi}| \le 1 ,
$$

with $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}) = 1$ and purity $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2) = \tfrac{1}{2}(1+|\vec s_{\Psi}|^2)$. Its biquaternion norm is the quadratic form $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ evaluated on it,

$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}\left(1 - |\vec s_{\Psi}|^2\right)e_t .
$$

The biquaternion norm is a multiple of the identity because $\tilde{Ϛ}_{\Psi}$ is Hermitian; its scalar coefficient is the **biquaternion-norm defect** $\tfrac{1}{4}(1-|\vec s_{\Psi}|^2)$, positive in the interior of the Bloch ball, zero on its boundary, and negative outside. It measures the depth of the state inside the future cone of the form, and the companion article *Coarse-Graining and the Biquaternion Entropy Functional* shows that the entropy functional of the sector is a monotone function of it.

### The Biquaternion Norm of a Difference

The biquaternion norm becomes a **metric** when it is evaluated on differences of states. For two states $\tilde{Ϛ}_{\Psi,1} = \tfrac{1}{2}(e_t+i\vec s_{\Psi})$ and $\tilde{Ϛ}_{\Psi,2} = \tfrac{1}{2}(e_t+i\vec s)$, the difference is the scalar-free element

$$
\tilde{Ϛ}_{\Psi,1} - \tilde{Ϛ}_{\Psi,2} = \tfrac{i}{2}\left(\vec s_{\Psi}-\vec s\right),
$$

and its biquaternion norm is

$$
\langle\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\rangle_{\natural}
= \sum_{\imath\in\{x,y,z\}} \left(\frac{i\left(r_{\imath}-s_{\imath}\right)}{2}\right)^2 e_t
= -\frac{1}{4}\left|\vec s_{\Psi}-\vec s\right|^2 e_t .
$$

Equivalently, the Hermitian pairing gives the Hilbert–Schmidt distance. Since $(\vec s_{\Psi}-\vec s)^2 = -|\vec s_{\Psi}-\vec s|^2 e_t$ for a real pure quaternion,

$$
\left(\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\right)^2
= \left(\frac{i}{2}\right)^2\left(\vec s_{\Psi}-\vec s\right)^2
= \frac{1}{4}\left|\vec s_{\Psi}-\vec s\right|^2 e_t ,
\qquad
2\,\mathrm{Sc}\!\left(\left(\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\right)^2\right) = \frac{1}{2}\left|\vec s_{\Psi}-\vec s\right|^2 ,
$$

so that the Euclidean distance and the biquaternion norm of the difference carry the same information,

$$
\left|\vec s_{\Psi}-\vec s\right|^2 = 2\,2\,\mathrm{Sc}\!\left(\left(\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\right)^2\right) = -4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\rangle_{\natural}.
$$

Two remarks fix the geometry. First, the sign: a difference of two states always has zero scalar part, so its biquaternion norm is **non-positive**, and it vanishes iff the states coincide. The biquaternion norm is positive on the cone of states and negative on their tangent space, and the two facts are the same fact: the Hermitian pairing is positive definite on $\mathbb{B}_{\Psi}$ (inertia $(4,0)$), while the biquaternion norm restricted to the scalar-free elements $\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2} = \tfrac{i}{2}(\vec s_{\Psi}-\vec s)$ is negative definite, the two being related by the factor $i$ that reverses the sign of a quadratic form. Second, the constant: the Hermitian pairing and the biquaternion norm differ by the fixed factor $-\tfrac{1}{2}$ on differences, so they define the same metric up to scale, and every statement about distances below can be read in either.

This is the quadratic form that the Fisher information will refine: the biquaternion norm of a difference gives a **global** distance between two states, and the Fisher information gives the **local** quadratic form whose square root is the infinitesimal distance. The reciprocity is the statement that the two are inverses rather than multiples of one another, which is why it carries information beyond the geometry.

## The Classical Fisher Information

### Definition

Let $\{p(x;\vartheta_{\mathrm{stt}})\}$ be a family of probability distributions on a discrete outcome set, labelled by a real parameter $\vartheta_{\mathrm{stt}}$, and suppose the family is smooth and the distributions have common support. The **Fisher information** of the family with respect to $\vartheta_{\mathrm{stt}}$ is

$$
F(\vartheta_{\mathrm{stt}}) = \sum_x p(r_x;\vartheta_{\mathrm{stt}})\left(\frac{\partial \log p(r_x;\vartheta_{\mathrm{stt}})}{\partial\vartheta_{\mathrm{stt}}}\right)^2
= \sum_x \frac{\left(\partial/\partial\vartheta_{\mathrm{stt}} p(r_x;\vartheta_{\mathrm{stt}})\right)^2}{p(r_x;\vartheta_{\mathrm{stt}})} .
$$

For a multi-parameter family $p(x;\vec\vartheta_{\mathrm{stt}})$ the information is the matrix

$$
g_{ij}(\vec\vartheta_{\mathrm{stt}}) = \sum_x p(r_x;\vec\vartheta_{\mathrm{stt}})\,\partial/\partial\vartheta_{\mathrm{stt},i}\,\log p(r_x;\vec\vartheta_{\mathrm{stt}})\,\partial/\partial\vartheta_{\mathrm{stt},j}\,\log p(r_x;\vec\vartheta_{\mathrm{stt}}),
$$

which is symmetric and positive semidefinite, and is the natural metric of the family. When the family is obtained by measuring a state that depends on the parameter, the information measures how much the measurement reveals about the parameter.

The **Cramér–Rao bound** is the statement that an unbiased estimator $\vartheta_{\mathrm{stt}}{}_{\mathrm{est}}$ built from $m$ independent samples has variance bounded by the reciprocal of the information,

$$
\mathrm{Var}\!\left(\vartheta_{\mathrm{stt}}{}_{\mathrm{est}}\right) \ge \frac{1}{m\,F(\vartheta_{\mathrm{stt}})} .
$$

A large Fisher information means a sharply determined parameter; a divergent Fisher information means asymptotic exactness.

### The Statistical Distance

The information is the infinitesimal form of a distance. If a parameter is rescaled so that $\vartheta_{\mathrm{stt}}$ measures path length in the metric, then the **statistical distance** between neighbouring members is

$$
ds^2 = \sum_{ij} g_{ij}(\vec\vartheta_{\mathrm{stt}})\,d\vartheta_{\mathrm{stt},i} d\vartheta_{\mathrm{stt},j} ,
$$

and the finite distance along a path is the integral of $ds$. The metric is invariant under reparametrisation of the family, which is why it is the geometric object and $F$ is only its coordinate expression. The Fisher information is also, by a standard theorem, the second derivative of the relative entropy along the family: for a family of states $\tilde{Ϛ}_{\Psi}(\vec\vartheta_{\mathrm{stt}})$, the second derivative of the relative entropy at coincidence is the information matrix. That theorem is used in the section on the relative entropy below, and it is what gives the metric its informational meaning.

## Fisher Information in the Informational Sector

### The Spectral Family

The state carries a natural classical distribution: its two eigenvalues in its own basis. Write $\vec u_s = \vec s_{\Psi}/|\vec s_{\Psi}|$ for a state with $\vec s_{\Psi}\neq0$ and let $\tilde\Pi_{\mathrm{id},1,2}(\vec u_s)$ be the corresponding idempotents, so that

$$
\tilde{Ϛ}_{\Psi} = \eta_{+}\tilde\Pi_{\mathrm{id},1}(\vec u_s) + \eta_{-}\tilde\Pi_{\mathrm{id},2}(\vec u_s), \qquad
\eta_{\pm} = \tfrac{1}{2}\left(1\pm|\vec s_{\Psi}|\right).
$$

The pair $(\eta_{+},\eta_{-})$ is a classical two-outcome distribution; it is what a measurement in the eigenbasis of the state reports. Consider the one-parameter family obtained by varying the Bloch radius at fixed direction, so that the parameter is $r = |\vec s_{\Psi}|$ and

$$
p_\pm(r) = \tfrac{1}{2}(1\pm r), \qquad \partial/\partial s p_\pm = \pm\tfrac{1}{2} .
$$

The Fisher information of this **spectral family** is

$$
F_s(s) = \frac{(\partial/\partial s p_+)^2}{p_+} + \frac{(\partial/\partial s p_-)^2}{p_-}
= \frac{1}{4}\left(\frac{1}{\eta_{+}}+\frac{1}{\eta_{-}}\right)
= \frac{1}{4\,\eta_{+}\eta_{-}} .
$$

Since $\eta_{+}\eta_{-} = \tfrac{1}{4}(1-s^2)$, this collapses to

$$
\boxed{\;F_s(s) = \frac{1}{1-s^2} = \frac{1}{4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}\;}.
$$

**The Fisher information of the spectral family is the reciprocal of the biquaternion norm.** This is the central identity of the article, and it is a statement about the algebra: the denominator $1-s^2$ is the scalar part of the biquaternion norm of the state, read from $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}(1-s^2)e_t$, so the whole expression is a function of the state's quadratic invariant. The evaluation is elementary and was checked on the interior superposition $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(\tilde\Pi_{\mathrm{id},1}(\vec e_x)+\tilde\Pi_{\mathrm{id},1}(\vec e_y))$, where $r^2 = \tfrac{1}{2}$, $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{8}e_t$, and both sides give $2$.

### The Information Metric of the Sector

The spectral distribution depends on the Bloch vector only through its length, so the information matrix of the family labelled by $\vec s_{\Psi}$ is obtained by the chain rule. With $\partial/\partial s_i r = \vec{u_s}_i$ one has $\partial/\partial s_i p_\pm = \pm\tfrac{1}{2}\vec{u_s}_i$, and therefore

$$
\boxed{\;g_{ij}(\vec s_{\Psi}) = \sum_\pm \frac{\partial/\partial s_i p_\pm\,\partial/\partial s_j p_\pm}{p_\pm}
= \frac{\vec{u_s}_i\vec{u_s}_j}{1-s^2}
= \frac{\vec{u_s}_i\vec{u_s}_j}{4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}\;}.
$$

The metric is **rank one**: it is the outer product of the radial unit vector with itself, scaled by the reciprocal of the biquaternion norm. Its single nonzero eigenvalue is

$$
\frac{1}{1-s^2} = \frac{1}{4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}},
$$

which is also twice its scalar part, since $\vec u_s$ is a unit vector. The rank and the eigenvalue were checked numerically on the interior superposition: at $\vec s_{\Psi} = \tfrac{1}{2}(\vec e_x+\vec e_y)$ one has $r^2 = \tfrac{1}{2}$, the matrix $\vec{u_s}_i\vec{u_s}_j/(1-s^2) = \vec u_s\vec u_s^{\!\top}/(1-s^2)$ has trace $2$, and its single nonzero eigenvalue is $2 = 1/(1-\tfrac{1}{2}) = 1/(4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural})$. Geometrically this is exactly right: the spectral distribution is invariant under rotations of the Bloch ball, so the information metric is blind to angular displacements and detects only the radial one. The state carries a sphere's worth of directions, and its own eigenvalue pair knows only the radius.

The rank-one character is a property of the *classical* information and is not shared by the quantum information. The full metric of the Bloch ball — the one that measures angular displacements as well — is the **quantum Fisher information metric** $g_{\rm Q}$, which is the subject of the sibling quantum category; the classical metric is its radial shadow and is bounded above by it, the difference between the two forms being the tangential projection,

$$
g_{\rm Q,ij} = \delta_{ij} + \frac{s^2\vec{u_s}_i\vec{u_s}_j}{1-s^2}, \qquad
g_{ij} = \frac{\vec{u_s}_i\vec{u_s}_j}{1-s^2}, \qquad
g_{\rm Q,ij} - g_{ij} = \delta_{ij} - \vec{u_s}_i\vec{u_s}_j .
$$

The comparison of the two measures is meaningful only in a stated normalization, and one is fixed here once for the whole article: the quantum Fisher information is taken in the symmetric-logarithmic-derivative normalization $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}L^2)$, in which the metric has the radial and tangential components $g_{\rm Q,ss} = 1/(1-s^2)$ and $g_{\rm Q,\Omega\Omega} = s^2$, and the classical metric of the spectral family is exactly its radial component. The **Bures** metric of the standard geometry of mixed states is one quarter of that metric in the normalization in which the Bures distance of two pure states equals their Fubini–Study distance; in that normalization the distance from the maximally mixed state to the boundary is $\pi/4$, whereas the classical Fisher–Rao distance computed below is $\pi/2$. The factor of four is a choice of normalization and not a disagreement between the two accounts, and every comparison between the classical and the quantum measure in this article is made in the quantum Fisher normalization. The contrast is made precise at the end of the article.

### The Measurement Family

A complementary family is obtained by fixing a measurement axis $\vec u$ and varying the state along an arbitrary path $\vec s_{\Psi}(\vartheta_{\mathrm{stt}})$. The outcome distribution is

$$
p_\pm(\vartheta_{\mathrm{stt}}) = \tfrac{1}{2}\left(1 \pm \vec u\cdot\vec s_{\Psi}(\vartheta_{\mathrm{stt}})\right),
$$

and the chain rule gives

$$
\boxed{\;F(\vartheta_{\mathrm{stt}}) = \sum_\pm \frac{\left(\partial/\partial\vartheta_{\mathrm{stt}} p_\pm\right)^2}{p_\pm}
= \frac{\left(\vec u\cdot\,d\vec s_{\Psi}/d\vartheta_{\mathrm{stt}}\right)^2}{1-\left(\vec u\cdot\vec s_{\Psi}\right)^2}\;},
$$

which is the general classical Fisher information of a binary measurement on a qubit state. Two specialisations are worth recording. If the path is radial and the measurement is along the state, so that $\vec u = \vec u_s$, the result reduces to $F = \left(dr/d\vartheta_{\mathrm{stt}}\right)^{2}/(1-s^2)$, whose metric coefficient is the rank-one result above. If the measurement axis is orthogonal to the state and to its tangent, the information vanishes: the outcome distribution is uniform, and no parameter can be read from it.

The measurement family also makes the divergence at the boundary transparent. As $\vec u\cdot\vec s_{\Psi}\to\pm1$ the outcome distribution becomes deterministic, and the information diverges whenever the parameter keeps moving the outcome probabilities, $\partial/\partial\vartheta_{\mathrm{stt}}\,(\vec u\cdot\vec s_{\Psi})\neq0$; a state at the boundary of the ball is a pure state, a zero divisor, and the corresponding classical distribution has one outcome of probability one. A deterministic distribution distinguishes a parameter by its vanishing probability of the other outcome, and that is a signal of unbounded precision per sample. The qualification is not idle. A path that arrives at the boundary tangentially to the sphere, at the point where the measurement axis meets it, so that $\partial/\partial\vartheta_{\mathrm{stt}}\,(\vec u\cdot\vec s_{\Psi})\to0$ at the same rate as $1-(\vec u\cdot\vec s_{\Psi})^2\to0$, keeps the information finite there: on the interior path $\vec s_{\Psi}(\vartheta_{\mathrm{stt}}) = (1-{\vartheta_{\mathrm{stt}}}^2)(\cos\vartheta_{\mathrm{stt}}\,\vec e_x + \sin\vartheta_{\mathrm{stt}}\,\vec e_y)$ read along $\vec u = \vec e_x$ one has $\vec u\cdot\vec s_{\Psi} = (1-{\vartheta_{\mathrm{stt}}}^2)\cos\vartheta_{\mathrm{stt}}$, and the information tends to $3$ as $\vartheta_{\mathrm{stt}}\to0$ even though the state tends to a pure state.

## The Reciprocity and Its Meaning

The identity $F_s = 1/(4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural})$ is a reciprocity in the strict sense: the biquaternion norm of the state and the Fisher information of its spectral family are multiplicative inverses, up to the fixed constant $4$. Four consequences organise the interpretation.

**The maximally mixed state carries the least radial information.** At $\vec s_{\Psi} = 0$ the biquaternion norm is maximal, $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}e_t$, and $F_s = 1$. The state $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}e_t$ is the state of least distinguishability: its two eigenvalue probabilities are equal and their derivative with respect to the radius is the smallest possible relative to the probabilities. It is the maximum-entropy state of the companion article, and it is the minimum-information state here.

**The pure states carry unbounded radial information.** At $|\vec s_{\Psi}| = 1$ the biquaternion norm vanishes and $F_s$ diverges. The pure states are the zero divisors, the states whose logarithm does not exist, and the states of zero entropy; they are also the states of divergent Fisher information. The coincidence is not accidental. The biquaternion-norm defect $1-s^2$ is the scale at which the state's two eigenvalues are separated from the deterministic endpoints, and a state near an endpoint is maximally informative about its distance from it.

**The information is a function of the biquaternion norm alone.** Every expression above is a function of $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}$ and of the direction $\vec u_s$, and the radial part is a function of $\langle\cdot\rangle_{\natural}$ alone. The biquaternion norm is thus the single quadratic invariant that carries the state's geometry, its entropy, and its Fisher information. The three interpretations are monotonically related: as $\langle\cdot\rangle_{\natural}$ decreases from its central maximum to zero, the entropy decreases from $\log 2$ to zero and the Fisher information increases from $1$ to infinity.

**The metric is the Hessian of the relative entropy.** The reciprocity can be derived a second way, which identifies the Fisher information as the curvature of the information-theoretic divergence rather than merely as the variance of an estimator. This is the subject of the next section.

## Fisher Information as the Hessian of Relative Entropy

The relative entropy of two states of the sector is

$$
D\!\left(\tilde{Ϛ}_{\Psi,1}\,\|\,\tilde{Ϛ}_{\Psi,2}\right) = 2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi,1}\left(\log\tilde{Ϛ}_{\Psi,1} - \log\tilde{Ϛ}_{\Psi,2}\right)\right)
= 2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi,1}\left(\log\tilde{Ϛ}_{\Psi,1} - \log\tilde{Ϛ}_{\Psi,2}\right)\right),
$$

which is the algebra's transcription of the classical Kullback–Leibler divergence; on the diagonal states it is the ordinary divergence of the two outcome distributions. The standard information-geometric theorem states that the Fisher information is the second derivative of this divergence along a family:

$$
g_{ij}(\vec\vartheta_{\mathrm{stt}}) = \left.\frac{\partial^2}{\partial\vartheta_{\mathrm{stt},i}\partial\vartheta_{\mathrm{stt},j}}\right|_{\vec\vartheta_{\mathrm{stt}}=\vec\vartheta_{\mathrm{stt},0}} D\!\left(\tilde{Ϛ}_{\Psi}(\vec\vartheta_{\mathrm{stt}})\,\|\,\tilde{Ϛ}_{\Psi}(\vec\vartheta_{\mathrm{stt},0})\right).
$$

For the radial spectral family the divergence is

$$
D(r\,\|\,r_0) = \eta_{+}(r)\log\frac{\eta_{+}(r)}{\eta_{+}(r_0)} + \eta_{-}(r)\log\frac{\eta_{-}(r)}{\eta_{-}(r_0)},
$$

and its second derivative at $r = r_0$ is $1/(1-r_0^2)$. The identity was verified numerically at $r_0 = 0.4$: a central second difference of the divergence at step $10^{-4}$ returns $1.1904761946$ against the exact $1/(1-0.16) = 1.1904761905$, an agreement to seven figures. So the reciprocity is not an accident of the two-outcome formula; it is the statement that the biquaternion norm of the state is the inverse of the curvature of the sector's relative entropy.

This is the precise sense in which the Fisher information is the **local** version of the biquaternion norm's geometry. The biquaternion norm of a difference is a quadratic form on finite displacements, giving a global distance between two states; the Fisher information is the same quadratic form on infinitesimal displacements, weighted by the state at which the displacement is made. The weighting is the reciprocal of the local biquaternion norm, and the weight is what makes the information metric position-dependent while the biquaternion-norm distance is not.

## The Fisher–Rao Geometry of the Bloch Ball

For the radial spectral family the statistical line element is

$$
d\ell = \frac{ds}{\sqrt{1-s^2}} ,
$$

whose integral from the centre to the radius $s$ is

$$
d_{\rm FR}(s) = \int_0^s \frac{du}{\sqrt{1-u^2}} = \arcsin s .
$$

The Fisher–Rao distance from the maximally mixed state to the pure sphere is therefore

$$
d_{\rm FR}(1) = \arcsin 1 = \frac{\pi}{2},
$$

a finite number: the boundary is at finite statistical distance even though the Fisher information diverges there. The divergence is the statement that the *rate* of distinguishability blows up at the boundary, not that the boundary is unreachable. This is the standard geometry of the qubit state space read in the classical (spectral) metric, and it is the reason a mixed state can be continuously deformed to a pure one while each infinitesimal step remains statistically resolvable.

The metric is degenerate, however, and the degeneracy is the honest limitation of the classical interpretation. Since $g_{ij} = \vec{u_s}_i\vec{u_s}_j/(1-s^2)$ has rank one, it defines a length only for radial paths; angular displacements of the Bloch ball cost nothing in this metric. The full Riemannian metric of the ball, which makes the state space a genuine geometry, is the quantum Fisher information metric, and the next section states its relation to the classical one.

## The Quantum Bound, and the Boundary of This Treatment

The classical Fisher information depends on the measurement. The standard theorem of Braunstein and Caves states that its maximum over all measurements of a family of states is the **quantum Fisher information** of the family,

$$
F(\vartheta_{\mathrm{stt}}) \le F_Q(\vartheta_{\mathrm{stt}}) \quad \text{for every measurement}, \qquad
F_Q(\vartheta_{\mathrm{stt}}) = \max_{\text{measurements}} F(\vartheta_{\mathrm{stt}}) ,
$$

with equality attained for the measurement in the eigenbasis of the symmetric logarithmic derivative. For the pure-state family $\vec s_{\Psi}(\vartheta_{\mathrm{stt}})$ with $|\vec s_{\Psi}(\vartheta_{\mathrm{stt}})| = 1$ the quantum Fisher information is the squared speed of the Bloch vector,

$$
F_Q(\vartheta_{\mathrm{stt}}) = \left|\left(d\vec s_{\Psi}/d\vartheta_{\mathrm{stt}}\right)(\vartheta_{\mathrm{stt}})\right|^2 ,
$$

which was checked numerically on the unit-speed family $\vec s_{\Psi}(\vartheta_{\mathrm{stt}}) = (\sin\vartheta_{\mathrm{stt}}, 0, \cos\vartheta_{\mathrm{stt}})$, where it equals $1$ and is attained by the optimal measurement while the classically wrong measurement returns $0$. The reader should note the division of labour: the **classical** information, its metric and its reciprocity with the biquaternion norm are the subject of this article, and they are the radial shadow of the full geometry; the **quantum** information, its relation to the Bures metric and to the Fubini–Study geometry, and the associated estimation theory are the subject of the sibling quantum category, and they are cited here as standard results rather than developed.

The bound also explains the rank-one degeneracy of the classical metric from the other side. The classical metric is bounded above by the rank-three quantum Fisher metric $g_{\rm Q}$ in the normalization fixed above, and the directions in which the classical metric vanishes are exactly those the quantum information fills. The biquaternion norm controls the radial direction; the angular directions are controlled by the quantum geometry, which the biquaternion norm does not see.

## What Is Derived and What Is Imported

**Derived from the algebra.** The biquaternion norm of a difference, $\langle\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\rangle_{\natural} = -\tfrac{1}{4}|\vec s_{\Psi}-\vec s|^2 e_t$, and its equivalence with the trace-pairing distance; the spectral decomposition of the state and the eigenvalue pair $(\eta_{+},\eta_{-})$; the Fisher information of the spectral family, $F_s = 1/(1-s^2)$; the identification of that denominator with the biquaternion-norm defect, $F_s = 1/(4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural})$; the rank-one information metric $g_{ij} = \vec{u_s}_i\vec{u_s}_j/(1-s^2)$; the general measurement formula; and the Fisher–Rao distance $\arcsin s$ with the finite boundary distance $\pi/2$. All of these are worked out in the basis and, where numerical, checked on the interior superposition $\tfrac{1}{2}(\tilde\Pi_{\mathrm{id},1}(\vec e_x)+\tilde\Pi_{\mathrm{id},1}(\vec e_y))$ rather than on a pure state.

**Imported from standard mathematics and physics.** The definition of the classical Fisher information and its reparametrisation invariance; the Cramér–Rao bound; the theorem that the Fisher information is the Hessian of the relative entropy; the Braunstein–Caves bound and the formula for the quantum Fisher information of a pure-state family, with the symmetric-logarithmic-derivative normalization $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}L^2)$ and the factor of four that relates it to the Bures metric of the standard geometry; and the Bures and Fubini–Study metrics. Each is transcribed as standard.

**Not supplied.** The framework does not pick out a preferred measurement axis, so the classical information is measurement-dependent except in the spectral family. It does not supply the angular part of the metric; that is the quantum Fisher information. And it predicts no departure from the standard information geometry of a two-level system, which it reformulates in the algebra's coordinates.

## Summary

A state of the informational sector is $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t+i\vec s_{\Psi})$, $|\vec s_{\Psi}|\le1$, with biquaternion norm $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}(1-|\vec s_{\Psi}|^2)e_t$. The biquaternion norm of a difference of states is a negative multiple of the squared Euclidean distance, $\langle\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\rangle_{\natural} = -\tfrac{1}{4}|\vec s_{\Psi}-\vec s|^2 e_t$, so the same quadratic form supplies the sector's metric.

The **Fisher information of the spectral family** — the classical two-outcome distribution formed by the state's eigenvalues $\eta_{\pm} = \tfrac{1}{2}(1\pm|\vec s_{\Psi}|)$ — is

$$
\boxed{\;F_s = \frac{1}{1-|\vec s_{\Psi}|^2} = \frac{1}{4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}\;},
$$

**the reciprocal of the biquaternion norm.** In three dimensions the information metric of the family is the rank-one form

$$
g_{ij} = \frac{\vec{u_s}_i\vec{u_s}_j}{1-|\vec s_{\Psi}|^2}
= \frac{\vec{u_s}_i\vec{u_s}_j}{4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}},
$$

whose single nonzero eigenvalue is the reciprocity above. For a measurement along a fixed axis $\vec u$ and a family $\vec s_{\Psi}(\vartheta_{\mathrm{stt}})$, the classical information is $F(\vartheta_{\mathrm{stt}}) = (\vec u\cdot\,d\vec s_{\Psi}/d\vartheta_{\mathrm{stt}})^2/(1-(\vec u\cdot\vec s_{\Psi})^2)$.

The reciprocity is the sector's version of the identification of information with geometry. The biquaternion norm is maximal at the maximally mixed state, where the Fisher information is minimal, and it vanishes on the zero-divisor cone, where the Fisher information diverges; the entropy of the companion article *Coarse-Graining and the Biquaternion Entropy Functional* is a third monotone interpretation of the same invariant. The Fisher information is also the Hessian of the relative entropy, $g_{ij} = \partial^2/\partial\vartheta_{\mathrm{stt},i}\partial\vartheta_{\mathrm{stt},j} D(\tilde{Ϛ}_{\Psi}(\vec\vartheta_{\mathrm{stt}})\|\tilde{Ϛ}_{\Psi}(\vec\vartheta_{\mathrm{stt},0}))$, so the biquaternion norm and the curvature of the divergence are inverses. The Fisher–Rao distance from the maximally mixed state to the pure sphere is $\pi/2$, finite even though the information diverges at the boundary.

The classical metric is the radial shadow of the full quantum Fisher information metric, in the normalization $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}L^2)$ of which the Bures metric of the standard geometry is one quarter; the angular directions and the optimal-measurement bound $F\le F_Q$ belong to the sibling quantum category and are cited as standard.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Informational (Hermitian) and material (anti-Hermitian) subspaces |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Central scalar imaginary |
| $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t+i\vec s_{\Psi})$ | State, Bloch vector $\vec s_{\Psi}$, $|\vec s_{\Psi}|\le1$ |
| $2\,\mathrm{Sc}(\tilde{Q}) = 2Q_t$ | Doubled scalar part, $2\,\mathrm{Sc}(e_t)=2$ |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ | Biquaternion norm |
| $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}(1-|\vec s_{\Psi}|^2)e_t$ | Biquaternion norm of a state |
| $\tfrac{1}{4}(1-|\vec s_{\Psi}|^2)$ | Biquaternion-norm defect |
| $\langle\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\rangle_{\natural} = -\tfrac{1}{4}|\vec s_{\Psi}-\vec s|^2 e_t$ | Biquaternion norm of a difference (metric) |
| $2\,\mathrm{Sc}((\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2})^2) = \tfrac{1}{2}|\vec s_{\Psi}-\vec s|^2$ | Hilbert–Schmidt distance |
| $\eta_{\pm} = \tfrac{1}{2}(1\pm|\vec s_{\Psi}|)$ | Spectral (pointer) probabilities |
| $\vec u_s = \vec s_{\Psi}/|\vec s_{\Psi}|$ | Bloch direction |
| $F(\vartheta_{\mathrm{stt}}) = \sum_x (\partial/\partial\vartheta_{\mathrm{stt}} p)^2/p$ | Classical Fisher information |
| $g_{ij}(\vec\vartheta_{\mathrm{stt}})$ | Fisher information matrix (metric) |
| $F_s = 1/(1-|\vec s_{\Psi}|^2) = 1/(4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural})$ | Reciprocity of Fisher information and biquaternion norm |
| $g_{ij} = \vec{u_s}_i\vec{u_s}_j/(1-|\vec s_{\Psi}|^2)$ | Rank-one information metric of the spectral family |
| $F(\vartheta_{\mathrm{stt}}) = (\vec u\cdot\,d\vec s_{\Psi}/d\vartheta_{\mathrm{stt}})^2/(1-(\vec u\cdot\vec s_{\Psi})^2)$ | Measurement-family information |
| $D(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2}) = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi,1}(\log\tilde{Ϛ}_{\Psi,1}-\log\tilde{Ϛ}_{\Psi,2}))$ | Relative entropy |
| $g_{ij} = \partial^2/\partial\vartheta_{\mathrm{stt},i}\partial\vartheta_{\mathrm{stt},j} D$ | Fisher information as the Hessian of the relative entropy |
| $d_{\rm FR}(s) = \arcsin s$ | Fisher–Rao distance from the maximally mixed state |
| $F_Q(\vartheta_{\mathrm{stt}}) = |d\vec s_{\Psi}/d\vartheta_{\mathrm{stt}}|^2$ (pure family) | Quantum Fisher information (standard, sibling category) |
| $g_{\rm Q,ij} = \delta_{ij} + s^2\vec{u_s}_i\vec{u_s}_j/(1-s^2)$ | Quantum Fisher information metric, normalization $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}L^2)$ |
| $g_{\rm Q,ss} = 1/(1-s^2)$, $g_{\rm Q,\Omega\Omega} = s^2$ | Its radial and tangential components |
| $g_{\rm Q,ij} - g_{ij} = \delta_{ij} - \vec{u_s}_i\vec{u_s}_j$ | Tangential projection by which the classical metric is dominated |
| $g_{\rm Bures} = \tfrac{1}{4}g_{\rm Q}$ | Bures metric in the Fubini–Study normalization; distance to the boundary $\pi/4$ |

## Further Reading

- R. A. Fisher, "On the mathematical foundations of theoretical statistics," *Philosophical Transactions of the Royal Society A* **222** (1922) 309–368, for the definition of the information and the estimation bound.
- H. Cramér, *Mathematical Methods of Statistics* (Princeton, 1946), for the Cramér–Rao inequality.
- C. R. Rao, "Information and the accuracy attainable in the estimation of statistical parameters," *Bulletin of the Calcutta Mathematical Society* **37** (1945) 81–91, for the information metric and the bound.
- S. Amari and H. Nagaoka, *Methods of Information Geometry* (American Mathematical Society, 2000), for the Fisher metric, its invariance, and the Hessian-of-divergence identity.
- S. Kullback, *Information Theory and Statistics* (Wiley, 1959), for the relative entropy and its role in discrimination.
- S. L. Braunstein and C. M. Caves, "Statistical distance and the geometry of quantum states," *Physical Review Letters* **72** (1994) 3439–3443, for the quantum Fisher information and the bound on the classical information.
- W. K. Wootters, "Statistical distance and Hilbert space," *Physical Review D* **23** (1981) 357–362, for the statistical distance of quantum states and its relation to the Hilbert–Schmidt and Bures metrics.
- A. Peres, *Quantum Theory: Concepts and Methods* (Kluwer, 1995), for the Bloch-ball geometry and the geometry of two-level states.
- M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the qubit state space and the metrics on it.
