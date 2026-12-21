# __Maxwell's Equations in Chiral Media: The Quaternionic Reformulation__

----> <a href="../articles_physics_simplified/maxwells-equations-in-chiral-media-the-quaternionic-reformulation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A **chiral medium** responds to an electric excitation with a magnetic polarisation and to a magnetic excitation with an electric one. This *magnetoelectric* coupling is what makes such a medium **optically active**: the two circular polarisations propagate with different wavenumbers, so the plane of a linearly polarised wave rotates as the wave advances. The effect is not exotic. A multitude of organic molecules, among them the DNA molecule, are chiral at some frequencies, the pupil of the eye is a chiral medium, and chiral materials are now manufactured and used in engineering [Kravchenko and Oviedo 2003].

The companion article *Electromagnetism in Media: The Local Complex Structure at Work* treats a medium through its two ordinary parameters, the permittivity $\epsilon$ and the permeability $\mu$, and leaves the constitutive relations $\vec D=\epsilon\vec E$, $\vec B=\mu\vec H$ untouched. A chiral medium needs a third parameter. This article records the **quaternionic reformulation of the time-harmonic Maxwell system for a chiral medium** given by V. V. Kravchenko and H. Oviedo [2003], and the applications they draw from it: integral representations for the fields, a complete solution of the **extendability problem**, the electromagnetic **energy balance**, and solutions in an **inhomogeneous, slowly changing** (stratified) chiral medium.

The reformulation is a diagonalisation. Two complex quaternionic combinations of the fields are formed, one for each circular polarisation, and each satisfies a **first-order quaternionic equation of Beltrami type** whose constant is one of the two chiral wavenumbers. The value of writing the equations quaternionically rather than as the ordinary vector Beltrami equations $\mathrm{rot}\,Ξ=2\pi\nu_{\Phi,-}Ξ$ and $\mathrm{rot}\,\tilde{Ξ}=-2\pi\nu_{\Phi,+}\tilde{Ξ}$ is that the quaternionic equations carry the whole spatial function theory — the Borel–Pompeiu formula, the Cauchy integral formula and the Plemelj–Sokhotski formulas — and the authors use exactly that theory to obtain the integral representations and the extendability theorem.

**A word on the word.** In this series *chiral* usually names a property of a fermion: the inequivalence of the left- and right-handed components of a spinor, the subject of *Chiral Fermions in the Biquaternion Framework*. Here it names a property of a material medium — an electric–magnetic cross-response. The two senses are unrelated, and the word is disambiguated here once and not again.

$$
D_3=\vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z,
\qquad
D_3^2=-\Delta_\Phi,
\qquad
\Delta_\Phi=\partial^2/\partial R_x^2+\partial^2/\partial R_y^2+\partial^2/\partial R_z^2,
$$

with complex coefficients; it is the operator written $D_3$ in *Quaternion Regular Functions* and it is the spatial part of the four-dimensional biquaternionic gradient $\tilde\nabla_\Phi=e_t\partial/\partial R_t+D_3$. The source writes the quaternion units $i_1,i_2,i_3$ and the operator $D$; the translation to $\vec e_{\imath}$ and $D_3$ is used throughout. The speed of light in the medium is $c=1/\sqrt{\epsilon\mu}$ and the medium wavenumber is $2\pi\nu_{\Phi}=\omega\sqrt{\epsilon\mu}=\omega/c$, as in *Electromagnetism in Media*. Bold letters are three-vectors and the scalar product is $\langle\cdot,\cdot\rangle$.

## Chiral Media and the Drude–Born–Fedorov Relations

The defining feature of a chiral medium is that the electric displacement and the magnetic induction each respond to **both** fields. The constitutive relations used here are the **Drude–Born–Fedorov** relations

$$
\vec D=\epsilon\bigl(\vec E+\beta\,\mathrm{rot}\,\vec E\bigr),
\qquad
\vec B=\mu\bigl(\vec H+\beta\,\mathrm{rot}\,\vec H\bigr),
$$

where $\epsilon$ and $\mu$ are the ordinary permittivity and permeability and $\beta$ is the **chiral parameter** of the medium, the Pasteur parameter. The parameter $\beta$ has the dimension of a length; the combination $\nu_{\Phi}\beta$ that will appear below is dimensionless. Two limiting cases bracket the class: $\beta=0$ is the ordinary isotropic medium of the companion article, and the relations then return $\vec D=\epsilon\vec E$, $\vec B=\mu\vec H$.

Three consequences are worth stating, because they are what a reader who has not met a chiral medium needs.

- **Simultaneous polarisation.** The relations say that an electric excitation polarises the medium magnetically as well as electrically, and conversely. This is the magnetoelectric coupling.
- **Optical activity.** Because the two circular polarisations are affected oppositely — the factor $\beta\,\mathrm{rot}$ is first order in the wave vector and flips sign with the handedness of the polarisation — they acquire different effective wavenumbers. A linearly polarised wave, which is the sum of the two circular ones, therefore has its plane of polarisation rotated along the path. This is circular birefringence, and it is the observable that identifies an optically active medium.
- **A continuity equation.** The field equations imply a conserved charge. In the time-harmonic convention the conservation law is $\mathrm{div}\,\vec j-i\omega\rho=0$, and taking the divergence of the second field equation gives $\mathrm{div}\,\vec{\mathcal E}=-(i/2\pi\nu_{\Phi})\,\mathrm{div}\,\vec j_{\mathrm n}$, while $\mathrm{div}\,\vec E=\rho/\epsilon$ gives $\mathrm{div}\,\vec{\mathcal E}=\rho/\epsilon$. Together,

$$
\mathrm{div}\,\vec{\mathcal E}=-\frac{i}{2\pi\nu_{\Phi}}\,\mathrm{div}\,\vec j_{\mathrm n}=\frac{\rho}{\epsilon},
\qquad
\vec j_{\mathrm n}=Z\,\vec j .
$$

It is this identity that converts the source terms of the reformulation into the compact form $(18)$ below. The paper writes it as $\rho/\sqrt{\epsilon\mu}=-(i/2\pi\nu_{\Phi})\,\mathrm{div}\,\vec j_{\mathrm n}$, that is, it prints $\rho/\sqrt{\epsilon\mu}$ for the scalar $\mathrm{div}\,\vec{\mathcal E}=\rho/\epsilon$; the two differ by the impedance $Z=\sqrt{\mu/\epsilon}$, a normalisation convention in the printed charge that does not enter the reformulation or the sourceless system.

The physical examples — DNA, the pupil of the eye, organic molecules, manufactured chiral metamaterials — fix the meaning of the class. They also warn against a purely formal interpretation: a chiral medium is not an abstract perturbation of an isotropic one but a distinct and experimentally rich class, whose linear response is the one described by the two relations above.

## The Reformulation: Diagonalising the Chiral Maxwell System

### The normalised system

Write the fields in the normalisation of integer dimension

$$
\vec{\mathcal E}=\vec E,
\qquad
\vec{\mathcal H}=Z\,\vec H,
\qquad
\vec j_{\mathrm n}=Z\,\vec j,
$$

in which both halves are electric field strengths of the same dimension and the current slot is a field gradient, one power above them. This balances the electric and magnetic halves in the same way as the field-strength biquaternion $\tilde F=i\vec E-c\vec B$ of *The Field-Strength Biquaternion and Its Invariants*. The source's own §4 normalisation, which puts the square root of the permeability under the electric field and the square root of the permittivity under the magnetic field, differs from this one by a constant factor, and a constant factor does not change $(12)$. Substituting the Drude–Born–Fedorov relations in the time-harmonic Maxwell equations and using $2\pi\nu_{\Phi}=\omega\sqrt{\epsilon\mu}$ gives the chiral system

$$
\mathrm{rot}\,\vec{\mathcal E}=ik_\Phi\bigl(\vec{\mathcal H}+\beta\,\mathrm{rot}\,\vec{\mathcal H}\bigr),
\qquad
\mathrm{rot}\,\vec{\mathcal H}=-ik_\Phi\bigl(\vec{\mathcal E}+\beta\,\mathrm{rot}\,\vec{\mathcal E}\bigr)+\vec j_{\mathrm n} .
\tag{12}
$$

At $\beta=0$ this is the ordinary pair $\mathrm{rot}\,\vec{\mathcal E}=ik_\Phi\vec{\mathcal H}$, $\mathrm{rot}\,\vec{\mathcal H}=-ik_\Phi\vec{\mathcal E}+\vec j_{\mathrm n}$, so the chiral system is the ordinary one with the rotation terms shifted by $\beta\,\mathrm{rot}$.

### The diagonalising combinations

Introduce the two purely vectorial biquaternions

$$
Ξ=\vec{\mathcal E}+i\vec{\mathcal H},
\qquad
\tilde{Ξ}=\vec{\mathcal E}-i\vec{\mathcal H},
\tag{14}
$$

inverse to $\vec{\mathcal E}=\tfrac12(Ξ+\tilde{Ξ})$, $\vec{\mathcal H}=\tfrac12(Ξ-\tilde{Ξ})/i$. For real fields the two are complex conjugates, $\tilde{Ξ}=Ξ^{*}$; they are the *left-* and *right-handed* halves of the field in the sense of circular polarisation, not the values of a spinor of the companion article on chiral fermions. Applying $D_3=\sum_{\imath}\vec e_{\imath}\partial/\partial R_{\imath}$ and using $D_3f=-\mathrm{div}\,\vec f+\mathrm{rot}\,\vec f$ on a pure vector, the cross terms close and the equations $(12)$ become

$$
\Bigl(D_3-2\pi\nu_{\Phi,-}\Bigr)Ξ=\frac{i}{2\pi\nu_{\Phi}}\bigl(2\pi\nu_{\Phi,-}\,\vec j_{\mathrm n}+\mathrm{div}\,\vec j_{\mathrm n}\bigr),
\qquad
\Bigl(D_3+2\pi\nu_{\Phi,+}\Bigr)\tilde{Ξ}=-\frac{i}{2\pi\nu_{\Phi}}\bigl(2\pi\nu_{\Phi,+}\,\vec j_{\mathrm n}-\mathrm{div}\,\vec j_{\mathrm n}\bigr),
\tag{18}
$$

with

$$
\boxed{\;\nu_{\Phi,+}=\frac{\nu_{\Phi}}{1+\nu_{\Phi}\beta},
\qquad
\nu_{\Phi,-}=\frac{\nu_{\Phi}}{1-\nu_{\Phi}\beta}\;}.
\tag{17}
$$

The derivation is a two-line computation. From $(12)$, $\mathrm{rot}\,\vec{\mathcal E}=ik_\Phi\vec{\mathcal H}+ik_\Phi\beta\,\mathrm{rot}\,\vec{\mathcal H}$ and $\mathrm{rot}\,\vec{\mathcal H}=-ik_\Phi\vec{\mathcal E}-ik_\Phi\beta\,\mathrm{rot}\,\vec{\mathcal E}+\vec j_{\mathrm n}$, so

$$
D_3Ξ=-\mathrm{div}\,\vec{\mathcal E}+\mathrm{rot}\,\vec{\mathcal E}+i\,\mathrm{rot}\,\vec{\mathcal H}
=2\pi\nu_{\Phi}Ξ+2\pi\nu_{\Phi}\beta\bigl(\mathrm{rot}\,\vec{\mathcal E}+i\,\mathrm{rot}\,\vec{\mathcal H}\bigr)+i\vec j_{\mathrm n}-\mathrm{div}\,\vec{\mathcal E},
$$

and the bracket is $D_3Ξ+\mathrm{div}\,\vec{\mathcal E}$. Collecting the $D_3Ξ$ terms gives $(D_3-2\pi\nu_{\Phi,-})Ξ=i\vec j_{\mathrm n}/(1-2\pi\nu_{\Phi}\beta)-\mathrm{div}\,\vec{\mathcal E}$, and the continuity identity of the preceding section, $\mathrm{div}\,\vec{\mathcal E}=-(i/2\pi\nu_{\Phi})\,\mathrm{div}\,\vec j_{\mathrm n}$, turns the right-hand side into the first of equations $(18)$. The second follows by the same computation with $i\to-i$, which exchanges $\nu_{\Phi,+}$ and $\nu_{\Phi,-}$ and reverses the signs.

### The sourceless system

In the absence of charges and currents, $\rho=0$ and $\vec j_{\mathrm n}=0$, and $(18)$ reduces to the **diagonal** system

$$
\boxed{\;\bigl(D_3-2\pi\nu_{\Phi,-}\bigr)Ξ=0,
\qquad
\bigl(D_3+2\pi\nu_{\Phi,+}\bigr)\tilde{Ξ}=0\;}.
\tag{20}
$$

Each equation is first order, scalar-shifted, and involves only one of the two combinations. Written in vectors, $(20)$ is the pair of **Beltrami** equations $\mathrm{rot}\,Ξ-2\pi\nu_{\Phi,-}Ξ=0$ and $\mathrm{rot}\,\tilde{Ξ}+2\pi\nu_{\Phi,+}\tilde{Ξ}=0$; purely vectorial solutions of $(D_3+\alpha)\vec f=0$ are the Beltrami fields, also called force-free fields. The reformulation is the procedure the authors call the **Bohren transformation** [Lakhtakia, Varadan and Varadan 1989]. Their point is not the vector form, which is classical, but that the quaternionic form $(20)$ is an equation of a type whose solutions carry a complete function theory, and that the results of the next sections are not reachable within three-dimensional vector calculus.

**A bridge to the field-strength biquaternion.** The combination $Ξ$ is, up to a constant, the object the rest of the series calls the field strength. Let $\vec E,\vec H$ be the physical fields, $\vec{\mathcal E}=\vec E$ and $\vec{\mathcal H}=Z\vec H$ the normalised ones entering $Ξ$, and $\tilde F=i\vec E-c\vec B=i\vec E-Z\vec H$ the field strength of the rest of the series. Then

$$
Ξ=\vec{\mathcal E}+i\vec{\mathcal H}=-i\,\tilde F=i\,\tilde F^{\natural},
$$

the two expressions agreeing because $\tilde F$ is a pure vector and $\tilde F^{\natural}=-\tilde F$ on the vectors. The chiral system is therefore the statement that $Ξ$ obeys a single first-order quaternionic equation with a scalar shift; the companion combination $\tilde{Ξ}$ obeys the shifted equation of the opposite shift. That is the precise sense in which the reformulation is a diagonalisation of the Maxwell operator by a complex structure already present in the algebra.

## Two Wavenumbers and Optical Activity

At $\beta=0$ the two constants $(17)$ coincide, $\nu_{\Phi,+}=\nu_{\Phi,-}=\nu_{\Phi}$, the two equations $(20)$ are the same equation, and the diagonalisation reduces to the ordinary electromagnetic split of the field into its two circularly polarised halves. At $\beta\neq0$ they separate, and the separation is the physics. The three combinations worth recording are

$$
\nu_{\Phi,+}\nu_{\Phi,-}=\frac{\nu_{\Phi}^2}{1-\nu_{\Phi}^2\beta^2},
\qquad
\nu_{\Phi,-}-\nu_{\Phi,+}=\frac{2\nu_{\Phi}^2\beta}{1-\nu_{\Phi}^2\beta^2},
\qquad
\nu_{\Phi,+}+\nu_{\Phi,-}=\frac{2\nu_{\Phi}}{1-\nu_{\Phi}^2\beta^2}.
$$

The difference $\nu_{\Phi,-}-\nu_{\Phi,+}$ is the **optical activity**. A plane wave of either combination has the Beltrami form: an amplitude perpendicular to the wave vector with a circular polarisation. For the two amplitudes $Ξ_0=\tilde{Ξ}_{0}=\vec u_x+i\vec u_y$, with $\vec u_x,\vec u_y,\vec u_\Phi$ a right-handed triad, the combinations

$$
Ξ=Ξ_0\,\exp(\,ik_{\Phi,-}\vec u_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)),
\qquad
\tilde{Ξ}=\tilde{Ξ}_{0}\,\exp(-ik_{\Phi,+}\vec u_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)),
$$

satisfy the two Beltrami equations and reconstruct the fields through $(14)$. They are the two circular polarisations, and they carry the two different wavenumbers. An incident linearly polarised wave is their superposition; over a distance $L$ the phases of the two components differ by $(\nu_{\Phi,-}-\nu_{\Phi,+})L$, and a linear polarisation whose two circular components differ in phase by $\delta$ has its plane rotated by $\delta/2$, so the plane of polarisation has rotated by

$$
\boxed{\;\delta\theta=\tfrac12(2\pi\nu_{\Phi,-}-2\pi\nu_{\Phi,+})L=\frac{4\pi^{2}\nu_{\Phi}^2\beta}{1-4\pi^{2}\nu_{\Phi}^2\beta^2}\,L \;\xrightarrow{\;\beta\ \text{small}\;}\; 4\pi^{2}\nu_{\Phi}^2\beta\,L\;},
$$

the standard law of optical activity. This is the quantity a measurement of the rotation angle determines. It also fixes the domain of the linearised Drude–Born–Fedorov description: the denominators $1-\nu_{\Phi}^2\beta^2$ show that the description is a low-value expansion, valid for $\nu_{\Phi}|\beta|<1$.

## The Quaternionic Analysis Behind the Reformulation

Equations $(20)$ are equations of the form $D_{3\pm\alpha}u=0$ with the scalar shift

$$
D_{3\pm\alpha}=D_3\pm\alpha,
\qquad
\Delta_\Phi+\alpha^2=-(D_3+\alpha)(D_3-\alpha),
$$

the factorisation being the same computation as the four-dimensional $\Box_\Phi$, one dimension lower. The family $D_{3\pm\alpha}$ is the classical **Helmholtz–Dirac** family of Clifford analysis — the splitting, the shifted kernel and the radiation condition are set up in *Clifford Analysis*, and this article only uses them — and its four standard facts, which the authors use and attribute to Kravchenko and Shapiro [1996], are the following.

**The kernel.** With $\mathrm{Sd}_\alpha$ the fundamental solution of the Helmholtz operator, $(\Delta_\Phi+\alpha^2)\mathrm{Sd}_\alpha=\delta$, chosen as

$$
\mathrm{Sd}_\alpha(x)=-\frac{\exp(\,i\alpha|x|)}{4\pi|x|}
\qquad(\operatorname{Im}\alpha\ge 0),
$$

the two distributions

$$
\mathcal V_{\mathrm{vek},\pm\alpha}=-(D_3\mp\alpha)\mathrm{Sd}_\alpha
$$

are fundamental solutions of $D_{3\pm\alpha}$, that is $D_{3\pm\alpha}\mathcal V_{\mathrm{vek},\pm\alpha}=\delta$. The choice $\operatorname{Im}\alpha\ge0$ selects the outgoing kernel. The principal symbol of $\Delta_\Phi+\alpha^2$ is $-\lvert\zeta\rvert^2$, non-zero for $\zeta\neq0$, so the operator is elliptic and the shift by $\alpha$ is a lower-order perturbation; the Helmholtz kernel replaces the classical spatial Cauchy kernel $-(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)/(4\pi\lvert r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\rvert^3)$ of the unshifted $D_3$, which is the three-dimensional analogue of the four-dimensional Cauchy kernel $\bar x/\lvert x\rvert^4$ treated in *Quaternion Regular Functions* and *Biquaternion Regular Functions*.

**The four theorems.** On a bounded domain $\Omega\subset\mathbb{R}^3$ with closed piecewise smooth (Liapunov) boundary $\Gamma$, and with $T_\alpha$, $V_{\mathrm{vek},\alpha}$, $S_\alpha$ the Teodorescu transform, the Cauchy-type operator and the operator of singular integration built from the kernel $\mathcal V_{\mathrm{vek},\alpha}$,

$$
T_\alpha f(x)=\int_\Omega \mathcal V_{\mathrm{vek},\alpha}(x-y)f(y)\,d\Omega_y,
\qquad
V_{\mathrm{vek},\alpha} f(x)=-\int_\Gamma \mathcal V_{\mathrm{vek},\alpha}(x-y)\,\vec u(y)\,f(y)\,d\Gamma_y,
$$

$$
S_\alpha f(x)=-2\int_\Gamma \mathcal V_{\mathrm{vek},\alpha}(x-y)\,\vec u(y)\,f(y)\,d\Gamma_y,
\qquad
P_\alpha=\tfrac12(I+S_\alpha),
\qquad
Q_\alpha=I-P_\alpha,
$$

one has: the **Borel–Pompeiu formula** $V_{\mathrm{vek},\pm\alpha}f+T_{\pm\alpha}D_{3\pm\alpha}f=f$ in $\Omega$; the **Cauchy integral formula** $f=V_{\mathrm{vek},\pm\alpha}f$ in $\Omega$ for $f$ in $\ker D_{3\pm\alpha}$; the **Plemelj–Sokhotski formulas** $\lim_{\Omega\ni x\to y\in\Gamma}V_{\mathrm{vek},\pm\alpha}f(x)=P_{\pm\alpha}f(y)$ and $\lim_{\Omega_{c}\ni x\to y}V_{\mathrm{vek},\pm\alpha}f(x)=-Q_{\pm\alpha}f(y)$; and the **involutiveness** $S_{\pm\alpha}^2f=f$. These are the spatial generalisations of the complex $T$-operator, the Cauchy-type operator and the operator of singular integration, and they are the four tools the applications use.

## Integral Representations and the Extendability Problem

**Integral representations.** Applying the Borel–Pompeiu formula to $Ξ$ and $\tilde{Ξ}$ and returning to the fields through $(14)$ gives an integral representation for the pair $(\vec{\mathcal E},\vec{\mathcal H})$ inside $\Omega$ in terms of the boundary values of $Ξ$ and $\tilde{Ξ}$ and the volume sources. In vectors, the vector parts of the resulting formulas are the **Stratton–Chu formulas** for a chiral medium; the scalar parts are a Gauss-type identity, and are identities when the fields obey $(12)$. Thus the representation reconstructs the fields inside the domain from their values on the boundary — the same role the retarded-potential representation plays in *Exercise: The Retarded Potentials and the Green's Function*, with the outgoing chiral kernel in place of the retarded one. It is equation $(21)$ of the source. The survey states the structural point plainly: in this form the Stratton–Chu formulas *are* a Cauchy integral formula for the electromagnetic field, a convolution with the fundamental solution of the Maxwell operator, and the classical vector form only hides that; the biquaternionic representation makes the meaning transparent. That is the survey's justification for the whole programme, and it is the reason the same kernel is then used as a computational basis rather than merely written down.

**The extendability problem.** The question the authors pose is the boundary-value problem for the chiral system: given two Hölder-continuous vectors $\vec{\mathcal E}_\Gamma,\vec{\mathcal H}_\Gamma$ on the boundary $\Gamma$ of a bounded domain $\Omega$, does there exist a pair $(\vec{\mathcal E},\vec{\mathcal H})$ satisfying the chiral Maxwell equations $(12)$ in $\Omega$ and coinciding with $\vec{\mathcal E}_\Gamma,\vec{\mathcal H}_\Gamma$ on $\Gamma$? Through $(14)$ the problem splits into the two boundary-value problems

$$
D_{3-\jmath_{\Phi,-}}Ξ=0\ \text{in }\Omega,\quad Ξ|_\Gamma=\vec{\mathcal E}_\Gamma+i\vec{\mathcal H}_\Gamma,
\qquad
D_{3+\jmath_{\Phi,+}}\tilde{Ξ}=0\ \text{in }\Omega,\quad \tilde{Ξ}|_\Gamma=\vec{\mathcal E}_\Gamma-i\vec{\mathcal H}_\Gamma,
$$

and each of these has the solvability criterion $Q_\alpha v=T_\alpha g$ on $\Gamma$ for the inhomogeneous problem $D_\alpha f=g$, $f|_\Gamma=v$ (the **Theorem 6** of the paper). Combining the two criteria through $(14)$ gives the authors' **complete solution of the extendability problem**: the pair $(\vec{\mathcal E}_\Gamma,\vec{\mathcal H}_\Gamma)$ extends to a solution of $(12)$ in $\Omega$ if and only if two integral conditions on $\Gamma$ are satisfied, and then the solution is given by the Stratton–Chu representation. The two conditions are exactly the two boundary-value criteria, one for each circular polarisation.

The structural point is in the authors' **Remark 11**. The *vector* parts of the two integral conditions are the classical, and well known, necessary condition that $\vec{\mathcal E}_\Gamma$ and $\vec{\mathcal H}_\Gamma$ be boundary values of the corresponding Stratton–Chu integrals; that condition is *not* sufficient. The extra information that makes it sufficient is carried by the *scalar* parts of the same conditions. In three-dimensional vector calculus it is not easy to see why scalar information should be needed for a vector boundary-value problem; in quaternionic terms it is immediate, because the quaternionic Cauchy formula is a single formula for a four-component object and the scalar and vector parts are its two halves. This is the article's clearest instance of the framework earning its keep: the reformulation does not merely restate a classical problem, it exhibits the part of the boundary data that the vector form hides.

**Unbounded domains.** The same result holds for unbounded $\Omega$ provided the fields satisfy the radiation condition $(1\pm i\,\vec u_x)\cdot f(x)=o(1/|x|)$ at infinity, the dot being the quaternionic product by the element $1\pm i\vec u_x$ of the algebra. In the electromagnetic variables that radiation condition is the **Silver–Müller** condition, so the extendability theorem for the exterior problem is a theorem about the physically admissible outgoing fields. Those two first-order conditions the primary paper attributes to McIntosh and Mitrea and to Kravchenko and Castillo, and it derives from them, through the decomposition of the Helmholtz null-set, the single condition of the **second-order** problem: a solution $u$ of the quaternionic Helmholtz equation $\Delta_\Phi u+\alpha^2u=0$ that is outgoing satisfies

$$
i\alpha\,f(x)+\vec u_x\cdot Df(x)=o\!\left(\frac{1}{|x|}\right),
\qquad |x|\to\infty,
$$

uniformly in direction. Its scalar part is the classical Sommerfeld condition and its vector part is the vector radiation condition of Colton and Kress, so one quaternionic equality carries both, and the two first-order conditions are recovered from it by asking that $u$ lie in one of the two shifted kernels. This is the radiation condition of the ambient space of the boundary-value problem rather than of its two halves.

**The zero divisor inside the radiation condition.** Both forms above are built on the element $1\pm i\vec u_x$, and that element is a zero divisor of the algebra. With $\vec u_x=(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)/|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|$ a unit vector one has $\vec u_x^{2}=-e_t$, hence $(i\vec u_x)^{2}=e_t$ because $i$ is central, and therefore

$$
\langle 1\pm i\vec u_x\rangle_{\natural}=1+i^{2}=0,\qquad
(1+i\vec u_x)(1-i\vec u_x)=0,\qquad
(1+i\vec u_x)^{2}=2\,(1+i\vec u_x).
$$

It is a zero divisor of the **non-pure** kind: the scalar part is $1$, so it is not nilpotent, but $\tilde\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_x),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_x)$ are idempotents with $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ and $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$, so the unit directions carry a sphere of complementary idempotent pairs and $1-i\vec u_x$ is at once a right and a left divisor of $1+i\vec u_x$. This matters for the condition and not only for the algebra: a condition of the form $2\pi\nu_{\Phi}\,f+\vec u_x fk=o(1/|x|)$ invites the step of dividing out the factor to conclude that $f$ itself decays, and that step is undefined when the factor is a zero divisor, so no decay rate follows from the condition alone. The primary paper records exactly this. For a scalar parameter the condition "can be written without the term $\vec u_x/|x|^{2}$", which "apparently gives a faster decay", and the author's verdict is that this is **not** true, "because $1+i\vec u_x$ is a zero divisor". Where the wave vector is itself isotropic — a zero divisor in $\mathbb{C}^{3}$ — the paper therefore adds an **independent** decay hypothesis to the condition, requiring $f=o(1/|x|)$ of the field and $u^{s}=o(1)$ of the scattered field in the scattering problem. The algebra the caveat rests on is in *Introduction to the Four Strata of Regularity and Radiality*, §*The Non-Regular Case: the Origin Together with the Zero Divisors* and *Zero Divisors as a Physical Locus in Biquaternionic Form*; the sphere of idempotents $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ is the one of *The Square Roots of One in the Biquaternion Algebra and The Idempotents of the Biquaternion Algebra*.

The authors state the extendability result as complete under the stated hypotheses — a Liapunov boundary and Hölder data. Read as a statement about the classical chiral boundary-value problem, it is the scattering-theoretic question of Athanasiadis, Martin and Stratis [1999], here solved by quaternionic means.

## A Numerical Method from the Fundamental Solutions

The kernels assembled above are not only a language for the boundary-value problem; they are a computational basis for it. A survey by Khmelnytskaya and Kravchenko reports a method that solves the **exterior** chiral scattering problem by collocation on these very kernels, and reports its measured convergence. It is the one place in the corpus's sources where the biquaternionic apparatus is shown computing rather than describing.

**The problem.** Let $\Gamma$ be the boundary of a perfectly conducting body and $\Omega_{-}$ the exterior domain. Find fields satisfying the time-harmonic chiral system in $\Omega_{-}$, the outgoing radiation condition at infinity (the Silver–Müller condition of the previous section), and the boundary condition

$$
\vec{\mathcal E}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\times\vec u(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)=\vec f(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),
\qquad (r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\in\Gamma ,
$$

with $\vec f$ a prescribed tangential field; this is the source's equation $(14)$. The source writes it for the unnormalised fields of its §3, in which the diagonalising combinations are $\vec\xi=\vec E+i\vec H$ and $\vec{\tilde{Ξ}}_{\mathrm{sp}}=\vec E-i\vec H$ with the same two wavenumbers $\nu_{\Phi,+},\nu_{\Phi,-}$; the normalised fields $\vec{\mathcal E},\vec{\mathcal H}$ of this article are used below, and the two conventions describe the same equations.

**The basis.** The approximation space is spanned by the fundamental solutions of the two shifted operators, evaluated at source points placed on an auxiliary surface. For the exterior problem the sources lie on a closed surface $\Gamma_{-}$ enclosed by $\Gamma$, the points $\{y_{j,-}\}$ being dense on it, and the two families are

$$
\mathcal{V}_{\mathrm{vek},\jmath_{\Phi,+},j}=\mathcal{V}_{\mathrm{vek},\jmath_{\Phi,+}}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-y_{j,-}),
\qquad
\mathcal{V}_{\mathrm{vek},-\jmath_{\Phi,-},j}=\mathcal{V}_{\mathrm{vek},-\jmath_{\Phi,-}}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-y_{j,-}),
$$

the source's systems $(11)$; for the interior problem the sources lie on a surface $\Gamma_{+}$ enclosing the scatterer and the same construction uses $(10)$. That a dense set of sources suffices is the content of the source's two **completeness theorems** (Theorems 5 and 6): for boundary data in $H^s(\Gamma)$, $s>1$, that are extendable into the relevant domain, and provided $\nu_{\Phi}^{+2},\nu_{\Phi}^{-2}$ are not Dirichlet eigenvalues of the auxiliary domain, the data are approximated to arbitrary precision in $H^{s-1}(\Gamma)$ by right-linear combinations

$$
\vec{\mathcal E}_{\Gamma,N}=\tfrac12\Bigl(\sum_{j=1}^{N}\mathcal{V}_{\mathrm{vek},\jmath_{\Phi,+},j}\,a_j+\sum_{j=1}^{N}\mathcal{V}_{\mathrm{vek},-\jmath_{\Phi,-},j}\,b_j\Bigr),
\qquad
\vec{\mathcal H}_{\Gamma,N}=\tfrac{1}{2i}\Bigl(\sum_{j=1}^{N}\mathcal{V}_{\mathrm{vek},\jmath_{\Phi,+},j}\,a_j-\sum_{j=1}^{N}\mathcal{V}_{\mathrm{vek},-\jmath_{\Phi,-},j}\,b_j\Bigr),
$$

with $a_j,b_j\in\mathbb B$ constant. The completeness theorem is the extension to the exterior problem of the extendability characterisation of the previous section: the same operators $P_\alpha,Q_\alpha$ that decide whether data extend also decide whether the basis can represent them.

**The collocation scheme.** Two properties of the basis fix the algebra of the method. First, a $\mathcal V_{\mathrm{vek},\pm\alpha}$ is a **full** biquaternion, not a vector: it has scalar part $\pm\alpha\,\mathrm{Sd}_\alpha$ and vector part $-\mathrm{grad}\,\mathrm{Sd}_\alpha$. A right-linear combination of them with generic coefficients is therefore not purely vectorial, whereas the fields are; the source's **Remark 7** adds the two scalar-part conditions

$$
\mathrm{Sc}\Bigl(\sum_{j}\mathcal{V}_{\mathrm{vek},\jmath_{\Phi,+},j}\,a_j+\sum_{j}\mathcal{V}_{\mathrm{vek},-\jmath_{\Phi,-},j}\,b_j\Bigr)=0,
\qquad
\mathrm{Sc}\Bigl(\sum_{j}\mathcal{V}_{\mathrm{vek},\jmath_{\Phi,+},j}\,a_j-\sum_{j}\mathcal{V}_{\mathrm{vek},-\jmath_{\Phi,-},j}\,b_j\Bigr)=0
$$

as two further equations at each collocation point. Second, the unknowns are the $2N$ biquaternions $a_j,b_j$, that is $8N$ complex numbers; each collocation point supplies the two complex tangential components of the boundary condition plus the two scalar conditions, four complex equations in all, so $2N$ points close the system, which is linear in the coefficients. Collocating the boundary condition rather than the field is justified by a stability estimate of the source: the field in any closed interior subset $\Omega_{-,r}$ of $\Omega_{-}$ is controlled by the boundary residual,

$$
\|\vec{\mathcal E}\|_{\infty,\Omega_{-,r}}+\|\vec{\mathcal H}\|_{\infty,\Omega_{-,r}}
\le C\,\|\vec u\times\vec{\mathcal E}\|_{L^2(\Gamma)} .
$$

**The impedance variant.** The survey notes that the same basis serves other boundary-value problems of the Maxwell system, notably the **impedance** problem, whose boundary condition $\vec E\times\vec u-Z_{\mathrm s}\,[(\vec H\times\vec u)\times\vec u]=\vec f$ (the survey's $Z_{\mathrm s}$ is written $\zeta$) replaces the perfect-conductor condition $\vec{\mathcal E}\times\vec u=\vec f$ of the problem above. It changes only the coefficient matrix of the collocation system, not the basis or the counting argument. The bracket is the tangential part of $\vec H$ up to sign, $[(\vec H\times\vec u)\times\vec u]=(\vec H\cdot\vec u)\vec u-\vec H$, and it is tangential to $\Gamma$ for any $\vec H$, so the added term is invisible to the normal component of the condition and $Z_{\mathrm s}=0$ returns the perfect-conductor case; that is why the modification is a coefficient change and nothing else.

**The reported test.** The method is tested against an exact solution: the field of a magnetic dipole, $\vec{\mathcal E}_m=\mathrm{rot}(\vec c\,\mathrm{Sd}_\alpha)$ and $\vec{\mathcal H}_m=-\mathrm{rot}\,\vec{\mathcal E}_m/(i\alpha)$ with $\vec c$ constant, which satisfies the achiral ($\beta=0$) system and the radiation condition exactly, scattered by an ellipsoid with semi-axes $a=5,b=3,c=2$, the auxiliary surface being the concentric ellipsoid scaled by $0.15$ and the error measured on the concentric ellipsoid scaled by $5$. For $\alpha=1+0.3i$ the source's table is

| $N$ | error in $\vec{\mathcal E}$ | error in $\vec{\mathcal H}$ |
|---|---|---|
| 10 | $0.441\times10^{-3}$ | $0.332\times10^{-3}$ |
| 15 | $0.693\times10^{-5}$ | $0.713\times10^{-5}$ |
| 20 | $0.162\times10^{-5}$ | $0.186\times10^{-5}$ |
| 25 | $0.245\times10^{-6}$ | $0.248\times10^{-6}$ |
| 30 | $0.113\times10^{-6}$ | $0.171\times10^{-6}$ |
| 35 | $0.522\times10^{-7}$ | $0.409\times10^{-7}$ |

**Why this basis rather than a matrix one.** The survey states three advantages of a *vector* fundamental solution over the usual matrix fundamental solutions of the Maxwell system: it has four components rather than sixteen; it carries the physical meaning of the field of a point source; and its singularity is of lower order. Those three properties are what keep the collocation system small and its conditioning tolerable, and the table above is the evidence the survey offers for the method working.

**Provenance.** The method skeleton, the completeness theorems, the scalar-part conditions and the counting argument are not only the survey's: they are the contents of K. V. Khmelnytskaya, V. V. Kravchenko and V. S. Rabinovich, "Quaternionic fundamental solutions for the numerical analysis of electromagnetic scattering problems", *Zeitschrift für Analysis und ihre Anwendungen* **22** (2003) 147–166, whose preprint is arXiv:math-ph/0206013, and the survey cites that paper as its reference [23] for exactly these statements. The corpus now records them from the primary paper. In its numbering the criterion is **Theorem 24**, and the two approximation theorems are **Theorem 25** for the exterior problem and **Theorem 26** for the interior one; the survey's Theorems 5 and 6 are these two. The table above is the survey's, from its own test; the primary paper reports a test of its own on a different target, recorded below. The convergence figures are quoted and not reproduced — the corpus does not run the scattering computation — and nothing else in the corpus depends on them.

**The completeness, and the classical route it rests on.** The survey states the completeness theorems; the primary paper proves them, and the proof shows what the method stands on. It begins from a theorem of **Kupradze** [1967]: for a closed surface $\Gamma$ of class $C^2$, the system $\{\mathrm{Sd}_\alpha(x-y_n)\}$ of Helmholtz fundamental solutions whose sources are dense on a surface is complete in $L^2(\Gamma)$, and, provided $\alpha^2$ is not a Dirichlet eigenvalue of the enclosed domain, the same holds for the sources on an interior surface. That is the classical foundation of the method of fundamental solutions in the scalar case. The contribution of the primary paper is to replace $L^2(\Gamma)$ by the Sobolev scale $H^s(\Gamma)$ that the boundary-value problem actually uses, in three steps: completeness of the same scalar system in $L^2(\Omega)\cap\ker(\Delta_\Phi+\alpha^2)$; then in $H^s(\Omega)\cap\ker(\Delta_\Phi+\alpha^2)$; and then in $H^s(\Gamma)$, the boundary being the trace space of those solutions. The step from the domain to the boundary is carried by the decomposition of the Helmholtz null-set into the two shifted kernels — the proposition recorded in *Biquaternion Regular Functions*, there written with the opposite sign convention — together with two operators, the extension $\Lambda$ of the Dirichlet problem and the trace $\gamma$. The composite boundary operators $\tilde Q_{\pm\alpha}=Q_{\pm\alpha}\gamma\Pi_{\pm\alpha}\Lambda$ satisfy $u=\tilde Q_\alpha u+\tilde Q_{-\alpha}u$ for every $u\in H^s(\Gamma)$ with $s>1$, and coincide with $Q_{\pm\alpha}$ on the range of $Q_{\pm\alpha}$, so a boundary function already in $\operatorname{im}Q_\alpha(H^s(\Gamma))$ is represented by the $\alpha$-hyperholomorphic kernels alone and the $-\alpha$ part drops out; the completeness of the systems $\{\mathcal{V}_{\mathrm{vek},3\pm\alpha}(x-y_n)\}$ in $\operatorname{im}Q_{\pm\alpha}(H^s(\Gamma))$, in the norm of $H^{s-1}(\Gamma)$, follows from the completeness of the scalar system. The lift from the scalar system to the quaternionic kernels uses nothing beyond the decomposition: the approximants are $\frac{1}{2\alpha}\sum_n\mathcal{V}_{\mathrm{vek},3\alpha,n}a_n$, so the complete system of "quaternionic fundamental solutions" **is** the system of shifted Cauchy kernels evaluated at the source points. The kernels of the integral representations and the basis of the numerical method are the same functions, and the method is the integral theory used at the points where the kernel is already known.

**The obstruction the primary paper names.** For the unshifted case $\alpha=0$ the analogous completeness is not new: it is in Gürlebeck and Sprößig [1997, p. 284], for harmonic functions. What the primary paper records about it is a statement about the algebra rather than about the method, and it is the remark of the paper most worth carrying. That classical proof does not transfer to complex-quaternion-valued functions, because it requires an $L^2$ space "which would correspond to the complex quaternionic multiplication" — an inner product on the algebra under which the multiplication is well behaved — and there is none, the algebra's own norm $\langle a\rangle_{\natural}=\sum_{\imath} a_{\imath}^2$ being isotropic. The remedy the paper takes is to run the $L^2$ argument where an inner product does exist, on the scalar Helmholtz operator with its ordinary $L^2(\Omega;\mathbb C)$ pairing, and to bring the quaternionic multiplication in afterwards through the algebraic decomposition, so that it never has to be positive definite. The corpus's account of the absent positivity is in *Introduction to the Four Strata of Regularity and Radiality*, §*The Non-Regular Case: the Origin Together with the Zero Divisors* and *Zero Divisors as a Physical Locus in Biquaternionic Form*; the remark is the first concrete cost of it recorded in this literature — a classical proof that works for real harmonic functions and fails for complex-quaternionic ones for want of an inner product, not for want of an argument.

**The primary paper's own test.** The same method is reported on a different target. The scatterer is a **unit sphere**, the exact solution is again the magnetic dipole field, the auxiliary surface is the concentric sphere of radius $0.15$, the error is measured on the concentric sphere of radius $5$, and the value is switched off, $\beta=0$, so that $\nu_{\Phi,+}=\nu_{\Phi,-}$; the wave number of the run is not stated with the table. The table is

| $N$ | error in $\vec{\mathcal E}$ | error in $\vec{\mathcal H}$ |
|---|---|---|
| 3 | $0.802\times10^{-2}$ | $0.756\times10^{-2}$ |
| 5 | $0.346\times10^{-2}$ | $0.250\times10^{-2}$ |
| 10 | $0.334\times10^{-3}$ | $0.299\times10^{-3}$ |
| 15 | $0.137\times10^{-3}$ | $0.132\times10^{-3}$ |
| 20 | $0.128\times10^{-4}$ | $0.166\times10^{-4}$ |
| 25 | $0.187\times10^{-4}$ | $0.149\times10^{-4}$ |
| 30 | $0.465\times10^{-5}$ | $0.588\times10^{-5}$ |
| 35 | $0.278\times10^{-6}$ | $0.398\times10^{-6}$ |

The range extends below the survey's, from $N=3$, and the errors fall by four orders of magnitude across it. Unlike the survey's table it is **not monotone**: at $N=25$ both components are larger than at $N=20$, before falling again at $N=30$. The table is recorded as reported. The two runs are different computations of the same method — a sphere against the survey's ellipsoid, and a run of the earlier period, "on a PC Pentium 3" against the survey's "Pentium 4" — so the two tables are two pieces of evidence for the method rather than two measurements of one thing.

## Electromagnetic Energy Balance in a Chiral Medium

The quaternionic Stokes theorem, Theorem 1 of the paper's preliminaries, gives the **energy balance**. It is a corollary, not a separate computation: the balance equation follows from the Stokes identity applied to the pair $\vec{\mathcal E},\vec{\mathcal H}^*$, using the two differential identities that the chiral system implies,

$$
D_3\vec{\mathcal E}=-\rho_{\mathrm n}+\frac{4\pi^{2}\nu_{\Phi}^2\beta\,\vec{\mathcal E}+2\pi i\nu_{\Phi}\,\vec{\mathcal H}+2\pi i\nu_{\Phi}\beta\,\vec j_{\mathrm n}}{1-4\pi^{2}\nu_{\Phi}^2\beta^2},
\qquad
D_3\vec{\mathcal H}^*=\frac{2\pi i\nu_{\Phi}^*\vec{\mathcal E}^*+2\pi\nu_{\Phi}^{*2}\beta^*\vec{\mathcal H}^*+\vec j_{\mathrm n}^*}{1-2\pi\nu_{\Phi}^{*2}\beta^{*2}},
\tag{26,27}
$$

which are the chiral generalisations of the ordinary relations $D_3\vec E=\mathrm{rot}\,\vec E$, $D_3\vec H=\mathrm{rot}\,\vec H$ of the sourceless case, the scalar term $-\rho_{\mathrm n}$ of the first identity being the paper's symbol for $-\mathrm{div}\,\vec{\mathcal E}$ as fixed above. The scalar part of the Stokes identity is the energy balance

$$
-\int_\Gamma\bigl\langle[\vec{\mathcal E}\times\vec{\mathcal H}^{*}],\vec u\bigr\rangle\,d\Gamma
=\int_\Omega\frac{2\pi i\nu_{\Phi}^*}{1-2\pi\nu_{\Phi}^{*2}\beta^{*2}}\bigl\langle\vec{\mathcal E},\vec{\mathcal E}^{*}\bigr\rangle\,dx
-\int_\Omega\frac{2\pi i\nu_{\Phi}}{1-4\pi^{2}\nu_{\Phi}^2\beta^2}\bigl\langle\vec{\mathcal H},\vec{\mathcal H}^{*}\bigr\rangle\,dx
+\int_\Omega\frac{1}{1-2\pi\nu_{\Phi}^{*2}\beta^{*2}}\bigl\langle\vec{\mathcal E},\vec j_{\mathrm n}^{*}\bigr\rangle\,dx
-\int_\Omega\frac{2\pi i\nu_{\Phi}\beta}{1-4\pi^{2}\nu_{\Phi}^2\beta^2}\bigl\langle\vec{\mathcal H}^{*},\vec j_{\mathrm n}\bigr\rangle\,dx .
\tag{24}
$$

The left-hand side is the flux of the complex Poynting vector through the boundary, written in the quaternionic pairing $\langle[\vec{\mathcal E}\times\vec{\mathcal H}^{*}],\vec u\rangle$; the right-hand side is the stored and dissipated energy of the two circular polarisations, weighted by the chiral denominators $1-\nu_{\Phi}^2\beta^2$ and its conjugate $1-\nu_{\Phi}^{*2}\beta^{*2}$. Those weights are the effect of the coupling: the two polarisations do not enter the balance symmetrically. The **vector part** of the same Stokes identity is a further identity of the field, equation $(25)$ of the source, a vector equality the authors call useful in the same way. The two differential identities $(26,27)$ are the load-bearing step, and they are what makes the balance a corollary of Stokes rather than an independent derivation.

## Inhomogeneous and Stratified Chiral Media

The last application relaxes the homogeneity. Now all three medium characteristics are continuously differentiable functions of position, $\epsilon=\epsilon(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, $\mu=\mu(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, $\beta=\beta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, and the chiral system becomes

$$
\mathrm{rot}\,\vec{\mathcal H}=-i\omega\epsilon(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\bigl(\vec{\mathcal E}+\beta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\,\mathrm{rot}\,\vec{\mathcal E}\bigr)+\vec j_{\mathrm n},
\qquad
\mathrm{rot}\,\vec{\mathcal E}=i\omega\mu(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\bigl(\vec{\mathcal H}+\beta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\,\mathrm{rot}\,\vec{\mathcal H}\bigr),
\tag{29}
$$

with the normalisation now applied locally, $\vec{\mathcal E}=\vec E/c$, $\vec{\mathcal H}=Z\vec H/c$ — the source's §7 normalisation, which differs from the §4 normalisation used above by the common factor $1/c$. The reformulation of the preceding sections does not survive unchanged, because the medium parameters no longer commute with the derivatives; but there is a regime in which it does.

**Slowly changing media.** Put $\epsilon_{\mathrm{gr}}=\tfrac12\,\mathrm{grad}\ln\epsilon$ and $\mu_{\mathrm{gr}}=\tfrac12\,\mathrm{grad}\ln\mu$ — the logarithmic gradients of the two medium constants, which is what the source's half powers amount to; these are the dimensionless vectors of §7, and $\epsilon_{\mathrm{gr}}/\nu_{\Phi}$, $\mu_{\mathrm{gr}}/\nu_{\Phi}$ are dimensionless too. In equation $(31)$ of the source the medium variation enters only through the multiplication operators $M_{\epsilon_{\mathrm{gr}}/\jmath_{\Phi}}$ and $M_{\imath_{\mathrm{gr}}/\jmath_{\Phi}}$. If $|\epsilon_{\mathrm{gr}}|,|\mu_{\mathrm{gr}}|\ll|\nu_{\Phi}|$ those two terms are negligible, and the diagonalisation survives: the two combinations

$$
Ξ=\vec{\mathcal E}+i\vec{\mathcal H},
\qquad
\tilde{Ξ}=\vec{\mathcal E}-i\vec{\mathcal H}
\tag{30}
$$

satisfy, to leading order,

$$
\bigl(D_3-2\pi\nu_{\Phi,-}\bigr)Ξ=0,
\qquad
\bigl(D_3+2\pi\nu_{\Phi,+}\bigr)\tilde{Ξ}=0,
\tag{32}
$$

the same pair as the homogeneous problem $(20)$. The slowly changing chiral medium is therefore solvable by the same equations and the same kernel as the homogeneous one; only the normalisation of the fields has followed the medium. This is the geometric-optics regime of the medium, and the point of contact with the WKB material of the series.

**The device for variable coefficients.** The paper solves the variable-coefficient equation $(D_3+\alpha(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z))u=0$, with $\alpha$ a scalar function, by a **zero-divisor** device. Let $\xi$ be a solution of the eikonal equation $(\vec\nabla_\Phi\xi)^2=\alpha^2$, and put $\digamma_{\mathrm{map}}=\exp(\xi)$. Then

$$
D_3+\alpha=\digamma_{\mathrm{map}}\bigl(D_3+\tilde Q_+\bigr)\digamma_{\mathrm{map}}^{-1},
\qquad
\tilde Q_\pm=\alpha\pm\nabla\xi,
\qquad
\tilde Q_+\tilde Q_-=0,
$$

the last being the zero-divisor identity $\alpha^2-(\vec\nabla_\Phi\xi)^2=0$ read in the algebra. Because $\tilde Q_+$ is a zero divisor, the shifted operator admits a factorisation, and solutions are built from $\digamma_{\mathrm{map}}$ and functions in the kernel of $D_3$. For a **stratified** medium, $\alpha=\alpha(x_1)$ depending on one coordinate only, the two solutions of the eikonal equation are $\xi=\pm i\Theta$ with $\partial\Theta/\partial x_1=\alpha$ and the accumulated shift $\Theta=\theta_{\mathrm{shf}}+i\kappa_{\mathrm{dmp}}$, where $\theta_{\mathrm{shf}}=\operatorname{Re}\Theta$ and $\kappa_{\mathrm{dmp}}=\operatorname{Im}\Theta$ are real because they are the real and the imaginary part of $\Theta$, and the corresponding solutions of $(D_3+\alpha(x_1))u=0$ are

$$
u_x(x)=\exp(i\theta_{\mathrm{shf}})\,e^{-\kappa_{\mathrm{dmp}}}\Bigl[H_1(x_2,x_3)(1-i\vec e_x)A_1+H_2(x_2,x_3)\vec e_y(1+i\vec e_x)A_2\Bigr],
\tag{43}
$$

$$
u_y(x)=\exp(-i\Theta(x_1))\Bigl[G_1(x_2,x_3)(1+i\vec e_x)B_1+G_2(x_2,x_3)\vec e_y(1-i\vec e_x)B_2\Bigr],
\tag{44}
$$

where $H_1,H_2,G_1,G_2$ are analytic functions of the complex variable $z=x_3+\vec e_xx_2$ — that is, for a representative $h=h_0\,e_t+h_1\,\vec e_x$, the parts satisfy the Cauchy–Riemann conditions $\partial/\partial R_yh_0+\partial/\partial R_zh_1=0$, $\partial/\partial R_zh_0-\partial/\partial R_yh_1=0$ — and $A_i,B_i$ are arbitrary constant biquaternions. The exponential $\exp(i\Theta)$ carries the phase accumulated along the stratification, and the analytic functions carry the transverse structure. Feeding them into the reconstruction $(14)$ gives explicit solutions of the chiral system for a stratified chiral medium; the case of general slowly changing $\epsilon,\mu,\beta$ is approximated by this one. The shift carried by each exponential is fixed below.

**A sign bookkeeping point.** Proposition 14 records that $(43,44)$ solve $(D_3+\alpha(x_1))u=0$ with $\Theta$ an antiderivative of $\alpha$. The source then states the reduced system as $(32)$ and gives the solutions of it as $(46,47)$, with $\mathrm{Sd}_1,\mathrm{Sd}_2$ antiderivatives of $\nu_{\Phi,+},\nu_{\Phi,-}$ respectively (equation $(45)$; the field formula following Proposition 15 uses the exponent $\exp(\,i\int \nu_{\Phi,-})$). Recomputation on the printed forms shows that the two statements are related by one global sign: the printed $(46,47)$ with $\partial\mathrm{Sd}_2/\partial x_1=2\pi\nu_{\Phi,-}$, $\partial\mathrm{Sd}_1/\partial x_1=2\pi\nu_{\Phi,+}$ satisfy $(D_3+2\pi\nu_{\Phi,-})Ξ=0$ and $(D_3-2\pi\nu_{\Phi,+})\tilde{Ξ}=0$, whereas $(32)$ reads $(D_3-2\pi\nu_{\Phi,-})Ξ=0$ and $(D_3+2\pi\nu_{\Phi,+})\tilde{Ξ}=0$. The two agree if $\mathrm{Sd}_1,\mathrm{Sd}_2$ are read as antiderivatives of $-\nu_{\Phi,+},-\nu_{\Phi,-}$, equivalently if the signs of the two exponentials are exchanged. The verified assignment, valid for a constant or a variable $\alpha(x_1)$, is the one recorded here: the exponential $\exp(\,i\Theta)$ on the first term accompanies the operator $D_3+\alpha$ whose shift is the derivative of $\Theta$. The pairing rule behind that assignment is the pair of eigenvalue identities

$$
\vec e_x(1-i\vec e_x)=+i(1-i\vec e_x),
\qquad
\vec e_x(1+i\vec e_x)=-i(1+i\vec e_x),
$$

which fix, for each idempotent factor, whether $\exp(\,i\Theta)$ or $\exp(-i\Theta)$ belongs to the kernel of $D_3+\partial\Theta/\partial x_1$. The discrepancy is a sign convention in one line of the source and does not affect the existence or the form of the solutions.

**The one equation behind six systems.** The equations of this section are instances of a single first-order problem, and it is worth recording the list, because the systems otherwise live in four different parts of the menu. Each of the following reduces to

$$
D_3f+f\vec\alpha = 0,
\qquad
D_3 = \vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z,
\qquad
\vec\alpha = 2\pi\nu_{\Phi,+}\vec e_x+2\pi\nu_{\Phi,-}\vec e_y+\alpha_3\vec e_z ,
\tag{45}
$$

with the coefficient on the right: the Dirac equation with a **scalar** potential, with an **electric** potential, and with a **pseudoscalar** potential; the **force-free magnetic fields** of magnetohydrodynamics, $\mathrm{div}\,\vec B = 0$ and $\mathrm{rot}\,\vec B = \digamma_{\mathrm{blt}}\vec B$ with a non-constant scalar factor $\digamma_{\mathrm{blt}}$, which is $(D_3-\digamma_{\mathrm{blt}})\vec B = 0$ and hence a Beltrami field — the same form as the Beltrami pair $(20)$ above, with $\digamma_{\mathrm{blt}}$ in the place of the chiral wavenumber; the **Maxwell system of a slowly changing medium**, that is the pair $(32)$; and the **static Maxwell system**. The Dirac members carry the potentials and the dictionary in *The Free Dirac Equation in Biquaternionic Form*; the force-free member is the magnetofluid interpretation of the equations of this section, and the slowly changing member is $(32)$ itself. The source of the list is Kravchenko and Kravchenko (2003), who also observe that of the remarkable subspaces, only the static Maxwell member forces $\vec\alpha$ to be a **gradient** — for it the permittivity must factorise, $\varepsilon = \varepsilon_1(x_1)\varepsilon_2(x_2)\varepsilon_3(x_3)$ with $\alpha_{\imath} = \partial/\partial R_{\imath}\,\varepsilon_{\imath}/(2\varepsilon_{\imath})$ — while in the other five the coefficient is a general vector-valued function. That distinction is what the corpus's Riccati material covers, and what it does not: the equation with a vectorial coefficient is reduced to *four* scalar Schrödinger equations, not one, and the reduction, its four potentials and its exact Jacobian condition are in *Quaternion Regular Functions*.

## What Is Not Claimed

The reformulation and the diagonalisation $(18)$–$(20)$ are recomputed and exact. The energy balance $(24)$ is the authors' identity; the two differential identities $(26,27)$ on which it rests are recomputed and exact, and the boundary-integral identity itself is recorded as attributed rather than re-derived. The extendability theorem is recorded as the authors' result under its stated hypotheses — a Liapunov boundary and Hölder data — and the interpretation of the two integral conditions as the classical Stratton–Chu condition plus a quaternionic scalar completion is the authors' Remark 11. The numerical method of the section *A Numerical Method from the Fundamental Solutions* is recorded from the primary paper, together with its completeness theorems, its collocation scheme and the classical Kupradze theorem they rest on: the completeness proof is summarised here and not reproduced, and the two convergence tables are quoted as their own reported data — the survey's ellipsoid run and the primary paper's sphere run. Neither computation is repeated.

Two restrictions bound the scope. The activity parameter is taken real and the medium lossless; the absorbing case, in which $\beta$ is complex and the two circular polarisations are absorbed differently — circular dichroism — is not treated, in parallel with the absorbing case declined in *Electromagnetism in Media*. And the explicit solutions $(43,44)$ are one-dimensional in the medium variation: $\alpha$ depends on the single coordinate $x_1$, so the construction describes a stratified rather than a fully inhomogeneous medium, the general slowly changing case being reached only to leading order.

## Checks

1. **The constitutive relations.** $\vec D=\epsilon(\vec E+\beta\,\mathrm{rot}\,\vec E)$ and $\vec B=\mu(\vec H+\beta\,\mathrm{rot}\,\vec H)$; at $\beta=0$ they return $\vec D=\epsilon\vec E$, $\vec B=\mu\vec H$.
2. **The chiral system.** $\mathrm{rot}\,\vec{\mathcal E}=ik_\Phi(\vec{\mathcal H}+\beta\,\mathrm{rot}\,\vec{\mathcal H})$ and $\mathrm{rot}\,\vec{\mathcal H}=-ik_\Phi(\vec{\mathcal E}+\beta\,\mathrm{rot}\,\vec{\mathcal E})+\vec j_{\mathrm n}$; at $\beta=0$ this is the ordinary pair $\mathrm{rot}\,\vec{\mathcal E}=ik_\Phi\vec{\mathcal H}$, $\mathrm{rot}\,\vec{\mathcal H}=-ik_\Phi\vec{\mathcal E}+\vec j_{\mathrm n}$.
3. **The two combinations.** $Ξ=\vec{\mathcal E}+i\vec{\mathcal H}$ and $\tilde{Ξ}=\vec{\mathcal E}-i\vec{\mathcal H}$ invert to $\vec{\mathcal E}=\tfrac12(Ξ+\tilde{Ξ})$, $\vec{\mathcal H}=\tfrac12(Ξ-\tilde{Ξ})/i$.
4. **The wavenumbers.** $\nu_{\Phi,+}=\nu_{\Phi}/(1+\nu_{\Phi}\beta)$, $\nu_{\Phi,-}=\nu_{\Phi}/(1-\nu_{\Phi}\beta)$; at $\beta=0$ both equal $\nu_{\Phi}$ and $(20)$ reduces to one equation.
5. **The three combinations.** With $x=\nu_{\Phi}\beta$, $\nu_{\Phi,+}\nu_{\Phi,-}=\nu_{\Phi}^2/(1-x^2)$, $\nu_{\Phi,-}-\nu_{\Phi,+}=\nu_{\Phi}(1/(1-x)-1/(1+x))=2\nu_{\Phi}^2\beta/(1-x^2)$, $\nu_{\Phi,+}+\nu_{\Phi,-}=\nu_{\Phi}(1/(1-x)+1/(1+x))=2\nu_{\Phi}/(1-x^2)$.
6. **The rotation angle.** The plane of polarisation rotates by half the wavenumber difference per unit length, $\tfrac12(\nu_{\Phi,-}-\nu_{\Phi,+})=\nu_{\Phi}^2\beta/(1-\nu_{\Phi}^2\beta^2)$, the summary's "half of it per unit length".
7. **The diagonal system.** $(D_3-2\pi\nu_{\Phi,-})Ξ=0$, $(D_3+2\pi\nu_{\Phi,+})\tilde{Ξ}=0$; in vectors these are the Beltrami pair $\mathrm{rot}\,Ξ-2\pi\nu_{\Phi,-}Ξ=0$, $\mathrm{rot}\,\tilde{Ξ}+2\pi\nu_{\Phi,+}\tilde{Ξ}=0$.
8. **The field-strength bridge.** $\tilde F=i\vec E-c\vec B=i\vec E-Z\vec H=i(\vec E+i\vec H)=iΞ$, so $Ξ=-i\tilde F=i\tilde F^{\natural}$ because $\tilde F^{\natural}=-\tilde F$ on pure vectors.
9. **The factorisation.** $\Delta_\Phi+\alpha^2=-(D_3+\alpha)(D_3-\alpha)$, the four-dimensional $\Box_\Phi$ one dimension down, with $D_{3\pm\alpha}=D_3\pm\alpha$.
10. **The Helmholtz kernel.** $\mathrm{Sd}_\alpha(x)=-\exp(i\alpha|x|)/(4\pi|x|)$ solves $(\Delta_\Phi+\alpha^2)\mathrm{Sd}_\alpha=\delta$, and $\mathcal V_{\mathrm{vek},\pm\alpha}=-(D_3\mp\alpha)\mathrm{Sd}_\alpha$ solves $D_{3\pm\alpha}\mathcal V_{\mathrm{vek},\pm\alpha}=\delta$.
11. **The projectors.** $P_\alpha=\tfrac12(I+S_\alpha)$ and $Q_\alpha=I-P_\alpha=\tfrac12(I-S_\alpha)$; the involutiveness $S_\alpha^2=I$ makes $P_\alpha^2=\tfrac14(I+2S_\alpha+S_\alpha^2)=\tfrac12(I+S_\alpha)=P_\alpha$.
12. **The eigenvalue identities.** $\vec e_x(1-i\vec e_x)=\vec e_x-i\vec e_x^2=\vec e_x+i=+i(1-i\vec e_x)$ and $\vec e_x(1+i\vec e_x)=\vec e_x+i\vec e_x^2=\vec e_x-i=-i(1+i\vec e_x)$; they fix which exponential belongs to the kernel of $D_3+\partial\Theta/\partial x_1$.
13. **The eikonal.** $(\vec\nabla_\Phi\xi)^2=\alpha^2$ gives $\tilde Q_+\tilde Q_-=(\alpha+\nabla\xi)(\alpha-\nabla\xi)=\alpha^2-(\nabla\xi)^2=0$, the zero-divisor factorisation of $D_3+\alpha$.
14. **The degenerate frequency.** $\beta\sqrt{\epsilon\mu}\,\omega=1$ gives $\omega=1/(\beta\sqrt{\epsilon\mu})=c/\beta$, where the prefactor $i(\beta\sqrt{\epsilon\mu}\omega-1)$ of $\mathcal M(\omega)$ vanishes; there the operator loses its derivative and the reduction becomes algebraic.

## Summary

A chiral medium is an isotropic medium with a magnetoelectric response, described by the Drude–Born–Fedorov relations with the third parameter $\beta$. Its time-harmonic Maxwell system is diagonalised by the two combinations $Ξ=\vec{\mathcal E}+i\vec{\mathcal H}$ and $\tilde{Ξ}=\vec{\mathcal E}-i\vec{\mathcal H}$, each of which satisfies a first-order equation of Beltrami type with one of the two chiral wavenumbers

$$
\boxed{\;
\nu_{\Phi,+}=\frac{\nu_{\Phi}}{1+\nu_{\Phi}\beta},
\qquad
\nu_{\Phi,-}=\frac{\nu_{\Phi}}{1-\nu_{\Phi}\beta},
\qquad
\nu_{\Phi,+}\nu_{\Phi,-}=\frac{\nu_{\Phi}^2}{1-\nu_{\Phi}^2\beta^2}\;},
$$

reducing to the ordinary wavenumber $\nu_{\Phi}$ when $\beta=0$. The two wavenumbers are the two circular polarisations; their difference $2\nu_{\Phi}^2\beta/(1-\nu_{\Phi}^2\beta^2)$ is the optical activity, and the rotation of the plane of polarisation is half of it per unit length. The combination $Ξ$ is, up to $-ic$, the field-strength biquaternion $\tilde F$ of the rest of the series, so the diagonalisation is by a complex structure already present in the algebra.

Because the diagonal equations are of the Helmholtz–Dirac type $D_{3\pm\alpha}u=0$, they carry the whole spatial function theory — the Helmholtz kernel $\mathcal V_{\mathrm{vek},\pm\alpha}=-(D_3\mp\alpha)\mathrm{Sd}_\alpha$, the Borel–Pompeiu formula, the Cauchy integral formula and the Plemelj–Sokhotski formulas — and the authors use it for two results: an integral representation of the fields of Stratton–Chu type, and a complete solution of the extendability problem, in which the scalar parts of the integral conditions supply the information that the classical vector condition lacks. The energy balance follows as a corollary of the quaternionic Stokes theorem, with the chiral weights $1-\nu_{\Phi}^2\beta^2$ and its conjugate, and the two differential identities $(26,27)$ as its load-bearing step. For an inhomogeneous but slowly changing chiral medium the same diagonalisation survives to leading order, and the zero-divisor device solves the variable-coefficient equation explicitly for a stratified medium, in terms of exponentials of the accumulated phase and analytic transverse functions.

The same kernel is a computational basis and not only a language. A collocation method solves the exterior chiral scattering problem with right-linear combinations of the fundamental solutions of $D_{3\pm\alpha}$, using the completeness of those systems and the extendability characterisation as its foundation, and imposing the scalar parts of the trial functions to keep them purely vectorial. The same basis carries over to other boundary-value problems of the system, the impedance condition among them, with a change only in the coefficient matrix of the collocation system. The completeness is the primary paper's theorem, and it rests on Kupradze's classical result that the Helmholtz fundamental solutions with sources dense on a surface are complete in $L^2(\Gamma)$: the primary paper's contribution is to lift that to the Sobolev scale $H^s(\Gamma)$ used by the boundary-value problem, the algebraic splitting of the Helmholtz null-set into the two shifted kernels carrying the passage from the scalar system to the quaternionic one, so that the complete system of fundamental solutions **is** the system of shifted Cauchy kernels evaluated at the source points. Two tests are on record: an ellipsoid, whose reported errors for a magnetic dipole fall from $0.441\times10^{-3}$ at ten sources to $0.522\times10^{-7}$ at thirty-five, and a unit sphere, whose errors fall from $0.802\times10^{-2}$ at three sources to $0.278\times10^{-6}$ at thirty-five but are not monotone at twenty-five. The figures are recorded, not reproduced.

The two things a reader should carry away are the two wavenumbers and the fact that the third parameter $\beta$ is the one the framework's complex structure was already prepared to absorb: the same split of the field into two complex halves that in vacuum separates the electric and magnetic parts separates here the two circular polarisations.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra, basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$, scalar imaginary $i$ |
| $D_3=\vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z$ | Spatial Moisil–Theodoresco operator; $D_3^2=-\Delta_\Phi$ |
| $\Delta_\Phi$ | Spatial Laplacian $\partial^2/\partial R_x^2+\partial^2/\partial R_y^2+\partial^2/\partial R_z^2$ |
| $D_{3\pm\alpha}=D_3\pm\alpha$ | The shifted (Helmholtz–Dirac) family |
| $\epsilon,\mu$ | Permittivity and permeability of the medium |
| $\beta$ | Chirality (Pasteur) measure; a length |
| $2\pi\nu_{\Phi}=\omega\sqrt{\epsilon\mu}=\omega/c$ | Medium wavenumber |
| $c=1/\sqrt{\epsilon\mu}$ | Speed of light in the medium |
| $\vec D=\epsilon(\vec E+\beta\,\mathrm{rot}\,\vec E)$, $\vec B=\mu(\vec H+\beta\,\mathrm{rot}\,\vec H)$ | Drude–Born–Fedorov constitutive relations |
| $\vec{\mathcal E}=\vec E$, $\vec{\mathcal H}=Z\vec H$ | §4 normalised fields of the reformulation, both of the same dimension |
| $\vec j_{\mathrm n}=Z\vec j$ | Normalised current density, a gradient above the fields; the scalar of $(18)$ is $\mathrm{div}\,\vec{\mathcal E}$ |
| $\tilde F=i\vec E-c\vec B=i\vec E-Z\vec H$ | Field-strength biquaternion of the rest of the series; $Ξ=-i\tilde F$ |
| $Ξ=\vec{\mathcal E}+i\vec{\mathcal H}$, $\tilde{Ξ}=\vec{\mathcal E}-i\vec{\mathcal H}$ | The two diagonalising combinations; $\tilde{Ξ}=Ξ^{*}$ for real fields |
| $\nu_{\Phi,+}=\nu_{\Phi}/(1+\nu_{\Phi}\beta)$, $\nu_{\Phi,-}=\nu_{\Phi}/(1-\nu_{\Phi}\beta)$ | The two chiral wavenumbers; both $=\nu_{\Phi}$ at $\beta=0$ |
| $\mathrm{Sd}_\alpha=-\exp(i\theta_{\mathrm{shf}})e^{-\kappa_{\mathrm{dmp}}\lvert x\rvert}/(4\pi\lvert x\rvert)$ | Helmholtz fundamental solution, $\operatorname{Im}\alpha\ge0$ |
| $\mathcal V_{\mathrm{vek},\pm\alpha}=-(D_3\mp\alpha)\mathrm{Sd}_\alpha$ | Fundamental solution of $D_{3\pm\alpha}$ |
| $T_\alpha,V_{\mathrm{vek},\alpha},S_\alpha$ | Teodorescu, Cauchy-type and singular-integration operators |
| $P_\alpha=\tfrac12(I+S_\alpha)$, $Q_\alpha=I-P_\alpha$ | Plemelj projectors |
| $\Omega,\Gamma=\partial\Omega$ | Bounded domain and its Liapunov boundary |
| $\vec{\mathcal E}_\Gamma,\vec{\mathcal H}_\Gamma$ | Boundary data of the extendability problem |
| $H^s(\Gamma)$ | Boundary Sobolev space of order $s$; data of the completeness theorems live in $H^s$, $s>1$ |
| $\Omega_{\pm}$, $\Gamma_{\pm}$ | Exterior/interior domain and the auxiliary surface carrying the source points |
| $y_{j,\pm},\ a_j,b_j\in\mathbb B$ | Source points on $\Gamma_{\pm}$ and the biquaternionic coefficients of the collocation trial functions |
| $\vec f,\ \mathrm{Sc}$ | Prescribed tangential boundary field $\vec{\mathcal E}\times\vec u$; scalar part of a biquaternion |
| $Z_{\mathrm s}$ | Surface impedance of the impedance boundary condition; written $\zeta$ in the survey |
| $\xi$, $\tilde Q_\pm=\alpha\pm\nabla\xi$ | Eikonal function and the zero divisors, $\tilde Q_+\tilde Q_-=0$ |
| $z=x_3+\vec e_xx_2$ | Transverse complex variable for the stratified solutions |

## Further Reading

- V. V. Kravchenko and H. Oviedo, "On a quaternionic reformulation of Maxwell's equations for chiral media and its applications", *Zeitschrift für Analysis und ihre Anwendungen* **22** (2003) 569–589, the paper this article records: the reformulation, the integral representations, the extendability theorem, the energy balance and the stratified solutions.
- Viktor G. Kravchenko and Vladislav V. Kravchenko, "Quaternionic factorization of the Schrödinger operator and its applications to some first order systems of mathematical physics" (arXiv:math-ph/0305046, 2003), for the single equation $(45)$ behind the six first-order systems, of which the Beltrami pair $(20)$ and the slowly changing pair $(32)$ are two members, for the force-free magnetic field $\mathrm{rot}\,\vec B = \digamma_{\mathrm{blt}}\vec B$ as the member the Beltrami equations of this article already are, and for the static Maxwell member as the one case that forces the coefficient to be a gradient; the reduction to four scalar Schrödinger equations that the paper gives for the vectorial coefficient is recorded in *Quaternion Regular Functions*.
- K. V. Khmelnytskaya and V. V. Kravchenko, "Biquaternions for analytic and numerical solution of equations of electrodynamics", arXiv:0902.3490v1 [math-ph] (2009), the survey of the applied programme. The section *A Numerical Method from the Fundamental Solutions* now records the method, its completeness theorems, the collocation scheme and the scalar-part constraint from the primary paper below, which the survey cites; what is taken from the survey is its own test of the method — the ellipsoid, the wave number $1+0.3i$ and the first convergence table. The survey remains the "start here" pointer to the Kravchenko series, and its closing remark on the impedance boundary-value problem and the coefficient-matrix change is recorded in the same section.
- K. V. Khmelnytskaya, V. V. Kravchenko and V. S. Rabinovich, "Quaternionic fundamental solutions for the numerical analysis of electromagnetic scattering problems", *Zeitschrift für Analysis und ihre Anwendungen* **22** (2003) 147–166 (preprint arXiv:math-ph/0206013v1), the primary source of the numerical method and of its completeness theorems, cited as [23] by the survey above: for the criterion (its Theorem 24), the exterior and interior approximation theorems (25, 26), the scalar-part conditions and the counting argument, the completeness of the shifted Cauchy kernels in $\operatorname{im}Q_{\pm\alpha}(H^s(\Gamma))$ and $\operatorname{im}P_{\pm\alpha}(H^s(\Gamma))$, the identification of the approximating system with the shifted Cauchy kernels, the single radiation condition of the quaternionic Helmholtz equation, the test on the unit sphere recorded in the section *A Numerical Method from the Fundamental Solutions*, and the remark that the harmonic case $\alpha=0$ is known but that its proof does not carry over to complex-quaternion-valued functions for want of a compatible $L^2$ space. The same authors' CMMSE-2002 proceedings companion (Alicante, 2002), 193–201, is cited there as [22].
- V. D. Kupradze, "On the approximate solution of problems of mathematical physics", *Russian Mathematical Surveys* **22** (1967) 59–107, for the theorem that a system of Helmholtz fundamental solutions with sources dense on a surface is complete in $L^2(\Gamma)$ — the classical foundation of the method of fundamental solutions and the starting point of the completeness proof; the earlier note with M. A. Alexidze (1963) is its origin.
- K. Gürlebeck and W. Sprößig, *Quaternionic and Clifford Calculus for Physicists and Engineers* (Wiley, 1997), p. 284, for the corresponding completeness statement in the unshifted harmonic case, which the primary paper cites as its predecessor and isolates as not transferable to the complex-quaternionic setting.
- D. Colton and R. Kress, *Integral Equation Methods in Scattering Theory* (Wiley, 1983), for the vector radiation condition and the dipole fields whose combination with the scalar Sommerfeld condition is the quaternionic radiation condition of the Helmholtz equation; the same book's Sect. 4.2 is the source's reference for the dipole solution used in both numerical tests. The monograph is the classical counterpart of the boundary methods assembled here quaternionically.
- A. McIntosh and M. Mitrea, "Clifford algebras and Maxwell's equations in Lipschitz domains", *Mathematical Methods in the Applied Sciences* **22** (1999) 1599–1620, and V. V. Kravchenko and R. Castillo, "An analogue of the Sommerfeld radiation condition for the Dirac operator" (*Mathematical Methods in the Applied Sciences*; preprint arXiv:math-ph/0008042), for the quaternionic radiation conditions $(1\pm i\vec u_x)\cdot f=o(1/|x|)$ of the two first-order operators.
- V. V. Kravchenko and M. V. Shapiro, *Integral Representations for Spatial Models of Mathematical Physics* (Pitman Research Notes in Mathematics 351, Addison-Wesley Longman, 1996), for the operators $T_\alpha,V_{\mathrm{vek},\alpha},S_\alpha$, the Borel–Pompeiu formula, the Plemelj–Sokhotski formulas and the boundary-value criterion quoted here.
- V. V. Kravchenko, *Applied Quaternionic Analysis* (Research and Exposition in Mathematics 28, Heldermann, 2003), for the same theory in book form and for the inhomogeneous-media treatment.
- A. Lakhtakia, *Beltrami Fields in Chiral Media* (World Scientific, 1994), for the Beltrami-field description of chiral electromagnetism and the physical phenomena.
- I. V. Lindell, A. H. Sihvola, S. A. Tretyakov and A. J. Viitanen, *Electromagnetic Waves in Chiral and Bi-Isotropic Media* (Artech House, 1994), for the Drude–Born–Fedorov relations, optical activity and the constitutive theory.
- A. Lakhtakia, V. K. Varadan and V. V. Varadan, "Time-Harmonic Electromagnetic Fields in Chiral Media", *Lecture Notes in Physics* **355** (1989), for the time-harmonic chiral problem and for the transformation the source calls the Bohren transform.
- V. M. Babich and V. S. Buldyrev, *Short-Wavelength Diffraction Theory: Asymptotic Methods* (Springer, 1991), for the short-wavelength asymptotics behind the slowly changing medium.
- C. Athanasiadis, P. A. Martin and I. G. Stratis, "Electromagnetic scattering by a homogeneous chiral obstacle: boundary integral equations and low-chirality approximations", *SIAM Journal on Applied Mathematics* **59** (1999) 1745–1762, for the boundary-value problem solved here by quaternionic means.
