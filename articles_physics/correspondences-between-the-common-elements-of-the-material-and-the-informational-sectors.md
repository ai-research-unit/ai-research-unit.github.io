# __Correspondences between the Common Elements of the Material and the Informational Sectors__

## Introduction

**The two sectors.** The biquaternion algebra splits into its anti-Hermitian and its Hermitian half,

$$
\mathbb{B}_{\Phi}=\bigl\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\bigr\},
\qquad
\mathbb{B}_{\Psi}=\bigl\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=\tilde Q\bigr\},
\qquad
\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}.
$$

An element of the material sector is a four-vector,

$$
\tilde Q_\Phi=i q'_t\,e_t+\vec Q_\Phi,
\qquad
\vec Q_\Phi=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,
\qquad
q'_t,q_x,q_y,q_z\in\mathbb{R},
$$

and an element of the informational sector is a Hermitian biquaternion,

$$
\tilde Q_\Psi=h_t\,e_t+i\vec h_\Psi,
\qquad
\vec h_\Psi=h'_x\vec e_x+h'_y\vec e_y+h'_z\vec e_z,
\qquad
h_t,h'_x,h'_y,h'_z\in\mathbb{R}.
$$

Each sector is four real dimensional. The material sector carries the four-vectors and the interval, is the domain of the biquaternionic gradient, and is where the whole-algebra Lorentz group is read as the material action (the group also acts on $\mathbb{B}_{\Psi}$); an element of it with $q'_t=0$ is pure and is written with the arrow and without the tilde, $\vec Q_\Phi$. The informational sector carries the states, the observables and the Born weight, and its positive cone meets the state slice $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi)=1$ in the Bloch ball; it is the space in which the spectrum of a Hermitian element is read.

**The switch.** The central scalar $i$ is the complex structure of the carrier, $J(\tilde Q)=i\tilde Q$, with $J^{2}=-I$ and $J^{-1}=-J$, and its restrictions are the two readings:

$$
\tilde Q_\Phi\longmapsto i\tilde Q_\Phi\in\mathbb{B}_\Psi
\qquad\text{and}\qquad
\tilde Q_\Psi\longmapsto -i\tilde Q_\Psi\in\mathbb{B}_\Phi.
$$

A reading belongs to the element read: the map is not a transfer but the construction of the second element from the same four real numbers. The map and its properties are [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html).

**The lists.** This article is the dictionary of the common elements of both sectors: the elements a reader meets in every article, each with its formula and with its **counterpart** in the other sector. The material list is closed at seventeen entries: the two leading rows $\tilde\nabla_\Phi$ and $\tilde\Lambda_{\Phi,\mathrm{ret}}$, the thirteen material-element rows, and the two generators the corpus uses throughout, the anti-Hermitian generator $\tilde Q_{\Phi,\mathrm{gen}}$ of a norm-preserving flow and the rotation generator $s\vec e_{\imath}$. The informational list is closed at twelve entries: the nine general rows of $\mathbb{B}_\Psi$, the Hermitian idempotent $\tilde Q_{\mathrm{id}}$, the mechanical momentum $\tilde\pi_{\imath}$, and the Hermitian boost generator $B_{\mathrm{boost},k}=i\vec e_{\imath}$.

**How to read a row.** The formula column gives the element; the note after it says what the element is in one line; the counterpart column gives the element in the other sector; the note at the end says what the counterpart is in one line. For every row of the form $\tilde Q_\Phi=iq'_t\,e_t+\vec Q_\Phi$ the reading $i\tilde Q_\Phi=-q'_t\,e_t+i\vec Q_\Phi$ has the eigenvalues $\eta_{\pm}=-q'_t\pm\lvert\vec Q_\Phi\rvert$ and the determinant $(q'_t)^{2}-\lvert\vec Q_\Phi\rvert^{2}=-N(\tilde Q_\Phi)$. For every row of the form $\tilde Q_\Psi=h_t\,e_t+i\vec h_\Psi$ the element has the eigenvalues $\eta_{\pm}=h_t\pm\lvert\vec h_\Psi\rvert$ and the determinant $h_t^{2}-\lvert\vec h_\Psi\rvert^{2}=N(\tilde Q_\Psi)$, and its material counterpart has the matrix eigenvalues $-i(h_t\pm\lvert\vec h_\Psi\rvert)$ and the determinant $-N(\tilde Q_\Psi)$. The reading reverses the quaternionic norm and preserves the Hermitian form.

**The sign.** The informational reading of a material element is $+i\tilde Q_\Phi$, the $+i$ orientation of the switch; the positive representative of a future-timelike four-vector is $-i\tilde Q_\Phi$. The material counterpart of an informational element is $-i\tilde Q_\Psi$, the orientation $J^{-1}=-J$. A sign names a representative and not a second definition of the switch.

## The Material List

| Material element | Formula | Note | Informational reading $i\tilde Q_\Phi$ | Note on the informational reading |
|---|---|---|---|---|
| $\tilde\nabla_\Phi$ | $-i e_t\,\partial/\partial r'_t+\sum_{\imath}\vec e_{\imath}\,\partial/\partial r_{\imath}$ | the anti-Hermitian biquaternionic gradient; the operator that differentiates the four material coordinates | $e_t\,\partial/\partial r'_t+i\sum_{\imath}\vec e_{\imath}\,\partial/\partial r_{\imath}$ | Hermitian derivative; $(i\tilde\nabla_\Phi)(i\tilde\nabla_\Phi)^{\natural}=-\Box_\Phi$; the spatial part is $-2\pi$ times the momentum operator |
| $\tilde\Lambda_{\Phi,\mathrm{ret}}$ | $\frac{1}{c\kappa}(-ie_t+\vec u_R)$, $\kappa=1-\vec u_R\cdot\vec v$ | the retarded null element, the gradient of the retarded time; null for every nonzero $\kappa$ | $\frac{1}{c\kappa}(e_t+i\vec u_R)=\frac{2}{c\kappa}\tilde Q_{\mathrm{id}}(\vec u_R)$ | positive multiple of the pure-state projector $\tilde Q_{\mathrm{id}}(\vec u_R)$; eigenvalues $0,\ 2/(c\kappa)$ for $\kappa>0$; null |
| $\tilde R_\Phi$ | $ir'_t e_t+\vec r_\Phi$ | the material four-position, the position of a world line | $-r'_t e_t+i\vec r_\Phi$ | Hermitian event representative; readings $-r'_t\pm\lvert\vec r_\Phi\rvert$; determinant $r_t'^2-\lvert\vec r_\Phi\rvert^2$ |
| $\tilde P_\Phi$ | $iEe_t+\vec p_\Phi$ | four-momentum; on shell $\langle\tilde P_\Phi\rangle_{\natural}=-m^2$ | $-Ee_t+i\vec p_\Phi$ | four-momentum observable; readings $-E\pm\lvert\vec p_\Phi\rvert$; determinant $m^2$ |
| $\tilde\Upsilon_\Phi$ | $i\nu'_t e_t+\vec\nu_\Phi$ | wave-number biquaternion; the four-momentum in inverse lengths | $-\nu'_t e_t+i\vec\nu_\Phi$ | wave-number observable; readings $-\nu'_t\pm\lvert\vec\nu_\Phi\rvert$; determinant $\nu_m^2$ |
| $\tilde V_\Phi$ | $i\gamma e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | four-velocity; $\langle\tilde V_\Phi\rangle_{\natural}=-1$ | $-\gamma e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | readings $-e^{\mp\theta_{\mathrm{rap}}}$; determinant $1$; $-i\tilde V_\Phi=\tilde U_{\Psi,\mathrm b}^{-2}$ |
| $\tilde Q_\Phi$ | $iq'_t e_t+\vec Q_\Phi$ | free material element; the argument of the mass-shell operator | $-q'_t e_t+i\vec Q_\Phi$ | general two-level observable; readings $-q'_t\pm\lvert\vec Q_\Phi\rvert$; determinant $(q'_t)^2-\lvert\vec Q_\Phi\rvert^2$; the mass shell is a determinant level |
| $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ | $if'_t e_t+\vec f_\Phi$ | four-force; the proper-time derivative of the four-momentum | $-f'_t e_t+i\vec f_\Phi$ | Hermitian four-force; readings $-f'_t\pm\lvert\vec f_\Phi\rvert$; determinant $f_t'^2-\lvert\vec f_\Phi\rvert^2$ |
| $\tilde{\mathcal L}_\Phi(\vec u)$ | $\tfrac12(ie_t-\vec u)=i\tilde Q_{\mathrm{id}}(\vec u)$ | future null four-vector of a pure state; null, so rank one | $-\tfrac12(e_t+i\vec u)=-\tilde Q_{\mathrm{id}}(\vec u)$ | minus the pure-state projector; eigenvalues $0,\ -1$; null, so rank one |
| $\tilde J_\Phi$ | $ic\rho\,e_t+\vec J_\Phi$ | four-current; the Maxwell source | $-c\rho\,e_t+i\vec J_\Phi$ | Hermitian four-current; readings $-c\rho\pm\lvert\vec J_\Phi\rvert$; determinant $(c\rho)^2-\lvert\vec J_\Phi\rvert^2$ |
| $\tilde A_\Phi$ | $ia'_t e_t+\vec A_\Phi$ | electromagnetic four-potential; gauge-dependent | $-a'_t e_t+i\vec A_\Phi$ | Hermitian connection; readings $-a'_t\pm\lvert\vec A_\Phi\rvert$; determinant $a_t'^2-\lvert\vec A_\Phi\rvert^2$; gauge-dependent |
| $\tilde Q_{\Phi,\mathrm d}$ | $iq'_t e_t+\vec q_\Phi$ | parameter of the linearized diffeomorphism; a symmetry parameter | $-q'_t e_t+i\vec q_\Phi$ | Hermitian diffeomorphism parameter; readings $-q'_t\pm\lvert\vec q_\Phi\rvert$; a symmetry parameter |
| $\tilde{Ξ}_\Phi$ | $\tfrac12(\tilde{Ξ}-\tilde{Ξ}^{*})=iq'_t(x)e_t+\vec q_\Phi(x)$ | the material half of a field, pointwise | $-q'_t(x)e_t+i\vec q_\Phi(x)$ | the informational reading of the material half of a field, pointwise |
| $\tilde E_{\Phi,\imath}$ | frame field, $\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}=g_{\imath\jmath}$; flat frame $ie_t,\vec e_x,\vec e_y,\vec e_z$ | the tetrad of the material sector, one leg per index | flat frame: $-e_t,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z$ | Hermitian frame; in the $2\times2$ image $-I_2$ and the three Pauli matrices; not an effect |
| $\tilde G_{\Phi,\tilde\nabla_\Phi}$ | $(\tilde\nabla_\Phi)^{\natural}G_{\Box,\Phi}$, $\tilde G=ig_te_t+\vec g$ | biquaternionic Green's function of the first-order operator; the kernel that inverts $\tilde\nabla_\Phi$ | $-g_t e_t+i\vec g$ | Hermitian kernel; readings $-g_t\pm\lvert\vec g\rvert$; determinant $g_t^2-\lvert\vec g\rvert^2$; transition amplitude |
| $\tilde Q_{\Phi,\mathrm{gen}}$ | $i\omega'_t e_t+\vec\omega_\Phi$, the anti-Hermitian generator of a norm-preserving flow | anti-Hermitian generator, read in the generator role | $-\omega'_t e_t+i\vec\omega_\Phi$ | Hermitian generator-role observable; readings $-\omega'_t\pm\lvert\vec\omega_\Phi\rvert$; equals $\tilde H_{\Psi,\mathrm{ham}}$ when $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ |
| $s\vec e_{\imath}$ | pure rotation generator about the axis $\vec e_{\imath}$, $s=\frac{m}{4\pi\nu_m}$; unit generator $\vec e_{\imath}$ | pure and arrowed, no tilde | $is\vec e_{\imath}=\tilde S_{\Psi,k}$ | the Hermitian spin operator about the axis; the unit-normalised reading $i\vec e_{\imath}$ is also the boost generator |

**The rapidity.** The four-velocity row carries $\theta_{\mathrm{rap}}$; the four-position and the four-momentum of a uniformly moving particle are written in it. It is one parameter, defined by $\lvert\vec v\rvert=\tanh\theta_{\mathrm{rap}}$, so that $\gamma=\cosh\theta_{\mathrm{rap}}$ and $\sinh\theta_{\mathrm{rap}}=\gamma\lvert\vec v\rvert$, and it is the angle whose addition is the composition of boosts. The coefficients $\vec v$, $\gamma$ and $\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ remain the measured readings and are not replaced; the parameter is the rapidity, the readings are what a laboratory compares. **The direction is the rapidity's own glyph.** $\vec u_{\mathrm{rap}}=\vec v/\lvert\vec v\rvert$ is the unit along the velocity and along the rapidity, and $\vec u_p=\vec p/\lvert\vec p\rvert$ the unit along the momentum; the two coincide for a massive particle, and a massless particle has no rapidity. The arrow marks a pure real element and the subscript is the angle's own letter, so a rapidity's direction takes `rap` exactly as the angle does — not `v`, which is the measured velocity itself, and never a hat (§*No hat accents*). $\vec u_{\mathrm b}$ is not one of these: it is the axis of a boost rotor, $\tilde U_{\Psi,\mathrm b}$ and $\mathcal B_\Psi$, and it names a frame transformation rather than a momentum or a velocity. The four objects called a *boost* and the factor of two between them are separated once in *Norm and Pairing Conventions*, §*The Four Objects Called a Boost*; the glyph is spent once in *Reserved Letters Conventions*, §*Angles: $\theta$*.

**The wave number.** The wave number is the material element $\tilde\Upsilon_\Phi=\tilde P_\Phi=i\nu'_t e_t+\vec\nu_\Phi$ of the material list, defined by one division and by nothing else, with temporal coefficient $\nu'_t=E$ and vector part $\vec\nu_\Phi=\vec p_\Phi$, and $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_t^{\prime\,2}+\lvert\vec\nu_\Phi\rvert^{2}=-\nu_m^{2}$. The gradient acts by left multiplication by $2\pi i\tilde\Upsilon_\Phi$ and the d'Alembertian by $-4\pi^{2}\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}$, so the wave number, the symbol of the gradient and the four-momentum read in inverse lengths are one object, and the three wave numbers of *The Three Wavenumbers of a Particle* are its scalar coefficient, the modulus of its vector part and its norm.

**Two component-wise readings convert it and are not rival definitions.** A display that writes the symbol by components writes $\nu_t^{\prime}-i\vec\nu_\Phi=-i\tilde\Upsilon_\Phi$, with $\nu_t^{\prime}=\omega/(2\pi)$ and $\vec\nu_\Phi=\vec p$, both entries inverse lengths, and the norm reads $\nu_t^{\prime\,2}-\lvert\vec\nu_\Phi\rvert^{2}=\nu_m^{2}$; a display that keeps the coefficients momenta writes instead $-p_te_t+i\vec p=+i\,\tilde\Upsilon_\Phi$, with $p_t=E$, and its norm reads $p_t^{2}-\lvert\vec p\rvert^{2}=m^{2}=\nu_m^{2}$; the two readings coincide because $\omega/(2\pi)=f=E$ here.


## The Informational List

| Informational element | Formula | Note | Material counterpart $-i\tilde Q_\Psi$ | Note on the material counterpart |
|---|---|---|---|---|
| $\tilde H_\Psi$ | $h_t e_t+i\vec h_\Psi$ | general Hermitian observable; readings $h_t\pm\lvert\vec h_\Psi\rvert$; determinant $h_t^2-\lvert\vec h_\Psi\rvert^2$ | $-ih_t e_t+\vec h_\Psi$ | the general material four-vector; matrix eigenvalues $-i(h_t\pm\lvert\vec h_\Psi\rvert)$; determinant $-N(\tilde Q_\Psi)$ |
| $\tilde{Ϛ}_\Psi$ | $\tfrac12(e_t+i\vec s_\Psi)$ | state of the Bloch ball; $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi)=1$; $\lvert\vec s_\Psi\rvert\le1$; the boundary is the pure states | $\tfrac12(-ie_t+\vec s_\Psi)$ | past-pointing timelike four-vector for $\lvert\vec s_\Psi\rvert<1$, whose opposite $+i\tilde{Ϛ}_\Psi$ is future-pointing; null on the boundary, where it is $-\tilde{\mathcal L}_\Phi(\vec u)$ |
| $\tilde{\mathcal E}_\Psi$ | $\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}$, with $0\le\tilde{\mathcal E}_\Psi\le e_t$ | effect of a measurement; outcome of a POVM; a rank-one effect is the idempotent $\tilde Q_{\mathrm{id}}$ | $-i\tilde{\mathcal E}_\Psi$ | the material partner of an effect; a general material element with no separate name |
| $\tilde\Sigma_\Psi$ | $we_t+\tfrac{i}{c}\vec S_{\mathrm P}$ | energy–momentum biquaternion; readings $w\pm\lvert\vec S_{\mathrm P}\rvert/c$; determinant $w^2-\lvert\vec S_{\mathrm P}\rvert^2/c^2$; the light and photon-cloud instances are $\tilde\Sigma_{\Psi,\Lambda}=\Lambda\Lambda^{*}$ and $\tilde\Sigma_{\Psi,\mathrm O}=\tfrac12\mathrm O\,\mathrm O^{*}$ | $-iw e_t+\vec S_{\mathrm P}/c$ | the energy–momentum four-vector |
| $\tilde U_{\Psi,\mathrm b}$ | $\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ | Hermitian positive boost, the frame rotor; $N=1$; eigenvalues $e^{\pm\theta_{\mathrm{rap}}/2}$; generator $\tfrac12 i\vec u_{\mathrm b}$ | $\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}-i\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t$ | anti-Hermitian partner of the frame rotor; determinant $-1$; eigenvalues $-ie^{\pm\theta_{\mathrm{rap}}/2}$ |
| $\mathcal B_\Psi$ | $\cosh\theta_{\mathrm{rap}}\,e_t-i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm b}=\tilde U_{\Psi,\mathrm b}^{-2}$ | four-vector boost factor; eigenvalues $e^{\mp\theta_{\mathrm{rap}}}$, determinant $1$; the four-velocity is $\tilde V_\Phi=i\mathcal B_\Psi$ | $-\tilde V_\Phi=-i\gamma e_t-\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | the past-pointing four-velocity; $\tilde V_\Phi=i\mathcal B_\Psi$ is the forward one for the particle boost, with $\vec u_{\mathrm b}=\vec u_{\mathrm{rap}}$ |
| $\tilde Q_{\mathrm{id}}(\vec u)$ | $\tfrac12(e_t+i\vec u)$, Hermitian idempotent | pure state; $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$; eigenvalues $0,1$ | $-\tilde{\mathcal L}_\Phi(\vec u)=\tfrac12(-ie_t+\vec u)$ | the past-pointing null four-vector, the negative of $\tilde{\mathcal L}_\Phi(\vec u)$; null, so rank one; determinant $0$ |
| $\tilde H_{\Psi,\mathrm{modular}}$ | $-\log\tilde{Ϛ}_\Psi$; $\mathcal M_{\mathrm{mod}}=\exp(-\tilde H_{\Psi,\mathrm{modular}})$ | modular Hamiltonian; the modular flow $\sigma_{r'_t}(\tilde Q)=\mathcal M_{\mathrm{mod}}^{ir'_t}\tilde Q\mathcal M_{\mathrm{mod}}^{-ir'_t}$ | $-i\tilde H_{\Psi,\mathrm{modular}}$ | its material generator; a material element with no separate name |
| $\tilde H_{\Psi,\mathrm{ham}}$ | $h_t e_t+i\vec h_\Psi$ | Hamiltonian; the Hermitian element in the generator role | $-i\tilde H_{\Psi,\mathrm{ham}}=-ih_t e_t+\vec h_\Psi$ | the anti-Hermitian generator $\tilde Q_{\Phi,\mathrm{gen}}$; the central $i$ of the Schrödinger equation |
| $\tilde S_{\Psi,k}$ | $is\vec e_{\imath}$, with $s=\tfrac{m}{4\pi\nu_m}$ | spin operator; readings $\pm s$ | $s\vec e_{\imath}$ | pure rotation generator about the axis; anti-Hermitian, arrowed, no tilde |
| $B_{\mathrm{boost},k}$ | $i\vec e_{\imath}$ | Hermitian boost generator; the pure root $\vec{Ζ}=i\vec e_{\imath}$ of $e_t$ in $\mathbb{B}_\Psi$ | $\vec e_{\imath}$ | the unit rotation generator; anti-Hermitian |
| $\tilde\pi_{\imath}$ | $(p_{\imath}-qA_{\imath})e_t$, Hermitian and central | the mechanical momentum; a central Hermitian operator, a multiple of $e_t$, with $[\tilde\pi_x,\tilde\pi_y]=i\,\frac{1}{2\pi}q B_z e_t$; untagged, and the tilded glyph means this and nothing else | $-i\tilde\pi_{\imath}$ | the material counterpart, a temporal four-vector element with no separate name; dimension a ratio |

## The Generators

**The generator of a norm-preserving flow.** A one-parameter flow $\tilde U(\theta)=\exp(\theta\tilde Q_\Phi)$ is $*$-unitary when its generator is anti-Hermitian, so the generator of every norm-preserving flow is an element of $\mathbb{B}_\Phi$. It is the general material element read in the generator role, and no new letter is spent on it:

$$
\tilde Q_{\Phi,\mathrm{gen}}=i\omega'_t e_t+\vec\omega_\Phi,
\qquad
i\tilde Q_{\Phi,\mathrm{gen}}=-\omega'_t e_t+i\vec\omega_\Phi,
\qquad
\exp(\theta\tilde Q_{\Phi,\mathrm{gen}})=\exp(-i\theta\,i\tilde Q_{\Phi,\mathrm{gen}}).
$$

When the flow is generated by the named Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=h_te_t+i\vec h_\Psi$, the material generator is $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}=-ih_te_t+\vec h_\Psi$ and the reading returns $\tilde H_{\Psi,\mathrm{ham}}=i\tilde Q_{\Phi,\mathrm{gen}}$. The central $i$ in the Schrödinger equation is this switch: the generator of the norm-preserving flow is anti-Hermitian, the observable Hamiltonian is Hermitian, and the factor between them is $i$.

**The rotation generator, the spin and the boost generator.** The rotation about the axis $\vec e_{\imath}$ is generated by the pure real vector $s\vec e_{\imath}$ (the unit generator is $\vec e_{\imath}$), anti-Hermitian and in $\mathbb{B}_\Phi$; it is pure, so it carries the arrow and no tilde, and it is outside the tilde catalogue by the rule that a pure element takes no tilde. Its informational reading is the Hermitian spin operator

$$
\tilde S_{\Psi,k}=i\,s\vec e_{\imath}=\frac{m}{4\pi\nu_m}\,i\vec e_{\imath},
$$

so the material counterpart of the spin operator is the rotation generator $s\vec e_{\imath}$. At unit normalisation the reading is $i\vec e_{\imath}$, the same Hermitian element as the boost generator $B_{\mathrm{boost},k}=i\vec e_{\imath}$ of the Lorentz group, with material counterpart $\vec e_{\imath}$, the unit rotation generator. The algebra's one axis therefore carries a rotation generator in $\mathbb{B}_\Phi$ and a boost generator in $\mathbb{B}_\Psi$: the spin operator is the same Hermitian element at the spin normalisation, and the two roles carry their own normalising constants while the axis is one.

## What Is Not an Element of Either List

**The other sector.** The rows of $\mathbb{B}_\Phi$ — $\tilde\nabla_\Phi$, $\tilde\Lambda_{\Phi,\mathrm{ret}}$, $\tilde R_\Phi$, $\tilde P_\Phi$, $\tilde\Upsilon_\Phi$, $\tilde V_\Phi$, $\tilde Q_\Phi$, $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$, $\tilde{\mathcal L}_\Phi$, $\tilde J_\Phi$, $\tilde A_\Phi$, $\tilde Q_{\Phi,\mathrm d}$, $\tilde{Ξ}_\Phi$, $\tilde E_{\Phi,\imath}$, $\tilde G_{\Phi,\tilde\nabla_\Phi}$, $\tilde Q_{\Phi,\mathrm{gen}}$ and $s\vec e_{\imath}$ — are the material list and not informational elements; their informational readings are $i$ times them. Conversely the rows of $\mathbb{B}_\Psi$ — $\tilde H_\Psi$, $\tilde{Ϛ}_\Psi$, $\tilde{\mathcal E}_\Psi$, $\tilde\Sigma_\Psi$, $\tilde U_{\Psi,\mathrm b}$, $\mathcal B_\Psi$, $\tilde H_{\Psi,\mathrm{modular}}$, $\tilde H_{\Psi,\mathrm{ham}}$, $\tilde S_{\Psi,k}$, $B_{\mathrm{boost},k}$, the Hermitian idempotent $\tilde Q_{\mathrm{id}}$ and the mechanical momentum $\tilde\pi_{\imath}$ — are the informational list and not material elements; their material counterparts are $-i$ times them.

**Real quaternions.** The quaternion-layer rows $\tilde q$, $\tilde p$, $\tilde u$, $\tilde u_{\mathrm r}$, $\tilde u_H$ and $\tilde q_{\mathrm{id}}$ have no fixed sector; multiplying one by $i$ gives one part in each sector.

**No fixed sector.** The generic rows $\tilde Q$, $\tilde U$, $\tilde U_{\mathrm{lor}}$, $\tilde U_{\mathrm{int}}$, $\tilde{Ξ}$, $\tilde Q_{\mathrm{pwf}}$, $\tilde Q_{\mathrm{bws}}$, $\tilde Q_{\mathrm{amp}}$ and $\tilde M_{\mathrm{kraus}}$ range over the full algebra or both halves. A general element splits as $\tilde Q=\tilde Q_\Phi+\tilde Q_\Psi$, and a reading applies to one part only.

**The field strength $\tilde F$.** It lies in $\mathbb{B}_V$ and splits across the two sectors:

$$
\tilde F=i\vec E-c\vec B,
\qquad
i\vec E\in\mathbb{B}_\Psi,
\qquad
-c\vec B\in\mathbb{B}_\Phi .
$$

The electric part $i\vec E$ is Hermitian and its material counterpart is $\vec E$; the magnetic part $-c\vec B$ is anti-Hermitian and its informational reading is $-ic\vec B$. Multiplying the whole field strength by $i$ gives $-\vec E-ic\vec B$, with an anti-Hermitian electric part and a Hermitian magnetic part; the reading of the material part is $-ic\vec B$, while $i\vec E$ is already Hermitian. The field strength is the one fixed field, in field units, with scalar part zero and dimension a ratio, and it is never a generic field: it enters $\tilde\nabla_\Phi\tilde F=-Z\,\tilde J_{\Phi}$, and the dual in the tensor articles is $F_{\mathrm{dual}}$, tilde-free. The generic element-valued field is the $\xi$ family, $\tilde{Ξ}$, qualified by a caret where an article names its role; the derivation articles' $\tilde Q_{\mathrm f}$ writes their element-valued field in the $Q$ family, a local use and not a second field family; *Fueter Theory for Quaternions* writes the Fueter–Sce construction $\tilde F=\Delta_\Phi^{(n-1)/2}f_{\mathrm{ax},0}$, one bound use outside the field strength. The letters named *phi* and *psi*, in either case and in every variant, are not used: the scalar potential is the field $\xi_{\mathrm{scp}}$, the spinor field is $\tilde{Ξ}$, and the rapidity is $\theta_{\mathrm{rap}}$. The whole field strength is not an element of either list.

**The covariant gradient.** The covariant gradient $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i q\tilde A_\Phi$ is the sum of the anti-Hermitian gradient and the Hermitian coupling, hence in neither sector; it has no single reading.

**The readings of the other rows.** The elements $i\tilde\nabla_\Phi$, $i\tilde A_\Phi$, $i\tilde E_{\Phi,\imath}$, $i\tilde{Ξ}_\Phi$ and $i\vec E$ are the informational readings of material elements; they are not separate rows of the informational list, and a reading is a second element and not a second catalogue entry. Likewise the counterparts $-i\tilde{\mathcal E}_\Psi$, $-i\tilde H_{\Psi,\mathrm{modular}}$ and the other $-i$ times a Hermitian row are not separate rows of the material list.

**The Hermitian part of a field.** The field splits as $\tilde{Ξ}=\tilde{Ξ}_\Phi+\tfrac12(\tilde{Ξ}+\tilde{Ξ}^{*})$. The second piece is Hermitian at every point and takes no glyph of its own; it is a projection of the field, while $i\tilde{Ξ}_\Phi$ is the reading of the material part and not the Hermitian part of the field.

**The central rows.** The mass-shell operator $\mathcal M(\tilde Q_\Phi)$, the coupling $q$, the scalar kernels $G_{\Box,\Phi}$ and the other central rows are not elements of either list.

## Checks

The identities below were checked algebraically and on two thousand random elements in double precision; the departures of the sector exchange $(i\tilde Q)^{*}=-i\tilde Q^{*}$, the form signs, the determinant sign and the product rule were zero in the random arithmetic.

- **General material row.** For $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$, the reading $i\tilde Q_\Phi=-q'_t e_t+i\vec Q_\Phi$ is Hermitian with eigenvalues $-q'_t\pm\lvert\vec Q_\Phi\rvert$ and determinant $(q'_t)^2-\lvert\vec Q_\Phi\rvert^2=-N(\tilde Q_\Phi)$.
- **General informational row.** For $\tilde Q_\Psi=h_t e_t+i\vec h_\Psi$ with real coefficients, $-i\tilde Q_\Psi=-ih_t e_t+\vec h_\Psi$ is anti-Hermitian, and $i(-i\tilde Q_\Psi)=\tilde Q_\Psi$ returns the informational element.
- **Forms.** $N(-i\tilde Q_\Psi)=-N(\tilde Q_\Psi)$, $H(-i\tilde Q_\Psi)=H(\tilde Q_\Psi)$, $P(-i\tilde Q_\Psi)=-P(\tilde Q_\Psi)$, $\mathrm{Kr}(-i\tilde Q_\Psi)=\mathrm{Kr}(\tilde Q_\Psi)$.
- **Spectrum and determinant.** The eigenvalues of $\tilde Q_\Psi$ are $\eta_{\pm}=h_t\pm\lvert\vec h_\Psi\rvert$ and $\det\mathsf M_2(\tilde Q_\Psi)=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}=N(\tilde Q_\Psi)$; the material counterpart has matrix eigenvalues $-i(h_t\pm\lvert\vec h_\Psi\rvert)$ and determinant $-N(\tilde Q_\Psi)$.
- **Four-momentum at rest.** At $\vec p_\Phi=0$ and $E=m$, $i\tilde P_\Phi=-me_t$ has the two eigenvalues equal to $-m$; on shell at rapidity $\theta_{\mathrm{rap}}$ the eigenvalues are $-me^{\mp\theta_{\mathrm{rap}}}$ and the determinant is $m^2$.
- **Four-velocity.** $i\tilde V_\Phi=-\gamma e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$ has eigenvalues $-e^{\mp\theta_{\mathrm{rap}}}$ and determinant $1$; $-i\tilde V_\Phi=\tilde U_{\Psi,\mathrm b}^{-2}$.
- **Null four-vector.** $i\tilde{\mathcal L}_\Phi(\vec u)=-\tilde Q_{\mathrm{id}}(\vec u)$ has eigenvalues $0$ and $-1$, determinant $0$.
- **Retarded coefficient.** $i\tilde\Lambda_{\Phi,\mathrm{ret}}=\frac{1}{c\kappa}(e_t+i\vec u_R)=\frac{2}{c\kappa}\tilde Q_{\mathrm{id}}(\vec u_R)$ has eigenvalues $0$ and $2/(c\kappa)$ for $\kappa>0$.
- **State.** For $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ the eigenvalues are $\tfrac12(1\pm\lvert\vec s_\Psi\rvert)$, nonnegative exactly for $\lvert\vec s_\Psi\rvert\le1$; the material counterpart is $\tfrac12(-ie_t+\vec s_\Psi)$. At $\lvert\vec s_\Psi\rvert=1$ the counterpart is $-\tilde{\mathcal L}_\Phi(\vec u)$, null; its informational reading is $\tilde Q_{\mathrm{id}}(\vec u)$ with eigenvalues $0,1$.
- **Idempotent.** $\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u)$ satisfies $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ and has eigenvalues $0,1$; its material counterpart $-\tilde{\mathcal L}_\Phi(\vec u)=\tfrac12(-ie_t+\vec u)$ is null, so rank one.
- **Energy–momentum.** $\tilde\Sigma_\Psi=we_t+\tfrac{i}{c}\vec S_{\mathrm P}$ has eigenvalues $w\pm\lvert\vec S_{\mathrm P}\rvert/c$ and determinant $w^2-\lvert\vec S_{\mathrm P}\rvert^2/c^2$; the material counterpart $-i\tilde\Sigma_\Psi=-iw e_t+\vec S_{\mathrm P}/c$ is the energy–momentum four-vector.
- **Boost.** $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ is positive Hermitian with eigenvalues $e^{\pm\theta_{\mathrm{rap}}/2}$, determinant $1$ and $N=1$; $\mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}$ has eigenvalues $e^{\mp\theta_{\mathrm{rap}}}$ and, for $\vec u_{\mathrm b}=\vec u_{\mathrm{rap}}$, material counterpart $-\tilde V_\Phi$.
- **Generators.** $\tilde H_{\Psi,\mathrm{ham}}$ is Hermitian and $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ is anti-Hermitian, with $i\tilde Q_{\Phi,\mathrm{gen}}=\tilde H_{\Psi,\mathrm{ham}}$ and $\exp(-i\theta\tilde H_{\Psi,\mathrm{ham}})=\exp(\theta\tilde Q_{\Phi,\mathrm{gen}})$ $*$-unitary. $\tilde S_{\Psi,k}=is\vec e_{\imath}$ is Hermitian for real $s$ and its material counterpart $s\vec e_{\imath}$ is anti-Hermitian; $B_{\mathrm{boost},k}=i\vec e_{\imath}$ is Hermitian with material counterpart $\vec e_{\imath}$.
- **Gradient.** $(i\tilde\nabla_\Phi)(i\tilde\nabla_\Phi)^{\natural}=-\Box_\Phi$, and the spatial part is $-2\pi$ times the momentum operator.
- **Products.** $(i\tilde Q_\Psi)(i\tilde R_\Psi)=-\tilde Q_\Psi\tilde R_\Psi$, so the switch is not an algebra homomorphism.

## Scope

The two lists are the dictionary of the two halves and nothing more: the common material elements with their informational reading, and the common informational elements with their material counterpart. The article does not make every Hermitian element an observable, it does not reduce physics to $\mathbb{B}_\Psi$, and it does not carry the spectral and quantum detail beyond the one-line note; that is [States, Observables and the Born Weight](states-observables-and-the-born-weight.html). The material list closes at seventeen: the two leading rows, the thirteen material-element rows and the two generator rows. The informational list closes at twelve: the nine general $\mathbb{B}_\Psi$ rows, the Hermitian idempotent, the mechanical momentum and the Hermitian boost generator.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$ | general material element, $q'_t,\vec Q_\Phi$ real |
| $i\tilde Q_\Phi=-q'_t e_t+i\vec Q_\Phi$ | its informational reading, Hermitian |
| $\eta_\pm=-q'_t\pm\lvert\vec Q_\Phi\rvert$ | eigenvalues of the material reading |
| $-i\tilde Q_\Phi$ | positive representative of a future-timelike four-vector |
| $\tilde Q_\Psi=h_te_t+i\vec h_\Psi$ | general informational element, $h_t,\vec h_\Psi$ real |
| $-i\tilde Q_\Psi=-ih_te_t+\vec h_\Psi$ | its material counterpart, anti-Hermitian |
| $\eta_\pm=h_t\pm\lvert\vec h_\Psi\rvert$ | eigenvalues of the informational element |
| $\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u)$ | Hermitian idempotent, a pure state |
| $-\tilde{\mathcal L}_\Phi(\vec u)=\tfrac12(-ie_t+\vec u)$ | its material counterpart, the past-pointing null four-vector (the negative of $\tilde{\mathcal L}_\Phi(\vec u)$) |
| $\tilde Q_{\Phi,\mathrm{gen}}$ | anti-Hermitian generator of a norm-preserving flow |
| $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ | the generator when the flow is generated by the Hamiltonian |
| $\tilde H_{\Psi,\mathrm{ham}}=i\tilde Q_{\Phi,\mathrm{gen}}$ | the Hamiltonian as the reading of the anti-Hermitian generator |
| $s\vec e_{\imath}$ | rotation generator about the axis $\vec e_{\imath}$, pure and arrowed |
| $\tilde S_{\Psi,k}=is\vec e_{\imath}$ | its reading, the Hermitian spin operator, $s=\tfrac{m}{4\pi\nu_m}$ |
| $i\vec e_{\imath}$ | the unit-normalised reading; the Hermitian boost generator |
| $\vec e_{\imath}$ | its material counterpart, the unit rotation generator |
| $\mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}$ | four-vector boost factor; material counterpart $-\tilde V_\Phi$ |

## Further Reading

- [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html), for the map that produces the reading and its properties.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the Hermitian observable, the pure state and the Born weight.
- [Algebra and Element Conventions](algebra-and-element-conventions.html), for the sectors and the readings.
- [The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html), for the element and its conjugations.
- [The Element and the Conjugations in the Informational Sector](the-element-and-the-conjugations-in-the-informational-sector.html), for the informational element and its conjugations.
- [The Forms, the Norms and the Mass Shell in the Material Sector](the-forms-the-norms-and-the-mass-shell-in-the-material-sector.html), for the forms and the mass shell.
- [The Forms, the Norms and the State Slice in the Informational Sector](the-forms-the-norms-and-the-state-slice-in-the-informational-sector.html), for the forms and the state slice.
- [The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html), for the operators and the cone.
- [The Carriers, the Operators and the Zero-Divisor Cone in the Informational Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-informational-sector.html), for the informational operators and the cone.
- [The Analysis, the Transform and the Singular Sets in the Material Sector](the-analysis-the-transform-and-the-singular-sets-in-the-material-sector.html), for the derivative and the transform.
- [The Analysis, the Transform and the Singular Sets in the Informational Sector](the-analysis-the-transform-and-the-singular-sets-in-the-informational-sector.html), for the informational derivative and the transform.
