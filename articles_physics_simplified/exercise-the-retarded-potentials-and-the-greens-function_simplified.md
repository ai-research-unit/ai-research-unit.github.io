# __Exercise: The Retarded Potentials and the Green's Function (simplified)__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics/exercise-the-retarded-potentials-and-the-greens-function.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The retarded Green's function of the biquaternionic wave operator is $G_{\mathrm{ret}}=\frac{1}{4\pi R}\delta(r_t^{\prime}-R)$, it can be derived three independent ways that agree, and convolving it with the source gives the retarded potentials — but the kernel is selected by causality, not by the algebra, since the advanced kernel solves the same defining equation.

**Symbols:** $\Box_\Phi=\Delta_\Phi+\partial^2/\partial R_t^2=\Delta_\Phi-\partial^2/\partial{r_t^{\prime}}^2$ the wave operator, with $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$; $R=|r_x\vec e_x+r_y\vec e_y+r_z\vec e_z|$; $\tilde A_\Phi$ the potential biquaternion, $\tilde J_\Phi=ic\rho e_t+\vec J$ the four-current; $g=r_t^{\prime}-R$; $\sigma={r_t^{\prime}}^2-R^2$ the light-cone invariant; $\mathrm H_{\mathrm{hvs}}$ the Heaviside step; $\xi_{\mathrm{scp}}$ the scalar potential, $\vec A$ the vector potential; $q$ a point charge.

## The Load-Bearing Ideas

### 1. The operator is hyperbolic, and the kernel is defined distributionally

With $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$, one has $\partial^2/\partial R_t^2=-\partial^2/\partial{r_t^{\prime}}^2$, so $\Box_\Phi=\Delta_\Phi-\partial^2/\partial{r_t^{\prime}}^2$: the temporal term is negative and the spatial terms positive, so this is the wave operator, not the elliptic operator obtained from it by the Wick rotation — in Fourier space $\Box_\Phi\mapsto\frac{\omega^2}{c^2}-|2\pi\vec\nu_\Phi|^2$, which is the symbol whose zero set is the light cone. The two signs are what make the operator hyperbolic rather than elliptic, and they are the reason the kernel is a distribution on a cone and not a function falling off in every direction. A Wick rotation would turn one into the other, but the rotation is not available here because the retarded problem is posed in real time. The Green's function is the distributional inverse, $\Box_\Phi G(\tilde Q)=-\delta^{(4)}(\tilde Q)$ with $\delta^{(4)}=\delta(r_t^{\prime})\delta^{(3)}(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)$, and differentiating under the convolution gives $\Box_\Phi\tilde A_\Phi=-4\pi\mu\tilde J_\Phi$ from $\tilde A_\Phi=4\pi\mu\int G\tilde J$: differentiating under the convolution moves the operator onto the kernel, and the defining equation converts the result into the source. The convolution is therefore the whole solution of the inhomogeneous problem once the kernel is known, and the exercise's remaining work is to establish the kernel and to say which of its family is physical.

### 2. Three derivations of the same kernel

| route | key step | outcome |
| --- | --- | --- |
| radial ansatz $G_u=\frac{u(g)}{4\pi R}$ | $(\vec\nabla_\Phi g)^2=1$ kills the $\frac{d^2u}{dg^2}$ term; $2\vec\nabla_\Phi\frac1R\cdot\nabla g+\frac1R\Delta_\Phi g=0$ kills the $\frac{du}{dg}$ term; $\Delta_\Phi\frac1R=-4\pi\delta^{(3)}$ produces the source at the origin | $\Box_\Phi G_u=-u(g)\delta^{(3)}=-u(r_t^{\prime})\delta^{(3)}$ |
| light-cone delta | $\delta(\sigma)=\frac{1}{2R}\delta(r_t^{\prime}-R)$ at the future root, since $\lvert d\sigma/dr_t^{\prime}\rvert_{r_t^{\prime}=R}=2R$ | $\frac{1}{2\pi}\mathrm H_{\mathrm{hvs}}(r_t^{\prime})\delta(\sigma)=\frac{1}{4\pi R}\delta(r_t^{\prime}-R)$ |
| Fourier representation | retarded contour shifts both $\omega$-poles below the real axis; the $\omega$-integral is $\frac ck\sin(kr_t^{\prime})\mathrm H_{\mathrm{hvs}}(r_t^{\prime})$, the angular integral brings $\sin(kR)/(kR)$, and $\int_0^\infty\sin(kR)\sin(kr_t^{\prime})dk=\frac\pi2[\delta(r_t^{\prime}-R)-\delta(r_t^{\prime}+R)]$ with the past term discarded | the same $\frac{1}{4\pi R}\delta(r_t^{\prime}-R)$ |

The first cancellation is the statement that the two second-derivative terms combine because $(\vec\nabla_\Phi g)^2=1$ exactly. The second cancellation is not automatic: its vanishing is the precise statement that the single-$R$ ansatz is the right one, and a kernel of the form $f(R)/R$ with the wrong radial power, or with an extra angular factor, leaves a nonvanishing first-derivative term and fails to reproduce a point source at the origin. The Jacobian is the trap the exercise warns about — the factor $1/(2R)$ is what turns the invariant coefficient $1/(2\pi)$ into the radial coefficient $1/(4\pi R)$, and dropping it gives a wrong normalization. All three routes agree in coefficient as well as in support, and that agreement is the exercise's check on itself.

### 3. Retarded, advanced, and why the choice is physical

Repeating the derivation with $g_+=r_t^{\prime}+R$ gives $G_{\mathrm{adv}}=\frac{1}{4\pi R}\delta(r_t^{\prime}+R)$, supported on the past cone, satisfying the same $\Box_\Phi G=-\delta^{(4)}$; the Jacobian at the past root is again $2R$. Since $\Box_\Phi$ is linear, $\Box_\Phi(G_{\mathrm{ret}}-G_{\mathrm{adv}})=0$: the difference $\frac{1}{4\pi R}[\delta(r_t^{\prime}-R)-\delta(r_t^{\prime}+R)]$ is supported on both cones and solves the source-free equation, so the defining equation has an infinite family of solutions differing by homogeneous ones. The retarded kernel is selected by the causality (outgoing-radiation, Sommerfeld) condition, and the answer to "why retarded" is therefore not that the algebra forces it: the wave operator admits both kernels, and the retarded choice is a statement about which boundary condition one imposes. In contour language the retarded kernel is the prescription with both poles below the real axis, the advanced one with both above, and the Feynman choice, one pole on each side, is neither: it is the time-ordered combination, and its relation to the two is a separate article's.

### 4. The convolution gives the retarded potentials

Substituting the kernel and integrating over the emission time against the delta gives $\tilde A_\Phi(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z,r_t^{\prime})=\mu\int\frac{\tilde J_\Phi(\vec y,r_t^{\prime}-R)}{R}d^3y$ with $R=|\vec r-\vec y|$: every source contribution is evaluated at its own retarded time, so the field is assembled from the past light cone. Extracting scalar and vector parts, using $\mu c^2=1/\epsilon$, gives $\xi_{\mathrm{scp}}=\frac{1}{\epsilon}\int\frac{\rho_{\mathrm{ret}}}{R}d^3y$ and $\vec A=\mu\int\frac{\vec J_{\mathrm{ret}}}{R}d^3y$. The Lorenz condition is automatic: $S=\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde A_\Phi)=\frac1c\partial\xi_{\mathrm{scp}}/\partial r_t^{\prime}+\operatorname{div}\vec A$ satisfies $\Box_\Phi S=-\mu(c\partial\rho/\partial r_t^{\prime}+\operatorname{div}\vec J)=0$ by charge conservation, so $S$ solves the homogeneous wave equation, and the retarded solution vanishing at infinity is $S=0$.

### 5. The static limit is the check

For time-independent sources the retarded potentials reduce to the frozen-source integrals with the Newton kernel $1/(4\pi R)$ in place of $\frac{\delta(r_t^{\prime}-R)}{4\pi R}$, and $\Box_\Phi\to\Delta_\Phi$. Then $\Delta_\Phi\xi_{\mathrm{scp}}=-4\pi\rho/\epsilon$ and $\Delta_\Phi\vec A=-4\pi\mu\vec J$, and for a point charge $\xi_{\mathrm{scp}}=\frac{q}{\epsilon R}$ and $\vec E=-\vec\nabla_\Phi\xi_{\mathrm{scp}}=\frac{q\vec u_R}{\epsilon R^2}$, so $\tilde F=i\vec E=\frac{iq\vec u_R}{\epsilon R^2}$ — exactly the parent's static field — while $\vec B=\vec\nabla_\Phi\times\vec A=\mu\int\frac{\vec J(\vec y)\times\vec u_R}{R^2}d^3y$, the Biot–Savart law with $\vec u_R$ pointing from source to field point. These are the independent checks: the light-cone construction reduces to the known static results.

### 6. What the exercise closes, and what it leaves

It closes the parent's main gap — the construction and verification of the kernel — but four points are left open. The kernel was stated, not derived, in the parent and its radiation companion; the parent's first-order biquaternion-valued kernel for $\tilde\nabla_\Phi$ is unverified; the retarded choice is a boundary condition rather than an algebraic consequence; and the kernel is that of a constant, non-dispersive medium, since in a dispersive medium the operator is not local in time. The equivalence of the first- and second-order formulations is inherited, not re-derived.

## What the Article Does Not Claim

- It does not verify the parent's first-order biquaternion Green's function.
- It does not select the retarded kernel from the algebra.
- It does not settle the kernel in a dispersive or spatially varying medium.
- It does not re-derive the equivalence of the first- and second-order formulations.

## Five-Sentence Summary

1. The biquaternionic operator is hyperbolic, $\Box_\Phi=\Delta_\Phi-\partial^2/\partial{r_t^{\prime}}^2$, and its Green's function is defined by $\Box_\Phi G=-\delta^{(4)}$.
2. The retarded kernel $\frac{1}{4\pi R}\delta(r_t^{\prime}-R)$ follows from a radial ansatz with two cancellations, from the light-cone delta's Jacobian $1/(2R)$, and from the retarded Fourier contour.
3. The advanced kernel solves the same equation, their difference is homogeneous, and causality alone selects the retarded one.
4. Convolution yields the retarded potentials, whose Lorenz condition holds automatically by charge conservation.
5. The static limit reproduces Coulomb's and Biot–Savart's laws, and the exercise leaves open the first-order kernel, the dispersive case and the boundary-condition status of the retarded choice.

## One-Sentence Version

The retarded Green's function $\frac{1}{4\pi R}\delta(r_t^{\prime}-R)$ of the biquaternionic wave operator, derived consistently by a radial ansatz, a light-cone Jacobian and a Fourier contour, convolves into the retarded potentials, while the retarded choice itself is a causality condition rather than an algebraic necessity.

## What This Simplification Omits

- The detailed chain-rule expansion of the ansatz, the full Fourier inversion algebra and contour discussion, the second retarded-time Jacobian remark, the sixth further problem on the chiral kernel, and the summary, notation table and further reading.

Kept: the claim; the symbol list; the hyperbolic reduction and the distributional definition; the three-row derivation table with both cancellations, the Jacobian trap and the Fourier integral; the advanced kernel, the homogeneous difference and the boundary-condition reading; the convolution, both potentials and the automatic Lorenz condition; the static limit with Coulomb and Biot–Savart; and the five open points.
