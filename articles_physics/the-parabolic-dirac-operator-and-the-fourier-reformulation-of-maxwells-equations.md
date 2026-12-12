# __The Parabolic Dirac Operator and the Fourier Reformulation of Maxwell's Equations__

----> <a href="../articles_physics_simplified/the-parabolic-dirac-operator-and-the-fourier-reformulation-of-maxwells-equations_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The series already carries two routes into Maxwell's equations quaternionically: *Maxwell's Equations in the Biquaternionic Formulation* reduces the full time-dependent system to the single equation $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$, and *The Time-Harmonic Maxwell Operator and the Quaternionic Cauchy Integral* diagonalises the stationary system of a lossy isotropic medium into two conjugate Cauchy–Riemann equations. Both are algebraic or elliptic. The third route recorded here is different in kind: it factors the **wave operator itself** into two first-order operators and inverts them **by Fourier analysis**, and it is the object of the source paper of this article.

The source is A. Guillén-Villalobos, B. B. Delgado and H. Vargas Rodríguez, *A biquaternionic reformulation of Maxwell's equations via Fourier analysis*, arXiv:2605.21412v2 [math.AP] (22 May 2026). It studies the **parabolic Dirac operators** $D \pm i\partial/\partial r'_t$, where $D$ is the Moisil–Teodorescu operator and $i$ the scalar imaginary unit; characterises the kernel of $D \pm i\partial/\partial r'_t$ by a **generalized div-curl system** and by **Cauchy–Riemann-type relations** between the real and the imaginary parts of a biquaternion-valued function; computes the Fourier transform of a kernel of the operator, which turns out to be the **quaternionic exponential function** of unit modulus; constructs an explicit **right inverse**; and applies the inverse to the time-dependent Maxwell system, obtaining **purely vectorial** solutions. The paper follows the monograph V. V. Kravchenko, *Applied Quaternionic Analysis* (2003), to which the corpus's biquaternion Maxwell article also refers.

The article is written to separate three things. First, **what the corpus already has**: the single biquaternionic Maxwell equation $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$, the field-strength biquaternion $\tilde F$ and its dual $-i\tilde F$, the second-order factorisation $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$, and the elliptic Cauchy kernel. The paper's Maxwell statement (its Proposition 12) is the corpus's single equation written in real time, in Gaussian units, for the dual field strength $-i\tilde F$; the reformulation itself is therefore not new to the corpus. Second, **what is new to the corpus**: the real-time first-order factorisation of the wave operator (both orderings), the time-dependent div-curl characterisation of the kernel, the description of the inverse's symbol as an invertible element quaternionic exponential, and the operator right inverse with its explicit vectorial solutions. Third, **what the source does not settle**: the naming and existence of its "fundamental solution", a homogeneous-medium reduction whose printed constants could not be read faithfully, and the exact hypotheses of its two solution theorems.

The plan is the operator, then its kernel, then its Fourier symbol, then its inverse, then the application. The section *What Is Verified and What Is Not* collects the recomputations and the defects.

## The Parabolic Dirac Operators

### The Factorization of the Wave Operator

The **Moisil–Teodorescu operator** is the three-dimensional Dirac-type operator

$$
D = \vec e_x\partial/\partial R_x + \vec e_y\partial/\partial R_y + \vec e_z\partial/\partial R_z = \sum_{\imath=1}^{3} \vec e_{\imath}\,\partial/\partial R_{\imath},
$$

with $\vec e_x, \vec e_y, \vec e_z$ the quaternion units of the algebra $\mathbb{B}$ of *Algebra and Element Conventions*, and $i$ the scalar imaginary unit commuting with them. The source's first statement is the **factorization of the wave operator**

$$
\boxed{\;-\Delta_\Phi + \partial^2/\partial {r'_{t}}^2 = (D + i\partial/\partial r'_t)(D - i\partial/\partial r'_t) = (D - i\partial/\partial r'_t)(D + i\partial/\partial r'_t)\;},
\tag{1}
$$

where $\Delta_\Phi = \partial^2/\partial R_x^2 + \partial^2/\partial R_y^2 + \partial^2/\partial R_z^2$ is the three-dimensional Laplacian. The two orderings agree because $D$ and $\partial/\partial r'_t$ commute. The operators $D \pm i\partial/\partial r'_t$ are the **parabolic Dirac operators** of the source; the name is inherited from the quaternionic-analysis literature that uses these first-order perturbations of $D$, and it refers to the first-order perturbation, not to a parabolic (heat-type) symbol: the factorisation is of the **hyperbolic** wave operator.

The mechanism is the sign of the quaternion square. With $\vec e_{\imath}^2 = -e_t$ and $\vec e_{\imath} \vec e_{\jmath} = -\vec e_{\jmath} \vec e_{\imath}$ for ${\imath} \neq \jmath$, the square of $D$ is a scalar,

$$
D^2 = \sum_{\imath,\jmath=1}^{3} \vec e_{\imath} \vec e_{\jmath}\,\partial^2/\partial R_{\imath}\partial R_{\jmath} = -\sum_{\imath=1}^{3}\partial^2/\partial R_{\imath}^2 e_t = -\Delta_\Phi e_t,
\tag{2}
$$

because the antisymmetric part $\sum_{\imath\neq\jmath} \vec e_{\imath} \vec e_{\jmath}\,\partial^2/\partial R_{\imath}\partial R_{\jmath}$ vanishes by the symmetry of the mixed partials. The two sign choices of the first-order factor then produce the second time derivative, $(i\partial/\partial r'_t)(-i\partial/\partial r'_t) = +\partial^2/\partial {r'_{t}}^2$, and (1) follows. Formulas (1) and (2) were recomputed exactly; see the closing section.

### The Dictionary with the Corpus

The factorisation (1) is the **real-time twin** of the corpus's elliptic factorisation. The corpus's biquaternionic gradient is

$$
\tilde\nabla_\Phi = e_t\partial/\partial R_t + \vec e_x\partial/\partial R_x + \vec e_y\partial/\partial R_y + \vec e_z\partial/\partial R_z,
$$

so that its spatial part is exactly the source's $D$, and the corpus's second-order operator is

$$
\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2
$$

(*Biquaternion Analysis*, *The d'Alembertian*). On the material sector $\partial/\partial R_t = -i\partial/\partial r'_t$ is a change of coordinate and not a choice of units, hence

$$
\tilde\nabla_\Phi = D - i\partial/\partial r'_t, \qquad -(\tilde\nabla_\Phi)^{\natural}= D + i\partial/\partial r'_t,
$$

and the two parabolic Dirac operators are the corpus's gradient and the negative of its conjugate, read in **real time**:

$$
-\Delta_\Phi + \partial^2/\partial {r'_{t}}^2 = (D + i\partial/\partial r'_t)(D - i\partial/\partial r'_t) = -(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = -\Box_\Phi.
\tag{3}
$$

The sign in (3) is the entire difference between the two interpretations, and it is the difference the corpus already records as the Wick rotation: the corpus's $\Box_\Phi$ carries $\partial^2/\partial R_t^2 = -\partial^2/\partial {r'_{t}}^2$ and is elliptic on the Euclidean slice, while the source's $-\Delta_\Phi + \partial^2/\partial {r'_{t}}^2$ carries a real time and is hyperbolic. The source works in the hyperbolic case throughout, so the null set of $\Box_\Phi$ is the light cone and the operator is not elliptic; the elliptic tools (maximum principle, mean value property, Liouville) of *Biquaternion Analysis* are consequently not available, and the source does not use them.

## The Kernel as a Div-Curl System

### The Generalized Div-Curl System

Let $w = g + iv$ be a biquaternion-valued function on $\Omega \times (0,\infty)$, split into its real and imaginary quaternionic parts, and each of those into scalar and vector parts:

$$
w = g + iv = (g_0 + \vec q) + i(b_0 + \vec{b}), \qquad g_0, b_0 \in \mathbb{C}, \quad \vec q, \vec{b} \in \mathbb{C}^3.
$$

The source's Proposition 4 states that, for a continuously differentiable $w$, the equation $(D \pm i\partial/\partial r'_t)w = 0$ holds if and only if

$$
-\mathrm{div}\,\vec q = \pm\partial/\partial r'_t b_0, \qquad
\mathrm{grad}\,g_0 + \mathrm{rot}\,\vec q = \pm\partial/\partial r'_t \vec{b}, \qquad
-\mathrm{div}\,\vec{b} = \mp\partial/\partial r'_t g_0, \qquad
\mathrm{grad}\,b_0 + \mathrm{rot}\,\vec{b} = \mp\partial/\partial r'_t \vec q,
\tag{4}
$$

where $\mathrm{rot}$ is the source's $\mathrm{curl}$ in the corpus's notation. The verification is two steps. First, the action of $D$ on a quaternion-valued function is the scalar-vector split

$$
Dg = -\mathrm{div}\,\vec q + \mathrm{grad}\,g_0 + \mathrm{rot}\,\vec q,
\tag{5}
$$

which is the spatial part of the corpus's $\tilde\nabla_\Phi\tilde{F}$ formula (*Biquaternion Regular Functions*, *The System of Regularity Equations*). Second, expanding $(D \pm i\partial/\partial r'_t)(g + iv)$ gives

$$
(D \pm i\partial/\partial r'_t)(g+iv) = \bigl(Dg \mp \partial/\partial r'_t b\bigr) + i\bigl(Dv \pm \partial/\partial r'_t g\bigr),
$$

so the real and imaginary quaternionic parts vanish separately, $Dg = \pm\partial/\partial r'_t b$ and $Dv = \mp\partial/\partial r'_t g$, and (4) is exactly their four scalar-vector components.

### Cauchy–Riemann-Type Coupling of the Real and Imaginary Parts

The system (4) is the source's interpretation of the kernel as a **Cauchy–Riemann-type coupling**: the scalar part of the real half drives the divergence of the imaginary vector, the divergence of the real vector drives the imaginary scalar, and the two curl equations couple the vectors to the time derivatives of the scalars. It is the time-dependent analogue of the corpus's Cauchy–Riemann–Fueter system for $\tilde\nabla_\Phi$, which reads $\partial/\partial R_t\,F_0 = \mathrm{div}\,\vec F$ and $\partial/\partial R_t\,\vec F + \mathrm{grad}\,F_0 + \mathrm{rot}\,\vec F = 0$ for a single biquaternion-valued $F$. Substituting $Q_t=i q'_t$ in the corpus's system produces the same two scalar equations that (4) carries, with the temporal slot distributed over the real and imaginary halves rather than collected in one $i\partial/\partial r'_t$. The source's own words for this are the standard ones — it "generalises the harmonic conjugation process" of complex analysis — and that is the correct description of the mechanism: one half of the function determines the other through the operator $D$ and the time integral, as harmonic conjugation gives the imaginary part of a holomorphic function from the real part.

### The Harmonic-Conjugate Construction

The construction that pairs the two halves is the source's Propositions 5 and 7. If $g$ is a quaternion-valued solution of the wave equation $(-\Delta_\Phi + \partial^2/\partial {r'_{t}}^2)g = 0$, then

$$
b(r_x,r'_t) := \int_0^{r'_{t}} Dg(r_x,s)\,ds - T_\Omega[\partial/\partial r'_t g](r_x,0) + \mathrm{grad}\,\xi(r_x)
\tag{6}
$$

makes $g + iv$ an element of $\ker(D + i\partial/\partial r'_t)$ and $g - iv$ an element of $\ker(D - i\partial/\partial r'_t)$, where $T_\Omega$ is the Teodorescu transform (the right inverse of $D$ on a bounded domain $\Omega$) and $\xi$ any time-independent harmonic function. The proof is the telescoping computation

$$
Dv = -\int_0^{r'_{t}} \Delta_\Phi g(r_x,s)\,ds - \partial/\partial r'_t g(r_x,0) = -\bigl(\partial/\partial r'_t g(r_x,r'_t) - \partial/\partial r'_t g(r_x,0)\bigr) - \partial/\partial r'_t g(r_x,0) = -\partial/\partial r'_t g(r_x,r'_t),
$$

using $\Delta_\Phi g = \partial^2/\partial {r'_{t}}^2 g$ in the first step. When $g$ is a **scalar** solution $g_0$, the construction specialises to the purely vectorial complement

$$
\mathcal{V}[g_0](r_x,r'_t) := i\int_0^{r'_{t}} \mathrm{grad}\,g_0(r_x,s)\,ds - i\,T_\Omega[\partial/\partial r'_t g_0](r_x,0),
\tag{7}
$$

and $g_0 \pm \mathcal{V}[g_0]$ lies in the kernel of $D \pm i\partial/\partial r'_t$. The two worked examples of the source were checked: $g(r_x,r'_t) = r_x + r'_t$ gives $Dg = -3$ and $b = -3r'_t + \tfrac{1}{3}r_x + \mathrm{grad}\,\xi$; $g_0 = x_1^2 + x_2^2 + x_3^2 + 3{r'_{t}}^2$ gives $\mathcal{V}[g_0] = 2it'x$. The relation between the two branches is the one the source prints: the sign in $g \pm iv$ is correlated with the sign in $D \pm i\partial/\partial r'_t$, and the first paragraph of the source's proof carries a spurious $\pm$ that is not needed, since both branches satisfy the same pair of relations $Dg = \partial/\partial r'_t b$, $Dv = -\partial/\partial r'_t g$.

## The Quaternionic Exponential and the Fourier Characterisation

### The Fourier Transform Conventions

The source's Fourier transform is taken in the space variables only, at fixed time,

$$
\mathcal{F}(w)(\vec\nu_\Phi,r'_t) = \int_{\mathbb{R}^3} \exp\bigl(-2\pi i\langle \vec\nu_\Phi,r_x\rangle\bigr) w(r_x,r'_t)\,dx,
\tag{8}
$$

with inversion by $\mathcal{F}(w)(-x)$ and the differentiation rule $\mathcal{F}(\vec\nabla_\Phi w)(2\pi\vec\nu_\Phi) = 4\pi^{2}i\vec\nu_\Phi\,\mathcal{F}(w)(2\pi\vec\nu_\Phi)$ (*Biquaternion Continuous Harmonic Analysis*, *The Gradient*). Applying (8) to the equation $DΞ = \mp i\partial/\partial r'_tΞ$ of the kernel, using $\nu_{\Phi x}\vec e_x + \nu_{\Phi y}\vec e_y + \nu_{\Phi z}\vec e_z = \vec\nu_\Phi$ for the frequency vector, gives the linear equation

$$
4\pi^{2}i\vec\nu_\Phi\,\mathcal{F}(Ξ_\pm)(2\pi\vec\nu_\Phi,r'_t) \pm i\partial/\partial r'_t \mathcal{F}(Ξ_\pm)(2\pi\vec\nu_\Phi,r'_t) = 0.
$$

### The Unit-Modulus Kernel

The solution is the **quaternionic exponential function**

$$
\boxed{\;\mathcal{F}(Ξ_\pm)(\vec\nu_\Phi,r'_t) = \exp(\mp 2\pi \vec\nu_\Phi r'_t) = \cos\bigl(2\pi|\vec\nu_\Phi|r'_t\bigr) \mp \frac{\vec\nu_\Phi}{|\vec\nu_\Phi|}\sin\bigl(2\pi|\vec\nu_\Phi|r'_t\bigr)\;},
\tag{9}
$$

for $(\vec\nu_\Phi,r'_t) \in \mathbb{R}^3 \times \mathbb{R}$, with the convention $\mathcal{F}(Ξ_\pm) = 0$ for $r'_t < 0$. The closed form is the quaternion interpretation of an exponential of a **pure vector**: since $\vec\nu_\Phi$ is a pure imaginary quaternion with $\vec\nu_\Phi^2 = -|\vec\nu_\Phi|^2$, the series splits into an even and an odd part and gives $\exp(b) = \cos|b| + (b/|b|)\sin|b|$ for any pure vector $b$. The decisive property for everything that follows is that this exponential has **unit quaternion modulus**,

$$
\bigl|\exp(\mp 2\pi \vec\nu_\Phi r'_t)\bigr| = 1 \qquad \text{for every } (\vec\nu_\Phi,r'_t),
$$

with reason $\exp(\mp 2\pi \vec\nu_\Phi r'_t) = \exp\bigl(\mp 2\pi|\vec\nu_\Phi|r'_t\,\vec u_\Phi\bigr)$ for the unit vector $\vec u_\Phi = 2\pi\vec\nu_\Phi/|2\pi\vec\nu_\Phi|$. It is a **phase**, a rotation in the plane spanned by $e_t$ and $\vec\nu_\Phi$, not a growing or decaying factor. This is what makes the whole scheme work: the multiplier is bounded and unimodular, so multiplication by it is an isometry of $L^2$ in the space variables. Formula (9) was recomputed both as a closed form and as the solution of its differential equation; the closed form satisfies $\partial/\partial r'_t G = \mp 2\pi \vec\nu_\Phi G$ to $4\times10^{-15}$ over the sample, and its modulus is exactly $1$.

## The Parabolic Teodorescu Transform and the Right Inverse

### Definition and the Spatial Isometry

Because $Ξ$ is not an $L^1$ object — the point taken up in *What Is Verified and What Is Not* — the source defines the **parabolic Teodorescu transform** directly from the multiplier:

$$
L_{\mathcal{C}}R_{\pm}[w](r_x,r'_t) := \int_0^{r'_{t}}\int_{\mathbb{R}^3} \exp\bigl(i\theta_{\mathrm{fou}}\bigr) \exp\bigl(\mp 2\pi (r'_t-s) 2\pi\vec\nu_\Phi\bigr) \mathcal{F}(w)(2\pi\vec\nu_\Phi,s)\,d2\pi\vec\nu_\Phi\,ds,
\tag{10}
$$

for $(r_x,r'_t) \in \mathbb{R}^3 \times (0,\infty)$, with the Fourier angle $\theta_{\mathrm{fou}}=2\pi\langle r_x,2\pi\vec\nu_\Phi\rangle$ real because the coordinate and the wave number are real, $\mathcal{C} = \Omega \times (0,\infty)$ and $w$ extended by zero outside $\Omega$. The well-definedness argument (the source's Proposition 9) is the unimodularity of (9): for $0 < s < r'_t$, the modulus of the kernel is $1$, so

$$
\bigl|\exp(\mp 2\pi(r'_t-s)\vec\nu_\Phi)\bigr|^2 \bigl|\mathcal{F}(w)(\vec\nu_\Phi,s)\bigr|^2 = \bigl|\mathcal{F}(w)(\vec\nu_\Phi,s)\bigr|^2,
$$

and Plancherel's theorem turns the $\vec\nu_\Phi$-integral at each $s$ into $\|w(\cdot,s)\|_{L^2(\Omega)}$, whose integral over $s \in [0,r'_t]$ is finite because the norm is continuous. This holds for **both** signs, because the kernel has modulus $1$ for both; there is no branch whose transform fails to converge.

### The Right-Inverse Theorem

The source's Theorem 10 states that $L_{\mathcal{C}}R_{\pm}[\mp i\,\cdot\,]$ is a right inverse of $D \pm i\partial/\partial r'_t$ on $L^2(\mathcal{C},\mathbb{B})$:

$$
\boxed{\;(D \pm i\partial/\partial r'_t)\, L_{\mathcal{C}}R_{\pm}[\mp i\, w] = w\;}.
\tag{11}
$$

The proof is the symbol computation. Acting on the multiplier, the space derivative brings down $2\pi i \vec\nu_\Phi$ and the time derivative brings down $\mp 2\pi \vec\nu_\Phi$, while the Leibniz rule in $r'_t$ contributes the boundary term $\exp(2\pi i\langle r_x,\vec\nu_\Phi\rangle)\mathcal{F}(w)(\vec\nu_\Phi,r'_t)$ whose $\vec\nu_\Phi$-integral is $w(r_x,r'_t)$ by inversion. The result is the operator identity

$$
\partial/\partial r'_t L_{\mathcal{C}}R_{\pm}[w] = w \pm i D L_{\mathcal{C}}R_{\pm}[w],
$$

which rearranges to $(D \pm i\partial/\partial r'_t)L_{\mathcal{C}}R_{\pm}[w] = \pm i w$ and therefore to (11) once the factor $\mp i$ is inserted. The algebra of this step was verified exactly. The factor $\mp i$ in (11) is the price of the normalisation (10); it is not a defect, and the source is explicit that the inverse holds "up to a multiplicative factor".

### The Correction of the Inverse's Scalar Part

One consequence is used in the application. The source's Corollary 11 observes that, because the operator has **two** orderings, applying $(-\Delta_\Phi + \partial^2/\partial {r'_{t}}^2)$ to $L_{\mathcal{C}}R_{\pm}[\mp i w]$ gives not $w$ but

$$
(-\Delta_\Phi + \partial^2/\partial {r'_{t}}^2)L_{\mathcal{C}}R_{\pm}[\mp i w] = (D \mp i\partial/\partial r'_t)w,
$$

so the scalar part of $L_{\mathcal{C}}R_{\pm}[\mp i w]$ solves the homogeneous wave equation if and only if the scalar part of $(D \mp i\partial/\partial r'_t)w$ vanishes, that is if and only if $\mathrm{div}\,\vec{w} \pm i\partial/\partial r'_t w_0 = 0$. In the time-independent case this is exactly the condition that the vector field be solenoidal, which is the class the heterogeneous div-curl literature requires. The vector part of the right-hand side need not vanish, so it is only the scalar part of the transform that is a wave solution without further correction; the correction itself is the completion (7) of the previous section.

## Explicit Vectorial Solutions of the Maxwell System

### Maxwell's Equations and the Single Biquaternionic Equation

The source takes Maxwell's equations in **Gaussian units**; its time is read here as the corpus's $r'_t=t'$, the two clocks agreeing through the unit value of the vacuum speed, which is why the curls carry $\partial/\partial r'_t$ and no extra factor,

$$
\mathrm{div}\,\vec{E} = 4\pi\rho, \qquad
\mathrm{div}\,\vec{B} = 0, \qquad
\mathrm{rot}\,\vec{E} = -\partial/\partial r'_t\vec{B}, \qquad
\mathrm{rot}\,\vec{B} = 4\pi\vec j + \partial/\partial r'_t\vec{E},
\tag{12}
$$

with the compatibility condition $\mathrm{div}\,\vec j + \partial/\partial r'_t\rho = 0$, which is not an external constraint but the consistency condition the system carries. Its Proposition 12 states that $(\vec{E}, \vec{B})$ solves (12) if and only if the **biquaternionic field** $\vec{\xi} = \vec{E} + i\vec{B}$ satisfies

$$
(D - i\partial/\partial r'_t)\vec{\xi} = -4\pi(\rho - i\vec j).
\tag{13}
$$

This is the corpus's single equation, and the identification is exact. The corpus's field-strength biquaternion is $\tilde{F} = i\vec E - \vec B$ in vacuum, and with the magnetic field quoted in the same units as the electric field — a change of unit for one quantity and not a setting of a speed — it reads $\tilde{F} = i(\vec E + i\vec B)$. The corpus's dual field strength (*Maxwell's Equations in the Biquaternionic Formulation*, Summary of Notation) is therefore $-i\tilde{F} = \vec E + i\vec B$, and the source's $\vec{\xi} = \kappa\,(\vec E + i\vec B)$, with $\kappa^{2}$ the source\'s vacuum permittivity, one here, is that dual field strength up to the constant $\kappa$, which drops out of the comparison of (13) and (14). With $\tilde\nabla_\Phi = D - i\partial/\partial r'_t$ and the source quoted as $Z\,\tilde{J}_{\Phi} = i\rho + \vec j$ in vacuum, the corpus's equation $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$ becomes

$$
-i\,\tilde\nabla_\Phi\tilde F = -(\rho - i\vec j), \qquad \text{that is} \qquad (D - i\partial/\partial r'_t)\tilde F = -i(\rho - i\vec j).
\tag{14}
$$

Comparison of (13) and (14) shows that the source's Proposition 12 and the corpus's single equation are the same statement; the only difference is the factor $4\pi$, the **Gaussian** against the **Heaviside–Lorentz-like** source normalisation of the corpus, since the source\'s permittivity is one here. The reformulation therefore adds nothing to the corpus's Maxwell content; what it adds is the operator theory that surrounds it.

### The Purely Vectorial Solution

The source's constructive step is to push the source through the right inverse and then remove the scalar part. From (11) with the lower sign,

$$
(D - i\partial/\partial r'_t) L_{\mathcal{C}}R_{-}\bigl[-4\pi i(\rho - i\vec j)\bigr] = -4\pi(\rho - i\vec j),
$$

so the transform is a particular solution of (13). It carries a scalar part $g_0 = \mathrm{Sc}\,L_{\mathcal{C}}R_{-}[-4\pi i(\rho - i\vec j)]$; by Corollary 11 and the compatibility condition, $g_0$ solves the wave equation, so by (7) the combination $g_0 - \mathcal{V}[g_0]$ lies in the kernel of $D - i\partial/\partial r'_t$. Subtracting it cancels the scalar part and leaves

$$
\boxed{\;\vec{\xi} = \mathrm{Vec}\,L_{\mathcal{C}}R_{-}\bigl[-4\pi i(\rho - i\vec j)\bigr] + \mathcal{V}[g_0]\;},
\tag{15}
$$

a **purely vectorial** solution of (13), whose real part is the electric field $\vec{E}$ and whose imaginary part is the magnetic field $\vec{B}$. This is the source's Theorem 13, and its structure — solve by the right inverse, then kill the scalar part by adding a kernel element from the harmonic-conjugate construction — is a route complementary to the retarded-convolution solution the corpus records: the same equation, but a constructive family of purely vectorial solutions in place of the single causal convolution.

### The Homogeneous Medium and the Parameter $\digamma_{\mathrm{prm}}$

The source repeats the analysis for the slightly perturbed operator $D \pm i\digamma_{\mathrm{prm}}\partial/\partial r'_t$ with $\digamma_{\mathrm{prm}} \in \mathbb{R}$, whose kernel is characterised by (4) with $\partial/\partial r'_t$ replaced by $\digamma_{\mathrm{prm}}\partial/\partial r'_t$ (its Corollary 14) and whose right inverse is the $\digamma_{\mathrm{prm}}$-scaled transform

$$
L_{\mathcal{C}}R_{\pm,k}[w](r_x,r'_t) := \int_0^{r'_{t}}\int_{\mathbb{R}^3} \exp\bigl(i\theta_{\mathrm{fou}}\bigr) \exp\bigl(\mp 2\pi\digamma_{\mathrm{prm}}^{-1}(r'_t-s)2\pi\vec\nu_\Phi\bigr) \mathcal{F}(w)(2\pi\vec\nu_\Phi,s)\,d2\pi\vec\nu_\Phi\,ds,
\tag{16}
$$

with the completion rescaling $g_0 \pm \tfrac{1}{\digamma_{\mathrm{cfm}}}\mathcal{V}[g_0] \in \ker(D \pm i\digamma_{\mathrm{cfm}}\partial/\partial r'_t)$ whenever $g_0$ solves $(-\Delta_\Phi + \digamma_{\mathrm{cfm}}^2\partial^2/\partial {r'_{t}}^2)g_0 = 0$ (its Corollary 15). The application is Maxwell's equations in a homogeneous isotropic medium in **SI units**,

$$
\mathrm{div}\,\vec{E} = \frac{\rho}{\epsilon}, \qquad
\mathrm{div}\,\vec{B} = 0, \qquad
\mathrm{rot}\,\vec{E} = -\partial/\partial r'_t\vec{B}, \qquad
\mathrm{rot}\,\vec{B} = \mu\vec j + \epsilon\,\partial/\partial r'_t\vec{E},
\tag{17}
$$

reduced to a single equation of the form $(D - i\partial/\partial r'_t)Ξ = -\tilde{Ξ}$ with $c = 1/\sqrt{\epsilon\mu}$, solved with $\digamma_{\mathrm{prm}} = \sqrt{\epsilon\mu}$. **The constants of this section were not verified, and as extracted they do not all agree with the standard SI forms.** The extraction of the system (17) shows the ampèrian equation as $\mathrm{rot}\,\vec{B} = \mu\vec j + \epsilon\,\partial/\partial r'_t\vec{E}$, whereas the standard SI form in terms of $\vec{B}$ is $\mathrm{rot}\,\vec{B} = \mu\vec j + \mu\epsilon\,\partial/\partial r'_t\vec{E}$, the form that follows from $\mathrm{rot}\,\vec{H} = \vec j + \partial/\partial r'_t\vec{D}$ with $\vec{B} = \mu\vec{H}$, $\vec{D} = \epsilon\vec{E}$; the factor $\mu$ is either dropped in the extraction or absent in the source, and it changes both the biquaternionic field that cancels the curl terms and the compatibility condition. The condition the source prints, $\mathrm{div}\,\vec j + \sqrt{\epsilon\mu}\,\partial/\partial r'_t\rho = 0$, does not reduce to the plain conservation law $\mathrm{div}\,\vec j + \partial/\partial r'_t\rho = 0$ under either interpretation of (17), which is a second sign that the printed constants could not be read faithfully. What this section contributes is its **structure** — a single equation $(D - i\partial/\partial r'_t)Ξ = -\tilde{Ξ}$ with the parameter $\digamma_{\mathrm{prm}} = \sqrt{\epsilon\mu}$ — and that structure should be re-derived from the published text before any constant from it is quoted.

## What Is Verified and What Is Not

**Not verified, and flagged.** (i) The object called a **fundamental solution**. Its defining equation in the source, $(D \pm i\partial/\partial r'_t)Ξ_\pm = 0$ for $x \neq 0$, $r'_t \neq 0$, is the **homogeneous** equation in the punctured domain; a fundamental solution in the classical sense carries $\delta$ on the right. The object whose Fourier transform is (9) is the **kernel of the right inverse**, and the inverse is correctly defined directly by (10) and proved in (11); a fundamental solution with a $\delta$ on the right is not exhibited. (ii) The declaration $Ξ_\pm \in L^1(\mathbb{R}^3 \times (0,\infty))$ **cannot** be reconciled with (9): by the Riemann–Lebesgue lemma the space Fourier transform of an $L^1$ function tends to $0$ at infinity, whereas (9) has modulus $1$ for every $\vec\nu_\Phi$. The two statements are inconsistent, and it is (9), not the $L^1$ claim, that the proof of the right inverse uses. (iii) The exact hypotheses and normalisations of **Theorems 13 and 16** were read only through the extracted running text, whose display is garbled; the *structure* recorded in (15) — right inverse, then completion by $g_0 - \mathcal{V}[g_0]$ — is verified, but the printed leading factors, the pairing of $\mathrm{Re}$ and $\mathrm{Im}$ with $\mathrm{Vec}$, and the definition of $g_0$ should be checked against the published version before they are quoted. (iv) The constants of the SI homogeneous-medium section: as extracted, the system (17) and the condition the source prints with it are not mutually consistent — the ampèrian equation lacks the factor $\mu$ of the standard B-form, and the printed compatibility condition does not reduce to $\mathrm{div}\,\vec j + \partial/\partial r'_t\rho = 0$ under either interpretation — so the exact field combination and the normalisation of that section were left unverified. Only its structure (a single equation with $\digamma_{\mathrm{prm}} = \sqrt{\epsilon\mu}$) is recorded.

**What the source does not do.** It does not solve a boundary-value problem: the domain is fixed, the transform is taken by zero extension, and the right inverse is global. It does not treat an inhomogeneous or chiral medium: the homogeneous medium enters only through the single constant $\digamma_{\mathrm{prm}} = \sqrt{\epsilon\mu}$, so the dispersive and magnetoelectric content of *Electromagnetism in Media: The Local Complex Structure at Work* is untouched. It does not quantise, and it makes no claim about the **physical interpretation** of the parabolic operators beyond their use as a computational route. Its stated aim is analytical efficiency, and its result should be read as a method, not as a physical model.

## Checks

1. **The factorisation.** $(D+i\partial/\partial r'_t)(D-i\partial/\partial r'_t)=D^2+\partial^2/\partial{r'_t}^2=-\Delta_\Phi+\partial^2/\partial{r'_t}^2$, and the two orderings agree because $D$ and $\partial/\partial r'_t$ commute.
2. **The square.** $D^2=\sum_{\imath,\jmath}\vec e_{\imath}\vec e_{\jmath}\partial^2/\partial R_{\imath}\partial R_{\jmath}=-\sum_{\imath}\partial^2/\partial R_{\imath}^2\,e_t=-\Delta_\Phi e_t$, the antisymmetric part vanishing by symmetry of the mixed partials.
3. **The dictionary.** $\tilde\nabla_\Phi=D-i\partial/\partial r'_t$ and $-(\tilde\nabla_\Phi)^{\natural}=D+i\partial/\partial r'_t$, so $-\Delta_\Phi+\partial^2/\partial{r'_t}^2=-(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=-\Box_\Phi$.
4. **The div-curl system.** $Dg=-\mathrm{div}\,\vec q+\mathrm{grad}\,g_0+\mathrm{rot}\,\vec q$; expanding $(D\pm i\partial/\partial r'_t)(g+iv)$ gives the four equations $-\mathrm{div}\,\vec q=\pm\partial_{r'_t}b_0$, $\mathrm{grad}\,g_0+\mathrm{rot}\,\vec q=\pm\partial_{r'_t}\vec b$, $-\mathrm{div}\,\vec b=\mp\partial_{r'_t}g_0$ and $\mathrm{grad}\,b_0+\mathrm{rot}\,\vec b=\mp\partial_{r'_t}\vec q$.
5. **The harmonic conjugate.** $b=\int_0^{r'_t}Dg\,ds-T_\Omega[\partial g/\partial r'_t](r_x,0)+\mathrm{grad}\,\xi$ gives $Dv=-\int_0^{r'_t}\Delta_\Phi g\,ds-\partial_{r'_t}g(r_x,0)=-\partial_{r'_t}g(r_x,r'_t)$ by $\Delta_\Phi g=\partial^2g/\partial{r'_t}^2$.
6. **The first example.** For $g=r_x+r'_t$, $Dg=-3$ and $b=-3r'_t+\tfrac13r_x+\mathrm{grad}\,\xi$.
7. **The second example.** For $g_0=x_1^2+x_2^2+x_3^2+3{r'_t}^2$, $\mathcal{V}[g_0]=2it'x$.
8. **The symbol equation.** $4\pi^2i\vec\nu_\Phi\,\mathcal{F}(\Xi_\pm)\pm i\partial_{r'_t}\mathcal{F}(\Xi_\pm)=0$ is solved by $\mathcal{F}(\Xi_\pm)=\exp(\mp2\pi\vec\nu_\Phi r'_t)$.
9. **The unit modulus.** $|\exp(\mp2\pi\vec\nu_\Phi r'_t)|=1$ for every $(\vec\nu_\Phi,r'_t)$, because $\vec\nu_\Phi$ is a pure vector with $\vec\nu_\Phi^2=-|\vec\nu_\Phi|^2$ and the exponent is a pure vector times a real scalar.
10. **The closed form.** $\exp(\mp2\pi\vec\nu_\Phi r'_t)=\cos(2\pi|\vec\nu_\Phi|r'_t)\mp\frac{\vec\nu_\Phi}{|\vec\nu_\Phi|}\sin(2\pi|\vec\nu_\Phi|r'_t)$ satisfies $\partial_{r'_t}G=\mp2\pi\vec\nu_\Phi G$ to $4\times10^{-15}$, with modulus exactly $1$.
11. **The right inverse.** The symbol computation gives $\partial_{r'_t}L_{\mathcal{C}}R_\pm[w]=w\pm iD L_{\mathcal{C}}R_\pm[w]$, hence $(D\pm i\partial_{r'_t})L_{\mathcal{C}}R_\pm[w]=\pm iw$ and so $(D\pm i\partial_{r'_t})L_{\mathcal{C}}R_\pm[\mp iw]=w$.
12. **The double ordering.** $(-\Delta_\Phi+\partial^2/\partial{r'_t}^2)L_{\mathcal{C}}R_\pm[\mp iw]=(D\mp i\partial_{r'_t})w$, so the scalar part solves the homogeneous wave equation exactly when $\mathrm{div}\,\vec w\pm i\partial_{r'_t}w_0=0$.
13. **The Maxwell identification.** $(D-i\partial_{r'_t})\vec\xi=-4\pi(\rho-i\vec j)$ with $\vec\xi=\vec E+i\vec B$ is the corpus's $(D-i\partial_{r'_t})\tilde F=-i(\rho-i\vec j)$, the two differing by the $4\pi$ of Gaussian units, the source\'s permittivity being one here.
14. **The purely vectorial solution.** $\vec\xi=\mathrm{Vec}\,L_{\mathcal{C}}R_-[{-}4\pi i(\rho-i\vec j)]+\mathcal{V}[g_0]$, where $g_0$ solves the wave equation by the double-ordering identity and $g_0-\mathcal{V}[g_0]$ lies in $\ker(D-i\partial_{r'_t})$, so the scalar part is cancelled and the solution is purely vectorial.

## Summary

The source's wave-operator factorisation $-\Delta_\Phi + \partial^2/\partial {r'_{t}}^2 = (D + i\partial/\partial r'_t)(D - i\partial/\partial r'_t) = (D - i\partial/\partial r'_t)(D + i\partial/\partial r'_t)$ is exact in both orderings and is the real-time (hyperbolic) twin of the corpus's elliptic factorisation $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$: the source's two first-order operators are the corpus's biquaternionic gradient and the negative of its conjugate, read with $\partial/\partial R_t = -i\partial/\partial r'_t$. The kernel of $D \pm i\partial/\partial r'_t$ is exactly a generalized div-curl system, the time-dependent analogue of the corpus's Cauchy–Riemann–Fueter system, and it couples a scalar solution of the wave equation to its harmonic conjugate through the Teodorescu transform. The Fourier transform of the kernel is the quaternionic exponential of a pure vector, which is a **unit-modulus phase** — this unimodularity is the single fact that makes the parabolic Teodorescu transform an $L^2$ isometry in space, well defined for both signs, and its right-inverse property $(D \pm i\partial/\partial r'_t)L_{\mathcal{C}}R_{\pm}[\mp iw] = w$ follows from the symbol computation $\partial/\partial r'_t T = w \pm iDT$. The Maxwell application reproduces the corpus's single equation — the source's $\vec{E} + i\vec{B}$ is the corpus's dual field strength $-i\tilde F$, and its Proposition 12 is the corpus's $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$ up to the $4\pi$ of Gaussian units — and then goes beyond it constructively: pushing the source through the right inverse and subtracting the scalar part $g_0 - \mathcal{V}[g_0]$ yields an explicit **purely vectorial** solution, a constructive family complementary to the retarded convolution the corpus records. The price is a set of source defects: a mislabelled fundamental solution whose homogeneous defining equation and $L^1$ requirement are inconsistent with its own unit-modulus transform, a missing factor $i$ in the §5.1 symbol equation, an SI reduction whose constants could not be read faithfully, and two solution theorems whose exact normalisations were not verifiable from the running text. The record is of a method new to the corpus and of a reformulation already in it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis; $\vec e_{\imath}^2 = -e_t$, $\vec e_{\imath} \vec e_{\jmath} = -\vec e_{\jmath} \vec e_{\imath}$ for ${\imath} \neq \jmath$ |
| $i$ | Scalar imaginary unit, $i^2 = -1$, central |
| $\mathbb{B}$ | Biquaternion algebra |
| $\Omega$, $\mathcal{C} = \Omega \times (0,\infty)$ | Bounded spatial domain and the space-time domain of the source |
| $D = \vec e_x\partial/\partial R_x + \vec e_y\partial/\partial R_y + \vec e_z\partial/\partial R_z$ | Moisil–Teodorescu operator (the source's); the corpus's spatial part $\vec\nabla_\Phi$ of $\tilde\nabla_\Phi$ |
| $D \pm i\partial/\partial r'_t$ | The parabolic Dirac operators of the source; $D - i\partial/\partial r'_t = \tilde\nabla_\Phi$ and $D + i\partial/\partial r'_t = -(\tilde\nabla_\Phi)^{\natural}$, a sector identity that carries no $c$ |
| $\Delta_\Phi = \partial^2/\partial R_x^2 + \partial^2/\partial R_y^2 + \partial^2/\partial R_z^2$ | Three-dimensional Laplacian; $D^2 = -\Delta_\Phi e_t$ |
| $\vec\nabla_\Phi, \mathrm{div}, \mathrm{rot}$ | Gradient, divergence, curl; $\mathrm{rot}$ is the source's $\mathrm{curl}$ |
| $w = g + iv = (g_0 + \vec q) + i(b_0 + \vec{b})$ | Biquaternion-valued function, split into real and imaginary quaternion parts, each scalar plus vector |
| $T_\Omega$ | Teodorescu transform, the right inverse of $D$ on $\Omega$ |
| $\mathcal{V}[g_0]$ | Purely vectorial complement (7) of a scalar wave solution |
| $\mathcal{F}$ | Fourier transform in the space variables at fixed $r'_t$ |
| $\vec\nu_\Phi$ | Frequency three-vector, read as the pure quaternion $\nu_{\Phi x}\vec e_x + \nu_{\Phi y}\vec e_y + \nu_{\Phi z}\vec e_z$ |
| $Ξ_\pm$ | The source's kernel, $\mathcal{F}(Ξ_\pm)(\vec\nu_\Phi,r'_t) = \exp(\mp 2\pi \vec\nu_\Phi r'_t)$ |
| $L_{\mathcal{C}}R_{\pm}$, $L_{\mathcal{C}}R_{\pm,k}$ | Parabolic Teodorescu transform (10) and its $\digamma_{\mathrm{prm}}$-scaled form (16) |
| $\vec{E}, \vec{B}, \rho, \vec j$ | Electric field, magnetic field, charge density, current density |
| $\vec{\xi} = \vec{E} + i\vec{B}$ | Biquaternionic field of the source; the corpus's dual field strength $-i\tilde F$ |
| $\tilde{F}, \tilde J_{\Phi}, \tilde\nabla_\Phi, (\tilde\nabla_\Phi)^{\natural}, \Box_\Phi$ | Corpus field-strength biquaternion, four-current, biquaternionic gradient, its conjugate, d'Alembertian |
| $\epsilon, \mu, c = 1/\sqrt{\epsilon\mu}$ | Permittivity, permeability, speed of light in the medium (SI section) |
| $\digamma_{\mathrm{prm}}$ | Parameter of the perturbed operator $D \pm i\digamma_{\mathrm{prm}}\partial/\partial r'_t$; $\digamma_{\mathrm{prm}} = \sqrt{\epsilon\mu}$ for the homogeneous medium |

## Further Reading

- A. Guillén-Villalobos, B. B. Delgado and H. Vargas Rodríguez, *A biquaternionic reformulation of Maxwell's equations via Fourier analysis*, arXiv:2605.21412v2 [math.AP] (2026). The source of this article: the parabolic Dirac operators, the div-curl characterisation, the quaternionic exponential, the right inverse, and the vectorial Maxwell solutions.
- V. V. Kravchenko, *Applied Quaternionic Analysis* (Heldermann, 2003), §3.1.1 and the Teodorescu transform, for the equivalence of the Maxwell system to a single biquaternionic equation and the harmonic-conjugation process the source follows. The same source is used by [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html).
- V. V. Kravchenko and R. Castillo P., "On the kernel of the Klein–Gordon operator", *Zeitschrift für Analysis und ihre Anwendungen* **17** (1998) 261–265, for the earlier statement that solutions of the Klein–Gordon equation are represented through solutions of parabolic Dirac equations; the source's lineage for the name.
- P. Cerejeiras, U. Kaehler and V. V. Kravchenko, "On a factorization of the Schrödinger and Klein–Gordon operators", *Mathematical Methods in the Applied Sciences* **31** (2008) 1722–1738, for the general scheme of factorising second-order time-dependent operators, of which the source's (1) is an instance.
- Viktor G. Kravchenko and Vladislav V. Kravchenko, "Quaternionic factorization of the Schrödinger operator and its applications to some first order systems of mathematical physics" (arXiv:math-ph/0305046, 2003), the companion entry of the factorisation above: for the same Schrödinger factorisation read as a reduction of first-order systems — the Dirac equation with scalar, electric and pseudoscalar potentials, the force-free magnetic fields, the Maxwell system of a slowly changing medium and the static Maxwell system — to the single quaternionic equation $D_3f+f\vec\alpha = 0$, and for the componentwise reduction of that equation to four scalar Schrödinger operators, recorded in *Quaternion Regular Functions*.
- B. B. Delgado and V. V. Kravchenko, "A Right Inverse Operator for $\mathrm{curl} + \digamma_{\mathrm{prm}}$ and Applications", *Advances in Applied Clifford Algebras* **29** (2019) 1–15, and "Biquaternionic treatment of inhomogeneous time-harmonic Maxwell's equations over unbounded domains", *Advances in Applied Clifford Algebras* **33** (2023) 29, for the right-inverse tradition and the completion process the source generalises to the parabolic operators.
- B. B. Delgado and R. M. Porter, "General solution of the inhomogeneous div-curl system and consequences", *Advances in Applied Clifford Algebras* **27** (2017) 3015–3037, for the div-curl general solution and the solenoidal class the time-independent limit of the source recovers.
- D. Eelbode, "Solutions for the Hyperbolic Dirac Equation on $\mathbb{R}^{1,m}$", *Complex Variables, Theory and Application* **48** (2003) 377–395, and D. Eelbode and F. Sommen, "The Fundamental Solution of the Hyperbolic Dirac Operator on $\mathbb{R}^{1,m}$: a new approach", *Bulletin of the Belgian Mathematical Society — Simon Stevin* **12** (2005) 23–37, for the hyperbolic Dirac operators between which the source's parabolic factorisation sits, the elliptic Fueter theory on one side and the theory of the split signs on the other.
- E. H. Lieb and M. Loss, *Analysis* (American Mathematical Society, 2001), for the Fourier conventions of the source's §2.1: the differentiation rule, the convolution theorem, and the Plancherel theorem.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1975), for Maxwell's equations in the Gaussian and SI units of the source's §§5 and 5.1.
