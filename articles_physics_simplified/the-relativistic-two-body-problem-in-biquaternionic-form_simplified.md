# __The Relativistic Two-Body Problem in Biquaternionic Form (simplified)__

**Claim.** **The two-body problem is a question of kinematics, and in the biquaternion algebra it needs no new primitive: the two four-momenta add inside the material sector $\mathbb{B}_{\Phi}$, the invariant mass of the pair is the biquaternion norm of that sum, the centre-of-momentum frame is a single boost rotor built from the sum, and the whole of the pair's kinematics follows from addition, the norm and rotor conjugation.**

## The Load-Bearing Ideas

### 1. Addition is closed, but the norm is not additive

**Body $a$ has mass $m_a$, velocity $\vec v_a$ and four-momentum**

$$
\tilde{P}_{\Phi,a}=m_a\tilde{V}_{\Phi,a}=i\frac{E_a}{c}\,e_t+\vec p_a,\qquad E_a=\gamma_a m_a c^{2},\qquad \vec p_a=\gamma_a m_a\vec v_a,
$$

**with $\gamma_a=(1-\vec v_a^{2}/c^{2})^{-1/2}$, so its scalar part is imaginary, its vector part real, and it lies in the anti-Hermitian subspace $\mathbb{B}_{\Phi}$; each satisfies the mass-shell relation $\langle\tilde{P}_{\Phi,a}\rangle_{\natural}=-E_a^{2}/c^{2}+\vec p_a^{2}=-m_a^{2}c^{2}$, and each four-velocity $\tilde{V}_{\Phi,a}=\gamma_a(ic\,e_t+\vec v_a)$ has norm $-c^{2}$.**

**To combine two four-momenta one needs the symmetric bilinear form belonging to the quadratic norm: for $\tilde Q_2,\tilde Q_1\in\mathbb{B}_{\Phi}$,**

$$
\langle\tilde Q_2,\tilde Q_1\rangle:=\mathrm{Sc}\bigl(\tilde Q_2\tilde{Q}_1^{\natural}\bigr),
$$

**which for $\tilde Q_2=i\alpha e_t+\vec a$ and $\tilde Q_1=i\beta e_t+\vec b$ (real $\alpha,\beta$ and $\vec a,\vec b$) reads $-\alpha\beta+\vec a\cdot\vec b$.** **It is real, symmetric, bilinear and non-degenerate, reproduces the norm on the diagonal, $\langle\tilde Q_2,\tilde Q_2\rangle=\langle\tilde Q_2\rangle_{\natural}$, and has inertia $(3,1)$ in the basis $\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$ — the same sign pattern as the norm.** **On the four-momenta it is the Minkowski inner product $\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle=-E_1E_2/c^{2}+\vec p_1\cdot\vec p_2$, and on the four-velocities $\langle\tilde{V}_{\Phi,1},\tilde{V}_{\Phi,2}\rangle/c^{2}=-\gamma_1\gamma_2(1-\vec v_1\cdot\vec v_2/c^{2})$; it is invariant under rotor conjugation, because the quadratic form is invariant and this is its polarisation.**

**The total four-momentum is the sum, $\tilde{P}_\Phi=\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}=i(E_1+E_2)/c\,e_t+(\vec p_1+\vec p_2)$, which again lies in $\mathbb{B}_{\Phi}$: the total energy is $E_1+E_2$ and the total momentum $\vec p_1+\vec p_2$.** **The norm, however, is multiplicative but *not* additive: for general elements**

$$
\langle\tilde Q_2+\tilde{Q}_1\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}+\langle\tilde{Q}_1\rangle_{\natural}+\tilde Q_2\tilde{Q}_1^{\natural}+\tilde{Q}_1\tilde Q_2^{\natural},
$$

**and since $\tilde{Q}_1\tilde Q_2^{\natural}=\overline{\tilde Q_2\tilde{Q}_1^{\natural}}$ and a biquaternion plus its quaternion conjugate is twice its scalar part, the last two terms combine into $2\,\mathrm{Sc}(\tilde Q_2\tilde{Q}_1^{\natural})$; for elements of $\mathbb{B}_{\Phi}$ this gives the *polarisation identity***

$$
\langle\tilde Q_2+\tilde{Q}_1\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}+\langle\tilde{Q}_1\rangle_{\natural}+2\langle\tilde Q_2,\tilde{Q}_1\rangle .
$$

**The mixed term is the whole content of the two-body problem: it is the invariant that knows about the relative motion.**

### 2. The pair's invariant mass

**The *invariant mass* $M$ of the pair is defined exactly as for a single body, by the norm of the total four-momentum, $\langle\tilde{P}_\Phi\rangle_{\natural}=-M^{2}c^{2}$ with $M\ge0$; with the polarisation identity and the two mass-shell relations this is**

$$
-M^{2}c^{2}=-m_1^{2}c^{2}-m_2^{2}c^{2}+2\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle,\qquad\text{i.e.}\qquad M^{2}c^{2}=m_1^{2}c^{2}+m_2^{2}c^{2}-2\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle,
$$

**and in components $M^{2}c^{4}=(E_1+E_2)^{2}-(\vec p_1+\vec p_2)^{2}c^{2}$, the standard invariant mass of a two-body system.** **"Invariant" means $\langle\tilde{P}_\Phi\rangle_{\natural}$ is unchanged by rotor conjugation; $Mc^{2}$ is also called the *centre-of-momentum energy*.** **Two structural facts follow: the total four-momentum of two future-directed timelike four-momenta is again future-directed timelike, because the future cone is convex; and $M\ge m_1+m_2$, with equality if and only if $\vec v_1=\vec v_2$ — both following from $\cosh\theta_{\mathrm{rpd},\mathrm{rel}}\ge1$.**

### 3. Conservation is one equation for one element

**For two bodies interacting only with each other,**

$$
\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}=\text{constant}\qquad\Longleftrightarrow\qquad \frac{d}{dr'_t}\bigl(\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\bigr)=0,
$$

**with $r'_t$ the time coordinate of a fixed inertial frame; introducing the coordinate-time four-forces $\tilde{\mathcal F}_{\mathrm{frc},a}=d\tilde{P}_{\Phi,a}/dr'_t$ this reads $\tilde{\mathcal F}_{\mathrm{frc},1}+\tilde{\mathcal F}_{\mathrm{frc},2}=0$.** **Because the scalar–vector decomposition is by real-linear projections, the single biquaternion equation is equivalent to separate conservation of total energy and total three-momentum in that frame.** **The law is Lorentz covariant: conjugating both sides by the same rotor shows the sum is constant in every inertial frame, since the element transforms as a whole.** **The differentiation is with respect to a *common* coordinate time — differentiating with respect to each body's proper time would introduce the factors $\gamma_a$, as $d\tau_a=dr'_t/\gamma_a$ — and the common coordinate time is the natural choice for a two-body conservation law.** **With external four-forces the individual momenta change and the sum is not conserved; here the sum is conserved and is the natural constant of the motion.**

### 4. The centre-of-momentum frame is a rotor

**The *centre-of-momentum (COM) frame* is the inertial frame in which the total three-momentum vanishes, $\vec p_1^{*}+\vec p_2^{*}=0$ (asterisks on scalars denote that frame; four-momenta carry a frame label instead, because the star is reserved for Hermitian conjugation, under which a real four-momentum changes sign).** **The condition is that the vector part of the total four-momentum vanishes, so that $\tilde{P}_\Phi$ is a pure imaginary scalar,**

$$
\tilde{P}_{\Phi,\mathrm{CM}}=\tilde U_{\mathrm{CM}}\,\tilde{P}_\Phi\,\tilde U_{\mathrm{CM}}^{*}=iMc\,e_t,
$$

**the sign fixed by the physical branch $E^{*}=Mc^{2}>0$.** **Writing $\tilde{P}_\Phi/(Mc)$ for the unit four-velocity of the pair gives**

$$
\tilde U_{\mathrm{CM}}=\sqrt{-\frac{i}{Mc}\,\tilde{P}_\Phi^{\natural}},\qquad \tilde U_{\mathrm{CM}}\tilde U_{\mathrm{CM}}^{\natural}=e_t,
$$

**with rapidity $\cosh\theta_{\mathrm{rpd}}=E_{\mathrm{tot}}/(Mc^{2})$, $\sinh\theta_{\mathrm{rpd}}\vec u=\vec P_{\mathrm{tot}}/(Mc)$, hence velocity $\vec V_{\mathrm{CM}}=\vec P_{\mathrm{tot}}c^{2}/E_{\mathrm{tot}}$, the branch $\mathrm{Sc}(\tilde U_{\mathrm{CM}})>0$ being the physical one; the frame is unique up to spatial rotations, which leave $iMc\,e_t$ unchanged.**

**In that frame the two four-momenta are $iE_1^{*}/c\,e_t+\vec p^{*}$ and $iE_2^{*}/c\,e_t-\vec p^{*}$ with $\vec p^{*}=\vec p_1^{*}=-\vec p_2^{*}$; summing gives $E_1^{*}+E_2^{*}=Mc^{2}$, and the two shell relations $E_a^{*2}=m_a^{2}c^{4}+p^{*2}c^{2}$ (with $p^{*2}=\vec p^{*}\cdot\vec p^{*}$) give, after subtracting and eliminating $p^{*}$,**

$$
E_1^{*}=\frac{(M^{2}+m_1^{2}-m_2^{2})c^{2}}{2M},\qquad E_2^{*}=\frac{(M^{2}+m_2^{2}-m_1^{2})c^{2}}{2M},
$$

**and substituting back,**

$$
p^{*}=\frac{c}{2M}\sqrt{\bigl[M^{2}-(m_1+m_2)^{2}\bigr]\bigl[M^{2}-(m_1-m_2)^{2}\bigr]} .
$$

**The radicand is non-negative when $M\ge m_1+m_2$: a pair with relative motion has at least the rest energy of its constituents.** **At $M=m_1+m_2$ the momentum vanishes and the bodies are at relative rest; the speeds are $v_a^{*}=p^{*}c^{2}/E_a^{*}$, so $\tanh(\theta_{\mathrm{rpd}})^{*}_a=p^{*}c/E_a^{*}$ for the individual COM rapidities.**

### 5. The relative rapidity is the invariant of the pair

**The *relative four-velocity* is body 2's four-velocity in the rest frame of body 1, obtained by rotor conjugation with the boost $\tilde U_1=\sqrt{-i(\tilde{V}_{\Phi,1}/c)^{\natural}}$ that carries body 1 to rest:**

$$
\tilde{V}_{\Phi,2|1}=\tilde U_1\tilde{V}_{\Phi,2}\tilde U_1^{*}=ic\,\gamma_{\mathrm{rel}}\,e_t+\gamma_{\mathrm{rel}}\vec v_{\mathrm{rel}},\qquad \gamma_{\mathrm{rel}}=\frac{1}{\sqrt{1-v_{\mathrm{rel}}^{2}/c^{2}}},
$$

**an element of $\mathbb{B}_{\Phi}$ with $\langle\tilde{V}_{\Phi,2|1}\rangle_{\natural}=-c^{2}$, hence timelike.** **Because the pairing is invariant under rotor conjugation, the relative Lorentz factor is read off without performing the boost:**

$$
\gamma_{\mathrm{rel}}=-\frac{\langle\tilde{V}_{\Phi,1},\tilde{V}_{\Phi,2}\rangle}{c^{2}}=\gamma_1\gamma_2\Bigl(1-\frac{\vec v_1\cdot\vec v_2}{c^{2}}\Bigr)\ge1,
$$

**equal to $1$ exactly when $\vec v_1=\vec v_2$.** **With the *relative rapidity* defined by $\cosh\theta_{\mathrm{rpd},\mathrm{rel}}=\gamma_{\mathrm{rel}}$, the relative speed is $v_{\mathrm{rel}}=c\tanh\theta_{\mathrm{rpd},\mathrm{rel}}$, and in an arbitrary frame**

$$
v_{\mathrm{rel}}=\frac{\sqrt{\lvert\vec v_1-\vec v_2\rvert^{2}-\frac{1}{c^{2}}\lvert\vec v_1\times\vec v_2\rvert^{2}}}{1-\vec v_1\cdot\vec v_2/c^{2}},
$$

**which reduces to the Galilean $\lvert\vec v_2-\vec v_1\rvert$ when both speeds are small.** **The rapidities compose additively along the common axis, $\theta_{\mathrm{rpd},\mathrm{rel}}=(\theta_{\mathrm{rpd}})^{*}_1+(\theta_{\mathrm{rpd}})^{*}_2$ with $\tanh(\theta_{\mathrm{rpd}})^{*}_a=p^{*}c/E_a^{*}$: the relative rapidity is the sum of the two COM rapidities.**

**Combining the mass-shell relations with the polarisation identity gives the central relation of two-body kinematics:**

$$
M^{2}c^{4}=m_1^{2}c^{4}+m_2^{2}c^{4}+2m_1m_2c^{4}\cosh\theta_{\mathrm{rpd},\mathrm{rel}} .
$$

**It exhibits three contributions to the pair's rest energy — the two rest energies and the relative kinetic energy, the latter encoded in $\cosh\theta_{\mathrm{rpd},\mathrm{rel}}$ — and since $\cosh\ge1$ it gives $M^{2}c^{4}\ge(m_1+m_2)^{2}c^{4}$, hence $M\ge m_1+m_2$ with equality if and only if the relative rapidity vanishes.** **Two special cases: at relative rest $\theta_{\mathrm{rpd},\mathrm{rel}}=0$ and the masses add; and for a fixed target ($\vec v_2=0$, $\vec v_1=\vec v$), $\gamma_{\mathrm{rel}}=\gamma_1$ and $M^{2}c^{4}=m_1^{2}c^{4}+m_2^{2}c^{4}+2m_2E_1c^{2}$ with $E_1=\gamma_1m_1c^{2}$, the standard fixed-target invariant mass, expressed through the pairing as $\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle=-E_1m_2c^{2}$.**

### 6. The decay configuration, and the lab frame

**A two-body decay is the case where the total four-momentum is that of a single body at rest: $A\to1+2$ with $\tilde{P}_{\Phi,A}=\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}$, and in the rest frame of $A$ the parent momentum is $iMc\,e_t$, so the parent's rest frame *is* the COM frame of the daughters and the results above apply unchanged.** **The conservation law is the biquaternion equation, whose scalar and vector parts are energy and three-momentum conservation, and whose norm reads $\langle\tilde{P}_{\Phi,A}\rangle_{\natural}=-M^{2}c^{2}=\langle\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\rangle_{\natural}$.**

| quantity | value in the parent rest frame |
|---|---|
| $E_1^{*}$ | $(M^{2}+m_1^{2}-m_2^{2})c^{2}/(2M)$ |
| $E_2^{*}$ | $(M^{2}+m_2^{2}-m_1^{2})c^{2}/(2M)$ |
| $p^{*}$ | $\frac{c}{2M}\sqrt{[M^{2}-(m_1+m_2)^{2}][M^{2}-(m_1-m_2)^{2}]}$ |
| $v_a^{*}$ | $p^{*}c^{2}/E_a^{*}$ |
| $Q$ | $(M-m_1-m_2)c^{2}=(E_1^{*}-m_1c^{2})+(E_2^{*}-m_2c^{2})$ |

**The decay is kinematically allowed if and only if $M\ge m_1+m_2$: at $M=m_1+m_2$ the daughters emerge at rest (threshold), and for $M>m_1+m_2$ back to back with equal and opposite momenta.** **The released energy $Q$ is the daughters' total kinetic energy in the parent rest frame, split in the ratio $(E_1^{*}-m_1c^{2})/(E_2^{*}-m_2c^{2})=m_2/m_1$ in the non-relativistic limit.**

**For a parent moving in the laboratory with velocity $\vec V$, the daughter four-momenta follow from their rest-frame values by $\tilde{P}_{\Phi,a}=\tilde U_{\Psi,\mathrm b}\tilde{P}_{\Phi,a,\mathrm{CM}}\tilde U_{\Psi,\mathrm b}^{*}$, where $\tilde U_{\Psi,\mathrm b}$ is the *inverse* of the rotor carrying the lab to the parent rest frame — the quaternion conjugate of $\tilde U_{\mathrm{CM}}$ —**

$$
\tilde U_{\Psi,\mathrm b}=\tilde U_{\mathrm{CM}}^{\natural}=\cosh\frac{\theta_{\mathrm{rpd}}}{2}-i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u_V,\qquad \tanh\theta_{\mathrm{rpd}}=\frac{V}{c},
$$

**the sign of the vector part being opposite to the lab-to-rest rotor and holding the direction alone; a pure boost rotor is Hermitian, so $\tilde U_{\Psi,\mathrm b}\tilde{P}\tilde U_{\Psi,\mathrm b}^{*}$ and $\tilde U_{\Psi,\mathrm b}^{*}\tilde{P}\tilde U_{\Psi,\mathrm b}$ are the same expression, and the quaternion conjugate is not the Hermitian conjugate for a boost.** **In components this is the standard transformation, $E_a=\gamma(E_a^{*}+\vec V\cdot\vec p_a^{*})$ with $\gamma=\cosh\theta_{\mathrm{rpd}}$, so with $\cos\theta_a^{*}$ the angle between $\vec V$ and $\vec p_a^{*}$,**

$$
E_a=\gamma E_a^{*}\Bigl(1+\frac{Vv_a^{*}}{c^{2}}\cos\theta_a^{*}\Bigr),
$$

**ranging from $\gamma E_a^{*}(1-Vv_a^{*}/c^{2})$ for backward emission to $\gamma E_a^{*}(1+Vv_a^{*}/c^{2})$ for forward emission.**

### 7. The exact kinematic reduction, and the non-relativistic limit

**In the COM frame the pair is described by the single relative momentum $\vec p^{*}$, with $\vec p_1^{*}=-\vec p_2^{*}=\vec p^{*}$ and the mass-shell constraints; the pair's invariant mass is then the energy of that one relative degree of freedom,**

$$
Mc^{2}=E_1^{*}+E_2^{*}=\sqrt{m_1^{2}c^{4}+p^{*2}c^{2}}+\sqrt{m_2^{2}c^{4}+p^{*2}c^{2}},
$$

**an exact one-body dispersion relation, inverted to**

$$
p^{*2}=\frac{\bigl[M^{2}-(m_1+m_2)^{2}\bigr]\bigl[M^{2}-(m_1-m_2)^{2}\bigr]c^{2}}{4M^{2}} .
$$

**That single degree of freedom is the kinematic content of "the two-body problem reduces to an effective one-body problem": the total COM motion is free, only the relative motion carries dynamical information.** **In the non-relativistic limit the dispersion relation is that of a particle of *reduced mass* $\mu=m_1m_2/(m_1+m_2)$, since expanding the square roots gives $Mc^{2}=(m_1+m_2)c^{2}+p^{*2}/(2\mu)+O(p^{*4})$.** **The exact *dynamical* reduction of two interacting relativistic bodies is more delicate: the interaction and a synchronisation convention between the worldlines must be specified, and different conventions give inequivalent effective equations; the kinematic reduction is independent of such choices.**

**The non-relativistic limit checks against Newtonian mechanics: expanding $\cosh\theta_{\mathrm{rpd},\mathrm{rel}}=1+(\theta_{\mathrm{rpd}})_{\mathrm{rel}}^{2}/2+O((\theta_{\mathrm{rpd}})_{\mathrm{rel}}^{4})$ with $\theta_{\mathrm{rpd},\mathrm{rel}}\approx v_{\mathrm{rel}}/c$, $Mc^{2}=(m_1+m_2)c^{2}+\frac12\mu v_{\mathrm{rel}}^{2}+O(v_{\mathrm{rel}}^{4}/c^{2})$; the COM velocity becomes $\vec V_{\mathrm{CM}}\approx(m_1\vec v_1+m_2\vec v_2)/(m_1+m_2)$ with $\vec v_1^{*}\approx-m_2\vec v_{\mathrm{rel}}/(m_1+m_2)$, $\vec v_2^{*}\approx m_1\vec v_{\mathrm{rel}}/(m_1+m_2)$ and total kinetic energy $\frac12\mu v_{\mathrm{rel}}^{2}$; the COM momentum is $p^{*}\approx\mu v_{\mathrm{rel}}$ with individual kinetic energies $(E_1^{*}-m_1c^{2})\approx\frac{m_2}{m_1+m_2}\frac12\mu v_{\mathrm{rel}}^{2}$ and $(E_2^{*}-m_2c^{2})\approx\frac{m_1}{m_1+m_2}\frac12\mu v_{\mathrm{rel}}^{2}$; and for a decay with $M=m_1+m_2+Q/c^{2}$, $Q\ll(m_1+m_2)c^{2}$, the released energy splits as $E_1^{*}-m_1c^{2}\approx\frac{m_2}{m_1+m_2}Q$ and $E_2^{*}-m_2c^{2}\approx\frac{m_1}{m_1+m_2}Q$, the light daughter carrying the larger share.** **Every Newtonian two-body result is recovered.**

### 8. The Breit equation is where the dynamics begins

**Everything above is kinematic; the first systematic dynamics of two interacting relativistic spin-$\tfrac12$ particles is the *Breit equation* (Breit 1929), also called the Dirac–Coulomb–Breit equation, which for $N$ particles adds to the sum of one-particle Dirac Hamiltonians $H_{\mathrm D}(i)$ an instantaneous Coulomb term $\sum_{i>j}q_iq_j/r_{ij}$ and a *Breit operator* $B_{ij}$ contributing the magnetic and retardation corrections of order $1/c^{2}$, acting on a $4^{N}$-component spinor built from $N$ Dirac spinors.** **The one-particle Dirac Hamiltonians plus the Coulomb term form the Dirac–Coulomb operator, and adding $B$ gives the Dirac–Coulomb–Breit Hamiltonian; its non-relativistic reduction is the Breit–Pauli Hamiltonian, whose terms are the non-relativistic kinetic term and potential $H_0$, the relativistic kinetic correction $H_1=-\frac{1}{8c^{2}}\sum_ip_i^{4}/m_i^{3}$, the orbit–orbit magnetic-dipole term $H_2$, the spin–orbit term $H_3$, the Darwin term $H_4$, the spin–spin term $H_5$ (with a contact part proportional to $\delta(\vec r_{ij})$, the Fermi contact interaction, and a dipole–dipole part) and the external-field coupling $H_6$.**

**Three properties matter: it is the dynamical counterpart of the kinematics above, coming from an *instantaneous* (equal-time) synchronisation of the two worldlines, and for that reason it is not fully Lorentz invariant — the kinematic reduction here is independent of any synchronisation, and the Breit equation is the standard choice of one; its interaction is a pair coupling between material-sector objects, both terms entering through the four-potential coupling of each particle's four-momentum; and its correction terms involve spin, which is the Hermitian sector, so expressing those cross terms between $\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi$ is a task the framework has not yet performed.** **It is an approximation in both senses at once — quantum-mechanically first order in perturbation theory and excluding pair creation, relativistically not fully Lorentz invariant — and is superseded in principle by the covariant Bethe–Salpeter equation.**

## What the Article Does Not Claim

- **The interaction is left unspecified**: the two-body problem at this level is kinematics, not dynamics.
- **The kinematic reduction is not the dynamical one**: reducing two *interacting* bodies depends on the synchronisation convention and quasipotential, and the article deliberately selects none.
- **The Breit equation is not fully Lorentz invariant**, and it does not include pair creation.
- **The role of the Hermitian sector for a two-body system is open**, and so are many-body systems, null totals, bound states and medium effects.

## Five-Sentence Summary

1. The two four-momenta are elements of $\mathbb{B}_{\Phi}$ whose sum is again in $\mathbb{B}_{\Phi}$, with total energy and momentum as scalar and vector parts, while the norm is multiplicative but not additive.
2. The polarisation identity supplies the mixed term, and the pair's invariant mass is the norm of the sum, $M^{2}c^{2}=m_1^{2}c^{2}+m_2^{2}c^{2}-2\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle$, bounded below by $m_1+m_2$ with equality only at relative rest.
3. Conservation is the single equation $\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}=\text{constant}$, and the COM frame is reached by $\tilde U_{\mathrm{CM}}=\sqrt{-i\tilde{P}_\Phi^{\natural}/(Mc)}$, which gives $E_1^{*}$, $E_2^{*}$ and $p^{*}$ fixed by the masses.
4. The relative rapidity, read from $-\langle\tilde{V}_{\Phi,1},\tilde{V}_{\Phi,2}\rangle/c^{2}$, gives the central relation $M^{2}c^{4}=m_1^{2}c^{4}+m_2^{2}c^{4}+2m_1m_2c^{4}\cosh\theta_{\mathrm{rpd},\mathrm{rel}}$ and the exact one-body dispersion relation $Mc^{2}=\sqrt{m_1^{2}c^{4}+p^{*2}c^{2}}+\sqrt{m_2^{2}c^{4}+p^{*2}c^{2}}$, whose non-relativistic limit is the reduced-mass kinetic energy.
5. Decay is the case of a total four-momentum $iMc\,e_t$, and the dynamics of interacting spin-$\tfrac12$ pairs begins with the Breit equation, whose instantaneous synchronisation is the standard choice of the convention the article leaves open.

## One-Sentence Version

Two relativistic bodies need only addition, the norm and rotor conjugation: the norm of the summed four-momentum is the pair's mass, the sum's rest frame is one boost rotor, and the relative rapidity carries the whole of the pair's kinematics.

## What This Simplification Omits

- The conventions paragraph, the six open questions, the detailed Breit-operator display, the full component form of the lab boost, and the Summary of Notation and Further Reading.

Kept: both four-momenta with $\gamma_a$, both mass-shell relations, both four-velocities; the pairing definition with its component form, properties, inertia $(3,1)$, momentum and velocity values and conjugation invariance; the total four-momentum and the non-additivity with the $\overline{\tilde Q_2\tilde Q_1^{\natural}}$ step and the polarisation identity; the invariant mass in all three forms and the two structural facts with the $\cosh\ge1$ origin; conservation as one equation, the four-force form, the covariance argument, the common-coordinate-time remark and the external-force caveat; the COM frame definition, the star convention, $iMc\,e_t$ with the branch, $\tilde U_{\mathrm{CM}}$ with its norm and rapidity relations, the $\vec V_{\mathrm{CM}}$ formula and the rotation freedom; $E_1^{*}$, $E_2^{*}$, $p^{*}$ with the radicand condition, the $M=m_1+m_2$ case and $v_a^{*}$; the relative four-velocity with $\tilde U_1$, $\gamma_{\mathrm{rel}}$ in both forms, the $\ge1$ and equality cases, $\cosh\theta_{\mathrm{rpd},\mathrm{rel}}$, $c\tanh$, the cross-product formula, the Galilean limit, the rapidity sum; the central relation with its three contributions and the subadditivity bound, the relative-rest and fixed-target cases with $\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle=-E_1m_2c^{2}$; the decay configuration with the table, the threshold, $Q$, the $m_2/m_1$ split, the lab boost with $\tilde U_{\Psi,\mathrm b}$, the Hermitian remark and both energy bounds; the exact dispersion relation and its inversion, the reduced mass with $O(p^{*4})$, the dynamical-reduction caveat; every non-relativistic limit result including the $H_0$–$H_6$ list and $H_1$; the Breit equation's content, its three properties, its two-fold approximation and the Bethe–Salpeter remark; and all four disclaimers.
