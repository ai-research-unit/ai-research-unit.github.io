# __Canonical Quantization of the Rarita–Schwinger Field from the Vector Carrier and the Dirac Field__

## Introduction

The Rarita–Schwinger field is the field of spin $\tfrac32$: a vector-spinor $\tilde{Ξ}_{\imath}$, carrying one Lorentz vector index and one Dirac spinor index, subject to the constraint that its trace vanish. As a classical field equation the Rarita–Schwinger equation is the subject of the companion article *The Rarita–Schwinger Equation: Spin Three-Halves from the Vector Carrier and the Dirac Field*; the present article takes that equation as given and develops the **canonical quantization** of the field in the biquaternion framework: the constraint structure, the mode expansion, the anticommutators, the count of physical polarizations, and the local symmetry and the ghost structure of the massless case.

**Units.** Throughout, a four-momentum is $(p_0,\vec p)$ with $p_0=E/c$, the mass shell is $E^2=\vec p^{\,2}c^2+m^{2}\,c^{4}$, and every mass enters through the mass wave number $\nu_m=\frac{mc}{h}$.

The biquaternion framework is well suited to this field, because the two indices of $\tilde{Ξ}_{\imath}$ correspond to the two kinds of object the framework distinguishes. The vector index carries the **material** vector representation, which the article on integer-spin quantization identifies with the adjoint action on the vector part $V\subset\mathbb{B}_{\Phi}$; the spinor index carries the representation that the Dirac article identifies as the spin-$\tfrac12$ carrier. The Rarita–Schwinger field is therefore the tensor product of the two, and its decomposition is the framework's own:

$$
\boxed{\;1\otimes\tfrac12=\tfrac32\oplus\tfrac12,
\qquad
3\cdot 2=4+2\;},
$$

so that the tensor product of the material vector with the spinor contains a spin-$\tfrac32$ piece and a spin-$\tfrac12$ piece, and the trace constraint removes the latter. The same pattern appears for the graviton, where the symmetric square of the material triplet decomposes as $0\oplus2$ with $6=1+5$, and the trace-free part is the spin-two carrier of dimension five. In both cases the antisymmetrized kinetic structure carries the top spin and a trace removes the lower component; for the half-integer field the trace is taken with the frame basis operators, and it is the constraint that makes the field irreducible.

The article is organized as follows. The field and its frame are fixed first, and every display is then written as an action on an element; three composites are then named once — the Dirac contraction, its Fourier symbol, and the trace spinor — so that no display of the body repeats a sum. The gamma dictionary is collected once, in *The Legacy Pauli Gamma Formulation* at the end, so that no display of the body needs a gamma. The chiral pair, the constraint, and the consequence that transversality follows from the two are stated next, and the projector onto the traceless part is constructed and verified. The local symmetry of the massless case and the second-class structure of the massive case are contrasted. The canonical quantization is then carried out: momenta, Dirac brackets, anticommutators, the mode expansion, and the fermionic Fock space. The propagator and the choice of representative are recorded, the biquaternion interpretation of the decomposition is developed, and the article closes with the accounting of what the algebra supplies and what is imported.

- Companion article *The Rarita–Schwinger Equation: Spin Three-Halves from the Vector Carrier and the Dirac Field*, for the classical equation, the chiral pair, and the rest-frame reduction.
- Companion article *The Dirac Equation in Biquaternionic Form*, for the spinor carrier and the frame basis operators.
- Companion article *Canonical Quantization of the Biquaternion Maxwell Field*, for the massless connection whose structure the massless Rarita–Schwinger case generalizes.
- Companion article *The Spin–Statistics Theorem in Biquaternionic Form*, for the fermionic quantization of half-integer-spin fields.

## The Field, Its Constraint, and Transversality

### The Field and Its Frame Operators
The field is a vector-spinor: four components $\tilde{Ξ}_{\imath}$, each an element of $\mathbb{B}$. The vector index is carried by the **frame basis operators** of *Matrix Representations Conventions*: the basis operator of the coordinate $x_{\imath}$ is $iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}$, with $\mathrm{spt}(t)=x$ and $\mathrm{spt}(\varsigma_{\mathrm{spt}})=y$, and its action on an element is

$$
\tilde{Ξ}\longmapsto i\,e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)} .
$$

The basis operator of the time component is therefore the single right multiplier $\tilde{Ξ}\mapsto i\tilde{Ξ}\vec e_x$, and the basis operator of a spatial component is the two-sided action $\tilde{Ξ}\mapsto i\vec e_{\imath}\tilde{Ξ}\vec e_y$. The label of a basis operator is the coordinate index of its left multiplier, and it is written low. The four actions anticommute up to the sign vector: two of them composed in the two orders multiply the left factors and the right factors in opposite orders, so the two compositions add to $2\varepsilon_{\imath}\delta_{\imath\jmath}$ times the identity action, with $\varepsilon=(1,-1,-1,-1)$ the plain weight of the product. The two imaginary units of a pair of basis operators are multiplied to $-1$ wherever a pair is composed, so the displays below carry the product of the invertibles and never a double $i$. No index is raised, and every contraction of two low indices carries the sign vector.

Two composites recur often enough to name once. They are sums and contractions rather than single basis operators, so they carry letters where no frame basis operator does. The first is the **Dirac contraction**, the pair of *Operator and Calculus Conventions* read on the module, written for the derivative and for the momentum,

$$
\mathcal{D}\tilde{Ξ}:=-\sum_{\imath}\varepsilon_{\imath}\,e_{\imath}\frac{\partial\tilde{Ξ}}{\partial x_{\imath}}\vec e_{\mathrm{spt}(\imath)},
\qquad
\mathcal{D}_p\tilde{Ξ}:=\sum_{\imath}\varepsilon_{\imath}\,i\,e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)}\,p_{\imath} ,
$$

with $\mathcal{D}^2=\Box_\Phi$ and $\mathcal{D}_p^2=-N$, which is $-m^{2}c^{2}$ on the mass shell, $N=\langle\tilde P_\Phi\rangle_{\natural}$ being the norm of the four-momentum; the minus sign of $\mathcal{D}$ is the product of the imaginary unit of the frame basis operator and the one the Dirac operator carries, $i\cdot i=-1$, and $\mathcal{D}_p$ keeps the single one of the basis operator. The letter is not the pair glyph: the pair is the two lines above, and $\mathcal{D}$ is those two lines read on the module, where the right multiplication of one line is the left multiplication of the other; it is therefore one operator on the module and no operator on $\mathbb{B}\oplus\mathbb{B}$, and it is not written with a pair glyph. The second is the **trace spinor** of a vector-spinor, the metric contraction of its vector index with the frame basis operators,

$$
\Sigma(\tilde{Ξ}):=\sum_{\imath}\varepsilon_{\imath}\,i\,e_{\imath}\,\tilde{Ξ}_{\imath}\,\vec e_{\mathrm{spt}(\imath)} .
$$

It is the spinor the companion article writes $S$; the letter $\Sigma$ is used here so as not to collide with the spinor carrier $S$ of the Dirac article.

### The Equations

The spinor index is the carrier of the Dirac article, and the field equation is the **chiral pair**: for each $\mu$,

$$
\boxed{\;
\tilde\nabla_\Phi\tilde{Ξ}_{\imath,R}=2\pi\nu_m\tilde{Ξ}_{\imath,L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{\imath,L}=2\pi\nu_m\tilde{Ξ}_{\imath,R}
\;}
$$

with $\tilde{Ξ}_{\imath}=\tilde{Ξ}_{\imath,L}+\tilde{Ξ}_{\imath,R}$. The two equations are the two values of the chirality subscript, not two independent dynamics: the first couples the gradient to the right-chiral value, the second the conjugate gradient to the left-chiral value, and the conjugation $\natural$ is what exchanges the two. This is the two-sided operator theorem of *Operator and Calculus Conventions*: a right action on $\tilde{Ξ}$ is a left action on $\tilde{Ξ}^{\natural}$, so the pair is complete as written and no second field is needed. The chirality basis operator acts by $\tilde{Ξ}\mapsto-i\tilde{Ξ}\vec e_z$, and it anticommutes with the four frame basis operators: each basis operator therefore carries one value into the other, which is what makes the pair a two-sided form of a single equation rather than two dynamics. Here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length.

On the spinor module the pair is transcribed as the **basis operator equation**

$$
\bigl(\mathcal{D}-2\pi\nu_m\bigr)\tilde{Ξ}_{\imath}=0 ,
$$

with the contraction of the preceding paragraph. The two imaginary units — the one of the frame basis operator and the one the operator carries — are already multiplied to $-1$ inside $\mathcal{D}$, so the display carries no $i$; the minus sign of $\mathcal{D}$ *is* that product. What remains is a plain two-sided contraction. The single equation is the transcription of the pair, not a second equation: the operator multiplies on both sides, and its action on the two chiral values is the pair above. The companion article states the same equivalence from the classical side, and *The Legacy Pauli Gamma Formulation* reads $\mathcal{D}$ in the gamma notation.

The field is irreducible only with the **trace constraint**

$$
\boxed{\;\Sigma(\tilde{Ξ})=\sum_{\imath}\varepsilon_{\imath}\,i\,e_{\imath}\,\tilde{Ξ}_{\imath}\,\vec e_{\mathrm{spt}(\imath)}=0.\;}
$$

The constraint is not an equation of motion; it removes the spin-$\tfrac12$ components that a bare vector-spinor would contain. The fully antisymmetric form of the Rarita–Schwinger equation — the antisymmetrized triple contracted with the derivative and the antisymmetrized pair multiplying the mass — is the Lagrangian origin of the system. For $m\neq0$ it implies the component equation and the trace constraint, and the pair and the constraint displayed above are the reduced form; the companion article gives the reduction. For quantization the pair and the constraint are the starting point.

In the algebra the weighted trace is one element: multiplying it on the left by the invertible basis operator $\tilde{Ξ}\mapsto i\tilde{Ξ}\vec e_x$ gives $\tilde{Ξ}_{0}-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\tilde{Ξ}_{\imath}\vec e_z$, so the constraint is that single element, and the element needs no frame once the frame has been used to state it. The weight is not optional: the projector below annihilates the weighted contraction, and the same sum without the sign vector is not annihilated by it.

### Transversality from the Constraint

Apply the trace map to the momentum-space field equation. What does the work is one identity, and it follows from the anticommutation relation of the frame basis operators: for every vector-spinor,

$$
\Sigma\bigl(\mathcal{D}_p\tilde{Ξ}\bigr)=2\,p\cdot\tilde{Ξ}-\mathcal{D}_p\,\Sigma(\tilde{Ξ}),
$$

the trace of the operator times the field being the divergence of the field minus the operator applied to the trace. The field equation is $(\mathcal{D}_p-mc)\tilde{Ξ}_{\imath}=0$, so its trace is

$$
m\,\Sigma(\tilde{Ξ})=\Sigma\bigl(\mathcal{D}_p\tilde{Ξ}\bigr)=2\,p\cdot\tilde{Ξ}-\mathcal{D}_p\,\Sigma(\tilde{Ξ}) ,
\qquad\text{that is}\qquad
2\,p\cdot\tilde{Ξ}=\bigl(\mathcal{D}_p+ mc\bigr)\Sigma(\tilde{Ξ}) .
$$

The divergence of the field is therefore the trace spinor propagated by the field operator, and it vanishes when the trace does. Hence the constraint and the field equation together imply the **transversality** condition

$$
\boxed{\;p\cdot\tilde{Ξ}:=\sum_{\imath}\varepsilon_{\imath} p_{\imath}\tilde{Ξ}_{\imath}=0\;},
$$

which is not independent but follows from the two. The identity and the implication were verified with explicit $4\times4$ matrices of the frame basis operators, with $p$ on shell: the identity to machine precision, and $p\cdot\tilde{Ξ}=0$ on every solution of the equation and the constraint.

### The Projector onto the Traceless Part

The constraint is imposed by the projector, defined by its action on a vector-spinor,

$$
(P\tilde{Ξ})_{\imath}:=\tilde{Ξ}_{\imath}-\tfrac14\,i\,e_{\imath}\,\Sigma(\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)},
$$

the second term being the frame basis operator of $\mu$ applied to the trace spinor. Its entries are read from the action whenever a display needs them, $(P\tilde{Ξ})_{\imath}=\sum_{\jmath}\varepsilon_{\jmath} P_{\imath\jmath}\tilde{Ξ}_{\jmath}$.

The trace of the projected field vanishes. The second term of $\Sigma(P\tilde{Ξ})$ carries the basis operator of $\mu$ twice in a row, and the square of a basis operator is $\varepsilon_{\imath}$ times the identity; with the weight in front the product is $\varepsilon_{\imath}^2=1$, so each of the four terms subtracts exactly one quarter of the trace:

$$
\Sigma(P\tilde{Ξ})=\Sigma(\tilde{Ξ})-\tfrac14\sum_{\imath}\varepsilon_{\imath}\,i\,e_{\imath}\bigl(i\,e_{\imath}\,\Sigma(\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)}\bigr)\vec e_{\mathrm{spt}(\imath)}=\Sigma(\tilde{Ξ})-\Sigma(\tilde{Ξ})=0 .
$$

The projector is idempotent, and the proof is the line above read twice: its output has no trace, so applying it to that output subtracts nothing. It annihilates the trace on either side of its two indices, and both annihilations are the same square of a basis operator.

The rank of the projector on the sixteen components of the vector-spinor is

$$
\boxed{\;\mathrm{rank}\,P = 12 = 16-4\;},
$$

verified by Gaussian elimination over the complex numbers, so that the trace constraint removes exactly a four-component spinor from the sixteen components of the vector-spinor.

## Local Symmetry: Massless and Massive

### The Massless Case

When $m=0$ the Rarita–Schwinger field has a local symmetry,

$$
\tilde{Ξ}_{\imath} \;\longmapsto\; \tilde{Ξ}_{\imath}+\partial/\partial x_{\imath}\,\epsilon ,
$$

with $\epsilon$ an arbitrary spinor parameter. The transformation changes $\tilde{Ξ}_{\imath}$ by a gradient of a spinor, and it is the spin-$\tfrac32$ analogue of the local rotation of the vector field. The two objects are preserved for different reasons. The field equation survives for every $\epsilon$, because the kinetic structure is antisymmetric in the derivative index and the two derivatives of the gradient commute. The trace constraint survives only when the parameter satisfies the massless Dirac equation, $\mathcal{D}\epsilon=0$, since the gradient shifts the trace by $\mathcal{D}\epsilon$. The local symmetry is a **first-class** structure: the primary constraint $\pi_0\approx0$ and the divergence constraint $\partial\cdot\pi\approx0$ are first class, the trace condition is a choice of representative that meets each orbit once, and the physical content is the quotient of the constraint surface by the orbits. The trace condition is the analogue of the Lorentz condition, and it leaves a residual redundancy whose quantization requires Faddeev–Popov ghosts — Grassmann-even (commuting) **spinor** ghosts, in the Dirac representation of the parameter of the local transformation. The physical states are the two helicities $\pm\tfrac32$; the helicities $\pm\tfrac12$ that the massless field would otherwise carry are removed by the local symmetry, exactly as the longitudinal and timelike states of the massless vector are removed.

### The Count of Physical States

The component counting makes the role of the constraints explicit. A vector-spinor has sixteen complex components. The trace constraint removes four, leaving twelve; the transversality condition $p\cdot\tilde{Ξ}=0$ removes a further four on shell, leaving eight; the first-order field equation halves the remaining eight, leaving four, which are the four polarizations of the massive spin-$\tfrac32$ multiplet — the helicities $\pm\tfrac32$ and $\pm\tfrac12$ — for the particle, with the same four for the antiparticle of the complex field. The field equation does not project onto positive frequency; it is first order, and it halves the solution space of the second-order Klein–Gordon equation that follows on squaring.

The two helicities of largest magnitude are the genuinely new content of spin $\tfrac32$; the two helicities $\pm\tfrac12$ are the lower members of the same massive multiplet. The trace constraint removes the independent spin-$\tfrac12$ field that the two-index carrier would otherwise contain; it does not remove the $\pm\tfrac12$ helicities of the massive multiplet. In the massless case the local symmetry removes those helicities, leaving the two states $\pm\tfrac32$, so that the massless field has just two physical polarizations. The count was confirmed componentwise: the projector's rank of twelve is the statement that the trace removes four of the sixteen components, and the remaining steps are the standard on-shell reduction.

### The Massive Case

When $m\neq0$ the local symmetry is absent: the field equation is not invariant under $\tilde{Ξ}_{\imath}\mapsto\tilde{Ξ}_{\imath}+\partial/\partial x_{\imath}\,\epsilon$, because the mass term is not. The constraints are then **second class**: the trace and its conjugate do not commute weakly, and the canonical quantization must use the Dirac bracket rather than the Poisson bracket. The count of physical polarizations is the standard $2s+1=4$ for $s=\tfrac32$ — the helicities $\pm\tfrac32$ and $\pm\tfrac12$ — and no ghosts appear, since there is no redundancy to fix. This is the same contrast as in the vector case: the massless field has a redundancy and two physical states, the massive field has no redundancy and three (or, for spin $\tfrac32$, four) states, and the extra states are the ones the local symmetry would have removed.

## Canonical Quantization

### Momenta, Constraints, and Dirac Brackets

The canonical momentum conjugate to $\tilde{Ξ}_{\imath}$ is, from the standard Rarita–Schwinger Lagrangian,

$$
\pi_{\imath} = \frac{\partial\mathcal{L}}{\partial(\partial/\partial r'_t\,\tilde{Ξ}_{\imath})}=\sum_{\imath} T_{k h_t\imath}\bigl(\bar{\tilde{Ξ}}_{\imath}\bigr),
\qquad
\bar{\tilde{Ξ}}_{\imath}:=\tilde{Ξ}_{k iR,\mathrm{axf},\vec e_x}^{\dagger} ,
$$

the element the triple produces from the Dirac adjoint, with the normalization of the Lagrangian left free. The triple is the antisymmetrized product of three plain basis operators,

$$
T_{\imath\jmath\rho}:=\tfrac1{3!}\sum_{\mathrm{perms}}\pm L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}\,L_{\mathrm{axf},e_{\jmath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\jmath)}}\,L_{\mathrm{axf},e_\rho}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\rho)}} .
$$

It is antisymmetric in its three indices and vanishes when two of them coincide. The basis operators anticommute, so the six terms of the sum are one and the same element, and the display is the definition that shows the antisymmetry; when two indices coincide the terms come in cancelling pairs. Its factors are plain basis operators rather than frame basis operators, so it carries no imaginary unit: the only one in the momentum is the $i$ of the adjoint, the same single $i$ that the Dirac article's momentum carries. The canonical analysis gives the primary constraint $\pi_0\approx0$ — automatic here, since $T_{k h_t\imath}$ carries the time index in its middle slot, and ${\imath}=t$ puts it in the last slot too — together with the trace constraint and the conjugate constraints. The constraint algebra is second class for $m\neq0$, so the equal-time bracket is the Dirac bracket

$$
\{A,B\}_D = \{A,B\}_P-\sum_{a,b}\{A,\xi_a\}_P\,(\mathcal{J}_{\mathrm{FP}}^{-1})_{ab}\,\{\xi_b,B\}_P ,
\qquad
C_{ab}=\{\xi_a,\xi_b\}_P ,
$$

with $\xi_a$ the second-class constraints. The effect of the Dirac bracket is to replace the naive anticommutator by the projected one: the fields are restricted to the constraint surface, and the algebra closes on the projected field $(P\tilde{Ξ})_{\imath}$ rather than on $\tilde{Ξ}_{\imath}$ itself. This is the standard treatment and is cited below; the point to record is that the projection is the projector of the preceding section, so the algebraic content of the constraints is the biquaternion projector and its rank.

### Anticommutators and Modes

The quantized field is fermionic: the equal-time anticommutator of the field and its momentum is the projection of the naive anticommutator onto the constraint surface. Write $\vec r:=r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ for the spatial point and $\vec y$ for the same construction with $y$; then

$$
\{\tilde{Ξ}_{\imath}(r'_t,\vec r),\,\pi_{\jmath}(r'_t,\vec y)\}=i\,P_{\imath\jmath}\,\delta^{(3)}(\vec r-\vec y) ,
$$

the naive $\delta_{\imath\jmath}$ replaced by the entries of the projector of the preceding section, read from its action, and it is that projector that closes the algebra on $(P\tilde{Ξ})_{\imath}$. The mode expansion carries four polarizations,

$$
\tilde{Ξ}_{\imath}(x) = \int\frac{d^3p}{h^{3}}A_{\vec p}
\sum_{r=1}^{4}\left[
a_r(\vec p)\,\zeta_{\imath,r}(p)\,\exp(-i\theta_{\mathrm{pwp}})
+ b_r^\dagger(\vec p)\,v_{\imath,r}(p)\,\exp(+i\theta_{\mathrm{pwp}})
\right] ,
$$

where $A_{\vec p}^{2}=\frac{h c}{4\pi E_p}$, a length: the mode amplitude is named through its square, because a root of the mode energy is a half power of the base units.

Here $\theta_{\mathrm{pwp}}:=\frac{2\pi p\cdot x}{h}=\omega_{\vec p}r'_t-\vec p\cdot\vec r$ is the plane-wave angle in momentum notation: $p$ and $x$ are real, so the exponent is $i$ times a real number and the mode factor is a phase of modulus one.

with $E_p=\sqrt{\vec p^2+m^2}$, $p\cdot x=E_p r'_t-\vec p\cdot\vec r$, and with the Rarita–Schwinger polarization spinors satisfying

$$
\bigl(\mathcal{D}_p- mc\bigr)\zeta_{\imath,r}=0 ,
\qquad
\Sigma(\zeta_r)=0 ,
\qquad
p\cdot\zeta_r=0 ,
$$

together with the completeness relation of the four polarizations,

$$
\sum_{r=1}^{4}\zeta_{\imath,r}\bar\zeta_{\jmath,r}=\bigl(\mathcal{D}_p+ mc\bigr)\Pi_{\imath\jmath} .
$$

The object $\Pi_{\imath\jmath}$ is the **transverse** traceless projector, the on-shell projector onto the intersection of the two constraints — the trace and the transversality — of rank eight on the vector-spinor space and four on the positive-energy solutions. It is not the constraint projector $P_{\imath\jmath}$ of the preceding section: transversality requires the additional momentum-dependent terms, and the contraction of $p$ with the entries of $P$ does not vanish, so the completeness relation cannot be carried by $P_{\imath\jmath}$ alone. It is the standard Rarita–Schwinger projector and is cited below. The creation and annihilation operators satisfy the fermionic algebra

$$
\{a_r(\vec p),\,a_s^\dagger(\vec\nu_\Phi)\}
= \{b_r(\vec p),\,b_s^\dagger(\vec\nu_\Phi)\}
= h^{3}\,\delta_{rs}\,\delta^{(3)}(\vec p-\vec p^{\,\prime}) ,
$$

with all other anticommutators vanishing, and the Fock space is built by acting on the vacuum with $a_r^\dagger$ and $b_r^\dagger$. The four polarizations $r=1,\dots,4$ are the two helicities $\pm\tfrac32$ and the two helicities $\pm\tfrac12$.

The biquaternion interpretation of the mode expansion is the same as the Dirac article's, one vector index richer: each polarization spinor is an element of the algebra, labelled by the internal direction $r$ that the adjoint action supplies; the four internal labels are the four vectors of the spin-$\tfrac32$ representation, that is, the (traceless) product of the spin-$\tfrac12$ label with the material triplet.

### Fermionic Statistics

The field is quantized with anticommutators, not commutators, and the reason is the spin-statistics relation: the field carries half-integer spin, so its excitations are fermions. The framework's account of the relation, and the argument that only half-integer spins can be quantized with anticommutators while preserving positivity and microcausality, is the subject of the companion article on the spin–statistics theorem; here it is imported and used. The vector index does not change the statistics: a vector-spinor is still a spinor, and the material vector label is an internal label like any other, so the field is fermionic despite the integer index.

## The Propagator and Its Dependence on the Representative

The momentum-space propagator is the inverse of the quadratic form that the field equation and the constraint define on the constrained subspace. It is of the general form

$$
G_{\imath\jmath}(p) = \frac{i}{N+h^{2}\nu_m^{2}}\Bigl[\bigl(\mathcal{D}_p+ mc\bigr)\Pi_{\imath\jmath} + \text{(lower-spin terms)}\Bigr] ,
$$

where the transverse projector $\Pi_{\imath\jmath}$ is the one of the completeness relation and the lower-spin terms are the parts that the constraint removes; in the standard covariant form the propagator carries the dependence on the representative of the massless case and a $p_{\imath} p_{\jmath}$ term whose coefficient involves $1/m^2$ for the massive case. The detailed form, including the dependence on the fixing parameter and the $D$-dimensional continuation, is the standard result and is cited below; the framework's contribution is the identification of the trace part of the projector with the algebra's traceless projector and the interpretation of the lower-spin terms as the removed $\left(\tfrac12\right)$ component.

The massless case requires a representative, and the fixing parameter enters the propagator in the same way as in the vector case, through the longitudinal-traceless decomposition of the field. The ghost fields are spinor and commuting, so they live in the spinor carrier tensored with the even part of the algebra; the BRST structure is the standard one, with the parameter of the local transformation now a spinor.

## The Biquaternion Reading

The algebraic content of this article is the tensor-product decomposition and the constraint that selects the top component, and it is worth stating in the framework's terms.

The carrier is the material four-vector index tensored with the spinor carrier $S$ of the Dirac article, sixteen complex components before the constraint. Its spatial part is the material triplet $V$, the adjoint action's carrier, and the triplet tensored with the spinor decomposes under the rotation algebra as

$$
1\otimes\tfrac12 = \tfrac12\oplus\tfrac32 ,
\qquad
3\cdot 2 = 4+2 ,
$$

the spin-$\tfrac32$ piece of dimension four and a spin-$\tfrac12$ piece of dimension two. The trace constraint removes the spin-$\tfrac12$ piece, and the projector that does it is $(P\tilde{Ξ})_{\imath}=\tilde{Ξ}_{\imath}-\tfrac14\,i\,e_{\imath}\Sigma(\tilde{Ξ})\vec e_{\mathrm{spt}(\imath)}$, whose rank on the sixteen components of the vector-spinor is twelve — the four removed components being exactly the spin-$\tfrac12$ trace. This was verified by the explicit rank computation. The massive multiplet is the spin-$\tfrac32$ piece, with its four polarizations; the massless field, when the local symmetry is present, keeps the two states of helicity $\pm\tfrac32$ and the local symmetry removes the $\pm\tfrac12$ members of the same multiplet.

The parallel with the integer-spin case is close. There, the carrier is a tensor power of the material vector and the trace removal selects the top component: for the graviton, the symmetric trace-free square, $1\otimes1$ symmetric and traceless $=2$ with dimension five, verified by the transverse-traceless projection. Here, the carrier is the material vector tensored with the spinor, and the trace removes the lower component: $1\otimes\tfrac12=\tfrac32\oplus\tfrac12$, with the $\tfrac32$ of dimension four retained. In both cases the framework's statement is the same: the higher-spin field is obtained by tensoring the material vector with a lower-spin carrier and projecting onto the top component with a projector built from the algebra's own invariant form — the metric pairing for the integer-spin case, the trace for the half-integer one. The difference is that the spinor carrier is not a tensor power of the vector, and that is why the half-integer case requires the frame basis operators while the integer case does not.

## Consistency of the Coupled Theory

A spin-$\tfrac32$ field is not consistent as a fundamental field in an arbitrary background, and the reason is visible in the constraint structure developed above. Transversality followed from the field equation and the trace constraint through the trace identity of the transversality section, and that derivation used the free field equation. Coupling the field to a background — an electromagnetic field or the gravitational field — changes the field equation, and the change modifies the contraction by terms involving the background field strength or curvature. The constraint then ceases to be preserved by the evolution unless the background satisfies its own equations of motion: for the gravitational coupling the consistency condition is that the background be a solution of the Einstein equations, which is the Deser–Kay–Stelle condition of supergravity, and for the electromagnetic coupling the analogous condition (the Velo–Zwanziger analysis) restricts the background field strength and, when it fails, admits modes propagating faster than light. In the framework's terms the statement is that the trace constraint is preserved by the free evolution but not by the coupled evolution, so the removal of the $\left(\tfrac12\right)$ component is maintained only when the background is on shell. This is why the spin-$\tfrac32$ field is treated either as the connection of local supersymmetry, whose consistency is tied to the background geometry, or as an effective field with a cutoff; the framework does not change the conclusion, and it exhibits the mechanism through its projector.

## The Pattern Across the Spins

The three quantized fields of this subcategory — the vector, the Rarita–Schwinger field, and the graviton — share one structure, and the sharing is the framework's main statement about higher spins.

In each case the carrier is a tensor product of a lower-spin object with the **material vector index** — the triplet $V$ for the integer cases, the material four-vector for the Rarita–Schwinger field, whose spatial part is the same triplet — on which the adjoint action generates the spin-one rotation: the vector field is $V$ itself, with dimension three; the Rarita–Schwinger field is the material four-vector tensored with the spinor $S$, of dimension sixteen, reduced to twelve by the trace constraint; and the graviton is the symmetric trace-free square of $V$, with dimension five. In each case a projector built from the algebra's invariant form selects the top-spin component: the metric pairing for the integer cases, the trace for the half-integer one, and the traceless-and-symmetric projection for the graviton. And in each case the physical count is the standard one: $2s+1$ states for the massive field, and two states of helicity $\pm s$ for the massless field.

| $s$ | $\text{carrier}$ | $\dim$ | $\text{massive} \to \text{massless}$ |
|---|---|---|---|
| $1$ | $V$ | $3$ | $3 \to 2$ |
| $\tfrac32$ | $(\text{material four-vector})\otimes S$ | $12$, of which $4$ on shell | $4 \to 2$ |
| $2$ | $(V\odot V)_{\text{traceless}}$ | $5$ | $5 \to 2$ |

The massless limit takes the count to two in every case, because the local symmetry removes the helicities below $s$; the framework sees this as the removal of the lower-spin components that the tensor product contains, and the projector that performs the removal is the same one that defines the field. The pattern is not a derivation of the fields — their existence and their couplings are inputs — but it is a uniform account of why the higher-spin fields have the carriers, the constraints, and the counts that they do.

## What the Algebra Supplies and What It Imports

**Supplied by the algebra, and recomputed here.** The vector index as the material vector, whose spatial part is the triplet on which the adjoint action acts; the spinor index as the carrier of the Dirac article; the tensor-product decomposition $1\otimes\tfrac12=\tfrac32\oplus\tfrac12$ with $3\cdot2=4+2$; the traceless projector $(P\tilde{Ξ})_{\imath}=\tilde{Ξ}_{\imath}-\tfrac14\,i\,e_{\imath}\Sigma(\tilde{Ξ})\vec e_{\mathrm{spt}(\imath)}$, its idempotency, its annihilation of the trace, and its rank twelve on the sixteen components, all verified with explicit frame basis operators; and the transversality $p\cdot\tilde{Ξ}=0$ as a consequence of the constraint and the field equation, verified through the trace identity $\Sigma(\mathcal{D}_p\tilde{Ξ})=2p\cdot\tilde{Ξ}-\mathcal{D}_p\Sigma(\tilde{Ξ})$.

**Imported, and left visible.** The Rarita–Schwinger equation and its antisymmetric Lagrangian origin, which belong to the classical theory of higher spins; the canonical momentum and the constraint algebra; the Dirac bracket and the quantization of second-class systems; the fermionic mode algebra and the Fock space; the spin–statistics relation, cited to the companion article on the theorem; the transverse Rarita–Schwinger projector $\Pi_{\imath\jmath}$ and the completeness relation of the four polarization spinors; the propagator, its dependence on the representative, and its dimensional continuation; the Faddeev–Popov ghosts of the massless case and their commuting spinor carrier; and the BRST structure, cited to the standard literature.

**Not supplied.** The value of the mass; the choice of representative; the odd coordinates; the physical identification of the spin-$\tfrac32$ field with any observed particle; and any empirical content. The framework organizes the field and its constraints, and it does so by exhibiting them as a tensor product and a projection; it does not derive the field's existence.

## Open Questions

1. **The projector from the algebra alone.** The scalar-free projector is built from the frame basis operators. Is there a biquaternion expression of the projection — an operation on the tensor product $V\otimes S$ using only the algebra's structure — that does not pass through the frame basis operators, in the way the adjoint action expresses the spin-one projection without them?

2. **The massless ghosts and the sector split.** The ghosts of the massless Rarita–Schwinger field are spinor-valued and commuting. In which sector do they live, and does the sector split organize the ghost spectrum of higher-spin connections in a way that differs from the vector case?

3. **The supergravity connection.** The spin-$\tfrac32$ field is the gravitino of supergravity, where it is the connection of local supersymmetry and the graviton is its partner. Does the biquaternion framework relate the gravitino's vector index to the material sector and its spinor index to the spinor carrier in a way that organizes the supermultiplet, or is the pairing invisible to the framework?

4. **Consistency and the supertrace.** The consistency of a higher-spin field coupled to gravity is governed by the supertrace of the theory — the difference of the numbers of bosonic and fermionic degrees of freedom. Is there a biquaternionic accounting of the supertrace for the spin-$\tfrac32$ field?

5. **The vZw and Fierz–Pauli structure.** The massless Rarita–Schwinger field has the van Dam–Veltman–Zakharov discontinuity in its massive limit, as the graviton does. Is the discontinuity visible in the framework's decomposition, as a change in the dimension of the projected carrier?

6. **Empirical content.** As everywhere, whether any of this yields a prediction distinguishing the framework from standard higher-spin theory. The transcription given here does not.

## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, $\gamma_0^2=I_4$ and $\gamma_{\imath}^2=-I_4$. The frame belongs to the coordinate, not to the array.

The gammas are the frame basis operators of the body written as single letters; they are a frame of $\mathrm{Cl}_{1,3}(\mathbb{C})=M_4(\mathbb{C})$, not a different algebra.

$$
\gamma_{\imath}:=iL_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}}\quad(\mathrm{spt}(t)=x,\ \mathrm{spt}(\varsigma_{\mathrm{spt}})=y),
\qquad
\gamma_5:=-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z},
$$

The same in the axis-free display:

$$
\gamma_{\imath}:=iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}\quad(\mathrm{spt}(t)=x,\ \mathrm{spt}(\varsigma_{\mathrm{spt}})=y),
\qquad
\gamma_5:=-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z},
$$

that is $\gamma_0=iR_{\mathrm{pau},\vec e_x}$ and $\gamma_{\imath}=iL_{\mathrm{pau},\vec e_k}R_{\mathrm{pau},\vec e_y}$ for $k=1,2,3$. No display of the body uses the letter: there the basis operators are written as their two multipliers, and the letter is read once, here. A single product is a pure tensor; the products form the seven-dimensional cone $\operatorname{rank}c(M)\le1$, and a general element is a sum of at most four, with $\ell(M)=\operatorname{rank}c(M)$.

The basis operator is $-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}$, which the reference frame's display writes $\gamma_5$, and it is a pure right multiplier: the side, not the array, is the chirality. The central grading $\chi=i\tilde{Ζ}_{\mathrm{ad}}$ — the difference of the two central idempotents of the complexified algebra, so $\chi^2=e_t$ — is a different object, represented by $\gamma_5$ on the Dirac module. It anticommutes with each of the four frame basis operators and commutes with every even element, hence with the whole biquaternion image; its eigenspaces are the chiral halves of the spinor space, and it is the basis operator that exchanges the two lines of the chiral pair. The dictionary is complex-linear; over $\mathbb{R}$ the products span $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$ and the basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$.

**The composites of the body.** The letter absorbs the imaginary unit of the basis operator, $i\gamma_{\imath}=-L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}}$, the two imaginary units multiplying to $-1$. The four composites named in the body are therefore

$$
\mathcal{D}=i\gamma\cdot\partial,
\qquad
\mathcal{D}_p=\gamma\cdot p,
\qquad
\Sigma(\tilde{Ξ})=\gamma\cdot\tilde{Ξ},
\qquad
T_{\imath\jmath\rho}=i\gamma_{[\imath\jmath\rho]},
$$

with $\gamma\cdot\partial$ and $\gamma\cdot p$ the metric contractions. $\mathcal{D}_p$ is $\mathcal{D}$ read at $\partial/\partial x_{\imath}\to-ip_{\imath}$, and that substitution is the single $i$ that separates the two; the triple $T$ differs from the antisymmetrized triple of frame basis operators by the same bookkeeping, three factors giving $(-i)^3=i$.

**The identities.** With $\varepsilon=(1,-1,-1,-1)$ and the sign vector $\varepsilon_{\imath}=-g_{\imath\imath}$,

$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,
\qquad
\gamma_{\imath}^2=\varepsilon_{\imath} I_4,
\qquad
\gamma_{\imath}(\gamma\cdot p)=2p_{\imath}-(\gamma\cdot p)\gamma_{\imath},
$$

$$
\gamma_5^2=I_4,
\qquad
\{\gamma_{\imath},\gamma_5\}=0,
\qquad
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath})=4\varepsilon_{\imath}\delta_{\imath\jmath},
$$

with $\gamma_{\imath\jmath}:=\tfrac12[\gamma_{\imath},\gamma_{\jmath}]$ for a pair and $\gamma_{\imath\jmath\rho}:=\tfrac1{3!}\sum_{\mathrm{perms}}\pm\gamma_{\imath}\gamma_{\jmath}\gamma_\rho$ for a triple. The third entry of the first display is the identity the transversality argument uses, written with the letter.

**The two Dirac equations.** The pair is one matrix equation written twice. With the chiral projectors $P_{L}:=\tfrac12(I_4-\gamma_5)$ and $P_{R}:=\tfrac12(I_4+\gamma_5)$, the two lines of the pair are the two chiral halves of $(i\gamma\cdot\partial-m)\tilde{Ξ}_{\imath}=0$, the halves being $P_L\tilde{Ξ}_{\imath}$ and $P_R\tilde{Ξ}_{\imath}$; $\gamma_5$ anticommutes with the frame basis operators and exchanges the halves, so the single matrix equation carries both, and the basis operator equation of the body, which multiplies on both sides, is its transcription in basis operators.

**The displays of the body.** In the letter, the equation, the constraint, the projector and the momentum are

$$
(i\gamma\cdot\partial-m)\tilde{Ξ}_{\imath}=0,
\qquad
\gamma\cdot\tilde{Ξ}=0,
\qquad
P_{\imath\jmath}=g_{\imath\jmath}I_4-\tfrac14\gamma_{\imath}\gamma_{\jmath},
\qquad
\pi_{\imath}=i\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x,\jmath}\,\gamma_{[\jmath h_t\imath]},
$$

and the polarization equations, the completeness relation and the propagator are

$$
(\gamma\cdot p-mc)\zeta_{\imath,r}=0,
\qquad
\gamma\cdot\zeta_r=0,
\qquad
p\cdot\zeta_r=0,
$$

$$
\sum_{r=1}^{4}\zeta_{\imath,r}\bar\zeta_{\jmath,r}=(\gamma\cdot p+mc)\Pi_{\imath\jmath},
\qquad
G_{\imath\jmath}(p)=\frac{i}{N+h^{2}\nu_m^{2}}\Bigl[(\gamma\cdot p+mc)\Pi_{\imath\jmath}+\text{(lower-spin terms)}\Bigr].
$$

**The display.** Every array printed in this section is given twice: in the Peirce display first, labelled $\mathrm{pau}$, whose arrays are the ones the literature prints, and in the axis-free display after it, labelled $\mathrm{axf}$, which is the display of the body and of the corpus. The two are carried into one another by $L_{\mathrm{axf},e_{\imath}}=C_{\Pi}L_{\mathrm{pau},e_{\imath}}C_{\Pi}^{-1}$, and a conjugation by $C_{\Pi}$ changes no product, no anticommutator, no trace and no determinant, so every identity of the section holds in both. An array is a statement about one display; a basis operator named in the running text keeps the Peirce label, and its axis-free array is the conjugate. The label names the array and not the operator.

## Summary

The Rarita–Schwinger field is a vector-spinor $\tilde{Ξ}_{\imath}$ satisfying the chiral pair $\tilde\nabla_\Phi\tilde{Ξ}_{\imath,R}=2\pi\nu_m\tilde{Ξ}_{\imath,L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{\imath,L}=2\pi\nu_m\tilde{Ξ}_{\imath,R}$ and the irreducibility constraint $\Sigma(\tilde{Ξ})=0$. On the spinor module the pair is the single equation $(\mathcal{D}-\nu_m)\tilde{Ξ}_{\imath}=0$, the operator $\mathcal{D}$ carrying the product $i\cdot i=-1$ of its two imaginary units. The trace of the equation, taken with one use of the anticommutation relation of the basis operators, is $\Sigma(\mathcal{D}_p\tilde{Ξ})=2p\cdot\tilde{Ξ}-\mathcal{D}_p\Sigma(\tilde{Ξ})$; with $\Sigma(\tilde{Ξ})=0$ it gives the transversality condition $p\cdot\tilde{Ξ}=0$, verified on shell with explicit frame basis operators. The constraint is imposed by the projector $(P\tilde{Ξ})_{\imath}=\tilde{Ξ}_{\imath}-\tfrac14\,i\,e_{\imath}\Sigma(\tilde{Ξ})\vec e_{\mathrm{spt}(\imath)}$, which is idempotent, annihilates the trace, and whose rank on the sixteen components of the vector-spinor is twelve, so that the constraint removes exactly a four-component spinor — all verified to machine precision.

The local structure differs between the two mass regimes. For $m=0$ the field has the local symmetry $\tilde{Ξ}_{\imath}\mapsto\tilde{Ξ}_{\imath}+\partial/\partial x_{\imath}\,\epsilon$ with a spinor parameter, the constraints are first class, the trace condition requires Faddeev–Popov commuting spinor ghosts, and the physical states are the two helicities $\pm\tfrac32$. For $m\neq0$ the local symmetry is absent, the constraints are second class, the quantization uses the Dirac bracket, and the physical states are the four helicities $\pm\tfrac32,\pm\tfrac12$. The canonical quantization gives a fermionic mode expansion with four polarizations, anticommutators $\{a_r(\vec p),a_s^\dagger(2\pi\vec\nu_\Phi)\}=h^{3}\delta_{rs}\delta^{(3)}(\vec p-\vec p^{\,\prime})$, and a completeness relation whose transverse projector is built from the same frame basis operators.

In the biquaternion framework the field is the tensor product of the material four-vector index — whose spatial part is the adjoint-action triplet $V$ — with the spinor carrier $S$, and the tensor product decomposes as $1\otimes\tfrac12=\tfrac32\oplus\tfrac12$ with $3\cdot2=4+2$. The trace constraint removes the $\left(\tfrac12\right)$ component, and the surviving spin-$\tfrac32$ is the field. The structure is the close analogue, one tensor factor down, of the graviton's symmetric trace-free square of the material vector: in each case a lower-spin carrier is tensored with the material vector and projected onto the top component by a projector built from the algebra's invariant form. The mass, the choice of representative, the propagator's detailed form, the odd coordinates, and any empirical content are imported; the decomposition and the projection are the framework's.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde{Ξ}_{\imath}$ | Rarita–Schwinger vector-spinor; material vector index $\mu$, spinor index suppressed |
| $\tilde{Ξ}\mapsto a\tilde{Ξ} b$ | The action a display writes; a basis operator $L_{a}R_{b}$ is named only where the operator itself is the subject |
| $iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}$, $\mathrm{spt}(t)=x$, $\mathrm{spt}(\varsigma_{\mathrm{spt}})=y$ | Frame basis operator of the coordinate $x_{\imath}$, acting as $\tilde{Ξ}\mapsto i\,e_{\imath}\tilde{Ξ}\vec e_{\mathrm{spt}(\imath)}$: $iR_{\mathrm{axf},\vec e_x}$ for ${\imath}=t$, $iL_{\mathrm{axf},\vec e_k}R_{\mathrm{axf},\vec e_y}$ for $\mu=k$ |
| $2\varepsilon_{\imath}\delta_{\imath\jmath}$ on the identity action | The sum of the two compositions of two frame basis operators; their two imaginary units multiply to $-1$ |
| $\varepsilon_{\imath}=-g_{\imath\imath}$, $\varepsilon_0=+1$, $\varepsilon_{\imath}=-1$ | Sign vector; every contraction of two low indices carries it |
| $\tilde\nabla_\Phi\tilde{Ξ}_{\imath,R}=2\pi\nu_m\tilde{Ξ}_{\imath,L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{\imath,L}=2\pi\nu_m\tilde{Ξ}_{\imath,R}$ | Field equation as the chiral pair; the two Dirac equations |
| $\mathcal{D}\tilde{Ξ}=-\sum_{\imath}\varepsilon_{\imath}\,e_{\imath}(\partial\tilde{Ξ}/\partial x_{\imath})\vec e_{\mathrm{spt}(\imath)}$, $\mathcal{D}_p\tilde{Ξ}=\sum_{\imath}\varepsilon_{\imath}\,i\,e_{\imath}\tilde{Ξ}\vec e_{\mathrm{spt}(\imath)}p_{\imath}$ | Dirac contraction of the pair read on the module, and its Fourier symbol; one two-sided operator on the module, not a pair glyph; $\mathcal{D}^2=\Box_\Phi$, $\mathcal{D}_p^2=-N$, and the imaginary units of the basis operator and of the derivative are multiplied to $-1$ |
| $(\mathcal{D}-\nu_m)\tilde{Ξ}_{\imath}=0$ | Basis operator transcription of the chiral pair |
| $\Sigma(\tilde{Ξ})=\sum_{\imath}\varepsilon_{\imath}\,i\,e_{\imath}\tilde{Ξ}_{\imath}\vec e_{\mathrm{spt}(\imath)}=0$ | Trace spinor and irreducibility constraint; removes the $\left(\tfrac12\right)$ component |
| $p\cdot\tilde{Ξ}=\sum_{\imath}\varepsilon_{\imath} p_{\imath}\tilde{Ξ}_{\imath}=0$ | Transversality; follows from the constraint and the field equation |
| $\Sigma(\mathcal{D}_p\tilde{Ξ})=2\,p\cdot\tilde{Ξ}-\mathcal{D}_p\Sigma(\tilde{Ξ})$ | Trace identity used; the trace of the operator times the field is the divergence minus the operator on the trace (verified) |
| $(P\tilde{Ξ})_{\imath}=\tilde{Ξ}_{\imath}-\tfrac14\,i\,e_{\imath}\Sigma(\tilde{Ξ})\vec e_{\mathrm{spt}(\imath)}$, $(P\tilde{Ξ})_{\imath}=\sum_{\jmath}\varepsilon_{\jmath} P_{\imath\jmath}\tilde{Ξ}_{\jmath}$ | Traceless projector; it annihilates the trace and is idempotent (verified) |
| $\mathrm{rank}\,P=12=16-4$ | Verified by Gaussian elimination over $\mathbb{C}$ |
| $V\otimes S$, $1\otimes\tfrac12=\tfrac32\oplus\tfrac12$ | Spatial part of the carrier and its decomposition; $3\cdot2=4+2$ |
| $\tilde{Ξ}_{\imath}\mapsto\tilde{Ξ}_{\imath}+\partial/\partial x_{\imath}\,\epsilon$ | Massless local symmetry; spinor parameter |
| $T_{\imath\jmath\rho}$ | Antisymmetrized triple of three plain basis operators; antisymmetric, zero when two indices coincide, and $i\gamma_{[\imath\jmath\rho]}$ in the gamma dictionary |
| $\pi_{\imath}=\sum_{\imath} T_{k h_t\imath}(\bar{\tilde{Ξ}}_{\imath})$, $\bar{\tilde{Ξ}}_{\imath}:=\tilde{Ξ}_{k iR,\mathrm{axf},\vec e_x}^{\dagger}$ | Canonical momentum, read as the triple applied to the Dirac adjoint; the triple is plain, so the $i$ of the adjoint is the only one |
| $\vec r:=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ | Shorthand for the spatial point in the anticommutator and the delta function |
| $\{A,B\}_D$, $C_{ab}=\{\xi_a,\xi_b\}_P$ | Dirac bracket and its constraint matrix (second-class constraints, $m\neq0$) |
| $\{a_r(\vec p),a_s^\dagger(2\pi\vec\nu_\Phi)\}=h^{3}\delta_{rs}\delta^{(3)}(\vec p-\vec p^{\,\prime})$ | Fermionic mode algebra |
| $\zeta_{\imath,r},v_{\imath,r}$, $r=1,\dots,4$ | Polarization spinors; helicities $\pm\tfrac32,\pm\tfrac12$ |
| $\Pi_{\imath\jmath}$ | Transverse traceless (Rarita–Schwinger) projector; rank $8$, and $4$ on positive-energy solutions |
| $\sum_r \zeta_{\imath,r}\bar\zeta_{\jmath,r}=(\mathcal{D}_p+mc)\Pi_{\imath\jmath}$ | Completeness relation, carried by the transverse projector |
| $G_{\imath\jmath}(p)$ | Propagator; inverse of the quadratic form on the constrained subspace |
| $\varepsilon=(1,-1,-1,-1)$ | sign vector of the generators; the material interval is its negative |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](../../articles_physics/the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- C. Becchi, A. Rouet and R. Stora, "Renormalization of Gauge Theories," *Annals of Physics* **98** (1976) 287–321, for the BRST symmetry that governs the choice of representative of the massless field.
- W. Rarita and J. Schwinger, "On a Theory of Particles with Half-Integral Spin," *Physical Review* **60** (1941) 61, for the original vector-spinor equation and constraint.
- Paul A. M. Dirac, "Generalized Hamiltonian Dynamics," *Canadian Journal of Mathematics* **2** (1950) 129–148, for the constraint analysis and the quantization with constraints.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. I: Foundations* (Cambridge, 1995), for the canonical quantization of fields with constraints and the spin–statistics connection.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. III: Supersymmetry* (Cambridge, 2000), for the spin-$\tfrac32$ field, its propagator, and its role as the gravitino.
- Daniel Z. Freedman and Antoine Van Proeyen, *Supergravity* (Cambridge, 2012), for the Rarita–Schwinger action, the consistency conditions, and the supertrace.
- Marc Henneaux and Claudio Teitelboim, *Quantization of Gauge Systems* (Princeton, 1992), for first-class and second-class constraints and the Dirac bracket.
- Stanley Deser, J. H. Kay and K. S. Stelle, "Renormalizability Properties of Supergravity," *Physical Review Letters* **38** (1977) 527–530, for the consistency of the spin-$\tfrac32$ field coupled to gravity.
- G. Velo and D. Zwanziger, "Propagation and Quantization of Rarita–Schwinger Waves in an External Electromagnetic Potential," *Physical Review* **186** (1969) 1337–1341, for the loss of the constraint and the superluminal modes in a background.
- [The Lagrangian and the Second Quantisation: From the Action to the Commutator(../../articles_physics/the-lagrangian-and-the-second-quantisation.html), for the classical bracket this quantisation promotes and for what the promotion does not derive from the one-particle action.
