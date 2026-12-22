# __The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case__

----> <a href="../articles_physics_simplified/the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so $h=c_0=1$ and $\hbar=1/(2\pi)$; every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The hydrogen atom is the Coulomb problem: a particle of mass $m$ bound by the central potential $V(r)=-\kappa/r$, where $\kappa = Z2\pi\alpha_u$ for a nucleus of charge $Ze$. In the standard non-relativistic treatment the problem is solved by separating the Laplacian in spherical coordinates, reducing it to a radial equation. The bound-state energies are

$$
E_n = -\frac{m\,\kappa^{2}}{2\,\frac{1}{4\pi^{2}}\,n^{2}},
$$

Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

the eigenstates are labelled by the quantum numbers $n,l,l_z$, and each orbital level carries a two-valued spin factor.

This article writes that problem in the notation of the biquaternion framework and asks what the framework contributes to it. The material it uses is already on the shelf. The companion article *Angular Momentum and Spin in Biquaternionic Form* supplies the orbital operators $L_{\mathrm{orb},k} e_t$, sitting in the scalar slot, the spin operators $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$, sitting in the vector slots, and the eigenvalue $\frac{1}{4\pi^{2}}\,l\,(l+1)$ through which the angular problem couples to the radial one. The companion article *The Schrödinger Equation in Biquaternionic Form* supplies the state module $\mathbb{C}^2$ and fixes the scalar imaginary $i$ as the unit of the equation.

The honest summary can be stated before the derivation, and it is simple. The non-relativistic Coulomb Hamiltonian is a **central scalar** element of $\mathbb{B}_{\Psi}$: its vector part vanishes. It therefore treats the spin as a spectator, and the biquaternion equation reduces componentwise to the ordinary scalar Schrödinger equation. The genuinely algebraic ingredients are the two-dimensional state module that carries the spin factor and the placement of the orbital and spin operators in complementary slots. What the framework does **not** supply is the space in which the bound states live and an algebraic account of the $n^2$ degeneracy; both gaps are stated where they arise and collected in a section of their own, rather than smoothed over.

The title covers the non-relativistic case only. The relativistic case begins from the biquaternion Dirac equation with the Coulomb potential, where the Hamiltonian is no longer central, the spin is no longer a spectator, and the $l$-degeneracy is lifted; it is left to its own article; what this article gives is the qualitative comparison at the end together with the operator whose eigenvalue is the relativistic angular label.

## The Coulomb Hamiltonian in $\mathbb{B}_{\Psi}$

### The kinetic term and a sign

The momentum operator of the framework is

$$
\tilde p = -i\,\frac{1}{2\pi}\vec\nabla_\Phi  = \sum_{\imath\in\{x,y,z\}}  \vec e_{\imath} p_{\imath}, \qquad \vec\nabla_\Phi  = \vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z, \qquad p_{\imath} = -i\,\frac{1}{2\pi}\partial/\partial R_{\imath} .
$$

Since $\tilde p$ has a purely imaginary vector part, it is Hermitian and lies in $\mathbb{B}_{\Psi}$: it is an observable, not a generator. It is the same element that the companion articles use to build the orbital angular momentum, $\vec r\tilde p\in\mathbb{B}$ for the material-sector position $\vec r\in\mathbb{B}_{H}$.

The kinetic energy requires care with the quaternion square. The components $p_j$ commute, so the cross terms in the product $\tilde p\circ\tilde p$ cancel pairwise:

$$
\tilde p^{\,2} = \sum_{\imath,\jmath} \vec e_{\imath} \vec e_{\jmath}\,p_{\imath} p_{\jmath}
= \sum_{\imath\in\{x,y,z\}} \vec e_{\imath}^2p_{\imath}^{\,2}
= -\Big(\sum_{\imath\in\{x,y,z\}} p_{\imath}^{\,2}\Big)e_t
= -p^{\,2}e_t ,
$$

because $\vec e_{\imath} \vec e_{\jmath}+\vec e_{\jmath} \vec e_{\imath}=0$ for ${\imath}\neq\jmath$. Here $p^{\,2}=p\cdot p=-\frac{1}{4\pi^{2}}\Delta_\Phi$. Since quaternion conjugation negates the vector part, $\tilde p^{\natural}=-\tilde p$, and

$$
\tilde p\,\tilde p^{\natural} = \langle\tilde p\rangle_{\natural}  = -\tilde p^{\,2} = p^{\,2}e_t = -\frac{1}{4\pi^{2}}\Delta_\Phi\,e_t .
$$

The two natural transcriptions therefore agree, and the kinetic energy is

$$
\boxed{\;T = -\frac{1}{2\,m}\tilde p^{\,2} =\frac{1}{2\,m}\tilde p\,\tilde p^{\natural} =\frac{p^{2}}{2\,m}e_t\;}.
$$

The explicit minus sign is not decoration. The quaternion square of a pure vector is **minus** its Euclidean square, so writing $\tilde p^{\,2}/(2m)$ without the sign would reverse the kinetic term, leaving a Hamiltonian unbounded below and no bound states at all. The sign is the same algebraic fact — $\vec e_{\imath}^2=-e_t$ — that gives the biquaternion norm $\langle\tilde H_{\Psi,\mathrm{ham}}\rangle_{\natural}=h_t^2-|\vec h_\Psi|^2$ on $\mathbb{B}_{\Psi}$ its Lorentzian sign pattern; for the momentum, whose scalar part is zero, the biquaternion norm is $-\sum_{\imath\in\{x,y,z\}} h_{\imath}^2\,e_t$, the negative of the Euclidean square. The kinetic operator is, up to the factor $1/2m$, the biquaternion norm of the momentum.

### The potential

The Coulomb potential is the central scalar

$$
\tilde{Ξ} = V(r)\,e_t, \qquad V(r) = -\frac{\kappa}{r}, \qquad \kappa = \frac{Ze^2}{4\pi} .
$$

It lies in $\mathbb{B}_{\Psi}$, and in fact in the centre $\mathbb{B}_{C}$. Two honest remarks belong here. First, the $1/r$ form is put in by hand: the framework's Maxwell equation does produce the field of a point charge as an imaginary vector in $\mathbb{B}_{\Psi}$, but the point-charge source is input, not derived. Second, the potential is a scalar and carries no vector part, so the framework's sector structure is not used by it; a vector-valued or spin-dependent coupling would be a different problem, and none is introduced here.

### The Hamiltonian and its sector

Adding the two terms,

$$
\boxed{\;H = T+\tilde{Ξ}
= \left[-\frac{1}{8\pi^{2}m}\Delta_\Phi-\frac{\kappa}{r}\right]e_t
= h_t\,e_t, \qquad h_t = -\frac{1}{8\pi^{2}m}\Delta_\Phi-\frac{\kappa}{r}\;}.
$$

The Hamiltonian is Hermitian and lies in $\mathbb{B}_{\Psi}$, and its vector part is zero: $\vec h_\Psi=0$ in the general form $\tilde H_{\Psi,\mathrm{ham}}=h_t\,e_t+i\vec h_\Psi$. It is therefore **central**, commuting with every element of $\mathbb{B}$, and in particular with the spin operators and with $i$.

The generator of the Schrödinger equation is

$$
-2\pi iH
= i\left(\frac{1}{4\pi\nu_m}\Delta_\Phi+\frac{2\pi\kappa}{r}\right)e_t \in  \mathbb{B}_{\Phi} ,
$$

and it lies along the time-like direction $ie_t$ of the material sector, as the companion article on the Schrödinger equation requires of a time-translation generator. Both the observable and the generator are scalar multiples of $e_t$. The framework's sector split is thus realised here in its simplest possible form: the entire Hamiltonian content of the non-relativistic Coulomb problem sits in the scalar slot, and the vector slots are empty.

## The State Module and the Spinor Wave Function

The framework's states are spinors in the carrier $\mathbb{B}\tilde Q_{\mathrm{id}}\cong\mathbb{C}^2$. A position-space treatment requires a spinor **field**,

$$
\tilde{Ξ}(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\in\mathbb{B}\tilde Q_{\mathrm{id}} \cong \mathbb{C}^2,
$$

a two-component object defined on the spatial coordinates of the material sector. This is an extension of the framework's quantum formalism, which the companion articles state for a single qubit, and it should be labelled as one: the position dependence is carried by the **argument** of the field, not by the algebra. The algebra acts on the internal two-dimensional index; the argument is external structure that the finite-dimensional algebra does not contain.

Under the isomorphism $\mathsf{M}_2$ the field $\tilde{Ξ}$ is a column vector in $\mathbb{C}^2$, the spin operators $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$ act on its two components as $\frac{1}{4\pi}\sigma_{\imath}$, and the orbital operators $L_{\mathrm{orb},k} e_t$ act on the argument as $L_{\mathrm{orb},k}$ times the identity. The framework expresses the distinction between these two kinds of action algebraically. The orbital operators occupy the **scalar** slot $e_t$; the spin operators occupy the **vector** slots $i\vec e_{\imath}$. Because a scalar multiple of $e_t$ is central, the two families commute:

$$
[L_{\mathrm{orb},i},\tilde S_{\Psi,j}]=0 .
$$

This is the framework's statement that the external and internal degrees of freedom are independent, and it is what makes the separation of the Coulomb problem possible in the form below.

## Separation of the Coulomb Problem

### Conserved quantities

Because $H$ is central it commutes with everything, so

$$
[H,L_{\mathrm{orb},k}]=0, \qquad [H,\tilde S_{\Psi,k}]=0, \qquad [H,L^2]=0, \qquad [H,\tilde S_{\Psi}^2]=0,
$$

with the Casimir operators built from the operators of the companion article, $L^2e_t$ and $\tilde S_{\Psi}^2=\frac{3}{16\pi^{2}}e_t$. The orbital weight $l_z$, the orbital quantum number $l$, and the spin weight $s_z$ are therefore all good quantum numbers of the non-relativistic Coulomb problem, and the Hamiltonian mixes none of them.

One consequence deserves emphasis, because it distinguishes this article from the relativistic one. Since $H$ is spin-independent, the **total** angular momentum $\tilde S_{\Psi,\mathrm{tot},k}=L_{\mathrm{orb},k}+\tilde S_{\Psi,k}$ and its coupling are not needed here. The coupled basis $v_{n,l,s_{\mathrm{tot}},s_{\mathrm{tot},z}}$ and the spin–orbit eigenvalues of the angular-momentum article become relevant only when the relativistic corrections are included; in the non-relativistic problem the natural basis is the uncoupled one, $v_{n,l,l_z}\otimes v_{\uparrow},v_{n,l,l_z}\otimes v_{\downarrow}$.

A clarification is owed at this point, because the angular-momentum article introduces the spin–orbit operator $\sum_{\imath\in\{x,y,z\}} L_{\mathrm{orb},k}\tilde S_{\Psi,k}$ in the same discussion of the hydrogen atom and records its eigenvalues. Those eigenvalues are not properties of the Hamiltonian $H$ of this article. The Coulomb Hamiltonian above is strictly spin-independent, and the spin–orbit interaction is a relativistic correction of relative order $v^{2}$; it enters the spectrum only when the relativistic problem is treated. The coupled-basis construction of the angular-momentum article is the correct machinery for that corrected problem, not for the uncorrected one considered here.

### The angular and spin factors

The orbital angular momentum operators have the standard spherical-coordinate forms and spectra,

$$
L^2\,Y_{l,l_z} =\frac{1}{4\pi^{2}}\,l\,(l+1)\,Y_{l,l_z}, \qquad L_{\mathrm{orb},z}\,Y_{l,l_z} =\frac{1}{2\pi}\,l_{z}\,Y_{l,l_z},
$$

with $Y_{l,l_z}$ the spherical harmonics. The spin operators satisfy $\tilde S_{\Psi}^2=\frac{3}{16\pi^{2}}e_t$, which is $\frac{1}{4\pi^{2}}\,s\,(s+1)$ with $s=\tfrac12$, and their eigenstates are the idempotents: the projection of the spin along a unit direction $\vec u$ has the two eigenspaces

$$
\sum_{\imath\in\{x,y,z\}}  \vec u_{\imath}\tilde S_{\Psi,k}\,\tilde Q_{\mathrm{id}}(\pm\vec u) = \pm\frac{1}{4\pi}\,\tilde Q_{\mathrm{id}}(\pm\vec u),
\qquad
\tilde Q_{\mathrm{id}}(\pm\vec u)=\tfrac12(e_t\pm i\vec u),
$$

and for the axis $\vec u=\vec e_z$ the two idempotents $\tilde Q_{\mathrm{id}}(\pm \vec e_z)=\tfrac12(e_t\pm i\vec e_z)$ are the spin-up and spin-down states.

The framework's Born rule for the spin factor is the pairing formula. For the observable $\tilde S_{\Psi,k}$ in the pure state $\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u)$,

$$
2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\vec u)\,\tilde S_{\Psi,k}\bigr) = 2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\vec u)\,\tilde S_{\Psi,k}\bigr) =\frac{1}{4\pi}\vec u_\Phi ,
$$

which is the standard spin-1/2 expectation value, written as the plain form of $\mathbb{B}_{\Psi}$, read as the plain pairing.

### The ansatz and the radial equation

Separate the field as

$$
\boxed{\;\tilde{Ξ}_{n l l_z s_z}(r,\theta,\theta_{\mathrm{azm}}) = R_{nl}(r)\,Y_{l,l_z}(\theta,\theta_{\mathrm{azm}})\,\xi_{s_z}\;},
\qquad \xi_{s_z}\in\mathbb{B}\tilde Q_{\mathrm{id}} ,
$$

with $\xi_{s_z}$ a constant spinor. Substituting into the biquaternion Schrödinger equation $i\,\frac{1}{2\pi}\,\partial/\partial r'_t\tilde{Ξ}=H\tilde{Ξ}$ and using the spherical decomposition of the Laplacian,

$$
-\frac{1}{4\pi^{2}}\Delta_\Phi  = \frac{L^2}{r^2} -\frac{1}{(2\pi)^{2} r^{2}}\partial/\partial r\,\bigl(r^2\partial/\partial r\,\bigr),
$$

the angular factor is an eigenfunction of $L^2$ with eigenvalue $\frac{1}{4\pi^{2}}\,l\,(l+1)$, and the equation reduces to the radial equation for $u_{nl}=rR_{nl}$:

$$
-\frac{1}{8\pi^{2}m}\frac{d^2u}{dr^2} + \left[\frac{l\,(l+1)}{8\pi^{2}\,m\,r^{2}}-\frac{\kappa}{r}\right]u = E\,u .
$$

This is the standard radial Coulomb equation. The framework's contribution at this step is the identification of the coupling: the whole of the angular problem enters the radial equation through the single eigenvalue $\frac{1}{4\pi^{2}}\,l\,(l+1)$ of $L^2$, which is exactly the statement the angular-momentum article makes about the operators "that a position-space treatment of the hydrogen atom requires". The spin factor does not enter the radial equation at all, because $H$ is central; it multiplies the solution.

## The Spectrum and the Eigenstates

### The spectrum

The bound-state solutions of the radial equation are the standard ones. The spectrum is

$$
\boxed{\;E_n = -\frac{m\,\kappa^{2}}{2\,\frac{1}{4\pi^{2}}\,n^{2}} = -\frac{\kappa}{2a_0 n^2}\;},
\qquad n=1,2,3,\dots,
$$

where $a_0=\frac{1}{(2\pi)^{2} m\,\kappa}$ is the Bohr radius. For hydrogen, $a_0=1.306\times10^{24}$ and $E_1=-4.44\times10^{-28}$. The principal quantum number is $n=n_r+l+1$ with radial quantum number $n_r=0,1,2,\dots$, so that for a given $n$,

$$
l=0,1,\dots,n-1, \qquad l_z=-l,\dots,+l, \qquad s_z=\pm\tfrac12 .
$$

### The degeneracy

The count of orbital states at level $n$ is

$$
\sum_{l=0}^{n-1}(2l+1)=n^2 ,
$$

and each carries the two spin values, so the level has degeneracy $2n^2$. The factor of two is the one part of the counting that is algebraic: the module $\mathbb{B}\tilde Q_{\mathrm{id}}$ on which the spin acts is two-dimensional, and $\tilde S_{\Psi}^2=\frac{3}{16\pi^{2}}e_t$ says that its internal factor is spin-$\tfrac12$. The factor $n^2$ is another matter, and the framework does not account for it; see the section "What the Framework Does Not Supply" below.

### The eigenstates

The radial eigenfunctions are the standard ones, expressed through the associated Laguerre polynomials:

$$
R_{nl}(r) = N_{nl}\,\rho^{\,l}\exp(-\rho/2)\,L_{n-l-1}^{2l+1}(\rho),
\qquad \rho = \frac{2r}{n a_0},
$$

with $N_{nl}$ the normalisation constant. The lowest few, normalised for $\int_0^\infty R^2r^2\,dr=1$ in units $a_0=1$, are

$$
R_{10}=2\exp(-r), \qquad
R_{20}=\frac{1}{\sqrt2}\Bigl(1-\frac{r}{2}\Bigr)\exp(-r/2), \qquad
R_{21}=\frac{1}{\sqrt{24}}\,r\,\exp(-r/2).
$$

The ground state is therefore

$$
\tilde{Ξ}_{100}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = N_{100}\,\exp(-r/a_0)\,\xi_{s_z},
\qquad E_1=-\frac{\kappa}{2a_0},
$$

with $N_{100}^{2}=1/(\pi a_0^{3})$, the normalisation named through its square because a root of a volume is a half power of the base units; the state is a spinor field whose orbital factor is the familiar exponential and whose spin factor is any of the two idempotents $\tilde Q_{\mathrm{id}}(\pm \vec e_z)$. A complete eigenstate is the product $R_{nl}Y_{l,l_z}\xi_{s_z}$: the radial factor solves the radial equation, the angular factor is an eigenfunction of $L^2$ and $L_{\mathrm{orb},z}$ in the scalar slot, and the spin factor is an idempotent of the vector slot. The eigenvalue is $E_n$, independent of $l$, $m$ and $m_s$.

## Correspondence with the Standard Solution

Under the isomorphism $\mathsf{M}_2$ the transcription is transparent. The field $\tilde{Ξ}$ is a two-component column, the central Hamiltonian acts as $h_t I_2$, and the biquaternion Schrödinger equation becomes two identical copies of the standard Schrödinger equation for the Coulomb problem. The correspondence is collected here.

| Standard object | Biquaternion object | Slot |
|---|---|---|
| Hamiltonian $-\frac{1}{8\pi^{2}m}\Delta_\Phi-\frac{\kappa}{r}$ | $H = \bigl[-\frac{1}{8\pi^{2}m}\Delta_\Phi-\frac{\kappa}{r}\bigr]e_t\in\mathbb{B}_{\Psi}$ | scalar |
| Kinetic term $p^2/(2\,m)$ | $-\frac{1}{2\,m}\tilde p^{\,2}=\frac{1}{2\,m}\tilde p\tilde p^{\natural}$ | scalar |
| $L_{\mathrm{orb},k}$ | $L_{\mathrm{orb},k} e_t$ | scalar |
| Spin $S_{\imath}=\frac{1}{4\pi}\sigma_{\imath}$ | $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$ | vector |
| Wavefunction $\tilde{Ξ}\in L^2(\mathbb{R}^3)\otimes\mathbb{C}^2$ | spinor field $\tilde{Ξ}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\in\mathbb{B}\tilde Q_{\mathrm{id}}$ | module |
| Spectrum $E_n=-\frac{m\,\kappa^{2}}{2\,\frac{1}{4\pi^{2}}\,n^{2}}$ | identical | — |
| Degeneracy $2n^2$ | identical, spin factor from $\dim\mathbb{B}\tilde Q_{\mathrm{id}}=2$ | — |

The spectrum, the eigenfunctions, the quantum numbers and the degeneracies are the standard ones. The biquaternion form is a transcription, and it predicts nothing beyond the standard solution. What it does isolate is three structural facts that the standard notation leaves implicit:

1. **The kinetic term is a biquaternion-norm object.** It carries an explicit minus sign relative to $\tilde p^{\,2}$, because the quaternion square of a pure vector is minus the Euclidean square. The spinless-looking scalar $p^2/(2\,m)$ is really $\frac{1}{2\,m}\tilde p\tilde p^{\natural}$, a quadratic form of the momentum.
2. **The Hamiltonian is central and the generator is in the material sector.** The observable $H$ lies in $\mathbb{B}_{\Psi}$; the generator $-2\pi i\,H$ lies in $\mathbb{B}_{\Phi}$ along $ie_t$. The entire Coulomb content is carried by the scalar slot, and the vector slots, which the spin occupies, are untouched.
3. **Orbital and spin operators occupy complementary slots.** The orbital operators are scalar multiples of $e_t$ and central; the spin operators are vector-slot elements. Their commutativity, $[L_{\mathrm{orb},i},\tilde S_{\Psi,j}]=0$, is the framework's reason for the separability of the non-relativistic problem, and the reason the total-angular-momentum coupling is not required here.

## What the Framework Does Not Supply

The article's title promises the hydrogen atom in biquaternionic form. What has been delivered is the Coulomb problem written in the framework's notation, plus the structural facts above. The gaps should be recorded plainly.

**1. The bound-state space is not a module over $\mathbb{B}$.** The algebra is finite-dimensional, $\mathbb{B}\cong M_2(\mathbb{C})$, and it has a single irreducible module, the two-dimensional fundamental one, which carries spin-$\tfrac12$. The bound states span $L^2(\mathbb{R}^3)\otimes\mathbb{C}^2$, an infinite-dimensional space that $\mathbb{B}$ does not contain, and the $(2l+1)$-dimensional orbital representations are representations of the rotation algebra that are not $\mathbb{B}$-modules at all — the spin-1/2 and angular-momentum articles state both points. The algebra supplies the spin factor; it does not supply the solution space, and there is no finite-dimensional algebraic trick that would extract the hydrogen spectrum from $\mathbb{B}$.

**2. There is no position–momentum pair in $\mathbb{B}_{\Psi}$.** The companion article on the harmonic oscillator shows that $[\tilde{H}_{\Psi,1},\tilde{H}_{\Psi,2}]=i\,\frac{1}{2\pi}\,e_{t}$ has no solution with $\tilde{H}_{\Psi,1},\tilde{H}_{\Psi,2}\in\mathbb{B}_{\Psi}$: the commutator of two Hermitian biquaternions is a real pure quaternion with no scalar part, and equivalently its doubled scalar part vanishes while $2\,\mathrm{Sc}(i\,\frac{1}{2\pi}\,e_{t})=2\,i\,\frac{1}{2\pi}$. Consequently the position dependence used here is not an algebraic observable of the framework; it is the argument of the spinor field. (The position that appears in the construction $\vec r\tilde p$ is the material-sector vector $\vec r\in\mathbb{B}_{H}$, not an element of $\mathbb{B}_{\Psi}$.) The position-space theory is therefore an extension of the framework, not a consequence of it.

**3. The $n^2$ degeneracy has no algebraic account here.** The degeneracy across $l$ at fixed $n$ is the $SO(4)$ symmetry generated by the Runge–Lenz vector, and the angular-momentum article records the framework's lack of an algebraic account of that hidden symmetry as an open question. This article inherits the degeneracy from the standard solution and offers no explanation of it. It is worth being explicit that the count $\sum_{l=0}^{n-1}(2l+1)=n^2$ is a sum of $SO(3)$ multiplicities and does not by itself explain why the energies are degenerate across $l$; the degeneracy, not the count, is the unexplained fact.

**4. The potential is inserted, and no deviation is predicted.** The $1/r$ binding is a central scalar placed in the Hamiltonian. The framework neither derives it from a deeper principle nor modifies it, and the non-relativistic spectrum agrees with the standard one term by term. Any framework-specific effect would have to appear as a coupling the standard Coulomb problem does not have, and none is proposed.

A fifth, smaller point is worth a line. The corpus's biquaternion special-functions article defines Laguerre polynomials $L_n(\tilde Q)$ for a biquaternion argument. Those are not the functions used above: the radial variable is a real scalar, $\rho=2r/(na_0)$, so the radial functions are the ordinary associated Laguerre polynomials with a real argument. The biquaternion-valued special functions are a separate construction and are not needed here; writing them in would be a misapplication.

## The Relativistic Spectrum Is the Same Closed Form

**The relativistic case is solved by the same three steps, with one substitution.** The radial reduction produces a two-component system whose angular part is labelled by the Dirac–Coulomb quantum number $\kappa_{\mathrm{dc}}=\pm(j+\tfrac12)$ rather than by $\ell$; the bound-state solution is again a Laguerre polynomial times a power; and the spectrum is the Sommerfeld–Dirac formula

$$
E_{n,\kappa_{\mathrm{dc}}}=m\left[1+\frac{(2\pi Z\alpha_u)^{2}}{\bigl(n-|\kappa_{\mathrm{dc}}|+\sqrt{\kappa_{\mathrm{dc}}^{2}-(2\pi Z\alpha_u)^{2}}\bigr)^{2}}\right]^{-1/2},
$$

which **reproduces the Balmer series at order $(2\pi Z\alpha_u)^{2}$ and adds the fine structure at order $(2\pi Z\alpha_u)^{4}$**.

**The correction is a correction to the energy, not to the state.** The angular labels change — $\kappa_{\mathrm{dc}}$ replaces $\ell$ and the degeneracy is lifted — but the closed form is the same shape, and the non-relativistic article's separation survives it. **That is the point of stating the two together**: the relativistic case is not a new solution method, it is the same method with the angular quantum number replaced by the one the Dirac equation admits, and the difference it makes is precisely the fine structure the non-relativistic treatment cannot supply.

## The Operator Behind the Quantum Number

**The import, and what removing it costs.** The previous section took $\kappa_{\mathrm{dc}}=\pm(j+\tfrac12)$ from the Dirac theory and used it to label the radial reduction. The corpus's standard for a derivation is stricter: a label is derived when it is the eigenvalue of an element of the algebra, recomputable from the definitions and fixed on that element rather than on a family. This section supplies the element, and the eigenvalue then falls out of the spin–orbit table that *Where the Relativistic Case Differs* prints.

**The operator.** In the chiral realisation the four $\gamma$ operators are the frame operators $\mathbf g_{\imath}=iL_{e_{\imath}}R_{\vec e_{\jmath(\imath)}}$ of *The Gamma Frame and the Complexified Dirac Algebra of $M_4(\mathbb{C})$*, with $\mathbf g_0^{2}=\mathbf 1$, $\mathbf g_k^{2}=-\mathbf 1$ and $\{\mathbf g_{\imath},\mathbf g_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}$ for $\varepsilon=(1,-1,-1,-1)$. Write $\beta=\mathbf g_0$ for the timelike one, and let $\tilde S_{\Psi,k}$ be the spin operators and $L_{\mathrm{orb},k}$ the orbital ones. The **Dirac–Coulomb operator** is the element

$$
K_{\mathrm{dc}}=\beta\left(\frac{1}{2\pi}\mathbf 1+4\pi\sum_{k\in\{x,y,z\}}\tilde S_{\Psi,k}L_{\mathrm{orb},k}\right).
$$

The factor $4\pi$ is the conversion from the corpus's spin to the dimensionless $\boldsymbol\Sigma=4\pi\vec S_{\Psi}$, for which $\Sigma_z$ has eigenvalues $\pm1$ and $\boldsymbol\Sigma^{2}=3$. The bracket is then $\hbar_{\mathrm{eff}}\mathbf 1+\boldsymbol\Sigma\cdot\vec L$ with

$$
\hbar_{\mathrm{eff}}=\frac{1}{2\pi},
$$

the effective action constant of the series — the one that makes $[S_{\Psi,i},S_{\Psi,j}]=i\,\frac{1}{2\pi}\epsilon_{ijk}S_{\Psi,k}$ and fixes the spin magnitude $\frac{1}{4\pi}$. Nothing in the definition is new: $\beta$ is a frame operator, and $\vec S_{\Psi}\cdot\vec L$ is the spin–orbit operator the angular-momentum article already uses.

**The eigenvalue is the quantum number.** The bracket is a rotation scalar, so it is diagonal on the coupled basis $v_{l,s_{\mathrm{tot}},s_{\mathrm{tot},z}}$, and its eigenvalue is the spin–orbit display of *Where the Relativistic Case Differs* with $\frac{1}{2\pi}$ added:

$$
\frac{1}{2\pi}+4\pi\sum_{k\in\{x,y,z\}}\tilde S_{\Psi,k}L_{\mathrm{orb},k}=
\begin{cases}
\dfrac{1}{2\pi}+\dfrac{l}{2\pi}=\dfrac{l+1}{2\pi}, & s_{\mathrm{tot}}=l+\tfrac12,\\[10pt]
\dfrac{1}{2\pi}-\dfrac{l+1}{2\pi}=-\dfrac{l}{2\pi}, & s_{\mathrm{tot}}=l-\tfrac12.
\end{cases}
$$

Since $s_{\mathrm{tot}}+\tfrac12$ equals $l+1$ in the first case and $l$ in the second, the two entries are one number in two signs:

$$
\frac{\kappa_{\mathrm{dc}}}{2\pi},\qquad \kappa_{\mathrm{dc}}=\pm\bigl(s_{\mathrm{tot}}+\tfrac12\bigr).
$$

**The label is derived.** The quantum number of the previous section is the eigenvalue, in units of $1/2\pi$, of an element of the Dirac algebra assembled from operators the article already uses. The two rows of the spin–orbit table **are** the two signs of $\kappa_{\mathrm{dc}}$: the table was printed for the centrifugal barrier, and read through $K_{\mathrm{dc}}$ it is the spectrum of the angular label. This is the corpus's accounting pattern applied to one entry that was in the imported column, and it moves that entry to the derived column.

**Why the label survives the dynamics.** An eigenvalue is a good quantum number only if the Hamiltonian preserves its eigenspaces. Three statements, and they are not of one kind. *The mass term.* $[K_{\mathrm{dc}},\beta m]=0$, because $\beta^{2}=\mathbf 1$ and $\beta$ commutes with every rotation scalar, $\vec S_{\Psi}\cdot\vec L$ included: this is one line from the product. *The potential.* $[K_{\mathrm{dc}},V(r)]=0$ for central $V$, because $K_{\mathrm{dc}}$ carries no $r$-dependence and is rotation-invariant: also one line. *The kinetic term.* $[K_{\mathrm{dc}},\tilde2\pi\alpha_u\cdot\tilde p]=0$ is the standard identity of the Dirac operator in spherical coordinates, which writes the angular part of $\tilde2\pi\alpha_u\cdot\tilde p$ as $K_{\mathrm{dc}}$ and leaves the derivative radial. It is a theorem about the Dirac operator and not a consequence of the product of $\mathbb{B}$ alone, and this article records it as such — the one step of the three that is **represented** rather than derived, in the sense of *The Dirac Equation: What the Algebra Supplies and What It Imports*. Its content is that on the eigenspaces of $K_{\mathrm{dc}}$ — the spinor spherical harmonics $\Omega_{\kappa_{\mathrm{dc}},m}$, one spherical harmonic per spin state — the angular derivatives are gone.

**What the reduction then is.** On a $K_{\mathrm{dc}}$ eigenspace the Dirac pair becomes two first-order radial equations, with $\pm\kappa_{\mathrm{dc}}/r$ on the diagonal — one sign in each component, and the two signs are the two rows above — and the energy–mass combination off it. The solution is again a power times a Laguerre polynomial, and the bound-state energies are the Sommerfeld–Dirac formula of the previous section. The non-relativistic article's separation survives; what changes is the angular coefficient, which is now $\kappa_{\mathrm{dc}}$ and not $\ell$, and the difference it makes is the fine structure, now carried by an element rather than by an imported label.

**What remains.** The eigenvalue, the two product-level commutations and the shape of the radial system are derived; the spherical-coordinate identity is represented; the closed-form solve is the standard one and is not repeated. The book's $2\times2$ basis with $u=e_{12}$ and the corpus's polar chart are not matched term by term here — the eigenvalue statement needs none of that matching, and the term-by-term identification belongs to the relativistic article. *The Hydrogen Atom in Biquaternionic Form: The Relativistic Case* therefore has its opening object: it begins from $K_{\mathrm{dc}}$ and the spherical harmonics, not from an imported $\kappa_{\mathrm{dc}}$.

## Where the Relativistic Case Differs

The companion article *The Hydrogen Atom in Biquaternionic Form: The Relativistic Case* would begin from the biquaternion Dirac equation with the Coulomb potential rather than from the Schrödinger equation. Four differences from the present treatment are structural, and each is already visible in the framework's angular-momentum machinery.

**The Hamiltonian ceases to be central.** The relativistic Coulomb problem couples the spin and the orbit, so the total angular momentum $\tilde S_{\Psi,\mathrm{tot},k}=L_{\mathrm{orb},k}+\tilde S_{\Psi,k}$ replaces the separate factors. The spin–orbit operator $\sum_{\imath\in\{x,y,z\}} L_{\mathrm{orb},k}\tilde S_{\Psi,k}$ has the eigenvalues given in the angular-momentum article,

$$
\bigl(\sum_{\imath\in\{x,y,z\}}  L_{\mathrm{orb},k}\tilde S_{\Psi,k}\bigr)_{s_{\mathrm{tot}}=l\pm\frac12} =
\begin{cases} +\frac{l}{8\pi^{2}}, & s_{\mathrm{tot}}=l+\tfrac12,\\[6pt] -\frac{(l+1)}{8\pi^{2}}, & s_{\mathrm{tot}}=l-\tfrac12, \end{cases}
$$

and the relevant basis is the coupled one, $v_{n,l,s_{\mathrm{tot}},s_{\mathrm{tot},z}}$, built with the Clebsch–Gordan coefficients for $\tfrac12\otimes l$.

**The good quantum numbers change.** In the non-relativistic problem the level depends on $n$ alone and $l,l_z,s_z$ are all good. Relativistically the level depends on $n$ and $s_{\mathrm{tot}}$, not on $l$: the $l$-degeneracy at fixed $n$ is lifted, and what survives is a degeneracy between the two $l=s_{\mathrm{tot}}\pm\tfrac12$ states at the same $s_{\mathrm{tot}}$ (with no partner for the extreme $s_{\mathrm{tot}}=n-\tfrac12$).

**The spectrum is the Sommerfeld/Dirac form.** Writing $2\pi\alpha_u=e^{2}/2$ for the fine-structure constant, the exact bound-state energies are

$$
E_{n s_{\mathrm{tot}}} = m\left[1+\frac{(2\pi Z\alpha_u)^2}{\bigl(n-\delta_{s_{\mathrm{tot}}}\bigr)^2}\right]^{-1/2},
\qquad
\delta_{s_{\mathrm{tot}}} = s_{\mathrm{tot}}+\tfrac12-\sqrt{\bigl(s_{\mathrm{tot}}+\tfrac12\bigr)^2-(2\pi Z\alpha_u)^2},
$$

whose expansion in $(2\pi Z\alpha_u)^2$ returns the non-relativistic $E_n$ at leading order and the fine structure

$$
\delta E_{\text{fs}} = -\frac{m(2\pi Z\alpha_u)^4}{2n^3}\left(\frac{1}{s_{\mathrm{tot}}+\tfrac12}-\frac{3}{4n}\right)
$$

at the next order. The Darwin term, the relativistic kinetic correction and the gyromagnetic factor $g=2$ appear in the same expansion, as the framework's Dirac articles and the Foldy–Wouthuysen exercise develop.

**The framework's algebraic content moves to the vector slots.** In the non-relativistic problem the spin is a spectator and the whole Hamiltonian sits in the scalar slot. Relativistically the spin is dynamical, its slot is occupied by part of the Hamiltonian, and the sector structure — the observable/generator split and the coupling $[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i\,\frac{1}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,\mathrm{tot},k}$ — does work that it does not do here. Whether the framework adds anything to the standard Dirac–Coulomb solution beyond that rearrangement is a question for the relativistic article; what it does add at this level is the label, for $\kappa_{\mathrm{dc}}$ is an eigenvalue of $K_{\mathrm{dc}}$ (the preceding section) and the spin–orbit display above is its spectrum. Beyond that, the title is restricted to the non-relativistic case.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the quantisation axis of the state, and the projection read is the magnetic quantum number.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The non-relativistic hydrogen atom in biquaternionic form is the Coulomb problem for a spinor field. The momentum $\tilde p=-i\,\frac{1}{2\pi}\vec\nabla_\Phi$ is Hermitian in $\mathbb{B}_{\Psi}$; its quaternion square is minus the Euclidean square, $\tilde p^{\,2}=-p^{\,2}e_t=\frac{1}{4\pi^{2}}\Delta_\Phi e_t$, so the kinetic energy is $-\tilde p^{\,2}/(2m)=\tilde p\tilde p^{\natural}/(2m)=p^{\,2}/(2m)e_t$. Adding the central scalar potential $-\kappa/r$ gives

$$
H = \left[-\frac{1}{8\pi^{2}m}\Delta_\Phi-\frac{\kappa}{r}\right]e_t = h_t\,e_t \in  \mathbb{B}_{\Psi},
\qquad
-2\pi iH = i\left(\frac{1}{4\pi\nu_m}\Delta_\Phi+\frac{2\pi\kappa}{r}\right)e_t \in  \mathbb{B}_{\Phi} .
$$

The Hamiltonian is central, so the spin is a spectator, the total-angular-momentum coupling is not needed, and the spinor equation reduces componentwise to the standard scalar Schrödinger equation. Separation in the framework's operators, with orbital operators in the scalar slot and spin operators in the vector slots, gives the standard radial equation with the angular coupling $\frac{1}{4\pi^{2}}\,l\,(l+1)$, the standard spectrum

$$
E_n = -\frac{m\,\kappa^{2}}{2\,\frac{1}{4\pi^{2}}\,n^{2}} = -\frac{\kappa}{2a_0n^2},
$$

the standard eigenstates $R_{nl}(r)Y_{l,l_z}(\theta,\theta_{\mathrm{azm}})\xi_{s_z}$, and the degeneracy $2n^2$, of which only the factor of two is algebraic, being the dimension of the state module $\mathbb{B}\tilde Q_{\mathrm{id}}\cong\mathbb{C}^2$ together with $\tilde S_{\Psi}^2=\frac{3}{16\pi^{2}}e_t$.

The framework's contribution is therefore structural, not spectral. It identifies the kinetic term as a biquaternion-norm object, places the observable in $\mathbb{B}_{\Psi}$ and the generator in $\mathbb{B}_{\Phi}$ along $ie_t$, and separates orbital from spin degrees of freedom by slot. It does not supply the bound-state space, which is not a module over the finite-dimensional algebra; it does not supply a position–momentum pair in $\mathbb{B}_{\Psi}$; and it does not account for the $n^2$ degeneracy, whose $SO(4)$ origin remains an open question in the corpus. The spectrum and eigenstates are the standard ones, and no deviation is predicted. The relativistic case, where the spin couples and the degeneracy is lifted, is left to its own article, whose opening object is now in place: $K_{\mathrm{dc}}$, the element whose eigenvalue is $\kappa_{\mathrm{dc}}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_{\imath} \vec e_{\jmath}=\epsilon_{\imath\jmath k}\vec e_{\imath}$ $(\imath\neq\jmath)$ |
| $i$ | Central scalar imaginary, $i^2=-e_t$ |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (material): generators; $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$ |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (informational): observables and states |
| $\mathbb{B}_{H}$ | Real quaternion subspace; $\vec r=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ the material position |
| $\mathbb{B}_{C}$ | Centre, $\operatorname{span}_\mathbb{R}\{e_t,ie_t\}$ |
| $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf{M}_2(i\vec e_{\imath})=\sigma_{\imath}$ | Isomorphism with $M_2(\mathbb{C})$ |
| $\tilde p=-i\,\frac{1}{2\pi}\vec\nabla_\Phi=\sum_{\imath\in\{x,y,z\}}  \vec e_{\imath} p_{\imath}$, $p_{\imath}=-i\,\frac{1}{2\pi}\partial/\partial R_{\imath}$ | Momentum, Hermitian, in $\mathbb{B}_{\Psi}$ |
| $\tilde p^{\,2}=-p^{\,2}e_t$, $\tilde p\tilde p^{\natural}=p^{\,2}e_t$ | Quaternion square and biquaternion norm of the momentum |
| $T=-\tilde p^{\,2}/(2m)$ | Kinetic energy |
| $H=h_t\,e_t$, $h_t=-\frac{1}{8\pi^{2}m}\Delta_\Phi-\frac{\kappa}{r}$ | Coulomb Hamiltonian, central, in $\mathbb{B}_{\Psi}$ |
| $-2\pi i\,H \in \mathbb{B}_{\Phi}$ | Time-translation generator, $H$ read through $i$ |
| $\kappa=Z2\pi\alpha_u$ | Coulomb coupling |
| $\varkappa$ | not used here; the notation conventions reserve it for the Lyapunov and stereographic exponents, so the Coulomb coupling keeps the plain $\kappa$ |
| $K_{\mathrm{dc}}=\beta\bigl(\frac{1}{2\pi}\mathbf 1+4\pi\vec S_{\Psi}\cdot\vec L\bigr)$ | Dirac–Coulomb operator, an element of the operator algebra; $\beta=\mathbf g_0$ |
| $\kappa_{\mathrm{dc}}=\pm(s_{\mathrm{tot}}+\tfrac12)$ | Dirac–Coulomb quantum number, the eigenvalue of $K_{\mathrm{dc}}$ in units of $1/2\pi$ |
| $a_0=\frac{1}{(2\pi)^{2} m\,\kappa}$ | Bohr radius |
| $L_{\mathrm{orb},k} e_t$, $L^2e_t$ | Orbital operators, scalar slot |
| $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$, $\tilde S_{\Psi}^2=\frac{3}{16\pi^{2}}e_t$ | Spin operators, vector slots |
| $\tilde S_{\Psi,\mathrm{tot},k}=L_{\mathrm{orb},k}+\tilde S_{\Psi,k}$ | Total angular momentum (needed only relativistically) |
| $\mathbb{B}\tilde Q_{\mathrm{id}}\cong\mathbb{C}^2$ | State module of spinors $\tilde{Ξ}$ |
| $\tilde Q_{\mathrm{id}}(\pm\vec u)=\tfrac12(e_t\pm i\vec u)$ | Spin eigenstates (idempotents) |
| $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})=2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi)=2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ | Scalar-part reading at normalisation (Born rule) |
| $E_n=-\frac{m\,\kappa^{2}}{2\,\frac{1}{4\pi^{2}}\,n^{2}}$ | Bound-state spectrum, $n=n_r+l+1$ |

## Further Reading

- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the operator treatment of angular momentum and the hydrogen spectrum.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the standard separation of the Coulomb problem and the hydrogen wavefunctions.
- Albert Messiah, *Quantum Mechanics* (Dover, 1999), for the radial equation, the Laguerre functions, and the degeneracy of the Coulomb problem.
- L. D. Landau and E. M. Lifshitz, *Quantum Mechanics: Non-Relativistic Theory* (Pergamon, 1977), for the Coulomb problem and the $SO(4)$ symmetry generated by the Runge–Lenz vector.
- B. L. van der Waerden, *Sources of Quantum Mechanics* (Dover, 1968), for the historical development of the Bohr–Sommerfeld spectrum.
- H. A. Bethe and E. E. Salpeter, *Quantum Mechanics of One- and Two-Electron Atoms* (Springer, 1957), for the hydrogen spectrum and its relativistic corrections.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the relation of biquaternions to $M_2(\mathbb{C})$ and the spinor representation.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric-algebra treatment of the Coulomb problem and the Kepler symmetry.
