# __The Fujikawa Method and the Path-Integral Anomaly in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-fujikawa-method-and-the-path-integral-anomaly-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The axial anomaly is a property of the measure: the chiral rotation $\tilde{\Xi}\mapsto\tilde{\Xi}e^{\alpha\omega}$ is a symmetry of the massless action but not of the integration variables, its Jacobian is a regulated determinant whose finite remnant is $A(x)=-\frac{\varkappa^2}{2\pi^2}I_2$, and because the four-index symbol is not an algebra trace but vanishes for every element, the coefficient is transcribed from the standard fermion module rather than computed from the algebra.

**Symbols:** $\tilde{\Xi}$ the field; $\omega=-\vec e_z$ the pseudoscalar, with $\omega^2=-e_t$ and $e^{\alpha\omega}=\cos\alpha\,\mathbb{1}+\sin\alpha\,\omega$; $\alpha(x)$ a real scalar function; $\rho_\omega$ right multiplication by $\omega$ and $\ell_h$ left multiplication by $h$; $\mathcal{H}=-(\tilde{D}\tilde{D}^{\natural})_E$ the regulator; $M$ the cutoff; $\nu_m$ the mass wave number; $I_2=\vec E\cdot\vec B$; $\varkappa$ the charge; $\tilde\Upsilon_\Phi$ the symbol of the gradient.

## The Load-Bearing Ideas

### 1. The derivation has two facts and one regularisation

A symmetry of the action: a global right rotation $\tilde{\Xi}\mapsto\tilde{\Xi}e^{\alpha\omega}$ leaves $\tilde{\nabla}_\Phi\tilde{\Xi}=0$ invariant exactly, because left and right multiplications commute — $\tilde{\nabla}_\Phi(\tilde{\Xi}e^{\alpha\omega})=(\tilde{\nabla}_\Phi\tilde{\Xi})e^{\alpha\omega}$ — and because the exponent is the pseudoscalar, the two values of the field are multiplied by opposite phases, so the rotation is axial and not a phase.

A transformation of the measure: the same rotation is a change of the integration variables, and the measure $\mathcal{D}\tilde{\Xi}\,\mathcal{D}\tilde{\Xi}^{\dagger}$ picks up the inverse determinant of the rotation. A regularisation: that determinant is an infinite product of eigenvalues, regulated by the heat-kernel factor $\exp(-\mathcal{H}/M^2)$ and evaluated as $M\to\infty$, and the finite remnant is the anomaly.

The rotation acts on the right and only there: a local transformation of the compact factor is a left multiplication by a rotor $L_{\tilde{U}}$, and the two sides are independent. And the double cover is where the sign of the Jacobian lives: a rotation by $\alpha$ and by $\alpha+2\pi$ are the same field configuration but not the same path in the group.

### 2. The classical statement, and the two currents

The mass term is not invariant: $\tilde{\Xi}_2^{\dagger}\nu_m\tilde{\Xi}_2=\nu_m\tilde{\Xi}^{\dagger}\tilde{\Xi}(\cos2\alpha\,\mathbb{1}+\sin2\alpha\,\omega)$, with the angle doubling from $e^{2\alpha\omega}$ — the classical explicit breaking. Classically the massless action is invariant, and Noether gives the axial current $j_{5\imath}=\tilde{\Xi}^{\dagger}\omega\vec e_{\imath}\tilde{\Xi}$ with $\langle\tilde{\nabla}_\Phi,\tilde{J}_{\Phi,5}\rangle_\natural=0$ on shell; the vector current is the same bilinear without the pseudoscalar, $j_{\imath}=\tilde{\Xi}^{\dagger}\vec e_{\imath}\tilde{\Xi}$, and the two rotate into one another as a two-vector.

The question is then exact: a change of variables multiplies the measure by the Jacobian whatever the integrand, so a symmetry of the action is a symmetry of the integral only if that determinant is one.

### 3. The Jacobian and the regulated trace

Writing the rotation as $\tilde{\Xi}_2=\tilde{\Xi}e^{\alpha\omega}$ with $U=e^{\alpha\omega}$, the measure transforms as $\mathcal{D}\tilde{\Xi}_2\mathcal{D}\tilde{\Xi}_2^{\dagger}=(\det U)^{-2}\mathcal{D}\tilde{\Xi}\mathcal{D}\tilde{\Xi}^{\dagger}$, and the regulated logarithm is $\ln\det U=i\,\mathrm{tr}(\alpha\omega)_{\mathrm{reg}}=i\int d^4r\,\alpha(x)\,\mathrm{tr}[\rho_\omega e^{-\mathcal{H}/M^2}]_x$. The subscript on $\rho$ is load-bearing: the rotation multiplies on the right, so the insertion is the right multiplication, while the heat kernel is a left action since $\mathcal{H}$ is built from $\tilde{D}$ and its conjugate.

Hence $(\det U)^{-2}=\exp(-i\theta_{\mathrm{anm}})$ with $\theta_{\mathrm{anm}}=2\int d^4r\,\alpha(x)a(x)$ and $a(x)=\lim_{M\to\infty}\mathrm{tr}[\rho_\omega e^{-\mathcal{H}/M^2}]_x$; the factor $2$ is the two determinants, one for $\tilde{\Xi}$ and one for $\tilde{\Xi}^{\dagger}$.

The regulator is the d'Alembertian with the connection included, $\mathcal{H}=-(\tilde{D}\tilde{D}^{\natural})_E$, whose scalar part is $-\Box_\Phi$ and whose remainder is a bivector from $[D_{\imath},D_{\jmath}]=i\varkappa F_{\imath\jmath}$; the subscript $E$ is the continuation on which $\mathcal{H}$ has no negative eigenvalue and the exponential converges — a computational device and not a second physics.

### 4. The symbol is not an algebra trace, and that is a theorem

For every element $h$ of the algebra, $\mathrm{tr}(\ell_h\rho_\omega)=0$ — the composite of one left and one right multiplication with the chirality operator on the right vanishes identically over the four complex coefficients.

The side decides the value: $\mathrm{tr}(\ell_\omega\ell_h)=\mathrm{tr}(\ell_{\omega h})=4\,\mathrm{Sc}(\omega h)$, which is zero only when $\omega h$ has no scalar part; at $h=\vec e_z$ the product is $\omega\vec e_z=e_t$ and the trace is $4$. Recomputed, the right-inserted trace is exactly $0$ for $h$ equal to $e_t$, $\vec e_x$, $\vec e_y$ or $\vec e_z$, and the left-inserted one is $0$ at the first three and $4$ at the fourth. All $24$ orders of the four distinct units give exactly $0$; the products of one, two and three units give exactly $0$; the four basis elements give exactly $0$.

Why: the four-index symbol is antisymmetric in four indices and needs four independent directions a trace can see, but in the algebra the product of four distinct units is $\pm e_t$ or $\pm\vec e_{\imath}$ and never a multiple of the four-index object. What follows: the coefficient is *transcribed*, not computed from an algebra trace — the regulated trace in the four-dimensional fermion module is $a(x)=-\frac{\varkappa^2}{32\pi^2}\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$, quoted from the literature, the minus being the orientation bookkeeping of the all-low-index symbol.

### 5. The symbol, the cone and the null bivectors

Replacing each derivative by $ik_{\Phi,\imath}$ gives the symbol $-2\pi i\tilde\Upsilon_\Phi=2\pi\nu_t'-2\pi i\vec\nu_\Phi$, whose biquaternion norm is $(-2\pi i\tilde\Upsilon_\Phi)^{\natural}(-2\pi i\tilde\Upsilon_\Phi)=4\pi^2\nu_t'^2-|2\pi\vec\nu_\Phi|^2$ — recomputed as $3$ at $k=(2,1,0,0)$ and $0$ at $k=(1,1,0,0)$, matching $\nu_t'^2-|\vec\nu_\Phi|^2$ in both cases.

Left multiplication by the symbol has determinant $\det\ell_{-2\pi i\tilde\Upsilon_\Phi}=(4\pi^2\nu_t'^2-|2\pi\vec\nu_\Phi|^2)^2$, recomputed as $9$ at $k=(2,1,0,0)$; it is singular exactly on the N-null cone, where its rank is two — rank $2$ at $k=(1,1,0,0)$, $(1,0,1,0)$, $(1,0,0,1)$ and $(3,1,2,2)$, and rank $4$ off the cone.

On the six bivectors the null symbol has rank $4$ and kernel $2$, and $f^2=0$ on the whole kernel — recomputed with $|f^2|$ between $2.2\times10^{-16}$ and $3.3\times10^{-16}$ for four of the five null wave vectors and $1.5\times10^{-14}$ and $2.8\times10^{-16}$ for $k=(1,0.6,0.8,0)$, against an empty kernel at the off-cone control $k=(2,1,0,0)$. A bivector whose square vanishes is a radiation field, for $\tilde{F}=i\sqrt{\epsilon}\vec E-\sqrt{\mu}\vec H$ squares to $-\mu(|\vec H|^2-\epsilon|\vec E|^2)+2i\sqrt{\epsilon\mu}\vec E\cdot\vec H$, which vanishes exactly when the fields are orthogonal and equal.

### 6. The coefficient, the index, and what the framework supplies

The coefficient factorises as the triangle coefficient did: the contraction $\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=+8\vec E\cdot\vec B$ and the field-strength product, so

$$
A(x)=-\frac{\varkappa^2}{16\pi^2}\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=-\frac{\varkappa^2}{2\pi^2}\vec E\cdot\vec B=-\frac{\varkappa^2}{2\pi^2}I_2 ,
$$

a constant times the framework's second invariant of $\tilde{F}=i\vec E-\vec B$.

Where $1/16\pi^2$ comes from: the free coincidence kernel is $\langle r_x|e^{-\partial^2/M^2}|r_x\rangle=\int d^4p_E\,e^{-4\pi^{2}p_E^{2}/M^{2}}=\frac{M^4}{16\pi^2}$, and with $\frac{1}{2!M^4}$ for the two insertions the two combine to $\tfrac12\cdot M^{-4}\cdot M^4/16\pi^2=1/32\pi^2$; two insertions bring four units, whose trace in the standard four-component module is the four-index contraction, with $V^2$ carrying $(-\frac{i\varkappa}{2})^2=-\frac{\varkappa^2}{4}$.

The integrated form is topological: $\int d^4r\,\langle\tilde{\nabla}_\Phi,\tilde{J}_{\Phi,5}\rangle_\natural=\int d^4r\,A(r_x)=-\frac{\varkappa^2}{16\pi^2}\int\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=-2(n_L-n_R)$ — twice the index, the minus again the orientation bookkeeping, and the factor two the same two determinants. For one invertible-element instanton the index is one per flavour. One-loop exactness is transparent here: the Jacobian is a one-loop determinant computed at the Gaussian level, and there is no higher loop in which to correct it; regulator independence follows because two invariant regulators differ by a local counterterm and a local counterterm cannot reproduce the anomaly.

The two rotations compared: the vector rotation $\tilde{\Xi}\mapsto e^{i\theta_{\mathrm{axi}}}\tilde{\Xi}$ is multiplication by a central element and preserves the measure; the axial one does not. Supplied by the algebra: the equations, the pseudoscalar, the two values as eigenspaces of right multiplication by $\vec e_z$, the symbol and its norm, and the rank-and-kernel structure on the bivectors — with $\tilde{\nabla}_\Phi(\tilde{\nabla}_\Phi)^{\natural}=\Box_\Phi$ recomputed with residual $3\times10^{-6}$. Not supplied, and proved absent: the four-index symbol as an algebra trace. Not supplied: the functional measure itself — the algebra gives the operator whose determinant is taken, not the space of fields — and the index theorem and $\theta_{\mathrm{vac}}$ belong to the general connection apparatus.

## Five-Sentence Summary

1. The chiral rotation is a symmetry of the massless action but not of the measure, so the anomaly is the Jacobian of a change of variables, regulated by a heat kernel.
2. The regulated trace gives the density $a(x)=-\frac{\varkappa^2}{32\pi^2}\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$, and with the $+8\vec E\cdot\vec B$ contraction the anomaly density is $-\frac{\varkappa^2}{2\pi^2}I_2$.
3. The four-index symbol cannot be an algebra trace, because $\mathrm{tr}(\ell_h\rho_\omega)=0$ identically while the left-inserted version gives $4\,\mathrm{Sc}(\omega h)$, so the coefficient is transcribed from the standard fermion module.
4. The symbol's own algebra is exact and recomputed: norm $3$ and determinant $9$ off the cone, rank $2$ with a two-dimensional null-bivector kernel on it, with $f^2=0$ to between $10^{-16}$ and $10^{-14}$.
5. The integrated anomaly is minus twice the index, one-loop exact because the Jacobian is a Gaussian determinant, and the framework supplies the operator but not the measure.

## One-Sentence Version

The Fujikawa derivation reads the axial anomaly as the Jacobian of a chiral rotation of the measure, gives the density $-\frac{\varkappa^2}{2\pi^2}I_2$ and twice the index when integrated, and in this framework it also proves that the four-index symbol is not an algebra trace — $\mathrm{tr}(\ell_h\rho_\omega)=0$ for every element — leaving the coefficient transcribed and the measure supplied elsewhere.

## What This Simplification Omits

- The introduction's division into supplied, translated, transcribed, not-supplied and gap items, the frame and notation preamble, the companion-article list, the full derivation of the rotational covariance of the current bilinear at $\alpha=0.41$, the regulator-independence argument in full, the comparison with the diagrammatic derivation, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the three-part structure with both invariance statements and the double-cover remark; the rotation's right-sidedness; the mass-term expansion with the doubled angle; both currents and the Ward identity; the Jacobian, the two determinants and the factor $2$; the side-dependence of the insertion; the regulator and its Euclidean continuation; the trace theorem with the $4\,\mathrm{Sc}(\omega h)$ counter-computation and the $24$-order check; the reason the symbol is absent and the transcribed coefficient; the symbol, its norm values and determinant; the rank-and-kernel table's numbers and the radiation-field reading; the $+8\vec E\cdot\vec B$ contraction and the boxed density; the $1/16\pi^2$ derivation with $1/32\pi^2$; the integrated $-2(n_L-n_R)$ with the instanton case; one-loop exactness and regulator independence; the two rotations compared; and the supplied/not-supplied/outside ledger.
