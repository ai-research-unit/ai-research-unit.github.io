# __Common Elements Conventions (simplified)__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics/common-elements-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** No element of the algebra carries a dimensionful scale: a *unit element* is a basis element and a *physical unit* is a convention of measurement, and the two are never exchanged. The units themselves are in the companion article; this one fixes the objects - the wave numbers and the three lengths they invert to, the glyph catalogue a reader meets in every article, and the rule that one letter keeps one object.

The article states conventions only; the proofs and physical interpretations belong to the articles cited beside each object.

## The Load-Bearing Ideas

### 1. Three wave numbers, three lengths

The one element is $\tilde\Upsilon_\Phi=\tilde P_\Phi=i\nu'_te_t+\vec\nu_\Phi$ with $\nu'_t=E$ and $\vec\nu_\Phi=\vec p$, and $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_t^{\prime\,2}+\lvert\vec\nu_\Phi\rvert^{2}=-\nu_m^{2}$. Its scalar coefficient, the modulus of its vector part and its own norm give the three wave numbers:

| Wave number | Formula | Inverse length | What it belongs to |
|---|---|---|---|
| $\nu_m=m$ | the norm, $-\langle\tilde\Upsilon_\Phi\rangle_{\natural}=\nu_m^{2}$ | $\lambda_m=1/m$, the Compton wavelength: $5.989\times10^{22}$ for the electron | the particle alone; species enter on the mass, $\nu_{m_e}$, $\nu_{m_p}$ |
| $\nu_\Phi=\lvert\vec\nu_\Phi\rvert=p_\Phi$ | the vector part | $\lambda_\Phi=1/\nu_\Phi$, the de Broglie wavelength | the state, not the mass; infinite at rest |
| $\nu'_t=E$ | the temporal coefficient | $\lambda_t=1/E$ | the shortest of the three, equal to $\lambda_m$ at rest and to $\lambda_\Phi$ at $m=0$ |

They satisfy $\nu_t^{\prime\,2}=\nu_\Phi^{2}+\nu_m^{2}$, which is $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^{2}$. One radian of each is written as a quotient and never as a symbol of its own: $1/(2\pi\nu_m)=9.532\times10^{21}$ for the electron, the shortest distance at which the particle is still one particle and the range of the force it carries; $1/(2\pi\nu_\Phi)$, the unit of every fringe spacing and the Bohr radius in the hydrogen ground state; and $1/(2\pi\nu'_t)$, the distance light covers while that phase turns one radian, the length a duration becomes and the decay length of an unstable particle. The reciprocal of the wavelength is not the coefficient a mass term carries — that coefficient is $\nu_m$.

### 2. The glyph catalogue: only two families are generic

Only the Q family and the $\xi$ family are generic, and only an element carries the tilde. $\tilde Q$ is the biquaternion or split-biquaternion element, $\tilde q$ the quaternion or split-quaternion one; $\tilde{Ξ}$ is the biquaternion-valued field and $\tilde\xi$ the quaternion-valued one; a generic element of norm one is $\tilde U$. A letter outside those families names an object, or an element bound where it is introduced. Matrices, pure arrowed elements, marks that are not elements and the tilde-free reduced layers are outside the scope; a tensor is not an element, so $T_{\imath\jmath}$ and $T_{k,\imath}$ carry no tilde. A dimensionless entry is not an empty one: rotors, idempotents, states, effects and Kraus operators are dimensionless because their formulas fix no unit, and a rotor that carried a dimension would not rotate. A row's dimension is the dimension of the quantity, so all coefficients of an element share that one unit — which is what makes the biquaternion norm a sum of like terms.

A glyph whose element lies in a sector carries the sector as the first element of its subscript ($\tilde P_\Phi$, $\tilde\Upsilon_\Phi$, $\tilde J_\Phi$, $\tilde\Xi_\Phi$; $\tilde H_\Psi$, $\tilde{Ϛ}_\Psi$, $\tilde S_\Psi$, $\tilde\Sigma_\Psi$), the sector preceding the role and the index ($\tilde S_{\Psi,\mathrm{tot},k}$, $\tilde J_{\Phi,\jmath}$) and never passing into the coefficients. Three glyphs take no sector label because of the letter, not by omission: $\tilde Q$ and $\tilde U$ range over $\mathbb{B}$ and decompose, $\tilde Q=\tilde R_\Phi+\tilde H_\Psi$, and $\tilde F$ lives in $\mathbb{B}_V$ and splits across both sectors. There is one element and therefore one glyph: the same four real numbers are read once. A shared shape is not a shared element — $\tilde R_\Phi$ (material position) and $\tilde H_\Psi$ (informational observable) are two elements differing in their numbers, sector and letter, and no factor carries one into the other; likewise $\tilde E_\Phi$ (frame field) and $\tilde{\mathcal E}_\Psi$ (effect), since $i\tilde E_\Phi$ is Hermitian but is not the effect and is not a measurement.

| Glyph | Name | Dimension | Space and meaning |
|---|---|---|---|
| $\tilde Q$ | general element | none fixed | $\mathbb{B}$: $Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, $Q_{\imath}\in\mathbb{C}$ |
| $\tilde\Pi_{\mathrm{id}}$ | idempotent; Hermitian one is a pure state | $1$ | $\mathbb{B}$; $\mathbb{B}_\Psi$ when Hermitian; $\mathbb{B}\tilde\Pi_{\mathrm{id}}$ is the state module |
| $\tilde{Ζ}$ | root of a central value, $\tilde{Ζ}^{2}=Q_te_t$ | printed only when the unit is a square | $\mathbb{B}$; for a root of $1$ the idempotents are $\tfrac12(e_t\pm\tilde{Ζ})$ |
| $\tilde U$ | $N$-norm-one element, $\langle\tilde U\rangle_{\natural}=e_t$ | $1$ | $\mathbb{B}$: $\mathbb{B}^{\times}_1\cong\mathrm{SL}(2,\mathbb{C})$, not $*$-unitary |
| $\tilde U_{\Psi,\mathrm b}$ | Hermitian positive boost, frame rotor | $1$ | $\mathbb{B}_\Psi$: $\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$, $\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}\neq e_t$ |
| $\mathcal B_\Psi$ | four-vector boost factor | $1$ | $\mathbb{B}_\Psi$: $\tilde U_{\Psi,\mathrm b}^{-2}$, the factor a four-vector element carries |
| $\tilde R_\Phi$ | material four-position | $\mathrm{L}$ | $\mathbb{B}_\Phi$: $ir'_te_t+\vec r_\Phi=r'_t(ie_t+\vec v)$, with $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ |
| $\tilde H_\Psi$ | informational four-position | $\mathrm{L}$ | $\mathbb{B}_\Psi$: $h_te_t+i\vec h_\Psi$, $\langle\tilde H_\Psi\rangle_{\natural}=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}$ |
| $\tilde P_\Phi$ | four-momentum | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$ | $\mathbb{B}_\Phi$: $iEe_t+m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $\langle\tilde P_\Phi\rangle_{\natural}=-m^{2}$ |
| $\tilde\Upsilon_\Phi$ | wave-number biquaternion | a ratio | $\mathbb{B}_\Phi$: $\tilde P_\Phi$; the gradient multiplies by $2\pi i\tilde\Upsilon_\Phi$ |
| $\tilde V_\Phi$ | four-velocity | $\mathrm{L}\,\mathrm{T}^{-1}$ | $\mathbb{B}_\Phi$: $v'_t(e_t+\vec v)=i\cosh\theta_{\mathrm{rap}}\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $v'_t=\gamma=\cosh\theta_{\mathrm{rap}}$, $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $\vec u_{\mathrm{rap}}=\vec v/\lvert\vec v\rvert$ (the arrow marks a pure element; the subscript is the angle's own letter; $\vec u_{\mathrm b}$ is the boost rotor's axis, not a velocity), $\langle\tilde V_\Phi\rangle_{\natural}=-1$ |
| $\tilde J_\Phi$ | four-current | $\mathrm{Q}\,\mathrm{L}^{-2}\,\mathrm{T}^{-1}$ | $\mathbb{B}_\Phi$: $ic\rho e_t+\vec J=\rho_0\tilde V_\Phi$; Maxwell as $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, $Z=\sqrt{\mu/\epsilon}$ |
| $\tilde A_\Phi$ | four-potential | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ | $\mathbb{B}_\Phi$: $ia'_te_t+\vec A$, modulo $\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\chi$ |
| $\tilde\Sigma_\Psi$ | energy–momentum biquaternion | $\mathrm{M}\,\mathrm{L}^{-1}\,\mathrm{T}^{-2}$ | $\mathbb{B}_\Psi$: $we_t+\frac{i}{c}\vec S_{\mathrm P}$, $w=\tfrac12(\epsilon\vec E^{2}+\mu\vec H^{2})$, $\vec S_{\mathrm P}=\vec E\times\vec H$ |
| $\tilde F$ | field strength | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}\,\mathrm{Q}^{-1}$ | $\mathbb{B}_V$: $i\vec E-c\vec B$ with $c=1/n$ the medium ratio, one in vacuum; scalar part zero |
| $\tilde{Ξ}$ | generic field, Dirac field | none fixed | $\mathbb{B}$: $\tilde{Ξ}_L+\tilde{Ξ}_R$ |
| $\tilde E_{\Phi,\imath}$ | frame field, tetrad | that of $g_{\imath\jmath}$ | $\mathbb{B}_\Phi$: $\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}=g_{\imath\jmath}$ |
| $\tilde{Ϛ}_\Psi$ | state element | $1$ | $\mathbb{B}_\Psi$: $\tfrac12(e_t+i\vec s_\Psi)$, $\lvert\vec s_\Psi\rvert\le1$, pure at $=1$, $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$ |
| $\tilde H_\Psi$ | general Hermitian observable | none fixed | $\mathbb{B}_\Psi$: $h_te_t+i\vec h_\Psi=\tfrac12(\tilde Q+\tilde Q^{*})$ |
| $\tilde S_{\Psi,k}$ | spin operators | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $\mathbb{B}_\Psi$: $is\vec e_{\imath}$; total is $\tilde S_{\Psi,\mathrm{tot},k}=\tilde L_{\imath}+\tilde S_{\Psi,k}$ |
| $\tilde{\mathcal E}_\Psi$ | effect of a measurement | $1$ | $\mathbb{B}_\Psi$: $\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}$, $0\le\tilde{\mathcal E}_\Psi\le e_t$ |
| $\tilde M_{\mathrm{kraus}}$ | Kraus operator | $1$ | $\mathbb{B}$: an element multiplying the state on both sides, resolution $\sum_y\tilde M_{\mathrm{kraus},y}^{*}\tilde M_{\mathrm{kraus},y}=e_t$ |

Two further objects of the same catalogue: $\tilde\nabla_\Phi$ at a ratio, anti-Hermitian with tuple $(-i,1,1,1)$ on $r'_t,r_x,r_y,r_z$ and conjugate tuple $(-i,-1,-1,-1)$, the second factor of $\Box_\Phi$; and the covariant gradient $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$, "the gradient with the coefficient replaced, not a derivative of its own".

### 3. One letter, one object; and the state takes the stigma

When two objects would share a letter inside one article, one takes a new letter and a role label naming the object: the scattering element is $\tilde{\mathcal S}_\Psi$ while the spin generators keep $\tilde S_\Psi$; the optical element is $\tilde J_{\mathrm{opt}}$ (ranging over $\mathbb{B}$, so no sector label) while the four-current keeps $\tilde J_\Phi$; the Wigner rotation is $\tilde U_{\mathrm{Wig}}$, a gate $\tilde Q_{\mathrm{gate},i}$, a circuit element $\tilde Q_{\mathrm{cir}}$, an amplitude operator $\tilde Q_{\mathrm{amp}}$. The generic element is never $\tilde A$, $\tilde B$ or $\tilde C$: a family of generic elements is $\tilde Q_1,\tilde Q_2,\tilde Q_3$, because $\tilde A$ is the four-potential, $\tilde B$ the magnetic biquaternion, $\tilde C$ the Majorana mode and the curvature. The frame field keeps the roman $\tilde E$, the effect takes the calligraphic $\tilde{\mathcal E}$: $i\tilde E_\Phi$ is itself Hermitian, so the sector label alone does not separate them, and $E$ names three other objects (the electric field, the mass biquaternion of the Petiau system, a stabilizer Pauli error).

The state takes the stigma $Ϛ$ (U+03DA), because the majuscule of rho is drawn as $P$ and names the four-momentum $\tilde P_\Phi$, which the series never writes otherwise; bare $\rho$ keeps its other roles and the rho and varrho spellings of the state are not used, and the matrix image $\mathsf{M}_2(\tilde{Ϛ}_\Psi)$ carries no tilde. No hat accents: the series writes no hatted glyph, so the positive polar factor is $\tilde Q_H$, the $*$-unitary polar factor $\tilde Q_0=\tilde Q_H^{-1}\tilde Q$, and the normalised amplitude $\tilde Q_{\mathrm n}=\tilde Q_H/\sqrt{2\langle\tilde Q_H,\tilde Q_H\rangle_*}$.

The angular-momentum labels are lower-case Latin: a spin label $s$ with weight $s_z$ and operator $\tilde S_{\Psi,k}$; an orbital label $l$ with $l_z$ and $\tilde L_{\imath}$; a total $s_{\mathrm{tot}}$, weight $s_{\mathrm{tot},z}$, operator $\tilde S_{\Psi,\mathrm{tot},k}$, a representation $V_s$ of dimension $2s+1$. The letter $j$ is the hyperbolic unit of the reduced layer and never an angular momentum; $m$ is the mass and never a weight; a magnetic weight is $s_z$, $l_z$ or $s_{\mathrm{tot},z}$. The word is written in full where a one-letter label would be a number in disguise: $G_{\mathrm{prop}}$, $G_{\mathrm{osc},\omega}$, $G_{\mathrm{ctp},\pm\pm}$, $B_{\mathrm{boost},k}$, $V_{\mathrm{vek},\alpha}$, $\mathcal M_{\mathrm{maxw}}$, $T_{\mathrm{kin},a}$, $G_{\mathrm{Kel}}$, $H_{\mathrm{modular}}$, $W_{\mathrm{kinetic}}=\Box_\Phi-4\pi^{2}\nu_m^{2}$, $F_{\mathrm{lor},\imath}=q\sum_{\jmath}F_{\imath\jmath}v_{\jmath}$, $N_{\mathrm{cont},k\imath\jmath}$ — and no bare letter $K$ names any of them. The letter $\mathrm{Kr}$ is the Krein form and norm, read apart from the wave number by the tilde.

## Five-Sentence Summary

1. The three wave numbers $\nu_m=m$, $\nu_\Phi=p$ and $\nu'_t=E$ obey $\nu_t^{\prime\,2}=\nu_\Phi^{2}+\nu_m^{2}$, with the Compton wavelength $5.989\times10^{22}$ and its radian $9.532\times10^{21}$ for the electron.
2. Only the $Q$ and $\xi$ families are generic, and only an element carries the tilde; every catalogued glyph carries its quantity's dimension, and a glyph with no fixed dimension is one whose dimension the identification supplies.
3. One letter keeps one object: the scattering element is $\tilde{\mathcal S}_\Psi$ against the spin generators $\tilde S_\Psi$, the frame field $\tilde E$ against the effect $\tilde{\mathcal E}$, and the state takes the stigma $Ϛ$ because the majuscule of rho names the four-momentum.
4. The angular-momentum labels are lower-case Latin - $s$, $s_z$, $l$, $l_z$, $s_{\mathrm{tot}}$ - with the operators $\tilde S_{\Psi,k}$, $\tilde L_{\imath}$ and $\tilde S_{\Psi,\mathrm{tot},k}$.
5. Every object of the catalogue is one element of $\mathbb{B}_\Phi$ or $\mathbb{B}_\Psi$ with a sector label, a role label and an index, and none is invented for an operator.

## One-Sentence Version

The glyph catalogue fixes one tilde-marked element per object, one letter per object and one dimension per quantity, with the three wave numbers of a particle as its worked case.

## What This Simplification Omits

- The full glyph table with all rows (four-force, mass-shell operator, retarded gradient coefficient, power-force biquaternion, Green's functions, modular Hamiltonian and the rest), the Summary of Notation, the Further Reading, and the polar-order note.

Kept: the three wave numbers and their three wavelengths; the two generic families; the tilde rule; the sector-then-role subscript order; the one-letter-one-object rule with its collision cases; the stigma.
