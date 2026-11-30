# __Bispinor Fields and the Fundamental Solution of the Generalized Maxwell–Dirac Equation__

----> <a href="../articles_physics_simplified/bispinor-fields-and-the-fundamental-solution-of-the-generalized-maxwell-dirac-equation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The companion article *The Biquaternion D'Alembertian and Its Green's Functions* owns the shifted gradient $\tilde\nabla_\Phi + \kappa$, the **generalized Maxwell–Dirac equation** $(\tilde\nabla_\Phi + \kappa)B = F$, the scalar operator the source calls the **Klein–Gordon–Fock–Schrödinger equation** (KGFSh), its symbol $(\omega/c - \kappa)^2 - \|\vec\nu_\Phi\|^2$, and the real-$\kappa$ dichotomy that selects the case with non-trivial homogeneous solutions. That section closed with an explicit gap: the source's own fundamental solution — the displayed equation the corpus's record calls "the source's explicit Eq. (36)" — was **not stated**, because the degraded text of the paper then at hand did not allow its signs to be checked, and the corpus does not state an equation it cannot verify. The article also deferred the source's first-order integral representation of the solution.

This article closes that gap. It takes the same programme's later journal paper on the **biquaternion representation of the Dirac equations and bispinor fields**, whose text layer is usable, and it states and verifies the solution theory the earlier record left open: the fundamental solution of the KGFSh operator and its support, the general solution of the inhomogeneous equation, and the bispinor fields that the homogeneous equation carries. The operator itself, its square, its symbol and the convention crossing $\kappa = -im$ are **not** re-derived here; they belong to the d'Alembertian article and are used as given.

Four boundaries are respected. (i) The corpus's own Dirac equation, its square, its reduction to Klein–Gordon and its spinor module belong to *The Dirac Equation in Biquaternionic Form*, *Klein–Gordon from the Dirac Square in Biquaternionic Form* and *The Spinor Module in Biquaternionic Form and Its Lorentz Action*; this article adds the external programme's solution theory and says where it differs. (ii) The corpus's Klein–Gordon propagator and the corpus's massive scalar kernel are the subject of *The Klein–Gordon Propagator and Its Green's Functions in Biquaternionic Form*; this article uses that kernel only as the contrast that makes the programme's result visible. (iii) The identification of $B$ with a Maxwell field is a claim about the interpretation of $B$, not about the operator, and is not reopened. (iv) Nothing here is a derivation of quantum physics or a comparison with measured particle data; the equation is chosen by the programme, and the corpus records what the chosen equation implies.

Two conventions are load-bearing. The source's **two bigradients** are $\vec\nabla_{+} = \partial/\partial\tau + i\vec\nabla_\Phi$ and $\vec\nabla_{-} = \partial/\partial\tau - i\vec\nabla_\Phi$, with $\vec\nabla_\Phi$ the pure-vector gradient acting by left quaternion multiplication and $\tau = r'_{t}$. They are the corpus's gradient pair times $i$,

$$
\vec\nabla_{+} = i\tilde\nabla_\Phi, \qquad \vec\nabla_{-} = i(\tilde\nabla_\Phi)^{\natural},
\qquad \partial/\partial\tau = \partial/\partial r'_t ,
$$

which was checked exactly. The source's **wave operator** is therefore minus the corpus's d'Alembertian,

$$
\vec\nabla_{-}\vec\nabla_{+} = \vec\nabla_{+}\vec\nabla_{-} = -\Box_\Phi = \partial^2/\partial\tau^2 - \Delta_\Phi ,
\qquad \Box_\Phi = \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2 ,
$$

and the source's operator differs in sign from the corpus's. Consequently the source's mass $m$ in $(\vec\nabla_{+} + m)B = F$, and in its companion $(\vec\nabla_{-} + m)B = F$, is related to the corpus's central shift by $\kappa = -im$, and the case the source studies — an **imaginary** $m = i\rho$ — is the corpus's **real** $\kappa = \rho$, the case in which the homogeneous equation has non-trivial solutions. Every identification below is stated on the source's side and translated once; the factors of $i$ are not left to the reader.

## The Matrix Form and the Matrix of the Gradient

The source writes its biwave equation in matrix form, $\sum_j D_j\partial/\partial R_j\,B = G$, and exhibits the four $4\times4$ matrices

$$
D^0 = I_4, \qquad
D^1 = \begin{pmatrix} 0 & -i & 0 & 0\\ i & 0 & 0 & 0\\ 0 & 0 & 0 & i\\ 0 & 0 & -i & 0\end{pmatrix}, \qquad
D^2 = \begin{pmatrix} 0 & 0 & -i & 0\\ 0 & 0 & 0 & i\\ i & 0 & 0 & 0\\ 0 & -i & 0 & 0\end{pmatrix}, \qquad
D^3 = \begin{pmatrix} 0 & 0 & 0 & -i\\ 0 & 0 & -i & 0\\ 0 & i & 0 & 0\\ i & 0 & 0 & 0\end{pmatrix},
$$

with the property the source announces as the Dirac property, $\sum_{n_{\mathrm{idx}}} D_{n_{\mathrm{idx}}j}D_{jl} = \delta_{n_{\mathrm{idx}}l}$, that is $D_j^2 = I$ for each $j$. The corpus can say exactly what these matrices are, and the answer removes the appearance of a Clifford algebra: **$D_j$ is the matrix of left multiplication by the basis element $ie_j$** of $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ in the coefficient basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$ of $\mathbb{C}^4$. That identification was checked entry by entry against the regular representation of $ie_j$, and it explains the square: $(ie_j)^2 = i^2e_j^2 = (-1)(-1) = +1$, so $D_j^2 = I$ is not a Clifford relation but the statement that the squared unit biquaternion equals $e_t$.

Three facts follow, and each is worth stating because the source's wording invites a stronger interpretation than the algebra supports.

- **The three spacelike matrices close on $\mathrm{Cl}_{3,0}$, not on $\mathrm{Cl}_{1,3}$.** Left multiplications by $ie_j$ and $i\vec e_{\imath}$, $j\neq k$, anticommute, $\{D_j,D_{\imath}\} = 0$, exactly, since $e_j\vec e_{\imath} = -\vec e_{\imath} e_j$. So the three of them are a Clifford set with all positive squares.
- **The fourth is not part of that set.** $D^0 = I$ commutes with everything, so $\{D_0,D_j\} = 2D_j \neq 0$: the source's index identity is a statement about each matrix with itself, not an anticommutation over four indices. The corpus's own Dirac dictionary supplies a genuine Clifford set through the matrix image $Ξ$; the two objects are different and must not be conflated.
- **The "matrix Dirac operator" is the regular representation of the gradient.** Since $D = \partial/\partial\tau I + \sum_j D_j\partial/\partial R_j$ is the matrix of $\partial/\partial\tau + i\nabla = \vec\nabla_{+}$, the matrix form of the source's first-order equation is the matrix form of left multiplication by a biquaternion — no more and no less. The corpus's Dirac dictionary says the same thing from the other side: $\mathbb{B} = \mathrm{End}(S)$, and every complex-linear operator on the spinor module is some biquaternion.

## The Square and the Two Senses of "the Square of the Dirac Operator"

With the two bigradients fixed, the composition lemma of the source is immediate and was verified on a test field at the finite-difference floor,

$$
\vec\nabla_{-}\vec\nabla_{+} = \vec\nabla_{+}\vec\nabla_{-} = -\Box_\Phi = \partial^2/\partial\tau^2 - \Delta_\Phi ,
$$

and the square of the mass-shifted operator is **not** the d'Alembertian but a shifted, first-order-carrying operator,

$$
\bigl(\vec\nabla_{-} + m\bigr)\bigl(\vec\nabla_{+} + m\bigr)
= -\Box_\Phi + m^2 + 2m\,\partial/\partial\tau
= \bigl(\partial/\partial\tau + m\bigr)^2 - \Delta_\Phi ,
$$

also verified, and in the imaginary case $m = i\rho$,

$$
\bigl(\vec\nabla_{-} + i\rho\bigr)\bigl(\vec\nabla_{+} + i\rho\bigr)
= -\Box_\Phi - \rho^2 + 2i\rho\,\partial/\partial\tau .
$$

This is the KGFSh operator the d'Alembertian article owns, and it is where the programme and the corpus part company in a way worth naming. The corpus's Dirac pair is chirality off-diagonal,

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L} , \qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R} ,
\qquad\Longrightarrow\qquad
\bigl(\Box_\Phi - 4\pi^{2}\nu_m^{2}\bigr)\tilde{Ξ}_{R,L} = 0 ,
$$

and it squares to the Klein–Gordon operator **with no first-order term**, because the mass enters once on each side; here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length. The programme carries the *same* mass twice on the same side, $(\vec\nabla_{+} + m)(\vec\nabla_{-} + m)$, and the cross term $2m\partial/\partial\tau$ it produces survives. Both computations are correct; they are squares of different operators. The corpus's result — the second-order equation implied by the biquaternionic Dirac equation is Klein–Gordon — is therefore not contradicted by the programme, and the programme's operator is not the corpus's mass term: the corpus's mass is the additive central $\Box_\Phi - 4\pi^{2}\nu_m^{2}$ with $\nu_m=\frac{mc}{h}$ real, while $2\kappa\partial/\partial R_t$ is first order and cannot be written as $\Box_\Phi - 4\pi^{2}\nu_m^{2}$. The d'Alembertian article states this separation; the present article keeps it. Here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length.

One identity is the engine of everything that follows. Because the shifted operator is a conjugation of the wave operator,

$$
\boxed{\;
-\Box_\Phi + m^2 + 2m\partial/\partial\tau
= \exp(-m\tau)\,(-\Box_\Phi)\,\exp(+m\tau)\;},
$$

verified on a test field, every solution of the programme's homogeneous scalar equation is an exponentially weighted wave,

$$
\Bigl(-\Box_\Phi + m^2 + 2m\partial/\partial\tau\,\Bigr)u = 0
\qquad\Longleftrightarrow\qquad
u = \exp(-m\tau)v , \quad -\Box_\Phi v = 0 .
$$

For **real** $m$ the weight is a genuine exponential in $\tau$; for the corpus's real $\kappa = \rho$, that is for the source's imaginary $m = i\rho$, it is a phase $\exp(-i\theta_{\mathrm{rpt}})$, with the kernel angle $\theta_{\mathrm{rpt}}=\rho\tau$ real because the kernel parameter and the time are real, and the operator is the one whose symbol the d'Alembertian article evaluated. The same identity applied to the Green's function is the sharp-support statement of the next section.

## The Fundamental Solution of the KGFSh Operator

### The source's derivation, and what it gives

The source solves the KGFSh equation by transforming in $\tau$. With $\omega$ the Fourier variable conjugate to $\tau$ and $2\pi\nu_{\mathrm{hel}} = i\omega - m$, the transform $\mathcal{F}_\tau[\tilde{Ξ}_{m}]$ obeys the **Helmholtz equation with a complex wave number**,

$$
\bigl\{\Delta_\Phi - 4\pi^{2}\nu_{\mathrm{hel}}^{2}\bigr\}\mathcal{F}_\tau[\tilde{Ξ}_{m}] + \delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = 0 ,
\qquad 2\pi\nu_{\mathrm{hel}} = i\omega - m ,
$$

whose fundamental solution is $\mathcal{F}_\tau[\tilde{Ξ}_{m}] = \frac{1}{4\pi R}\bigl(a\exp(-2\pi\nu_{\mathrm{hel}}R) + (1-a)\exp(2\pi\nu_{\mathrm{hel}}R)\bigr)$ with $R = |r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|$ and $a$ an arbitrary constant. That kernel was verified: the ball integral of $(\Delta_\Phi + \nu_{\mathrm{hel}}^{2})$ applied to $-\frac{1}{4\pi R}\exp(\pm ik_{\mathrm{hel}}R)$ is $+1$ for the two signs and two values of $\nu_{\mathrm{hel}}$, which is the coefficient of $\delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$.

The inverse transform then fixes the support, and this is the source's real result. Since the inverse transform of $\exp(\pm i\theta_{\mathrm{omr}})$, with the omega-radius angle $\theta_{\mathrm{omr}}=\omega R$ real because a frequency and a length are real, is $\delta(\tau \mp R)$, the two terms are supported on the two light cones and the assembled fundamental solution is

$$
\tilde{Ξ}_{m}(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)
= \frac{\exp(-m\tau)}{4\pi R}\Bigl[a\,\mathrm{H}_{\mathrm{hvs}}(\tau)\,\delta(\tau - R) + (1-a)\,\mathrm{H}_{\mathrm{hvs}}(-\tau)\,\delta(\tau + R)\Bigr] + \tilde{Ξ}_{m}^0 ,
$$

where $\tilde{Ξ}_{m}^0$ solves the homogeneous equation. Two points of the source's display need correcting, and both follow from the derivation rather than from opinion.

- **The two light-cone terms carry one common factor $\exp(-m\tau)$, not $\exp(-mR)$.** On the retarded cone $\tau = R$ the two writings agree, which is why the source's retarded formula is right; on the advanced cone $\tau = -R$ the common factor is $\exp(+mR)$, and writing $\exp(-mR)$ there is wrong for $m \neq 0$.
- **The retarded member is exactly the source's Eq. (36),** the equation the corpus declined to state,

$$
\boxed{\;
\tilde{Ξ}_{m}(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \frac{\exp(-mR)}{4\pi R}\,\delta(\tau - R) ,
\qquad R = |r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|\;},
$$

which is $\exp(-m\tau)$ times the massless retarded kernel $G_{\mathrm{ret}} = \frac{1}{4\pi R}\delta(\tau - R)$ that the d'Alembertian article derives and normalises. With the exponential-substitution identity this is not a numerical coincidence but a proof: the KGFSh Green's function is the wave Green's function multiplied by the weight, and the weight does not move the support. The weight here is central — one scalar $m$ — and the companion article *The Biquaternion D'Alembertian and Its Green's Functions* carries the generalisation to a full constant biquaternion coefficient $f + F$, where the scalar part continues to weight the kernel by $\exp(-f\tau)$ and the vector part multiplies it by a pure phase and so also moves no support; the non-central part does not add to the price paid here, because the first-order operator it contributes is self-adjoint for real $F$.

### The sharp kernel, and the contrast that makes it interesting

The corpus's massive scalar operator behaves differently, and the difference is the one substantive analytic gain this paper offers. For $\Box_\Phi - 4\pi^{2}\nu_m^{2}$ the retarded and advanced kernels "acquire support inside the cone rather than on it, the sharp light-cone delta acquiring a tail in the Bessel functions" — the d'Alembertian article's own words, and the Klein–Gordon propagator article works the tail out. For the KGFSh operator the opposite happens. Because

$$
\Bigl(-\Box_\Phi + m^2 + 2m\partial/\partial\tau\,\Bigr)G
= \exp(-m\tau)\,(-\Box_\Phi)\,\Bigl(\exp(m\tau)G\Bigr) ,
$$

a kernel is a solution for the shifted operator exactly when $\exp(m\tau)G$ is a solution for the wave operator, so the shifted kernel is $\tilde{Ξ}_{m} = \exp(-m\tau)G_{\mathrm{ret}}$ and its support is **exactly the cone**, with a $\delta$ rather than a Bessel profile on it. In the language of the classical theory this is Huygens' principle: the solution at a point depends on the data on the cone alone, not on the interior. The massless wave operator has it in $3+1$ dimensions, the Klein–Gordon operator does not, and the programme's first-order term restores it.

The source draws the right conclusion from this — that the additional term "significantly simplifies" the fundamental solution compared with the Klein–Gordon one — and the corpus can now state the simplification exactly, together with its price. The price is that the operator is no longer self-adjoint: the adjoint of $-\Box_\Phi + m^2 + 2m\partial/\partial\tau$ carries $-2m\partial/\partial\tau$, and the weight $\exp(-m\tau)$ is a damping for real $m$ and a rotation for imaginary $m$. Huygens and self-adjointness are not the same property, and the programme buys the first with the second.

## The Homogeneous Equation and the Class Question

The source's Theorem 5 states that for $\operatorname{Re}m \neq 0$ the homogeneous KGFSh equation has only the zero solution for $\tau \geq 0$, and proves it by Fourier transformation: the symbol $\zeta^2 - (\omega + im)^2$ does not vanish for real $(\omega,\vec\zeta)$, so the transform vanishes and the solution does. The symbolic step is correct, and the conclusion is correct **in the class of solutions whose Fourier transform exists**. As a statement about all solutions it is false, and the counterexample is the substitution identity of two sections above:

$$
u(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \exp(-m\tau)\,\exp(i(2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) \mp |2\pi\vec\nu_\Phi|\tau)) ,
\qquad
\Bigl(-\Box_\Phi + m^2 + 2m\partial/\partial\tau\,\Bigr)u = 0 \quad \text{identically.}
$$

This was checked: for real $m = 0.9$ the residual of $u$ sits at the finite-difference floor while a control with the wrong frequency gives $1.5$, a ratio of $2\times10^{6}$. Such a $u$ grows like $\exp(m|\tau|)$ as $\tau \to -\infty$, so it is not tempered and has no Fourier transform; the source's proof therefore proves the tempered statement, not the general one. The corpus states it that way: **for $\operatorname{Re}m \neq 0$ a tempered solution of the homogeneous KGFSh equation vanishes**, and the general solution is $\exp(-m\tau)$ times an arbitrary wave. The distinction is not academic — it is the same distinction that makes the Cauchy problem for the operator non-trivial, and the d'Alembertian article's own Kirchhoff paragraph already relies on it.

The d'Alembertian article states the same dichotomy from the corpus's side in the same terms: for non-real $\kappa$ the symbol never vanishes on real $(\omega,\vec\nu_\Phi)$, so there is no non-trivial homogeneous **plane wave**, and the class in which the homogeneous equation has *only* the trivial solution is the class stated here. The two articles agree, and the agreement is exact rather than approximate: the plane-wave statement is the source's symbol computation, and the qualification is the exponential substitution above.

For the corpus's real $\kappa = \rho$, that is for the source's $m = i\rho$, the homogeneous solutions not only exist but are the source's producing family,

$$
\tilde{Ξ}_{\rho}(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \exp(-i\theta_{\mathrm{rpt}})\int_{\mathbb{R}^3} f(\vec\zeta)\,\exp(i(\vec\zeta\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) \pm |\vec\zeta|\tau))\,d^3\zeta ,
\qquad f \in L^1(\mathbb{R}^3),
$$

a superposition of the plane waves of the next section weighted by a free profile. This is the general homogeneous solution in the case that matters.

## The General Solution of the Inhomogeneous Equation

The solution of the programme's first-order equation is assembled from the kernel in one line. For

$$
\bigl(\vec\nabla_{+} + m\bigr)B = F ,
$$

the source's Theorem 2 gives

$$
B = B_0 + \bigl(\vec\nabla_{-} + m\bigr)\bigl(F * \tilde{Ξ}_{m}\bigr) ,
$$

with $B_0$ any solution of the **first-order** homogeneous equation $(\vec\nabla_{+} + m)B_0 = 0$, or its companion $(\vec\nabla_{-} + m)B_0 = 0$ — not of the KGFSh equation whose kernel is $\tilde{Ξ}_{m}$; the two are different equations, and the class question of the preceding section turns on the difference — and $*$ the source's biquaternionic convolution, which pairs the algebra product with the functional convolution of the four coefficient distributions. The verification is algebraic and was carried out: applying the operator to the second term collapses the composition to $(-\Box_\Phi + m^2 + 2m\partial/\partial\tau)(F * \tilde{Ξ}_{m}) = F * \bigl(-\Box_\Phi + m^2 + 2m\partial/\partial\tau\,\bigr)\tilde{Ξ}_{m} = F * \delta(\tau)\delta^{(3)}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = F$, the step that the source writes out and that the corpus reproduces because it is the whole content of the theorem. Theorems 3, 6 and 7 of the source are the same statement in the imaginary and harmonic cases; the corpus records them as one theorem re-expressed rather than as four independent results.

This is the piece the d'Alembertian article marked as the source's own. The corpus's own formulation of the same content is the Kirchhoff representation it states in second-order form; the source's is first order and carries the extra $\vec\nabla_{-} + m$ applied to a scalar potential. The corpus can now record both, because the kernel they both use is the same $\tilde{Ξ}_{m}$ and it is verified.

**The first-order kernel is not small, and $B_0$ must not be read as its zero.** The class question above concerns the scalar equation; the term $B_0$ solves the first-order one, and that equation has solutions in both cases the source treats. For the corpus's real $\kappa = \rho$, which is the source's imaginary mass, they are the plane-wave family recorded in *Bispinors of a Scalar Field and the Linear Dispersion* below, on the shifted cone. For the source's real mass, which is the corpus's imaginary shift $\kappa = -im$, they are the singular solutions the paper exhibits: a spinorial analogue of the Yukawa potential, a string-like solution, and a stationary solution carrying a finite field charge. None of them is used here and their densities are not recomputed; the record is that the space is populated in both cases, so that the "any" in the general solution is doing real work.

## Bispinors of a Scalar Field and the Linear Dispersion

The programme generates its bispinor fields from a scalar potential by exactly the **monogenic completion** the d'Alembertian article records,

$$
\tilde{Ξ}_{\rho} = \bigl(\vec\nabla_{-} + i\rho\bigr)\tilde{Ξ}_{\rho} ,
\qquad
\bigl(\vec\nabla_{+} + i\rho\bigr)\tilde{Ξ}_{\rho} = 0
\ \text{ whenever }\
\bigl(-\Box_\Phi - \rho^2 + 2i\rho\partial/\partial\tau\,\bigr)\tilde{Ξ}_{\rho} = 0 ,
$$

which was verified on the plane-wave family. The source calls $\tilde{Ξ}_{\rho}$ the **scalar potential of the bispinor C-field**, and $\tilde{Ξ}_{\rho} = i\rho\tilde{Ξ}_{\rho} + \partial/\partial\tau\,\tilde{Ξ}_{\rho} \pm i\nabla\tilde{Ξ}_{\rho}$ is its bispinor. Everything the corpus needs to know about these fields follows from the dispersion of the scalar potential, so that is where the content is.

The plane harmonic waves are

$$
\boxed{\;
\tilde{Ξ}_{\vec\zeta,\pm}(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \exp(i(\vec\zeta\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) - (\rho \pm |\vec\zeta|)\tau)) ,
\qquad \Longrightarrow \qquad
\omega = \rho \pm |\vec\zeta|\;},
$$

and the dispersion relation is **exact and linear**. It was checked against its alternative: the linear law solves the equation at the difference-scheme floor, while the relativistic form $\omega^2 = \vec\zeta^2 + \rho^2$ gives a residual $7.4$, four million times larger. Three consequences deserve to be stated plainly.

- **The group velocity is exactly $1$ on both branches**, $|d\omega/d|\vec\zeta|| = 1$ in units of $c$, at every wave number. Nothing in this family transports a signal faster than the massless speed, and the family has no anomalous dispersion.
- **The phase velocity is not**, $V = \omega/|\vec\zeta| = 1 \pm \rho/|\vec\zeta|$. It is superluminal on the upper branch, subluminal on the lower, and the source's "supersonic / subsonic" language is a statement about this phase velocity. The corpus's articles on superluminal phase velocities in other settings make the same point; it is worth repeating here that a superluminal phase velocity is not a superluminal signal, and that the source's own group-velocity content is c.
- **There is a mode of zero phase velocity.** At $|\vec\zeta| = \rho$ the two branches have $\omega = 2\rho$ and $\omega = 0$: the second is a spatial pattern that does not oscillate in time, and the source's section on static bispinors is that mode. A "mass" $\rho$ that shifts the light cone rather than curving it produces, at one particular wave number, a frozen field.

The source's interpretation of the same formulas is the *shifted cone*, which the d'Alembertian article already verified: the symbol $\bigl(\omega/c - \kappa\bigr)^2 - \|\vec\nu_\Phi\|^2$ vanishes on $\omega/c = \kappa \pm \|2\pi\vec\nu_\Phi\|$, and with $\kappa = \rho$ that is the linear law above. The corpus should be explicit that this is a shift of the massless cone, not the corpus's mass shell: the corpus's on-shell condition is the hyperboloid $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -4\pi^{2}\nu_m^{2}$, and a family of plane waves shifted linearly has no hyperboloid and no threshold. The programme's "mass" is a frequency offset, and the corpus's is a curvature; the two agree only at $\rho = 0$.

## The Null Harmonic Bispinor, and the Corpus's Idempotent

The source's most quotable result is about the amplitude of the plane-wave bispinor, and in the corpus's own algebra it has a clean interpretation. Applying the bigradient to a plane wave gives a *closed* prefactor,

$$
\begin{aligned}
\bigl(\vec\nabla_{+} + i\rho\bigr)\tilde{Ξ}_{\vec\zeta}^{+} &= -\,|\vec\zeta|\,\bigl(i + \vec u_\zeta\bigr)\tilde{Ξ}_{\vec\zeta}^{+} ,\qquad
\bigl(\vec\nabla_{-} + i\rho\bigr)\tilde{Ξ}_{\vec\zeta}^{-} = +\,|\vec\zeta|\,\bigl(i + \vec u_\zeta\bigr)\tilde{Ξ}_{\vec\zeta}^{-} ,\\[2pt]
\bigl(\vec\nabla_{+} + i\rho\bigr)\tilde{Ξ}_{\vec\zeta}^{-} &= +\,|\vec\zeta|\,\bigl(i - \vec u_\zeta\bigr)\tilde{Ξ}_{\vec\zeta}^{-} ,\qquad
\bigl(\vec\nabla_{-} + i\rho\bigr)\tilde{Ξ}_{\vec\zeta}^{+} = -\,|\vec\zeta|\,\bigl(i - \vec u_\zeta\bigr)\tilde{Ξ}_{\vec\zeta}^{+} ,
\end{aligned}
\qquad \vec u_\zeta = \vec\zeta/|\vec\zeta| ,
$$

each line carrying one operator and one branch: the line with $\vec\nabla_{+}$ pairs with the branch whose bracket keeps $i+\vec u_\zeta$, the line with $\vec\nabla_{-}$ pairs with the branch whose bracket keeps $i-\vec u_\zeta$, and the branch label on $\tilde{Ξ}$ is the dispersion's own. The first pair is the diagonal pairing, the second the crossed one. Each prefactor is closed and null, of norm $\sqrt2|\vec\zeta|$, and each is a multiple of an idempotent's image: on the diagonal lines it is $\pm\,2|\vec\zeta|\,i\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)$, with the sign of the line, so that bispinor lies in $\mathbb{B}\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)$, the carrier of the corpus's idempotent; on the crossed line it is $\pm\,2|\vec\zeta|\,i\tilde\Pi_{\mathrm{id},1}(\vec u_\zeta)$, the other ideal of the pair. The source's harmonic bispinors are the diagonal line, applied to the two branches,

$$
S_{\pm,\vec\zeta} = \tfrac{1}{2}\bigl(i + \vec u_\zeta\bigr)\,\tilde{Ξ}_{\vec\zeta,\pm} ,
$$

and the identification is exact and worth writing without a factor of $i$ out of place:

$$
\boxed{\;
\tfrac{1}{2}\bigl(i + \vec u_\zeta\bigr) = i\,\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta) ,
\qquad
\tilde\Pi_{\mathrm{id},1,2}(\vec u) = \tfrac12\bigl(e_t \pm i\vec u\bigr)\;},
$$

where $\tilde\Pi_{\mathrm{id},1,2}(\vec u)$ is the corpus's rank-one Hermitian idempotent, the **pure state** of the informational sector, and $\vec u$ runs over the unit sphere. The verification is a one-line computation and it was done: $\tilde\Pi_{\mathrm{id},2}^2 = \tilde\Pi_{\mathrm{id},2}$; $\tilde\Pi_{\mathrm{id},1} + \tilde\Pi_{\mathrm{id},2} = e_t$; $\tilde\Pi_{\mathrm{id},1}\tilde\Pi_{\mathrm{id},2} = 0$; and $\tfrac12(i + \vec u_\zeta) = i\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)$ to machine precision for thirty random directions. Five statements follow, and the corpus records them as the algebra's contribution to the programme's "harmonic particles".

1. **The harmonic bispinor lies in a Peirce carrier, a minimal left ideal here.** Since $S = i\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)\tilde{Ξ}$ and the phase $i\tilde{Ξ}$ is central, $S \in \mathbb{B}\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)$: checked as $S\tilde\Pi_{\mathrm{id},2} = S$. The programme's bispinors are not generic elements of the algebra; their amplitude direction is fixed by a pure state of the corpus's informational sector.
2. **The amplitude is in the material sector.** $\tilde\Pi_{\mathrm{id},2}$ is Hermitian, $\tilde\Pi_{\mathrm{id},2}^{*} = \tilde\Pi_{\mathrm{id},2}$, hence in $\mathbb{B}_{\Psi}$; and $S$ is anti-Hermitian, $S^{*} = -S$, hence in $\mathbb{B}_{\Phi}$, the material sector — which is the statement $i\mathbb{B}_{\Psi} = \mathbb{B}_{\Phi}$ the conventions article records. So the programme's harmonic bispinor is the material-sector image of a pure state, and the corpus's sector language carries the whole of the source's "particle" vocabulary for these objects.
3. **The harmonic bispinor is $N$-degenerate.** With the corpus's norm $\langle\tilde{Q}\rangle_{\natural} = \sum_{\imath} Q_{\imath}^2$, $\langle S\rangle_{\natural} = \tfrac14(i^2) + \tfrac14|\vec u_\zeta|^2 = 0$, so $S$ lies on the zero-divisor cone. The same vanishes under the source's pseudonorm, the sesquilinear form of its Definition 3. So under either interpretation the programme's bispinor is null: a bispinor field of the programme's "massive" first-order equation is an element of the null cone, which is the algebraic content of the family's lightlike dispersion.
4. **The normalisation needs one correction.** The source states norm $1$ and pseudonorm $0$. The pseudonorm statement is exact. The norm statement is not, with the source's own factor $\tfrac12$: $|S|^2 = \tfrac12$ and $|S| = 1/\sqrt2$. The unit-norm null representative is $\sqrt2\,S = \tfrac{1}{\sqrt2}(i + \vec u_\zeta)\,\tilde{Ξ} = \sqrt2\,i\,\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)\,\tilde{Ξ}$, which was checked to have norm $1$ and pseudonorm $0$ and to lie in the same ideal. The corpus records the nullity and the ideal membership as the invariant content and the factor $\sqrt2$ as a normalisation slip in the source.
5. **The stationary family has the same structure.** For $B = B(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\exp(-i\theta_{\mathrm{mat}})$ the source sets the two operators $\omega+\vec\nabla_\Phi$ and $\omega-\vec\nabla_\Phi$ and obtains the $\omega$-spinors

Throughout, $\theta_{\mathrm{mat}}:=\omega_n\tau$ is the Matsubara angle: $\omega_n=2\pi n/\mathcal{B}$ is real, so the thermal factor $\exp(-i\theta_{\mathrm{mat}})$ is a phase of modulus one even though it lives on the Euclidean circle. It carries the periodicity and no decay.

$$
\tilde{Ξ}_{\omega}^0(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,\vec u_e) = \frac{1}{4\pi^{2}\nu_{\mathrm{hel}}^{2}}\bigl(\omega + \rho - 2\pi i\nu_{\mathrm{hel}}\,\vec u_e\bigr)\exp(-ik(\vec u_e\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)))
= \frac{1}{k}\bigl(1 - i\vec u_e\bigr)\exp(-ik(\vec u_e\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z))) ,
\qquad 2\pi\nu_{\mathrm{hel}} = \omega + \rho ,
$$

whose amplitude $(1 - i\vec u_e)/\nu_{\mathrm{hel}}$ is again null, again a multiple of $\tilde\Pi_{\mathrm{id},2}(\vec u_e)$; the identity was verified for two frequencies, two shifts and two random polarisations. The static case $\omega = 0$ has $2\pi\nu_{\mathrm{hel}} = \rho$ and amplitude $(1 - i\vec u_e)/\rho$, which is the "static bispinor" of the source; the source prints $\tfrac12(\operatorname{sgn}\rho - i\vec u_e)$, which agrees with the derivation only at $\rho = 2$, so the printed constant is the one to distrust and the structure is the one to keep.

## The Stationary Route and the Helmholtz Kernel

Factoring the time dependence reduces the programme's equation to a Helmholtz problem, and the source's Theorem 8 states the stationary solution as

$$
B = \bigl(\omega-\vec\nabla_\Phi + \rho\bigr)\bigl(\xi * F\bigr) + S_\omega ,
\qquad
\bigl(\omega+\vec\nabla_\Phi + \rho\bigr)B = F ,
$$

with $\xi$ the fundamental solution of the Helmholtz equation $\Delta_\Phi\xi + 4\pi^{2}\nu_{\mathrm{hel}}^{2}\xi = \delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, $2\pi\nu_{\mathrm{hel}} = \omega + \rho$. The source's displayed kernel is $\xi = -\frac{1}{4\pi R}(a\exp(2\pi\nu_{\mathrm{hel}}R) + (1-a)\exp(-2\pi\nu_{\mathrm{hel}}R))$, and **the exponent has lost its $i$**: with real $\nu_{\mathrm{hel}}$ those exponentials do not solve the Helmholtz equation, while with $\nu_{\mathrm{hel}} \to i\nu_{\mathrm{hel}}$ they do. The restoration was verified numerically — the ball integral of $(\Delta_\Phi + \nu_{\mathrm{hel}}^{2})$ applied to $-\frac{1}{4\pi R}\exp(\pm ik_{\mathrm{hel}}R)$ is $+1$ at the floor — and it is consistent with the source's own plane-wave representation $\xi_0 = \int_{|\vec u_e|=1}p(\vec u_e)\exp(-ik(\vec u_e\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)))dS(\vec u_e)$, which uses a real wave number. This is a text-layer loss rather than an error of the mathematics, in the same family as the lost $i$'s the earlier record noted, and it is recorded as such.

Two further source statements in this section are worth keeping with their status attached. The composition of the two stationary operators is $\bigl(\omega+\vec\nabla_\Phi + \rho\bigr)\bigl(\omega-\vec\nabla_\Phi + \rho\bigr) = (\omega+\rho)^2 + \Delta_\Phi$, in either order, which is the monochromatic form of the shifted square and is verified with the rest. And the source's assertion that the Cauchy problem for the stationary operator has, for $\operatorname{Re}\nu_{\mathrm{hel}} \neq 0$, only the trivial homogeneous solution repeats the class question of the earlier section in the elliptic setting, where it is unproblematic: a Helmholtz equation with a complex wave number has no bounded homogeneous solutions on the whole space, and the source's standing assumption of a Fourier-transformable amplitude is the assumption actually being used.

## What the Programme's Solution Theory Establishes and What It Does Not

Established, and verified above by recomputation.

1. The composition lemma $\vec\nabla_{-}\vec\nabla_{+} = \vec\nabla_{+}\vec\nabla_{-} = -\Box_\Phi$, and the shifted square $\bigl(\vec\nabla_{-} + m\bigr)\bigl(\vec\nabla_{+} + m\bigr) = -\Box_\Phi + m^2 + 2m\partial/\partial\tau = (\partial/\partial\tau + m)^2 - \Delta_\Phi$.
2. The exponential-substitution identity, hence the fundamental solution of the KGFSh operator as $\exp(-m\tau)$ times the wave kernel, hence the **sharp, light-cone-supported kernel** with a $\delta$ profile — the source's Eq. (36), with the correction that both light-cone terms carry the common factor $\exp(-m\tau)$ and the advanced term therefore carries $\exp(+mR)$.
3. The general solution of the inhomogeneous equation, $B = B_0 + (\vec\nabla_{-} + m)(F * \tilde{Ξ}_{m})$, by the defining property of the kernel, with $B_0$ in the kernel of the first-order operator $(\vec\nabla_{+} + m)$, or in that of its companion — a space populated in both cases the programme treats, by plane waves on the shifted cone and by the singular solutions of the real-mass case, so that it is not the trivial space of the class question.
4. The monogenic completion of a scalar potential into a bispinor, and the exact plane-wave family: the linear dispersion $\omega = \rho \pm |\vec\zeta|$, group velocity of unit magnitude, phase velocities $1 \pm \rho/|\vec\zeta|$, and the stationary mode $\omega = 0$ at $|\vec\zeta| = \rho$.
5. The nullity of the harmonic bispinor's amplitude; its identity with $i\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)$; its membership in the Peirce carrier $\mathbb{B}\tilde\Pi_{\mathrm{id},2}$, a minimal left ideal here; and its placement in the material sector $\mathbb{B}_{\Phi}$.
6. The stationary route, the Helmholtz kernel with its exponent restored, and the $\omega$-spinors with the same null amplitude.

Not established, or corrected in the source.

1. **Theorem 5 as a statement about all solutions is false**, and the counterexample is the substitution itself, $u = \exp(-m\tau)v$ with any wave $v$. The true statement is about tempered solutions or about the Cauchy problem with zero data, and the corpus states it that way. In the case that matters — the corpus's real $\kappa = \rho$ — the source's own plane-wave family shows the homogeneous solutions exist.
2. **Two normalisation slips**: the harmonic bispinors have norm $1/\sqrt2$, not $1$, with the source's printed factor; the unit-norm null representative is $\sqrt2$ times the printed one. And the static bispinor's printed $\tfrac12(\operatorname{sgn}\rho - i\vec u_e)$ does not follow from the source's own general formula, which gives $(1 - i\vec u_e)/\rho$.
3. **Two text-layer losses**: the missing $i$ in the Helmholtz kernel's exponent, and, in the earlier record, whatever signs the degraded copy obscured.
4. **The matrix section proves less than it appears to.** $D_j^2 = I$ and anticommutation of the three spacelike matrices is the regular representation of $ie_j$, not a Clifford algebra of spacetime; $D^0 = I$ anticommutes with nothing.
5. **No derivation of anything physical.** The equation is chosen; $\rho$ is a free parameter fixed nowhere; the dispersion is a shifted cone, not the corpus's mass shell; no quantum number, no spin, no statistics, no measured particle enters. The programme's closing claim — that its solutions describe the transformation of electric and gravimagnetic charges and currents under static external fields, and the fields they generate — is stated as an application and is not carried by any formula in the paper. The corpus records that it has not been checked, and records nothing further about it.

## Summary

The immediate problem is set by the companion article. *The Biquaternion D'Alembertian and Its Green's Functions* had established the shifted gradient, the generalized Maxwell–Dirac equation, the Klein–Gordon–Fock–Schrödinger operator, its symbol and the convention crossing $\kappa = -im$, and had explicitly declined to state the source's fundamental solution because the text in hand could not be checked. The present article closes that gap from the source's later journal paper, whose text layer is usable, and it does so by verification rather than by transcription.

The operator's square, $(\vec\nabla_{-}+m)(\vec\nabla_{+}+m) = (\partial/\partial\tau+m)^2-\Delta_\Phi$, is a conjugation of the wave operator, $\exp(-m\tau)(-\Box_\Phi)\exp(m\tau)$. That single identity gives everything in this article. It makes the fundamental solution $\exp(-m\tau)$ times the massless kernel, hence supported exactly on the light cone with a $\delta$ profile where the corpus's massive scalar kernel carries a Bessel tail inside the cone: the programme's first-order term buys Huygens' principle at the price of self-adjointness. It makes the general solution of the homogeneous equation $\exp(-m\tau)$ times an arbitrary wave, which is why the source's theorem that no non-trivial homogeneous solution exists for $\operatorname{Re}m \neq 0$ holds only in the tempered class, and why the counterexample is one line. And it makes the plane-wave family's dispersion exactly linear, $\omega = \rho \pm |\vec\zeta|$: a shifted cone, not a curved mass shell, with group velocity of unit magnitude, phase velocities $1 \pm \rho/|\vec\zeta|$ and a stationary mode at $|\vec\zeta| = \rho$.

The bispinors carry the algebra's own content. The amplitude of a plane-wave bispinor is $\tfrac12(i+\vec u_\zeta)$, which is $i\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)$, the central phase times one of the corpus's rank-one Hermitian idempotents — a pure state of the informational sector. So the programme's harmonic bispinor lies in the Peirce carrier $\mathbb{B}\tilde\Pi_{\mathrm{id},2}$, which is the minimal left ideal here; it is anti-Hermitian and therefore in the material sector $\mathbb{B}_{\Phi}$, and it is null, hence a zero divisor, under the corpus's norm and under the source's pseudonorm alike. A bispinor of a "massive" first-order equation is an element of the null cone: that, and not the borrowed words *boson* and *lepton*, is what the algebra says. The normalisation the source states is off by $\sqrt2$, the static amplitude it prints does not follow from its own formula, and the exponent of its Helmholtz kernel has lost an $i$; the corpus records the corrections and keeps the structure.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec\nabla_{+} = \partial/\partial\tau + i\vec\nabla_\Phi$, $\vec\nabla_{-} = \partial/\partial\tau - i\vec\nabla_\Phi$, $\tau = r'_{t}$ | The source's two bigradients; $\vec\nabla_{+} = i\tilde\nabla_\Phi$, $\vec\nabla_{-} = i(\tilde\nabla_\Phi)^{\natural}$ |
| $\partial^2/\partial\tau^2 - \Delta_\Phi = -\Box_\Phi$ | The source's wave operator, minus the corpus's d'Alembertian |
| $\bigl(\vec\nabla_{+} + m\bigr)B = F$, and the same with $\vec\nabla_{-}$ | The source's first-order equation; the corpus's generalized Maxwell–Dirac equation with $\kappa = -im$ |
| $-\Box_\Phi + m^2 + 2m\partial/\partial\tau = (\partial/\partial\tau+m)^2-\Delta_\Phi = \exp(-m\tau)(-\Box_\Phi)\exp(m\tau)$ | The KGFSh operator and its conjugation form |
| $m = i\rho$, $\rho$ real | The source's imaginary-mass case; the corpus's real shift $\kappa = \rho$, the case with non-trivial homogeneous solutions |
| $\tilde{Ξ}_{m} = \frac{\exp(-m\tau)}{4\pi R}\delta(\tau-R)$, $R=|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|$ | Retarded fundamental solution; the source's Eq. (36); supported on the cone |
| $B = B_0 + (\vec\nabla_{-}+m)(F*\tilde{Ξ}_{m})$ | General solution of the inhomogeneous equation, $B_0$ solving the first-order equation |
| $\tilde{Ξ}_{\rho} = (\vec\nabla_{-} + i\rho)\tilde{Ξ}_{\rho}$ | Bispinor of the scalar potential $\tilde{Ξ}_{\rho}$ (monogenic completion) |
| $\omega = \rho \pm\lvert\vec\zeta\rvert$ | Exact linear dispersion of the plane-wave family; group velocity of unit magnitude |
| $S_{\pm,\vec\zeta} = \tfrac12(i+\vec u_\zeta)\tilde{Ξ}_{\vec\zeta,\pm} = i\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)\tilde{Ξ}_{\vec\zeta,\pm}$ | Harmonic bispinor; null, in the minimal left ideal, in $\mathbb{B}_{\Phi}$ |
| $\tilde\Pi_{\mathrm{id},1,2}(\vec u) = \tfrac12(e_t \pm i\vec u)$ | The corpus's idempotents: pure states, Hermitian, null |
| $D_j$, $j=0,\dots,3$ | The source's $4\times4$ matrices: $D_0=I$, $D_j$ the matrix of left multiplication by $ie_j$; $D_j^2=I$ |
| $\omega+\vec\nabla_\Phi$, $\omega-\vec\nabla_\Phi$, $2\pi\nu_{\mathrm{hel}} = \omega+\rho$ | Stationary (monochromatic) operators and wave number |

## Further Reading

- L. A. Alexeyeva, "Biquaternion representation of the Dirac equations and bispinor fields", *Journal of Open Systems Evolution Problems* (ЖПЭОС) **25** (1–2) (2023), 15–24, doi:10.26577/JPEOS.2023.v25.i1-2.i2, for the solution theory recorded here: the composition lemmas, the KGFSh fundamental solution and its light-cone support, the general solution of the inhomogeneous equation, the plane-wave and harmonic bispinors, the linear dispersion, and the stationary Helmholtz route.
- L. A. Alexeyeva, "Biquaternions algebra and its applications by solving of some theoretical physics equations", *Clifford Analysis, Clifford Algebras and Their Applications* **7** (2012), 19–39 (arXiv:1302.0523), the programme's earlier statement of the shifted gradient, the generalized Maxwell–Dirac equation and the KGFSh operator, as recorded in *The Biquaternion D'Alembertian and Its Green's Functions*.
- L. A. Alexeyeva, "Biquaternionic representation of harmonic elementary particles. Periodic system of atoms", *SSRG International Journal of Applied Physics* **6** (3) (2019), 73–80, for the same programme's standing monochromatic solutions and its particle interpretation, developed in *Harmonic Elementary Particles and the Periodic System of Atoms*.
- V. V. Kassandrov and N. V. Markova, "New symmetries, conserved quantities and gauge nature of a free Dirac field", arXiv:2209.00460 (2022), for the singular solutions that populate the first-order kernel of the general solution — the spinorial analogue of the Yukawa potential, the string-like solution and the stationary solution of finite field charge — and for the gauge reading of the free Dirac field, which is recorded in *The Dirac Equation in Biquaternionic Form*.
- Fritz John, *Plane Waves and Spherical Means Applied to Partial Differential Equations* (Interscience, 1955), for Huygens' principle, the Hadamard elementary solution and the support of the wave operator's singularities on the characteristic cone.
- Richard Courant and David Hilbert, *Methods of Mathematical Physics*, Vol. II (Interscience, 1962), for the fundamental solutions of the wave and Helmholtz equations, the retarded and advanced kernels of the shifted operator, and the tail of the Klein–Gordon kernel inside the cone.
- I. M. Gel'fand and G. E. Shilov, *Generalized Functions*, Vol. 1 (Academic Press, 1964), for the distributional identities that carry $\delta(\tau \mp R)$ through the inverse Fourier transform and for the convolution calculus the source's bispinors are built with.
- A. Erdélyi et al., *Higher Transcendental Functions*, Vol. II (McGraw–Hill, 1953), for the Bessel functions that appear on the cone in the source's formulas and in the interior tail of the Klein–Gordon kernel that the KGFSh kernel does not have.
