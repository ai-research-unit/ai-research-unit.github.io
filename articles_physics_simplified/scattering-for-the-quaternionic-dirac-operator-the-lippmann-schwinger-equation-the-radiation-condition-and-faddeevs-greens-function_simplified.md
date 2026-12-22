# __Scattering for the Quaternionic Dirac Operator: The Lippmann–Schwinger Equation, the Radiation Condition and Faddeev's Green's Function (simplified)__

----> <a href="../articles_physics/scattering-for-the-quaternionic-dirac-operator-the-lippmann-schwinger-equation-the-radiation-condition-and-faddeevs-greens-function.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The three-dimensional scattering problem for the quaternionic Dirac operator $D_3$ — incident wave, compactly supported quaternion potential, outgoing radiation condition — is equivalent to a Lippmann–Schwinger integral equation that has exactly one solution, and Faddeev's plane-wave conjugation turns the non-invertible symbol into an invertible one on the complex domain $\operatorname{Im}z>0$.

**Symbols:** $D_3=\sum_{\imath}\vec e_{\imath}\partial/\partial R_{\imath}$ with $D_3^2=-\Delta_\Phi$, acting as $D_3u=-\operatorname{div}u+\operatorname{curl}u$ on a vector field $u$; $L_a$, $R_a$ left and right multiplication by $a$; $2\pi\vec\nu_\Phi$ the vector wave number, $2\pi\nu_\Phi=\omega$ its modulus; $\nu_\Phi=\omega/(2\pi)$; $N=n+i\kappa$ the complex refractive index with extinction coefficient $\kappa$; $Z=\sqrt{\mu/\epsilon}$; $\vec{\mathcal E}=\vec E$, $\vec{\mathcal H}=Z\vec H$ the integer-dimension fields; $F_{\imath}$ the outgoing Helmholtz kernel, $C_{\imath}$ the shifted kernel; $m(x)$ the potential; $u_{\mathrm{inc}}$, $u_{\mathrm{sc}}$, $u$ incident, scattered and total fields; $\digamma_{\mathrm{wvn}}$, $t$, $\vec u$ Faddeev's wave-vector splitting; $g_{\vec u}$ Faddeev's Green's operator.

## The Load-Bearing Ideas

### 1. One identity makes the algebra a language for Maxwell

On a pure-vector field the Moisil–Theodoresco operator acts as $D_3u=-\operatorname{div}u+\operatorname{curl}u$: the scalar part is minus the divergence and the vector part is the curl. This is what makes an equation whose scalar part is a divergence and whose vector part is a curl the natural object of the algebra, and it is also why the two one-sided multiplications $L_a$ and $R_a$ must be kept apart throughout — the scattering equations multiply on the right. In an isotropic medium obeying Ohm's law the time-harmonic Maxwell system becomes the Dirac-type pair $D_\epsilon\vec{\mathcal E}=-2\pi i\nu_\Phi\vec{\mathcal H}-\rho/\epsilon$ and $D_{\imath}\vec{\mathcal H}=2\pi i\nu_\Phi\vec{\mathcal E}+Z\vec j$ with $D_\alpha=D_3+\frac12\operatorname{grad}\ln\alpha$, the physical fields being $\vec E=\vec{\mathcal E}$ and $\vec H=\vec{\mathcal H}/Z$. The medium's optical constants enter through $N^2=\mu\epsilon$, $N=n+i\kappa$ — the quantity a tomographic reconstruction determines. The force-free magnetic field of magnetohydrodynamics, $\operatorname{div}\vec B=0$ and $\operatorname{curl}\vec B+\alpha(x)\vec B=0$, is the one variable-coefficient instance: it reads $D_\alpha\vec B=0$ with $D_\alpha=D_3+R_{\alpha(x)}$.

### 2. Two factorisations, and only the vector one serves scattering

The scalar factorisation is $-\Delta_\Phi-4\pi^2\nu_\Phi^2=(D_3+2\pi\nu_\Phi)(D_3-2\pi\nu_\Phi)$, with the two branches $D_{3\pm2\pi\jmath_\Phi}$ and their fundamental solutions. The vector factorisation uses a vector parameter $2\pi\vec\nu_\Phi$ and either multiplication side: $(D_3+L_{\imath})(D_3-L_{\imath})=(D_3-L_{\imath})(D_3+L_{\imath})=-\Delta_\Phi+|2\pi\vec\nu_\Phi|^2$ for the real parameter, and $(D_3+L_{i2\pi\vec\jmath_\Phi})(D_3-L_{i2\pi\vec\jmath_\Phi})=-\Delta_\Phi-|2\pi\vec\nu_\Phi|^2$ for the imaginary one, using $4\pi^2\vec\nu_\Phi^2=-|2\pi\vec\nu_\Phi|^2$. The second line is what yields the Helmholtz sign the scattering theory needs; the first does not. The sign conventions must not be mixed: the source's wave operator is the negative of the corpus's $\Box_\Phi$.

### 3. The kernel, the boundary representation and the radiation condition

The outgoing Helmholtz kernel is $F_{\imath}(x-y)=-\frac{\exp(2\pi i\nu_\Phi|x-y|)}{4\pi|x-y|}$ for $x\neq y$, with range angle $\theta_{\mathrm{rgh}}=2\pi\nu_\Phi|x-y|$; it solves $\Delta_\Phi u+4\pi^2\nu_\Phi^2u=0$ away from $y$, and its far field is $\exp(-2\pi i\nu_\Phi\vec u_x\cdot y)$ times the free kernel plus $O(|x|^{-2})$, which is what makes every integral of the theory an outgoing field. Applying the shifted operator gives the Dirac-type kernel: $-D_{-2\pi\jmath_\Phi}F_{\imath}=C_{\imath}$ with $C_{\imath}=(2\pi\nu_\Phi+\frac{\vec r}{|\vec r|^2}-i2\pi\nu_\Phi\vec u_x)\frac{\exp(i2\pi\nu_\Phi|\vec r|)}{4\pi|\vec r|}$, which is exactly the corpus's $\mathcal V_{\mathrm{vek},+2\pi\jmath_\Phi}$ — so the corpus's kernel sign, not the source's, is the one to keep. On a bounded Lipschitz domain with outward normal $n$ the fundamental solution represents solutions by their boundary values, $u(r_x)=-\int_{\partial G}C_{\imath}(r_x-r_y)n(r_y)u(r_y)dy$, with $2\pi\nu_\Phi=\sqrt{4\pi^2\nu_\Phi^2}$ chosen so that $\operatorname{Im}(2\pi\nu_\Phi)\ge0$. The radiation condition selects the outgoing solution: if $f\in H^1_{\mathrm{loc}}(G_{c})$ lies in $\ker(D_3+2\pi\nu_\Phi)$ and $(2\pi\nu_\Phi-\frac{\vec r}{|\vec r|^2}+i2\pi\nu_\Phi\vec u_x)f(\vec r)=o(r^{-1})$ as $r\to\infty$, then $f=-C_{\imath}[f]$ on $G_{c}$; and if $2\pi\vec\nu_\Phi$ is a zero divisor the source assumes in addition $f(\vec r)=o(1)$. The representation is true for quaternion-valued functions, but the paper restricts itself to vector fields.

### 4. The Lippmann–Schwinger equation and its equivalence

With $m(x)$ a quaternion-valued potential of compact support $G$ and $2\pi\vec\nu_\Phi$ a fixed vector, the incident field satisfies $D_3u_{\mathrm{inc}}+u_{\mathrm{inc}}2\pi\vec\nu_\Phi=0$ in $\mathbb R^3$, and the scattering problem asks for $u_{\mathrm{sc}}$ such that $u=u_{\mathrm{inc}}+u_{\mathrm{sc}}$ solves $D_3u+u2\pi\vec\nu_\Phi=um(x)2\pi\vec\nu_\Phi$ with $2\pi\vec\nu_\Phi u_{\mathrm{sc}}+\frac{ix}{|x|}u_{\mathrm{sc}}2\pi\vec\nu_\Phi=o(|x|^{-1})$. Then $u$ restricted to $G$ solves $u(x)=u_{\mathrm{inc}}(x)-\int_G[(-D_3F_{\imath})(x-y)u(y)m(y)2\pi\vec\nu_\Phi+u(y)m(y)2\pi\vec\nu_\Phi F_{\imath}(x-y)2\pi\vec\nu_\Phi]dy$, and conversely every solution of that equation solves the scattering problem. The equivalence is not a formality: both directions are computed, and the multiplication is on the right throughout. Two hypotheses on the potential are used with the theorem, not after it: $\max_G|m_j|\le C_1$ and $\max_G|\operatorname{grad}m_j|\le C_2$ for constants $C_1,C_2$ and each component $m_j$ — a merely bounded and compactly supported potential does not suffice for the argument.

### 5. Uniqueness comes from compactness plus unique continuation

The integral operator is compact because its kernels are weakly singular; the homogeneous equation has only the trivial solution by the unique continuation principle applied to the reduced system, which is where the gradient bound on $m$ is used. The two inputs together give the uniqueness theorem: for $2\pi\vec\nu_\Phi\in\mathbb{C}^3\setminus\{0\}$ the scattering problem has exactly one solution, and it depends continuously on the incident field. This is a theorem about the direct problem — existence, uniqueness and stability for a given incident field — and not about the inverse problem.

### 6. Faddeev's Green's function: conjugate by a plane wave

Faddeev's idea is to conjugate the operator by a plane wave, which converts a kernel with oscillatory behaviour at infinity into an invertible symbol. The substitution identities are $(\Delta_\Phi+4\pi^2\nu_\Phi^2)(\exp(i\theta_{\mathrm{spa}})b)=\exp(i\theta_{\mathrm{spa}})(\Delta_\Phi+2i2\pi\vec\nu_\Phi\cdot\nabla)b$ with $\theta_{\mathrm{spa}}=2\pi\vec\nu_\Phi\cdot x$; $(D_3-L_{i2\pi\vec\jmath_\Phi})(\exp(2\pi i\vec\nu_\Phi\cdot x)b)=\exp(2\pi i\vec\nu_\Phi\cdot x)D_3b$, the plane wave being annihilated exactly; and for the shifted operator the two extra terms $2\pi i\vec\nu_\Phi b$ and $b\,2\pi i\vec\nu_\Phi$ appear, one from the derivative and one from the shift, which is where the multiplication side shows. Writing $2\pi\vec\nu_\Phi=\digamma_{\mathrm{wvn}}+t\vec u$ with $\vec u\in S^2$, $\digamma_{\mathrm{wvn}}\cdot\vec u=0$, and replacing the real $t$ by $z\in\mathbb{C}_+=\{\operatorname{Im}z>0\}$ gives the operator $-\Delta_\Phi-2iz\vec u\cdot\nabla-\digamma_{\mathrm{spc}}^2$ with $\digamma_{\mathrm{spc}}^2=4\pi^2\nu_\Phi^2-z^2$, whose Fourier symbol $\zeta^2+2z\vec u\cdot\zeta-\digamma_{\mathrm{spc}}^2$ is non-degenerate for $\operatorname{Im}z\neq0$. Hence $g_{\vec u}(\digamma_{\mathrm{spc}},z)f=\frac{1}{h^3}\int\frac{\exp(ix\cdot\zeta)}{\zeta^2+2z\vec u\cdot\zeta-\digamma_{\mathrm{spc}}^2}f(\zeta)d\zeta$ converges absolutely for Schwartz $f$, with boundary value $g_{\vec u}(\digamma_{\mathrm{spc}},t+i0)$ for real $t$. Applying the first-order operator to $g_{\vec u}$ gives the two Green's functions of the shifted operators:

| case | factorisation | Green's function |
| --- | --- | --- |
| left multiplication | $(D_3+L_{iz\vec u}-2\pi\nu_\Phi)(D_3+L_{iz\vec u}+2\pi\nu_\Phi)=-\Delta_\Phi-2iz\vec u\cdot\nabla-\digamma_{\mathrm{spc}}^2$ | $G_{\mathrm{lor},\vec u}=(D_3+L_{iz\vec u}-2\pi\nu_\Phi)g_{\vec u}$ |
| right multiplication | the same with $R$ in place of $L$ | $G_{\mathrm R,\vec u}=(D_3+L_{iz\vec u}-R_{i\imath})g_{\vec u}$ |

The two differ because the two sides of the multiplication differ. Isozaki's bounds give $\|g_{\vec u}(\digamma_{\mathrm{spc}},z)\|_{(L^{2,s}\to H^{\alpha,s})}\le\frac{C}{(\digamma_{\mathrm{spc}}+|z|)^{1-\alpha}}$ for $\digamma_{\mathrm{spc}}+|z|\ge\delta_0$ and $s>\frac12$, with analyticity in $z\in\mathbb{C}_+$.

### 7. What is established, transcribed, and left open

Recomputed here: the vector factorisation and the plane-wave substitution identities in both orderings, and the identification $C_{\imath}=\mathcal V_{\mathrm{vek},+2\pi\jmath_\Phi}$. Transcribed from the source: the far-field asymptotics, the boundary representation, both forms of the radiation condition, the Lippmann–Schwinger equation and its equivalence, the compactness and unique-continuation inputs, and Faddeev's construction with its bounds. Not established, and left visible: the inverse problem itself — the motivation is inverse scattering but what the uniqueness theorem decides is the direct problem; a quaternion-valued scattering theory, since the vector-field restriction is carried through the whole paper and the scalar part is exactly the part the Maxwell interpretation constrains; the zero-divisor case, handled by adding the hypothesis $u_{\mathrm{sc}}=o(1)$ rather than by a theory; and compatibility with the corpus's $D_\alpha$, since the source's variable-coefficient operator of the force-free section is a third operator, distinct from both the corpus's constant-parameter shift and the gradient-coefficient operator. One printed bound is inconsistent: a second estimate $\|g_{\vec u}\|_{(L^{2,s}\to H^{\alpha,s})}\le C(\digamma_{\mathrm{spc}}+|z|)^{\alpha}$ has the opposite dependence on $\digamma_{\mathrm{spc}}+|z|$ from the proposition above it, and the two ranges of $\alpha$ do not coincide.

## What the Article Does Not Claim

- It does not solve the inverse problem.
- It does not cover a quaternion-valued scattering theory.
- It does not supply a theory of the zero-divisor case.
- It does not identify the source's operator with the corpus's $D_\alpha$.

## Five-Sentence Summary

1. On vector fields $D_3$ is minus the divergence plus the curl, which makes the algebra the natural language for Maxwell's equations and makes the side of the multiplication matter.
2. The Helmholtz equation factorises twice, and the vector factorisation supplies the outgoing kernel $F_{\imath}$ and its shifted Dirac companion $C_{\imath}$.
3. The radiation condition selects the outgoing solution, and the scattering problem is equivalent to a Lippmann–Schwinger integral equation over the compact support of the potential.
4. Compactness of the integral operator plus unique continuation give existence, uniqueness and continuous dependence for every nonzero complex wave vector, for the direct problem only.
5. Faddeev's plane-wave conjugation makes the symbol invertible on $\operatorname{Im}z>0$, yielding two Green's functions that differ by the side of the multiplication.

## One-Sentence Version

The quaternionic Dirac scattering problem with a compactly supported potential is equivalent to a Lippmann–Schwinger equation with a unique solution selected by the outgoing radiation condition, and Faddeev's plane-wave conjugation provides the invertible Green's operator on which an inversion would have to be built.

## What This Simplification Omits

- The full expansion of the far-field asymptotics, the two computed directions of the equivalence proof, the weak-singularity estimates behind compactness, the unique continuation argument, and the open questions and notation table.

Kept: the claim; the symbol list; the $D_3u$ identity, the Dirac-type Maxwell pair with $N=n+i\kappa$ and the force-free instance; both factorisations with the sign that matters; the kernel, boundary representation and both radiation conditions with the zero-divisor hypothesis; the Lippmann–Schwinger equation, its two-way equivalence and the two potential hypotheses; the compactness-plus-continuation uniqueness theorem with its direct-problem scope; Faddeev's substitutions, symbol, Green's operator, the two-row table and the bounds; and the established/transcribed/open division including the inconsistent printed estimate.
