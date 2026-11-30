# __The Coulomb Path Integral and the Duru–Kleinert Transformation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-coulomb-path-integral-and-the-duru-kleinert-transformation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Coulomb potential $V(r)e_t=-(\kappa/r)e_t$ is a central scalar, so its singularity defeats the short-time slicing; the Duru–Kleinert transformation repairs this by a path-dependent pseudo-time $dr'_t=r(s)\,ds$, which turns the potential into the constant $-\kappa$, and by the Kustaanheimo–Stiefel map, whose norm identity $r=\langle\varsigma\rangle_\natural$ is the square root of the position, leaving the action of a four-dimensional isotropic oscillator — but the algebra supplies the reading, not the measure.

**Symbols:** $\kappa$ the Coulomb strength; $r$ the radius; $\nu_m=\frac{mc}{h}$ the mass wave number; $m$ the mass; $\varepsilon$ the step; $s$ the pseudo-time; $\varsigma\in\mathbb{R}^{4}$ the KS coordinates; $N(\varsigma)=\lvert\varsigma\rvert^{2}$; $\langle\varsigma\rangle_\natural$ the quaternion norm; $J$ the map's Jacobian; $E$ the energy; $i r'_t$ the material time axis.

## The Load-Bearing Ideas

### 1. Why the slicing fails, in the algebra's terms

The short-time kernel is $(\frac{2\pi\nu_m}{2\pi ic\varepsilon})^{3/2}\exp(i\theta_{\mathrm{cou}})+O(\varepsilon^{2})$ with $\theta_{\mathrm{cou}}=\frac{2\pi}{h}(\frac{m\lvert\vec r_{\mathrm{src}}-\vec r\rvert^{2}}{2\varepsilon}-\varepsilon V(\vec r))$, real. For $V=-\kappa/r$ the potential term is $+\kappa\varepsilon/r$, so for a path passing within $\lesssim\frac{2\pi\kappa\varepsilon}{h}$ of the origin the phase is not small and the expansion fails. The algebra's reading is immediate and negative: $\tilde V_\Phi=-(\kappa/r)e_t$ is a central scalar, a function of $r$ alone with no vector part and no sector dependence, so the singularity is entirely in the centre — the sector structure is invisible to it, and nothing in the algebra can smooth it.

### 2. The pseudo-time removes the singularity

Replacing the physical time by a path-dependent pseudo-time with the boxed relation $\mathrm{d}r'_t=r(s)\,\mathrm{d}s$, equivalently $\mathrm{d}s=\mathrm{d}r'_t/r$, makes the pseudo-time the integral of the inverse radius along the trajectory; it is monotone along any trajectory that does not reach the origin, and the origin — where the physical slicing failed — is where the pseudo-time flow is defined. Two consequences follow by substitution: the potential's time integral becomes $\int V\,\mathrm{d}r'_t=-\kappa\int\frac{1}{r}\mathrm{d}r'_t=-\kappa\int\frac{1}{r}r\,\mathrm{d}s=-\kappa\int\mathrm{d}s$, a term linear in the pseudo-time with no $1/r$ — the singularity was the potential's coefficient, and the pseudo-time was chosen to cancel it. The kinetic term becomes $\frac{m}{2}\int\lvert\mathrm{d}\vec r/\mathrm{d}s\rvert^{2}\frac{1}{r}\mathrm{d}s$, which still carries an inverse radius in the measure of the new coordinate. The reparametrisation is a path-dependent relabeling along the $i r'_t$ direction, the same axis on which the phase exponent lies.

### 3. The KS map is a square root of the position

With $x_1=2(\varsigma_1\varsigma_3-\varsigma_2\varsigma_0)$, $x_2=2(\varsigma_1\varsigma_0+\varsigma_2\varsigma_3)$, $x_3=\varsigma_1^{2}+\varsigma_2^{2}-\varsigma_3^{2}-\varsigma_0^{2}$, the map is surjective onto $\mathbb{R}^{3}$ and two-to-one away from the origin. A direct expansion gives the boxed norm identity $r=\lvert\vec r\rvert=\varsigma_1^{2}+\varsigma_2^{2}+\varsigma_3^{2}+\varsigma_0^{2}=\lvert\vec\varsigma\rvert^{2}=\langle\varsigma\rangle_\natural$. The Jacobian satisfies $J^{\mathsf T}J=4N(\varsigma)(I-\vec u\vec u^{\mathsf T})$ with $\vec u\propto(\varsigma_2,-\varsigma_1,-\varsigma_0,\varsigma_3)$: three eigenvalues $4N(\varsigma)$ and one null direction, the latter being the redundant direction of the two-to-one map, whose constraint is $\varsigma_2\mathrm{d}\varsigma_1-\varsigma_1\mathrm{d}\varsigma_2-\varsigma_0\mathrm{d}\varsigma_3+\varsigma_3\mathrm{d}\varsigma_0=0$. Hence the conformal identity $\lvert\mathrm{d}\vec r\rvert^{2}=4N(\varsigma)\lvert\mathrm{d}\varsigma\rvert^{2}$, checked numerically on random $\varsigma$: the eigenvalues are $0,4N(\varsigma),4N(\varsigma),4N(\varsigma)$ to machine precision, with the kernel direction as stated. The algebraic reading is that the KS map is a square root of the position: $r=\langle\varsigma\rangle_\natural$ says the Euclidean radius, and with it the position up to the map's involution, is the quaternion norm of $\varsigma$.

### 4. The transformed action is a four-dimensional oscillator

Substituting both transformations cancels the inverse norm exactly, $\frac{m}{2}\int\lvert\mathrm{d}\vec r/\mathrm{d}s\rvert^{2}\frac{1}{r}\mathrm{d}s=\frac{m}{2}\int4N(\varsigma)\lvert\mathrm{d}\varsigma/\mathrm{d}s\rvert^{2}\frac{1}{\langle\varsigma\rangle_\natural}\mathrm{d}s=2m\int\lvert\mathrm{d}\varsigma/\mathrm{d}s\rvert^{2}\mathrm{d}s$, and the fixed-energy term contributes $-E\int\langle\varsigma\rangle_\natural\mathrm{d}s$. So the boxed result is $S\to\int\mathrm{d}s[2m\lvert\mathrm{d}\varsigma/\mathrm{d}s\rvert^{2}-E\langle\varsigma\rangle_\natural-\kappa]$, the action of an isotropic harmonic oscillator in four dimensions, with $-E$ the restoring coefficient. The Coulomb Green's function is then obtained from the oscillator's Mehler kernel: the oscillator is the one nontrivial kernel exactly known and exactly integrable, and the transformation arranges that the singular problem be equivalent to it.

### 5. What the algebra supplies, imports, and does not supply

| Status | Content |
| --- | --- |
| supplied, recomputed here | the Coulomb potential as a central scalar $V(r)e_t\in\mathbb{B}_C$; the pseudo-time as a relabeling of $i r'_t$; the KS map as the square root of the position |
| imported, left visible | the Duru–Kleinert transformation and its choice of pseudo-time; the KS map's surjectivity and two-to-oneness; the reduction to the oscillator; the Mehler kernel; the fixed-energy Jacobi action |
| not supplied | the functional measure and its transformation law |

The measure is the gap: the transformation is a change of the integration variable — time-dependent, path-dependent and nonlinear in the coordinate — and a change of variable in a functional integral carries a Jacobian, which is exactly the object the algebra does not provide. So the article establishes an interpretation of the Coulomb problem as a central-scalar configuration and of the transformation as algebraic operations, and it does not claim to derive the measure or the transformation itself.

## Five-Sentence Summary

1. The Coulomb potential is a central scalar whose $1/r$ singularity the short-time slicing cannot handle.
2. A path-dependent pseudo-time $\mathrm{d}r'_t=r\,\mathrm{d}s$ turns the potential into a constant and leaves only an inverse radius in the kinetic measure.
3. The KS map removes that radius, its norm identity making the position the square root of the quaternion norm.
4. The transformed action is that of a four-dimensional isotropic oscillator, whose Mehler kernel gives the Coulomb Green's function.
5. The algebra supplies the readings, imports the transformation, and does not supply the measure.

## One-Sentence Version

The Coulomb path integral is made harmonic by a pseudo-time and the KS square root of the position, and the algebra reads both operations without supplying the measure.

## What This Simplification Omits

- The derivation of the short-time failure term by term; the operator-side companion articles' results; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the failure of the slicing with its length scale; the pseudo-time and its two consequences; the KS map with the norm and Jacobian identities and their machine-precision check; the transformed action; and the supplied/imported/not-supplied ledger.
