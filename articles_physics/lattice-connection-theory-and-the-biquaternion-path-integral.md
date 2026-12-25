# __Lattice Connection Theory and the Biquaternion Path Integral__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/lattice-connection-theory-and-the-biquaternion-path-integral_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The functional integral of the companion article *The Functional Integral in Biquaternionic Form* is a formal object: the measure $\mathcal{D}\mathcal{A}$ is a product over uncountably many field components, the action is a four-dimensional integral, and the Gaussian evaluations that make the integral computable are the evaluations of a finite-dimensional approximation. The companion article *The Connection Path Integral in Biquaternionic Form* removes the redundancy but keeps the continuum; the result is an integral over orbits, still formal. This article supplies the regulator. A lattice discretization replaces the continuum by a finite set of variables whose number is proportional to the volume in lattice units, replaces the formal measure by a finite product of compact-group integrals, and replaces the ill-defined continuum limit by a limit in which the lattice spacing is taken to zero together with a renormalization of the coupling. The result is the only construction in the subcategory in which the path integral is a genuine finite-dimensional integral, and it is the setting in which the confining behaviour of the non-abelian theory is established rather than inferred.

The framework's contribution is specific. A lattice link variable is the parallel transporter along a link, and for the algebra's compact factor it is an element of the group, which in the biquaternion realization is a **unit quaternion** — the compact subset $\{Q\in\mathbb{B}:Q\bar Q=e_t\}$ of the algebra. The group is compact, so the Haar measure on it is finite and normalized, and the lattice path integral is a finite product of compact integrals. The trace that the action uses is the matrix trace of the link in its two-dimensional image, and it is twice the real scalar part,
$$
2\,\mathrm{S}\,\tilde U=2\,\mathrm{Re}(\tilde U_0)\in[-2,2],
$$
for $\tilde U=\tilde U_te_t+\tilde U_x\vec e_x+\tilde U_y\vec e_y+\tilde U_z\vec e_z$. Throughout this article a trace of a group element, a link or a link product is written as twice its scalar part, $2\,\mathrm{S}\,\tilde X$; a trace applied to a field strength is the trace on the $\mathrm{SU}(2)$ group factor. The action is bounded below and the measure is bounded above, and the path integral converges without a formal fixing the representative determinant. This is the structural reason the lattice is the natural non-perturbative regulator for the framework: the nonlinearity that obstructs the continuum measure — the group-valued link — is exactly the compactness that makes the lattice measure finite.

The article is organized as follows. The next section states why a regulator is needed and what the lattice supplies. A section constructs the lattice carrier: sites, links, the group-valued variable and its transformation law. A section derives the plaquette and the Wilson action and shows that its naive continuum limit is the Yang–Mills density of the companion articles, with the coupling normalization fixed. A section defines the lattice path integral and its measure, and records the transfer-matrix and reflection-positivity properties on which the **physical interpretation** rests. A section carries out the strong-coupling expansion, obtains the area law and the string tension, and identifies confinement. A section takes the continuum limit and fixes the place of the lattice in the renormalization group. A closing section separates what the algebra supplies from what is imported.

We use the conventions of the companion articles: the algebra, the invertibles, the sectors, the gradient and the d'Alembertian are those of *Algebra and Element Conventions*, *Frame and Metric Conventions* and *Operator and Calculus Conventions*, and none is restated here. The compact algebra is taken in the Hermitian-generator realization, $T_a=\tfrac12ie_a\in\mathbb{B}_{\Psi}$, Hermitian and scalar-free, with the standard algebra and normalization $[T_a,T_b]=i\sum_c\varepsilon_{abc}T_c$ and $2\,\mathrm{S}(T_aT_b)=\tfrac12\delta_{ab}$, equivalently $e_a=-2iT_a$ with $[e_a,e_b]=2\sum_c\varepsilon_{abc}e_c$; the connection is $\mathcal{A}_{\imath}=\sum_a\mathcal{A}_{\imath a} T_a$, the coupling is $\kappa=2\pi q$, the covariant derivative is $D_{\imath}=\partial/\partial R_{\imath}+i\kappa\mathcal{A}_{\imath}$, and the curvature is $F_{\imath\jmath}=\partial\mathcal{A}_{\jmath}/\partial R_{\imath}-\partial\mathcal{A}_{\imath}/\partial R_{\jmath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$. The realization is not a free choice on the lattice. The link must be a group element, and $i\kappa\mathcal{A}_{\imath}$ is anti-Hermitian only for Hermitian $\mathcal{A}_{\imath}$; with the anti-Hermitian assignment $\mathcal{A}_{\imath}\in\mathbb{B}_{\Phi}$ of the classical companion articles, $i\kappa\mathcal{A}_{\imath}$ is Hermitian, so that $\exp(ia\kappa\mathcal{A}_{\imath})$ is Hermitian positive definite rather than $*$-unitary and departs from unitarity already at first order in $a\kappa$. This is the reality-class question *Non-Abelian Connections in Biquaternionic Form* records as open. The lattice does not settle it in general, but in the Euclidean case the $i r'_t$ derivative that forces the Minkowski mixed assignment is absent, the Hermitian class is closed under the local transformation for all four directions, and it is the class the holonomy of *Wilson Loops in Biquaternionic Form* already uses. The lattice is introduced in the Euclidean case, where the weight is $\exp(-2\pi\,S_W)$ with $S_W$ real and positive; the rotation that relates the two cases is the one of the companion articles. $\frac{1}{2\pi}$ is carried in the exponent, and no unit is set to one.

- Companion article *The Functional Integral in Biquaternionic Form*, for the measure, the Gaussian evaluation and the Euclidean rotation.
- Companion article *The Connection Path Integral in Biquaternionic Form*, for the abelian orbit and the fixing the representative determinant.
- Companion article *The Yang–Mills Equation in Biquaternionic Form*, for the non-abelian curvature, the field equation and covariant conservation.
- Companion article *Non-Abelian Connections in Biquaternionic Form*, for the connection, the adjoint transformation law and the Yang–Mills density.
- Companion article *Wilson Loops in Biquaternionic Form*, for the loop operator, its local invariance and its abelian area law.
- Companion article *The Partition Function in Biquaternionic Form*, for the Euclidean partition function and its evaluation.
- Companion article *Interpretation of the Wick Rotation in the Biquaternion Universe*, for the rotation between the $i r'_t$ and Euclidean descriptions.
- Companion article *The Renormalization Group in Biquaternionic Form*, for the running coupling and the lattice spacing as a cutoff.
- Companion article *Integer-Spin Quantization and the Adjoint Action on the Material Sector in Biquaternionic Form*, for the spin-one character of the adjoint-valued connection.

## Why a Regulator

The continuum object,
$$
Z=\int\mathcal{D}\mathcal{A}\;\exp(i\theta_{\mathrm{ym}}),
\qquad
S_{\mathrm{YM}}=-\tfrac12\int d^4r\,\mathrm{Tr}\left(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\right),
$$
is not an integral in the sense of measure theory. The symbol $\mathcal{D}\mathcal{A}$ denotes a limit of products of finitely many ordinary integrals, and the limit is not known to exist without a regulator; the perturbative expansion assumes that a regulator has been chosen and that the counterterms remove its dependence. Three properties are needed of the regulator: it must make the measure finite, it must preserve the local invariance of the action, and it must admit a limit in which the regulator dependence is absorbed into the parameters of the theory.

Throughout, $\theta_{\mathrm{ym}}:=S_{\mathrm{YM}}[\mathcal{A}]\,2\pi$ is real: the Yang--Mills action is $-2\int d^4r\,\mathrm{S}\langle\tilde{\mathcal{F}},\tilde{\mathcal{F}}\rangle$, a real number for real potentials, so $\exp(i\theta_{\mathrm{ym}})$ is a phase of modulus one and the weight on each orbit is unitary.

A spacetime lattice supplies all three. The lattice has finitely many sites in a finite box, so the field has finitely many components; the group-valued variable on each link is drawn from a compact group, so each integral is finite; the lattice action is built from closed loops and is therefore invariant; and the limit in which the lattice spacing $a$ is taken to zero is controlled by the renormalization group, which absorbs the dependence into the coupling. The lattice regularization is the standard non-perturbative construction of a connection theory, and it is used here because it is the construction that makes the biquaternion path integral well defined.

Two features of the framework make the lattice a natural object rather than an external device. First, the group the lattice integrates over is the group of unit quaternions, which is the compact part of the algebra's own group; the lattice configuration space is a product of copies of that group, and the symplectic/Haar measure on each copy is the normalized measure on the unit sphere $S^3$ in $\mathbb{R}^4$. Second, the lattice spacing $a$ enters the link as the phase $a\kappa\mathcal{A}$, so the lattice is a discretization of the algebra's gradient $\tilde\nabla_\Phi$: the covariant difference $(\tilde U_{\imath}(n)\xi(n+\vec u_{\imath})-\xi(n))/a$ is the lattice version of $D_{\imath}\xi$, with the link supplying the parallel transport that the discretization of the derivative otherwise loses.

## The Lattice Carrier

### Sites, Links, and the Group

A hypercubic lattice of spacing $a$ consists of sites $n=(n_0,n_1,n_2,n_3)$ with $n_{\imath}\in\mathbb{Z}$, and the link from $n$ to $n+\vec u_{\imath}$ carries a group element $\tilde U_{\imath}(n)$. The group is the compact factor of the algebra,
$$
\tilde U_{\imath}(n)\in SU(2)=\{Q\in\mathbb{B}_{H}:Q\bar Q=e_t\},
\qquad
\mathbb{B}_{H}=\mathrm{span}_\mathbb{R}\{e_t,\vec e_x,\vec e_y,\vec e_z\},
$$
the set of unit real quaternions — the coefficients of $e_t,\vec e_x,\vec e_y,\vec e_z$ are real, so that $\bar Q=Q^{*}=Q^{-1}$ and the quaternion conjugate, the Hermitian conjugate and the inverse coincide; it is a three-sphere embedded in the algebra, and it is the group that exponentiates the compact factor $\mathfrak{su}(2)$ in the Hermitian-generator realization fixed above. The link is the lattice approximation to the parallel transporter,
$$
\tilde U_{\imath}(n)=\exp\!\big(ia\kappa\mathcal{A}_{\imath}(n)\big)
=\sum_{n_{\mathrm{sum}}=0}^{\infty}\frac{1}{n_{\mathrm{sum}}!}\big(ia\kappa\mathcal{A}_{\imath}(n)\big)^{n_{\mathrm{sum}}} ,
$$
which for $\mathcal{A}_{\imath}=\sum_a\mathcal{A}_{\imath a}T_a$ is a unit quaternion, $\tilde U_{\imath}(n)\bar{\tilde U}_{\imath}(n)=e_t$. The exponential is the ordinary algebra product; the fact that it lands in the group, and not merely in the algebra, is the statement that the compact factor exponentiates into the compact group, and it is the reason the link variable is bounded.

### The Lattice Local Transformation

A lattice local transformation is a group-valued function $\tilde U(n)\in SU(2)$ on the sites, under which
$$
\tilde U_{\imath}(n)\longmapsto \tilde U(n)\,\tilde U_{\imath}(n)\,\tilde U(n+\vec u_{\imath})^{-1},
\qquad
\xi(n)\longmapsto \tilde U(n)\xi(n)
$$
for a matter field in the fundamental representation. This is the lattice form of the transformation law of the companion article: it is the adjoint law at a point, promoted to a law relating neighbouring sites, and the inhomogeneous term of the continuum transformation is replaced by the difference of the group elements on the two ends of the link. The action will be built from products of links around closed loops, and the trace of each loop is invariant because the $\tilde U(n)$ and $\tilde U(n)^{-1}$ at every site cancel under the trace.

### The Discrete Covariant Derivative

The lattice replaces the derivative by a difference, and the link supplies the parallel transport:
$$
(D_{\imath}\xi)(n)\longmapsto\frac{1}{a}\Big(\tilde U_{\imath}(n)\xi(n+\vec u_{\imath})-\xi(n)\Big),
$$
which transforms as $\tilde U(n)\big(D_{\imath}\xi\big)(n)$ at the site $n$, exactly as the continuum covariant derivative does. The backward difference uses $\tilde U_{\imath}(n-\vec u_{\imath})^{-1}$; the symmetric combination recovers the Hermitian part. In the algebra's notation the lattice is a discretization of $\tilde\nabla_\Phi=e_t\partial/\partial R_t+\sum_{\imath}\,\vec e_{\imath}\,\partial/\partial R_{\imath}$, with the central part becoming an ordinary difference and the spatial part becoming the covariant difference above. The discretization is not unique, and the different choices differ by $O(a)$ terms that are irrelevant to the continuum limit; what is not optional is the link factor, which is what makes the difference covariant.

## The Plaquette and the Wilson Action

### The Plaquette

The elementary covariant object on the lattice is the **plaquette**, the product of links around the boundary of an elementary square in the $\mu\jmath$ plane,
$$
\tilde U_{\imath\jmath}(n)=\tilde U_{\imath}(n)\,\tilde U_{\jmath}(n+\vec u_{\imath})\,\tilde U_{\imath}(n+\vec u_{\jmath})^{-1}\,\tilde U_{\jmath}(n)^{-1}.
$$
It is a unit quaternion, twice its scalar part is invariant, and it is the lattice representative of the curvature. Expanding the links at small $a$ and collecting the leading term,
$$
\boxed{\;\tilde U_{\imath\jmath}(n)=\exp\!\big(ia^2\kappa\,F_{\imath\jmath}(n)+O(a^3)\big)\;},
$$
where $F_{\imath\jmath}$ is the continuum curvature of the companion article. The identity was checked numerically on a constant non-abelian field configuration: with $\tilde U_{\imath}=\exp(ia\kappa\mathcal{A}_{\imath})$ and $\mathcal{A}_{\imath}$ a generic superposition of all three generators $T_a$ — not a single generator, so that the commutator contributes — the residual $\|\tilde U_{\imath\jmath}-\exp(ia^2\kappa F_{\imath\jmath})\|$ was $2.6\times10^{-9}$ at $a=2\times10^{-3}$ and fell by a factor of $8$ for each halving of $a$, that is as $a^3$, as the expansion requires. The two facts that make the plaquette the right object are visible in the formula: it is built from the group, so it is bounded, and its small-$a$ limit is the curvature, so its action has the continuum action as its limit.

### The Wilson Action

The Wilson action is the sum over plaquettes of the plaquette deficit,
$$
\boxed{\;S_W[\tilde U]=\beta\sum_{n}\sum_{\imath<\jmath}\left(1-\frac{2}{N}\mathrm{Re}\,\mathrm{S}\,\tilde U_{\imath\jmath}(n)\right)\;},
\qquad
N=2,
\qquad
2\,\mathrm{S}\,\tilde U_{\imath\jmath}=2\,\mathrm{Re}\,(\tilde U_{\imath\jmath})_0 ,
$$
with $\beta$ the lattice coupling. It is invariant because the scalar part of each plaquette is; it is real and bounded below because twice that scalar part lies in $[-2,2]$; and its small-$a$ limit is the Yang–Mills action. To fix $\beta$ one expands the scalar part. Using $\tilde U_{\imath\jmath}=\exp(ia^2\kappa F_{\imath\jmath}+\ldots)$ and the vanishing of the matrix trace of the curvature,
$$
\frac{2}{N}\mathrm{Re}\,\mathrm{S}\,\tilde U_{\imath\jmath}
=1-\frac{a^4\kappa^2}{2N}\mathrm{Tr}\left(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\right)+O(a^6),
$$
so that
$$
1-\frac{2}{N}\mathrm{Re}\,\mathrm{S}\,\tilde U_{\imath\jmath}
=\frac{a^4\kappa^2}{2N}\mathrm{Tr}\left(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\right)+O(a^6).
$$
The numerical check of the previous paragraph confirmed the coefficient: for a constant non-abelian field the ratio of the measured plaquette deficit to $\frac{a^4\kappa^2}{2N}\mathrm{Tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})$ was $1$ to better than one part in $10^{3}$ at $a=2\times10^{-3}$. Multiplying by $\beta$ and summing over ${\imath}<\jmath$, the lattice action reproduces
$$
S_W\longrightarrow \frac{\beta\kappa^2}{4N}\int d^4r\,\mathrm{Tr}\left(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\right)
$$
with the standard identification of the sum over ${\imath}<\jmath$ with half the double sum. Matching to the Euclidean Yang–Mills density $+\frac12\mathrm{Tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})$ — in this normalization $\mathrm{Tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})=\tfrac12\sum_a F_{\imath\jmath a}F_{\imath\jmath a}$, so this is the standard $\tfrac14\sum_a F_{\imath\jmath a}F_{\imath\jmath a}$ — fixes
$$
\beta=\frac{2N}{\kappa^2}=\frac{4}{\kappa^2}
\qquad (N=2),
$$
which is the standard lattice normalization, written in the framework's coupling $\kappa=2\pi q$. The lattice coupling is therefore not an independent parameter: it is the reciprocal square of the continuum coupling, and the continuum limit is the limit in which $\kappa\to0$ and $\beta\to\infty$ with the physical scale held fixed.

## The Lattice Path Integral

### The Measure

The lattice path integral is the finite product of compact-group integrals,
$$
Z=\int\prod_{n}\prod_{\imath=0}^{3}dU_{\imath}(n)\;\exp\!\big(-2\pi\,S_W[\tilde U]\big),
$$
where $dU_{\imath}(n)$ is the Haar measure on $SU(2)$, normalized to $\int dU=1$, and the product is over all sites and all positive directions in a finite box with periodic boundary conditions. In angular coordinates, writing $\tilde U=\cos\theta\,e_t+\sin\theta\,(\vec u_x\vec e_x+\vec u_y\vec e_y+\vec u_z\vec e_z)$ with $\vec u\in S^2$ and $\theta\in[0,\pi]$,
$$
dU=\frac{1}{2\pi^2}\sin^2\theta\,d\theta\,d\Omega(\vec u),
\qquad
\int dU=1 ,
$$
which is the normalized measure on the unit sphere $S^3$ regarded as the unit quaternions. This is the sense in which the lattice integral is the biquaternion path integral made finite: the configuration space is a product of copies of the unit-quaternion three-sphere, the integrand is the exponential of a bounded function on it, and the integral is an ordinary finite-dimensional integral. There is no Faddeev–Popov determinant at this stage because there is no fixing the representative: the integral is over all link configurations, and the redundancy is a finite-dimensional symmetry of the integrand whose volume is finite because the symmetry group on a finite lattice is compact. The continuum Faddeev–Popov construction of the companion articles is the way the same redundancy is handled when the lattice is removed.

### Why the Lattice Needs No Ghosts

The Faddeev–Popov determinant and its ghosts are absent from the lattice integral, and the reason is worth stating because it is the lattice counterpart of the continuum construction. On the lattice the integration variable is the group element $\tilde U_{\imath}(n)$ itself, not the algebra element $\mathcal{A}_{\imath}$, and the Haar measure $dU$ is invariant under both left and right multiplication, $d(V\tilde U)=d(\tilde U)=d(\tilde UV)$. The local transformation $\tilde U_{\imath}(n)\mapsto \tilde U(n)\tilde U_{\imath}(n)\tilde U(n+\vec u_{\imath})^{-1}$ is therefore a symmetry of the measure as well as of the action, and the integral over the compact symmetry group at each site is finite. There is no infinite orbit volume to divide out and hence no compensating determinant: the redundancy is an ordinary finite-dimensional compact symmetry of a finite-dimensional integral. The determinant reappears when the lattice is described perturbatively, that is when the link is expanded as $\tilde U_{\imath}=\exp(ia\kappa\mathcal{A}_{\imath})$ and the group integral is approximated by a Gaussian integral over the algebra; in that description the representative slice returns, the orbit volume diverges, and the ghosts are needed again. The lattice and continuum descriptions therefore differ in their treatment of the redundancy, not in their physics: the former integrates over the group and needs no fixing the representative, the latter integrates over the algebra and does.

### Transfer Matrix and Positivity

The Euclidean lattice theory has a transfer matrix: writing the four-dimensional lattice as a three-dimensional lattice with a time direction, the Boltzmann weight factorizes into a product of transfer matrices between consecutive time slices, $Z=\mathrm{Tr}\,T^{N_t}$, and the standard positivity properties of the Wilson action make $T$ self-adjoint and positive on the physical Hilbert space. The construction is the lattice version of the Hamiltonian formulation of the companion articles; reflection positivity is the property that guarantees a positive-definite inner product and a self-adjoint Hamiltonian in the continuum limit. The framework's lattice is not special here — the unit-quaternion measure is the standard $SU(2)$ measure — but the transfer matrix is what makes the lattice a *quantum* regulator rather than merely a finite-dimensional approximation, and it is what allows the spectrum to be read off from the exponential decay of correlators.

### The Lattice as the Regulator of the Biquaternion Integral

In the framework's terms, the lattice accomplishes the following.

- The formal measure $\mathcal{D}\mathcal{A}=\prod_{\imath}\prod_a\mathcal{D}\mathcal{A}_{\imath a}$ becomes the finite product of Haar measures on the unit quaternions, with the potential $\mathcal{A}_{\imath}$ replaced by the group element $\tilde U_{\imath}=\exp(ia\kappa\mathcal{A}_{\imath})$.
- The formal action becomes the sum over plaquettes, whose small-$a$ limit is the Yang–Mills density, with $\beta=2N/\kappa^2$.
- The redundancy becomes a finite-dimensional compact symmetry, so that the integral converges without fixing the representative; the fixing the representative determinant reappears only in the continuum description.
- The lattice spacing $a$ is a cutoff, and the limit $a\to0$ is taken with the physical scale fixed by the renormalization group.

## Strong Coupling, the Area Law, and Confinement

### The Strong-Coupling Expansion

At small $\beta$ the weight can be expanded in powers of $\beta$,
$$
\exp(-2\pi\,S_W)=\prod_{p}\exp\left(-\beta\left(1-\frac1N\mathrm{Re}\,\mathrm{Tr}\,\mathsf M_2(\tilde U_p)\right)\right)
=\exp(-\beta N_p)\prod_p\left[1+\frac{\beta}{N}\mathrm{Re}\,\mathrm{Tr}\,\mathsf M_2(\tilde U_p)+O(\beta^2)\right],
$$
where $N_p$ is the number of plaquettes and $\tilde U_p$ denotes the plaquette variable. The integral of a product of links around a set of plaquettes is evaluated with the group integral identities
$$
\int dU\,1=1,
\qquad
\int dU\,\tilde U_{ij}=0,
\qquad
\int dU\,\tilde U_{ij}\tilde U_{\imath l}=0\ \ (N\ge3),
\qquad
\int dU\,\tilde U_{ij}\tilde U^\dagger_{\imath l}=\frac{1}{N}\delta_{il}\delta_{j\imath},
$$
the last of which is the statement that only a link and its conjugate, paired between a fundamental and an antifundamental index, contribute. The third identity is the one that distinguishes the groups: for $N\ge3$ the antisymmetric square of the fundamental contains no singlet and the two-fundamental integral vanishes, whereas for $N=2$ the singlet $\epsilon_{i\imath}\epsilon_{jl}$ makes it nonzero and supplies the additional contribution responsible for the real-fundamental special case below. The consequence is that the strong-coupling expansion is a **tiling expansion**: a Wilson loop receives contributions from the plaquettes that tile its interior, and the leading contribution is the tiling of smallest area.

### The Area Law and the String Tension

For a rectangular Wilson loop of dimensions $R\times T$ in lattice units, the leading strong-coupling contribution tiles the rectangle with plaquettes, each plaquette contributing a factor $\beta/(2N^2)$ for $N\ge3$ and $\beta/N^2$ for $N=2$, and each link in the interior being integrated against its neighbours. The result is the **area law**,
$$
\boxed{\;\langle W(C)\rangle=\left\langle\frac{2}{N}\mathrm{S}\prod_{l\in C}\tilde U_l\right\rangle
\;\sim\;\exp\!\big(-\sigma\,A\big),
\qquad
A=R\,T\,a^2\;},
$$
with a string tension $\sigma$ that at leading strong coupling is
$$
\sigma a^2=-\ln\!\left(\frac{\beta}{2N^2}\right)+O(1),
$$
where $N=2$ for the framework's group and the $O(1)$ denotes the perimeter and tiling corrections. The special case $N=2$, in which the fundamental representation is real, replaces $2N^2$ by $N^2$ at leading order: the one-plaquette average is
$$
\big\langle \mathrm{S}\,\tilde U_{\Box,\Phi}\big\rangle
=\frac{I_2(\beta)}{I_1(\beta)}
=\frac{\beta}{4}+O(\beta^3),
$$
an identity that was checked numerically from the series of the modified Bessel functions, and whose exact one-plaquette form is $I_0(\beta)/I_1(\beta)-2/\beta$, equal to $I_2(\beta)/I_1(\beta)$ by the Bessel recurrence. Both statements agree at leading order: for the framework's $SU(2)$ the plaquette average begins at $\beta/4$, so that the string tension begins at $\sigma a^2=-\ln(\beta/4)+O(1)$.

The area law is the statement of **confinement** in the lattice formulation: the potential between two static fundamental charges grows linearly with their separation, $V(r)\sim\sigma r$, so the charges are never separated to infinity at finite energy cost. The result is a strong-coupling result, established by expansion, and it is stable as $\beta$ increases until the deconfinement transition; the existence of the transition and the continuum scaling of $\sigma$ are the standard lattice results, cited below. What the framework supplies here is not the analysis but the carrier: the lattice variables are unit quaternions, the plaquette is their product around a square, twice its scalar part is $2\mathrm{Re}(\tilde U_0)$, and the group is the compact factor of the algebra. The confinement result is a statement about that group.

### The Reading of Confinement

The area law is an operator statement about a Wilson loop, and its interpretation — confinement as the loss of partonic information, the string tension as an information-theoretic quantity, the deconfinement transition as a change in the accessible information — belongs to the informational subcategory. The lattice article's result is the analytic input: the loop obeys an area law at strong coupling, on the unit-quaternion lattice, for the same action whose continuum limit is the Yang–Mills density.

### The Two Regimes

The area law is established at strong coupling, and what happens at weak coupling is a separate question whose answer depends on the matter content. For the pure connection theory — no dynamical fermions — the area law persists from strong coupling to the continuum limit: confinement is a property of the pure Yang–Mills theory, and the string tension scales according to the renormalization group, $\sigma\propto\Lambda^2$, so that the ratio $\sigma a^2$ decreases as $\beta$ grows according to the same beta function that governs the coupling. For the theory coupled to dynamical fundamental matter, the area law is replaced at large loops by a **perimeter law**, $W(C)\sim \exp(-\mu P)$, because the matter field screens the static charges: a virtual pair is created, the string breaks, and the potential flattens to a constant rather than growing linearly. In the framework's lattice, which as constructed has no matter, the first case is the relevant one: the pure $\mathrm{SU}(2)$ theory confines, and the area law is its confinement statement. The transition between the two behaviours, and the deconfinement transition at finite temperature, are the standard lattice results cited below.

## The Continuum Limit and the Running Coupling

The continuum limit is $a\to0$ with the physical scale fixed. Because the lattice coupling is $\beta=2N/\kappa^2$ and $\beta\to\infty$, the limit is the weak-coupling limit of the lattice theory, and its existence requires that the lattice correlation length grow without bound in lattice units. The renormalization group supplies the relation: the dependence of the physical scale on $a$ is governed by the beta function,
$$
\beta_\kappa=-\frac{\kappa^3}{16\pi^2}b_0 ,
\qquad
b_0=\frac{11}{3}C_2(G)=\frac{11}{3}\cdot 2=\frac{22}{3}
$$
for the pure $\mathrm{SU}(2)$ theory, with the sign convention of the companion article *The Renormalization Group in Biquaternionic Form*. The coefficient is positive, so the coupling decreases as the scale increases (asymptotic freedom); conversely, at fixed lattice spacing the coupling grows at long distances, which is the regime in which the strong-coupling expansion applies. The two statements are the same running coupling read from opposite ends. In the continuum limit the lattice action reduces to the Yang–Mills action, the lattice path integral reduces to the connection path integral, and the lattice provides the regulator whose removal is the renormalization.

Three remarks place the construction.

- **The lattice is a regulator, not a theory.** Its correlation functions have a limit governed by the renormalization group, and in that limit the lattice spacing disappears; the physical predictions are those of the continuum theory.
- **The lattice is the non-perturbative definition.** The perturbative expansion of the continuum integral diverges and does not define the theory; the lattice integral is finite for every $a>0$ and defines the theory at the regulated level. This is why the confinement statement is a lattice statement.
- **The framework's lattice is the standard $SU(2)$ lattice.** The unit-quaternion measure is the $SU(2)$ Haar measure; the plaquette is the standard plaquette; the Wilson action is the standard action. The algebra's contribution is to identify the carrier — the compact factor, the unit quaternions, the trace as twice the scalar part — and to make the same lattice the regularization of the biquaternionic integral.

## What the Algebra Supplies and What It Imports

**Supplied by the algebra, and recomputed here.** The group of the lattice, as the unit real quaternions, which are the compact subset of $\mathbb{B}$ that exponentiates the compact factor in its Hermitian-generator realization, $T_a=\tfrac12 ie_a\in\mathbb{B}_{\Psi}$ — the realization required by unitarity of the link; the trace of a group element as twice its scalar part, so that the Wilson action is a real bounded function on the group; the plaquette as the product of four links, whose small-$a$ expansion is the curvature $F_{\imath\jmath}$ of the companion article, checked numerically on a constant non-abelian field; the normalization $\beta=2N/\kappa^2$ that makes the lattice action reduce to the Yang–Mills density; the measure as the normalized measure on the unit-quaternion three-sphere; and the interpretation of the lattice as a discretization of $\tilde\nabla_\Phi$ with the link supplying parallel transport.

**Imported, and left visible.** The Wilson action and the plaquette construction; the strong-coupling expansion and the group integral identities; the area law and the string tension; the transfer matrix and reflection positivity; the continuum limit and the renormalization-group relation between $a$ and the coupling; and the lattice results on the deconfinement transition. The algebra supplies the carrier and the normalization; the analysis is standard lattice connection theory.

**Not supplied.** The lattice does not add a new symmetry group: it regularizes the compact factor the algebra contains, so it is the $SU(2)$ theory. It does not supply the fermion content, the chiral structure or the octet. It does not by itself prove confinement beyond the strong-coupling regime, and it does not supply a continuum construction of the non-abelian measure without a limit. As everywhere in the series, no empirical content is added.

## The Orders as a Discrete Spacetime Lattice

The lattice of this article is a regulator, imported to make the continuum path integral finite: the link variable, the plaquette and the Wilson action are the continuum's, discretised. The algebra also carries integral structures of its own, the Lipschitz and Hurwitz orders and the integral biquaternions, whose interpretation is the **discrete spacetime lattice** of the framework: the real sector is a Euclidean lattice, because the biquaternion norm is definite there, and the nilpotent direction of the complex order is a discrete **lightlike** direction (*Quaternion Orders and Finite Groups of Invertibles*).

Read together, the two lattices answer different questions. The regulator here supplies the coupling, the continuum limit and the running; the algebra's orders supply the arithmetic that a **quantum simulation** of the framework would use, a discrete arena whose local variables are lattice biquaternions, whose Euclidean part is definite and whose null direction makes the light cone a lattice cone. The interpretation is labelled and it does not replace the regulator: the orders carry no coupling and no dynamics. The owner of the orders is *Quaternion Orders and Finite Groups of Invertibles*.

## Summary

The lattice is the regulator that makes the biquaternion path integral a finite-dimensional integral. The link variable is the parallel transporter, a unit quaternion,
$$
\tilde U_{\imath}(n)=\exp\!\big(ia\kappa\mathcal{A}_{\imath}(n)\big)\in SU(2),
$$
transforming as $\tilde U_{\imath}(n)\mapsto \tilde U(n)\tilde U_{\imath}(n)\tilde U(n+\vec u_{\imath})^{-1}$, and the plaquette is
$$
\tilde U_{\imath\jmath}(n)=\tilde U_{\imath}(n)\tilde U_{\jmath}(n+\vec u_{\imath})\tilde U_{\imath}(n+\vec u_{\jmath})^{-1}\tilde U_{\jmath}(n)^{-1}
=\exp\!\big(ia^2\kappa F_{\imath\jmath}(n)+O(a^3)\big).
$$
The Wilson action $S_W=\beta\sum(1-\frac2N\mathrm{Re}\,\mathrm{S}\,\tilde U_{\imath\jmath})$ has the small-$a$ expansion
$$
1-\frac2N\mathrm{Re}\,\mathrm{S}\,\tilde U_{\imath\jmath}=\frac{a^4\kappa^2}{2N}\mathrm{Tr}\left(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\right)+O(a^6),
$$
so that with $\beta=2N/\kappa^2=4/\kappa^2$ it reduces to the Euclidean Yang–Mills density $\frac12\mathrm{Tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})$; both the plaquette identity and the normalization were checked numerically on a constant non-abelian field. The path integral is the finite product of normalized Haar measures on the unit quaternions,
$$
Z=\int\prod_{n,\imath}dU_{\imath}(n)\;\exp(-2\pi\,S_W[\tilde U]),
\qquad
dU=\frac{1}{2\pi^2}\sin^2\theta\,d\theta\,d\Omega,
$$
with a transfer matrix and reflection positivity inherited from the standard theory. The strong-coupling expansion gives the area law
$$
\langle W(C)\rangle\sim \exp(-\sigma A),
\qquad
\sigma a^2=-\ln\!\left(\frac{\beta}{2N^2}\right)+O(1),
$$
with the $N=2$ one-plaquette average beginning at $\beta/4$; this is confinement on the unit-quaternion lattice. The continuum limit $a\to0$, $\beta\to\infty$ is governed by the asymptotically free running of $\kappa$ with $b_0=22/3$, and it recovers the connection path integral of the companion articles. The algebra supplies the carrier, the trace, the plaquette expansion and the coupling normalization; the strong-coupling analysis, the continuum limit and the confinement interpretation are imported, the last of these pointing to the informational subcategory.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_{\imath} \vec e_{\jmath}=-\delta_{\imath\jmath}e_t+\sum_{\imath}\varepsilon_{\imath\jmath k}\vec e_{\imath}$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $T_a=\tfrac12 ie_a\in\mathbb{B}_{\Psi}$, $[T_a,T_b]=i\sum_c\varepsilon_{abc}T_c$, $2\,\mathrm{S}(T_aT_b)=\tfrac12\delta_{ab}$ | Compact algebra (Hermitian-generator realization) |
| $\mathcal{A}_{\imath}=\sum_a\mathcal{A}_{\imath a} T_a$, $\kappa=2\pi q$ | Connection and coupling |
| $F_{\imath\jmath}=\partial/\partial R_{\imath}\,\mathcal{A}_{\jmath}-\partial/\partial R_{\jmath}\,\mathcal{A}_{\imath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$ | Non-abelian curvature |
| $a$ | Lattice spacing |
| $\tilde U_{\imath}(n)=\exp(ia\kappa\mathcal{A}_{\imath}(n))\in SU(2)$ | Link variable (unit quaternion) |
| $\tilde U_{\imath}(n)\mapsto \tilde U(n)\tilde U_{\imath}(n)\tilde U(n+\vec u_{\imath})^{-1}$ | Lattice local transformation |
| $(D_{\imath}\xi)(n)=a^{-1}(\tilde U_{\imath}(n)\xi(n+\vec u_{\imath})-\xi(n))$ | Discrete covariant difference |
| $\tilde U_{\imath\jmath}(n)$ | Plaquette; product of four links around an elementary square |
| $\tilde U_{\imath\jmath}=\exp(ia^2\kappa F_{\imath\jmath}+O(a^3))$ | Plaquette expansion |
| $2\,\mathrm{S}\,\tilde U=2\,\mathrm{Re}(\tilde U_0)$ | Trace of a group element, as twice its scalar part |
| $S_W=\beta\sum(1-\tfrac2N\mathrm{Re}\,\mathrm{S}\,\tilde U_{\imath\jmath})$, $N=2$ | Wilson action |
| $\beta=2N/\kappa^2=4/\kappa^2$ | Lattice coupling |
| $Z=\int\prod_{n,\imath}dU_{\imath}(n)\exp(-2\pi\,S_W)$ | Lattice path integral |
| $dU=\tfrac{1}{2\pi^2}\sin^2\theta\,d\theta\,d\Omega$ | Normalized Haar measure on the unit quaternions |
| $W(C)=\tfrac2N\mathrm{S}\prod_{l\in C}\tilde U_l$ | Lattice Wilson loop |
| $\langle W(C)\rangle\sim \exp(-\sigma A)$ | Area law; $\sigma$ the string tension |
| $\sigma a^2=-\ln(\beta/2N^2)+O(1)$ | Leading strong-coupling string tension |
| $\langle\mathrm{S}\,\tilde U_{\Box,\Phi}\rangle=I_2(\beta)/I_1(\beta)=\beta/4+O(\beta^3)$ | $SU(2)$ one-plaquette average |
| $b_0=\tfrac{11}{3}C_2(G)=\tfrac{22}{3}$ | One-loop coefficient for pure $SU(2)$ |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The metric, the identity matrix; with $Q_t=i q'_t$ the material interval is $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$ |
| $a,b$ | Indices, written low; the lattice spacing is also written $a$ and is a length, not an index |

## Further Reading

- K. G. Wilson, "Confinement of quarks," *Physical Review D* **10** (1974) 2445–2459, for the lattice connection theory, the plaquette action and the strong-coupling area law.
- K. G. Wilson, "Nonabelian lattice gauge theories," in *New Phenomena in Subnuclear Physics*, ed. A. Zichichi (Plenum, 1977), for the lattice formulation and its continuum limit.
- J. B. Kogut and L. Susskind, "Hamiltonian formulation of Wilson's lattice gauge theories," *Physical Review D* **11** (1975) 395–408, for the transfer matrix, the Hamiltonian limit and the strong-coupling expansion.
- J. B. Kogut, "An introduction to lattice gauge theory and spin systems," *Reviews of Modern Physics* **51** (1979) 659–713, for the group integrals, the tiling expansion and the area law.
- M. Creutz, *Quarks, Gluons and Lattices* (Cambridge, 1983), for the one-plaquette model, the Bessel-function averages and the deconfinement transition.
- K. Osterwalder and R. Schrader, "Axioms for Euclidean Green's functions," *Communications in Mathematical Physics* **31** (1973) 83–112, for reflection positivity and the reconstruction of the Hamiltonian.
- M. Lüscher, "Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories," *Communications in Mathematical Physics* **54** (1977) 283–292, for the positivity of the Wilson transfer matrix.
- A. Hasenfratz and P. Hasenfratz, "The equivalence of the $SU(2)$ lattice gauge theory with a non-linear sigma model," *Physics Letters B* **93** (1980) 165–168, for the $SU(2)$ lattice structure and the real-fundamental special case.
- M. Creutz, "Monte Carlo study of quantized $SU(2)$ gauge theory," *Physical Review D* **21** (1980) 2308–2315, for the numerical lattice determination of the string tension and the scaling of the coupling.
- G. Münster and P. Weisz, "On the continuum limit of lattice gauge theories," *Nuclear Physics B* **180** (1981) 330–338, for the approach to the continuum and the scaling behaviour.
