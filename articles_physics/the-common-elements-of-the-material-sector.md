# __The Common Elements of the Material Sector__

## Introduction

**The sector.** The material sector is the anti-Hermitian half of the biquaternion algebra,

$$
\mathbb{B}_{\Phi}=\bigl\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\bigr\},
\qquad
\tilde Q_\Phi=i q'_t\,e_t+\vec Q_\Phi,
\qquad
\vec Q_\Phi=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,
$$

with $q'_t,q_x,q_y,q_z\in\mathbb{R}$, four real dimensions. It carries the four-vectors, the interval and the Lorentz action, and it is the domain of the biquaternionic gradient. An element with $q'_t=0$ is pure and is written with the arrow and without the tilde, $\vec Q_\Phi$.

**The list.** This article is the list of the common elements of that sector: the elements a reader meets in every article, each with its formula and with its **informational reading**, the Hermitian element $i\tilde Q_\Phi$. The reading is the switch, multiplication by the central $i$; the list is closed at seventeen entries. Fifteen are drawn from [Common Elements Conventions](common-elements-conventions.html): the two operator rows $\tilde\nabla_\Phi$ and $\tilde\Lambda_{\Phi,\mathrm{ret}}$ and the thirteen material-element rows. Two are the generators the corpus uses throughout: the anti-Hermitian generator $\tilde Q_{\Phi,\mathrm{gen}}$ of a norm-preserving flow, and the rotation generator $s\vec e_{\imath}$.

**The reading.** The map is $J(\tilde Q)=i\tilde Q$, with $J^{2}=-I$ and $J^{-1}=-J$; its restriction to $\mathbb{B}_{\Phi}$ is $\tilde Q_\Phi\mapsto i\tilde Q_\Phi\in\mathbb{B}_{\Psi}$, and it is not a transfer of the element but the construction of the second element from the same four real numbers. The map and its properties are [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html); the entry-by-entry spectra and quantum roles are [The Informational Reading of the Common Material Elements](the-informational-reading-of-the-common-material-elements.html).

**How to read a row.** The formula column gives the material element; the reading column gives $i\tilde Q_\Phi$; the note column says what the Hermitian element is in one line. For every row with a real four-vector $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$ the reading has the eigenvalues $\eta_{\pm}=-q'_t\pm\lvert\vec Q_\Phi\rvert$ and the determinant $(q'_t)^{2}-\lvert\vec Q_\Phi\rvert^{2}=-N(\tilde Q_\Phi)$. The reading is the $+i$ orientation; the positive representative of a future-timelike four-vector is $-i\tilde Q_\Phi$.

## The List

| Material element | Formula | Informational reading $i\tilde Q_\Phi$ | Note |
|---|---|---|---|
| $\tilde\nabla_\Phi$ | $-i e_t\,\partial/\partial r'_t+\sum_{\imath}\vec e_{\imath}\,\partial/\partial r_{\imath}$ | $e_t\,\partial/\partial r'_t+i\sum_{\imath}\vec e_{\imath}\,\partial/\partial r_{\imath}$ | Hermitian derivative; $(i\tilde\nabla_\Phi)(i\tilde\nabla_\Phi)^{\natural}=-\Box_\Phi$; the spatial part is $-2\pi$ times the momentum operator |
| $\tilde\Lambda_{\Phi,\mathrm{ret}}$ | $\frac1\kappa(-ie_t+\vec u_R)$, $\kappa=1-\vec u_R\cdot\vec v$ | $\frac1\kappa(e_t+i\vec u_R)=\frac2\kappa\tilde Q_{\mathrm{id}}(\vec u_R)$ | positive retarded pure-state projector; eigenvalues $0,\ 2/\kappa$ for $\kappa>0$; null |
| $\tilde R_\Phi$ | $ir'_t e_t+\vec r_\Phi$ | $-r'_t e_t+i\vec r_\Phi$ | Hermitian event representative; readings $-r'_t\pm\lvert\vec r_\Phi\rvert$; determinant $r_t'^2-\lvert\vec r_\Phi\rvert^2$ |
| $\tilde P_\Phi$ | $iEe_t+\vec p_\Phi$ | $-Ee_t+i\vec p_\Phi$ | four-momentum observable; readings $-E\pm\lvert\vec p_\Phi\rvert$; determinant $m^2$ |
| $\tilde\Upsilon_\Phi$ | $i\nu'_t e_t+\vec\nu_\Phi$ | $-\nu'_t e_t+i\vec\nu_\Phi$ | wave-number observable; readings $-\nu'_t\pm\lvert\vec\nu_\Phi\rvert$; determinant $\nu_m^2$ |
| $\tilde V_\Phi$ | $i\gamma e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | $-\gamma e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | readings $-e^{\mp\theta_{\mathrm{rap}}}$; determinant $1$; $-i\tilde V_\Phi=\tilde U_{\Psi,\mathrm b}^{-2}$ |
| $\tilde Q_\Phi$ | $iq'_t e_t+\vec Q_\Phi$ | $-q'_t e_t+i\vec Q_\Phi$ | general two-level observable; readings $-q'_t\pm\lvert\vec Q_\Phi\rvert$; determinant $(q'_t)^2-\lvert\vec Q_\Phi\rvert^2$; the mass shell is a determinant level |
| $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ | $if'_t e_t+\vec f_\Phi$ | $-f'_t e_t+i\vec f_\Phi$ | Hermitian four-force; readings $-f'_t\pm\lvert\vec f_\Phi\rvert$; determinant $f_t'^2-\lvert\vec f_\Phi\rvert^2$ |
| $\tilde{\mathcal L}_\Phi(\vec u)$ | $\tfrac12(ie_t-\vec u)=i\tilde Q_{\mathrm{id}}(\vec u)$ | $-\tfrac12(e_t+i\vec u)=-\tilde Q_{\mathrm{id}}(\vec u)$ | minus the pure-state projector; eigenvalues $0,\ -1$; null, so rank one |
| $\tilde J_\Phi$ | $ic\rho\,e_t+\vec J_\Phi$ | $-c\rho\,e_t+i\vec J_\Phi$ | Hermitian four-current; readings $-c\rho\pm\lvert\vec J_\Phi\rvert$; determinant $(c\rho)^2-\lvert\vec J_\Phi\rvert^2$ |
| $\tilde A_\Phi$ | $ia'_t e_t+\vec A_\Phi$ | $-a'_t e_t+i\vec A_\Phi$ | Hermitian connection; readings $-a'_t\pm\lvert\vec A_\Phi\rvert$; determinant $a_t'^2-\lvert\vec A_\Phi\rvert^2$; gauge-dependent |
| $\tilde Q_{\Phi,\mathrm d}$ | $iq'_t e_t+\vec q_\Phi$ | $-q'_t e_t+i\vec q_\Phi$ | Hermitian diffeomorphism parameter; readings $-q'_t\pm\lvert\vec q_\Phi\rvert$; a symmetry parameter |
| $\tilde\Xi_\Phi$ | $\tfrac12(\tilde\Xi-\tilde\Xi^{*})=iq'_t(x)e_t+\vec q_\Phi(x)$ | $-q'_t(x)e_t+i\vec q_\Phi(x)$ | informational reading of the material half of a field, pointwise |
| $\tilde E_{\Phi,\imath}$ | frame field, $\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}=g_{\imath\jmath}$; flat frame $ie_t,\vec e_x,\vec e_y,\vec e_z$ | flat frame: $-e_t,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z$ | Hermitian frame; in the $2\times2$ image $-I_2$ and the three Pauli matrices; not an effect |
| $\tilde G_{\Phi,\tilde\nabla_\Phi}$ | $(\tilde\nabla_\Phi)^{\natural}G_{\Box,\Phi}$, $\tilde G=ig_te_t+\vec g$ | $-g_t e_t+i\vec g$ | Hermitian kernel; readings $-g_t\pm\lvert\vec g\rvert$; determinant $g_t^2-\lvert\vec g\rvert^2$; transition amplitude |
| $\tilde Q_{\Phi,\mathrm{gen}}$ | $i\omega'_t e_t+\vec\omega_\Phi$, the anti-Hermitian generator of a norm-preserving flow | $-\omega'_t e_t+i\vec\omega_\Phi$ | Hermitian generator-role observable; readings $-\omega'_t\pm\lvert\vec\omega_\Phi\rvert$; equals $\tilde H_{\Psi,\mathrm{ham}}$ when $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ |
| $s\vec e_{\imath}$ | pure rotation generator about the axis $\vec e_{\imath}$, $s=\frac{m}{4\pi\nu_m}$; unit generator $\vec e_{\imath}$ | $is\vec e_{\imath}=\tilde S_{\Psi,k}$ | Hermitian spin operator about the axis; the unit-normalised reading $i\vec e_{\imath}$ is also the boost generator |

## Notes on the Generators

**The anti-Hermitian generator.** A one-parameter flow $\tilde U(\theta)=\exp(\theta\tilde Q_\Phi)$ is $*$-unitary when its generator is anti-Hermitian, so the generator of every norm-preserving flow is an element of $\mathbb{B}_\Phi$; it is the general material element read in the generator role, and no new letter is spent on it. Its informational reading is the Hermitian element in the same role:

$$
\tilde Q_{\Phi,\mathrm{gen}}=i\omega'_t e_t+\vec\omega_\Phi,
\qquad
i\tilde Q_{\Phi,\mathrm{gen}}=-\omega'_t e_t+i\vec\omega_\Phi,
\qquad
\exp(\theta\tilde Q_{\Phi,\mathrm{gen}})=\exp(-i\theta\,i\tilde Q_{\Phi,\mathrm{gen}}).
$$

When the flow is generated by the named Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=h_te_t+i\vec h_\Psi$, the material generator is $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}=-ih_te_t+\vec h_\Psi$ and the reading returns $\tilde H_{\Psi,\mathrm{ham}}=i\tilde Q_{\Phi,\mathrm{gen}}$. The central $i$ in the Schrödinger equation is this switch.

**The rotation generator.** The rotation about the axis $\vec e_{\imath}$ is generated by the pure real vector $s\vec e_{\imath}$ (the unit generator is $\vec e_{\imath}$), anti-Hermitian and in $\mathbb{B}_\Phi$; it is pure, so it carries the arrow and no tilde, and it is outside the tilde catalogue by the rule that a pure element takes no tilde. Its informational reading is the Hermitian spin operator $\tilde S_{\Psi,k}=is\vec e_{\imath}$. At unit normalisation the reading is $i\vec e_{\imath}$, the same Hermitian element as the boost generator $B_{\mathrm{boost},k}=i\vec e_{\imath}$ of the Lorentz group: the algebra's one axis carries a rotation generator in $\mathbb{B}_\Phi$ and a boost generator in $\mathbb{B}_\Psi$.

## What Is Not a Material Element

**Already Hermitian.** The elements of $\mathbb{B}_\Psi$ — $\tilde H_\Psi$, $\tilde H_{\Psi,\mathrm{ham}}$, $\tilde S_{\Psi,k}$, $\tilde{\mathcal E}_\Psi$, $\tilde{Ϛ}_\Psi$, $\tilde H_{\Psi,\mathrm{modular}}$, $\tilde\Sigma_\Psi$ and the Hermitian idempotent $\tilde Q_{\mathrm{id}}$ — are not material elements; their material preimages are $-i$ times them. The boost generator $i\vec e_{\imath}$ is Hermitian and is the reading of the rotation generator, not a second material row.

**Real quaternions.** The quaternion-layer rows $\tilde q$, $\tilde p$, $\tilde u$, $\tilde u_{\mathrm r}$, $\tilde u_H$ and $\tilde q_{\mathrm{id}}$ have no fixed sector; multiplying one by $i$ gives one part in each sector.

**No fixed sector.** The generic rows $\tilde Q$, $\tilde U$, $\tilde U_{\mathrm{lor}}$, $\tilde U_{\mathrm{int}}$, $\tilde\Xi$, $\tilde{\mathcal F}$, $\tilde G$, $\tilde Q_{\mathrm{amp}}$ and $\tilde M_{\mathrm{kraus}}$ range over the full algebra or both halves. A general element splits as $\tilde Q=\tilde Q_\Phi+\tilde Q_\Psi$, and the reading applies to the material part only.

**The field strength $\tilde F$.** It lies in $\mathbb{B}_V$ and splits across the two sectors, $\tilde F=i\vec E-c\vec B$ with $i\vec E\in\mathbb{B}_\Psi$ and $-c\vec B\in\mathbb{B}_\Phi$. Multiplying the whole field strength by $i$ gives $-\vec E-ic\vec B$, with an anti-Hermitian electric part and a Hermitian magnetic part; the reading of the material part is $-ic\vec B$, while $i\vec E$ is already Hermitian.

**The covariant gradient.** $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i q\tilde A_\Phi$ is the sum of the anti-Hermitian gradient and the Hermitian coupling, hence in neither sector; it has no single informational reading.

**The central rows.** The mass-shell operator $\mathcal M(\tilde Q_\Phi)$, the coupling $q$, the scalar kernels $G_{\Box,\Phi}$ and the other central rows are not material elements.

## Checks

- **General row.** For $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$, the reading $i\tilde Q_\Phi=-q'_t e_t+i\vec Q_\Phi$ is Hermitian with eigenvalues $-q'_t\pm\lvert\vec Q_\Phi\rvert$ and determinant $(q'_t)^2-\lvert\vec Q_\Phi\rvert^2=-N(\tilde Q_\Phi)$.
- **Four-momentum at rest.** At $\vec p_\Phi=0$ and $E=m$, $i\tilde P_\Phi=-me_t$ has the two eigenvalues equal to $-m$; on shell at rapidity $\theta_{\mathrm{rap}}$ the eigenvalues are $-me^{\mp\theta_{\mathrm{rap}}}$ and the determinant is $m^2$.
- **Four-velocity.** $i\tilde V_\Phi=-\gamma e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$ has eigenvalues $-e^{\mp\theta_{\mathrm{rap}}}$ and determinant $1$; $-i\tilde V_\Phi=\tilde U_{\Psi,\mathrm b}^{-2}$.
- **Null four-vector.** $i\tilde{\mathcal L}_\Phi(\vec u)=-\tilde Q_{\mathrm{id}}(\vec u)$ has eigenvalues $0$ and $-1$, determinant $0$.
- **Retarded coefficient.** $i\tilde\Lambda_{\Phi,\mathrm{ret}}=\frac1\kappa(e_t+i\vec u_R)=\frac2\kappa\tilde Q_{\mathrm{id}}(\vec u_R)$ has eigenvalues $0$ and $2/\kappa$ for $\kappa>0$.
- **Generators.** $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ is anti-Hermitian and $i\tilde Q_{\Phi,\mathrm{gen}}=\tilde H_{\Psi,\mathrm{ham}}$; $s\vec e_{\imath}$ is anti-Hermitian for real $s$ and $is\vec e_{\imath}=\tilde S_{\Psi,k}$ is Hermitian.
- **Gradient.** $(i\tilde\nabla_\Phi)(i\tilde\nabla_\Phi)^{\natural}=-\Box_\Phi$, and the spatial part is $-2\pi$ times the momentum operator.

## Scope

The list is the material half and nothing more: a dictionary of the common material elements and the Hermitian element each becomes under the switch. It does not make every Hermitian element an observable, it does not reduce physics to $\mathbb{B}_\Psi$, and it does not carry the quantum roles or the spectra of the entries beyond the one-line note; those are [The Informational Reading of the Common Material Elements](the-informational-reading-of-the-common-material-elements.html). The list closes at seventeen: the fifteen entries of the common-elements catalogue and the two generator rows.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$ | general material element, $q'_t,\vec Q_\Phi$ real |
| $i\tilde Q_\Phi$ | its informational reading, Hermitian |
| $i\tilde Q_\Phi=-q'_t e_t+i\vec Q_\Phi$ | the reading in coordinates |
| $\eta_\pm=-q'_t\pm\lvert\vec Q_\Phi\rvert$ | eigenvalues of the reading |
| $-i\tilde Q_\Phi$ | positive representative of a future-timelike four-vector |
| $\tilde Q_{\Phi,\mathrm{gen}}$ | anti-Hermitian generator of a norm-preserving flow |
| $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ | the generator when the flow is generated by the Hamiltonian |
| $s\vec e_{\imath}$ | rotation generator about the axis $\vec e_{\imath}$, pure and arrowed |
| $is\vec e_{\imath}=\tilde S_{\Psi,k}$ | its reading, the Hermitian spin operator |
| $i\vec e_{\imath}$ | the unit-normalised reading; the Hermitian boost generator |

## Further Reading

- [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html), for the map that produces the reading and its properties.
- [The Informational Reading of the Common Material Elements](the-informational-reading-of-the-common-material-elements.html), for the spectra, the invariants and the quantum roles of the entries.
- [Common Elements Conventions](common-elements-conventions.html), for the full convention entries, with their dimensions and their meanings.
- [Algebra and Element Conventions](algebra-and-element-conventions.html), for the sectors and the readings.
- [The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html), for the element and its conjugations.
- [The Forms, the Norms and the Mass Shell in the Material Sector](the-forms-the-norms-and-the-mass-shell-in-the-material-sector.html), for the forms and the mass shell.
- [The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html), for the operators and the cone.
- [The Analysis, the Transform and the Singular Sets in the Material Sector](the-analysis-the-transform-and-the-singular-sets-in-the-material-sector.html), for the derivative and the transform.
