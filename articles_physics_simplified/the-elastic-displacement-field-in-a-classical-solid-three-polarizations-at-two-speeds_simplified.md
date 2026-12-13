# __The Elastic Displacement Field in a Classical Solid: Three Polarizations at Two Speeds (simplified)__

----> <a href="../articles_physics/the-elastic-displacement-field-in-a-classical-solid-three-polarizations-at-two-speeds.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The elastic displacement is a spin-one vector whose gradient splits as $3\otimes3=1\oplus3\oplus5$ — dilatation, local rotation, shear — but the energy prices only the spin-zero dilatation and the spin-two shear, so the local rotation is free and the field carries three polarisations at exactly two speeds.

**Symbols:** $\vec u(\vec r,t)=\sum_{\imath} u_{\imath}\vec e_{\imath}$ the displacement, a pure real quaternion; $\theta=\sum_{\imath}\partial_{\imath} u_{\imath}$ the dilatation; $\Omega_{\imath\jmath}=\frac12(\partial_{\imath} u_{\jmath}-\partial_{\jmath} u_{\imath})$ the local rotation; $\Sigma_{\imath\jmath}=\frac12(\partial_{\imath} u_{\jmath}+\partial_{\jmath} u_{\imath})-\frac13\theta\delta_{\imath\jmath}$ the shear; $\rho$ density; $\lambda,\mu$ Lamé parameters, $K=\lambda+\frac23\mu$ the bulk modulus; $\mathcal E$ energy density, $\sigma_{\imath\jmath}$ stress; $c_L,c_T$ longitudinal and transverse speeds; $\omega$ frequency, $\vec k$ angular wavevector, $\vec\nu=\vec k/2\pi$ wave number vector; $\vec\epsilon$ polarisation amplitude; $\nu$ Poisson ratio; $D=\sum_{\imath}\vec e_{\imath}\partial_{\imath}$ the vector derivative.

## The Load-Bearing Ideas

### 1. The displacement is spin one and the gradient has three irreducible pieces

$\vec u$ lies in the vector part of the material sector, the same three directions as position, and it is spin one; the mass density, the Lamé moduli, the energy density and the dilatation are central scalars. Its gradient splits under rotations as $\partial_{\imath} u_{\jmath}=\frac13\theta\delta_{\imath\jmath}+\Omega_{\imath\jmath}+\Sigma_{\imath\jmath}$.

| Piece | Object | Dimension | Spin | Elastic role |
| --- | --- | --- | --- | --- |
| Dilatation | $\theta$ | $1$ | $0$ | volume change; priced by the bulk modulus |
| Local rotation | $\Omega_{\imath\jmath}$ | $3$ | $1$ | rigid rotation; priced by nothing |
| Shear | $\Sigma_{\imath\jmath}$ | $5$ | $2$ | shape change at fixed volume; priced by the shear modulus |

The count is $3\otimes3=1\oplus3\oplus5$: nine gradient components, one scalar, three rotation, five shear; only six of the nine are dynamical, and the three that are not are exactly the spin-one ones. The algebra's own products reach the decomposition: $D\vec u=-\theta+\nabla\times\vec u$ and $\vec u\,D=-\theta-\nabla\times\vec u$, so $D\vec u+\vec u\,D=-2\theta e_t$ and $D\vec u-\vec u\,D=2\nabla\times\vec u$ — the symmetric product gives the dilatation, the antisymmetric the local rotation, and nothing else. The divergence lands on $e_t$ and is Hermitian (informational), the curl on the vector directions and is anti-Hermitian (material).

### 2. The energy sees two of the three

The isotropic elastic energy density is $\mathcal E=\frac12\lambda\theta^{2}+\mu\,\varepsilon_{\imath\jmath}\varepsilon_{\imath\jmath}=\frac12K\theta^{2}+\mu\,\Sigma_{\imath\jmath}\Sigma_{\imath\jmath}$; the cross term between shear and trace vanishes because $\Sigma$ is traceless, and the local rotation does not appear at all. The energy is the price of volume change plus the price of shape change at fixed volume, the bulk modulus pricing the spin-zero piece and the shear modulus the spin-two piece; the spin-one piece is free, since a body rotated as a whole stores nothing. The stress $\sigma_{\imath\jmath}=K\theta\delta_{\imath\jmath}+2\mu\Sigma_{\imath\jmath}$ inherits the same absence: no term carries $\Omega$. The claim is not that three components give three modes — a three-component field can be constrained to two as Maxwell's is, or keep three as Proca's does; rather, the elastic field takes the massive route and keeps all three.

### 3. The equation of motion and the two speeds

Momentum balance $\rho\ddot u_{\imath}=\sum_{\jmath}\partial_{\jmath}\sigma_{\imath\jmath}$ gives $\rho\ddot{\vec u}=(K+\frac13\mu)\nabla\theta+\mu\nabla^{2}\vec u=(\lambda+\mu)\nabla(\nabla\cdot\vec u)+\mu\nabla^{2}\vec u$. The Helmholtz decomposition $\vec u=\nabla\xi_{\mathrm{scl}}+\nabla\times\vec A$ with $\nabla\cdot\vec A=0$ separates the branches. For a plane wave $\vec u=\vec\epsilon e^{i\theta_{\mathrm{pwp}}}$ with $\theta_{\mathrm{pwp}}=\vec k\cdot\vec r-\omega t$, $\rho\omega^{2}\vec\epsilon=\mu k^{2}\vec\epsilon+(K+\frac13\mu)\vec k(\vec k\cdot\vec\epsilon)$, whose eigen-directions give two cases.

| Case | Condition | Dispersion | Speed | Count |
| --- | --- | --- | --- | --- |
| Transverse | $\vec\epsilon\cdot\vec k=0$ | $\rho\omega^{2}=\mu k^{2}$ | $c_T=\sqrt{\mu/\rho}$ | $2$ |
| Longitudinal | $\vec\epsilon\parallel\vec k$ | $\rho\omega^{2}=(K+\frac43\mu)k^{2}$ | $c_L=\sqrt{(K+\frac43\mu)/\rho}$ | $1$ |

The transverse branch is doubly degenerate and the longitudinal single: three polarisations in total, at two speeds; the triad $\{\vec u_k,e_1,e_2\}$ is an orthonormal basis of the adjoint, and the transverse pair is degenerate because rotations about $\vec u_k$ leave the wavevector fixed.

### 4. One number sets the split, and one limit removes the third polarisation

The ratio is fixed by the Poisson ratio $\nu=\lambda/[2(\lambda+\mu)]$: $\frac{c_L^{2}}{c_T^{2}}=\frac{\lambda+2\mu}{\mu}=\frac{2(1-\nu)}{1-2\nu}$, increasing monotonically over the stability range $-1<\nu\le\frac12$. At $\nu=\frac14$ it is $\sqrt3\approx1.73$, the value a lattice of central forces gives, where $\lambda=\mu$. It is bounded below and unbounded above, running from $\sqrt{4/3}\approx1.15$ in the auxetic limit $\nu\to-1$, where the bulk modulus vanishes, to infinity as $\nu\to\frac12$; the longitudinal branch is always the faster. The moduli are recoverable from the speeds — $\nu=\frac{c_L^{2}-2c_T^{2}}{2(c_L^{2}-c_T^{2})}$ and $\mu/\rho=c_T^{2}$ — but are not separately visible in them; the algebra fixes the count and the degeneracy, no number. As $\nu\to\frac12$ the bulk modulus and $c_L$ diverge, the dilatation is driven to zero, and the constraint $\nabla\cdot\vec u=0$ replaces the longitudinal branch — the classical image of a constrained field losing a polarisation, though honestly the incompressible solid does not lose the mode from its equations, only from the acoustic window.

## What the Article Does Not Claim

It does not claim three modes follow from three components: a vector field may be constrained to two or keep three, and the elastic field takes the massive route. It does not claim the spin-one piece of the gradient is dynamical: the local rotation is free. It does not claim the algebra fixes any number: the speeds are material constants, and nothing in $\mathbb{B}$ selects $\nu=\frac14$ over $\nu=0.3$. It does not claim an incompressible solid loses a mode from its equations, only from the acoustic window; at finite frequency the third branch is present. It does not claim the moduli are separately visible in the speeds.

## Five-Sentence Summary

1. The displacement is a spin-one vector whose gradient splits into dilatation, local rotation and shear, dimensions $1$, $3$ and $5$.
2. The energy prices only dilatation and shear, leaving the local rotation free, and the stress carries no $\Omega$.
3. Momentum balance and the Helmholtz decomposition give one longitudinal and two transverse branches at $c_L=\sqrt{(K+\frac43\mu)/\rho}$ and $c_T=\sqrt{\mu/\rho}$.
4. The polarisation triad is the adjoint basis, with the transverse degeneracy from rotations about the wavevector.
5. One Poisson ratio sets the speed ratio, and the incompressible limit pushes the longitudinal branch out of the acoustic window.

## One-Sentence Version

The elastic displacement's gradient splits into spin-zero dilatation, free spin-one rotation and spin-two shear, and because the energy prices only the first and last, the field carries three polarisations — one longitudinal and two degenerate transverse — at two speeds whose ratio is set by the Poisson ratio alone.

## What This Simplification Omits

- The companion-article list; the sector-placement detail; the Helmholtz-decomposition algebra; the discussion of the subcategory's spin assignments; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the gradient decomposition and its table; the algebra's symmetric and antisymmetric products; the energy, stress and free rotation; the equation, plane-wave symbol and speed table; the adjoint reading; the Poisson-ratio formula, its values and limits; the incompressible limit with its qualification; every non-claim.
