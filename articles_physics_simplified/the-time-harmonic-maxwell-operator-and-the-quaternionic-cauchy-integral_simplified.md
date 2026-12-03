# __The Time-Harmonic Maxwell Operator and the Quaternionic Cauchy Integral (simplified)__

----> <a href="../articles_physics/the-time-harmonic-maxwell-operator-and-the-quaternionic-cauchy-integral.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The time-harmonic Maxwell system, read on the full space of field pairs rather than on solenoidal ones, is a quaternionic operator $N$ whose square is a scalar Helmholtz operator and which diagonalises into two shifted Cauchy–Riemann operators, so $\ker N\cong\ker(D_3-\alpha)\times\ker(D_3+\alpha)$ and the Stratton–Chu formula is the Cauchy integral formula of that theory.

**Symbols:** $\omega$ the angular frequency, $\theta_{\mathrm{pwt}}=\omega r_t^{\prime}/c$ the plane-wave time angle, convention $\exp(-i\theta_{\mathrm{pwt}})$; $\epsilon$, $\mu$ the permittivity and permeability, $\sigma_*$ the conductivity; $\sigma=\sigma_*-i\omega\epsilon$; $\digamma_{\mathrm{hlm}}=i\omega\mu\sigma_*+\omega^2\mu\epsilon$; $D_3=\vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z$ the Moisil–Theodoresco operator with $D_3^2=-\Delta_\Phi$; $N$ the quaternionic Maxwell operator; $\alpha^2=i\omega\mu\sigma$, $b=i\omega\mu/\alpha$; $\Xi=\vec E+b\vec H$, $\tilde\Xi=\vec E-b\vec H$; $\mathcal M_{\mathrm{maxw}}$ the Maxwell–Cauchy kernel; $\mathcal V_{\mathrm{vek},N}$ and $\mathcal T_N$ the Cauchy-type and Teodorescu-type operators; $W=\sqrt{\mu/\epsilon}$ the intrinsic impedance.

## The Load-Bearing Ideas

### 1. The system, and why the curl is a Cauchy–Riemann operator

With $\sigma=\sigma_*-i\omega\epsilon$, the time-harmonic system is $\operatorname{rot}\vec H=\sigma\vec E+\vec j$, $\operatorname{rot}\vec E=i\omega\mu\vec H$, $\operatorname{div}\vec E=\rho/\epsilon$ and $\operatorname{div}\vec H=0$; the last is not independent (its divergence follows from the second equation), and the divergence of the first gives the continuity equation $\operatorname{div}\vec j-i\omega\rho=0$, which fixes the sources rather than the fields. Eliminating one field gives the Helmholtz reduction $\Delta_\Phi\vec E+\digamma_{\mathrm{hlm}}\vec E=0$, $\Delta_\Phi\vec H+\digamma_{\mathrm{hlm}}\vec H=0$ with $\digamma_{\mathrm{hlm}}=i\omega\mu\sigma_*+\omega^2\mu\epsilon$, using $\operatorname{rot}\operatorname{rot}=\operatorname{grad}\operatorname{div}-\Delta_\Phi$. The transcription rests on one identity: for a pure vector $\vec f$, $D_3\vec f=-\operatorname{div}\vec f+\operatorname{rot}\vec f$, so $D_3\vec f=\operatorname{rot}\vec f$ whenever $\operatorname{div}\vec f=0$. The curl is therefore the restriction of the Cauchy–Riemann operator to divergence-free vectors, and a first-order system in curls can be written as a first-order quaternionic system.

### 2. The quaternionic Maxwell operator and its scalar square

Defining $N=\begin{pmatrix}D_3&-i\omega\mu\\-\sigma&D_3\end{pmatrix}$ on pairs of biquaternions, its action is $N(\vec E,\vec H)=(D_3\vec E-i\omega\mu\vec H,D_3\vec H-\sigma\vec E)=(-\rho/\epsilon,\vec j)$. On the sourceless system $N$ restricts to $\begin{pmatrix}\operatorname{rot}&-i\omega\mu\\-\sigma&\operatorname{rot}\end{pmatrix}$, which is the physical time-harmonic Maxwell operator $M$ up to row order — and the difference is exactly what the source means by a "better" object, since $N$ is defined on all pairs where $M$ needs the solenoidal domain. The direct computation with $D_3^2=-\Delta_\Phi$, the cross terms cancelling because the coefficients are scalars and commute with $D_3$, gives $NN^\dagger=-(\Delta_\Phi+\digamma_{\mathrm{hlm}})I_2$ with $N^\dagger=\begin{pmatrix}D_3&i\omega\mu\\\sigma&D_3\end{pmatrix}$: the square of the operator is a scalar Helmholtz operator.

### 3. Diagonalisation into two conjugate theories

With $\alpha$ defined by $\alpha^2=i\omega\mu\sigma$ and $b=i\omega\mu/\alpha$ (so $b\sigma=\alpha$), the change of variables $C=\begin{pmatrix}1&b\\1&-b\end{pmatrix}$ conjugates $N$ to a diagonal operator, $CNC^{-1}=\operatorname{diag}(D_3-\alpha,\,D_3+\alpha)$, since the first row of $CN$ is $(D_3-b\sigma,\,-i\omega\mu+bD_3)=(D_3-\alpha,\,b(D_3-\alpha))$. The system therefore factors into $Ξ=\vec E+b\vec H$ obeying $(D_3-\alpha)Ξ=0$ and $\tilde\Xi=\vec E-b\vec H$ obeying $(D_3+\alpha)\tilde\Xi=0$, with $\vec E=\frac12(Ξ+\tilde\Xi)$ and $\vec H=\frac{1}{2b}(Ξ-\tilde\Xi)$; with sources the right-hand sides are $-\rho/\epsilon\pm b\vec j$. Each equation is of the shifted, $\alpha$-hyperholomorphic type, with function theory $\ker(D_3\mp\alpha)$, and the two factors satisfy $-(D_3-\alpha)(D_3+\alpha)=\Delta_\Phi+\alpha^2$, which is the scalar square seen through the diagonalisation — the three-dimensional analogue of factoring a wave operator into first-order pieces. Because $C$ is invertible, the central theorem follows: $\ker N\cong\ker(D_3-\alpha)\times\ker(D_3+\alpha)$, a one-to-one correspondence, so a time-harmonic electromagnetic field in a homogeneous medium is the same object as a pair of mutually conjugate hyperholomorphic functions.

| combination | equation | reading |
| --- | --- | --- |
| $Ξ=\vec E+b\vec H$ | $(D_3-\alpha)Ξ=0$ | one shifted theory, $\ker(D_3-\alpha)$ |
| $\tilde\Xi=\vec E-b\vec H$ | $(D_3+\alpha)\tilde\Xi=0$ | the conjugate theory, $\ker(D_3+\alpha)$ |

In the lossless normalised case $\sigma_*=0$ these become $Ξ\propto\vec E+i\vec H$ and $\tilde\Xi\propto\vec E-i\vec H$, the two circularly polarised combinations of the chiral reduction at $\beta=0$; and $(D_3\mp\alpha)\vec f=0$ on a pure vector is the Beltrami equation $\operatorname{rot}\vec f=\pm\alpha\vec f$.

### 4. The Helmholtz null-set as two rotated copies

With $\mathcal R_{\imath}=\ker((\Delta_\Phi+\digamma_{\mathrm{hlm}})I_2)$ the pair-valued metaharmonic functions, the factorisation shows $\ker N$ sits inside it, and the projections $Q_x+Q_y=I$, $Q_i^2=Q_i$, $Q_xQ_y=Q_yQ_x=0$ built from the matrices realising the similarity in its two orientations split it: $\mathcal R_{\imath}=\mathcal X_{1,k}\oplus\mathcal X_{2,k}=B_1^{-1}(\ker N)\oplus B_2^{-1}(\ker N)$. So the general solution of the Helmholtz system is the sum of two rotated solutions of the Maxwell system, one per conjugate Cauchy–Riemann operator — a statement about the operator family, not about a particular field. The time-dependent analogue makes the shape clear: $\ker(\partial^2/\partial{r_t^{\prime}}^2-\Delta_\Phi)=\ker(\partial/\partial r_t^{\prime}+iD_3)\oplus\ker(\partial/\partial r_t^{\prime}-iD_3)$, every wave-equation solution being the sum of a solution of the first-order biquaternionic Maxwell operator and one of its conjugate.

### 5. The kernel and the integral theorems

The outgoing fundamental solution of the Helmholtz operator is $\mathrm{Sd}_\alpha(x)=-\frac{\exp(i\theta_{\mathrm{shf}})e^{-\kappa_{\mathrm{dmp}}|x|}}{4\pi|x|}$ with $\theta_{\mathrm{shf}}=\operatorname{Re}\alpha\,|x|$ and $\kappa_{\mathrm{dmp}}=\operatorname{Im}\alpha$, for $\operatorname{Im}\alpha\ge0$, the branch fixed by the radiation condition, and $(\Delta_\Phi+\alpha^2)\mathrm{Sd}_\alpha=\delta$. One application of the operator gives the fundamental solutions $\mathcal V_{\mathrm{vek},\pm\alpha}=-(D_3\mp\alpha)\mathrm{Sd}_\alpha$ with $(D_3\pm\alpha)\mathcal V_{\mathrm{vek},\pm\alpha}=\delta$, and conjugating the diagonal kernel by $C$ gives the Maxwell–Cauchy kernel $\mathcal M_{\mathrm{maxw}}=C^{-1}\operatorname{diag}(\mathcal V_{\mathrm{vek},-\alpha},\mathcal V_{\mathrm{vek},\alpha})C$ with $N\mathcal M_{\mathrm{maxw}}=\delta I_2$. From it come the Cauchy-type operator $\mathcal V_{\mathrm{vek},N}[f](x)=-\int_\Gamma\mathcal M_{\mathrm{maxw}}(x-y)\vec u(y)f(y)d\Gamma_y$ and the Teodorescu-type operator $\mathcal T_N[f](x)=\int_\Omega\mathcal M_{\mathrm{maxw}}(x-y)f(y)dy$. Three theorems follow: Borel–Pompeiu, $f=\mathcal V_{\mathrm{vek},N}[f]+\mathcal T_N N[f]$ in $\Omega$ for $f\in C^1(\Omega;\mathbb B^2)\cap C(\bar\Omega;\mathbb B^2)$; the right inverse, $N\mathcal T_N[f]=f$ in $\Omega$ for Hölder-continuous compactly supported $f$; and the Cauchy integral formula, $f=\mathcal V_{\mathrm{vek},N}[f]$ in $\Omega$ whenever $N[f]=0$ — so boundary values determine a quaternionic monochromatic function. The Plemelj–Sokhotski formulas, the Morera theorem and the boundary-value criterion pass to this setting.

### 6. Back to the fields, and what is not claimed

Translated back, the Cauchy formula is an integral representation of the field whose vector form is the classical Stratton–Chu formula: the Stratton–Chu formula is the Cauchy integral formula for the electromagnetic field. The boundary-value problem is solved by using both components: for the Dirichlet problem the conditions are $Q_{-\alpha}(\vec E_\Gamma+b\vec H_\Gamma)=0$ and $Q_\alpha(\vec E_\Gamma-b\vec H_\Gamma)=0$ on $\Gamma$, with $Q_{\pm\alpha}=I-P_{\pm\alpha}$, and each is a condition on a boundary function of four components rather than three. For the exterior problem the representation is closed by the Silver–Müller radiation condition with $W=\sqrt{\mu/\epsilon}$, and on a charged interface the same kernel gives the familiar jump conditions. What is not claimed: the "better algebraic and analytic properties" are in the source a qualitative claim, and what is verified here is the precise part — $N$ is defined on all pairs where the physical operator needs the solenoidal domain; the correspondence $\ker N\cong\ker(D_3-\alpha)\times\ker(D_3+\alpha)$ is stated for the sourceless system on a domain where the decomposition exists; and nothing here is a new prediction — the observables are those of the classical time-harmonic system.

## What the Article Does Not Claim

- It does not reproduce the source's own matrices.
- It does not re-prove the source's qualitative claims about the general operator.
- It does not extend the correspondence to sourced or variable-coefficient systems.
- It does not make a new prediction.
- It does not treat the chiral case.

## Five-Sentence Summary

1. The time-harmonic system reduces to Helmholtz with $\digamma_{\mathrm{hlm}}=i\omega\mu\sigma_*+\omega^2\mu\epsilon$, and the identity $D_3\vec f=-\operatorname{div}\vec f+\operatorname{rot}\vec f$ turns its curls into a first-order quaternionic problem.
2. The quaternionic Maxwell operator $N$ acts on all field pairs, agrees with the physical operator on solenoidal ones, and satisfies $NN^\dagger=-(\Delta_\Phi+\digamma_{\mathrm{hlm}})I_2$.
3. A similarity diagonalises $N$ into $D_3-\alpha$ and $D_3+\alpha$, giving the bijection $\ker N\cong\ker(D_3-\alpha)\times\ker(D_3+\alpha)$ and reducing the field to two conjugate hyperholomorphic functions.
4. The metaharmonic pairs are the sum of two rotated copies of the Maxwell null-set, with the time-dependent analogue splitting the wave operator into two first-order factors.
5. The Maxwell–Cauchy kernel yields Borel–Pompeiu, a right inverse and a Cauchy integral formula whose field form is Stratton–Chu, and no new prediction is made.

## One-Sentence Version

The time-harmonic Maxwell system is a quaternionic operator on all field pairs whose square is scalar Helmholtz and which diagonalises into two conjugate shifted Cauchy–Riemann operators, so its solutions are pairs of hyperholomorphic functions and its integral formula is Stratton–Chu.

## What This Simplification Omits

- The matrix realisation $A_i,B_i$ of the similarity in the source's own arrangement, the boundary-value criterion of the cited note, the summary, notation table and further reading.

Kept: the claim; the symbol list; the system, the dependent fourth equation, the continuity equation and the Helmholtz reduction; the $D_3$ identity; $N$, its action with sources, its sourceless restriction and the domain difference; $NN^\dagger$; $\alpha$, $b$, $C$, the diagonalisation, the pair of shifted equations, the factorisation into Helmholtz, the bijection and the Beltrami/chiral special case; the two-row table; the projection decomposition and the time-dependent analogue; the kernel $\mathrm{Sd}_\alpha$, $\mathcal V_{\mathrm{vek},\pm\alpha}$, $\mathcal M_{\mathrm{maxw}}$, both integral operators and all three theorems; Stratton–Chu, the Dirichlet conditions, Silver–Müller and the jump conditions; and the three stated boundaries.
