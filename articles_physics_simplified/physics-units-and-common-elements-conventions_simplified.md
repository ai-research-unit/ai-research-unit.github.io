# __Physics Units and Common Elements Conventions (simplified)__

----> <a href="../articles_physics/physics-units-and-common-elements-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** No element of the algebra carries a metre, a second or a kilogram — a *unit element* is a basis element and a *physical unit* is a convention of measurement, and the two are never exchanged — so the corpus fixes the SI units it writes (five of the seven base dimensions), refuses every unit whose definition hides a constant, and then catalogues the tilde-marked glyphs a reader meets in every article with their formulas, dimensions, spaces and meanings.

The article states conventions only; the proofs and physical interpretations belong to the articles cited beside each object. The temporal slot is a length by default, $t'=r'_t/c$, so the corpus writes one coordinate and not two.

## The Load-Bearing Ideas

### 1. The units are not in the algebra

The base $e_t,\vec e_x,\vec e_y,\vec e_z$ is algebraic: its structure constants are $0$ or $\pm1$ and the biquaternion norm is a sum of four squares of coefficients. A physical unit enters only where an element is identified with a physical quantity, and that identification is a convention of the article that makes it. The word *base* carries both senses, and the context decides: the base of the algebra is the four elements, and a base unit is invertible in the SI.

### 2. Five dimensions, seven defining constants

Every expression of the physics corpus is written in the official SI base units, and every other quantity as a product of powers of those seven — with $\mathrm{kg\,m^2\,s^{-2}}$ for energy as a dimension, $\mathrm{kg\,m\,s^{-1}}$ for momentum, $\mathrm{m^{-1}}$ for a wave number and $\mathrm{s^{-1}}$ for a rate. No unit whose definition contains a constant is admitted, with one declared exception: a value of an energy is written in a multiple of the electronvolt — $\mathrm{eV}$ to $\mathrm{TeV}$ — because the scales the subject is measured at are those multiples, and the conversion $1\ \mathrm{eV}=1.602\,176\,634\times10^{-19}\ \mathrm{J}$ is exact and is stated once, here. The exception is energy alone; a mass stays in kilograms. The corpus uses five of the seven base dimensions; the mole and the candela do not appear.

| Quantity | Glyph in the corpus | Dimension | Unit | Realised from (exact) |
|---|---|---|---|---|
| Length | $r_x,r_y,r_z$; $ir'_t$ in the length coordinate | $\mathrm{L}$ | metre | $c=299\,792\,458\ \mathrm{m\,s^{-1}}$ |
| Time | $t'=r'_t/c$ | $\mathrm{T}$ | second | $\delta f_{\mathrm{Cs}}=9\,192\,631\,770\ \mathrm{Hz}$ |
| Mass | $m$ | $\mathrm{M}$ | kilogram | $h=6.626\,070\,15\times10^{-34}\ \mathrm{J\,s}$ |
| Temperature | $T$ | $\Theta$ | kelvin | $k_B=1.380\,649\times10^{-23}\ \mathrm{J\,K^{-1}}$ |
| Charge | $ϙ$ | $\mathrm{Q}$ | coulomb $=\mathrm{A\,s}$ | $e=1.602\,176\,634\times10^{-19}\ \mathrm{C}$ |

The word *fundamental* has four senses and the corpus uses the first: a quantity is fundamental when its dimension is one of the five; any other dimension is a product of powers of them. The four senses do not agree — the SI has seven base units (metre, second, kilogram, ampere, kelvin, mole, candela) and since 2019 fixes seven constants (the caesium hyperfine frequency $\delta f_{\mathrm{Cs}}$, $c$, $h$, $e$, $k_B$, the Avogadro constant $N_A$ and the luminous efficacy $\mathrm{Ki}_{\mathrm{cd}}$), from which every unit, base or not, is realised — so a base unit is a bookkeeping choice and no unit is fundamental in the sense that nature supplies it. Charge stays an independent dimension with a derived unit: the corpus writes charge and not current, so $\mathrm{Q}$ is a fifth dimension while its unit is built from the ampere.

The dimension letters stand only in these tables. $\mathrm{L}$, $\mathrm{T}$, $\mathrm{M}$, $\Theta$, $\mathrm{Q}$ are written upright and a derived dimension as a product of powers, $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}$; three of the five letters already carry another meaning ($\mathsf{M}_2$ the matrix map, $\mathsf{T}_{\imath\jmath}$ the energy–momentum tensor, $\Theta$ the complex angle), so a dimension letter never appears in an expression.

The second table of the article gives the rest with a status on each row — *derived*, *defining*, *measured*, *pure number* — including momentum $\vec p$ at $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$, force $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ at $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}$, energy $E$ at $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}$, action and spin at $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$, entropy at $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}\,\Theta^{-1}$, the four-potential at $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$, the field strength $\tilde F$ at $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}\,\mathrm{Q}^{-1}$ in $\mathrm{V\,m^{-1}}$, the energy–momentum biquaternion $\tilde\Sigma_\Psi$ at $\mathrm{M}\,\mathrm{L}^{-1}\,\mathrm{T}^{-2}$, the inverse temperature $\beta=\frac{h}{2\pi k_BT}$ in seconds, $G$ measured (not exact), and $\alpha$ a pure number with $\alpha^{-1}\approx137.036$.

### 3. Multiples are refused, masses are kilograms, roots need even exponents

A multiple is the same dimension, and every multiple is refused but one. An energy is written in an electronvolt multiple, the exception the opening rule declares; elsewhere the joule is the SI unit of the dimension, and it is where the defining constants are written, $h$ in $\mathrm{J\,s}$ and $k_B$ in $\mathrm{J\,K^{-1}}$. The electronvolt is a multiple of the joule and not a unit of another kind, $1\ \mathrm{eV}=1.602\,176\,634\times10^{-19}\ \mathrm{J}$ exact because $e$ is, and it is admitted because the constant it carries is the one every threshold of the subject is quoted against; the cost is that an energy in an electronvolt multiple and a mass in kilograms differ by $c^{2}$, and every conversion prints it. The femtometre is the multiple $10^{-15}$ of the metre and is refused, because a unit whose definition carries a constant hides it; a prefix or a division by $c$ changes the number and never the dimension, and where a small multiple is wanted the corpus writes the power of ten, $3.86\times10^{-13}\ \mathrm{m}$ and not a prefixed unit.

A mass is a mass, and its unit is the kilogram. A bare number of electronvolts, $m=0.511\ \mathrm{MeV}$, equates a mass with an energy and leaves the $c^{2}$ unwritten — it is the declaration $c=1$ where that declaration is least visible, because the number itself is correct. The writing that puts the division by $c^{2}$ into the unit is refused as well, although its dimension is right: it keeps a mass inside the electronvolt system and performs the conversion with the constant hidden in the unit. The corpus has one unit of mass and prints it; the conversion from a mass read in an electronvolt unit is one multiplication by $1.782\,661\,921\times10^{-27}$, written on the page, and a ratio of two masses stays legal because a ratio is dimensionless and hides nothing.

Nothing is hidden: a display carries its whole dimension or none. Both sides of a display carry the same dimension, every term of a sum carries it, and the argument of a logarithm, an exponential or a sine is a number; a conversion between quantities of different dimension goes through a constant on the page, and a display that drops one claims the constant is one.

A root is admitted only when its result is a whole number of base units — the test is on the radicand, whose every dimension exponent must be even. $\sqrt{s}$, $\sqrt{E^{2}}$ and $\sqrt{m^{2}c^{4}+p^{2}c^{2}}$ pass; $\sqrt{m_e}$ fails, because $\mathrm{kg}^{1/2}$ is a half power of a base unit and not a unit at all, and $\sqrt{m_e}=0.714\,842\ \mathrm{MeV}^{1/2}$ is refused twice over, once for the half power and once for the $c$ inside the radical.

### 4. Three wave numbers, three lengths

The one element is $\tilde\Upsilon_\Phi=\tilde P_\Phi/h=i\nu'_te_t+\vec\nu_\Phi$ with $\nu'_t=E/(hc)$ and $\vec\nu_\Phi=\vec p/h$, and $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_t^{\prime\,2}+\lvert\vec\nu_\Phi\rvert^{2}=-\nu_m^{2}$. Its scalar coefficient, the modulus of its vector part and its own norm give the three wave numbers:

| Wave number | Formula | Inverse length | What it belongs to |
|---|---|---|---|
| $\nu_m=\frac{mc}{h}$ | the norm, $-\langle\tilde\Upsilon_\Phi\rangle_{\natural}=\nu_m^{2}$ | $\lambda_m=h/(mc)$, the Compton wavelength: $2.426\,310\times10^{-12}\ \mathrm{m}$ for the electron | the particle alone; species enter on the mass, $\nu_{m_e}$, $\nu_{m_p}$ |
| $\nu_\Phi=\lvert\vec\nu_\Phi\rvert=\frac{p_\Phi}{h}$ | the vector part | $\lambda_\Phi=1/\nu_\Phi$, the de Broglie wavelength | the state, not the mass; infinite at rest |
| $\nu'_t=\frac{E}{hc}$ | the temporal coefficient | $\lambda_t=hc/E$ | the shortest of the three, equal to $\lambda_m$ at rest and to $\lambda_\Phi$ at $m=0$ |

They satisfy $\nu_t^{\prime\,2}=\nu_\Phi^{2}+\nu_m^{2}$, which is $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^{2}$. One radian of each is written as a quotient and never as a symbol of its own: $1/(2\pi\nu_m)=3.86159\times10^{-13}\ \mathrm{m}$ for the electron, the shortest distance at which the particle is still one particle and the range of the force it carries; $1/(2\pi\nu_\Phi)$, the unit of every fringe spacing and the Bohr radius in the hydrogen ground state; and $1/(2\pi\nu'_t)$, the distance light covers while that phase turns one radian, the length a duration becomes and the decay length of an unstable particle. The reciprocal of the wavelength is not the coefficient a mass term carries — that coefficient is $\nu_m$.

### 5. The glyph catalogue: only two families are generic

Only the Q family and the $\xi$ family are generic, and only an element carries the tilde. $\tilde Q$ is the biquaternion or split-biquaternion element, $\tilde q$ the quaternion or split-quaternion one; $\tilde{Ξ}$ is the biquaternion-valued field and $\tilde\xi$ the quaternion-valued one; a generic element of norm one is $\tilde U$. A letter outside those families names an object, or an element bound where it is introduced. Matrices, pure arrowed elements, marks that are not elements and the tilde-free reduced layers are outside the scope; a tensor is not an element, so $T_{\imath\jmath}$ and $T_{k,\imath}$ carry no tilde. A dimensionless entry is not an empty one: rotors, idempotents, states, effects and Kraus operators are dimensionless because their formulas fix no unit, and a rotor that carried a dimension would not rotate. A row's dimension is the dimension of the quantity, so all coefficients of an element share that one unit — which is what makes the biquaternion norm a sum of like terms.

A glyph whose element lies in a sector carries the sector as the first element of its subscript ($\tilde P_\Phi$, $\tilde\Upsilon_\Phi$, $\tilde J_\Phi$, $\tilde\Xi_\Phi$; $\tilde H_\Psi$, $\tilde{Ϛ}_\Psi$, $\tilde S_\Psi$, $\tilde\Sigma_\Psi$), the sector preceding the role and the index ($\tilde S_{\Psi,\mathrm{tot},k}$, $\tilde J_{\Phi,\jmath}$) and never passing into the coefficients. Three glyphs take no sector label because of the letter, not by omission: $\tilde Q$ and $\tilde U$ range over $\mathbb{B}$ and decompose, $\tilde Q=\tilde R_\Phi+\tilde H_\Psi$, and $\tilde F$ lives in $\mathbb{B}_V$ and splits across both sectors. There is one element and therefore one glyph: the same four real numbers are read once. A shared shape is not a shared element — $\tilde R_\Phi$ (material position) and $\tilde H_\Psi$ (informational observable) are two elements differing in their numbers, sector and letter, and no factor carries one into the other; likewise $\tilde E_\Phi$ (frame field) and $\tilde{\mathcal E}_\Psi$ (effect), since $i\tilde E_\Phi$ is Hermitian but is not the effect and is not a measurement.

| Glyph | Name | Dimension | Space and meaning |
|---|---|---|---|
| $\tilde Q$ | general element | none fixed | $\mathbb{B}$: $Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, $Q_{\imath}\in\mathbb{C}$ |
| $\tilde\Pi_{\mathrm{id}}$ | idempotent; Hermitian one is a pure state | $1$ | $\mathbb{B}$; $\mathbb{B}_\Psi$ when Hermitian; $\mathbb{B}\tilde\Pi_{\mathrm{id}}$ is the state module |
| $\tilde{Ζ}$ | root of a central value, $\tilde{Ζ}^{2}=Q_te_t$ | printed only when the unit is a square | $\mathbb{B}$; for a root of $1$ the idempotents are $\tfrac12(e_t\pm\tilde{Ζ})$ |
| $\tilde U$ | $N$-norm-one element, $\langle\tilde U\rangle_{\natural}=e_t$ | $1$ | $\mathbb{B}$: $\mathbb{B}^{\times}_1\cong\mathrm{SL}(2,\mathbb{C})$, not $*$-unitary |
| $\tilde U_{\Psi,\mathrm b}$ | Hermitian positive boost, frame rotor | $1$ | $\mathbb{B}_\Psi$: $\cosh\frac{\theta_{\mathrm{rpd}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b}$, $\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}\neq e_t$ |
| $\mathcal B_\Psi$ | four-vector boost factor | $1$ | $\mathbb{B}_\Psi$: $\tilde U_{\Psi,\mathrm b}^{-2}$, the factor a four-vector element carries |
| $\tilde R_\Phi$ | material four-position | $\mathrm{L}$ | $\mathbb{B}_\Phi$: $ir'_te_t+\vec r_\Phi=r'_t(ie_t+\vec\beta)$, $\vec\beta=\vec v/c$ |
| $\tilde H_\Psi$ | informational four-position | $\mathrm{L}$ | $\mathbb{B}_\Psi$: $h_te_t+i\vec h_\Psi$, $\langle\tilde H_\Psi\rangle_{\natural}=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}$ |
| $\tilde P_\Phi$ | four-momentum | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$ | $\mathbb{B}_\Phi$: $i(E/c)e_t+\gamma m\vec v$, $\langle\tilde P_\Phi\rangle_{\natural}=-m^{2}c^{2}$ |
| $\tilde\Upsilon_\Phi$ | wave-number biquaternion | $\mathrm{L}^{-1}$ | $\mathbb{B}_\Phi$: $\tilde P_\Phi/h$; the gradient multiplies by $2\pi i\tilde\Upsilon_\Phi$ |
| $\tilde V_\Phi$ | four-velocity | $\mathrm{L}\,\mathrm{T}^{-1}$ | $\mathbb{B}_\Phi$: $v'_t(e_t+\vec\beta)$, $v'_t=\gamma c$, $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$ |
| $\tilde J_\Phi$ | four-current | $\mathrm{Q}\,\mathrm{L}^{-2}\,\mathrm{T}^{-1}$ | $\mathbb{B}_\Phi$: $ic\rho e_t+\vec J=\rho_0\tilde V_\Phi$; Maxwell as $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, $Z=\sqrt{\mu/\epsilon}$ |
| $\tilde A_\Phi$ | four-potential | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ | $\mathbb{B}_\Phi$: $ia'_te_t+\vec A$, modulo $\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\chi$ |
| $\tilde\Sigma_\Psi$ | energy–momentum biquaternion | $\mathrm{M}\,\mathrm{L}^{-1}\,\mathrm{T}^{-2}$ | $\mathbb{B}_\Psi$: $we_t+\frac{i}{c}\vec S_{\mathrm P}$, $w=\tfrac12(\epsilon\vec E^{2}+\mu\vec H^{2})$, $\vec S_{\mathrm P}=\vec E\times\vec H$ |
| $\tilde F$ | field strength | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}\,\mathrm{Q}^{-1}$ | $\mathbb{B}_V$: $i\vec E-c\vec B$, scalar part zero |
| $\tilde{Ξ}$ | generic field, Dirac field | none fixed | $\mathbb{B}$: $\tilde{Ξ}_L+\tilde{Ξ}_R$ |
| $\tilde E_{\Phi,\imath}$ | frame field, tetrad | that of $g_{\imath\jmath}$ | $\mathbb{B}_\Phi$: $\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}=g_{\imath\jmath}$ |
| $\tilde{Ϛ}_\Psi$ | state element | $1$ | $\mathbb{B}_\Psi$: $\tfrac12(e_t+i\vec s_\Psi)$, $\lvert\vec s_\Psi\rvert\le1$, pure at $=1$, $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$ |
| $\tilde H_\Psi$ | general Hermitian observable | none fixed | $\mathbb{B}_\Psi$: $h_te_t+i\vec h_\Psi=\tfrac12(\tilde Q+\tilde Q^{*})$ |
| $\tilde S_{\Psi,k}$ | spin operators | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $\mathbb{B}_\Psi$: $is\vec e_{\imath}$; total is $\tilde S_{\Psi,\mathrm{tot},k}=\tilde L_{\imath}+\tilde S_{\Psi,k}$ |
| $\tilde{\mathcal E}_\Psi$ | effect of a measurement | $1$ | $\mathbb{B}_\Psi$: $\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}$, $0\le\tilde{\mathcal E}_\Psi\le e_t$ |
| $\tilde M_{\mathrm{kraus}}$ | Kraus operator | $1$ | $\mathbb{B}$: an element multiplying the state on both sides, resolution $\sum_y\tilde M_{\mathrm{kraus},y}^{*}\tilde M_{\mathrm{kraus},y}=e_t$ |

Two further objects of the same catalogue: $\tilde\nabla_\Phi$ at $\mathrm{L}^{-1}$, anti-Hermitian with tuple $(-i,1,1,1)$ on $r'_t,r_x,r_y,r_z$ and conjugate tuple $(-i,-1,-1,-1)$, the second factor of $\Box_\Phi$; and the covariant gradient $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iϙ}{h}\tilde A_\Phi$, "the gradient with the coefficient replaced, not a derivative of its own".

### 6. One letter, one object; and the state takes the stigma

When two objects would share a letter inside one article, one takes a new letter and a role label naming the object: the scattering element is $\tilde{\mathcal S}_\Psi$ while the spin generators keep $\tilde S_\Psi$; the optical element is $\tilde J_{\mathrm{opt}}$ (ranging over $\mathbb{B}$, so no sector label) while the four-current keeps $\tilde J_\Phi$; the Wigner rotation is $\tilde U_{\mathrm{Wig}}$, a gate $\tilde Q_{\mathrm{gate},i}$, a circuit element $\tilde Q_{\mathrm{cir}}$, an amplitude operator $\tilde Q_{\mathrm{amp}}$. The generic element is never $\tilde A$, $\tilde B$ or $\tilde C$: a family of generic elements is $\tilde Q_1,\tilde Q_2,\tilde Q_3$, because $\tilde A$ is the four-potential, $\tilde B$ the magnetic biquaternion, $\tilde C$ the Majorana mode and the curvature. The frame field keeps the roman $\tilde E$, the effect takes the calligraphic $\tilde{\mathcal E}$: $i\tilde E_\Phi$ is itself Hermitian, so the sector label alone does not separate them, and $E$ names three other objects (the electric field, the mass biquaternion of the Petiau system, a stabilizer Pauli error).

The state takes the stigma $Ϛ$ (U+03DA), because the majuscule of rho is drawn as $P$ and names the four-momentum $\tilde P_\Phi$, which the series never writes otherwise; bare $\rho$ keeps its other roles and the rho and varrho spellings of the state are not used, and the matrix image $\mathsf{M}_2(\tilde{Ϛ}_\Psi)$ carries no tilde. No hat accents: the series writes no hatted glyph, so the positive polar factor is $\tilde Q_H$, the $*$-unitary polar factor $\tilde Q_0=\tilde Q_H^{-1}\tilde Q$, and the normalised amplitude $\tilde Q_{\mathrm n}=\tilde Q_H/\sqrt{2\langle\tilde Q_H,\tilde Q_H\rangle_*}$.

The angular-momentum labels are lower-case Latin: a spin label $s$ with weight $s_z$ and operator $\tilde S_{\Psi,k}$; an orbital label $l$ with $l_z$ and $\tilde L_{\imath}$; a total $s_{\mathrm{tot}}$, weight $s_{\mathrm{tot},z}$, operator $\tilde S_{\Psi,\mathrm{tot},k}$, a representation $V_s$ of dimension $2s+1$. The letter $j$ is the hyperbolic unit of the reduced layer and never an angular momentum; $m$ is the mass and never a weight; a magnetic weight is $s_z$, $l_z$ or $s_{\mathrm{tot},z}$. The word is written in full where a one-letter label would be a number in disguise: $G_{\mathrm{prop}}$, $G_{\mathrm{osc},\omega}$, $G_{\mathrm{ctp},\pm\pm}$, $B_{\mathrm{boost},k}$, $V_{\mathrm{vek},\alpha}$, $\mathcal M_{\mathrm{maxw}}$, $T_{\mathrm{kin},a}$, $G_{\mathrm{Kel}}$, $H_{\mathrm{modular}}$, $W_{\mathrm{kinetic}}=\Box_\Phi-4\pi^{2}\nu_m^{2}$, $F_{\mathrm{lor},\imath}=ϙ\sum_{\jmath}F_{\imath\jmath}v_{\jmath}$, $N_{\mathrm{cont},k\imath\jmath}$ — and no bare letter $K$ names any of them. The letter $\mathrm{Kr}$ is the Krein form and norm, read apart from the wave number by the tilde.

## Five-Sentence Summary

1. Units live in the identification of an element with a quantity, never in the algebra, and the corpus writes the SI in five dimensions $\mathrm{L}$, $\mathrm{T}$, $\mathrm{M}$, $\Theta$, $\mathrm{Q}$ realised from seven exact constants.
2. Every unit whose definition hides a constant is refused — the femtometre, the prefixed unit, the $c^{-2}$ mass unit — with one declared exception, the electronvolt on an energy, and its factor $1\ \mathrm{eV}=1.602\,176\,634\times10^{-19}\ \mathrm{J}$ on the page; a mass is written in kilograms, with the conversion factor $1.782\,661\,921\times10^{-27}$ beside it.
3. Roots are admitted only where every exponent of the radicand is even, which passes $\sqrt{s}$ and $\sqrt{E^{2}}$ and refuses $\sqrt{m_e}=0.714\,842\ \mathrm{MeV}^{1/2}$.
4. The three wave numbers $\nu_m=mc/h$, $\nu_\Phi=p/h$ and $\nu'_t=E/(hc)$ obey $\nu_t^{\prime\,2}=\nu_\Phi^{2}+\nu_m^{2}$, with the Compton wavelength $2.426\,310\times10^{-12}\ \mathrm{m}$ and its radian $3.86159\times10^{-13}\ \mathrm{m}$ for the electron.
5. Only the $Q$ and $\xi$ families are generic, only elements carry the tilde, every catalogued glyph carries its quantity's dimension, and one letter keeps one object, with $\tilde E$ the frame field against $\tilde{\mathcal E}$ the effect and $Ϛ$ the state.

## One-Sentence Version

The units are conventions of identification written in five SI dimensions and refusing every constant-carrying unit, and the glyph catalogue fixes one tilde-marked element per object, one letter per object, and one dimension per quantity.

## What This Simplification Omits

- The full second quantity table with all statuses, the remaining glyph rows (four-force, mass-shell operator, retarded gradient coefficient, power–force biquaternion, Green's functions, modular Hamiltonian and the rest), and the two component-wise readings of $\tilde\Upsilon_\Phi$.
- The Summary of Notation, the Further Reading, and the polar-order note.

Kept: the unit-element-versus-physical-unit distinction; the five dimensions with their exact realising constants; the four senses of *fundamental* and the seven base units; the dimension-letters-only-in-tables rule; the refusal of multiples, the kilogram rule with $1.782\,661\,921\times10^{-27}$ and the $0.511\ \mathrm{MeV}$ example; the whole-dimension display rule; the even-exponent root test with $\sqrt{m_e}=0.714\,842\ \mathrm{MeV}^{1/2}$; the three wave numbers and lengths with $\nu_t^{\prime\,2}=\nu_\Phi^{2}+\nu_m^{2}$ and the electron values; the generic-family and tilde-scope rules; the sector-label rule and the shared-shape warnings; and the one-letter-one-object rules with $Ϛ$, no hats, angular-momentum labels and full-word labels.
