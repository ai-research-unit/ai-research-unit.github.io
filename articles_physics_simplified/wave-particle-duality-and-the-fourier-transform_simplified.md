# __Wave–Particle Duality and the Fourier Transform (simplified)__

----> <a href="../articles_physics/wave-particle-duality-and-the-fourier-transform.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The paradox is a change of basis mistaken for a change of object: the wave and particle descriptions are Fourier transforms of each other, the transform is unitary, and the duality is the statement that one form of the algebra gives a conserved count in space and time while the other gives a fixed surface in wave-number space.

**Symbols:** $\tilde\nabla_\Phi$ the biquaternion gradient; $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ the d'Alembertian; $\tilde\Upsilon_\Phi=i\nu_t^{\prime}e_t+\vec\nu_\Phi$ the wave-number element, with $\nu_t^{\prime}$ the time wave number, $\vec\nu_\Phi$ the spatial wave number and $\nu_m$ the mass wave number, all inverse lengths; $\natural$ the quaternion conjugate; $\mathrm{Sc}$ the scalar part; $\rho$ and $\vec J$ the density and current; $\omega$ the angular frequency; $\tilde\Xi$ the state; $\theta_{\mathrm{pwt}}$, $\theta_{\mathrm{rst}}$, $\theta_{\mathrm{pha}}$ the plane-wave, rest and phase angles; $\epsilon$ the degradation parameter; $L$ a length.

## The Load-Bearing Ideas

### 1. Differentiation is infinitesimal translation, and the transform is the basis in which it is a number

A derivative does not belong to a function; it belongs to the pair of a function and a basis, and in the exponential basis $\partial_x\mapsto2\pi i\nu_\Phi$, so $\partial_x^2+a\partial_x+b\mapsto-(2\pi\nu_\Phi)^2+2\pi ia\nu_\Phi+b$.

A constant-coefficient linear equation is therefore two equations at once — a differential equation in the position basis and an algebraic one in the wave-number basis — the same equation, joined by a unitary map, so norms, inner products and expectation values cross unchanged.

In this algebra the label is an element, not a number: on the material sector $\tilde\nabla_\Phi\mapsto2\pi i\tilde\Upsilon_\Phi$ with $\tilde\Upsilon_\Phi=i\nu_t^{\prime}e_t+\vec\nu_\Phi$ and $\tilde\Upsilon_\Phi^{\natural}=i\nu_t^{\prime}e_t-\vec\nu_\Phi$, and the d'Alembertian becomes a scalar because the product $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_t^{\prime2}+\nu_\Phi^2$ is the quaternion norm and hence central. On a particle the norm is $-\nu_m^2$, giving $\nu_t^{\prime2}=\nu_\Phi^2+\nu_m^2$ — the mass shell read as a right triangle.

The corpus's whole wave-number notation rests on that one centrality, and two standard qualifications bound it: a coefficient varying in space has a convolution for an image, which is the method's limit rather than a defect; and the transform is not a dynamics — it carries an equation to an equivalent equation and says nothing about which description applies.

### 2. Two quadratic structures, and their distinctness is the claim

| | element form | gradient form |
|---|---|---|
| object | $\tilde\Xi^{\dagger}\tilde\Xi$ | $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ |
| what it is | the Hermitian form | the quaternion norm |
| on the state module | positive definite | identically zero |
| differential statement | $\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec J=0$ | $(\Box_\Phi-4\pi^2\nu_m^2)\tilde F=0$ |
| transformed statement | $\omega\tilde\rho-2\pi\vec\nu_\Phi\cdot\tilde{\vec J}=0$ | $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^2$ |
| what it names | a conserved count | a fixed surface |
| what it counts | particles | wave crests |
| its limit | a second-order equation has no such density | a level with no real preimage |

The distinctness runs both ways: the quaternion norm vanishes on the state module, so it cannot carry the particle arm; and the Hermitian form cannot carry the wave arm, because on the same wave-number element it reads $\nu_t^{\prime2}+\nu_\Phi^2$ while the norm reads $-\nu_t^{\prime2}+\nu_\Phi^2$.

Read together, the table is the duality: one form gives a number conserved in space and time, the other a number constant in wave-number space — the first is what a particle is in this algebra, a conserved count; the second is what a wave is, a fixed level.

### 3. The switch, in one step

Transforming the continuity equation in space and time, with the corpus's plane wave $\exp(i(2\pi\vec\nu_\Phi\cdot\vec r-\omega r'_t))$, gives $\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec J=0\mapsto-i\omega\tilde\rho+2\pi i\vec\nu_\Phi\cdot\tilde{\vec J}=0\iff\omega\tilde\rho-2\pi\vec\nu_\Phi\cdot\tilde{\vec J}=0$. The angle is $\theta_{\mathrm{pwt}}$, a real frequency times a real interval, hence real; the image carries $\omega$, not $\nu_t^{\prime}$, since $\nu_t^{\prime}=\omega/(2\pi)$ and the derivative is what turns it into $\omega$.

The derivative has become a dot product: the current element $\tilde J_\Phi$ and the wave-number element $2\pi\tilde\Upsilon_\Phi$ have vanishing scalar pairing at each point of wave-number space. And $(\Box_\Phi-4\pi^2\nu_m^2)\tilde F=0\mapsto(-4\pi^2\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}-4\pi^2\nu_m^2)\tilde F=0$: the operator becomes a number that multiplies rather than differentiates, and on shell the bracket vanishes and the equation holds for every $\tilde F$ — the algebraic form of "the field is a superposition of on-shell plane waves".

Neither image is an equation for the state alone, because the transform of $\rho$ is not the product of the transforms of $\tilde\Xi$ and $\tilde\Xi^{\dagger}$ but their convolution. The switch is not a physical process: no measurement performs it, no time evolution is involved, and the physical content is that neither description is privileged.

### 4. The Schrödinger case, and the one place the wave arm is not a level set

With $\frac{1}{2\pi}=m/(2\pi\nu_m)$ and $r'_t=t$, the corpus's $\frac{i}{2\pi}\partial_{r'_t}\tilde\Xi=\tilde H_{\Psi,\mathrm{ham}}\tilde\Xi$ becomes, for a constant potential, $\frac{i}{2\pi}\partial_t\Xi_{\mathrm{wfn}}=-\frac{1}{8\pi^2\nu_m}\vec\nabla_\Phi^2\Xi_{\mathrm{wfn}}+V\Xi_{\mathrm{wfn}}\mapsto f_{\mathrm{frq}}=\frac{\nu_\Phi^2}{2m}+V$, and dividing by $\frac{1}{2\pi}$ leaves $E=p^2/(2m)+V$ with $E=f_{\mathrm{frq}}$ and $p=\nu_\Phi$.

The bookkeeping: the corpus counts energy from the rest energy, so $\nu_t^{\prime}-\nu_m-\frac{\nu_\Phi^2}{2\nu_m}=0\iff E-m=\frac{p^2}{2m}+V$, obtained by dividing the rest clock out with $e^{i\theta_{\mathrm{pha}}}=e^{-i\theta_{\mathrm{rst}}}\chi$ and $\theta_{\mathrm{rst}}=2\pi\nu_mr'_t$.

This is the one place where the wave arm is not a level set of a norm: the symbol is affine — one term linear in $\nu_t^{\prime}$ beside a term quadratic in $\nu_\Phi$ — while every quaternion norm is homogeneous of degree two in all four slots. The relation is true of a classical particle, a plane wave and every mode of the quantum field; what distinguishes the quantum case is not the relation but what it constrains. The relativistic case is the same move with a different symbol: $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi=0$ gives $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^2\iff\nu_t^{\prime2}-\nu_\Phi^2=\nu_m^2$, and with $\nu_t^{\prime}=E$ and $\vec\nu_\Phi=\vec p$ this is $E^2-|\vec p|^2=m^2$, nothing expanded and no limit taken.

### 5. Where the transcription stops, and the accuracy it reaches

The algebra is algebraic exactly when the coefficients are constant, and centrality is a separate question: the kernel is a scalar, so a constant left multiplier passes through the transform whether central or not — centrality buys not the algebra but the scalar-valuedness of the symbol.

| coefficient | image of the operator | what the equation becomes |
|---|---|---|
| constant and central | a number | a scalar algebraic equation |
| constant and non-central | an element whose norm is a number | algebraic, with the shell translated |
| polynomial in position, degree $n$ | an $n$-th order derivative in the wave number | a differential equation closed by a finite recursion |
| varying in space, not polynomial | a convolution | no multiplier, so no algebraic form |
| periodic in space | a finite matrix | an algebraic eigenvalue problem |

The boundary has rungs and the rung is the degree: a polynomial coefficient of degree $n$ multiplies the transformed equation by a polynomial of degree $n$ in $\nu_\Phi$. Off the ladder nothing closes — $1/r$ transforms to a multiple of $(2\pi\nu_\Phi)^{-2}$, an image of infinite order — and a field strength, being a derivative of a potential, is the varying case, which is why the transform cannot produce a Lorentz force. The periodic row is the useful one: periodicity folds the wave number onto finitely many representatives and gives a $q\times q$ matrix, which is why lattice problems close.

The accuracy: the arithmetic closes at $4.4\times10^{-17}$ and the operator identity at $1.0\times10^{-13}$; on a torus of side $2\pi$ with $N=64$ samples the continuity equation holds pointwise to $1.7\times10^{-13}$ relative and its transform to $4.4\times10^{-17}$; the non-central shift $s(\tilde\Upsilon_\Phi+\kappa\tilde A_\Phi)=s(\tilde\Upsilon_\Phi)+2\kappa\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde A_\Phi^{\natural})+\kappa^2s(\tilde A_\Phi)$ is verified to $5.6\times10^{-17}$, and on the commensurate modes $3,4,5$ the mass-shell identity holds exactly.

### 6. When the wave dies, the count survives

With the state written as amplitude and phase, dropping the quantum potential $\digamma_{\mathrm{qnt}}$ turns a second-order equation into a first-order one, and the parameter measuring the degradation is $\epsilon=1/(2\pi\nu_\Phi L)$, while the conservation law does not degrade at all — it was not an approximation of the wave description but the element description, which does not depend on the phase.

For the electron at $\beta=0.01$, $\nu_m=1.670\times10^{-23}$ and $\nu_\Phi=1.670\times10^{-25}$, so at $L=2.468\times10^{25}$ the parameter is $\epsilon=3.86\times10^{-2}$; the Gaussian ratio agrees with a fourth-order difference of the quantum term at one hundred values to $1.4\times10^{-6}$, so the term that is dropped is measured rather than asserted.

The count survives the limit and the phase does not; a trajectory is a single characteristic of the flow, not the flow itself.

## Five-Sentence Summary

1. Wave–particle duality is a unitary change of basis, since $\partial_x\mapsto2\pi i\nu_\Phi$ turns a constant-coefficient differential equation into an algebraic one in the wave-number basis.
2. The algebra carries two quadratic structures — the Hermitian form, positive definite on the state module and naming a conserved count, and the quaternion norm, identically zero there and naming a fixed surface — and their distinctness is the claim.
3. The transform carries the continuity equation to $\omega\tilde\rho-2\pi\vec\nu_\Phi\cdot\tilde{\vec J}=0$ and the d'Alembertian to the number $-4\pi^2\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}$, verified to $4.4\times10^{-17}$ and $1.0\times10^{-13}$.
4. The Schrödinger equation reduces to $E=p^2/(2m)+V$ and the Klein–Gordon equation to $\nu_t^{\prime2}-\nu_\Phi^2=\nu_m^2$, the one case where the wave arm is an affine rather than a homogeneous level set.
5. The transcription is algebraic only for constant coefficients, with the rung given by the polynomial degree, and under the non-quantum limit the wave degrades at $\epsilon=3.86\times10^{-2}$ for the electron while the conserved count does not.

## One-Sentence Version

The two descriptions are Fourier transforms of one object, so nothing is created or destroyed; the particle arm is the Hermitian form's conserved count and the wave arm is the quaternion norm's fixed level set, joined by a unitary switch whose arithmetic closes at $4.4\times10^{-17}$.

## What This Simplification Omits

- The introduction's account of what is standard and what is the algebra's, the element and gradient forms presented separately, the derivation of each row, the placement table of the eleven corpus articles on either arm, the Maxwell cokernel discussion, the limits section's list of cautions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the derivative-as-translation statement with both images; the element and norm formulas; the mass-shell right triangle; the varying-coefficient and no-dynamics qualifications; the two-forms table in full; the mutual-exclusion argument; the transform of continuity with the plane-wave sign and the $\omega$-versus-$\nu_t^{\prime}$ bookkeeping; the orthogonality and the operator-to-number step with the on-shell remark; the convolution caution; the switch-is-not-a-process statement; the Schrödinger reduction with both displays and both angles; the affine-symbol exception; the Klein–Gordon mass shell; the five-row coefficient table; the degree ladder with the $1/r$ and field-strength cases; all the precision figures and the commensurate $3,4,5$ exactness; the degradation with $\epsilon$ and all three electron numbers.
