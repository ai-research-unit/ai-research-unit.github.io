# __The Informational Reading of the Common Material Elements__

## Introduction

The material sector is the anti-Hermitian half of the biquaternion algebra. An element of it is a four-vector,

$$
\tilde Q_\Phi=i q'_t\,e_t+\vec Q_\Phi,
\qquad
q'_t\in\mathbb{R},\quad
\vec Q_\Phi=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,\quad
q_x,q_y,q_z\in\mathbb{R},
$$

and the sector is

$$
\mathbb{B}_\Phi=\bigl\{\tilde Q\in\mathbb{B}\ :\ \tilde Q^{*}=-\tilde Q\bigr\},
\qquad
\mathbb{B}_\Psi=\bigl\{\tilde Q\in\mathbb{B}\ :\ \tilde Q^{*}=\tilde Q\bigr\},
\qquad
\mathbb{B}=\mathbb{B}_\Phi\oplus\mathbb{B}_\Psi
$$

as real vector spaces. The central scalar $i$ is the complex structure of the carrier,

$$
J(\tilde Q)=i\tilde Q,
$$

and multiplication by it exchanges the two sectors:

$$
i\mathbb{B}_\Phi=\mathbb{B}_\Psi,
\qquad
i\mathbb{B}_\Psi=\mathbb{B}_\Phi .
$$

The operation studied here is the **informational reading of a material element**,

$$
\tilde Q_\Phi\longmapsto i\tilde Q_\Phi\in\mathbb{B}_\Psi .
$$

A reading belongs to the element read, not to the writer: the writer forms the second element, and multiplication by the central $i$ constructs it. The word *transfer* is not used for this map.

**The result in one line.** The informational reading of a material element is its multiple by the central $i$; it is a linear bijection from $\mathbb{B}_\Phi$ onto $\mathbb{B}_\Psi$, it preserves the Hermitian form and reverses the quaternionic norm, and it is not an algebra homomorphism; the seventeen common material entries are read into Hermitian elements whose spectra are the two null combinations, whose determinant is the invariant, and whose quantum roles are listed entry by entry. The sign $+i$ is the informational reading; $-J$ is the same exchange with the opposite orientation; the positive representative of a future-timelike four-vector is $-i\tilde Q_\Phi$; and for a generator the Hermitian representative selected by the generator sign is $+i\tilde Q_\Phi$. The catalogue is a dictionary of the material half, not a reduction of all physics to $\mathbb{B}_\Psi$.

## The Operation

**Definition and Hermiticity.** For $\tilde Q_\Phi^{*}=-\tilde Q_\Phi$,

$$
(i\tilde Q_\Phi)^{*}=\bar i\,\tilde Q_\Phi^{*}=(-i)(-\tilde Q_\Phi)=i\tilde Q_\Phi .
$$

So the informational reading is Hermitian at every material element. The map is real-linear and bijective, with inverse

$$
\tilde Q_\Psi\longmapsto -i\tilde Q_\Psi .
$$

Multiplication acts on the whole element, not on one coefficient: if $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$, then

$$
i\tilde Q_\Phi=-q'_t\,e_t+i\vec Q_\Phi .
$$

**The forms.** The Hermitian form $H(\tilde Q)=\mathrm{Sc}(\tilde Q\tilde Q^{*})$ is positive definite and is preserved:

$$
H(i\tilde Q_\Phi)=(q'_t)^{2}+\lvert\vec Q_\Phi\rvert^{2}=H(\tilde Q_\Phi)\ge 0,
$$

with equality only at the zero element. The quaternionic norm reverses sign:

$$
N(i\tilde Q_\Phi)=-N(\tilde Q_\Phi),
\qquad
N(\tilde Q_\Phi)=-q_t'^2+\lvert\vec Q_\Phi\rvert^{2},
\qquad
\det\mathsf M_2(i\tilde Q_\Phi)=-N(\tilde Q_\Phi)=q_t'^2-\lvert\vec Q_\Phi\rvert^{2}.
$$

The determinant is the invariant of the Hermitian representative, and the mass shell is the determinant level $\det\mathsf M_2(i\tilde P_\Phi)=m^{2}$.

**Not an algebra map and not a conjugation.** For two material elements,

$$
(i\tilde Q_{\Phi,1})(i\tilde Q_{\Phi,2})=-\tilde Q_{\Phi,1}\tilde Q_{\Phi,2},
$$

so the map is multiplicative in the central sense $i(\tilde Q_1\tilde Q_2)=(i\tilde Q_1)\tilde Q_2=\tilde Q_1(i\tilde Q_2)$ but is not an algebra homomorphism. The material sector is not a subalgebra: for $A,B\in\mathbb{B}_\Phi$, $(AB)^{*}=BA$, so $AB$ is Hermitian when $A,B$ commute, anti-Hermitian when they anticommute, and mixed in general. The operation applies to the material part of a product and not to products as products. It is not a conjugation: it is multiplication by a central scalar, not an involution. It does not make the material element Hermitian all along; the material element stays anti-Hermitian and the Hermitian element is its representative. It is not yet a self-adjoint operator on a Hilbert space: the algebra supplies a Hermitian coefficient, and a Hilbert-space adjoint still needs a domain and an inner product. And it does not turn every Hermitian element into a physical observable; the catalogue below contains observables, fields, operators, parameters, projectors, frames and kernels, and the notes name which is which.

**The matrix image and the spectrum.** In the $2\times2$ image $e_t\mapsto I_2$ and $i\vec e_{\imath}\mapsto\sigma_{\imath}$, the informational reading is the Hermitian matrix

$$
\mathsf M_2(i\tilde Q_\Phi)=-q'_t I_2+q_x\sigma_x+q_y\sigma_y+q_z\sigma_z .
$$

Its two eigenvalues are real:

$$
\eta_\pm=-q'_t\pm\lvert\vec Q_\Phi\rvert,
$$

with trace $-2q'_t$ and determinant $q_t'^2-\lvert\vec Q_\Phi\rvert^{2}$. The eigenprojectors, for $\vec Q_\Phi\ne0$ and $\vec u_q=\vec Q_\Phi/\lvert\vec Q_\Phi\rvert$, are the pure-state idempotents

$$
\tilde\Pi_\pm=\tfrac12\bigl(e_t\pm i\vec u_q\bigr)\in\mathbb{B}_\Psi,
\qquad
\tilde\Pi_\pm^{2}=\tilde\Pi_\pm,
\qquad
\tilde\Pi_+\tilde\Pi_-=0,
\qquad
\tilde\Pi_++\tilde\Pi_-=e_t,
$$

and

$$
i\tilde Q_\Phi=\eta_+\tilde\Pi_++\eta_-\tilde\Pi_- .
$$

For a normalised state $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$, $\lvert\vec s_\Psi\rvert\le1$, the Born weights are

$$
p_\pm=\frac{\langle\tilde{Ϛ}_\Psi,\tilde\Pi_\pm\rangle_{*}}{\langle\tilde{Ϛ}_\Psi,e_t\rangle_{*}}
=\tfrac12\bigl(1\pm\vec s_\Psi\cdot\vec u_q\bigr),
$$

and the expectation is

$$
\langle i\tilde Q_\Phi\rangle_{\tilde{Ϛ}_\Psi}
=-q'_t+\vec s_\Psi\cdot\vec Q_\Phi .
$$

**The distinction from the Wick coefficient map.** A map that multiplies the time coefficient alone is the Wick coefficient map $W=\mathrm{diag}(-i,1,1,1)$ of *Interpretation of the Wick Rotation in the Biquaternion Universe*. $W$ carries $\mathbb{B}_\Phi$ to the quaternion subspace $\mathbb{B}_H$; it is a change of real slice, not the central exchange $J$. The informational reading multiplies the whole element and exchanges $\mathbb{B}_\Phi$ with $\mathbb{B}_\Psi$.

## The Sign and the Representative

The direction of the multiplication is fixed by the complex structure $J$. The opposite orientation $-J$ is the same exchange:

$$
i\tilde Q_\Phi\in\mathbb{B}_\Psi,
\qquad
-i\tilde Q_\Phi\in\mathbb{B}_\Psi,
\qquad
(i\tilde Q_\Phi)^{*}=i\tilde Q_\Phi,
\qquad
(-i\tilde Q_\Phi)^{*}=-i\tilde Q_\Phi .
$$

The two elements $i\tilde Q_\Phi$ and $-i\tilde Q_\Phi$ are both Hermitian; they have the same eigenprojectors and the same Born weights, and their eigenvalues are opposite in sign. Neither is a different physics. A sign written in an article names the representative it names, not a second definition of the exchange.

**Positive representative.** For a future-timelike material four-vector the **positive representative** is $-i\tilde Q_\Phi$, the orientation whose scalar part is positive:

$$
-i\tilde P_\Phi=E e_t-i\vec p_\Phi,
\qquad
-i\tilde R_\Phi=r'_t e_t-i\vec r_\Phi,
\qquad
-i\tilde J_\Phi=c\rho e_t-i\vec J_\Phi .
$$

The opposite orientation, relative to the positive representative, is the informational reading $i\tilde P_\Phi=-E e_t+i\vec p_\Phi$, with spectrum $-E\pm\lvert\vec p_\Phi\rvert$ and determinant $m^{2}$. The positive representative has eigenvalues $E\mp\lvert\vec p_\Phi\rvert\ge0$ on the future mass shell. The Hermitian reading $i\tilde Q_\Phi$ is positive semidefinite exactly when $-q'_t\ge\lvert\vec Q_\Phi\rvert$; for a future-timelike material vector this fails, and $-i\tilde Q_\Phi$ is the positive operator. For a null element the sign follows the sign of its scalar part; the retarded coefficient $\tilde\Lambda_{\Phi,\mathrm{ret}}$ is already positive in the displayed orientation $i\tilde\Lambda_{\Phi,\mathrm{ret}}=\frac1\kappa(e_t+i\vec u_R)$, and the null pure-state vector has the positive representative $-i\tilde{\mathcal L}_\Phi=\tilde Q_{\mathrm{id}}(\vec u)$. A null material vector of nonzero rank is rank one, so its reading is a nonzero multiple of a pure-state projector, with sign fixed by the same convention.

**The generator sign.** When the material element is a generator, the Hermitian representative selected by the generator sign is the informational reading $+i$ times it; that representative is the observable in the generator role:

$$
\tilde H_{\Psi,\mathrm{ham}}=i\tilde Q_\Phi
\quad\text{with}\quad
\tilde Q_\Phi=-i\tilde H_{\Psi,\mathrm{ham}},
\qquad
\tilde S_{\Psi,k}=i(s\vec e_{\imath}).
$$

The phrase "the Hermitian representative selected by the positivity or generator convention" is the precise one. It is not a claim that every Hermitian element is an observable: the catalogue below contains observables, operators, fields, parameters, projectors, frames and kernels. *Hermitian representative* describes the resulting element; it is not the name of the operation.

## The Catalogue

The catalogue is closed at seventeen rows: the fifteen entries of *Common Elements Conventions* (the two operator rows $\tilde\nabla_\Phi$ and $\tilde\Lambda_{\Phi,\mathrm{ret}}$, and the thirteen material-element rows) and the two generator rows, the anti-Hermitian generator $\tilde Q_{\Phi,\mathrm{gen}}$ and the rotation generator $s\vec e_{\imath}$. The table gives the material element, its informational reading $i\tilde Q_\Phi$, the spectrum, invariant or type, and the quantum role.

| Material element | Informational reading $i\tilde Q_\Phi$ | Spectrum, invariant or type | Quantum role |
|---|---|---|---|
| $\tilde\nabla_\Phi$ | $e_t\partial_{r'_t}+i\sum_{\imath}\vec e_{\imath}\partial_{r_{\imath}}$ | operator; coefficient matrix Hermitian | Hermitian derivative; spatial part is the momentum operator; Dirac derivative |
| $\tilde\Lambda_{\Phi,\mathrm{ret}}$ | $\frac1\kappa(e_t+i\vec u_R)$ | $0,\ 2/\kappa$; determinant $0$ | positive multiple of the retarded pure-state projector |
| $\tilde R_\Phi$ | $-r'_t e_t+i\vec r_\Phi$ | $-r'_t\pm\lvert\vec r_\Phi\rvert$; determinant $r_t'^2-\lvert\vec r\rvert^2$ | Hermitian event representative; two null readings |
| $\tilde P_\Phi$ | $-E e_t+i\vec p_\Phi$ | $-E\pm\lvert\vec p\rvert$; determinant $m^2$ | four-momentum observable; mass is the determinant |
| $\tilde\Upsilon_\Phi$ | $-\nu'_t e_t+i\vec\nu_\Phi$ | $-\nu'_t\pm\lvert\vec\nu_\Phi\rvert$; determinant $\nu_m^2$ | wave-number observable; momentum in inverse lengths |
| $\tilde V_\Phi$ | $-\gamma e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | $-e^{\mp\theta_{\mathrm{rap}}}$; determinant $1$ | Hermitian boost factor; Doppler readings |
| $\tilde Q_\Phi$ | $-q'_t e_t+i\vec Q_\Phi$ | $-q'_t\pm\lvert\vec Q_\Phi\rvert$; determinant $(q'_t)^2-\lvert\vec Q_\Phi\rvert^2$ | general two-level observable; mass shell is a determinant level |
| $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ | $-f'_t e_t+i\vec f_\Phi$ | $-f'_t\pm\lvert\vec f\rvert$; determinant $f_t'^2-\lvert\vec f\rvert^2$ | Hermitian four-force; rate of the momentum expectation |
| $\tilde{\mathcal L}_\Phi$ | $-\tfrac12(e_t+i\vec u)$ | $0,\ -1$; determinant $0$ | minus the pure-state projector; null is rank one |
| $\tilde J_\Phi$ | $-c\rho\,e_t+i\vec J_\Phi$ | $-c\rho\pm\lvert\vec J\rvert$; determinant $(c\rho)^2-\lvert\vec J\rvert^2$ | Hermitian four-current; probability or charge current |
| $\tilde A_\Phi$ | $-a'_t e_t+i\vec A_\Phi$ | $-a'_t\pm\lvert\vec A\rvert$; determinant $a_t'^2-\lvert\vec A\rvert^2$ | Hermitian connection; enters the covariant derivative; gauge-dependent |
| $\tilde Q_{\Phi,\mathrm d}$ | $-q'_t e_t+i\vec q_\Phi$ | $-q'_t\pm\lvert\vec q_\Phi\rvert$; determinant $q_t'^2-\lvert\vec q_\Phi\rvert^2$ | Hermitian diffeomorphism parameter; symmetry parameter |
| $\tilde\Xi_\Phi$ | $-q'_t(x)e_t+i\vec q_\Phi(x)$ | pointwise; reads as a field | informational reading of the material half of a field |
| $\tilde E_{\Phi,\imath}$ | $i\tilde E_{\Phi,\imath}$ | type: frame; flat frame gives $-e_t$ and $i\vec e_{\imath}$ | Hermitian frame; Pauli matrix basis; not an effect |
| $\tilde G_{\Phi,\tilde\nabla_\Phi}$ | $i(\tilde\nabla_\Phi)^{\natural}G_{\Box,\Phi}$ | type: kernel; real kernel gives Hermitian kernel | Hermitian propagator kernel; transition amplitude |
| $\tilde Q_{\Phi,\mathrm{gen}}$ | $-\omega'_t e_t+i\vec\omega_\Phi$ | $-\omega'_t\pm\lvert\vec\omega_\Phi\rvert$; determinant $(\omega'_t)^2-\lvert\vec\omega_\Phi\rvert^2$ | Hermitian generator-role observable; equals $\tilde H_{\Psi,\mathrm{ham}}$ when $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ |
| $s\vec e_{\imath}$ | $is\vec e_{\imath}=\tilde S_{\Psi,k}$ | Hermitian spin operator; the unit reading $i\vec e_{\imath}$ is the boost generator | spin observable about the axis; the rotation generator's reading |

For the future-timelike four-vector entries the positive representative is the negative of the displayed informational reading, for example $-i\tilde P_\Phi=Ee_t-i\vec p_\Phi$. The retarded coefficient is already positive in the displayed orientation. The operator, frame and kernel entries have no scalar-positivity rule; their displayed sign is the algebraic informational reading. The null pure-state entry has the positive representative $-i\tilde{\mathcal L}_\Phi(\vec u)=\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u)$, the pure-state idempotent, which is the negative of the displayed informational reading $i\tilde{\mathcal L}_\Phi(\vec u)=-\tilde Q_{\mathrm{id}}(\vec u)$.

**The two generator rows.** The anti-Hermitian generator $\tilde Q_{\Phi,\mathrm{gen}}=i\omega'_t e_t+\vec\omega_\Phi$ is the general material element in the generator role of a norm-preserving flow; its reading is the Hermitian generator-role observable, and it is the Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$ when $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$. The rotation generator $s\vec e_{\imath}$ is pure, so it carries the arrow and no tilde, and it is outside the tilde catalogue of *Common Elements Conventions*; it is included as the seventeenth row because it is the material preimage of the spin observable $\tilde S_{\Psi,k}=is\vec e_{\imath}$. The same Hermitian element $i\vec e_{\imath}$ is the boost generator $B_{\mathrm{boost},k}$ of the Lorentz group, so one axis carries a rotation generator in $\mathbb{B}_\Phi$ and a boost generator in $\mathbb{B}_\Psi$.

## Notes on the Entries

**The operator rows.** For the gradient

$$
\tilde\nabla_\Phi=-i\,e_t\frac{\partial}{\partial r'_t}
+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial}{\partial r_{\imath}},
$$

the reading is the Hermitian differential operator

$$
i\tilde\nabla_\Phi
=e_t\frac{\partial}{\partial r'_t}
+i\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial}{\partial r_{\imath}},
\qquad
(i\tilde\nabla_\Phi)(i\tilde\nabla_\Phi)^{\natural}=-\Box_\Phi,
$$

The spatial part is $-2\pi$ times the momentum operator: $\vec p=-i\frac{1}{2\pi}\vec\nabla_\Phi=-\frac{1}{2\pi}i\vec\nabla_\Phi$. Its temporal part is the frequency symbol; in the Dirac equation $\tilde\nabla_\Phi$ is the first-order Dirac operator and $i\tilde\nabla_\Phi$ is the Hermitian derivative term. This is an operator-valued element, not a value at a point; the algebraic star supplies its Hermitian coefficient, and the Hilbert-space adjoint is supplied separately by the inner product and integration by parts. The retarded coefficient is the null element

$$
\tilde\Lambda_{\Phi,\mathrm{ret}}
=\frac1\kappa\bigl(-i e_t+\vec u_R\bigr),
\qquad
\kappa=1-\vec u_R\cdot\vec v,
\qquad
N(\tilde\Lambda_{\Phi,\mathrm{ret}})=0,
$$

and its reading is

$$
i\tilde\Lambda_{\Phi,\mathrm{ret}}
=\frac1\kappa\bigl(e_t+i\vec u_R\bigr)
=\frac2\kappa\,\tilde Q_{\mathrm{id}}(\vec u_R),
\qquad
\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u).
$$

For the subluminal retarded denominator $\kappa>0$ this is a positive rank-one Hermitian element with eigenvalues $0$ and $2/\kappa$.

**The kinematic four-vectors.** The four-position $\tilde R_\Phi=ir'_t e_t+\vec r_\Phi$ has reading $-r'_t e_t+i\vec r_\Phi$, readings $-r'_t\pm\lvert\vec r_\Phi\rvert$ (minus the two null coordinates of the displacement), and determinant $r_t'^2-\lvert\vec r_\Phi\rvert^2=-N(\tilde R_\Phi)$. Its Hermitian representative is the two-outcome event observable of the algebra; its eigenstates are the pure states along the null directions $\pm\vec u_r$, and it is not the three-component position operator of nonrelativistic quantum mechanics and does not promote time to an operator. A future-timelike displacement gives a negative-definite reading, whose positive representative is $-i\tilde R_\Phi$; a spacelike displacement gives one positive and one negative reading; a null displacement gives one zero reading and rank one. The four-momentum $\tilde P_\Phi=iE e_t+\vec p_\Phi$ has reading $-E e_t+i\vec p_\Phi$, readings $-E\pm\lvert\vec p_\Phi\rvert$ (the two light-cone energies), and determinant $E^{2}-\lvert\vec p_\Phi\rvert^{2}=m^{2}$; on the future mass shell this reading is negative semidefinite, and the positive representative is $-i\tilde P_\Phi$. The four-momentum is the generator of spacetime translations and the label of plane-wave states; its Hermitian representative is the momentum observable with the two null pure states $\tilde\Pi_\pm=\tfrac12(e_t\pm i\vec u_p)$ as eigenstates and the light-cone energies as readings, and it is not the Hamiltonian, which is the separate Hermitian element generating evolution on the state. The wave-number biquaternion $\tilde\Upsilon_\Phi=\tilde P_\Phi=i\nu'_t e_t+\vec\nu_\Phi$ has the same reading with $\nu'_t=E$ and $\vec\nu_\Phi=\vec p_\Phi$, readings $-\nu'_t\pm\lvert\vec\nu_\Phi\rvert$, and determinant $\nu_t'^2-\lvert\vec\nu_\Phi\rvert^2=\nu_m^{2}$; it is the symbol of the gradient, and the factor $2\pi$ is the normalization of the Fourier phase. The four-velocity $\tilde V_\Phi=i\gamma e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ has reading $-\gamma e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, readings $-e^{\mp\theta_{\mathrm{rap}}}$, and determinant $1$; its positive representative is

$$
-i\tilde V_\Phi=\cosh\theta_{\mathrm{rap}}\,e_t-i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}
=\tilde U_{\Psi,\mathrm b}^{-2},
$$

the Hermitian boost factor; its readings are the two Doppler factors $e^{\mp\theta_{\mathrm{rap}}}$ along the boost axis, and it is not the velocity operator of the Dirac theory. The boost is not a unitary channel on the trace-one state slice: the congruence by $\tilde U_{\Psi,\mathrm b}$ carries the state off the slice and preserves the cone and the biquaternion norm; the Hermitian reading is the observable side of that boost. The free material element $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$ gives the general two-level observable; its matrix image is an arbitrary Hermitian $2\times2$ matrix with coefficients $-q'_t$ and $\vec Q_\Phi$, and the mass-shell operator is

$$
\mathcal M(\tilde Q_\Phi)=N(\tilde Q_\Phi)+m^{2}
=m^{2}-\det\mathsf M_2(i\tilde Q_\Phi),
$$

so its zero set is the determinant level $\det(i\tilde Q_\Phi)=m^{2}$. The trace fixes the energy coefficient and the determinant fixes the invariant; the map is onto, and the mass shell is one level of the determinant. The four-force $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=if'_t e_t+\vec f_\Phi=d\tilde P_\Phi/d\tau$ has reading $-f'_t e_t+i\vec f_\Phi$, readings $-f'_t\pm\lvert\vec f_\Phi\rvert$, and determinant $f_t'^2-\lvert\vec f_\Phi\rvert^2$. Its Hermitian representative is the rate at which the momentum observable changes; in a state its expectation is the proper-time derivative of the momentum expectation, the Ehrenfest relation for this algebra. It is a Hermitian current rather than a conserved charge: it does not commute with the Hamiltonian in general, and its measurement is a transition or rate, not a sharp conserved reading.

**The null vector and the currents.** For a unit real vector $\vec u$, the future null four-vector of the pure state is

$$
\tilde{\mathcal L}_\Phi(\vec u)=i\tilde Q_{\mathrm{id}}(\vec u)
=\tfrac12 i e_t-\tfrac12\vec u,
\qquad
N(\tilde{\mathcal L}_\Phi)=0,
$$

and its reading is

$$
i\tilde{\mathcal L}_\Phi(\vec u)
=-\tilde Q_{\mathrm{id}}(\vec u)
=-\tfrac12\bigl(e_t+i\vec u\bigr),
$$

with eigenvalues $0$ and $-1$, determinant zero. The opposite sign gives the pure-state projector $\tilde Q_{\mathrm{id}}(\vec u)$. The null four-vector reads as minus the pure-state projector; up to the central phase and sign it is the pure state itself, on the boundary of the Bloch ball, not a mixed state. For a state $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$, the Born weight of that projector is $\tfrac12(1+\vec s_\Psi\cdot\vec u)$; the null cone of the material sector is the set of pure-state projectors, the rank-one condition of the Hermitian reading is the nullness of the material vector, and an element of the material null cone is a pure quantum state written from the other side. The Maxwell four-current $\tilde J_\Phi=ic\rho\,e_t+\vec J_\Phi$ has reading $-c\rho\,e_t+i\vec J_\Phi$, readings $-c\rho\pm\lvert\vec J_\Phi\rvert$, and determinant $(c\rho)^2-\lvert\vec J_\Phi\rvert^2$; for a timelike current $\tilde J_\Phi=\rho_0\tilde V_\Phi$ with $\rho_0>0$ the determinant is $\rho_0^{2}$, and the positive version $-i\tilde J_\Phi$ has eigenvalues $\rho_0 e^{\mp\theta_{\mathrm{rap}}}$. The Hermitian reading is the conserved probability current of a state or the charge current of a field: its time component is the density, its spatial part the flux, and the continuity equation states that the divergence of the Hermitian current vanishes. The determinant is the rest-frame density squared; the current is a source, not a state, and a detector couples to the Hermitian current operator. The combined electro-gravimagnetic source of the programme adds a magnetic contribution in $\mathbb{B}_\Psi$ to the same glyph; that combined source is in neither sector when the added piece is nonzero, and the reading of this section applies to the Maxwell current and not to the combined source. The four-potential $\tilde A_\Phi=ia'_t e_t+\vec A_\Phi$, with $a'_t=\xi_{\mathrm{scp}}/c$, has reading $-a'_t e_t+i\vec A_\Phi$, readings $-a'_t\pm\lvert\vec A_\Phi\rvert$, and determinant $a_t'^2-\lvert\vec A_\Phi\rvert^2$. Under the gauge shift $\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\xi_{\mathrm{cph}}$, the reading shifts by $-i\tilde\nabla_\Phi\xi_{\mathrm{cph}}$. The potential is a Hermitian connection, gauge-dependent and not an effect: it enters the covariant derivative $D_{\imath}=\partial_{\imath}+2\pi i q A_{\imath}$ and the minimal-coupling Hamiltonian, its time component is the electric potential energy of a charge, and its vector part couples to the current. The gauge-invariant content is the field strength and the loop phase of parallel transport, the Aharonov–Bohm phase; a potential has no measurement bound $0\le i\tilde A_\Phi\le e_t$.

**The parameter, the field, the frame and the kernel.** The diffeomorphism parameter $\tilde Q_{\Phi,\mathrm d}=iq'_t e_t+\vec q_\Phi$ has reading $-q'_t e_t+i\vec q_\Phi$, readings $-q'_t\pm\lvert\vec q_\Phi\rvert$, and determinant $q_t'^2-\lvert\vec q_\Phi\rvert^2$; it shifts the frame field by a Hermitian gradient and is a symmetry parameter, not an observable. In quantum theory a coordinate transformation is generated by the stress-energy tensor, the Hamiltonian and momentum constraints in the quantum-gravity reading; the parameter itself is a c-number that labels the transformation, while the generator is a Hermitian operator on the state space. The parameter shifts the frame field by a Hermitian gradient, and the gauge-invariant content of the diffeomorphism lies in the generator; it is not the modular Hamiltonian and not an effect. For a biquaternion-valued field $\tilde\Xi(x)=\Xi_t(x)e_t+\vec\Xi(x)$, the material part is

$$
\tilde\Xi_\Phi(x)=\tfrac12\bigl(\tilde\Xi(x)-\tilde\Xi(x)^{*}\bigr)
=\tfrac12\bigl(\tilde\Xi(x)+\tilde\Xi(x)^{\flat}\bigr),
$$

anti-Hermitian at every point; writing $\tilde\Xi_\Phi=i q'_t(x)e_t+\vec q_\Phi(x)$ with real functions, its reading is $i\tilde\Xi_\Phi=-q'_t(x)e_t+i\vec q_\Phi(x)$. The reading is pointwise, and it is not the Hermitian part $\tfrac12(\tilde\Xi+\tilde\Xi^{*})$ of the same field: for a real quaternion field $a e_t+\vec b$, the material part is $\vec b$ and the Hermitian part is $a e_t$, and their readings are different objects. For the electromagnetic field, the material part of the field strength is the magnetic part $-c\vec B$, and its reading is $-ic\vec B$; the electric part $i\vec E$ is already Hermitian. For a fermionic field the reading is defined coefficientwise, but the quantum adjoint includes the Grassmann/Fock adjoint and the field is not a classical observable; the reading does not change the statistics. The frame field $\tilde E_{\Phi,\imath}$ satisfies

$$
\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}=g_{\imath\jmath},
\qquad
\tilde E_{\Phi,\imath}\in\mathbb{B}_\Phi;
$$

in the flat material frame the time leg is $i e_t$ and the space legs are $\vec e_x,\vec e_y,\vec e_z$, so their readings are

$$
i\tilde E_{\Phi,0}=-e_t,
\qquad
i\tilde E_{\Phi,x}=i\vec e_x,\quad
i\tilde E_{\Phi,y}=i\vec e_y,\quad
i\tilde E_{\Phi,z}=i\vec e_z .
$$

In the $2\times2$ image these are $-I_2$ and the three Pauli matrices: a Hermitian frame and the Pauli basis, not an effect. The space legs are exactly the space legs of the informational frame, $i\vec e_{\imath}$; the time leg is $-e_t$, the negative of the informational frame's $e_t$, the same sign convention that makes the future-timelike reading negative definite. In quantum theory these are the operator basis of a qubit: the space legs are the spin-component observables along the frame axes and the time leg is the unit observable up to sign. The frame is not itself a physical observable; it is the local reference frame in which components are read and depends on the chosen tetrad. It is not the effect either: $i\tilde E_\Phi$ is Hermitian, but the effect is the separate calligraphic $\tilde{\mathcal E}_\Psi$ bounded by $0\le\tilde{\mathcal E}_\Psi\le e_t$. The first-order Green's function

$$
\tilde G_{\Phi,\tilde\nabla_\Phi}
=(\tilde\nabla_\Phi)^{\natural}G_{\Box,\Phi},
\qquad
\tilde\nabla_\Phi\tilde G_{\Phi,\tilde\nabla_\Phi}
=-\delta^{(4)}
$$

has imaginary scalar part and real vector part; writing $\tilde G=i g_t e_t+\vec g$, its reading is $-g_t e_t+i\vec g$, a Hermitian kernel with readings $-g_t\pm\lvert\vec g\rvert$ and determinant $g_t^2-\lvert\vec g\rvert^2$. Its role is the Hermitian propagator kernel and transition amplitude: in the spectral representation the sum over intermediate modes with positive spectral weight, and in the causal reading the retarded or principal-value kernel. The kernel of the resolvent defines the propagator; the Hermitian combination carries the one-particle positivity and its pole is the mass shell. The $i\varepsilon$ of the Feynman kernel is a complex deformation of the real kernel and is not a Hermitian element; the reading is applied to the real kernel before that analytic continuation, and its role is the positivity and completeness of the intermediate-state expansion.

## What Is Not in the List

The catalogue is the material half and nothing more. The following rows are outside the seventeen.

**Already Hermitian.** The rows of $\mathbb{B}_\Psi$ — $\tilde H_\Psi$, $\tilde H_{\Psi,\mathrm{ham}}$, $\tilde S_{\Psi,k}$, $\tilde{\mathcal E}_\Psi$, $\tilde{Ϛ}_\Psi$, $\tilde H_{\Psi,\mathrm{modular}}$, $\tilde\Sigma_\Psi$ and the Hermitian idempotent $\tilde Q_{\mathrm{id}}$ — are not material elements. Their material preimages, when wanted, are $-i$ times them.

**Real quaternions.** The quaternion-layer rows $\tilde q$, $\tilde p$, $\tilde u$, $\tilde u_{\mathrm r}$, $\tilde u_H$ and $\tilde q_{\mathrm{id}}$ have no fixed sector; multiplying one by $i$ gives one part in each sector.

**No fixed sector.** The generic rows $\tilde Q$, $\tilde U$, $\tilde U_{\mathrm{lor}}$, $\tilde U_{\mathrm{int}}$, $\tilde\Xi$, $\tilde{\mathcal F}$, $\tilde G$, $\tilde Q_{\mathrm{amp}}$ and $\tilde M_{\mathrm{kraus}}$ range over the full algebra or both halves. A general element splits as $\tilde Q=\tilde Q_\Phi+\tilde Q_\Psi$, and the reading applies to the material part only.

**The field strength $\tilde F$.** It lies in $\mathbb{B}_V$ and splits across the two sectors:

$$
\tilde F=i\vec E-c\vec B,
\qquad
i\vec E\in\mathbb{B}_\Psi,
\qquad
-c\vec B\in\mathbb{B}_\Phi .
$$

Multiplying the whole field strength by $i$ gives $-\vec E-ic\vec B$, with an anti-Hermitian electric part and a Hermitian magnetic part. The reading of the material part is $-ic\vec B$, the Hermitian magnetic field; the electric part $i\vec E$ is already Hermitian.

**The covariant gradient.** The covariant gradient

$$
\tilde\nabla_{\mathrm{gco},\Phi}
=\tilde\nabla_\Phi+2\pi i q\tilde A_\Phi
$$

is the sum of the anti-Hermitian gradient and the Hermitian coupling, hence in neither sector; it has no single informational reading. Its derivative part and connection part are kept apart by the algebra.

**The central and scalar rows.** The mass-shell operator $\mathcal M(\tilde Q_\Phi)$, the coupling $q$, the scalar kernels $G_{\Box,\Phi}$, the amplitudes $G_F(\omega,\vec p)$ and the other central rows are not material elements.

## The Inverse Direction

The reading is a bijection, so every informational element has the unique material preimage

$$
\tilde Q_\Phi=-i\tilde Q_\Psi
=-iq_t e_t+q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z
$$

for $\tilde Q_\Psi=q_t e_t+i(q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z)$. The inverse direction is the material reading of an informational element.

| Hermitian element in $\mathbb{B}_\Psi$ | Material preimage in $\mathbb{B}_\Phi$ | Reading of the preimage |
|---|---|---|
| generic informational element $\tilde Q_\Psi$ | $-i\tilde Q_\Psi$ | the generic material element $\tilde Q_\Phi$ |
| general observable $\tilde H_\Psi$ | $-i\tilde H_\Psi$ | the four-vector of the observable's coefficients |
| Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$ | $-i\tilde H_{\Psi,\mathrm{ham}}$ | the anti-Hermitian generator of unitary evolution |
| spin $\tilde S_{\Psi,k}=is\vec e_{\imath}$ | $s\vec e_{\imath}$ | the rotation generator |
| energy–momentum $\tilde\Sigma_\Psi$ | $-i\tilde\Sigma_\Psi$ | the material energy–momentum four-vector |
| pure state $\tilde Q_{\mathrm{id}}(\vec u)$ | $-\tilde{\mathcal L}_\Phi(\vec u)$ | the future null four-vector of the pure state |
| state $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ | $-i\tilde{Ϛ}_\Psi=\tfrac12(-ie_t+\vec s_\Psi)$ | the material four-vector whose reading is the state |

**The Hamiltonian is the reading of the anti-Hermitian generator.** A norm-preserving flow has an anti-Hermitian generator, written $\tilde Q_\Phi$ in the material sector; its informational reading is $i\tilde Q_\Phi$. When the flow is generated by the named Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$, the material generator is $\tilde Q_\Phi=-i\tilde H_{\Psi,\mathrm{ham}}$, and the reading returns $\tilde H_{\Psi,\mathrm{ham}}=i\tilde Q_\Phi$. The central $i$ appears in the Schrödinger equation for this reason: the generator of the unitary flow is anti-Hermitian, the observable Hamiltonian is Hermitian, and the central $i$ converts between them.

**Spin is the reading of the rotation generator.** The Hermitian spin operator $\tilde S_{\Psi,k}=is\vec e_{\imath}$ has the material preimage $s\vec e_{\imath}$, the rotation generator. The boost generator $i\vec e_{\imath}$ is already Hermitian and has the same material preimage, so the algebra's one axis carries two readings: a rotation generator in the material half and a boost generator in the Hermitian half.

## Checks

The identities below were checked algebraically and on one thousand random material elements in double precision: the largest departures of the identities $(i\tilde Q_\Phi)^{*}=i\tilde Q_\Phi$, $\tilde Q_\Phi^{*}=-\tilde Q_\Phi$, the eigenvalue formula, the determinant formula and the Hermitian form were $0$, $0$, $1.4\times10^{-15}$, $3.6\times10^{-15}$ and $3.6\times10^{-15}$.

- **General element.** For $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$, $i\tilde Q_\Phi=-q'_t e_t+i\vec Q_\Phi$, spectrum $-q'_t\pm\lvert\vec Q_\Phi\rvert$, determinant $(q'_t)^2-\lvert\vec Q_\Phi\rvert^2$.
- **Four-velocity.** At rapidity $\theta_{\mathrm{rap}}$, $i\tilde V_\Phi$ has eigenvalues $-e^{-\theta_{\mathrm{rap}}}$ and $-e^{\theta_{\mathrm{rap}}}$, product $1$; $-i\tilde V_\Phi=\tilde U_{\Psi,\mathrm b}^{-2}$.
- **Four-momentum at rest.** At $\vec p=0$ and $E=m$, $i\tilde P_\Phi=-m e_t$ with the two eigenvalues equal to $-m$; the degeneracy is the rest-frame exceptional point.
- **Four-momentum on shell.** At rapidity $\theta_{\mathrm{rap}}$, the eigenvalues of $i\tilde P_\Phi$ are $-m e^{\mp\theta_{\mathrm{rap}}}$, product $m^2$.
- **Null vector of a pure state.** $i\tilde{\mathcal L}_\Phi(\vec u)=-\tilde Q_{\mathrm{id}}(\vec u)$, eigenvalues $0$ and $-1$, determinant $0$; $-i\tilde{\mathcal L}_\Phi=\tilde Q_{\mathrm{id}}$.
- **Retarded coefficient.** $i\tilde\Lambda_{\Phi,\mathrm{ret}}=\frac1\kappa(e_t+i\vec u_R)=\frac2\kappa\tilde Q_{\mathrm{id}}(\vec u_R)$, eigenvalues $0$ and $2/\kappa$ for $\kappa>0$, determinant $0$.
- **Gradient.** $(i\tilde\nabla_\Phi)(i\tilde\nabla_\Phi)^{\natural}=-\Box_\Phi$, and the spatial part is $-2\pi$ times the momentum operator.

## Scope

The informational reading is a dictionary between the two real forms of the algebra. It does not make every Hermitian element an observable and it does not reduce the whole physics to $\mathbb{B}_\Psi$: the field strength is half in each sector, the covariant gradient is in neither, the real quaternions have no fixed sector, and the generic elements range over the full algebra. What it does is name, for each material element, the Hermitian element that carries its real spectrum, its determinant and its quantum role. The catalogue closes at seventeen: the fifteen entries of the common-elements catalogue and the two generator rows.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_\Phi,\mathbb{B}_\Psi$ | material (anti-Hermitian) and informational (Hermitian) sectors |
| $J(\tilde Q)=i\tilde Q$ | complex structure of the carrier; $i\tilde Q_\Phi$ is the informational reading of $\tilde Q_\Phi$ |
| $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$ | general material element, $q'_t,q_{\imath}\in\mathbb{R}$ |
| $i\tilde Q_\Phi=-q'_t e_t+i\vec Q_\Phi=\tilde Q_\Psi$ | its informational reading |
| $\eta_\pm=-q'_t\pm\lvert\vec Q_\Phi\rvert$ | eigenvalues of the Hermitian representative |
| $\tilde\Pi_\pm=\tfrac12(e_t\pm i\vec u_q)$ | eigenprojectors, pure states |
| $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ | state, $\lvert\vec s_\Psi\rvert\le1$ |
| $N(i\tilde Q_\Phi)=-N(\tilde Q_\Phi)$ | norm reversal; determinant $=-N$ |
| $\tilde{\mathcal L}_\Phi(\vec u)=i\tilde Q_{\mathrm{id}}(\vec u)$ | future null four-vector of a pure state |
| $\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u)$ | pure-state idempotent |
| $\tilde\Lambda_{\Phi,\mathrm{ret}}=\frac1\kappa(-ie_t+\vec u_R)$ | retarded-time coefficient, null |
| $\tilde\nabla_\Phi=-ie_t\partial_{r'_t}+\sum_{\imath}\vec e_{\imath}\partial_{r_{\imath}}$ | biquaternionic gradient, anti-Hermitian |
| $\tilde E_{\Phi,\imath}$ | frame field, tetrad |
| $\tilde G_{\Phi,\tilde\nabla_\Phi}=(\tilde\nabla_\Phi)^{\natural}G_{\Box,\Phi}$ | first-order Green's function |
| $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ | anti-Hermitian generator; its reading is $\tilde H_{\Psi,\mathrm{ham}}$ |
| $s\vec e_{\imath}$; $is\vec e_{\imath}=\tilde S_{\Psi,k}$ | rotation generator and its reading, the spin operator |

## Further Reading

- [Common Elements Conventions](common-elements-conventions.html), for the catalogue entries and their sector labels.
- [Algebra and Element Conventions](algebra-and-element-conventions.html), for the two sectors, the complex structure and the sign rule.
- [The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html), for the material slice and its four conjugations.
- [The Two Sectors: the Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html), for the sector theorem and the role of the central $i$.
- [The Complex Structure $J$ of the Biquaternion Carrier](../articles_maths/the-complex-structure-j-of-the-biquaternion-carrier.html), for $J(\tilde Q)=i\tilde Q$.
- [The Sector Exchange by a Central Element](../articles_maths/the-sector-exchange-by-a-central-element.html), for the central exchange.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the Hermitian observable, the pure state and the Born weight.
- [Relativistic Mechanics in Biquaternionic Form](relativistic-mechanics-in-biquaternionic-form.html), for the four-position and its reading.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html), for the kinematic four-vectors and their eigenprojectors.
- [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), for the gradient as the Dirac operator.
- [The Lorentz Group on the Bloch Ball](the-lorentz-group-on-the-bloch-ball.html), for the rotation and boost actions on the informational sector.
- [Interpretation of the Wick Rotation in the Biquaternion Universe](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html), for the change of real slice $W$ and its distinction from $J$.
