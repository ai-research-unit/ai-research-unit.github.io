# __The Parabolic Dirac Operator and the Fourier Reformulation of Maxwell's Equations (simplified)__

----> <a href="../articles_physics/the-parabolic-dirac-operator-and-the-fourier-reformulation-of-maxwells-equations.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The wave operator factors as $-\Delta_\Phi+\partial^2/\partial{r_t^{\prime}}^2=(D+i\partial/\partial r_t^{\prime})(D-i\partial/\partial r_t^{\prime})$ in both orderings, and because the Fourier symbol of each first-order factor's kernel has modulus $1$, the resulting parabolic Teodorescu transform is an $L^2$ isometry with an explicit right inverse, which turns Maxwell's equation into a constructively solvable first-order problem.

**Symbols:** $D=\sum_{\imath}\vec e_{\imath}\partial/\partial R_{\imath}$ the Moisil–Teodoresco operator with $D^2=-\Delta_\Phi e_t$; $r_t^{\prime}$ the corpus's time $ct^{\prime}$; $\vec\nu_\Phi$ the wave-number vector; $\mathcal F$ the Fourier transform in the space variables only; $w=g+iv$ split as $g=g_0+\vec q$ and $v=b_0+\vec b$; $T_\Omega$ the Teodorescu transform (right inverse of $D$ on $\Omega$); $\mathcal V$ the vectorial completion operator; $L_{\mathcal C}R_\pm$ the parabolic Teodorescu transform on $\mathcal C=\Omega\times(0,\infty)$; $\digamma_{\mathrm{prm}}$ the medium constant.

## The Load-Bearing Ideas

### 1. The factorisation, and why both orderings work

The corpus's gradient has spatial part exactly $D$, and $D^2=-\Delta_\Phi e_t$: the mixed second derivatives cancel because $\vec e_{\imath}\vec e_{\jmath}=-\vec e_{\jmath}\vec e_{\imath}$ for $\imath\neq\jmath$ and the mixed partials are symmetric. Hence $-\Delta_\Phi+\partial^2/\partial{r_t^{\prime}}^2=(D+i\partial/\partial r_t^{\prime})(D-i\partial/\partial r_t^{\prime})=(D-i\partial/\partial r_t^{\prime})(D+i\partial/\partial r_t^{\prime})$, the two orderings agreeing because $D$ and $\partial/\partial r_t^{\prime}$ commute. This is the real-time twin of the corpus's elliptic factorisation of the d'Alembertian: the source's two first-order operators are the corpus's biquaternionic gradient and the negative of its conjugate, read with $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$.

### 2. The kernel is a generalized div-curl system

The identity $Dg=-\operatorname{div}\vec q+\operatorname{grad}g_0+\operatorname{rot}\vec q$ for a quaternion-valued $g=g_0+\vec q$ gives, expanding $(D\pm i\partial/\partial r_t^{\prime})(g+iv)=(Dg\mp\partial b/\partial r_t^{\prime})+i(Dv\pm\partial g/\partial r_t^{\prime})$, that the kernel is the four-equation system $-\operatorname{div}\vec q=\pm\partial b_0/\partial r_t^{\prime}$, $\operatorname{grad}g_0+\operatorname{rot}\vec q=\pm\partial\vec b/\partial r_t^{\prime}$, $-\operatorname{div}\vec b=\mp\partial g_0/\partial r_t^{\prime}$ and $\operatorname{grad}b_0+\operatorname{rot}\vec b=\mp\partial\vec q/\partial r_t^{\prime}$. This is a Cauchy–Riemann-type coupling of the real and imaginary halves — the scalar part of one drives the divergence of the other's vector — and it is the time-dependent analogue of the corpus's Cauchy–Riemann–Fueter system. The two halves can always be paired: if $g$ solves $(-\Delta_\Phi+\partial^2/\partial{r_t^{\prime}}^2)g=0$, then $b(r_x,r_t^{\prime})=\int_0^{r_t^{\prime}}Dg(r_x,s)ds-T_\Omega[\partial g/\partial r_t^{\prime}](r_x,0)+\operatorname{grad}\xi(r_x)$ makes $g+iv\in\ker(D+i\partial/\partial r_t^{\prime})$ and $g-iv\in\ker(D-i\partial/\partial r_t^{\prime})$, since $Dv=-\int_0^{r_t^{\prime}}\Delta_\Phi g\,ds-\partial g/\partial r_t^{\prime}(r_x,0)=-\partial g/\partial r_t^{\prime}$; for a scalar solution $g_0$ the complement is $\mathcal V[g_0]=i\int_0^{r_t^{\prime}}\operatorname{grad}g_0ds-iT_\Omega[\partial g_0/\partial r_t^{\prime}](r_x,0)$, and $g_0\pm\mathcal V[g_0]$ lies in the corresponding kernel.

### 3. The Fourier symbol is a unit-modulus phase

Transforming in space only, at fixed time, the kernel equation becomes $4\pi^2i\vec\nu_\Phi\mathcal F(Ξ_\pm)\pm i\partial\mathcal F(Ξ_\pm)/\partial r_t^{\prime}=0$, whose solution is the quaternionic exponential $\mathcal F(Ξ_\pm)(\vec\nu_\Phi,r_t^{\prime})=\exp(\mp2\pi\vec\nu_\Phi r_t^{\prime})=\cos(2\pi|\vec\nu_\Phi|r_t^{\prime})\mp\frac{\vec\nu_\Phi}{|\vec\nu_\Phi|}\sin(2\pi|\vec\nu_\Phi|r_t^{\prime})$, with $\mathcal F(Ξ_\pm)=0$ for $r_t^{\prime}<0$. It has modulus $1$ for every $(\vec\nu_\Phi,r_t^{\prime})$, since it is the exponential of a pure vector: $\exp(\mp2\pi\vec\nu_\Phi r_t^{\prime})=\exp(\mp2\pi|\vec\nu_\Phi|r_t^{\prime}\vec u_\Phi)$ with $\vec u_\Phi$ the unit direction. It is a phase — a rotation in the plane spanned by $e_t$ and $\vec\nu_\Phi$, not a growing or decaying factor — and this is what makes the whole scheme work, since the multiplier is bounded and unimodular, so multiplication by it is an isometry of $L^2$ in the space variables. The closed form was recomputed: it satisfies $\partial G/\partial r_t^{\prime}=\mp2\pi\vec\nu_\Phi G$ to $4\times10^{-15}$ over the sample, and its modulus is exactly $1$.

### 4. The parabolic Teodorescu transform is an $L^2$ isometry with a right inverse

Because the kernel is not an $L^1$ object, the transform is defined directly from its multiplier: $L_{\mathcal C}R_\pm[w](r_x,r_t^{\prime})=\int_0^{r_t^{\prime}}\int_{\mathbb R^3}\exp(i\theta_{\mathrm{fou}})\exp(\mp2\pi(r_t^{\prime}-s)2\pi\vec\nu_\Phi)\mathcal F(w)(2\pi\vec\nu_\Phi,s)\,d2\pi\vec\nu_\Phi\,ds$, with $\theta_{\mathrm{fou}}=2\pi\langle r_x,2\pi\vec\nu_\Phi\rangle$ real. Since $|\exp(\mp2\pi(r_t^{\prime}-s)\vec\nu_\Phi)|^2=1$, Plancherel converts the inner integral at each $s$ into $\|w(\cdot,s)\|_{L^2(\Omega)}$, finite on $[0,r_t^{\prime}]$ because the norm is continuous — and this holds for both signs. The right-inverse theorem follows from the symbol computation: acting on the multiplier, the space derivative brings down $2\pi i\vec\nu_\Phi$ and the time derivative $\mp2\pi\vec\nu_\Phi$, while the Leibniz rule in $r_t^{\prime}$ gives the boundary term, so $\partial/\partial r_t^{\prime}L_{\mathcal C}R_\pm[w]=w\pm iDL_{\mathcal C}R_\pm[w]$ and hence $(D\pm i\partial/\partial r_t^{\prime})L_{\mathcal C}R_\pm[\mp iw]=w$ on $L^2(\mathcal C,\mathbb B)$. One consequence is used later: applying the second-order operator gives $(-\Delta_\Phi+\partial^2/\partial{r_t^{\prime}}^2)L_{\mathcal C}R_\pm[\mp iw]=(D\mp i\partial/\partial r_t^{\prime})w$, so the transform's scalar part is a homogeneous wave solution exactly when $\operatorname{div}\vec w\pm i\partial w_0/\partial r_t^{\prime}$ vanishes — the scalar part needs correcting, and the correction is $\mathcal V$.

### 5. The Maxwell application, and the constructive solution

In Gaussian units with $\operatorname{rot}\vec E=-\partial\vec B/\partial r_t^{\prime}$ and $\operatorname{rot}\vec B=4\pi\vec j+\partial\vec E/\partial r_t^{\prime}$, the pair $(\vec E,\vec B)$ solves Maxwell if and only if $(D-i\partial/\partial r_t^{\prime})\vec\xi=-4\pi(\rho-i\vec j)$; and since the corpus's field strength is $\tilde F=i\vec E-\vec B$ in vacuum, this is exactly the corpus's single equation $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, the only difference being the $4\pi$ of Gaussian units, the source\'s permittivity being one here. Pushing the source through the right inverse and removing the scalar part gives the explicit purely vectorial solution $\vec\xi=\operatorname{Vec}L_{\mathcal C}R_-[ -4\pi i(\rho-i\vec j)]+\mathcal V[g_0]$ with $g_0=\operatorname{Sc}L_{\mathcal C}R_-[ -4\pi i(\rho-i\vec j)]$, whose real part is $\vec E$ and imaginary part $\vec B$. This is a constructive family complementary to the retarded convolution the corpus records — but the source's stated aim is analytical efficiency, and the result should be read as a method, not a physical model. The homogeneous-medium generalisation uses $D\pm i\digamma_{\mathrm{prm}}\partial/\partial r_t^{\prime}$ with the rescaled multiplier and completion $g_0\pm\digamma_{\mathrm{cfm}}^{-1}\mathcal V[g_0]$, but the constants of that section were not verified.

| source claim | status |
| --- | --- |
| a "fundamental solution" $Ξ_\pm$ of $D\pm i\partial/\partial r_t^{\prime}$ | mislabelled: its defining equation is the homogeneous one in the punctured domain, with no $\delta$; what (9) describes is the kernel of the right inverse |
| $Ξ_\pm\in L^1(\mathbb R^3\times(0,\infty))$ | inconsistent with (9): by Riemann–Lebesgue an $L^1$ transform tends to $0$ at infinity, while (9) has modulus $1$; the proof uses (9) |
| Theorems 13 and 16 normalisations | read only through garbled extracted displays; the structure (right inverse, then $g_0-\mathcal V[g_0]$) is verified, the printed factors are not |
| SI homogeneous-medium constants | the printed system and compatibility condition are mutually inconsistent as extracted; only the structure with $\digamma_{\mathrm{prm}}=\sqrt{\epsilon\mu}$ is recorded |

What the source does not do: it solves no boundary-value problem, treats no inhomogeneous or chiral medium (the medium enters only through the single constant $\digamma_{\mathrm{prm}}=\sqrt{\epsilon\mu}$), does not quantise, and claims no physical interpretation of the parabolic operators beyond their use as a computational route.

## What the Article Does Not Claim

- It does not solve a boundary-value problem.
- It does not treat an inhomogeneous or chiral medium.
- It does not verify all the source's constants.
- It does not establish the kernel as a fundamental solution in the classical sense.

## Five-Sentence Summary

1. The wave operator factors into two first-order parabolic Dirac operators in either ordering, the real-time twin of the corpus's elliptic factorisation.
2. The kernel of each factor is a generalized div-curl system, coupling a wave solution to its harmonic conjugate through the Teodorescu transform.
3. The Fourier symbol of the kernel is the quaternionic exponential of a pure vector, of modulus $1$ everywhere.
4. That unimodularity makes the parabolic Teodorescu transform an $L^2$ isometry in space with the right inverse $(D\pm i\partial/\partial r_t^{\prime})L_{\mathcal C}R_\pm[\mp iw]=w$.
5. Applied to Maxwell — the corpus's single equation up to $4\pi$ — it yields an explicit purely vectorial solution, at the price of a mislabelled fundamental solution, an inconsistent $L^1$ claim and unverified constants.

## One-Sentence Version

Factoring the wave operator into two parabolic Dirac operators whose Fourier symbol is a unit-modulus phase yields an $L^2$-isometric right inverse that converts Maxwell's equation into an explicitly solvable first-order problem.

## What This Simplification Omits

- The worked examples of the source, the Fourier inversion and differentiation-rule conventions, the detailed SI section, and the summary, notation table and further reading.

Kept: the claim; the symbol list; the factorisation with $D^2=-\Delta_\Phi$ and both orderings; the div-curl system, both derived identities and the harmonic-conjugate construction with $\mathcal V$; the symbol equation, the closed-form exponential and its modulus; the transform, the Plancherel argument, the right inverse, the scalar-part correction; the Gaussian system, the single equation, the vectorial solution and the medium generalisation; the four-row defect table and the scope list.
