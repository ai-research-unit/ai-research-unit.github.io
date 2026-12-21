# __The Eigenspinor: The Lorentz Rotor as a Function of Proper Time (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-eigenspinor-the-lorentz-rotor-as-a-function-of-proper-time.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Lorentz rotor need not be a fixed transformation: for each event $\tau$ (the proper time) on a particle's worldline there is a rotor $\tilde U(\tau)$ — the *eigenspinor* — that carries the rest four-momentum to the laboratory four-momentum, and it obeys one linear equation whose rate, once identified with the field, gives the Lorentz force in one line.

## The Load-Bearing Ideas

### 1. Definition: the four-momentum is quadratic in the rotor

The four-momentum of a particle of rest mass $m$ is $\tilde{P}_\Phi=m\tilde V_\Phi$, with $\tilde V_\Phi=\gamma(i\,e_t+\vec v)=\cosh\theta_{\mathrm{rap}}(i\,e_t+\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})$ the four-velocity ($\gamma=\cosh\theta_{\mathrm{rap}}$ the Lorentz factor, $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ the velocity); it lies in the material sector $\mathbb{B}_\Phi$ and its biquaternion norm is fixed, $\langle\tilde{P}_\Phi\rangle_{\natural}=\tilde{P}_\Phi\tilde{P}_\Phi^{\natural}=-m^{2}$. The *eigenspinor* of the worldline is the rotor $\tilde U(\tau)$ carrying the rest four-momentum to the lab four-momentum,

$$
\tilde{P}_\Phi(\tau)=\tilde U(\tau)\bigl(im\,e_t\bigr)\tilde U(\tau)^{*} .
$$

The rest four-momentum $im\,e_t$ is central, so the definition reads $\tilde{P}_\Phi=im\,\tilde U\tilde U^{*}$: the whole of the velocity is carried by the product $\tilde U\tilde U^{*}$. The rotor has eight parameters, of which four are fixed by unit norm and one by the choice of rest frame, so the three independent components of the velocity are carried by the rotor — which is why it is the natural dynamical variable of the worldline.

### 2. The sign, and what is read off

For a pure boost of rapidity $\theta_{\mathrm{rap}}$ along the unit vector $\vec u$,

$$
\tilde U=\cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t-i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u,
$$

which is the *quaternion conjugate* of the lab-to-moving boost biquaternion $\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$. The sign is fixed by the definition: the eigenspinor carries the rest frame to the laboratory, so it is the inverse of the lab-to-moving rotor, and $\tilde U^{\natural}=\tilde U^{-1}$ for a unit rotor.

For this boost the rotor is Hermitian, $\tilde U^{*}=\tilde U$, and of unit norm, so $\tilde U\tilde U^{*}=\tilde U^{2}=\cosh\theta_{\mathrm{rap}}(e_t-i\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})$, hence $\tilde{P}_\Phi=im\,\tilde U^{2}=im\cosh\theta_{\mathrm{rap}}(e_t-i\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})=m(\cosh\theta_{\mathrm{rap}}\,i\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})$ — that is, $\tilde{P}_\Phi=m\tilde V_\Phi$ with $\vec v=\beta\vec u$. So the four-velocity and the Lorentz factor are read off by $\tilde V_\Phi=i\,\tilde U\tilde U^{*}$ and $\gamma=\mathrm{Sc}(\tilde U\tilde U^{*})$, or component by component from $\tilde{P}_\Phi=m\tilde V_\Phi$.

The eigenspinor is not unique. It is defined up to the two-element kernel $\tilde U\to-\tilde U$ of the covering map $SL(2,\mathbb{C})\to SO_{+}(1,3)$, removed by the branch convention $\mathrm{Sc}(\tilde U)>0$, and up to a residual rotation of the rest frame, $\tilde U\to\tilde U\tilde u$ with $\tilde u$ a unit rotor built from the spatial units alone, which leaves $\tilde U\tilde U^{*}$ unchanged; the second freedom is physical — the orientation of the spin axes of the rest frame — and neither freedom affects the four-momentum. Equivalently, the two eigenprojections of the momentum, $\tilde\Pi_{\mathrm{id},++}=\frac12(e_t- i\vec u_p),\quad \tilde\Pi_{\mathrm{id},--}=\frac12(e_t+ i\vec u_p)$, are left invariant by the boost, because it commutes with its own axis and with $e_t$: the eigenspinor moves the spin frame and not the momentum projectors, and it is best read as the transport of the spin frame.

Under a change of frame by a fixed Lorentz rotor $\tilde U_{\mathrm{lor}}$, the eigenspinor transforms one-sidedly, $\tilde U_2=\tilde U_{\mathrm{lor}}\tilde U$ — the spinor law, not the two-sided four-vector law — and the two are consistent, since $\tilde P_{\Phi,2}=(\tilde U_{\mathrm{lor}}\tilde U)(im\,e_t)(\tilde U_{\mathrm{lor}}\tilde U)^{*}$.

### 3. One linear equation, and which rates are allowed

Suppose the eigenspinor evolves linearly,

$$
\frac{d\tilde U}{d\tau}=\tfrac12\,\vec\Omega_{\mathrm{LT}}\,\tilde U,
$$

with $\vec\Omega_{\mathrm{LT}}$ (the *rotation rate* of the worldline) a fixed pure element of the algebra. Differentiating the four-momentum, with $im\,e_t$ central, gives

$$
\frac{d\tilde{P}_\Phi}{d\tau}=im\Bigl(\frac{d\tilde U}{d\tau}\tilde U^{*}+\tilde U\Bigl(\frac{d\tilde U}{d\tau}\Bigr)^{*}\Bigr)=\tfrac12\bigl(\vec\Omega_{\mathrm{LT}}\tilde{P}_\Phi+\tilde{P}_\Phi\vec\Omega_{\mathrm{LT}}^{*}\bigr),
$$

and the right-hand side is exactly the material-sector projection of $\vec\Omega_{\mathrm{LT}}\tilde{P}_\Phi$, since $\tilde{P}_\Phi^{*}=-\tilde{P}_\Phi$ and $P_{\mathbb{B}_\Phi}(\tilde Q)=\frac12(\tilde Q-\tilde Q^{*})$. Hence the evolution equation implies the covariant equation of motion

$$
\frac{d\tilde{P}_\Phi}{d\tau}=P_{\mathbb{B}_\Phi}\bigl(\vec\Omega_{\mathrm{LT}}\tilde{P}_\Phi\bigr).
$$

A rate with a scalar part destroys the norm and with it the mass shell: for a trial rate $\tilde Q=\tilde Q_0+\vec V$ with $\tilde Q_0$ central and $\vec V$ a pure vector,

$$
\frac{d}{d\tau}\langle\tilde U\rangle_{\natural}=\tfrac12\bigl(\tilde Q+\tilde Q^{\natural}\bigr)=\tilde Q_0,
$$

because a pure vector is anti-fixed by quaternion conjugation, $\vec V^{\natural}=-\vec V$. Norm preservation is therefore exactly the condition that the rate have no scalar part: the physical rate is the pure element $\vec\Omega_{\mathrm{LT}}\in\mathbb{B}_V$ with $\vec\Omega_{\mathrm{LT}}^{\natural}=-\vec\Omega_{\mathrm{LT}}$, the condition under which $\langle\tilde{P}_\Phi\rangle_{\natural}=-m^{2}$ is preserved along the flow. It is the biquaternion form of the Minkowski orthogonality $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde{P}_\Phi^{\natural}+\tilde{P}_\Phi\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^{\natural}=0$.

### 4. The field is the rotation rate

With the field-strength biquaternion $\tilde F=i\vec E-\vec B$ (pure vector: $\vec E$ the electric field as imaginary vector part, $\vec B=\mu\vec H$ the magnetic field as real vector part up to the factor of the speed), the rate of a charge $q$ in this field is the single identification

$$
\vec\Omega_{\mathrm{LT}}=-\frac{q}{m}\Bigl(i\vec E+\vec B\Bigr)=-\frac{q}{m}\,\tilde F^{*},
$$

with $\tilde F^{*}=i\vec E+\vec B$; the rate is a pure vector, so it preserves the norm, and the minus sign is fixed by using the rest-to-lab eigenspinor. Substituting into the equation of motion gives

$$
\frac{d\tilde{P}_\Phi}{d\tau}=-\frac{q}{m}P_{\mathbb{B}_\Phi}\bigl(\tilde F^{*}\tilde{P}_\Phi\bigr)=-q\,P_{\mathbb{B}_\Phi}\Bigl(\Bigl(i\vec E+\vec B\Bigr)\tilde V_\Phi\Bigr),
$$

which is the Lorentz four-force

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=i\gamma q\bigl(\vec E\cdot\vec v\bigr)e_t+\gamma q\bigl(\vec E+\vec v\times\vec B\bigr).
$$

Consistency with the product formula: the companion articles write $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=-qZ\,P_{\mathbb{B}_\Phi}(\tilde V_\Phi\tilde F)$, with the velocity on the *left* and $\tilde F$ itself rather than $\tilde F^{*}$, while the eigenspinor route puts the field on the left and uses the conjugate. The two expressions look different but are equal — both reproduce the same component form, and their difference is a genuine algebraic identity, not an approximation. What the eigenspinor supplies is not a new formula for the force but the *linear* object: the rotor whose quadratic product is the four-momentum and whose rate is the field.

### 5. The eigenframe, the closed form, and the precession

The eigenspinor carries the rest frame, so its images of the rest-frame axes with $\mathcal{E}_0=ie_t$ and $\mathcal{E}_{\imath}=\vec e_{\imath}$ are the particle's own frame in the laboratory,

$$
\tilde{E}_{\Phi,(\imath)}(\tau)=\tilde U(\tau)\,\mathcal{E}_{\imath}\,\tilde U(\tau)^{*}\in\mathbb{B}_\Phi ,
$$

with time leg $\tilde{E}_{\Phi,(0)}=i\tilde U\tilde U^{*}$ satisfying $\tilde{E}_{\Phi,(0)}=\tilde V_\Phi$; the three spatial images are the boosted axes, orthonormal in the Minkowski sense, turning with the same rate. The eigenspinor is thus a *tetrad* whose time axis is the four-velocity — a frame field along the worldline, with the four-momentum its time leg rescaled by $m$ — and that is what separates it from an ordinary fixed rotor, which gives one tetrad only.

When the field is constant the rate is constant and the equation integrates immediately,

$$
\tilde U(\tau)=\exp\Bigl(\tfrac12\vec\Omega_{\mathrm{LT}}\tau\Bigr)\tilde U(0),\qquad \tilde{P}_\Phi(\tau)=\tilde U(\tau)\bigl(im\,e_t\bigr)\tilde U(\tau)^{*} :
$$

both factors are rotors, since a pure vector's exponential is a unit rotor, so the flow stays on the norm shell; in a purely electric or purely magnetic field the exponential is a boost or a rotation, and in a general uniform field a boost composed with a rotation, the worldline being the corresponding screw.

What precesses is the frame the eigenspinor carries, at the rate of the rotor: the vector part of $\vec\Omega_{\mathrm{LT}}$ is the instantaneous rotation and its modulus the rate at which the frame turns per unit proper time. In a purely magnetic field, with $\vec E=0$, the rate is $\vec\Omega_{\mathrm{LT}}=-(q/m)\vec B$, real and pure, so the exponential is a real unit quaternion — a spatial rotation of angle $\lvert\vec\Omega_{\mathrm{LT}}\rvert\tau$ about $\vec B$ — and the frame precesses about the field at the cyclotron frequency

$$
\omega_{\mathrm{cyc}}=\frac{qB}{m},
$$

with the velocity turning with it; for an electron the sign is negative, and frame and velocity turn the same way. In a general uniform field the rotation part of the rotor is the precession of the *frame*, not of the velocity: the frame turns by the composition of the velocity's turn with the Thomas–Wigner rotation of the boost that carries the rest frame onto the worldline, the two differing by exactly the gyration accumulated per unit proper time — which is why a spinning particle in a storage ring precesses faster than its momentum turns. The precession is therefore not a separate effect bolted onto the rotor: it is the imaginary part of the rotor's logarithm, and the closed form already contains it, $\log\tilde U=\frac12\vec\Omega_{\mathrm{LT}}\tau+\log\tilde U(0)$, whose pure-vector part is the rotation and whose scalar part the rapidity.

## What the Algebra Supplies and What It Only Transcribes

| supplied by the algebra | only transcribed |
|---|---|
| the linear evolution equation; closure of the flow under a scalar-part-free rate; the identity $d\tilde P_\Phi/d\tau=P_{\mathbb{B}_\Phi}(\vec\Omega_{\mathrm{LT}}\tilde P_\Phi)$; norm conservation; the closed form in a uniform field | the eigenspinor itself, standard relativistic mechanics in geometric-algebra dress (Baylis; Hestenes uses the same object as the rotor part of the Dirac spinor), plus the $i r'_t$ convention and the dictionary to the companion articles |

The earlier articles stop where the force is shown to be *not* $\mathrm{Re}(\tilde F\tilde V_\Phi)$ or any single product of $\tilde F$ with $\tilde V_\Phi$, the obstruction lying in the two duality halves of the field; the eigenspinor does not contradict that and does not remove it — it gives the force a clean *linear* source instead, the rate and the rotor. Whether the eigenspinor should be presented as the primary formulation of the relativistic particle, with the product formula as a derived corollary, is left open; the two statements are consistent.

## What the Article Does Not Claim

- The eigenspinor is not new physics and not this series' invention: it is standard relativistic mechanics transcribed into the $i r'_t$ convention.
- The obstruction to a clean product formula for the force is not removed, only routed around differentially.
- No intrinsic spin is carried: the eigenspinor here carries only the orbital frame, and a spinning particle needs a second rotor or spinor variable coupled to the same rate.
- The closed form holds for constant $\vec\Omega_{\mathrm{LT}}$ only; for a varying field the rotor is a path-ordered exponential.
- No convention is fixed for the residual rest-frame rotation, which is a redundancy classically and a physical degree of freedom once spin is included.

## Five-Sentence Summary

1. The eigenspinor is the proper-time-dependent rotor carrying the rest four-momentum $im\,e_t$ to the lab four-momentum, so the velocity is the quadratic product $\tilde U\tilde U^{*}$ and the three velocity components sit in the rotor's eight parameters.
2. Its sign is fixed by carrying rest to lab — the quaternion conjugate of the lab-to-moving boost — it is defined up to a sign branch and a residual rest-frame rotation, and it transforms one-sidedly under a change of frame.
3. A linear evolution with a scalar-part-free rate gives the covariant equation $d\tilde P_\Phi/d\tau=P_{\mathbb{B}_\Phi}(\vec\Omega_{\mathrm{LT}}\tilde P_\Phi)$ and preserves the norm, hence the mass shell.
4. The identification $\vec\Omega_{\mathrm{LT}}=-(q/m)\tilde F^{*}$ turns that equation into the Lorentz four-force, equal to but differently arranged from the product formula.
5. The eigenspinor is a tetrad along the worldline, its closed form in a uniform field stays on the norm shell, and the precession of the frame — cyclotron frequency $qB/m$ in a purely magnetic field, with the Thomas–Wigner difference in general — is the imaginary part of the rotor's logarithm.

## One-Sentence Version

Giving the Lorentz rotor a proper-time dependence turns the four-momentum into a quadratic function of it, makes the equation of motion linear with the field as the rotation rate, and yields the Lorentz force and its precession from one closed form.

## What This Simplification Omits

- The introduction's survey of the companion articles, the open questions on intrinsic spin, the quantum eigenspinor, non-uniform fields, the rest-frame representative and the rate as a potential, and the Summary of Notation and Further Reading.

Kept: the definition with the central-factor remark and the parameter count; the boost form with its sign and its conjugate relation, $\tilde U^{*}=\tilde U$, $\tilde U^{2}=\gamma(e_t-i\beta\vec u)$, the identity of $\tilde P_\Phi$ with $m\tilde V_\Phi$, and the read-off formulas; the two fixing conditions with $SL(2,\mathbb{C})\to SO_{+}(1,3)$; the eigenprojection remark; the one-sided law with its consistency check; the evolution equation, the differentiation, the projection $P_{\mathbb{B}_\Phi}$ and the equation of motion; the scalar-part argument with $\vec V^{\natural}=-\vec V$, the pure rate condition and the orthogonality link; $\tilde F=i\vec E-\vec B$, the rate with its sign and $\tilde F^{*}$, the force derivation and the full component form; the consistency with $-qZ\,P_{\mathbb{B}_\Phi}(\tilde V_\Phi\tilde F)$ and its non-approximation status; the tetrad; the closed form and the screw; the precession, $\omega_{\mathrm{cyc}}=qB/m$, the Thomas–Wigner distinction, and the logarithm reading; and all five disclaimers.
