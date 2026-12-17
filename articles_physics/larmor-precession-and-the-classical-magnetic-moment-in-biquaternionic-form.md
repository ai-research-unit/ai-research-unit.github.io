# __Larmor Precession and the Classical Magnetic Moment in Biquaternionic Form__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics_simplified/larmor-precession-and-the-classical-magnetic-moment-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

A magnetic moment placed in a magnetic field experiences a torque, and a torque on a moment that is rigidly tied to an angular momentum makes the momentum precess. This is the **Larmor precession**, and it is the simplest motion of an intrinsic magnetic moment. Its frequency, the **Larmor frequency** $\omega_L = |\gamma|B$, is fixed by the gyromagnetic ratio $\gamma$ of the system, and it is the quantity on which magnetic resonance, the Einstein–de Haas and Barnett effects, and the classical account of the gyromagnetic factor all rest.

This article treats the magnetic moment and its precession as **classical** and **non-quantum** objects. The moment is the moment of a current distribution, or an intrinsic moment attributed to the body; it is a vector in the material sector, and its equation of motion is the classical torque equation. Nothing in the article requires a spinor, a Hilbert space, or a quantum state. The quantum treatment of the same precession — the evolution of an idempotent under a Hermitian Hamiltonian, and the pairing formula that gives $\langle S_x\rangle(r'_t)$ — is the subject of the companion articles *Spin-1/2 Quantum Physics in Biquaternionic Form* and *Exercise: Spin Precession in a Magnetic Field*; it is cited here and not reproduced.

The biquaternion algebra contributes three things to the classical subject, and they are the reason the article is in this framework rather than in three-vector notation. First, the moment and the field are both pure real quaternions, and a **single quaternion product** yields the two bilinears of the magnetic coupling at once: its scalar part is the energy $-\vec\mu\cdot\vec B$, and its vector part is the torque $\vec\mu\times\vec B$. Second, the precession equation acquires the form of a **commutator**, $d\vec\mu/dr'_t = \tfrac{1}{2}[\vec\mu,\vec\omega_G]$, which is the classical Poisson-bracket evolution realized inside the algebra. Third, the solution is a **rotor conjugation**, $\vec\mu(r'_t) = \tilde u(r'_t)\,\vec\mu(0)\,\tilde u(r'_t)^{*}$, with a unit real quaternion whose half-angle is the same half-angle that appears throughout the series. The third point is what ties this article to the two that follow it: the rotor is the same object in the classical and in the spin-$\tfrac{1}{2}$ description, which is why the classical moment and the intrinsic moment obey the same precession law.

The conventions are those of the foundational articles. The clock is the material length $r'_t=t$, so a precession equation reads $d\vec\mu/dr'_t=\gamma\,\vec\mu\times\vec B$ and the rotor's phase is $\gamma B r'_t/2$; $\vec\omega_L=-\gamma\vec B$ and $\vec\omega_G$ are angular frequencies in $\mathrm{rad}$. The biquaternion algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, the quaternion basis is $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$, and the scalar imaginary is $i$ (central, $i^2 = -1$). The material sector is the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ and the informational sector is the Hermitian subspace $\mathbb{B}_{\Psi}$, with $\mathbb{B} = \mathbb{B}_{\Phi} \oplus \mathbb{B}_{\Psi}$. The real-quaternion subspace $\mathbb{B}_{H}$ is the fixed space of complex conjugation, the home of the rotation rotors. The magnetic induction is $\vec B = \mu\vec H$, and the field strength is written in the canonical form $\tilde{F} = i\vec E - \vec B$ of the article *The Field-Strength Biquaternion and Its Invariants*.

## The Magnetic Moment of a Current Distribution

### Definition

For a steady current distribution of density $\vec j(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, the **magnetic moment** is

$$
\vec\mu = \frac{1}{2}\int \vec r\times\vec j\,d^3r .
$$

For a planar loop carrying current $I$ and bounding a vector area $\vec A$, the integral gives the elementary result

$$
\vec\mu = I\,\vec A,
$$

and for a charge $q$ moving on a circle of radius $\rho$ with angular frequency $\omega$, it gives

$$
\mu = \frac{1}{2}\,q\rho^2\omega .
$$

Both are the standard formulae of magnetostatics, and both will be used below. The moment is an **axial vector**: it is built from a cross product, so it changes sign under a reflection of space while a polar vector does not.

### The Moment as a Pure Real Quaternion

The axial vectors of the material sector are represented in the biquaternion algebra by the **pure real quaternions**,

$$
\vec\mu = \mu_1 \vec e_x + \mu_2 \vec e_y + \mu_3 \vec e_z \in \mathbb{B}_{H},
\qquad
\vec B = B_x \vec e_x + B_y \vec e_y + B_z \vec e_z \in \mathbb{B}_{H} .
$$

This is the same slot that carries the three real spatial directions $r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ of the material coordinate $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$, and it is the slot in which the magnetic field appears in the field-strength biquaternion $\tilde{F} = i\vec E - \vec B$. The moment and the induction are therefore elements of the *same* real subspace, and their bilinears can be formed with the ordinary quaternion product.

For a pure real quaternion $\vec a$ and a pure real quaternion $\vec b$, the quaternion product splits into a scalar and a vector part,

$$
\vec a\,\vec b = -\,\vec a\cdot\vec b\,e_t + \vec a\times\vec b,
$$

with the scalar part the negative of the dot product and the vector part the cross product. Applied to the moment and the induction, this one identity contains the whole of the classical magnetic coupling:

$$
\vec\mu\,\vec B = -\,\vec\mu\cdot\vec B\,e_t + \vec\mu\times\vec B.
$$

### The Moment of a Rigid Rotor

The classical moment of a body in rigid rotation is the case that fixes the gyromagnetic ratio. If the body rotates with angular velocity $\vec\omega$ and carries charge density $\rho_c$, the local current is $\vec j = \rho_c\,\vec\omega\times\vec r$, and the moment is

$$
\vec\mu = \frac{1}{2}\int \rho_c(\vec r)\,\vec r\times(\vec\omega\times\vec r)\,d^3r
= \frac{1}{2}\,\mathcal{M}\,\vec\omega,
$$

where

$$
\mathcal{M}_{ij} = \int \rho_c(\vec r)\left(r^2\delta_{ij} - r_i r_j\right)d^3r
$$

is the **charge inertia tensor**, the charge-weighted analogue of the mass inertia tensor

$$
I_{ij} = \int \rho_m(\vec r)\left(r^2\delta_{ij} - r_i r_j\right)d^3r .
$$

The mechanical angular momentum is $\vec L = I\,\vec\omega$. The two tensors are the entire classical input of the gyromagnetic problem: whether the ratio of the moment to the angular momentum is the orbital value $q/2m$ or something else is decided by whether $\mathcal{M}$ is proportional to $I$. That question is taken up in the article *The Classical Origin of g = 2 in Biquaternionic Form*; here it is enough to record that the moment of a rigid rotor is a pure real quaternion like any other axial vector.

### The Moment of a Spin

A body may also carry an **intrinsic** magnetic moment, one that is not the moment of any rigid motion of its charge. Such a moment is attributed to the body rather than computed from a current distribution, and it is the intrinsic case that the later articles of this subcategory treat. Its biquaternion representative is the vector slot with the central factor,

$$
i\,\vec\mu = \mu_{\imath}\,i \vec e_{\imath} = \mu_1\,i \vec e_x + \mu_2\,i \vec e_y + \mu_3\,i \vec e_z \in \mathbb{B}_{\Psi} ,
$$

the imaginary pure quaternion being the informational-sector twin of the real pure quaternion $\vec\mu = \sum_{\imath\in\{x,y,z\}} \mu_{\imath}\vec e_{\imath}$. The two descriptions are exchanged by multiplication by $i$, exactly as the two sectors are; both describe the same physical moment, and the choice between them is a choice of which sector's representative is being written. For a moment tied to an intrinsic angular momentum $\vec S$, the coefficient is the gyromagnetic ratio,

$$
\vec\mu = \gamma\,\vec S,
$$

and the precession law below is the same for the intrinsic and the convective moment.

## Energy and Torque

### The Two Bilinears of One Product

The coupling of a magnetic moment to a magnetic field is

$$
E = -\,\vec\mu\cdot\vec B,
$$

and the torque it exerts is

$$
\vec\tau = \vec\mu\times\vec B.
$$

In the biquaternion algebra both are read off the **same product** $\vec\mu\,\vec B$:

$$
E = \mathrm{S}\!\left(\vec\mu\,\vec B\right),
\qquad
\vec\tau = \mathrm{Vect}\!\left(\vec\mu\,\vec B\right),
$$

where $\mathrm{S}$ and $\mathrm{Vect}$ are the scalar and vector parts. The energy is the scalar part and the torque the vector part, and no second product is needed. This is the biquaternion form of the elementary fact that the magnetic interaction is a single bilinear of two axial vectors, whose symmetric part is the energy and whose antisymmetric part is the torque.

The energy has its minimum when the moment is aligned with the field, $E = -\mu B$, and its maximum when it is anti-aligned, $E = +\mu B$; the torque vanishes in both cases because $\vec\mu\times\vec B = 0$ there. These two alignments are the stable and unstable equilibria of the moment in the field, and the precession below is the motion about a tilted configuration, in which the energy is constant and the torque does no work.

### The Work and the Conservation of Energy

Because the torque is always perpendicular to the moment, $\vec\tau\cdot\vec\mu = 0$, and because the torque is also perpendicular to the field, the energy $E = -\vec\mu\cdot\vec B$ is conserved in a static uniform field:

$$
\frac{dU}{dr'_t} = -d\vec\mu/dr'_t\cdot\vec B = -\left(\gamma\,\vec\mu\times\vec B\right)\cdot\vec B = 0 .
$$

The magnitude of the moment is likewise conserved, since the equation of motion is a rotation; the biquaternion statement is that the biquaternion norm $\langle\vec\mu\rangle_{\natural} = \vec\mu\vec\mu^{\natural} = |\vec\mu|^2$ is constant. A moment of fixed length and fixed energy precesses on a cone about the field direction, and the next sections find the cone's angular frequency.

## The Larmor Equation

### Derivation from the Torque

The angular momentum of the system is $\vec S$, and the moment is tied to it by $\vec\mu = \gamma\vec S$. The torque equation $d\vec S/dr'_t = \vec\tau$ becomes

$$
d\vec S/dr'_t = \vec\mu\times\vec B = \gamma\,\vec S\times\vec B,
$$

and multiplying by $\gamma$ gives the equation for the moment itself:

$$
\boxed{\;d\vec\mu/dr'_t = \gamma\,\vec\mu\times\vec B = \vec\mu\times\left(\gamma\vec B\right)\;}.
$$

This is the **Larmor equation**. Its content is that the moment precesses about the field direction with angular velocity

$$
\vec\omega_L = -\,\gamma\,\vec B,
$$

the minus sign expressing the fact that the rotation sense is opposite to the field when $\gamma$ is positive. Equivalently, the moment rotates about $\vec B$ with angular frequency $\omega_L = |\gamma|\,B$, in the sense fixed by the sign of $\gamma$.

### The Biquaternion Commutator Form

The cross product in the Larmor equation is the vector part of a quaternion product, and the equation can therefore be written as a commutator. For pure real quaternions the commutator is twice the cross product,

$$
[\,\vec\mu,\vec\omega\,] = 2\,\vec\mu\times\vec\omega,
$$

so that, defining the **Larmor generator**

$$
\vec\omega_G = \gamma\,B_x\vec e_x + \gamma\,B_y\vec e_y + \gamma\,B_z\vec e_z = \gamma\,\vec B \in \mathbb{B}_{H},
$$

the Larmor equation reads

$$
\boxed{\;d\vec\mu/dr'_t = \tfrac{1}{2}\left[\,\vec\mu,\;\vec\omega_G\,\right]\;}.
$$

The equation of motion is thus an **inner derivation** of the algebra, $d\vec\mu/dr'_t = -\mathrm{ad}_{\vec\omega_G/2}(\vec\mu) = \mathrm{ad}_{\vec\omega_L/2}(\vec\mu)$. The Larmor generator $\vec\omega_G$ is the negative of the angular velocity $\vec\omega_L = -\gamma\vec B$ of the precession: the first is the element written in the bracket, the second generates the derivation, and the two are listed separately in the notation table. Its antisymmetry is manifest — a commutator changes sign when its arguments are exchanged — and its doubled scalar part vanishes, $2\,\mathrm{S}[\vec\mu,\vec\omega_G] = 0$, which is the algebraic statement that the rotation preserves the biquaternion norm.

This is the classical bracket form of the dynamics. The Hamiltonian of the moment in the field is $H = -\gamma\,\vec S\cdot\vec B$, and the classical evolution of any observable is $df/dr'_t = \{f,H\}$; the companion article *Similitudes Between the Poisson Bracket and the Quantum Commutator* shows that the components of angular momentum satisfy $\{S_i,S_j\} = \epsilon_{\imath\jmath\ell}S_{\imath}$, from which

$$
dS_{i}/dr'_t = \{S_i,H\} = -\gamma B_j\,\{S_i,S_j\} = -\gamma B_j\,\epsilon_{\imath\jmath\ell}S_{\imath} = \gamma\,(\vec S\times\vec B)_i,
$$

which is the Larmor equation again. The biquaternion commutator $\tfrac{1}{2}[\vec\mu,\vec\omega_G]$ is that Poisson bracket written in the algebra, and it is the same bracket that the quantum article realizes as $[\tilde{S}_{\Psi,i},\tilde{S}_{\Psi,j}] =i\,\frac{1}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,k}$.

### The Time-Dependence of the Moment

Writing the solution of the Larmor equation directly, the moment at time $r'_t$ is the initial moment rotated about the field direction by the angle $-\gamma B r'_t$:

$$
\vec\mu(r'_t) = \mathcal{R}\!\left(-\gamma B r'_t,\;\vec u_B\right)\vec\mu(0),
$$

where $\mathcal{R}(\theta,\vec u)$ is the right-handed rotation through $\theta$ about $\vec u$. For a moment initially making an angle $\theta_{\mathrm{mgn}}$ with the field, the component along the field is constant, $\mu_\parallel = \mu\cos\theta_{\mathrm{mgn}}$, and the transverse component rotates uniformly,

$$
\mu_\perp(r'_t) = \mu\sin\theta_{\mathrm{mgn}}\left(\cos\gamma B r'_t,\;-\sin\gamma B r'_t\right)
$$

in a right-handed basis whose third axis is $\vec u_B$. The signed rate $\gamma B$ carries the sense of the rotation and the Larmor frequency $\omega_L = |\gamma|B$ its magnitude; the motion is the uniform precession of a cone at that frequency.

## The Rotor Solution

### The Rotation Rotor

The rotor algebra is stated here explicitly, because the precession solution and the reciprocal effects of the following article are both written in it. A rotation through angle $\theta$ about the unit real axis $\vec u$ is produced by the **unit real quaternion**

$$
\tilde u(\theta,\vec u) = \cos\frac{\theta}{2}\,e_t + \sin\frac{\theta}{2}\;\sum_{\imath\in\{x,y,z\}} \vec u_{\imath} \vec e_{\imath}
= \exp\!\left(\frac{\theta}{2}\,\sum_{\imath\in\{x,y,z\}} \vec u_{\imath} \vec e_{\imath}\right),
$$

acting on a pure real vector by **rotor conjugation**,

$$
\vec v \;\longmapsto\; \tilde u\,\vec v\,\tilde u^{*} ,
\qquad
\tilde u\,\tilde u^{*} = e_t .
$$

The conjugation rotates $\vec v$ through the angle $\theta$ about $\vec u$ in the right-handed sense. Two elementary properties are used repeatedly. First, the rotor is normalized, $\langle\tilde u\rangle_{\natural} = \tilde u\tilde u^{\natural} = e_t$, so the conjugation preserves the biquaternion norm of every vector it acts on. Second, the half-angle makes the rotor a **double cover** of the rotation: $\tilde u(\theta + 2\pi,\vec u) = -\tilde u(\theta,\vec u)$, and the two rotors $\pm\tilde u$ produce the same rotation. The rotation group is therefore $\mathbb{B}_{H}^1/\{\pm e_t\}$, with $\mathbb{B}_{H}^1$ the group of unit real quaternions, which is $SU(2)$.

### The Precession as a Rotor

The Larmor precession is the rotor conjugation

$$
\boxed{\;\vec\mu(r'_t) = \tilde u_L(r'_t)\,\vec\mu(0)\,\tilde u_L(r'_t)^{*},
\qquad
\tilde u_L(r'_t) = \exp\!\left(-\,\frac{\gamma B r'_t}{2}\,\vec u_{B,k} \vec e_{\imath}\right)\;},
$$

with $\vec u_B = \vec B/B$ the field direction. Differentiating the rotor gives

$$
d\tilde u_L/dr'_t = -\,\frac{\gamma B}{2}\,\vec u_{B,k} \vec e_{\imath}\,\tilde u_L
= -\,\frac{1}{2}\,\vec\omega_G\,\tilde u_L,
\qquad \vec\omega_G = \gamma\,\vec B,
$$

and hence

$$
d\vec\mu/dr'_t = d\tilde u_L/dr'_t\,\vec\mu_0\,\tilde u_L^{*}
+ \tilde u_L\,\vec\mu_0\,\left(d\tilde u_L/dr'_t\right)^{*}
= \tfrac{1}{2}\left[\,\vec\mu(r'_t),\;\vec\omega_G\,\right],
$$

the commutator form of the previous section, recovered from the rotor. The rotor therefore **solves** the Larmor equation, and the solution is a one-parameter group of unit real quaternions generated by the field.

The angle swept by the rotor in time $r'_t$ is $\gamma B r'_t/2$, while the moment itself turns through $\gamma B r'_t$; the factor of two between the two angles is the same half-angle that makes the rotor a double cover, and it is the algebraic fact on which the account of the gyromagnetic factor rests. On the period of the motion, the moment returns to its initial direction after $r'_t = 2\pi/(\gamma B)$, while the rotor has turned through only $\pi$ and has changed sign; only after a second period does the rotor return to $+\tilde u_L$.

### The Sign and the Field Direction

The rotor $\tilde u_L(r'_t)$ rotates by the angle $-\gamma B r'_t$ about $\vec u_B$. For a proton, whose $\gamma$ is positive, the moment precesses in the negative sense about the field — clockwise when the field points toward the viewer — which is the standard Larmor sense. The inertia of the moment, in other words, carries it past the field direction rather than dragging it back, and the motion is a precession and not an alignment. The numerical values of the Larmor frequency are the standard ones: $\gamma_p/2\pi = 4.941\times10^{17}$ for the proton, so that a field of $1.165\times10^{-53}$ gives $\omega_L = 3.615\times10^{-35}$, and $\gamma_e/2\pi = 3.252\times10^{20}$ for the electron's spin.

## The Larmor Theorem

### The Rotating Frame

The precession law has a second interpretation, which is the content of the **Larmor theorem**. Consider a frame rotating with angular velocity $\vec\Omega$ with respect to the laboratory, and let $\vec\mu_{\mathrm{rot}}$ be the moment as seen in that frame. The moment in the laboratory is obtained by the rotor of the frame, $\vec\mu = \tilde u_\Omega\,\vec\mu_{\mathrm{rot}}\,\tilde u_\Omega^{*}$ with $\tilde u_\Omega = \exp(\tfrac{\Omega r'_t}{2}\,\vec u_{\Omega,k} \vec e_{\imath})$, and the derivative separates into the frame's own rotation and the additional motion seen in the frame,

$$
d\vec\mu/dr'_t = \tfrac{1}{2}\left[\vec\Omega,\vec\mu\right]
+ \tilde u_\Omega\left(d\vec\mu_{\mathrm{rot}}/dr'_t\right)\tilde u_\Omega^{*} ,
\qquad \vec\Omega = \sum_{\imath\in\{x,y,z\}} \Omega_{\imath} \vec e_{\imath} .
$$

Substituting the Larmor equation $d\vec\mu/dr'_t = \tfrac{1}{2}[\vec\mu,\vec\omega_G]$ and collecting the generator of the frame's own motion gives

$$
\tilde u_\Omega\,d\vec\mu_{\mathrm{rot}}/dr'_t\,\tilde u_\Omega^{*}
= \tfrac{1}{2}\left[\vec\mu,\,\vec\omega_G + \vec\Omega\right].
$$

If the frame rotates at exactly

$$
\vec\Omega = -\gamma\,\vec B = \vec\omega_L ,
$$

the right-hand side vanishes, and the moment is **at rest in the rotating frame**. This is the Larmor theorem: the effect of a uniform magnetic field on a magnetic moment is equivalent to a rotation of the frame at the Larmor frequency, and in that frame the moment is stationary.

### What the Theorem Does and Does Not Say

The theorem is exact for a single moment in a uniform field, and it extends to a collection of moments only when they share the same gyromagnetic ratio: the frame that is at rest for one value of $\gamma$ is not at rest for another, so a medium with several species has one Larmor frame per species. The theorem is also the kinematic basis of magnetic resonance: a small transverse field rotating at $\vec\omega_L$, the same rate and the same sense as the Larmor frame, appears static in that frame and can therefore tip the moment away from the field, while a field at any other frequency averages away. The rotating-frame construction is the classical basis of the resonance experiments; the quantum treatment of the same frame is given in the companion article *Exercise: Spin Precession in a Magnetic Field*, and the half-angle rotor used here is the same one.

The theorem is a statement about the *frame*, not about the moment: the moment is a material vector and does not change its magnitude in any frame. In the biquaternion description the frame rotation and the precession are two rotor conjugations, and their composition is again a rotor conjugation; the content of the theorem is that the two generators add — the generator of the motion in the rotating frame is $\vec\omega_G + \vec\Omega$ — while the angular velocity it corresponds to is the difference $\vec\omega_L - \vec\Omega$, the frame's rate subtracted from the Larmor rate. At $\vec\Omega = \vec\omega_L$ the generator vanishes and the moment is at rest.

## The Gyromagnetic Ratio

### Definition of the Gyromagnetic Ratio

The gyromagnetic ratio is the constant of proportionality between the moment and the angular momentum,

$$
\vec\mu = \gamma\,\vec S,
$$

and it is conventional to express it through the dimensionless **gyromagnetic factor** $g$ by

$$
\vec\mu = g\,\frac{q}{2m}\,\vec S,
\qquad\text{so that}\qquad
\gamma = g\,\frac{q}{2m},
$$

where $q$ and $m$ are the charge and mass of the carrier. For a purely orbital or convective current, the classical theorem of the next article gives $\gamma = q/2m$, that is $g = 1$; for an intrinsic moment, the same articles give $\gamma = q/m$, that is $g = 2$. The Larmor frequency is then $\omega_L = |g|\,|q|B/2m$ for the spin, and one Bohr magneton,

$$
\mu_B = \frac{e\,1/\nu_{m_e}}{4\pi} = 1.624\times10^{20},
$$

Here $1/(2\pi\nu_{m_e})=\frac{1}{2\pi m_e}$ is the electron mass length.

per unit spin for the electron.

### The Orbital Value, and a Preview

For a rigid rotor with proportional charge and mass densities, the moment and the angular momentum are related by the ratio of the two inertia tensors, and the moment is $\vec\mu = (q/2m)\vec L$. The Larmor frequency of an orbital moment is therefore fixed by $q/2m$ and does not require any intrinsic structure. The intrinsic case is different: a moment attributed to the body is not a convective current, and the value of $\gamma$ is not fixed by any charge density. The companion article *The Einstein–de Haas and Barnett Effects in Biquaternionic Form* treats the reciprocal pair of effects in which a change of an intrinsic moment rotates the body and a rotation of the body magnetizes it; and the account of why the intrinsic gyromagnetic ratio is exactly twice the orbital one is the next subsection. Both presuppose the Larmor equation derived here, and both work with the same rotor.

### Why the Intrinsic Value Is Two: A Ratio of Two Weights

**The rotor's half-angle is the whole of the explanation.** The gyromagnetic factor compares two couplings of the same configuration — the electromagnetic one and the rotational one — and each coupling is the phase of a one-parameter group. The factor $g$ is the ratio of the two phases' **weights**, which is why it is a pure number and why it takes the two values it takes.

**The two weights.** The electromagnetic coupling is the phase of the central $\mathrm{U}(1)$ generated by $i$. Because $i$ is central it multiplies every element exactly once, so **both** the material and the intrinsic configuration transform with weight one under it. The rotational coupling is the phase of the rotor, and there the two configurations differ. A material vector is rotated by conjugation, $\vec v\mapsto\tilde u\vec v\tilde u^{*}$, and the rotor's sign cancels against its conjugate, so a vector returns to itself after $\theta=2\pi$: **weight one**. An intrinsic state is rotated by left multiplication, $\tilde\Xi\mapsto\tilde u\tilde\Xi$, and no sign cancels, so it returns only after $\theta=4\pi$: **weight one half**.

**The formula.** For a configuration of charge $q$ and mass $m$, the moment is the first spatial moment of the electromagnetic current and the angular momentum is the Noether charge of the rotation, so their ratio is fixed — up to the common convective normalisation that both sides share — by the ratio of the two weights:

$$
\frac{\mu}{L}=\frac{q}{2m}\cdot\frac{w_{\mathrm{U}(1)}}{w_{\mathrm{rot}}}.
$$

For a convective configuration $w_{\mathrm{U}(1)}=1$ and $w_{\mathrm{rot}}=1$, giving $\mu/L=q/2m$ and $g=1$: the orbital theorem as a special case. For an intrinsic configuration $w_{\mathrm{U}(1)}=1$ and $w_{\mathrm{rot}}=\tfrac12$, giving

$$
\frac{\mu}{S}=\frac{q}{2m}\cdot\frac{1}{1/2}=\frac{q}{m},
\qquad
g=2 .
$$

**One formula, both values, and no dynamics in either.** The factor two is not a coincidence of a particular charge distribution; it is the ratio of two weights, and the weights are fixed by the double cover.

**The half shows up twice, and the two appearances are the same half.** The generator acting on the two-dimensional module is the half-unit $g_{\imath}=-\tfrac12\vec e_{\imath}$, with $[g_i,g_j]=-\varepsilon_{\imath\jmath\ell}g_{\imath}$, so a rotation through $\theta$ is $\exp(-\theta\sum_{\imath}\vec u_{\imath} g_{\imath})$: the coefficient of the generator is $\theta/2$ while the rotation angle is $\theta$. The observable intrinsic angular momentum is that generator multiplied by the sector-exchanging $i$,

$$
\tilde S_{\Psi,k}=-\,i\frac{1}{2\pi}g_{\imath}=\frac{1}{4\pi}i\vec e_{\imath},
\qquad
[\,\tilde S_{\Psi,i},\tilde S_{\Psi,j}\,]=i\frac{1}{2\pi}\varepsilon_{\imath\jmath\ell}\tilde S_{\Psi,k},
$$

whose eigenvalues are $\pm\frac{1}{4\pi}$. **The half in the generator is the half-integer weight, and it is why the intrinsic angular momentum comes in units of $\frac{1}{4\pi}$ and not $\frac{1}{2\pi}$.**

**The negative result that keeps the claim honest.** $g=2$ is *attainable* by a convective distribution, and the corpus should say so rather than let the weight argument look like a prohibition. The general condition is $\mathcal M_{zz}=2\frac{q}{m}I_{zz}$ for rotation about an axis; take a body whose charge sits on the equator of a sphere of radius $a$, so $\mathcal M_{zz}=qa^2$, and distribute the mass as

$$
I_{zz}=\tfrac12 ma^2=\tfrac58\bigl(\tfrac25 ma^2\bigr)+\tfrac38\bigl(\tfrac23 ma^2\bigr),
$$

that is, $\tfrac58$ uniformly through the sphere and $\tfrac38$ on a thin shell. The number $\tfrac58$ is exact, and it shows what the double-cover argument is *for*: a distribution can be engineered to give $g=2$, and the weight argument is what distinguishes the intrinsic two from that. **Without it, an intrinsic $g=2$ could be blamed on an inertia tensor; with it, the two are different objects that happen to share a number.**

**What the argument fixes, and what it does not.** It fixes the **ratio** $\mu/S$, and therefore $g$, because both quantities are carried by the same algebra and their weights are algebraically determined. It does not fix the **scale** of the moment: the proportionality between the angular momentum and the numerical moment involves $\frac{1}{2\pi}$ and the mass, and neither is algebraic. The algebra supplies the factor two, not the Bohr magneton $\mu_B=ec/(4\pi\nu_{m_e})$ — the scale is imported quantum normalisation. A reader who takes the boxed $g=2$ as a derivation of the electron's moment has taken the ratio for the scale.

## Relation to the Quantum Treatment


The angle is $\theta_{\mathrm{evo}}$, the scalar part of $\tilde H_{\Psi,\mathrm{ham}}$ times the interval over $\frac{1}{2\pi}$: the generator is anti-Hermitian, so its scalar part is purely imaginary and the angle is real.

The two treatments agree because they are the same rotor. The classical moment of this article lives in $\mathbb{B}_{H}$ as a real pure quaternion and is rotated by $\tilde u_L(r'_t) = \exp(-\tfrac{1}{2}\gamma B r'_t\,\vec u_{B,k} \vec e_{\imath})$; the quantum state lives in $\mathbb{B}_{\Psi}$ and is rotated by $\tilde{U}(r'_t)$, whose vector part is the same unit real quaternion. The factor $i$ that separates the two representatives is the sector exchange, not a physical difference. What the quantum treatment adds is the Born rule and the state; what this article adds is that the precession needs neither, because the moment of a classical current distribution obeys the same Larmor equation as the mean spin. The two are different derivations of one motion, and the classical one is the subject of this subcategory.

## Summary

The magnetic moment of a current distribution is an axial vector, and in the biquaternion framework it is a pure real quaternion $\vec\mu = \sum_{\imath\in\{x,y,z\}} \mu_{\imath} \vec e_{\imath}$ in the real-quaternion subspace $\mathbb{B}_{H}$, the same slot that carries the magnetic induction $\vec B = \sum_{\imath\in\{x,y,z\}} B_{\imath} \vec e_{\imath}$. The two bilinears of the magnetic coupling are the scalar and vector parts of the single quaternion product,

$$
\vec\mu\,\vec B = -\,\vec\mu\cdot\vec B\,e_t + \vec\mu\times\vec B,
$$

so that the energy is $E = \mathrm{S}(\vec\mu\vec B) = -\vec\mu\cdot\vec B$ and the torque is $\vec\tau = \mathrm{Vect}(\vec\mu\vec B) = \vec\mu\times\vec B$.

The torque equation for a moment tied to an angular momentum by $\vec\mu = \gamma\vec S$ is the **Larmor equation**

$$
\boxed{\;d\vec\mu/dr'_t = \gamma\,\vec\mu\times\vec B,
\qquad \vec\omega_L = -\,\gamma\,\vec B\;},
$$

which in the algebra is the commutator

$$
d\vec\mu/dr'_t = \tfrac{1}{2}\left[\vec\mu,\vec\omega_G\right],
\qquad \vec\omega_G = \gamma\,\vec B.
$$

The equation is solved by the **rotor conjugation**

$$
\vec\mu(r'_t) = \tilde u_L(r'_t)\,\vec\mu(0)\,\tilde u_L(r'_t)^{*},
\qquad
\tilde u_L(r'_t) = \exp\!\left(-\,\frac{\gamma B r'_t}{2}\,\vec u_{B,k} \vec e_{\imath}\right),
$$

with $\tilde u_L$ a unit real quaternion; the moment turns through $\gamma B r'_t$ while the rotor turns through half that angle, the double-cover half-angle of the algebra. The biquaternion norm $\langle\vec\mu\rangle_{\natural}$ and the energy $E$ are conserved, so the moment precesses on a cone about the field at the Larmor frequency $\omega_L = |\gamma|B$. The **Larmor theorem** states that in a frame rotating at $\vec\Omega = -\gamma\vec B$ the moment is at rest; the generator of the motion in that frame is the sum $\vec\omega_G + \vec\Omega$ of the Larmor and frame generators, whose corresponding angular velocity is the difference $\vec\omega_L - \vec\Omega$, and the theorem is exact for a single moment in a uniform field.

The gyromagnetic ratio is $\gamma = g\,q/2m$, with $g = 1$ for a convective moment and $g = 2$ for an intrinsic one. The Larmor equation derived here is the common premise of the companion articles *The Einstein–de Haas and Barnett Effects in Biquaternionic Form* and *The Classical Origin of g = 2 in Biquaternionic Form*, and its rotor is the same half-angle rotor that the quantum treatment of spin precession employs.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_{\imath} \vec e_{\jmath} = \epsilon_{\imath\jmath k}\vec e_{\imath}$ $(\imath\neq\jmath)$ |
| $i$ | Central scalar imaginary, $i^2 = -1$ |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | Anti-Hermitian (material) and Hermitian (informational) subspaces |
| $\mathbb{B}_{H}$ | Real-quaternion subspace, home of the rotation rotors |
| $\vec\mu = \sum_{\imath\in\{x,y,z\}} \mu_{\imath} \vec e_{\imath}$ | Classical magnetic moment (pure real quaternion) |
| $i\,\vec\mu = \mu_{\imath}\,i \vec e_{\imath}$ | Intrinsic moment's informational-sector representative |
| $\vec B = \sum_{\imath\in\{x,y,z\}} B_{\imath} \vec e_{\imath} = \mu\vec H$ | Magnetic induction (pure real quaternion) |
| $\tilde{F} = i\vec E - \vec B$ | Field-strength biquaternion |
| $\vec j, \rho_c, \rho_m$ | Current density; charge and mass densities |
| $\mathcal{M}_{ij} = \int\rho_c(r^2\delta_{ij}-r_ir_j)$ | Charge inertia tensor |
| $I_{ij} = \int\rho_m(r^2\delta_{ij}-r_ir_j)$ | Mass inertia tensor |
| $\vec L = I\vec\omega$ | Mechanical angular momentum |
| $\gamma$, $g$ | Gyromagnetic ratio; gyromagnetic factor ($\gamma = g\,q/2m$) |
| $\vec\omega_L = -\gamma\vec B$ | Larmor angular velocity |
| $\omega_L = \lvert\gamma\rvert B$ | Larmor frequency |
| $\vec\omega_G = \gamma\vec B$ | Larmor generator (Larmor equation) |
| $\tilde u(\theta,\vec u) = \cos\tfrac{\theta}{2}e_t + \sin\tfrac{\theta}{2}\sum_{\imath\in\{x,y,z\}} \vec u_{\imath}\vec e_{\imath}$ | Rotation rotor (unit real quaternion) |
| $\mathcal{R}(\theta,\vec u)$ | Three-vector rotation through $\theta$ about $\vec u$ |
| $\vec\mu(r'_t) = \tilde u_L\vec\mu(0)\tilde u_L^{*}$ | Precession as rotor conjugation |
| $E = -\vec\mu\cdot\vec B = \mathrm{S}(\vec\mu\vec B)$ | Magnetic energy |
| $\vec\tau = \vec\mu\times\vec B = \mathrm{Vect}(\vec\mu\vec B)$ | Magnetic torque |
| $\mu_B = e\dfrac{1}{4\pi\nu_{m_e}}$ | Bohr magneton |

## Further Reading

- J. Larmor, "On the theory of the magnetic influence on spectra; and on the radiation from moving ions," *Philosophical Magazine* **44** (1897) 503–512, for the original statement of the precession and the theorem that bears its name.
- L. D. Landau and E. M. Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the magnetic moment, the torque, and the Larmor theorem in the classical theory.
- L. D. Landau and E. M. Lifshitz, *Electrodynamics of Continuous Media* (Pergamon, 1984), for the magnetic moment of a current distribution and the definition of the magnetization.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the magnetic moment of a current loop and of a general steady current distribution.
- R. P. Feynman, R. B. Leighton, and M. Sands, *The Feynman Lectures on Physics*, Vol. II (Addison-Wesley, 1964), for the elementary treatment of the magnetic moment and the torque.
- H. Goldstein, C. P. Poole, and J. L. Safko, *Classical Mechanics* (Addison-Wesley, 2002), for the rigid-body inertia tensor and the gyroscopic precession of a symmetric top.
- C. Cohen-Tannoudji, B. Diu, and F. Laloë, *Quantum Mechanics* (Wiley, 1977), for the Larmor precession of a spin in the quantum formalism.
- J. J. Sakurai and J. Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the spin magnetic moment, the Larmor frequency, and the rotating-frame treatment of magnetic resonance.
- E. M. Purcell, *Electricity and Magnetism* (Cambridge, 2013), for the magnetic moment and the precession in a field, at the level of the Berkeley Physics Course.
- A. Abragam, *The Principles of Nuclear Magnetism* (Oxford, 1961), for the Larmor frequency of nuclear moments and the rotating-frame description used in magnetic resonance.
