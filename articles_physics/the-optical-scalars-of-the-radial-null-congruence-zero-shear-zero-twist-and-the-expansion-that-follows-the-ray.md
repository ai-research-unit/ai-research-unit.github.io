# __The Optical Scalars of the Radial Null Congruence: Zero Shear, Zero Twist, and the Expansion That Follows the Ray__

----> <a href="../articles_physics_simplified/the-optical-scalars-of-the-radial-null-congruence-zero-shear-zero-twist-and-the-expansion-that-follows-the-ray_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The static null field of *Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free* is quoted with three numbers: the congruence is geodesic, of expansion magnitude $2/r$, and shear-free and twist-free. The article does not compute them. It also asserts that the flux through every sphere is the same, which is true, and leaves the reader with the impression that the field is a normalisable object, which is false.

This article computes the three optical scalars of that congruence, states the exact conservation law of the flux, and locates the divergence. The result is a clean instance of the general structure: a congruence whose expansion is the only non-vanishing scalar, a flux that is exactly conserved at every radius, and a total flux that diverges at the singular locus and nowhere else.

**The setting.** The ray is $k=\vec u_t-\vec u_r$, the inward radial direction of the worked example, with $\vec u_t$ the timelike unit and $\vec u_r$ the radial unit of the spherical frame. Everything below uses the orthonormal frame $(\vec u_t,\vec u_r,\vec u_\theta,\vec u_{\mathrm{azm}})$ and the coordinates $(r'_t,r,\theta,\theta_{\mathrm{azm}})$.

## The Ray Is a Gradient, and That Settles the Twist

The advanced null coordinate is $\beta=r'_t+r$, and its gradient is the covector $d\beta=(1,1,0,0)$. The metric dual is $\nabla\beta=(-1,+1,0,0)$, so

$$
k=\vec u_t-\vec u_r=-\nabla\beta .
$$

The ray is the negative gradient of a scalar. That single fact gives the twist, because a gradient is hypersurface-orthogonal: $\nabla_{[\imath}k_{\jmath]}=-\nabla_{[\imath}\nabla_{\jmath]}\beta=0$, the commutator of partial derivatives. So the twist vanishes identically, and it vanishes for a structural reason that is worth naming: the congruence is orthogonal to the family of spheres $\beta=\text{const}$, which are the contracting light cones of the advanced time.

**The acceleration.** $k_{\jmath}\nabla_{\jmath}k_{\imath}=k_{\jmath}\nabla_{\imath}k_{\jmath}=\tfrac12\nabla_{\imath}(k\cdot k)=0$, since $k$ is null everywhere. The ray is therefore geodesic, and affinely parametrised: the coefficient $\varepsilon$ of the null tetrad vanishes, and the integral curves are the radial null lines.

## The Expansion and the Shear

The derivative of the ray separates into a trace and a trace-free part on the transverse plane. In the orthonormal frame the only non-vanishing components of $\nabla_{\imath}k_{\jmath}$ are spatial, and they are the Hessian of the radius,

$$
\nabla_{\imath}k_{\jmath}=-\nabla_{\imath}\nabla_{\jmath}r=-\frac{1}{r}\bigl(\delta_{\imath\jmath}-\hat r_{\imath}\hat r_{\jmath}\bigr),\qquad \imath,\jmath\in\{x,y,z\},
$$

with $\hat r$ the radial unit three-vector. The right-hand side is exactly the transverse projector divided by $r$: it has trace $-2/r$ in the two transverse directions and no trace-free part. Hence

$$
\Theta=\nabla_{\imath}k_{\imath}=-\frac{2}{r},\qquad \sigma_{\imath\jmath}=0,
$$

where $\sigma_{\imath\jmath}$ is the shear, the trace-free symmetric part of the transverse derivative. The shear vanishes because the Hessian of the radius is pure trace on the transverse plane, which is the analytic statement of spherical symmetry: a sphere expanded about its centre is not distorted.

**The three scalars, and the null-tetrad coefficient.** In the null tetrad $(\vec l,\vec n,\vec m,\bar{\vec m})$ with $\vec l=k$, the expansion is $\Theta=-(\rho+\bar\rho)$ and the shear is $\sigma$, the spin coefficient of the null-field article. For a real ray $\rho=\bar\rho$, so

$$
\rho=-\tfrac12\Theta=\frac{1}{r}.
$$

The sign is worth a sentence. The congruence is contracting, $\Theta<0$, and the NP coefficient of a contracting real congruence is positive. A reader who takes $\rho$ to be the expansion will get the sign backwards; a reader who takes it to be $-\Theta/2$ will not. This article writes both, and the corpus's glyph rule keeps $\varrho$ for a scale, a different object.

**What the expansion does to the field.** The amplitude of the example is $\digamma_{\mathrm{mxw},2}=e^{i\theta_{\mathrm{azm}}}/(2r\cos^2(\theta/2))$, and its derivative along the ray is $\vec l_{\imath}\partial_{\imath}\digamma_{\mathrm{mxw},2}=\digamma_{\mathrm{mxw},2}/r$: the amplitude falls as $1/r$ precisely because the cross-section of the congruence grows as $r^2$. The parallel transport of a transverse vector and the decay of the amplitude are one statement, and the propagation equation of the spin-coefficient article is that statement written in coefficients.

## The Flux Is Exactly Conserved

The energy density and the Poynting vector of the example are

$$
W=\lvert\digamma_{\mathrm{amp}}\rvert^2=\frac{1}{4r^2\cos^4(\theta/2)},\qquad \vec S=-W\,\vec u_r .
$$

The divergence of the flux is the radial derivative of $r^2W$ divided by $r^2$, and $r^2W=1/(4\cos^4(\theta/2))$ does not depend on $r$. Hence

$$
\nabla\cdot\vec S=\frac{1}{r^2}\frac{\partial}{\partial r}\bigl(r^2W\bigr)=0
$$

at every point where the field is defined. The conservation is exact, not approximate, and it is independent of the profile: any profile $f(\beta)$ multiplies $W$ by $\lvert f\rvert^2$ and multiplies the radial derivative by the same factor, so the divergence stays zero.

**The flux through a sphere.** Because $\nabla\cdot\vec S=0$, the flux through every sphere is the same. It is not finite. The sphere of radius $r$ carries the angular integral

$$
F(r)=\int_0^{2\pi}\!\!d\theta_{\mathrm{azm}}\int_0^{\pi-\varepsilon}\frac{\sin\theta\,d\theta}{4\cos^4(\theta/2)}=\pi\Bigl[\frac{1}{\sin^2(\varepsilon/2)}-1\Bigr],
$$

where the cap $\theta\in(\pi-\varepsilon,\pi]$ around the string has been excised. At $\varepsilon=0.1$, $0.01$ and $0.001$ the bracket gives $1254.5$, $125661.6$ and $1.25664\times10^{7}$: the growth is $\varepsilon^{-2}$, so the total flux diverges as $4\pi/\varepsilon^2$ and the divergence is produced by the string alone.

**Where the energy goes.** The energy inside the sphere of radius $R$ between the cutoff and $R$ is finite, and it is replenished at the same rate at which it leaves through the inner boundary, so nothing accumulates. The two divergences of the solution are the two ends of the same structure: $r=0$, where the congruence converges, and the string $\theta=\pi$, where the chart degenerates. The radial flow itself is perfectly steady, and that is the precise sense in which the example "does not accumulate" its energy.

## Checks

1. **The trace.** With $\nabla_{\imath}k_{\jmath}=-(1/r)(\delta_{\imath\jmath}-\hat r_{\imath}\hat r_{\jmath})$ the trace over the three spatial directions is $-(1/r)(3-1)=-2/r$, and over the two transverse directions it is also $-2/r$ because $\hat r$ has no transverse component. Hence $\Theta=-2/r$.
2. **The shear.** The transverse part of $-(1/r)(\delta_{\imath\jmath}-\hat r_{\imath}\hat r_{\jmath})$ is proportional to the transverse projector, which is pure trace: the trace-free part vanishes, so $\sigma=0$.
3. **The twist.** $k=-\nabla\beta$ with $\beta=r'_t+r$, so $\nabla_{[\imath}k_{\jmath]}=0$ identically.
4. **The geodesy.** $k_{\jmath}\nabla_{\jmath}k_{\imath}=0$ because $k^2=0$ and $k$ is a gradient; equivalently $\varepsilon=0$ in the tetrad.
5. **The divergence.** $r^2W=1/(4\cos^4(\theta/2))$ is independent of $r$, so $\partial_r(r^2W)=0$ and $\nabla\cdot\vec S=0$.
6. **The cutoff integral.** $\int\sin\theta\cos^{-4}(\theta/2)\,d\theta=2\cos^{-2}(\theta/2)$ by differentiation, since $d/d\theta\,[2\cos^{-2}(\theta/2)]=\sin\theta\cos^{-4}(\theta/2)$; evaluated between $0$ and $\pi-\varepsilon$ it gives $2[\csc^2(\varepsilon/2)-1]$, and with the azimuthal factor $2\pi/4$ the result is $\pi[\csc^2(\varepsilon/2)-1]$.
7. **The three cutoffs.** $\varepsilon=0.1$: $1/\sin^2(0.05)-1=399.334$, times $\pi$ is $1254.54$. $\varepsilon=0.01$: $1/\sin^2(0.005)-1=39999.33$, times $\pi$ is $125661.6$. $\varepsilon=0.001$: $1/\sin^2(0.0005)-1=3999999.33$, times $\pi$ is $1.256637\times10^{7}$. The ratio of consecutive values is $10^{2}$ to three figures.
8. **The amplitude.** $\partial_r\bigl[1/(2r\cos^2(\theta/2))\bigr]=-1/(2r^2\cos^2(\theta/2))=-\digamma_{\mathrm{mxw},2}/r$, and the derivative along $k=\partial_{r'_t}-\partial_r$ is $+$ that sign, which is $\digamma_{\mathrm{mxw},2}/r$.

## Summary

The inward radial congruence of the worked example has expansion $\Theta=-2/r$, zero shear and zero twist, and NP coefficient $\rho=1/r=-\Theta/2$. The shear vanishes because the Hessian of the radius is pure trace on the transverse plane, the twist because the ray is a gradient, and the geodesy because the ray is null and a gradient. The energy density carries $r^2W$ independent of $r$, so the flux is exactly divergence-free on the punctured domain and the flux through every sphere is the same; with a cap of angular radius $\varepsilon$ excised at the string that common flux is $\pi[\csc^2(\varepsilon/2)-1]$, which diverges as $4\pi/\varepsilon^2$. The example therefore conserves its flux exactly, carries an infinite total flux, and puts both divergences at its singular loci and none in the radial flow.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $k=\vec u_t-\vec u_r$ | The inward radial null ray, the congruence's tangent |
| $\Theta=\nabla_{\imath}k_{\imath}$ | The expansion; $-2/r$ here |
| $\sigma_{\imath\jmath}$ | The shear, the trace-free symmetric transverse derivative; zero here |
| $\omega_{\imath\jmath}=\nabla_{[\imath}k_{\jmath]}$ | The twist; zero here |
| $\rho$ | The null-tetrad expansion coefficient, $\rho=-\Theta/2=1/r$ |
| $\varrho$ | A scale of a polar decomposition, a different glyph |
| $W$, $\vec S$ | Energy density and Poynting vector, $W=1/(4r^2\cos^4(\theta/2))$, $\vec S=-W\vec u_r$ |
| $\varepsilon$ | The angular cutoff at the string, not the spin coefficient of the same letter in the tetrad article |
| $\beta=r'_t+r$ | The advanced null coordinate |

## Further Reading

- [Null Maxwell Fields Are the Real Part of a Two-Eikonal Product: Bateman's Converse Derived Without Spin Coefficients](null-maxwell-fields-are-the-real-part-of-a-two-eikonal-product-batemans-converse-derived-without-spin-coefficients.html), for the zero twist that makes the real eikonal leg exist, and for what the normal form does not say about the expansion.
- [Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free](null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html), for the worked example, its amplitude, its flux and its string.
- [The Twelve Spin Coefficients in the Null Tetrad](the-twelve-spin-coefficients-in-the-null-tetrad.html), for $\rho$, $\sigma$ and $\varepsilon$ as frame projections and for their geometric readings.
- [The Profile Freedom of a Null Field: One Function of One Characteristic, and the Three Conditions It Leaves Intact](the-profile-freedom-of-a-null-field-one-function-of-one-characteristic-and-the-three-conditions-it-leaves-intact.html), for the profile that removes the growth in $r$, which is the freedom N2 exercises.
- [The Mariot–Robinson Theorem in Spin-Coefficient Form](the-mariot-robinson-theorem-in-spin-coefficient-form-the-four-maxwell-equations-and-the-two-that-force-geodesy-and-shear-freeness.html), for the propagation equation that the amplitude of §*The Expansion and the Shear* satisfies.
- [The Particular Null Direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html), for the declared axis of the congruence as an idempotent and the two rays it names.
- [Nullness Is Not Radiation](nullness-is-not-radiation-a-static-null-field-its-divergence-free-flux-and-the-source-radiation-needs.html), for what the steady flux of this congruence does and does not imply about radiation.
- [The String Is the Chart: Two Stereographic Charts, the Spinor Pair and the Locus That Does Not Move](the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move.html), for the chart reading of the singular half-axis and the locus that survives a change of chart.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the scalars above are invariants of the congruence and name no basis. Here the declared axis is the radial axis of the congruence, which is null, and the projection read is the sign of the flow.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector. The frame of the computation is read in them: $\vec u_{\mathrm r}$ is the radial unit, $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ are $\vec u_\theta,\vec u_{\mathrm{azm}}$, and the ray is the null combination $k=\vec u_t-\vec u_{\mathrm r}$. The expansion is the trace of the derivative on the transverse pair and not on the axis, which is the statement that $\rho$ measures how the two-sphere of directions is carried along the ray while the axis itself is fixed.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ are idempotent, Hermitian and of vanishing norm; their imaginary multiples are the two future rays along the radial line,
$$
\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(i e_t-\vec u_{\mathrm r}\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,+}\rangle_{\natural}=0.
,\qquad 
\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(i e_t+\vec u_{\mathrm r}\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,-}\rangle_{\natural}=0.
$$
The inward ray of the worked example is $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}$ up to the factor $2$, and the other projector gives the outgoing ray, for which $\Theta=+2/r$ and $\rho=-1/r$: the expansion changes sign with the ray, and only its magnitude $2/r$ is common to the two. The sign of the expansion is therefore the choice of projector, which is why the article quotes the magnitude. The identities and the sign convention are stated in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html); this section is their instance here.
