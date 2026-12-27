# __The Kerr–Schild Sub-class and the Vacuum Wave (simplified)__

----> <a href="../articles_physics/the-kerr-schild-sub-class-and-the-vacuum-wave.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Kerr–Schild family $g_{\imath\jmath}=\delta_{\imath\jmath}+2h\ell_{\imath}\ell_{\jmath}$ with $\sum_{\imath}\ell_{\imath}^{2}=0$ is the orbit of the flat form under a shear along a null direction, whose generator $N$ is square-zero because the null direction is a zero divisor; that one vanishing produces, in four places, the properties usually listed separately — affineness in $h$, unimodularity, the closed-form inverse, and the fixed null direction — and with $\ell$ constant and $h$ harmonic it yields a vacuum gravitational wave that the local-scale route provably cannot produce.

**Symbols:** $g_{\imath\jmath}$ the metric, $\delta_{\imath\jmath}$ the flat (unit) form in the coordinates $Q_{\imath}$ with $Q_t=iq'_t$ and $Q_{\imath}=q_{\imath}$, $h$ a scalar function, $\ell_{\imath}$ a null covector with $\sum_{\imath}\ell_{\imath}^{2}=0$; $e_{\imath}=e_t,\vec e_x,\vec e_y,\vec e_z$ the algebra units with $\vec e_{\imath}^{2}=-e_t$, $\mathbb B_\Phi$ the material sector, $\langle\cdot,\cdot\rangle_{\natural}$ the bilinear form, $\langle\cdot\rangle_{\natural}$ the norm; $\tilde{\mathcal L}_{\Phi,\mathrm{null}}=\sum_{\imath}\ell_{\imath} e_{\imath}$ the N-null element with $\langle\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}=0$; $N$ the square-zero operator it defines, $T=\exp(hN)$ the shear, $X$ a test element; $u,v,x,y$ the null coordinates, $\mathrm{Ric}_{\imath\jmath}$ the Ricci tensor, $\nu_t$ and $k_3$ wave-vector components, $\nu_{\Phi k}$ real spatial components.

## The Load-Bearing Ideas

### 1. The N-null element and its square-zero operator

The null covector is exactly the element of vanishing norm, $\tilde{\mathcal L}_{\Phi,\mathrm{null}}=\sum_{\imath}\ell_{\imath} e_{\imath}$ with $\langle e_{\imath},\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}=\ell_{\imath}$ and $\langle\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}=\sum_{\imath}\ell_{\imath}^{2}=0$; the vanishing of the norm is the corpus's own criterion for a zero divisor, and the light cone is the zero-divisor cone. What the Kerr–Schild form uses is not the element but the operator it defines, $N_{\tilde{\mathcal L}_{\Phi,\mathrm{null}}}(X)=\tilde{\mathcal L}_{\Phi,\mathrm{null}}\langle X,\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}$, a real-linear map of $\mathbb B_\Phi$ into itself since the scalar $\langle X,\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}$ is real on $\mathbb B_\Phi$. Its square vanishes, $N^{2}(X)=\tilde{\mathcal L}_{\Phi,\mathrm{null}}\langle X,\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}\langle\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}=0$, and the only step worth naming is the one that makes it vanish: the inner product is a scalar, hence central, so it passes through $\tilde{\mathcal L}_{\Phi,\mathrm{null}}$ and leaves the norm behind. The distinction from left multiplication must be kept: left multiplication by an element of $\mathbb B_\Phi$ is never square-zero unless the element is $0$.

### 2. The frame, and four properties that are one

The shear is the exponential of the square-zero operator, $T=\exp(hN)=\mathrm{id}+hN$, the series terminating at the linear term; on the rigid frame $Te_{\imath}=e_{\imath}+h\ell_{\imath}\tilde{\mathcal L}_{\Phi,\mathrm{null}}$, and the Gram matrix is $\langle Te_{\imath},Te_{\jmath}\rangle_{\natural}=\delta_{\imath\jmath}+2h\ell_{\imath}\ell_{\jmath}+h^{2}\ell_{\imath}\ell_{\jmath}\langle\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}=\delta_{\imath\jmath}+2h\ell_{\imath}\ell_{\jmath}$, the two cross terms being the same term twice and the quadratic term dying with the null condition. The four properties usually listed for the class are this single vanishing $N^{2}=0$ read in four places: the deformation is affine in $h$, since the quadratic term vanishes with the null condition, so the family is a straight line through the flat form; the metric is unimodular, since $T$ is unipotent, $\det T=\exp(h\,\mathrm{tr}\,N)=1$, hence $\det g=(\det T)^{2}\det\delta=\det\delta=1$ in the $Q_{\imath}$ components; the inverse is the flat inverse with the correction's sign reversed, since $T^{-1}=\exp(-hN)=\mathrm{id}-hN$ gives $\delta_{\imath\jmath}-2h\ell_{\imath}\ell_{\jmath}$; and the direction is fixed and stays null, since $N\tilde{\mathcal L}_{\Phi,\mathrm{null}}=\tilde{\mathcal L}_{\Phi,\mathrm{null}}\langle\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}=0$. All four were recomputed on a hundred random null directions with four random values of $h$ each.

### 3. What the shear leaves alone

Since $N$ has rank one, its kernel is the hyperplane orthogonal to $\tilde{\mathcal L}_{\Phi,\mathrm{null}}$, $\ker N=\{X\in\mathbb B_\Phi:\langle X,\tilde{\mathcal L}_{\Phi,\mathrm{null}}\rangle_{\natural}=0\}=\tilde{\mathcal L}_{\Phi,\mathrm{null}}^{\perp}$, so $T$ fixes that hyperplane pointwise and shears only along the one remaining direction. In the real slice, where $h$ and the three spatial $\nu_{\Phi k}$ are real and $\nu_t$ is imaginary, the statement has its real reading; complexified, the statement is sharper, and the complexification is the algebra's own, since $\mathbb B_\Phi$ is a real four-plane whose elements are $\sum_{\imath} Q_{\imath} e_{\imath}$ with $Q_t$ imaginary and $Q_{\imath}$ real.

### 4. A constant direction, and a vacuum wave

With $h$ and $\ell_{\imath}$ constant, $T$ is a constant invertible map and $g$ is $\delta_{\imath\jmath}$ in the chart $y_\alpha=T_\alpha{}_{\imath}Q_{\imath}$: the metric is flat, and the remark marks a limit of the class. With $\ell_{\imath}$ constant and $h$ varying the family is curved, and its member is the gravitational wave the neighbouring articles meet: taking $\ell_{\imath}$ with $2\pi\nu_t=-i$ and $k_3=1$ gives $ds^{2}=-du\,dv+dx^{2}+dy^{2}+2h(u,x,y)\,du^{2}$, whose Ricci tensor has a single independent component $\mathrm{Ric}_{uu}=-(\partial^{2}_{r_x}h+\partial^{2}_{r_y}h)$ with all others vanishing. The metric is therefore Ricci-flat exactly when $h$ is harmonic in the two transverse coordinates; for $h=x^{2}-y^{2}$ and for $h=e^{x}\cos y$ the Ricci tensor vanishes while the Riemann tensor does not, so these are genuine vacuum waves. The contrast with the local-scale route: within that class Ricci-flatness forces flatness, so it carries no vacuum gravitational wave at all; the frame route carries one, and the Kerr–Schild sub-class is the sharpest demonstration of a boundary inside the programme itself.

### 5. What the instance is worth

It is worth the shape of the ansatz: where the frame route counts sixteen frame functions modulo six rotor parameters, the sub-class fixes the frame once and for all to be the rigid frame carried by one null shear. It is worth the four identities, which the literature states one at a time and which are one line here, and unimodularity in particular, because in a Kerr–Schild chart $\sqrt{-\det g}=1$, so the Laplace–Beltrami operator is the flat one. It is worth the vacuum wave, because it is the one object in the category that a competing route provably cannot produce, and because the wave's profile is one harmonic function of two transverse coordinates. It is not worth dynamics: that a member is Ricci-flat is a property of the inserted function, checked and not produced, and the objects that would carry the physical content — for the Kerr–Newman case, the two complex invariants — sit outside the algebra.

## What the Article Does Not Claim

It does not claim the algebra contributes more than a bilinear form for general frames: only this family gives a little more. It does not claim the four properties are independent: they are one vanishing read four ways. It does not claim constant $h$ and $\ell$ give anything but flatness. It does not claim Ricci-flatness is produced: it is a property of the inserted harmonic function, checked. It does not claim dynamics, or that the physical content of the Kerr–Newman solution is carried by the algebra. It does not claim the local-scale route can carry a vacuum wave: within it Ricci-flatness forces flatness.

## Five-Sentence Summary

1. A null Kerr–Schild direction is a zero-divisor element, and it defines an operator $N$ that is square-zero because the inner product scalar is central.
2. The shear $T=\exp(hN)=1+hN$ carries the rigid frame, and its Gram matrix is $\delta_{\imath\jmath}+2h\ell_{\imath}\ell_{\jmath}$.
3. Affineness, unimodularity, the reversed-sign inverse and the fixed null direction are the one vanishing $N^{2}=0$ read in four places.
4. The kernel is the orthogonal hyperplane, so the shear moves only one direction.
5. With constant $\ell$ and harmonic $h$ the family is a Ricci-flat wave, which the local-scale route cannot produce, but the Ricci-flatness is inserted, not dynamics.

## One-Sentence Version

The Kerr–Schild sub-class is the flat form sheared along a null zero-divisor direction by a square-zero operator, which explains its four listed properties at once and gives a vacuum wave that is checked, not derived.

## What This Simplification Omits

- The full complexified kernel discussion; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the N-null element and square-zero operator; the shear and the four properties with the hundred-direction check; the kernel; the flat case, the $du\,dv$ wave and $\mathrm{Ric}_{uu}$; both harmonic examples; the local-scale contrast; what the instance is and is not worth; every non-claim.
