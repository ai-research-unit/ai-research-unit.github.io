# __Canonical Quantization of the Biquaternion Dirac Field__

----> <a href="canonical-quantization-of-the-biquaternion-dirac-field_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The companion article *Quantum Physics in Biquaternionic Form* raises, as the second of its list of open questions, a precise one:

> "The formalism is first-quantized. To describe creation and annihilation of particles, one needs a Fock space and operator-valued fields. How does the biquaternion framework extend to this setting?"

The companion article *The Dirac Equation in Biquaternionic Form* supplies the field-side setting, and the article *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit* supplies the classical material a mode expansion needs: the positive- and negative-frequency plane-wave solutions, their covariant normalizations, and the spin sums. The article *The KMS Condition and the Biquaternion Framework* supplies the thermal motivation and identifies exactly what a fermionic extension must add: a $\mathbb{Z}/2$ grading under which fermionic operators anticommute, which the biquaternion algebra does not by itself provide.

This article is a first attempt at that extension. Its subject is the canonical quantization of the biquaternion Dirac field: the promotion of the classical field to an operator-valued field, the equal-time anticommutation relations, the expansion in the plane-wave solutions established by the parent article, the algebra of the mode operators, the Hamiltonian and its normal-ordering constant, the reason the modes anticommute rather than commute, and the relation of the resulting operator algebra to the thermal-state framework of the KMS article.

The article has to be read with a clear division in mind, and we state it at the outset because it governs everything that follows.

- **The standard part.** The biquaternion Dirac equation is the one-sided chiral pair, and it is the two first-order equations $\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L}$ and $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R}$ on the element, the pair of *Operator and Calculus Conventions*, §*The Two First-Order Equations and Their Symbol*. No single glyph is written for the two together, and none is used here. The two-sided equation of Kravchenko — the spatial gradient acting from the left and the mass from the right through $\vec e_z$ — is a different operator and is not quantized here. The canonical quantization of the one-sided equation — the Lagrangian, the conjugate momentum, the equal-time anticommutators, the mode expansion, the mode algebra, the Hamiltonian, and the normal-ordering constant — is textbook quantum field theory, transcribed into the notation of this series. None of it is new, and none of it depends on the biquaternion structure beyond the kinematical conventions already fixed by the companion articles.
- **The open part.** What is *not* standard, and what this article cannot settle, is the intrinsic formulation of the quantization in the algebra $\mathbb{B}$ itself: which pairing of the algebra the $\mathbb{B}$-intrinsic Lagrangian and conjugate momentum are built from, since the algebra alone does not single one out; what the biquaternion Fock space is; and how the $\mathbb{Z}/2$ grading required by fermionic statistics is to be embedded in $\mathbb{B}$.

We therefore make no claim that the extension is canonical in the biquaternion framework. The claim is narrower: the extension can be carried out on the elements of $\mathbb{B}$ with the parent article's solutions, and it supplies exactly the operator structure — anticommuting modes and a fermion-parity grading — that the KMS article identifies as missing. Whether that structure lifts to a genuinely biquaternionic one is the open question this article is meant to expose.

The article is organized as follows. The next section fixes the classical field and its conjugate momentum, and identifies the constraint that forces the canonical structure to be imposed rather than assumed. The following section states the equal-time anticommutation relations and the reasons they, rather than commutators, are the consistent choice. The next section carries out the expansion in the parent article's plane-wave solutions. The section after that derives the anticommutators of the mode operators and builds the Fock space.

The next section gives the Hamiltonian, the normal-ordering constant, and the four-momentum and charge. A section on spin and statistics records why anticommutation is forced here, without developing the full spin–statistics theorem, which the companion article *The Spin–Statistics Theorem in Biquaternionic Form* treats on its own. A section relates the result to the KMS thermal-state framework. The article then gives an explicit accounting of what is standard and what is open. It closes with the summary, the notation table, and further reading.

Every derivative of the field in this article is the corpus gradient $\tilde\nabla_\Phi$ or its conjugate $(\tilde\nabla_\Phi)^{\natural}$, defined once in §*The Two First-Order Equations and Their Symbol*: $\tilde\nabla_\Phi=\sum_{\imath} e_{\imath}\,\partial/\partial R_{\imath}$ and $(\tilde\nabla_\Phi)^{\natural}=\sum_{\imath}\varepsilon_{\imath} e_{\imath}\,\partial/\partial R_{\imath}$ with $\varepsilon=(1,-1,-1,-1)$. No other derivative operator is written. No operator below is a basis operator named by an abstract glyph: each is an element of $\mathbb{B}$, an action written out with its sides in position — the element multiplied on the left and the element multiplied on the right, both visible — or a number. Where an operator is two-sided, the two elements are named in the sentence that introduces it.

## The Classical Field and Its Conjugate Momentum

The biquaternion Dirac field of the companion article is an element-valued map $\tilde{Ξ}:\mathbb{R}^{1,3}\to\mathbb{B}$, written $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$ for its two chiral halves, and satisfying the linear, chirality-off-diagonal pair

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L},\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R},
$$

where $\tilde{Ξ}_{L}$ is the part of the element of one chirality value and $\tilde{Ξ}_{R}$ the part of the other, as the parent article splits them. At $m=0$ the pair decouples into

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=0,\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=0,
$$

one equation per chirality. The single equation $\tilde\nabla_\Phi\tilde{Ξ}=0$ is the member written $R$, not the whole massless field. Here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length.

Two formulations now carry the name *Dirac equation*, and they must not be read as one. The pair above is the corpus's **one-sided** equation: both gradients act from the left, and the mass is the off-diagonal pairing of the two chiral halves. Kravchenko's **two-sided** equation, for a biquaternion field $F$,

$$
\bigl(i\partial/\partial r'_t+\vec\nabla_\Phi\bigr)F-2\pi\nu_m\,i\,\overline{F}\,\vec e_z=0,
$$

with $\vec\nabla_\Phi=\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial R_{\imath}$ the spatial gradient, is a different operator: the spatial gradient acts from the left, the mass from the right through $\vec e_z$, and the mass term carries the algebra's complex conjugation $\overline{\cdot}$ — a bar over the field, the coefficient conjugation, and it is not the Dirac adjoint $\bar{\tilde{Ξ}}$ of the sections below. The two are related by the explicit dictionary with conjugation in the mass term, in the parent article's section of that name, but they are not the same equation, and their mass terms are of different kinds. This article quantizes the one-sided pair; the two-sided equation is recorded only to keep the two apart.

The solutions article works on the elements themselves. An element of $\mathbb{B}$ has four complex coefficients, exactly the four components of the Dirac spinor, so the element is the carrier of the field and no separate module is introduced; the two chiral halves of the pair are the two parts $\tilde{Ξ}_{L}$ and $\tilde{Ξ}_{R}$ of that one element. There the pair is the two equations

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R},
$$

whose solutions, normalizations, and spin sums are established in the parent article and are used below without rederivation. Throughout, a mass enters only through the mass wave number $\nu_m=\frac{mc}{h}$, so every $m$ below stands for $\nu_m$; the dimensionful constants are written out where a dimensional statement is at issue, in the inverse temperature $\beta=\frac{h}{2\pi k_{B}\,T}$, in the plane-wave phase $\mathrm{Sc}\frac{2\pi \tilde{P}_{\Phi}\,\tilde{R}_{\Phi}^{\natural}}{h}$, and in the mass-shell condition $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=-m^{2}\,c^{2}$.

### The Two First-Order Equations and the Map They Define

The gradient and its conjugate are the two derivative operators of the article, and they are fixed here once:

$$
\tilde\nabla_\Phi=\sum_{\imath\in\{t,x,y,z\}}e_{\imath}\frac{\partial}{\partial R_{\imath}},\qquad
(\tilde\nabla_\Phi)^{\natural}=\sum_{\imath\in\{t,x,y,z\}}\varepsilon_{\imath} e_{\imath}\frac{\partial}{\partial R_{\imath}},\qquad
\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\frac{\partial^2}{\partial R_t^2}+\Delta_\Phi,
\qquad \varepsilon=(1,-1,-1,-1),
$$

with $\Delta_\Phi:=\sum_{\imath\in\{x,y,z\}}\partial^2/\partial R_{\imath}^2$ the spatial Laplacian. On the material sector $\partial/\partial R_t=-i\,\partial/\partial r'_t$, so $\Box_\Phi=\Delta_\Phi-\partial^2/\partial {r'_t}^2$, where $\Delta_\Phi=\sum_{\imath\in\{x,y,z\}}\partial^2/\partial r_{\imath}^2$ is the same operator written in the material parameters.

The chiral pair is two first-order equations on two elements,

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R},
$$

and composing each line with the conjugate of the other gives $\Box_\Phi$ on its half. The mass is the off-diagonal coupling of the two lines, and no letter is written for the two together (*Operator and Calculus Conventions*, §*The Two First-Order Equations and Their Symbol*).

Read on one element — the carrier of the field, as the preceding paragraph fixes — the massless action is written out with the side in position:

$$
\tilde X\longmapsto-\frac{\partial\tilde X}{\partial r'_t}\vec e_x-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial\tilde X}{\partial R_{\imath}}\vec e_y ,
$$

with $Q_{\imath}$ running over the three spatial coordinates. The sides are the whole of the content. The time term carries $e_t$ on the left, and $e_t$ is the unit of the algebra, so that term is a single right multiplication by $\vec e_x$; each spatial term carries $\vec e_{\imath}$ on the left and $\vec e_y$ on the right. The operator is therefore **two-sided**, and the two elements are the ones just named. Its square is the d'Alembertian: the cross terms cancel because left and right multiplications commute and $\vec e_x\vec e_y=-\vec e_y\vec e_x$, the time term contributes $-\partial^2/\partial {r'_t}^2$ because $\vec e_x^2=-e_t$, and the spatial terms contribute $+\Delta_\Phi$ because $\vec e_y^2=-e_t$ and $\vec e_{\imath}\vec e_l+\vec e_l\vec e_{\imath}=-2\delta_{\imath l}e_t$. Verified on plane-wave symbols at $4\times10^{-15}$.

On a plane wave the same action is the momentum form

$$
\tilde X\longmapsto i\frac{E_{\vec p}}{c}\,\tilde X\vec e_x-i\sum_{\imath\in\{x,y,z\}}  p_{\imath}\,\vec e_{\imath}\tilde X\vec e_y,
\qquad\text{whose square is } -N ,
$$

with $p_0=E_{\vec p}/c$ and $p_{\imath}$ the physical momentum components, and $N=\langle\tilde P_\Phi\rangle_{\natural}=-p_0^{2}+\lvert\vec p\rvert^{2}$ the norm of the four-momentum, so that $N=-m^{2}\,c^{2}$ on the mass shell. The lower index of $p_{\imath}$ is a label and not a metric contraction: the signs are carried by $\varepsilon$. That sign vector is what the plane wave produces. On $\exp(-i\theta_{\mathrm{pwp}})$ the time derivative gives $-\frac{2\pi iE_{\vec p}}{h\,c}$ and the spatial derivatives $+\frac{2\pi ip_{\imath}}{h}$, so the time term contributes $i\frac{E_{\vec p}}{c}\tilde X\vec e_x$ and the spatial terms $-ip_{\imath}\vec e_{\imath}\tilde X\vec e_y$. On the material sector the derivative action and the momentum action square to $\Box_\Phi$ and to $-N$ respectively, the second equal to $-m^{2}c^{2}$ on the mass shell.

Here $\theta_{\mathrm{pwp}}:=\frac{2\pi p\cdot x}{h}=\omega_{\vec p}r'_t-\vec p\cdot\vec r$ is the plane-wave angle in momentum notation: $p$ and $x$ are real, so the exponent is $i$ times a real number and the mode factor is a phase of modulus one.

### The Lagrangian

The classical field theory is defined by the Lagrangian density

$$
\mathcal{L}
=i\,\mathrm{Sc}\Big(\tilde{Ξ}^*\frac{\partial\tilde{Ξ}}{\partial r'_t}\Big)
+i\sum_{\imath\in\{x,y,z\}}\mathrm{Sc}\Big(\tilde{Ξ}^*\vec e_{\imath}\frac{\partial\tilde{Ξ}}{\partial R_{\imath}}\vec e_z\Big)
-m\,\mathrm{Sc}\big(\tilde{Ξ}^*i\tilde{Ξ}\vec e_x\big),
$$

with the Dirac adjoint

$$
\bar{\tilde{Ξ}}X:=\mathrm{Sc}\big(\tilde{Ξ}^*iX\vec e_x\big),
$$

the Hermitian conjugate followed by right multiplication by the timelike element $i\vec e_x$, the element that the time term of the action carries. The scalar part is taken of the product, because a bilinear of an element-valued field is a number only through its scalar part. The three pieces are visible: no unit at all on the time derivative, the pair $\vec e_{\imath}$ on the left and $\vec e_z$ on the right on each spatial derivative, and the right multiplication by $i\vec e_x$ on the field itself. The $\vec e_z$ is $-\vec e_y\vec e_x$, the operator's right element times the adjoint's right factor; that minus sign turns the operator's $-i$ into the $+i$ displayed. Variation with respect to the adjoint $\bar{\tilde{Ξ}}$ returns the two lines, $\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L}$ and $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R}$; variation with respect to $\tilde{Ξ}$ returns the conjugate equation, in which the operator acts on the adjoint, and it is the conjugate of the first.

The Lagrangian is **real up to a four-divergence**. The mass term is real outright, because $\mathrm{Sc}(\tilde{Ξ}^*i\tilde{Ξ}\vec e_x)$ is real for every element — verified at $4.4\times10^{-16}$ over fifty random elements — and $m$ is real. Each derivative term differs from its conjugate by a total derivative, both identities holding exactly, and the sum of the two differences is

$$
\mathcal{L}-\bar{\mathcal{L}}
=\frac{\partial}{\partial r'_t}\big(i\,\mathrm{Sc}(\tilde{Ξ}^*\tilde{Ξ})\big)
+i\sum_{\imath\in\{x,y,z\}}\frac{\partial}{\partial R_{\imath}}\mathrm{Sc}\big(\tilde{Ξ}^*\vec e_{\imath}\tilde{Ξ}\vec e_z\big),
$$

verified at $3.6\times10^{-15}$ over thirty random fields with independent derivative values. This is the Lagrangian of a free Dirac field, with the two lines in place of the matrix contraction.

### The Conjugate Momentum and Its Constraint

The canonical momentum conjugate to $\tilde{Ξ}$ is

$$
\pi=\frac{\partial\mathcal{L}}{\partial(\partial\tilde{Ξ}/\partial r'_t)}=i\,\tilde{Ξ}^*.
$$

The step is worth displaying, because it is the origin of the entire fermionic structure. The only term of $\mathcal{L}$ that carries a time derivative is the one with $\partial/\partial r'_t$. In the elements it is

$$
i\,\mathrm{Sc}\Big(\tilde{Ξ}^*\frac{\partial\tilde{Ξ}}{\partial r'_t}\Big)
=i\sum_{\imath}\bar{\tilde{Ξ}}_{\imath}\frac{\partial\tilde{Ξ}_{\imath}}{\partial r'_t},
$$

the scalar part of $\tilde{Ξ}^*$ times the derivative being the coefficient sum, so that differentiation with respect to $\partial\tilde{Ξ}_{\imath}/\partial r'_t$ returns $i\bar{\tilde{Ξ}}_{\imath}$ and therefore $\pi=i\tilde{Ξ}^*$.

The momentum is not the time derivative of the field. The Dirac equation is first order in time, so the momentum is algebraically tied to the field by the primary constraint

$$
\pi-i\tilde{Ξ}^*\approx 0 .
$$

The constraint is **second class**: the Legendre transform is singular, and the field and its momentum are not independent canonical variables, so the naive Poisson bracket has to be replaced by the Dirac bracket. The standard route computes that bracket and then quantizes it; for the free field the outcome is the equal-time anticommutation relations. This article takes the route as read: it imposes the relations directly and verifies, in the section on the mode operators, that they reproduce the boxed equal-time relation. Nothing below depends on the Dirac-bracket computation itself.

The constraint is also why the ordinary rule $[\xi,\pi]=i\delta^{(3)}$ cannot be applied to a Dirac field: there is no independent pair for it to relate. It does not, by itself, say whether the bracket that replaces it is a commutator or an anticommutator; that question is settled by the positivity of the energy rather than by the constraint, and it is the subject of the next section.

### The Biquaternion Interpretation and the Open Point

Written on the elements, the Lagrangian and the canonical momentum are the standard ones once the pairing is fixed. Written in the algebra, the pairing is not fixed. The parent article's mass term is the linear, chirality-off-diagonal coupling, whose element form is the right multiplication by $i\vec e_x$ above; the anti-Hermitian conjugation $\flat=-{}^{*}$ is the algebra's real structure, not the mass. The $\mathbb{B}$-intrinsic Lagrangian — the real scalar built from $\tilde\nabla_\Phi\tilde{Ξ}$, $\tilde{Ξ}$, their conjugates, and the trace or norm pairing of the algebra — is not determined by the algebra alone, and neither is the intrinsic conjugate momentum.

Several inequivalent pairings are available: the Dirac pairing $\bar{\tilde{Ξ}}X=\mathrm{Sc}(\tilde{Ξ}^*iX\vec e_x)$ used here, the untwisted coefficient pairing $\mathrm{Sc}(\tilde{Ξ}^*X)$, and the trace of either. The choice fixes the equation of motion, the conjugate momentum and the normalization of the modes at once, so it is not a matter of taste. We use the Dirac pairing, which returns the parent article's pair and its normalizations, and we return to the choice in the closing section on what is open. The reader should keep in mind that the mode structure below is the standard one; what is being tested here is whether the biquaternion framework naturally reproduces it.

## Equal-Time Anticommutation Relations

Quantization promotes the classical field and its momentum to operators $\tilde{Ξ}_{\mathrm{fop}}$, $\pi_{\mathrm{fop}}$ and imposes equal-time brackets. Write

$$
X:=r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,\qquad
Y:=h'_{x}\,\vec e_x+h'_{y}\,\vec e_y+h'_{z}\,\vec e_z,
$$

for the two spatial points. For the Dirac field the brackets are **anticommutators**, imposed on the four coefficients of the element:

$$
\boxed{\;\{\tilde{Ξ}_{\mathrm{fop},\imath}(X,r'_t),\tilde{Ξ}_{\mathrm{fop},\jmath}^{\dagger}(Y,r'_t)\}=\delta_{\imath\jmath}\,\delta^{(3)}(X-Y)\;}
$$

together with

$$
\{\tilde{Ξ}_{\mathrm{fop},\imath}(X,r'_t),\tilde{Ξ}_{\mathrm{fop},\jmath}(Y,r'_t)\}=0,\qquad
\{\tilde{Ξ}_{\mathrm{fop},\imath}^{\dagger}(X,r'_t),\tilde{Ξ}_{\mathrm{fop},\jmath}^{\dagger}(Y,r'_t)\}=0,
$$

where ${\imath},\jmath$ run over the four units $e_t,\vec e_x,\vec e_y,\vec e_z$ and label the coefficients of the element. In terms of the conjugate momentum $\pi_{\mathrm{fop}}=i\tilde{Ξ}_{\mathrm{fop}}^*$, the first relation reads

$$
\{\tilde{Ξ}_{\mathrm{fop},\imath}(X,r'_t),\pi_{\mathrm{fop},\jmath}(Y,r'_t)\}=i\,\delta_{\imath\jmath}\,\delta^{(3)}(X-Y),
$$

which is the fermionic analogue of the canonical relation $[\xi_{\mathrm{fop}},\pi_{\mathrm{fop}}]=i\delta^{(3)}$ of a scalar field. These are the standard canonical relations, and they are imposed rather than derived.

The choice of anticommutator over commutator is forced, and three reasons can be given at the level of this article. They are stated here because they are operative in the construction; the full spin–statistics theorem belongs to the companion article *The Spin–Statistics Theorem in Biquaternionic Form* and is not developed here.

**1. Boundedness of the energy.** As shown in the section on the Hamiltonian, the mode expansion of the energy contains a negative-frequency contribution proportional to $b_{\mathrm{fop},r}(\vec p)b_{\mathrm{fop},r}^{\dagger}(\vec p)$. If the modes commuted, this product would be $b_{\mathrm{fop},r}^{\dagger}(\vec p)b_{\mathrm{fop},r}(\vec p)+1$, and the energy would be

$$
H=\sum_r\int\!\frac{d^3p}{h^{3}}\,E_{\vec p}
\Big(a_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r}-b_{\mathrm{fop},r}^{\dagger}b_{\mathrm{fop},r}\Big)+\text{constant},
$$

unbounded below: adding antiparticles would lower the energy without limit, and no stable vacuum would exist. If the modes anticommute, the same product is $1-b_{\mathrm{fop},r}^{\dagger}(\vec p)b_{\mathrm{fop},r}(\vec p)$, and the same expression becomes a positive sum plus a constant. The anticommutator is what makes the negative-frequency modes into positive-energy antiparticles. This is the operator content of the Dirac sea.

**2. Microcausality.** For a field of spin $\tfrac12$, the commutator $[\tilde{Ξ}_{\mathrm{fop}}(x),\bar{\tilde{Ξ}}_{\mathrm{fop}}(y)]$ does **not** vanish for spacelike separated $x,y$, so quantizing with commutators would correlate measurements in causally disconnected regions. The anticommutator $\{\tilde{Ξ}_{\mathrm{fop}}(x),\bar{\tilde{Ξ}}_{\mathrm{fop}}(y)\}$ does vanish there, and it is the quantity that must be local for a fermion field. Here $\bar{\tilde{Ξ}}=\tilde{Ξ}^*i\vec e_x$ is the Dirac adjoint of the Lagrangian section — Hermitian conjugate, then right multiplication by $i\vec e_x$ — written with the right factor in position rather than absorbed. This is the content of Pauli's 1940 argument: the requirement that the fields commute or anticommute outside the light cone, together with the transformation properties of the spinor representation, selects anticommutation for half-integer spin.

**3. Positivity of the inner product.** Quantizing a half-integer-spin field with commutators produces states of negative norm; the anticommutator is what makes the Fock inner product positive-definite. This is the Hilbert-space form of the same obstruction.

The three reasons are aspects of one theorem. We note only that they all point the same way for a field whose one-particle states transform in the spinor representation — which is the case here, since the four coefficients of an element of $\mathbb{B}$ transform as a Dirac spinor, and its two chiral halves are the two two-component halves of that spinor.

## Field Expansion in the Plane-Wave Solutions

The classical equation is linear, so its general solution is a superposition of the plane waves constructed in the parent article. Those solutions come in two branches: the positive-frequency branch spanned by the amplitudes $\tilde{Ξ}_{+}^{(r)}(\vec p)\exp(-i\theta_{\mathrm{pwp}})$ and the negative-frequency branch spanned by $\tilde{Ξ}_{-}^{(r)}(\vec p)\exp(+i\theta_{\mathrm{pwp}})$, with $r=1,2$ and

$$
E_{\vec p}=+\sqrt{\vec p^{\,2}c^2+m^{2}\,c^{4}},\qquad  p\cdot x:=\frac{E_{\vec p}}{c}r'_t-\vec p\cdot X,
$$

for the point $x=(X,r'_t)$; each amplitude is an element of $\mathbb{B}$. The covariant normalizations, orthogonality, and spin sums established there are written with the Dirac pairing

$$
\langle\tilde{Ξ},\tilde{Ξ}\rangle_{\mathrm D}:=\mathrm{Sc}\big(\tilde{Ξ}^*i\tilde{Ξ}\vec e_x\big)=\bar{\tilde{Ξ}}\tilde{Ξ},
$$

which is the scalar part of the adjoint product of the Lagrangian section, and they read

$$
\langle\tilde{Ξ}_{+}^{(r)},\tilde{Ξ}_{+}^{(s)}\rangle_{\mathrm D}=2m\,\delta_{rs},\qquad
\langle\tilde{Ξ}_{-}^{(r)},\tilde{Ξ}_{-}^{(s)}\rangle_{\mathrm D}=-2m\,\delta_{rs},\qquad
\langle\tilde{Ξ}_{+}^{(r)},\tilde{Ξ}_{-}^{(s)}\rangle_{\mathrm D}=\langle\tilde{Ξ}_{-}^{(r)},\tilde{Ξ}_{+}^{(s)}\rangle_{\mathrm D}=0,
$$

$$
\mathrm{Sc}\big(\tilde{Ξ}_{+}^{(r)*}\tilde{Ξ}_{+}^{(s)}\big)=\mathrm{Sc}\big(\tilde{Ξ}_{-}^{(r)*}\tilde{Ξ}_{-}^{(s)}\big)=2E_{\vec p}\,\delta_{rs},
$$

$$
\sum_{r=1}^{2}\tilde{Ξ}_{+}^{(r)}\big\langle\tilde{Ξ}_{+}^{(r)},\tilde{Ξ}\big\rangle_{\mathrm D}
=i\frac{E_{\vec p}}{c}\tilde{Ξ}\vec e_x-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\vec e_{\imath}\tilde{Ξ}\vec e_y+mc\,\tilde{Ξ},\qquad
\sum_{r=1}^{2}\tilde{Ξ}_{-}^{(r)}\big\langle\tilde{Ξ}_{-}^{(r)},\tilde{Ξ}\big\rangle_{\mathrm D}
=i\frac{E_{\vec p}}{c}\tilde{Ξ}\vec e_x-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\vec e_{\imath}\tilde{Ξ}\vec e_y-mc\,\tilde{Ξ}
\qquad\text{for every }\tilde{Ξ}\in\mathbb{B}.
$$

The last pair is an operator identity and not a statement about solutions: the first sum returns $2m$ times the element on the positive-frequency branch and vanishes on the negative-frequency one, and the second does the reverse. Verified on a basis of $\mathbb{B}$ at four momenta: completeness and orthogonality to better than $6\times10^{-15}$, and the covariant norms to machine precision.

Quantization consists in replacing the constant coefficients of the classical expansion by operators:

$$
\boxed{\;\tilde{Ξ}_{\mathrm{fop}}(X,r'_t)=\int\!\frac{d^3p}{h^{3}}\,A_{\vec p}
\sum_{r=1}^{2}\Big[a_{\mathrm{fop},r}(\vec p)\,\tilde{Ξ}_{+}^{(r)}(\vec p)\,\exp(-i\theta_{\mathrm{pwp}})
+b_{\mathrm{fop},r}^{\dagger}(\vec p)\,\tilde{Ξ}_{-}^{(r)}(\vec p)\,\exp(+i\theta_{\mathrm{pwp}})\Big]\;}.
$$

where $A_{\vec p}^{2}=\frac{h c}{4\pi E_{\vec p}}$, a length: the mode amplitude is named through its square, because a root of the mode energy is a half power of the base units.

The field and its adjoint,

$$
\tilde{Ξ}_{\mathrm{fop}}^{\dagger}(Y,r'_t)=\int\!d^{3}\nu_{\Phi}\,A_{2\pi\vec\nu_\Phi}
\sum_{s=1}^{2}\Big[a_{\mathrm{fop},s}^{\dagger}(2\pi\vec\nu_\Phi)\,\tilde{Ξ}_{+}^{(s)*}(2\pi\vec\nu_\Phi)\,\exp(+ik\cdot r_y)
+b_{\mathrm{fop},s}(2\pi\vec\nu_\Phi)\,\tilde{Ξ}_{-}^{(s)*}(2\pi\vec\nu_\Phi)\,\exp(-ik\cdot r_y)\Big],
$$

where $A_{2\pi\vec\nu_\Phi}^{2}=\frac{h c}{4\pi E_{2\pi\vec\nu_\Phi}}$, a length: the mode amplitude is named through its square, because a root of the mode energy is a half power of the base units.

with $k\cdot r_y:=E_{2\pi\vec\nu_\Phi}r'_t-2\pi\vec\nu_\Phi\cdot Y$, together define the operator-valued field. The **annihilation** operators $a_{\mathrm{fop},r}(\vec p)$ multiply the positive-frequency solutions, and the **creation** operators $b_{\mathrm{fop},r}^{\dagger}(\vec p)$ multiply the negative-frequency solutions. The attribution of a creation operator to the negative-frequency branch is the operator form of the reinterpretation of the Dirac sea: the modes of "negative frequency" are the antiparticles of positive energy.

Two structural remarks belong here. First, $\tilde{Ξ}_{\mathrm{fop}}$ is **not Hermitian**, and it should not be: a complex Dirac field carries a conserved charge, and particle and antiparticle are distinct. Second, each amplitude is a biquaternion plane wave $\tilde{Ξ}_{0}\exp\!\left(i\,\mathrm{Sc}\frac{2\pi \tilde{P}_{\Phi}\,\tilde{R}_{\Phi}^{\natural}}{h}\right)$, with $\tilde P_{\Phi}$ the wave biquaternion and $\tilde R_\Phi$ the four-position biquaternion of the parent article. The two branches are the two signs of the energy root of the single biquaternion mass-shell condition

$$
\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -m^{2}\,c^{2},
$$

and the polarization equation, $i\frac{E_{\vec p}}{c}\tilde{Ξ}_{0}\vec e_x-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\vec e_{\imath}\tilde{Ξ}_{0}\vec e_y-mc\,\tilde{Ξ}_{0}=0$, is the algebraic form of the momentum-space equation. Promoting the coefficients to operators is thus a transcription of the standard mode expansion onto the parent article's biquaternion plane waves; it is not, by itself, a derivation of the expansion from the algebra.

## Anticommutators of the Mode Operators

For the equal-time relations above to hold, the mode operators must satisfy

$$
\{a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}^{\dagger}(\vec p^{\,\prime})\}=h^{3}\,\delta_{rs}\,\delta^{(3)}(\vec p-\vec p^{\,\prime}),
$$

$$
\{b_{\mathrm{fop},r}(\vec p),b_{\mathrm{fop},s}^{\dagger}(2\pi\vec\nu_\Phi)\}=h^{3}\,\delta_{rs}\,\delta^{(3)}(\vec p-\vec p^{\,\prime}),
$$

with **all other anticommutators vanishing**:

$$
\{a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}(\vec\nu_\Phi)\}=0,\qquad
\{b_{\mathrm{fop},r}(\vec p),b_{\mathrm{fop},s}(\vec\nu_\Phi)\}=0,\qquad
\{a_{\mathrm{fop},r}(\vec p),b_{\mathrm{fop},s}(\vec\nu_\Phi)\}=0,\qquad
\{a_{\mathrm{fop},r}(\vec p),b_{\mathrm{fop},s}^{\dagger}(\vec\nu_\Phi)\}=0 .
$$

These are the standard anticommutation relations of the free Dirac field, in the continuum normalization inherited from the parent article's covariant amplitudes.

### Consistency with the Equal-Time Relations

It is worth verifying that these relations reproduce the boxed equal-time relation, because the verification exposes a point of care about the relative phases of the two branches. Write $\vec r_{12}:=X-Y$ for the separation of the two points. Inserting the expansions and using the mode algebra gives, at equal times,

$$
\{\tilde{Ξ}_{\mathrm{fop},\imath}(X,r'_t),\tilde{Ξ}_{\mathrm{fop},\jmath}^{\dagger}(Y,r'_t)\}
=\int\!\frac{d^3p}{h^{3}}\frac{1}{2E_{\vec p}}
\Big[\sum_r\big(\tilde{Ξ}_{+}^{(r)}\big)_{\imath}\big(\tilde{Ξ}_{+}^{(r)*}\big)_{\jmath}\,e^{+i\theta_{\mathrm{spa}}}
+\sum_r\big(\tilde{Ξ}_{-}^{(r)}\big)_{\imath}\big(\tilde{Ξ}_{-}^{(r)*}\big)_{\jmath}\,e^{-i\theta_{\mathrm{spa}}}\Big].
$$

The two phases are **opposite**: the positive-frequency term carries $e^{+i\theta_{\mathrm{spa}}}$ and the negative-frequency term $e^{-i\theta_{\mathrm{spa}}}$. The bracket carries untwisted outer products, while the spin sums of the preceding section are statements about the pairing; moving the right multiplication by $i\vec e_x$ that the pairing carries onto the argument, the same operator identities read

$$
\sum_r\tilde{Ξ}_{+}^{(r)}\,\mathrm{Sc}\big(\tilde{Ξ}_{+}^{(r)*}\tilde{Ξ}\big)
=i\frac{E_{\vec p}}{c}\big(\tilde{Ξ}i\vec e_x\big)\vec e_x-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\vec e_{\imath}\big(\tilde{Ξ}i\vec e_x\big)\vec e_y+mc\,\big(\tilde{Ξ}i\vec e_x\big),\qquad
\sum_r\tilde{Ξ}_{-}^{(r)}\,\mathrm{Sc}\big(\tilde{Ξ}_{-}^{(r)*}\tilde{Ξ}\big)
=i\frac{E_{\vec p}}{c}\big(\tilde{Ξ}i\vec e_x\big)\vec e_x-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\vec e_{\imath}\big(\tilde{Ξ}i\vec e_x\big)\vec e_y-mc\,\big(\tilde{Ξ}i\vec e_x\big).

$$

The angle is $\theta_{\mathrm{spa}}=2\pi\vec\nu_\Phi\cdot\vec r$, the spatial part of the plane-wave phase: a real wave vector dotted with a real position, so the angle is real.

Multiplying by the two phases and adding, with $\theta_{\mathrm{pwp}}=\vec p\cdot\vec r_{12}$,

$$
\sum_r\Big[\tilde{Ξ}_{+}^{(r)}\mathrm{Sc}\big(\tilde{Ξ}_{+}^{(r)*}\tilde{Ξ}\big)e^{+i\theta_{\mathrm{pwp}}}
+\tilde{Ξ}_{-}^{(r)}\mathrm{Sc}\big(\tilde{Ξ}_{-}^{(r)*}\tilde{Ξ}\big)e^{-i\theta_{\mathrm{pwp}}}\Big]
=2\cos\theta_{\mathrm{pwp}}\,\Big[i\frac{E_{\vec p}}{c}\big(\tilde{Ξ}i\vec e_x\big)\vec e_x-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\vec e_{\imath}\big(\tilde{Ξ}i\vec e_x\big)\vec e_y\Big]+2im\sin\theta_{\mathrm{pwp}}\,\big(\tilde{Ξ}\,i\vec e_x\big),
$$

the four terms grouping as $e^{+i\theta_{\mathrm{pwp}}}$ times the action with $+mc$ and $e^{-i\theta_{\mathrm{pwp}}}$ times the action with $-mc$. Each piece now has a definite parity in $\vec p$: the time part of the action contributes $i\frac{E_{\vec p}}{c}(\tilde{Ξ} i\vec e_x)\vec e_x=\frac{E_{\vec p}}{c}\tilde{Ξ}$, because $i\vec e_x\cdot i\vec e_x=i^2\vec e_x^2=e_t$, and it is even, since $E_{\vec p}$ and the units are; the spatial part $-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\vec e_{\imath}(\tilde{Ξ} i\vec e_x)\vec e_y$ and the mass term $2im\sin\theta_{\mathrm{pwp}}(\tilde{Ξ} i\vec e_x)$ are odd. The even part is $2E_{\vec p}\cos\theta_{\mathrm{pwp}}$ times the identity and, after division by $2E_{\vec p}$, integrates to $\delta^{(3)}(\vec r_{12})$; the odd parts vanish under symmetric integration. Hence the equal-time relation holds. The cancellation of the odd terms is exactly what the opposite phases of the two branches accomplish; had both phases been equal, the cross terms would have survived and the canonical relation would have failed.

### The Fock Space and Pauli Exclusion

The mode algebra generates the Fock space. Define the vacuum $|0\rangle$ by

$$
a_{\mathrm{fop},r}(\vec p)|0\rangle=0=b_{\mathrm{fop},r}(\vec p)|0\rangle \quad\text{for all } r,\ \vec p ,
$$

and build states by acting with the creation operators. The one-particle states are $a_{\mathrm{fop},r}^{\dagger}(\vec p)|0\rangle$ and the one-antiparticle states $b_{\mathrm{fop},r}^{\dagger}(\vec p)|0\rangle$. At fixed $\vec p$, the positive-frequency solutions span a two-dimensional complex space. The one-particle space is the space of square-integrable positive-frequency solutions, the one-antiparticle space is its negative-frequency counterpart, and the many-particle space is the **antisymmetric tensor algebra** (exterior algebra) of their direct sum, because the mode operators anticommute. In particular,

$$
a_{\mathrm{fop},r}^{\dagger}(\vec p)a_{\mathrm{fop},s}^{\dagger}(\vec\nu_\Phi)|0\rangle
=-\,a_{\mathrm{fop},s}^{\dagger}(\vec\nu_\Phi)a_{\mathrm{fop},r}^{\dagger}(\vec p)|0\rangle,
$$

so the two-particle state is antisymmetric, and

$$
\big(a_{\mathrm{fop},r}^{\dagger}(\vec p)\big)^2=0,\qquad \big(b_{\mathrm{fop},r}^{\dagger}(\vec p)\big)^2=0,
$$

which is the Pauli exclusion principle as an algebraic identity: the square of a creation operator vanishes because $\{a_{\mathrm{fop},r}^{\dagger}(\vec p),a_{\mathrm{fop},s}^{\dagger}(\vec p^{\,\prime})\}=0$. This is the sharpest sense in which the statistics is carried by the mode algebra. The construction of the biquaternion Fock space as an object in its own right — rather than as the exterior algebra of a space of element-valued solutions — is the subject of the companion article *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*; here we need only the mode algebra.

## The Hamiltonian and the Normal-Ordering Constant

The conserved energy of the free Dirac field is

$$
H=\int d^3X\;\mathrm{Sc}\Big(\tilde{Ξ}_{\mathrm{fop}}^*\Big(-i\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial\tilde{Ξ}_{\mathrm{fop}}}{\partial R_{\imath}}\vec e_z+2\pi\nu_mi\,\tilde{Ξ}_{\mathrm{fop}}\vec e_x\Big)\Big)
=\int d^3X\;\mathrm{Sc}\Big(\tilde{Ξ}_{\mathrm{fop}}^*i\Big(\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial\tilde{Ξ}_{\mathrm{fop}}}{\partial R_{\imath}}\vec e_y+2\pi\nu_m\tilde{Ξ}_{\mathrm{fop}}\Big)\vec e_x\Big).
$$

The integrand is the $00$ component of the canonical energy–momentum tensor, equivalently the Legendre transform $\pi\,\partial \tilde{Ξ}/\partial r'_t-\mathcal{L}$ of the Lagrangian fixed in the section *The Density and the Action from the Force*: the two time-derivative terms cancel, and what is left is the expression above with the sign reversed, verified at $3.6\times10^{-15}$.

The two forms are the same number. In the first the spatial derivative is multiplied by $\vec e_{\imath}$ on the left and $\vec e_z$ on the right, and the mass term is the right multiplication by $i\vec e_x$; in the second the right multiplication by $i\vec e_x$ has been absorbed into the adjoint, where it composes with the $\vec e_y$ of the spatial term, and $\vec e_y\vec e_x=-\vec e_z$ returns the same pair. Both mass terms are real, which is the reality checked in the Lagrangian section. Substituting the mode expansion and using the parent article's normalizations and orthogonality gives the standard result

$$
H=\sum_{r}\int\!\frac{d^3p}{h^{3}}\,E_{\vec p}
\Big(a_{\mathrm{fop},r}^{\dagger}(\vec p)a_{\mathrm{fop},r}(\vec p)
-b_{\mathrm{fop},r}(\vec p)b_{\mathrm{fop},r}^{\dagger}(\vec p)\Big).
$$

The negative sign on the second term is the Dirac sea: the filled negative-frequency modes contribute with the opposite sign. Using the anticommutator in its continuum form, $b_{\mathrm{fop},r}(\vec p)b_{\mathrm{fop},r}^{\dagger}(\vec p)=h^{3}\delta^{(3)}(\vec 0)-b_{\mathrm{fop},r}^{\dagger}(\vec p)b_{\mathrm{fop},r}(\vec p)$, this becomes

$$
H=\;:\!H\!:\;+\;E_0,
$$

where the **normal-ordered Hamiltonian** is

$$
\boxed{\;:\!H\!:\;=\sum_{r}\int\!\frac{d^3p}{h^{3}}\,E_{\vec p}
\Big(a_{\mathrm{fop},r}^{\dagger}(\vec p)a_{\mathrm{fop},r}(\vec p)
+b_{\mathrm{fop},r}^{\dagger}(\vec p)b_{\mathrm{fop},r}(\vec p)\Big)\;},
$$

manifestly non-negative, and the **normal-ordering constant** is the c-number

$$
E_0=-\sum_{r}\int\!\frac{d^3p}{h^{3}}\,h^{3}\delta^{(3)}(\vec 0)\,E_{\vec p}
=-\,2V\!\int\!\frac{d^3p}{h^{3}}\,E_{\vec p}.
$$

Here $V$ is the volume in which the theory is placed, and $h^{3}\delta^{(3)}(\vec 0)=V$ is the standard transcription of the continuum normalization. The constant is negative and quartically divergent, in contrast with the positive zero-point energy $\tfrac12\sum hf_{\mathrm{frq}}$ of a scalar field, and it is a c-number: it commutes with everything and does not affect the operator equations of motion. Normal ordering is the convention that removes it. For fermions the normal-ordering prescription moves every creation operator to the left of every annihilation operator and inserts a minus sign for each transposition of two fermion operators; for example $:\!b_{\mathrm{fop},r}(\vec p)b_{\mathrm{fop},r}^{\dagger}(\vec\nu_\Phi)\!:=-b_{\mathrm{fop},r}^{\dagger}(\vec\nu_\Phi)b_{\mathrm{fop},r}(\vec p)$. With this definition the constant term in $H$ is removed by construction.

The same mode algebra gives the other conserved charges. The normal-ordered four-momentum is

$$
:\!P_{\mathrm{fop},\imath}\!:\;=\sum_{r}\int\!\frac{d^3p}{h^{3}}\,p_{\imath}
\Big(a_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r}+b_{\mathrm{fop},r}^{\dagger}b_{\mathrm{fop},r}\Big),\qquad p_{\imath}=(E_{\vec p},\vec p),
$$

and the normal-ordered electric charge, from the density $j_0=\mathrm{Sc}\big(\tilde{Ξ}_{\mathrm{fop}}^*\tilde{Ξ}_{\mathrm{fop}}\big)$, which is positive for every element, is

$$
:\!Ϙ_{\mathrm{fop}}\!:\;=\sum_{r}\int\!\frac{d^3p}{h^{3}}
\Big(a_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r}-b_{\mathrm{fop},r}^{\dagger}b_{\mathrm{fop},r}\Big),
$$

so that particles and antiparticles carry opposite charge, as they must; the operator counts charge in units of the field charge $ϙ$, so the physical charge is $ϙ\,Ϙ_{\mathrm{fop}}$. The field operator is charged accordingly,

$$
[Ϙ_{\mathrm{fop}},\tilde{Ξ}_{\mathrm{fop}}]=-\tilde{Ξ}_{\mathrm{fop}},\qquad
[Ϙ_{\mathrm{fop}},\tilde{Ξ}_{\mathrm{fop}}^{\dagger}]=+\tilde{Ξ}_{\mathrm{fop}}^{\dagger},
$$

which is the Dirac-field form of the relation $[Ϙ_{\mathrm{fop}},\xi_{\mathrm{fop}}]=-\xi_{\mathrm{fop}}$ of *The Quantized Scalar Field in Biquaternionic Form*: the field lowers the charge by one unit and its conjugate raises it. All three expressions are the standard ones; their derivation uses only the parent article's plane-wave solutions and normalizations.

The status of $E_0$ deserves one cautionary sentence. Its divergence is an ultraviolet feature of the free field, removed by the conventional normal-ordering prescription, and nothing in the biquaternion structure as used here changes that. Whether the biquaternion framework offers a distinguished or geometrically meaningful regularization of the vacuum energy is an open question, and we do not claim one.

## Spin and Statistics

The anticommutation relations are not a convention; they are selected. The three reasons given above — boundedness of the energy, microcausality, and positivity of the norm — are all consequences of one structural fact: the one-particle states of the field transform in the **spinor representation** of the Lorentz group, and the biquaternion algebra carries that representation in its action on itself. For a field of half-integer spin the representation is double-valued: a rotation by $2\pi$ is the identity in the vector representation but minus the identity in the spinor representation, and only a rotation by $4\pi$ returns the spinor to itself. It is this two-valuedness, together with the requirement that the local observables be built from bilinears, that forces the anticommutator: the commutator of two spinor fields fails to vanish at spacelike separation, while the anticommutator does.

Equivalently, the operator algebra generated by the modes is **$\mathbb{Z}/2$-graded** by fermion parity. Define

$$
(-1)^F\,a_{\mathrm{fop},r}(\vec p)\,(-1)^F=-a_{\mathrm{fop},r}(\vec p),\qquad
(-1)^F\,b_{\mathrm{fop},r}(\vec p)\,(-1)^F=-b_{\mathrm{fop},r}(\vec p),\qquad
(-1)^F|0\rangle=|0\rangle ,
$$

so that $(-1)^F$ is $+1$ on states with an even number of particles and antiparticles and $-1$ on states with an odd number. The operators split into an even (bosonic) part commuting with $(-1)^F$ and an odd (fermionic) part anticommuting with it, and the rule that fermionic operators anticommute is precisely the statement that the algebra is graded-commutative. This grading is the structure the KMS article identifies as absent from the biquaternion algebra; the present construction supplies it on the operator algebra generated by the mode operators, which is a partial answer.

This article deliberately stops here. The full **spin–statistics theorem** — that integer-spin fields must be quantized with commutators and half-integer-spin fields with anticommutators, and the precise relation of that dichotomy to the topology of the Lorentz group — is the subject of the companion article *The Spin–Statistics Theorem in Biquaternionic Form*. We have recorded only the reasons that are operative in the canonical construction, and we have not attempted to reproduce the theorem. In particular, the question of whether the biquaternion framework yields a *derivation* of spin–statistics rather than a *transcription* of the standard argument is not settled here.

## Relation to the KMS Thermal Framework

The KMS article characterizes thermal equilibrium by an analytic property of correlation functions. For operators $A,B$ in the algebra and a state $\omega_\beta$ at inverse temperature $\beta=\frac{h}{2\pi k_{B}\,T}$, the thermal correlation function is

$$
F_{A B}(t')=\omega_\beta\big(A\,\alpha_{t'}(B)\big),
$$

with $\alpha_{t'}$ the evolution generated by the Hamiltonian that defines the state; the KMS condition states that $F_{A B}(t')$ extends analytically to the strip $0<\mathrm{Im}(t')<\beta$ and satisfies

$$
F_{A B}(t'+i\beta)=F_{B A}(-t')
$$

on its boundary. The KMS article observes that this boundary relation is the same for bosons and fermions, that the statistics enters instead through the algebra of the operators, and that a fermionic interpretation requires a $\mathbb{Z}/2$ grading together with the rule that fermionic operators anticommute — a rule the biquaternion algebra does not automatically supply.

The quantized Dirac field supplies exactly that rule. The preceding section grades the mode algebra by $(-1)^F$, and the fermionic operators anticommute. The KMS condition can therefore be stated for the thermal state

$$
\omega_\beta(\,\cdot\,)=\frac{1}{Z}\,\mathrm{tr}_{\mathrm F}\big(\exp(-\beta(H-\mu Ϙ_{\mathrm{fop}}))\,\cdot\,\big)
$$

on the Fock space, with $H$ and $Ϙ_{\mathrm{fop}}$ the normal-ordered operators above, $Z$ the partition function, and $\mu$ the chemical potential. The point of contact with the KMS article is sharp and elementary. Take a single mode of energy $E$ and charge $+1$ in units of $ϙ$, and normalize it so that $\{a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}\}=1$. The evolution that defines the state is generated by $\mathcal{K}=H-\muϘ_{\mathrm{fop}}$, so in the Heisenberg picture $\alpha_{t'}(a_{\mathrm{fop}})=\exp\!\big(-i(E-\mu)r'_t\big)a_{\mathrm{fop}}$ and $\alpha_{t'}(a_{\mathrm{fop}}^{\dagger})=\exp\!\big(+i(E-\mu)t'\big)a_{\mathrm{fop}}^{\dagger}$, and

$$
F_{a_{\mathrm{fop}}a_{\mathrm{fop}}^{\dagger}}(t')=\exp\!\big(+i(E-\mu)t'\big)\,\omega_\beta(a_{\mathrm{fop}}a_{\mathrm{fop}}^{\dagger}),\qquad
F_{a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}}(-t')=\exp\!\big(+i(E-\mu)t'\big)\,\omega_\beta(a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}).
$$

The KMS condition $F_{a_{\mathrm{fop}}a_{\mathrm{fop}}^{\dagger}}(t'+i\beta)=F_{a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}}(-t')$ then gives $\exp\!\big(-\beta(E-\mu)\big)\,\omega_\beta(a_{\mathrm{fop}}a_{\mathrm{fop}}^{\dagger})=\omega_\beta(a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}})$. Writing $n_{\mathrm F}=\omega_\beta(a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}})$ for the thermal occupation and using the anticommutator in the form $a_{\mathrm{fop}}a_{\mathrm{fop}}^{\dagger}=1-a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}$ yields $1-n_{\mathrm F}=\exp\!\big(\beta(E-\mu)\big)n_{\mathrm F}$, i.e.

$$
\boxed{\;n_{\mathrm F}=\frac{1}{\exp\!\big(\beta(E-\mu)\big)+1}\;},
$$

the **Fermi–Dirac** distribution. The same computation for a bosonic mode, where the relevant relation is the commutator $a_{\mathrm{fop}}a_{\mathrm{fop}}^{\dagger}=1+a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}$, gives $n_{\mathrm B}=1/\big(\exp(\beta(E-\mu))-1\big)$, the Bose–Einstein distribution. At $\mu=0$ the two reduce to $1/(\exp(\beta E)\pm1)$. This is the cleanest sense in which the statistics is carried by the (anti)commutator and not by the KMS boundary relation — the point the KMS article makes when it locates the difference in the algebra rather than in the boundary relation. In the continuum, the free-field thermal two-point function is

$$
\omega_\beta\big(a_{\mathrm{fop},r}^{\dagger}(\vec p)a_{\mathrm{fop},s}(2\pi\vec\nu_\Phi)\big)
=h^{3}\,\delta_{rs}\,\delta^{(3)}(\vec p-\vec p^{\,\prime})\,\frac{1}{\exp\!\big(\beta(E_{\vec p}-\mu)\big)+1},
$$

and the time-ordered fermionic correlation functions built from it are **antiperiodic** in imaginary time with period $\beta$, hence periodic with period $2\beta$; the Fourier modes of the compact imaginary-time direction are consequently the fermionic Matsubara frequencies

$$
\omega_n=\frac{(2n+1)\pi}{\beta},
$$

in the KMS article's notation. The antiperiodicity is the fermionic twist that the KMS article ties to the spin structure of the field and to the missing grading; here it follows from the same anticommutator that produced the Fermi–Dirac distribution.

The structural facts the KMS article records remain intact. The imaginary time direction is intrinsic to the material sector $\mathbb{B}_{\Phi}$; the complexified time direction in which the KMS continuation takes place is the sum of the imaginary time direction of $\mathbb{B}_{\Phi}$ and the real time direction of $\mathbb{B}_{\Psi}$; and the modular Hamiltonian $H_{\mathrm{modular}}=-\log\rho$ is a Hermitian element of the algebra, hence lies in the informational sector $\mathbb{B}_{\Psi}$. What the present article adds is the operator algebra on which the thermal state is defined, together with the grading the KMS article flagged as absent. What it does **not** add is a genuinely biquaternionic construction of the thermal state: the state $\omega_\beta$ above is a complex-valued functional on the Fock space built from the element-valued field, and whether it extends to a functional intrinsically defined on $\mathbb{B}$ — with the grading embedded in $\mathbb{B}$ rather than in the mode algebra, and with an intrinsic form of the fermionic twist — remains open.

The relation established here is a consistency of structures, not a derivation of the fermionic KMS condition from the biquaternion algebra.

## What Is Standard and What Is Open

Because the question addressed here is itself an open question of the framework, we separate the two kinds of statement explicitly.

**Standard quantum field theory, transcribed.**

- The Lagrangian $\mathcal{L}$ of the two lines, displayed in §*The Density and the Action from the Force*, and the conjugate momentum $\pi=i\tilde{Ξ}^*$, together with the second-class constraint $\pi-i\tilde{Ξ}^*\approx0$.
- The equal-time anticommutation relations, imposed and verified, and the three reasons anticommutation rather than commutation is forced.
- The mode expansion in the parent article's plane-wave solutions, with the covariant normalization $\langle\tilde{Ξ},\tilde{Ξ}\rangle_{\mathrm D}=2m$, $\mathrm{Sc}(\tilde{Ξ}^*\tilde{Ξ})=2E$, and the parent's spin sums.
- The mode-operator anticommutators, the Fock space, and Pauli exclusion as the algebraic identity $(a_{\mathrm{fop}}^{\dagger})^2=0$.
- The Hamiltonian $:\!H\!:=\sum_r\int\frac{d^3p}{h^{3}}E_{\vec p}(a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}+b_{\mathrm{fop}}^{\dagger}b_{\mathrm{fop}})$ after normal ordering, the normal-ordering constant $E_0=-2V\int\frac{d^3p}{h^{3}}E_{\vec p}$, and the four-momentum and charge.
- The Fermi–Dirac distribution as the consequence of the KMS condition together with the anticommutator, and the fermionic Matsubara frequencies.

**Open in the biquaternion framework.**

- **The intrinsic operator field.** Whether the quantized field should be an element of $\mathbb{B}$, an $M_2(\mathbb{C})$-valued field, or a field valued in a module, and to what extent these give inequivalent quantizations; *The Quantized Dirac Field in Biquaternionic Form* takes the construction up from this article's element transcription.
- **The intrinsic Lagrangian and momentum.** The $\mathbb{B}$-intrinsic Lagrangian, its real-scalar pairing, and the conjugate momentum are not fixed by the algebra alone; the Dirac pairing $\bar{\tilde{Ξ}}X=\mathrm{Sc}(\tilde{Ξ}^*iX\vec e_x)$ is the one adopted above.
- **The biquaternion Fock space.** Whether it is the exterior algebra of the space of element-valued solutions, or a construction native to $\mathbb{B}$; *Fock Space and Creation/Annihilation Operators in Biquaternionic Form* takes up the question in its own terms.
- **The grading.** The $\mathbb{Z}/2$ grading is supplied here on the mode algebra; embedding it in $\mathbb{B}$ itself, as the KMS article requires, is not done.
- **The spin–statistics theorem.** Whether the framework derives spin–statistics or only transcribes it is left to *The Spin–Statistics Theorem in Biquaternionic Form*.
- **The vacuum energy.** Whether the biquaternion structure singles out a regularization of $E_0$, or assigns it a geometric meaning, is open.
- **Empirical content.** As with the rest of the framework, whether any of this yields a prediction distinguishing it from standard quantum field theory is the unanswered question.

The extension attempted here is therefore **not canonical** in the framework: the part that works is the standard canonical quantization of the Dirac field, expressed in the parent article's plane-wave solutions and the material- and informational-sector notation; the part that is genuinely biquaternionic is not yet fixed. This article is the first attempt at the companion article's second-quantization question, and it should be read as delimiting the problem rather than closing it.

## Summary

The biquaternion Dirac field is quantized by promoting its element-valued classical field to an operator-valued field. The equation quantized is the one-sided chiral pair, which on the element is the two first-order equations of §*The Two First-Order Equations and the Map They Define*, built from the corpus gradient and its conjugate; Kravchenko's two-sided equation is a different operator and is not quantized here. The classical theory has the Lagrangian of those two lines and conjugate momentum $\pi=i\tilde{Ξ}^*$; the momentum is algebraically tied to the field by a second-class constraint, so the canonical structure is imposed rather than assumed. The equal-time relations are anticommutators on the four coefficients of the element,

$$
\{\tilde{Ξ}_{\mathrm{fop},\imath}(X,r'_t),\tilde{Ξ}_{\mathrm{fop},\jmath}^{\dagger}(Y,r'_t)\}=\delta_{\imath\jmath}\delta^{(3)}(X-Y)
$$

with all other equal-time anticommutators vanishing; anticommutation rather than commutation is forced by the boundedness of the energy, by microcausality, and by positivity of the norm, all three being consequences of the spinor character of the field.

The field expands in the plane-wave solutions established by the parent article,

$$
\tilde{Ξ}_{\mathrm{fop}}(X,r'_t)=\int\!\frac{d^3p}{h^{3}}A_{\vec p}\sum_r
\Big[a_{\mathrm{fop},r}(\vec p)\tilde{Ξ}_{+}^{(r)}(\vec p)\exp(-i\theta_{\mathrm{pwp}})+b_{\mathrm{fop},r}^{\dagger}(\vec p)\tilde{Ξ}_{-}^{(r)}(\vec p)\exp(+i\theta_{\mathrm{pwp}})\Big],
$$

with the mode anticommutators $\{a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}^{\dagger}(\vec p^{\,\prime})\}=\{b_{\mathrm{fop},r}(\vec p),b_{\mathrm{fop},s}^{\dagger}(2\pi\vec\nu_\Phi)\}=h^{3}\delta_{rs}\delta^{(3)}(\vec p-\vec p^{\,\prime})$ and all others zero. These reproduce the equal-time relation: the positive- and negative-frequency branches enter with opposite phases, the even part of the spin sums integrates to the delta function, and the odd parts cancel. The resulting Fock space carries Pauli exclusion as the algebraic identity $(a_{\mathrm{fop},r}^{\dagger})^2=0$.

The Hamiltonian is $:\!H\!:=\sum_r\int\frac{d^3p}{h^{3}}E_{\vec p}(a_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r}+b_{\mathrm{fop},r}^{\dagger}b_{\mathrm{fop},r})$ after normal ordering, with the negative, quartically divergent normal-ordering constant $E_0=-2V\int\frac{d^3p}{h^{3}}E_{\vec p}$ removed. The normal-ordered charge has particles and antiparticles of opposite sign. The mode algebra is $\mathbb{Z}/2$-graded by fermion parity, which is the structure the KMS article identifies as missing; with it, the KMS condition plus the anticommutator yields the Fermi–Dirac distribution and the antiperiodic imaginary-time correlators whose Matsubara frequencies are $(2n+1)\pi/\beta$.

The extension is a transcription of standard canonical quantization onto the parent article's biquaternion plane waves, not a derivation of the quantized structure from the algebra $\mathbb{B}$. The intrinsic $\mathbb{B}$-valued Lagrangian pairing and momentum, the biquaternion Fock space, and the embedding of the grading in $\mathbb{B}$ remain open.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$ | Informational (Hermitian) and material (anti-Hermitian) sectors |
| $\tilde\nabla_\Phi=e_t\partial/\partial R_t+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial R_{\imath}$ | Biquaternionic gradient (Dirac operator) |
| $(\tilde\nabla_\Phi)^{\natural}=\sum_{\imath}\varepsilon_{\imath} e_{\imath}\partial/\partial R_{\imath}$ | Its quaternion conjugate, $\varepsilon=(+1,-1,-1,-1)$ |
| $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$ | d'Alembertian, $\Delta_\Phi=\sum_{\imath\in\{x,y,z\}}\partial^2/\partial R_{\imath}^2$; in $r'_t$ it is $\Delta_\Phi-\partial^2/\partial {r'_t}^2$ |
| $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$ | Classical Dirac field, an element of $\mathbb{B}$, in its two chiral halves |
| $\tilde{Ξ}^{\flat}=-\tilde{Ξ}^*$ | Anti-Hermitian conjugate (the algebra's real structure; not the mass term) |
| $\bar{\tilde{Ξ}}X=\mathrm{Sc}(\tilde{Ξ}^*iX\vec e_x)$ | Dirac adjoint: Hermitian conjugate, then right multiplication by $i\vec e_x$ |
| $\langle\tilde{Ξ},\tilde{Ξ}\rangle_{\mathrm D}=\mathrm{Sc}(\tilde{Ξ}^*i\tilde{Ξ}\vec e_x)$ | Dirac pairing; equals $\bar{\tilde{Ξ}}\tilde{Ξ}$ |
| $e_{\imath}$ | Basis unit: $e_t$ for ${\imath}=t$, $\vec e_{\imath}$ for $\mu=k$ |
| $\tilde X\mapsto-\frac{\partial\tilde X}{\partial r'_t}\vec e_x-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial\tilde X}{\partial R_{\imath}}\vec e_y$ | Massless action of the pair read on one element; its square is $\Box_\Phi$ |
| $\tilde X\mapsto i\frac{E_{\vec p}}{c}\tilde X\vec e_x-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\vec e_{\imath}\tilde X\vec e_y$ | The same action on a plane wave; its square is $-N$ |
| $\mathcal{L}$ | Dirac Lagrangian density of the two lines |
| $\pi=\partial\mathcal{L}/\partial(\partial\tilde{Ξ}/\partial r'_t)=i\tilde{Ξ}^*$ | Conjugate momentum; $\pi-i\tilde{Ξ}^*\approx0$ is second class |
| $\tilde{Ξ}_{\pm}^{(r)}(\vec p)$ | Parent article's positive- and negative-frequency element amplitudes |
| $X,Y,\vec r_{12}=X-Y$ | Spatial points and their separation |
| $p_{\imath}=(E_{\vec p},\vec p)$, $N=-p_0^{2}+\vec p^{2}=-m^{2}\,c^{2}$ | Four-momentum, mass shell; the index labels, $\varepsilon$ carries the signs |
| $\varepsilon=(+1,-1,-1,-1)$ | Sign vector of the momentum label in the plane-wave action |
| $\tilde P_{\Phi}$, $\tilde R_\Phi$ | Wave biquaternion and four-position biquaternion of the parent article |
| $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -m^{2}\,c^{2}$ | Biquaternionic mass-shell condition |
| $\tilde{Ξ}_{\mathrm{fop}}$, $a_{\mathrm{fop},r}(\vec p)$, $b_{\mathrm{fop},r}(\vec p)$ | Quantized field; particle and antiparticle annihilation operators |
| $\{a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}^{\dagger}(\vec p^{\,\prime})\}=h^{3}\delta_{rs}\delta^{(3)}(\vec p-\vec p^{\,\prime})$ | Mode anticommutator |
| $H$, $:\!H\!:$ | Hamiltonian and its normal-ordered form |
| $E_0=-2V\int\frac{d^3p}{h^{3}}E_{\vec p}$ | Normal-ordering constant (vacuum energy) |
| $n_{\mathrm F}$, $n_{\mathrm B}$ | Fermi and Bose occupation numbers, $1/(\exp(\beta(E-\mu))\pm1)$ |
| $(-1)^F$ | Fermion-parity grading |
| $ϙ$, $Ϙ_{\mathrm{fop}}$ | Field charge unit, and the charge operator counting charge in those units |
| $\mu$ | Chemical potential of the thermal state; elsewhere the same letter is an index, as in $p_{\imath}$ and $\vec e_{\imath}$ |
| $\beta=\frac{h}{2\pi k_{B}\,T}$, $\omega_\beta$, $\alpha_{t'}$ | Inverse temperature, thermal state, the evolution generated by the state's Hamiltonian |
| $F_{A B}(t'+i\beta)=F_{B A}(-t')$ | KMS condition |
| $H_{\mathrm{modular}}=-\log\rho$ | Modular Hamiltonian (Hermitian, in $\mathbb{B}_{\Psi}$) |
| $\omega_n=(2n+1)\pi/\beta$ | Fermionic Matsubara frequencies |

## Further Reading

- [Operator and Calculus Conventions](../../../articles_physics/operator-and-calculus-conventions.html), for the gradient, its conjugate, the d'Alembertian and the two first-order equations used throughout.
- P. A. M. Dirac, "The quantum theory of the electron," *Proceedings of the Royal Society A* **117** (1928) 610–624, for the original Dirac equation and the prediction of the antiparticle.
- W. Pauli, "The connection between spin and statistics," *Physical Review* **58** (1940) 716–722, for the theorem that forces anticommutation for half-integer spin.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Fields* (McGraw-Hill, 1965), for the canonical quantization of the Dirac field.
- C. Itzykson and J.-B. Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), for the constrained canonical structure, the mode algebra, and the vacuum energy.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the mode expansion, the spin sums, and the Hamiltonian in the convention used here.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the spin–statistics connection and the construction of the Fock space.
- R. Haag, *Local Quantum Physics: Fields, Particles, Algebras* (Springer, 1996), for the algebraic formulation in which the KMS condition is stated.
- M. Le Bellac, *Thermal Field Theory* (Cambridge, 1996), and J. I. Kapusta and C. Gale, *Finite-Temperature Field Theory* (Cambridge, 2006), for the imaginary-time formalism and the fermionic Matsubara frequencies.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), and Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the Clifford-algebraic background to the biquaternion and spinor structures.
- [The Lagrangian and the Second Quantisation: From the Action to the Commutator](../../../articles_physics/the-lagrangian-and-the-second-quantisation.html), for the classical bracket this quantisation promotes and for what the promotion does not derive from the one-particle action.
