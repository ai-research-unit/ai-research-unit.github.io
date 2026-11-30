# __Central Forces and the Classical Kepler Problem in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/central-forces-and-the-classical-kepler-problem-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For the inverse-square force $F(r)=-\kappa/r^{2}$ the orbit is a conic section with the force centre at a focus, $r(\theta)=p/(1+e\cos(\theta-\theta_0))$ with $p=L^{2}/(m\kappa)$ and eccentricity set by the energy, Kepler's three laws follow, and the Runge–Lenz vector $\vec A=\vec p\times\vec L-m\kappa\vec u_r$ is an extra conserved quantity special to the inverse square — one the algebra itself does not contain, living instead on phase space.

**Symbols:** $\kappa$ the force constant ($GMm$ for gravity), $r$ radius, $V$ potential; $\vec F$ force, $\vec p=m\vec v$ momentum, $\vec L$ angular momentum, $\vec u_r=\vec r/r$ the unit radial vector; $m$ the reduced mass; $E$ energy, $L=\lvert\vec L\rvert$; $V_{\mathrm{eff}}$ the effective potential, $r_c$ the circular radius, $E_c$ its energy; $u=1/r$, $h=L/m$; $p$ the semi-latus rectum, $e$ the eccentricity, $\theta_0$ the orientation; $a,b$ semi-axes, $T$ the period; $\vec A$ the Runge–Lenz vector; $G$ the gravitational constant, $M$ the central mass; $r_t'=ct'$ the material time.

## The Load-Bearing Ideas

### 1. The potential, the effective potential, and the energy cases

The Kepler potential is $V(r)=-\kappa/r$, giving $\vec F=-\nabla_\Phi V=-\frac{\kappa}{r^{2}}\vec u_r$: a central scalar $\tilde\Xi=V(r)e_t\in\mathbb B_\Psi$ with a force commuting with the position, $[\vec r,\vec F]=0$, so angular momentum is conserved; the two-body problem reduces to this one-body form with $m$ the reduced mass, close to the planet's mass for the Sun–planet system. With planar motion and constant $L$, $E=\frac12m(dr/dt')^{2}+V_{\mathrm{eff}}(r)$ with $V_{\mathrm{eff}}(r)=-\frac\kappa r+\frac{L^{2}}{2mr^{2}}$, which has a single minimum at $r_c=\frac{L^{2}}{m\kappa}$, stable because $d^{2}V_{\mathrm{eff}}/dr^{2}(r_c)>0$, with value $E_c=-\frac{m\kappa^{2}}{2L^{2}}$. For $E<E_c$ there is no classical motion; $E=E_c$ gives a circle; $E_c<E<0$ an ellipse; $E\geq0$ an open orbit.

### 2. Binet's equation and the conic

For the inverse-square force Binet's equation becomes linear: with $F(r)=-\kappa/r^{2}=-\kappa u^{2}$, $\frac{d^{2}u}{d\theta^{2}}+u=\frac{\kappa}{mh^{2}}=\frac1p$ with $p=\frac{mh^{2}}{\kappa}=\frac{L^{2}}{m\kappa}$. Its general solution is $u(\theta)=\frac1p+C\cos(\theta-\theta_0)$, that is $r(\theta)=\frac{p}{1+e\cos(\theta-\theta_0)}$ with $e=Cp$: a conic section with the force centre at a focus, the eccentricity and orientation being the two integration constants. The energy–eccentricity relation is $E=\frac{m\kappa^{2}}{2L^{2}}(e^{2}-1)$, equivalently $e=\sqrt{1+\frac{2EL^{2}}{m\kappa^{2}}}$.

| Energy | Eccentricity | Orbit |
| --- | --- | --- |
| $E=E_c=-\frac{m\kappa^{2}}{2L^{2}}$ | $e=0$ | circle |
| $E_c<E<0$ | $0<e<1$ | ellipse |
| $E=0$ | $e=1$ | parabola |
| $E>0$ | $e>1$ | hyperbola (one branch) |

For the bound case the apsidal distances are $r_{\min}=\frac{p}{1+e}$ and $r_{\max}=\frac{p}{1-e}$, summing to $2a=\frac{2p}{1-e^{2}}=-\frac{\kappa}{E}$, so $a=-\frac{\kappa}{2E}$, $E=-\frac{\kappa}{2a}$, $a=\frac{p}{1-e^{2}}$: the energy depends on the major axis alone — the classical counterpart of the quantum spectrum.

### 3. Kepler's three laws

First: the orbit is an ellipse with the force centre at one focus (the conic with $0<e<1$, foci at distance $ae$ either side of the centre). Second: equal areas in equal times, the areal law $dA/dt'=L/(2m)$, which holds for every central force. Third: the square of the period is proportional to the cube of the semi-major axis; with $b=a\sqrt{1-e^{2}}=\sqrt{\frac{L^{2}a}{m\kappa}}$ and areal rate $L/(2m)$, the period is $T=\frac{\pi ab}{L/(2m)}=\frac{2\pi mab}{L}=2\pi\sqrt{\frac{ma^{3}}{\kappa}}$; for $\kappa=GMm$ this is $T^{2}=\frac{4\pi^{2}a^{3}}{GM}$, independent of the orbiting body's mass. Numerically, for $Gm=\kappa$ in units of $Gm$, the orbit with $E=-0.595$ and $L=0.9$ has $a=0.840336$ and $T=2\pi a^{3/2}=4.84016$, matching the numerical integration.

### 4. The Runge–Lenz vector and Bertrand's theorem

$\vec A=\vec p\times\vec L-m\kappa\vec u_r$ is a real vector orthogonal to $\vec L$, conserved in three lines: $d(\vec p\times\vec L)/dt'=-\frac{\kappa}{r^{2}}\vec u_r\times\vec L=m\kappa\frac{d\vec u_r}{dt'}$, using $\vec u_r\times(\vec r\times\vec v)=dr/dt'\,\vec r-r\vec v$ and $\vec u_r\cdot\vec v=dr/dt'$, and the second term of $\vec A$ differentiates to the same quantity, so $d\vec A/dt'=0$. The cancellation uses the inverse-square form and fails for a general central force: $\vec A$ is the extra conserved quantity that makes the Kepler problem maximally superintegrable. $\vec A$ points along the apsidal line; squaring $\vec p\times\vec L=\vec A+m\kappa\vec u_r$ and using $p^{2}=2m(E+\kappa/r)$ gives $\lvert\vec A\rvert^{2}=m^{2}\kappa^{2}+2mEL^{2}$, hence $\lvert\vec A\rvert=m\kappa e$ — the eccentricity is the magnitude of a conserved vector in units of $m\kappa$. Its constancy makes the apsidal line fixed, and the hodograph a circle: $\vec p\times\vec L=\vec A+m\kappa\vec u_r$ says $\vec p$ traces a circle. Bertrand's theorem: for $V(r)=-c/r^{n}$ only $n=2$ (inverse square) and $n=-2$ (isotropic oscillator) give closed bound orbits for all initial conditions; these are also the two quantum potentials with degenerate spectra, $n^{2}$ for Coulomb.

### 5. What the algebra contains and does not contain

The force is a central material vector whose commuting with position is the criterion for angular-momentum conservation; the angular momentum is the vector part of the quaternion product $\vec r\vec p$, its conservation the vanishing of $[\vec r,\vec F]$; the energy $Ee_t$ and the relation $a=-\kappa/(2E)$ are central scalars. The Runge–Lenz vector is where the algebra stops: its second term is $-m\kappa\vec r/\lvert\vec r\rvert$, and the reciprocal length $\lvert\vec r\rvert^{-1}$ is not a polynomial function of the components of $\vec r$ — $\vec u_r$ is a unit vector, not an algebra element. The correct home of $\vec A$ is phase space, the six-dimensional space of pairs $(\vec r,\vec p)$, on which functions such as $\lvert\vec r\rvert$ and $\vec r\times\vec p$ make sense; the biquaternion algebra is finite-dimensional and does not carry them.

## What the Article Does Not Claim

It does not claim $\vec A$ is conserved for a general central force: the cancellation uses the inverse square. It does not claim the Runge–Lenz vector is an element of the algebra: the reciprocal length is not polynomial, and $\vec A$ belongs to phase space. It does not claim the areal law is Keplerian in origin: it holds for every central force. It does not claim closed orbits are generic: Bertrand's theorem restricts them to $n=2$ and $n=-2$. It does not claim the energy depends on the orbit's shape: for the bound Kepler orbit it depends on the semi-major axis alone.

## Five-Sentence Summary

1. The inverse-square potential gives an effective potential with one stable minimum at $r_c=L^{2}/(m\kappa)$ and energy $E_c=-m\kappa^{2}/(2L^{2})$.
2. Binet's equation becomes linear, giving a conic with the force at a focus, $p=L^{2}/(m\kappa)$ and $e=\sqrt{1+2EL^{2}/(m\kappa^{2})}$.
3. Kepler's three laws follow, with $T=2\pi\sqrt{ma^{3}/\kappa}$ and $T^{2}=4\pi^{2}a^{3}/(GM)$ for gravity.
4. The Runge–Lenz vector $\vec A=\vec p\times\vec L-m\kappa\vec u_r$ is conserved, with $\lvert\vec A\rvert=m\kappa e$, and makes the hodograph a circle.
5. That conservation is special to the inverse square and lives on phase space, not in the finite-dimensional algebra.

## One-Sentence Version

The inverse-square force makes Binet's equation linear, so the orbit is a conic with the force at a focus and Kepler's laws follow, while the extra conserved Runge–Lenz vector — the eccentricity times $m\kappa$ — exists only for that force and only on phase space.

## What This Simplification Omits

- The detailed two-body reduction; the triple-product derivation in full; the hodograph geometry; the algebraic-reading subsection in full; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the potential, effective potential and energy cases; Binet's solution and the conic classification table; the axes and energy–major-axis relation; Kepler's three laws with the period formulae; the Runge–Lenz conservation, magnitude and hodograph; Bertrand's theorem; what the algebra contains and lacks; every non-claim.
