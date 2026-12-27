# __The Switch Between the Material Elements and Their Informational Reading__

## Introduction

**The algebra is cut in two.** The biquaternion algebra $\mathbb{B}$ splits as the direct sum of its Hermitian and its anti-Hermitian subspaces,

$$
\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi},\qquad
\mathbb{B}_{\Psi}=\bigl\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=\tilde Q\bigr\},\qquad
\mathbb{B}_{\Phi}=\bigl\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\bigr\},
$$

four real dimensions each. The material sector $\mathbb{B}_{\Phi}$ carries the four-vectors, the interval and the Lorentz action; the informational sector $\mathbb{B}_{\Psi}$ carries the states, the observables and the Born weight.

**The switch.** The two halves are joined by one map, multiplication by the central scalar $i$:

$$
J(\tilde Q)=i\tilde Q,\qquad J^{2}=-I .
$$

The map is the complex structure of the carrier, and it exchanges the two sectors. Its restriction to $\mathbb{B}_{\Phi}$, $\tilde Q_\Phi\mapsto i\tilde Q_\Phi$, is the **informational reading** of a material element; its inverse, $\tilde Q_\Psi\mapsto-i\tilde Q_\Psi$, is the **material reading** of an informational element. The inverse switch is the negative of the switch, $J^{-1}=-J$, so the two readings are one map read in its two directions and with its two orientations.

**A reading belongs to the element read.** The switch does not move the material element out of its sector. The element $\tilde Q_\Phi$ stays anti-Hermitian with its four real numbers; $i\tilde Q_\Phi$ is a second element, Hermitian, constructed from the same four numbers by the multiplication. The writer forms the second element, and the multiplication by the central $i$ constructs it. The word *transfer* is not used for this map, and §*What the Switch Is Not* says why: there is no destination and no carrier.

**What this article owns.** The switch as a map of the algebra, at the level of the element: its definition, the two readings, what it preserves and what it reverses, the sign and the two orientations, the generator role that carries the Hamiltonian and the spin observable, and what the map is not. The catalogue of the material elements with their readings is [The Common Elements of the Material Sector](the-common-elements-of-the-material-sector.html), and the entry-by-entry quantum roles are [The Informational Reading of the Common Material Elements](the-informational-reading-of-the-common-material-elements.html). The switch at the corner level, with a Peirce basis, is [The Switch and the Corners: How Multiplication by $i$ Meets a Peirce Basis](the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis.html), and the conventions-level statement is [Algebra and Element Conventions](algebra-and-element-conventions.html), §*The Hermitian and Anti-Hermitian Subspaces*.

## The Map

**Definition.** For every element of $\mathbb{B}$,

$$
J(\tilde Q)=i\tilde Q .
$$

In the basis $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ the map multiplies each complex coefficient by $i$:

$$
J(Q_t,Q_x,Q_y,Q_z)=(iQ_t,iQ_x,iQ_y,iQ_z).
$$

**On the real parameters.** Writing $Q_{\imath}=q_{\imath}+iq'_{\imath}$ with $q_{\imath},q'_{\imath}\in\mathbb{R}$, the map rotates each of the four pairs by a quarter turn:

$$
J:(q_{\imath},q'_{\imath})\longmapsto(-q'_{\imath},q_{\imath}),\qquad \imath\in\{t,x,y,z\}.
$$

**The complex structure.** The map is $\mathbb{C}$-linear and $\mathbb{R}$-linear, it is invertible, and $J^{2}=-I$; its inverse is its negative, $J^{-1}=-J$. A real-linear operator of square $-I$ is a complex structure, and $J$ is the one the carrier carries: the complex scalars are recovered from it as $a+ib\mapsto aI+bJ$. The switch is also the quarter turn of the central phase, $\exp(i\theta_{\mathrm{cen}})=\cos\theta_{\mathrm{cen}}\,I+\sin\theta_{\mathrm{cen}}\,J$, reached at $\theta_{\mathrm{cen}}=\pi/2$.

**The sector exchange.** The star reverses the sign of $i$ and is an anti-involution, so it anticommutes with the switch:

$$
(i\tilde Q)^{*}=-i\,\tilde Q^{*}.
$$

An element with $\tilde Q^{*}=-\tilde Q$ therefore has $(i\tilde Q)^{*}=i\tilde Q$, and an element with $\tilde Q^{*}=\tilde Q$ has $(i\tilde Q)^{*}=-i\tilde Q$. Hence

$$
J\,\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi},\qquad J\,\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}.
$$

On a general element $\tilde Q=\tilde Q_\Phi+\tilde Q_\Psi$ the map exchanges the two halves, $i\tilde Q=i\tilde Q_\Phi+i\tilde Q_\Psi$, and it does not project onto either. The projection onto a sector is the Hermitian split $\tfrac12(\tilde Q\pm\tilde Q^{*})$, a real-linear map of square itself; the switch is invertible of square $-I$. The two operations are different and both are needed.

**In the matrix image.** Under $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$, the map is the multiplication of the $2\times2$ matrix by the scalar $i$:

$$
\mathsf M_2(J\tilde Q)=i\,\mathsf M_2(\tilde Q),\qquad
\operatorname{tr}\mathsf M_2(J\tilde Q)=i\,\operatorname{tr}\mathsf M_2(\tilde Q),\qquad
\det\mathsf M_2(J\tilde Q)=-\det\mathsf M_2(\tilde Q),
$$

the determinant carrying $i^{2}$ because the matrix is $2\times2$.

## The Two Readings

**The informational reading of a material element.** Let

$$
\tilde Q_\Phi=i q'_t\,e_t+\vec Q_\Phi,
\qquad
q'_t\in\mathbb{R},\quad \vec Q_\Phi=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,\quad q_x,q_y,q_z\in\mathbb{R}.
$$

Then

$$
i\tilde Q_\Phi=-q'_t\,e_t+i\vec Q_\Phi\in\mathbb{B}_{\Psi}.
$$

The same four real numbers are read from the Hermitian element, with the scalar coefficient real and the three vector coefficients imaginary.

**The material reading of an informational element.** For

$$
\tilde Q_\Psi=h_t\,e_t+i\vec h_\Psi,
\qquad
h_t\in\mathbb{R},\quad \vec h_\Psi=h'_x\vec e_x+h'_y\vec e_y+h'_z\vec e_z,
$$

the inverse switch gives

$$
-i\tilde Q_\Psi=-ih_t\,e_t+\vec h_\Psi\in\mathbb{B}_{\Phi}.
$$

The two formulas are the two directions of one map: to read a material element informationally apply $J$, and to read an informational element materially apply $J^{-1}=-J$.

**The two orientations.** The sign not written in a given formula is the other orientation of the same exchange, $-i\tilde Q_\Phi\in\mathbb{B}_{\Psi}$ and $+i\tilde Q_\Psi\in\mathbb{B}_{\Phi}$. The map $J$ names one orientation; the corpus chooses the sign per role by the representative rules of §*The Sign and the Two Orientations*, and a sign names a representative and not a second definition of the exchange.

## What the Switch Preserves and What It Reverses

**The four forms.** The plain form $P$, the quaternionic norm $N$, the Hermitian norm $H$ and the Krein form $\mathrm{Kr}$ are read on the element, and the switch acts on them by a sign or fixes them:

| Form | Value on $\tilde Q$ | Value on $J\tilde Q$ | Behaviour |
|---|---|---|---|
| Plain $P$ | $Q_t^2-Q_x^2-Q_y^2-Q_z^2$ | $-P(\tilde Q)$ | sign reversed |
| Quaternionic $N$ | $Q_t^2+Q_x^2+Q_y^2+Q_z^2$ | $-N(\tilde Q)$ | sign reversed |
| Hermitian $H$ | $\lvert Q_t\rvert^2+\lvert Q_x\rvert^2+\lvert Q_y\rvert^2+\lvert Q_z\rvert^2$ | $H(\tilde Q)$ | preserved |
| Krein $\mathrm{Kr}$ | $\lvert Q_t\rvert^2-\lvert Q_x\rvert^2-\lvert Q_y\rvert^2-\lvert Q_z\rvert^2$ | $\mathrm{Kr}(\tilde Q)$ | preserved |

The determinant of a matrix image is the quaternionic norm, $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}=N(\tilde Q)$, so the switch reverses it. For a material element the reversed norm is the invariant the reading carries: $\det\mathsf M_2(i\tilde Q_\Phi)=-N(\tilde Q_\Phi)=(q'_t)^2-\lvert\vec Q_\Phi\rvert^2$, which is $m^{2}$ on the four-momentum shell and $\nu_m^{2}$ on the wave-number shell. The eigenvalues are multiplied by $i$: the matrix image of a material element is anti-Hermitian with purely imaginary eigenvalues $i(q'_t\mp\lvert\vec Q_\Phi\rvert)$, and the reading is Hermitian with the real eigenvalues $\eta_{\pm}=-q'_t\pm\lvert\vec Q_\Phi\rvert$.

**The conjugations.** Quaternionic conjugation commutes with the switch, $(i\tilde Q)^{\natural}=i\tilde Q^{\natural}$; coefficient conjugation and the star anticommute with it, $\overline{i\tilde Q}=-i\overline{\tilde Q}$ and $(i\tilde Q)^{*}=-i\tilde Q^{*}$. The switch is $\mathbb{C}$-linear and commutes with the conjugation of the quaternion factor; the two conjugations that carry the complex unit are the ones that reverse its sign.

**The product.** The central $i$ commutes with every element, so the switch distributes on either factor,

$$
J(\tilde Q_1\tilde Q_2)=(J\tilde Q_1)\tilde Q_2=\tilde Q_1(J\tilde Q_2),
$$

and it may be applied to one factor of an equation. But the two switches together give a sign,

$$
(J\tilde Q_1)(J\tilde Q_2)=-\tilde Q_1\tilde Q_2,
$$

so $J$ is not an algebra homomorphism and not an automorphism, and the failure is a sign and not a defect of the definition: it is what $i^{2}=-1$ says. Two consequences follow.

- **A product of two material elements is not a material element.** For $\tilde A,\tilde B\in\mathbb{B}_{\Phi}$, $(\tilde A\tilde B)^{*}=\tilde B^{*}\tilde A^{*}=\tilde B\tilde A$, so the product is Hermitian when the factors commute and anti-Hermitian when they anticommute. In general
  $$
  \tilde A\tilde B=\tfrac12\{\tilde A,\tilde B\}+\tfrac12[\tilde A,\tilde B],
  $$
  with the anticommutator in $\mathbb{B}_{\Psi}$ and the commutator in $\mathbb{B}_{\Phi}$. Neither sector is a subalgebra, and a product of two field values is not a field value of either sector.
- **The switch of a product is not the product of the switches.** It differs by the sign, $(J\tilde Q_1)(J\tilde Q_2)=-J(\tilde Q_1\tilde Q_2)$. A statement that multiplies a whole equation by $i$ is a statement about each term.

## The Sign and the Two Orientations

The switch has two orientations, $J$ and $-J=J^{-1}$, each carrying one sector onto the other. For a material element both $i\tilde Q_\Phi$ and $-i\tilde Q_\Phi$ are Hermitian; they have the same eigenprojectors and the same Born weights, and opposite eigenvalues.

- **The informational reading.** The corpus's reading is $i\tilde Q_\Phi$, the orientation $J$.
- **The positive representative.** Where a positive Hermitian element is wanted, the sign is chosen so that the scalar coefficient is positive. For a future-timelike material four-vector this is $-i\tilde Q_\Phi$: for the four-momentum, $i\tilde P_\Phi=-Ee_t+i\vec p_\Phi$ is the informational reading and $-i\tilde P_\Phi=Ee_t-i\vec p_\Phi$ is the positive representative.
- **The generator sign.** Where the material element is a generator, the Hermitian representative selected by the generator sign is $i\tilde Q_\Phi$, the reading $J$.

A sign in an article names the representative, not a second definition of the exchange.

## The Generator Role

**The generator of a norm-preserving flow.** A one-parameter flow $\tilde U(\theta)=\exp(\theta\tilde Q)$ is $*$-unitary when its generator is anti-Hermitian:

$$
\tilde U(\theta)^{*}\tilde U(\theta)
=\exp(\theta\tilde Q^{*})\exp(\theta\tilde Q)
=\exp\bigl(\theta(\tilde Q^{*}+\tilde Q)\bigr)=e_t .
$$

An anti-Hermitian generator therefore lies in $\mathbb{B}_{\Phi}$, and its informational reading is the Hermitian element in the generator role. Written with the Hermitian element, the flow is $\exp(-i\theta\tilde H)=\exp(\theta\tilde Q)$ with $\tilde H=i\tilde Q$.

**The Hamiltonian.** Let $\tilde H_{\Psi,\mathrm{ham}}=h_te_t+i\vec h_\Psi$. The material generator of the same flow is

$$
\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}=-ih_t\,e_t+\vec h_\Psi,
$$

and the informational reading returns $\tilde H_{\Psi,\mathrm{ham}}=i\tilde Q_{\Phi,\mathrm{gen}}$. This is the origin of the central $i$ in the Schrödinger equation: the generator of a norm-preserving flow is anti-Hermitian and the observable Hamiltonian is Hermitian, and the switch is the factor between them.

**The rotation generator.** The rotation about the axis $\vec e_{\imath}$ is generated by the pure real vector $s\vec e_{\imath}$ (the unit generator is $\vec e_{\imath}$), which is anti-Hermitian and lies in $\mathbb{B}_{\Phi}$. Its informational reading is the Hermitian spin operator

$$
i\,s\vec e_{\imath}=\tilde S_{\Psi,k}=\frac{m}{4\pi\nu_m}\,i\vec e_{\imath},
$$

the observable of the spin role.

**One axis, two readings.** At unit normalisation the Hermitian element is $i\vec e_{\imath}$, the boost generator $B_{\mathrm{boost},k}$ of the Lorentz group. The same element is the spin component in the spin normalisation, and the material preimage is in both cases the rotation generator $\vec e_{\imath}$. The algebra's one axis therefore carries a rotation generator in $\mathbb{B}_{\Phi}$ and a boost generator in $\mathbb{B}_{\Psi}$: the switch of the rotation generator is the boost generator, and the factor of $i$ turns the anti-Hermitian generator of the $*$-unitary rotation into a Hermitian observable. The two roles carry their own normalising constants and the axis is one.

## What the Switch Is Not

- **Not a transfer and not a motion.** The material element remains in $\mathbb{B}_{\Phi}$ with its four real numbers; the reading is a second element in $\mathbb{B}_{\Psi}$. There is no destination and no carrier, and the word *transfer* is not used for this map.
- **Not a projection.** The Hermitian split $\tfrac12(\tilde Q\pm\tilde Q^{*})$ returns the sector parts of one element; it is idempotent, real-linear and not invertible. The switch is invertible, $J^{2}=-I$, and exchanges the sectors. A projection loses a part; the switch loses nothing.
- **Not an algebra homomorphism.** $(J\tilde Q_1)(J\tilde Q_2)=-J(\tilde Q_1\tilde Q_2)$: it is the central multiplication, not a map of the product.
- **Not a conjugation.** The conjugations ${}^{*}$, $\bar{\cdot}$ and ${}^{\natural}$ are involutions with real fixed subspaces; $J$ is not an involution, has no nonzero fixed element ($J\tilde Q=\tilde Q$ forces $\tilde Q=0$), and its square is $-I$.
- **Not the Wick coefficient map.** The map $W=\operatorname{diag}(-i,1,1,1)$ multiplies the temporal coefficient by $-i$ and leaves the three spatial coefficients fixed; it changes the real slice, from the material sector to the quaternion subspace $\mathbb{B}_{H}$. The switch multiplies the whole element by the central $i$, leaves each sector a real form of the algebra, and exchanges the two sectors. The comparison is [Interpretation of the Wick Rotation in the Biquaternion Universe](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html).
- **Not a measurement.** No state, effect or Born weight enters the definition; the switch constructs the Hermitian element whose spectrum is then read, and the measurement rules are separate.
- **Not the whole central phase.** The central phase is the one-parameter group $\exp(i\theta_{\mathrm{cen}})$; the switch is its value at $\theta_{\mathrm{cen}}=\pi/2$, the quarter turn that is a closed rotation.

## Where the Switch Appears

- [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html): the split, the four general products and the anti-isometry of the two sectors.
- [The Switch and the Corners: How Multiplication by $i$ Meets a Peirce Basis](the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis.html): the same map at the corner level, where the sector split cuts two corners and misses two.
- [Relational Time from the Sector Exchange: The Material and Informational Clocks](relational-time-from-the-sector-exchange-the-material-and-informational-clocks.html): the switch as a quarter turn of the central coordinate, read as a clock with a period and no arrow.
- [Energy and Information: Four Conservation Laws from One Identity](energy-and-information-four-conservation-laws-from-one-identity.html): the two ledgers and the exchange between them.
- [The Informational Reading of the Common Material Elements](the-informational-reading-of-the-common-material-elements.html): the catalogue with the spectra, invariants and quantum roles.
- [The Common Elements of the Material Sector](the-common-elements-of-the-material-sector.html): the list of the material elements and their readings.
- [Classification of the Structures of the Biquaternion Algebra](classification-of-the-structures-of-the-biquaternion-algebra.html): the one complex structure that the switch is.
- [The Complex Structure $J$ of the Biquaternion Carrier](../articles_maths/the-complex-structure-j-of-the-biquaternion-carrier.html): the mathematical statement of $J$, its real matrix and the linear and antilinear maps.
- [The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html): the element on which the switch acts, in the sector in which it starts.
- [Algebra and Element Conventions](algebra-and-element-conventions.html): the definitions of the sectors and of the two readings.

## Checks

The identities below were checked algebraically and on two thousand random elements in double precision; the departures of $J^{2}=-I$, the star relation $(i\tilde Q)^{*}=-i\tilde Q^{*}$, the product rule, the four forms, the determinant sign and the matrix relation were zero in the random arithmetic.

- **Squares and inverses.** $J^{2}=-I$ and $J^{-1}=-J$; the eigenvalues of $J$ are $\pm i$, each of multiplicity four, and $J$ has no nonzero fixed element.
- **Sector exchange.** For $\tilde Q_\Phi=i q'_t e_t+\vec Q_\Phi$ with real coefficients, $i\tilde Q_\Phi=-q'_t e_t+i\vec Q_\Phi$ satisfies $(i\tilde Q_\Phi)^{*}=i\tilde Q_\Phi$, and $-i\tilde Q_\Phi$ satisfies the same with opposite sign.
- **Forms.** $N(i\tilde Q_\Phi)=-N(\tilde Q_\Phi)$, $H(i\tilde Q_\Phi)=H(\tilde Q_\Phi)$, $P(i\tilde Q_\Phi)=-P(\tilde Q_\Phi)$, $\mathrm{Kr}(i\tilde Q_\Phi)=\mathrm{Kr}(\tilde Q_\Phi)$.
- **Spectrum and determinant.** The eigenvalues of $i\tilde Q_\Phi$ are $\eta_{\pm}=-q'_t\pm\lvert\vec Q_\Phi\rvert$, and $\det\mathsf M_2(i\tilde Q_\Phi)=(q'_t)^{2}-\lvert\vec Q_\Phi\rvert^{2}=-N(\tilde Q_\Phi)$.
- **Four-momentum.** $\tilde P_\Phi=iEe_t+\vec p_\Phi$ reads as $-Ee_t+i\vec p_\Phi$, with readings $-E\pm\lvert\vec p_\Phi\rvert$ and determinant $E^{2}-\lvert\vec p_\Phi\rvert^{2}=m^{2}$; at rest the two eigenvalues are equal and equal to $-m$.
- **Null four-vector of a pure state.** $\tilde{\mathcal L}_\Phi(\vec u)=\tfrac12(ie_t-\vec u)$ reads as $-\tfrac12(e_t+i\vec u)=-\tilde Q_{\mathrm{id}}(\vec u)$, with eigenvalues $0$ and $-1$.
- **Products.** $(i\tilde Q_1)(i\tilde Q_2)=-\tilde Q_1\tilde Q_2$, and $i(\tilde Q_1\tilde Q_2)=\tilde Q_1(i\tilde Q_2)$; for $\tilde A,\tilde B\in\mathbb{B}_{\Phi}$ the anticommutator is Hermitian and the commutator anti-Hermitian.
- **Generator and Hamiltonian.** For $\tilde H_{\Psi,\mathrm{ham}}=h_te_t+i\vec h_\Psi$, the element $-i\tilde H_{\Psi,\mathrm{ham}}=-ih_te_t+\vec h_\Psi$ is anti-Hermitian, and $i(-i\tilde H_{\Psi,\mathrm{ham}})=\tilde H_{\Psi,\mathrm{ham}}$; the flow $\exp(\theta(-i\tilde H_{\Psi,\mathrm{ham}}))=\exp(-i\theta\tilde H_{\Psi,\mathrm{ham}})$ is $*$-unitary.
- **Rotation generator.** $s\vec e_{\imath}$ is anti-Hermitian for real $s$, and $i s\vec e_{\imath}$ is Hermitian; at $s=1$ the reading is $i\vec e_{\imath}$, the same Hermitian element as the boost generator.

## Scope

The switch is a map of the algebra and of nothing else. It does not by itself make every Hermitian element an observable, it does not choose a state, and it does not replace the Born rule: it constructs the Hermitian element whose spectrum is read. What it fixes is the relation between the two sectors at the level of the element: a bijection with square $-I$, reversing the two norms and preserving the Hermitian one, multiplicative in the sense of the central factor but not on products, and with two orientations that are one exchange. The catalogue of the entries and their quantum roles, the corner-level statement and the clock reading are the separate articles named in §*Where the Switch Appears*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_\Phi,\mathbb{B}_\Psi$ | anti-Hermitian material sector and Hermitian informational sector, each of four real dimensions |
| $J(\tilde Q)=i\tilde Q$ | the switch: the complex structure of the carrier, $J^{2}=-I$, $J^{-1}=-J$; $\mathbb{C}$-linear, $\mathbb{R}$-linear, invertible |
| $i\tilde Q_\Phi$ | informational reading of the material element $\tilde Q_\Phi$ |
| $-i\tilde Q_\Psi$ | material reading of the informational element $\tilde Q_\Psi$ |
| $\tilde Q_\Phi=iq'_t e_t+\vec Q_\Phi$ | general material element, $\vec Q_\Phi=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$, real coefficients |
| $i\tilde Q_\Phi=-q'_t e_t+i\vec Q_\Phi$ | the reading, in $\mathbb{B}_\Psi$ |
| $(i\tilde Q)^{*}=-i\tilde Q^{*}$ | the star anticommutes with the switch; hence $J\mathbb{B}_\Phi=\mathbb{B}_\Psi$ |
| $N(i\tilde Q)=-N(\tilde Q)$, $H(i\tilde Q)=H(\tilde Q)$ | quaternionic norm reversed, Hermitian form preserved |
| $(J\tilde Q_1)(J\tilde Q_2)=-\tilde Q_1\tilde Q_2$ | the switch is not an algebra homomorphism |
| $\eta_\pm=-q'_t\pm\lvert\vec Q_\Phi\rvert$ | eigenvalues of the informational reading |
| $-i\tilde Q_\Phi$ | positive representative of a future-timelike material four-vector |
| $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ | the anti-Hermitian generator read with the generator sign; its reading is $\tilde H_{\Psi,\mathrm{ham}}$ |
| $s\vec e_{\imath}$; $i s\vec e_{\imath}=\tilde S_{\Psi,k}$ | rotation generator and its reading, the spin operator |

## Further Reading

- [Algebra and Element Conventions](algebra-and-element-conventions.html), §*The Hermitian and Anti-Hermitian Subspaces*, for the definitions of the sectors, the readings and the two orientations.
- [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html), for the four ways an element crosses between the sectors.
- [The Switch and the Corners: How Multiplication by $i$ Meets a Peirce Basis](the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis.html), for the two cuts and their intersection.
- [Relational Time from the Sector Exchange: The Material and Informational Clocks](relational-time-from-the-sector-exchange-the-material-and-informational-clocks.html), for the quarter turn read as a clock.
- [The Informational Reading of the Common Material Elements](the-informational-reading-of-the-common-material-elements.html), for the catalogue and the quantum roles.
- [The Common Elements of the Material Sector](the-common-elements-of-the-material-sector.html), for the list of the material elements and their counterparts.
- [Interpretation of the Wick Rotation in the Biquaternion Universe](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html), for the coefficient map that is not this switch.
- [The Complex Structure $J$ of the Biquaternion Carrier](../articles_maths/the-complex-structure-j-of-the-biquaternion-carrier.html), for the linear and antilinear maps and the real matrix of $J$.
