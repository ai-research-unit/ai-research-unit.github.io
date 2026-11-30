# __The Path Integral and the Dirac Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-dirac-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Because the square of the biquaternionic Dirac operator is the central d'Alembertian, the Dirac propagator of the chiral pair is the scalar Klein–Gordon propagator acted on by the first-order operator, and on the worldline the spin is the path-ordered product of pairs of Grassmann variables whose even products close on the biquaternion algebra — so the Dirac path integral is the scalar path integral multiplied by an algebra-valued spin factor, and the square does not remove the spin.

**Symbols:** $\nu_m=mc/h$; the pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$; $\tilde\Upsilon_\Phi$ the wave-number element with $N=-p_0^2+p_1^2+p_2^2+p_3^2$ the interval; $\theta_{\mathrm{pwp}}=2\pi p\cdot x/h$ the plane-wave angle; $\Box_\Phi$ the d'Alembertian; $\mathcal S_L$, $\mathcal S_R$ the two components of the pair's Green kernel; $\mathcal G_F$ the scalar Feynman propagator; $T$ the proper time and $\tau$ the worldline parameter; $e(\tau)$ the einbein; $\tilde\Xi_\imath(\tau)$ the odd (Grassmann) worldline variable; $\mathcal F[x]$ the spin factor; $\mathcal P$ path ordering; $\tilde\Sigma_{\Psi,\imath\jmath}$ the six Lorentz generators; $F_{\imath\jmath}$ the field strength.

## The Load-Bearing Ideas

### 1. The propagator is the scalar kernel acted on by the first-order operator

The two symbols act on a plane wave by left multiplication, $\tilde\nabla_\Phi e^{-i\theta_{\mathrm{pwp}}}=2\pi i\tilde\Upsilon_\Phi e^{-i\theta_{\mathrm{pwp}}}$ and $(\tilde\nabla_\Phi)^{\natural}e^{-i\theta_{\mathrm{pwp}}}=2\pi i\tilde\Upsilon_\Phi^{\natural}e^{-i\theta_{\mathrm{pwp}}}$, with $2\pi i\tilde\Upsilon_\Phi\,2\pi i\tilde\Upsilon_\Phi^{\natural}=-\langle\tilde\Upsilon_\Phi\rangle_\natural=-(2\pi)^2N/h^2$ — two factors of $i$ multiply to $-1$ and the norm is $N$, so the product of the two symbols is the mass-shell scalar itself, in either order because the norm is central.

With $\mathcal G_F$ the scalar propagator obeying $(\Box_\Phi-4\pi^2\nu_m^2)\mathcal G_F=i\delta^{(4)}$ and carrying the same $i$ as $\mathcal S$, the pair's kernel is the scalar kernel acted on by the first-order operator: $\mathcal S_L=(\tilde\nabla_\Phi+2\pi\nu_m)\mathcal G_F$ and $\mathcal S_R=((\tilde\nabla_\Phi)^{\natural}+2\pi\nu_m)\mathcal G_F$ — the two kernels differ by the first-order operator alone. The two factors of $i$ do different work and neither is redundant: the $i$ of the numerator is the Green's-function normalisation fixed by the right-hand side, and the $i$ inside each symbol fixes the sign of the squared operator. The source equations are $\tilde\nabla_\Phi\mathcal S_R-2\pi\nu_m\mathcal S_L=i\delta^{(4)}(\tilde R_\Phi-\tilde R_{\Phi,2})$ and $(\tilde\nabla_\Phi)^{\natural}\mathcal S_L-2\pi\nu_m\mathcal S_R=i\delta^{(4)}(\tilde R_\Phi-\tilde R_{\Phi,2})$, each term carrying the dimension of a wave number so the terms add without a mismatch.

### 2. The free kernel and the proper-time method

The proper-time kernel is $\mathcal G_F(x,x_2)=\int_0^\infty dT\int\frac{d^4p}{h^4}\exp(iT(-(N+m^2c^2)+i\epsilon)\frac{2\pi}{h})\exp(-i(p\cdot(x-x_2))\frac{2\pi}{h})$, the $i\epsilon$ making the $T$-integral converge at large $T$, and the $p$-integral is a Gaussian: completing the square in each of the four components gives $\mathcal G_F(x,x_2)=\int_0^\infty dT\,\mathcal N(T)\exp(-\frac{i}{h}[\frac{(x-x_2)^2}{4T}+h^2\nu_m^2T])$ with $\mathcal N(T)\propto T^{-2}$ the standard Gaussian normalisation, whose precise constant depends on the measure convention and is not needed.

Three features carry the physics: $T$ is the Schwinger parameter and the exponent is the classical action of a relativistic free particle, $\frac{(x-x_2)^2}{4T}$ the kinetic term and $h^2\nu_m^2T=m^2c^2T$ the mass term, both in units of action; the mass is a constant in the exponent, there being no spin and no algebra-valued weight, so $\mathcal G_F$ is a scalar; and the first-order structure enters only through the differential prefactor — the spin is invisible until $(\tilde\nabla_\Phi+2\pi\nu_m)$ is applied.

### 3. The spinning worldline and the spin factor

The worldline that generates the Dirac propagator carries an odd degree of freedom at each point, with action $S[x,\tilde\Xi]=\int_0^T d\tau[\frac14\sum_\imath\frac{dR_\imath}{d\tau}\frac{dR_\imath}{d\tau}+\frac{i}{2}\sum_\imath\tilde\Xi_\imath\frac{d\tilde\Xi_\imath}{d\tau}-4\pi^2\nu_m^2]$, both quadratic terms read on the same four slots and carrying the same signs. The odd pair is fixed by $\tilde\Xi_\imath\tilde\Xi_\jmath+\tilde\Xi_\jmath\tilde\Xi_\imath=-\frac12\varepsilon_\imath\delta_{\imath\jmath}e_t$, with the unit $e_t$ of the algebra in place of the identity of the older display, and this is the whole of their definition.

A single odd variable is not an element of $\mathbb B$: the algebra has no odd part, and every element commutes with the central coefficients; products of an even number of odd variables are even and close on the algebra. The integral over the odd variables is the spin factor multiplying the scalar measure, $\mathcal S(x,x_2)=\int_0^\infty dT\int\mathcal Dx\,\mathcal F[x]\exp(i\theta_{\mathrm{act}})$ with $\mathcal F[x]=\int_{\text{b.c.}}\mathcal D\tilde\Xi\exp(-\frac12\int_0^T d\tau\sum_\imath\tilde\Xi_\imath\frac{d\tilde\Xi_\imath}{d\tau})$ — the exponent carries no $i$, because the action contributes $\frac{i}{2}\sum\tilde\Xi\dot{\tilde\Xi}$ and $i\cdot i=-1$. Order by order $\mathcal F[x]$ is a sum of elements: the unit, then products of two units, then of four; the spin factor is the path-ordered product of the elements at the successive points.

### 4. The spin factor in a background field

Minimal coupling adds $\sum_\imath qA_\imath(x)\frac{dx_\imath}{d\tau}$ to the worldline action and leaves the odd kinetic term unchanged; the coupling is through the pair of two units, contracted with the field strength, with the six generators $\tilde\Sigma_{\Psi,0k}=i\vec e_\imath$, $\tilde\Sigma_{\Psi,jk}=\vec e_j\vec e_\imath$, $\tilde\Sigma_{\Psi,\jmath\imath}=-\tilde\Sigma_{\Psi,\imath\jmath}$.

The six elements are two triples and not six directions: a boost and a rotation sharing a direction differ by one factor of $i$, since $\vec e_x\vec e_y$ and $i\vec e_z$ are the same direction. The integral gives the path-ordered exponential $\mathcal F[x]=\mathcal P\exp(-\frac{i}{2}\int_0^T d\tau\sum_{\imath\neq\jmath}\tilde\Sigma_{\Psi,\imath\jmath}F_{\imath\jmath}(x(\tau)))$ for the open worldline, and the traced weight $\mathcal F_{\mathrm{loop}}[x]=\mathrm{Tr}\,\mathcal P\exp(-\frac{i}{2}\int_0^T d\tau\sum_{\imath\neq\jmath}\tilde\Sigma_{\Psi,\imath\jmath}F_{\imath\jmath}(x(\tau)))$ for the closed loop — closing the worldline turns the weight into a trace, the antiperiodic case of the odd integral, as every fermionic trace requires. The trace is four times the scalar part of the element: the unit contributes four and each vector unit zero. Path ordering is required in both cases because the elements at different times do not commute.

### 5. Feynman's checkerboard is the chiral pair on a lattice

Feynman's checkerboard (1949) moves the particle at the speed of light along the two null directions of two-dimensional spacetime; in 1+1 dimensions the field's two parts are exactly the amplitudes for the two directions of motion.

| amplitude | corners | weight in $m$ | continuum role |
|---|---|---|---|
| $G_{\mathrm{ctp},++}$, $G_{\mathrm{ctp},--}$ | even number | $m^0$ | free propagation of one component |
| $G_{\mathrm{ctp},+-}$, $G_{\mathrm{ctp},-+}$ | odd number | $m^1$ | mass insertion between the two components |

The recurrences $A_+(r_x,r_t^{\prime}+\epsilon)=A_+(r_x-\epsilon,r_t^{\prime})+\frac{i\epsilon2\pi\nu_m}{c}A_-(r_x-\epsilon,r_t^{\prime})$ and $A_-(r_x,r_t^{\prime}+\epsilon)=A_-(r_x+\epsilon,r_t^{\prime})+\frac{i\epsilon2\pi\nu_m}{c}A_+(r_x+\epsilon,r_t^{\prime})$ show the structure by inspection: free propagation is diagonal and the corner is the off-diagonal mass insertion. Taylor-expanding and taking $\epsilon\to0$ with the lightlike constraint $|dr_x/dr_t^{\prime}|=1$ gives $\frac{\partial A_+}{\partial r_t^{\prime}}=-\frac{\partial A_+}{\partial r_x}+2\pi\nu_miA_-$ and $\frac{\partial A_-}{\partial r_t^{\prime}}=+\frac{\partial A_-}{\partial r_x}+2\pi\nu_miA_+$, the two-part Dirac equation in 1+1 dimensions, with the corner weight becoming the mass term. In 1+1 dimensions the two retained units are $e_t$ and $\vec e_x$, and their products close on themselves: the two components of the pair are the two directions of the lattice.

### 6. Composition, the measure, and what the square does not do

Composition belongs to the proper-time kernel, not to $\mathcal S$: for $K_T$ the kernel of $\exp(iT(\Box_\Phi-4\pi^2\nu_m^2))$, $\int d^4y\,K_{T_1}(x,y)K_{T_2}(y,x_2)=K_{T_1+T_2}(x,x_2)$, a sum over paths being a sum over intermediate points, while $\mathcal S$ is the transform $\int_0^\infty dT$ of the family and the law stops there. The propagator equation gives $(\Box_\Phi-4\pi^2\nu_m^2)\mathcal S_L=(\tilde\nabla_\Phi+2\pi\nu_m)i\delta^{(4)}$ and the conjugate line for $\mathcal S_R$, so each component composed with the conjugate of the other obeys the Klein–Gordon equation with the spin structure carried entirely by the source.

The measure: the worldline action with the einbein, $S[x,e]=\int_0^1 d\tau[\frac{1}{4e(\tau)}\sum_\imath\frac{dR_\imath}{d\tau}\frac{dR_\imath}{d\tau}-\frac{h^2}{4\pi^2}e(\tau)4\pi^2\nu_m^2]$, depends on the worldline only through its image, and integrating $e$ gives $S=\frac{1}{4T}\int_0^1\sum_\imath\frac{dR_\imath}{d\tau}\frac{dR_\imath}{d\tau}d\tau-h^2\nu_m^2T$ with $T$ the total proper time; the einbein is a central scalar, commuting with the odd variables and carrying no odd degree of freedom. What the square does not do: it does not remove the spin — the squared propagator is an element and not a scalar, so the spin survives in the algebra-valued weight even though its differential operator is scalar.

On the worldline the pair is one statement: the two gradients act on the two parts, the material trajectory is common to both, and the mass is the off-diagonal corner that turns one into the other. What is standard and cited: the Feynman propagator, the proper-time representation, the supersymmetric worldline action, the spin factor and the checkerboard limit. What the algebra adds: the spin variable's pairs are elements, the even products of odd variables spanning the biquaternion algebra; the Dirac propagator is the Dirac operator applied to the scalar propagator, by the Dirac square; and the checkerboard is the chiral pair on a lattice, its two directions the two components and its corners the mass insertions joining them. The Pauli and gamma formulation is legacy: the gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb C)=M_4(\mathbb C)$, not a different algebra.

## Five-Sentence Summary

1. The pair's two symbols multiply to the mass-shell scalar, so the Dirac propagator is the scalar Klein–Gordon propagator acted on by the first-order operator.
2. The free scalar kernel is the proper-time integral of the classical action with the mass a constant in the exponent, and the spin appears only when the first-order prefactor is applied.
3. The spinning worldline adds odd variables whose pairs are algebra elements, and their integral is the algebra-valued spin factor multiplying the scalar measure.
4. In a background field the spin factor is the path-ordered exponential of the six Lorentz generators contracted with the field strength, traced on a closed worldline.
5. Feynman's checkerboard is the chiral pair on a lattice, and the square of the first-order operator does not remove the spin because the squared propagator remains an element.

## One-Sentence Version

The biquaternion Dirac path integral is the scalar proper-time path integral multiplied by an algebra-valued spin factor built from pairs of odd worldline variables, and the Dirac propagator is the first-order operator applied to the scalar kernel precisely because the operator's square is the central d'Alembertian.

## What This Simplification Omits

- The derivation of the free-kernel Gaussian integral, the full background-field computation and its magnetic-moment consequence, the consistency check with the Klein–Gordon article, the summary, the notation table, the further reading and the legacy gamma discussion.

Kept: the claim; the symbol list; both plane-wave symbol identities and the product to $-(2\pi)^2N/h^2$; the two-source equations with the $\delta^{(4)}$; the role of the two factors of $i$; the boxed relation of $\mathcal S_L$, $\mathcal S_R$ to $\mathcal G_F$; the proper-time integral with the $i\epsilon$ and the completed-square kernel with $\mathcal N(T)\propto T^{-2}$; the three features of the free kernel; the worldline action and odd-pair anticommutator with $-\frac12\varepsilon_\imath\delta_{\imath\jmath}e_t$; the even-products closure and the absence of an odd part in the algebra; the boxed spin factor with its $i$-free exponent and the $i\cdot i=-1$ reason; the order-by-order element sum; the minimal-coupling term and six generators with their two-triple reading; both path-ordered exponentials and the trace; the trace value four; the path-ordering reason; the checkerboard table and the 1949 date; both recurrences and the continuum pair with the lightlike constraint; the 1+1 unit reduction; the composition law and its stopping point; the Klein–Gordon equations with the first-order source; the einbein action and its gauge-fixed form with the central-scalar reading; the no-spin-removal caveat; the chiral-pair worldline reading; the standard-versus-algebra ledger; and the legacy status of the gamma frame.
