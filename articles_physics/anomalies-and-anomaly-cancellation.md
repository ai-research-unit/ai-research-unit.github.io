# __Anomalies and Anomaly Cancellation: Four Conditions Become None__

----> <a href="../articles_physics_simplified/anomalies-and-anomaly-cancellation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

An **anomaly** is a symmetry of a classical action that does not survive quantisation. The classical current is conserved by the equations of motion; the one-loop diagram that computes its divergence is not zero; and the discrepancy is not a calculational artefact but an exact, finite, one-loop effect that is not renormalised — the Adler–Bardeen theorem. Two anomalies matter for particle physics, and they play opposite roles.

- The **axial (Adler–Bell–Jackiw) anomaly** breaks a *global* symmetry that the classical theory has. It is physical: it is what makes the neutral pion decay to two photons and what makes the axial $\mathrm{U}(1)$ of quantum chromodynamics not a symmetry of the quantum theory.
- The **anomaly** threatens a *local* symmetry. If the triangle diagram with three fixing condition currents does not vanish, the connection theory is inconsistent: the current is not conserved, the longitudinal modes do not decouple, and unitarity and renormalisability fail. A chiral connection theory is therefore consistent only if the anomaly cancels, and the cancellation is a **condition on the matter spectrum**.

The framework's contribution is structural, and is stated at the outset.

- **Established; the density is recomputed below.** The axial anomaly is the failure of the chiral rotation to preserve the measure. Its density is built from one basis operator, $i$ times the fifth basis operator, and the axial rotation is the one-parameter group of that basis operator: the density is a density of an operator and not of a frame, and it is proportional to the **second invariant** $I_2=\vec E\cdot\vec B$ of the biquaternion field — the topological density computed in the companion article on instantons. The anomaly is therefore not foreign to the framework: its density is one of the framework's two field invariants.
- **Established, and recomputed below.** The anomaly coefficient of a connection theory is the symmetrised trace $\mathrm{Tr}_R[T_a\{T_b,T_c\}]$ over the left-handed Weyl fermions. The framework's **own** structure — the central $\mathrm{U}(1)$ and the $\mathrm{SU}(2)$ inside $\mathbb{B}_{\Phi}$ — is anomaly-free: the central phase is vector-like, so its cubic trace cancels identically, and $\mathrm{SU}(2)$ has no cubic Casimir, so its triangle coefficient vanishes identically. The framework cannot be inconsistent by an anomaly of the algebra's own connections.
- **Standard, transcribed.** The anomaly cancellation conditions of the Standard Model's chiral spectrum — $\sum Y=0$, $\sum Y^3=0$, $\sum YT_3^2=0$, and the triplet conditions — are standard, and the article verifies all of them generation by generation. They constrain the hypercharges and the triplet assignments; they do not constrain the **number** of generations.
- **Gap, left visible.** The framework has no chiral symmetry group of its own — the central phase is vector-like and the $\mathrm{SU}(2)$ acts vector-like on the algebra — so it cannot *derive* the Standard Model's chiral spectrum from which the cancellation conditions are read. It transcribes the conditions and hosts their solution; it does not select it.

**The order of the article.** A section states the anomaly as a quantum failure of a classical symmetry and fixes what the framework contributes to it and what it transcribes. A section gives the axial anomaly, its current, its density, and the identification of the density with $I_2$. A section sets out the triangle coefficient and computes the group factors. A section states the local cancellation conditions and verifies them on the Standard Model spectrum. A section proves the framework's own structure anomaly-free. A section treats the anomaly as a topological density, a section the non-abelian consistency conditions, and a section the 't Hooft vertex. A section separates the two traces the article uses from the one it does not. A table collects what the framework supplies, transcribes, and does not supply; the closing sections are the legacy gamma section, the Summary, the Summary of Notation, and Further Reading.

**The objects, cited and not defined.** The state is an element of $\mathbb{B}$, written $\tilde{Ξ}$. The four frame basis operators of the coordinates and the one basis operator that carries the split are the five basis operators of *Matrix Representations Conventions*; the basis operator is the one of *Special Element Conventions*, §*The Chirality Convention*, written $\mathsf{V}_{\mathrm{vol}}$, a pure right multiplier and hence an example of the right slot, and the two parts named by the subscript of the element are read from it, $\tilde{Ξ}_{L}$ for the value $-1$ and $\tilde{Ξ}_{R}$ for the value $+1$.

**The one symbol kept.** The **Dirac adjoint** $\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}$ is a pairing of two states and not a basis operator of the frame; it is the one operator symbol the displays keep, and it is kept because a pairing has no action form.

**The derived form this article uses.** This article defines none of the cited objects. Where the body writes one of them, it writes what the basis operator does to an element, and that writing is the article's derived form. Written by what it does, the frame basis operator of the coordinate $x_{\imath}$ is the map $Q\mapsto i\,e_{\imath} Q\,\vec e_{\mathrm{spt}(\imath)}$, and the basis operator is the map $Q\mapsto-i\,Q\,\vec e_z$. The two writings are one object read twice, and the rest of the article uses the second. The same objects under their gamma names are collected in the closing section *The Legacy Pauli Gamma Formulation*, and none of those names is used before it.

**The fifth basis operator, written as an action.** The fifth basis operator is the composite of the four frame basis operators, applied in the order $z,y,x,t$ with the basis operator of $z$ innermost. Written as actions, and with the four factors of $i$ reduced by $i^4=+1$, the composite is
$$
Q\ \xrightarrow{\ z\ }\ i\,e_zQ\,\vec e_y\ \xrightarrow{\ y\ }\ \vec e_xQ\ \xrightarrow{\ x\ }\ -i\,Q\,\vec e_y\ \xrightarrow{\ t\ }\ -Q\,\vec e_z ,
$$
the arrow labelled by a coordinate being the frame basis operator of that coordinate. The composite collapses to a single right multiplication, $Q\mapsto-Q\vec e_z$, and the basis operator multiplies on the right by $-i\vec e_z$. So the basis operator is $i$ times the fifth basis operator, which is how the corpus states it (*Special Element Conventions*, §*The Chirality Convention*). That relation is what places the anomaly's density inside the framework rather than beside it.

**The field strength, in components.** For the abelian anomaly the field strength is $\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_{\Phi}$ with the relative medium factors of *The Field-Strength Biquaternion and Its Invariants* equal to one. The alternating symbol has $\epsilon_{0123}=+1$, and in the real-time indices $r'_t,r_x,r_y,r_z$ the components are

$$
F_{r'_t i}=E_i,
\qquad
F_{ij}=\epsilon_{\imath\jmath\ell}B_{\imath} ,
$$

the magnetic sign being the one the field-strength article states explicitly, $F_{j\imath}=\epsilon_{j\imath l}B_l$. The only frame-dependent component is the time one: the algebra is written in the $i r'_t$ frame, where $Q_t=i q'_t$ and $F_{Q_tk}=iE_{\imath}/c$, and dropping the $i/c$ returns the real-time $F_{r'_tk}=E_{\imath}$. All densities below are evaluated in the real-time components. For the non-abelian factor the components are those of the companion article on non-abelian connections,
$$
F_{\imath\jmath}=\frac{\partial\mathcal{A}_{\jmath}}{\partial R_{\imath}}-\frac{\partial\mathcal{A}_{\imath}}{\partial R_{\jmath}}+i\kappa\,[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}],
\qquad
\kappa=\frac{2\pi ϙ}{h},
$$
of which
$$
\tilde F=\frac{1}{2}\sum_{\imath,\jmath\in\{t,x,y,z\}}F_{\imath\jmath}\,\bar e_{\imath} e_{\jmath}
$$
is the biquaternion carrier, with $\bar e_{\imath}$ the quaternion conjugate of the unit ($\bar e_t=e_t$, $\bar e_{\imath}=-\vec e_{\imath}$). For the abelian factor the carrier is $(\tilde\nabla_\Phi)^{\natural}\tilde A_{\Phi}$ itself; for the non-abelian factor it is a definition read off from the components, since the commutator term is not a derivative of $\mathcal{A}$.

**The invariants.** With the field $\tilde{F}=i\vec E-c\vec B$, the two real invariants of *The Field-Strength Biquaternion and Its Invariants* are $I_1=\vec E^2-c^2\vec B^2$ and $I_2=\vec E\cdot\vec B$, with $\vec B=\mu\vec H$, in the normalization of the instanton article. The reduction formula $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ is inherited unchanged; it is the pairing of the Hermitian sector, and the section *The Traces Involved, and the One That Is Not* keeps it apart from the two traces that compute an anomaly. Throughout, $c=1/\sqrt{\epsilon\mu}$ is the speed of light in the medium and $c_0$ the vacuum value, and the symbols $SU(3)$, $SU(2)_L$, $\mathrm{U}(1)_Y$, $Y$, $T_3$ are **standard-model notation, not framework objects**, used only where a standard structure is named.

The framework results used here are those of the companion articles:

- Companion article *Instantons and Solitons in Biquaternionic Form*, for the topological density and its identification with the invariant $I_2$.
- Companion article *The Field-Strength Biquaternion and Its Invariants*, for the field strength, the invariants $I_1$ and $I_2$, and the biquaternion norm.
- Companion article *Chiral Fermions in the Biquaternion Framework*, for the chiral classification, the Dirac pair, and the symmetry quantum numbers of the left- and right-handed fields.
- Companion article *The Compact Sector of the Biquaternions Is $\mathfrak{u}(2)$*, for the multiplet structure whose charge sums are the cancellation conditions.

**The conditions this article cancels are vacuous:** with $Y=T_{3R}+\tfrac12(B-L)$ there are **four rows and no free charge to adjust**, and the cubic one cancels between the quartet and its conjugate as $-\tfrac29+\tfrac29=0$. The row that mixed the two factors, $\operatorname{tr}(T_{3L}^2Y)$, reduces to $\tfrac12\operatorname{tr}_{\mathbf4}(B-L)$, which vanishes because the quartet's eigenvalues sum to $3\cdot\tfrac13-1=0$. **The triangle coefficients computed below stand, and no choice remains to be made.** The tier is T3.

## The Classical Symmetry and its Quantum Failure

**The mechanism, stated once.** A classical symmetry has a conserved current, $\langle\tilde\nabla_\Phi,\tilde J_{\Phi}\rangle_{\natural}=0$, by Noether's theorem. The quantum divergence is computed by inserting the current into a correlation function; at one loop the triangle diagram contributes, and the divergence receives a term that is finite as the regulator is removed. If that term is a total derivative — the divergence of a current built from the connection — then its integral over a closed region is a topological number, and a local counterterm, being a polynomial in the fields and their derivatives, cannot shift an integer. The symmetry is then genuinely broken, and no choice of regulator or subtraction restores it. This is the content of the Adler–Bardeen theorem: the anomaly is a one-loop effect and is exact.

**Two structural facts make the computation tractable.** First, in four dimensions the relevant diagram is a triangle with one axial and two vector currents (the axial anomaly) or three fixing condition currents (the anomaly); higher-point diagrams do not add new anomalous terms. Second, the anomaly is a **trace** statement: the diagram's coefficient is a spinor trace times a trace of symmetry generators, and each trace is computed once and for all.

**What the framework contributes here, and what it does not.** Every anomaly coefficient in the article carries $\epsilon_{\imath\jmath\rho\sigma}$, and that tensor is the standard spinor trace, quoted from the standard calculation and written out under its gamma names in the closing legacy section. The framework contributes no new value for it. What it contributes is the identity of the object the trace is weighted by. The chirality that weights the anomaly is the algebra's own basis operator $\mathsf{V}_{\mathrm{vol}}$, the same basis operator the mass term applies, and the density that comes out is the algebra's own invariant $I_2$. So the two ingredients of the anomaly — a chiral weight and a pseudoscalar density — are both elements of the algebra rather than objects attached to it from outside.

The chiral weight is settled by $\mathrm{tr}(\mathsf{V}_{\mathrm{vol}})=0$ in the section *The Objects Involved, and the One That Is Not*; the density is settled in the section that follows this one, where the axial current is exhibited as the insertion of the basis operator the mass uses.

## The Axial Anomaly

**The current and the equation it belongs to.** The corpus's Dirac pair is

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\,\tilde{Ξ}_{L},
$$

$$
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\,\tilde{Ξ}_{R},
$$

one equation per chirality, both sides biquaternions; the first is the right-handed equation and the second is its quaternion conjugate. At $m=0$ the pair decouples,

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=0,
$$

$$
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=0,
$$

Here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length.

and each equation is identical in form to the source-free Maxwell equation; the mass is what ties the two chiralities together, and it is the only term that does.

**The two-sided form, and why it is not a second dynamics.** The same physics has a two-sided representation, a single equation on the algebra,

$$
(\tilde\nabla_\Phi)^{\natural}F=-i\,m\,\bar{F}\,\vec e_z ,
$$

for a biquaternion field $F$ — the two-sided Dirac field, not the component field strength $F_{\imath\jmath}$ — with $\bar{F}$ its coefficient conjugate. The derivative acts on the left, the mass term is the basis operator applied to $\bar{F}$, $m\,\mathsf{V}_{\mathrm{vol}}\bar{F}=-im\bar{F}\vec e_z$, and the conjugation supplies the antilinear part. The one-sided pair is the definition; the two-sided form is the representation in which the mass is a right multiplication, and the two are related by the dictionary of *The Dirac Equation in Biquaternionic Form* but are different operators: the pair is linear in the field, the two-sided equation is antilinear in its mass term. The anomaly below is read from the one-sided pair, because the axial current is a bilinear of the state and the measure is the measure of that state. What the two-sided form adds is the structural identity behind the current: the basis operator $\mathsf{V}_{\mathrm{vol}}$ that the mass applies is the basis operator the axial current inserts, so the mass term and the axial current are the two places where chirality enters.

**The currents.** For the one-sided pair, the common phase is a symmetry at every $m$, because the mass is central and passes through it, so the vector current

$$
j_{\imath}=\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}\,\bigl(i\,e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)}\bigr)
$$

is conserved at every $m$. An axial rotation assigns opposite phases to the two chiralities, so the mass term, which pairs them, is not invariant under it; the axial current therefore carries the basis operator,

$$
j_{5\imath}=\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}\,\bigl(e_{\imath}\,\tilde{Ξ}\,\vec e_z\vec e_{\mathrm{spt}(\imath)}\bigr),
$$

where the $i$ of the frame basis operator and the $-i$ of the basis operator have been reduced by $i(-i)=+1$. The surviving right multiplier is the product $\vec e_z\vec e_{\mathrm{spt}(\imath)}$, in that order: right multipliers compose in the order in which they act, and $\vec e_z\vec e_{\mathrm{spt}(\imath)}=-\vec e_{\mathrm{spt}(\imath)}\vec e_z$, so writing the pair the other way around flips the sign of the current. With $\mathrm{spt}(t)=x$ and $\mathrm{spt}(\varsigma_{\mathrm{spt}})=y$ the product is $\vec e_y$ on the time coordinate and $-\vec e_x$ on the three space coordinates. The current is conserved only at $m=0$.

**The result.** For a Dirac fermion of electric charge $e$ in four dimensions, with $\tilde J_{\Phi,5}=\sum_{\imath} j_{5\imath}e_{\imath}$ and with $\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5}\rangle_{\natural}=\sum_{\imath}\partial j_{5\imath}/\partial R_{\imath}$ the divergence — the plain sum, because the metric is already spent inside the frame basis operators, each of which squares to $\varepsilon_{\imath}$ times the identity, the plain weight of *Frame and Metric Conventions*, §*The Rules*, so an extra sign vector would apply it a second time —

$$
\boxed{\;\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5}\rangle_{\natural} \;=\; 2m\,\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}\bigl(\tilde{Ξ}\,\vec e_z\bigr) \;-\; \frac{e^2}{16\pi^2}\,\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}\;}
$$

where the mass term has been reduced in the same way, $2im\,\mathsf{V}_{\mathrm{vol}}\tilde{Ξ}=2im(-i\tilde{Ξ}\vec e_z)=2m\,\tilde{Ξ}\vec e_z$. The first term is the classical explicit breaking by the mass; the second is the anomaly, present even at $m=0$, and its coefficient is the standard Adler–Bell–Jackiw one, quoted from the standard literature rather than derived. The minus in front of it is bookkeeping, not physics: the standard statement carries the contraction with the upper-index symbol, and the corpus writes every index low. The next paragraph does that bookkeeping once.

**The density, with its sign and its coefficient.** With $F_{r'_t i}=E_i$ and $F_{ij}=\epsilon_{\imath\jmath\ell}B_{\imath}$ the contraction evaluates exactly,

$$
\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=8\,\vec E\cdot\vec B ,
$$

so the anomaly term is

$$
-\frac{e^2}{16\pi^2}\,\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=-\frac{e^2}{2\pi^2}\,\vec E\cdot\vec B ,
$$

a negative multiple of the framework's second field invariant:

$$
\boxed{\;\mathcal{A}(x)\;=\;-\frac{e^2}{2\pi^2}\,I_2\;}.
$$

**The sign, and the textbook minus.** The series writes the alternating symbol all-low, $\epsilon_{0123}=+1$, and raises no index, so its contraction of two field strengths is $+8\vec E\cdot\vec B$. The standard Adler–Bell–Jackiw equation is written with the upper-index symbol, and raising all four indices multiplies it by the product of the four weights, $\prod_{\imath}\varepsilon_{\imath}=-1$, so that contraction is $-8\vec E\cdot\vec B$. Term by term, then,

$$
-\frac{e^2}{16\pi^2}\,\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}
=+\frac{e^2}{16\pi^2}\,\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma},
$$

so the boxed equation with its minus in the lower-index notation *is* the standard equation, with its plus in the upper-index notation. The density $-\frac{e^2}{2\pi^2}I_2$ is the textbook value, and what does not depend on the notation is the physics: the magnitude, the parity, and the proportionality to $I_2$ hold either way, and the overall sign is fixed by the convention that the basis operator calls the value $+1$ right-handed.

**The biquaternion form of the density.** The companion article on instantons computes the same density and finds it a function of $I_2$ alone. Its quoted values are $\frac{2i}{c}I_2$ in the $i r'_t$ frame and $2I_2$ in the Euclidean continuation, for the quarter-density $\frac14\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$; the real-time value here is $2I_2$, and the $i r'_t$ value follows from it by the single factor $i/c$ that the substitution $F_{r'_tk}=iE_{\imath}/c$ contributes — each nonzero term of the contraction carries exactly one time index. The proportionality to $I_2$ is therefore the same statement in the three frames, and it is frame-independent: the anomalous divergence carries the axial current into the framework's own pseudoscalar invariant.

Three structural remarks follow. First, the density is a **pseudoscalar** — parity-odd, as $I_2$ is — which is why it can stand on the right-hand side of the divergence of an axial, parity-odd current. Second, it is a **total derivative** in the abelian case,

$$
\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=2\,\langle\tilde\nabla_\Phi,\tilde J_{\Phi,\mathrm{CS}}\rangle_{\natural},
\qquad
J_{\mathrm{CS},\imath}=\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath} F_{\rho\sigma},
$$

which is why it is not renormalised and why it is fixed by topology. Third, the axial rotation is generated by the basis operator itself: $\tilde{Ξ}\mapsto e^{i\theta_{\mathrm{axr}}\mathsf{V}_{\mathrm{vol}}}\tilde{Ξ}$. Because $i\mathsf{V}_{\mathrm{vol}}$ is the right multiplication by $\vec e_z$, the exponential is a right multiplication, $e^{i\theta_{\mathrm{axr}}\mathsf{V}_{\mathrm{vol}}}\tilde{Ξ}=\tilde{Ξ}\,e^{\theta_{\mathrm{axr}}\vec e_z}=\cos\theta_{\mathrm{axr}}\,\tilde{Ξ}+\sin\theta_{\mathrm{axr}}\,\tilde{Ξ}\vec e_z$, so the two imaginary units of $i\theta_{\mathrm{axr}}\mathsf{V}_{\mathrm{vol}}$ reduce to a real parameter and a single right multiplier. That is why the axial current carries the basis operator and not a separate object. The pseudoscalar character and the total-derivative form are standard; what the framework adds is that the density is the second invariant of its own field, and that the basis operator is $i$ times the fifth basis operator.

**The physical consequence, stated and not developed.** The anomaly makes $\pi_\to\gamma\gamma$ possible at the observed rate and makes the axial $\mathrm{U}(1)$ of quantum chromodynamics explicitly broken at the quantum level; the $\mathrm{U}(1)_A$ problem and its resolution by the $\theta_{\mathrm{vac}}$ parameter and the axion belong to the corpus's other subcategories and are not treated here. The point for the fermion sector is the divergence identity itself: the axial current of any single massless Dirac fermion is not conserved quantum-mechanically, and no choice of regulator removes the term without moving the breaking elsewhere.

**Why the anomaly is exact.** The Adler–Bardeen theorem states that the coefficient of the anomaly is the one-loop value, unaffected by higher-order corrections. The modern reason is that the **integrated** anomaly is the index of the Dirac operator, an integer topological invariant; a continuous renormalisation cannot change an integer, so the coefficient is protected. The index statement is the subject of the general connection apparatus and of the companion article on the Fujikawa method; here it is noted as the reason the coefficient above is stable.

## The Triangle Coefficient and the Group Factors

**Two matrices, two names.** Throughout, $\mathrm{tr}$ reads a matrix that stands in the same display: the $4\times4$ array of a basis operator, the array of the regular representation, the array of a gamma product. $\mathrm{Tr}_R$ reads the matrix of the symmetry representation, and the anomaly is the product of the two. No element of the algebra carries the symbol: an element is read in $2\,\mathrm{Sc}\tilde Q=2Q_t$, and the subscript-free $\mathrm{Tr}$ stands only in the inherited formula, whose argument is a product of two elements and which is written $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$.

**The general anomaly coefficient.** For a connection theory with generators $T_a$ acting on a left-handed Weyl fermion in a representation $R$, the coefficient of the triangle anomaly is the **symmetrised trace**

$$
A_{abc}(R) \;=\; \mathrm{Tr}_R\big[T_a\{T_b,T_c\}\big] .
$$

The anomaly is the sum over all left-handed Weyl fermions, with a right-handed Weyl fermion contributing the negative of a left-handed one — equivalently, a right-handed field in $R$ contributes as a left-handed field in the conjugate $\bar{R}$. The consistency condition for a chiral connection theory is

$$
\sum_{\text{left-handed}} A_{abc}(R) \;-\; \sum_{\text{right-handed}} A_{abc}(R) \;=\; 0
\qquad\text{for all } a,b,c .
$$

For an abelian factor this reduces to $\sum Y^3=0$ over the charged left-handed content, with the right-handed sign. For a simple factor it reduces to the vanishing of the sum of the cubic Casimirs over the spectrum, $\sum A(R)=0$: trivial when the Casimir itself vanishes, as it does for $SU(2)$, and a genuine condition when it does not, as for $SU(3)$, where $A(3)=1$ and $A(\bar3)=-1$ in the usual normalisation. Both are standard.

**The $\mathrm{SU}(2)$ factor vanishes identically.** For $SU(2)$ in any representation the symmetrised trace of three generators is zero, because there is no cubic Casimir.

**The same vanishing without a trace, on the generators themselves.** The generators are $\vec e_a$, and the coefficient the anomaly needs is the scalar part of a product of three of them. Two evaluations give the whole answer. When two indices agree the product reduces to $-\vec e_c$ times a squared length, so the scalar part is zero. When the three are distinct the product is $\pm e_t$, with the sign given by the parity of the permutation: $\vec e_x\vec e_y\vec e_z=-e_t$ and $\vec e_x\vec e_z\vec e_y=+e_t$. So
$$
\mathrm{Sc}(\vec e_a\vec e_b\vec e_c)=-\varepsilon_{abc},
$$
which is **totally antisymmetric**. A totally antisymmetric symbol summed over all six permutations gives zero, so the symmetrised coefficient vanishes, and it vanishes for the same reason in every representation — the statement is about the algebra and not about a module. Contrast $\mathrm{SU}(3)$: there the third-order invariant survives symmetrisation because the algebra admits a symmetric $\mathrm{d}_{abc}$, and it is the absence of that symmetric invariant in $\mathbb{H}$ — the scalar part is the alternating one instead — that makes the compact factor safe. For the doublet the proof is one line, and it uses only the algebra of the generators: the anticommutator of two of them is central,

$$
\{T_b,T_c\}=\tfrac12\delta_{bc}\,\mathrm I ,
$$

so

$$
T_a\{T_b,T_c\}=\tfrac12\delta_{bc}\,T_a ,
\qquad
\mathrm{Tr}_R\,\big[T_a\{T_b,T_c\}\big]=\tfrac12\delta_{bc}\,\mathrm{Tr}_R\,T_a = 0 ,
$$

the last step because $T_a$ lies in the derived algebra, so $\mathrm{Tr}_R\,T_a=0$ in every representation. No array enters the argument.

The same conclusion in the rotor's own terms. $SU(2)$ is $\mathrm{SU}(2)=\mathrm{Spin}(3)$, and its carriers are the three the algebra has: the trivial one, the minimal left ideal, and the adjoint. Left multiplication keeps the letter of its operand, so the spinor carrier and its conjugate are the same module, $2\cong\bar 2$; every carrier is therefore real or pseudoreal, the symmetric square contains no invariant third-rank object, and no symmetrised trace of three generators can be non-zero. The vanishing is a consequence of the carrier census, not of an index computation.

The same conclusion holds for every $SU(2)$ representation: each is real or pseudoreal, the cubic invariant does not exist, and the triangle coefficient vanishes — verified on the spins $\tfrac12$, $1$, $\tfrac32$ and $2$. The step that makes this useful is the sign rule: because a left-handed doublet and a right-handed doublet contribute with opposite signs, and because each is separately anomalous only through a coefficient that is already zero, **$SU(2)$ is anomaly-free whatever its fermion content.** This is a property of the group, not of the model.

**The abelian factor.** For the central $\mathrm{U}(1)$ the coefficient is the cubic charge sum. The framework's own central phase acts as a **scalar** on the algebra: multiplication by $\exp(i\theta_{\mathrm{cen}})$ multiplies every coefficient of a state by the same factor, so a state and its partner of the opposite chirality carry the *same* charge $ϙ$. The two contributions to the cubic sum are therefore $+ϙ^3$ and $-ϙ^3$, the sign being the left-minus-right rule and not a difference of charges,

Here $\theta_{\mathrm{cen}}$ is the central phase: it is the argument of a unit complex number, so it is real.

$$
\boxed{\;\sum_{\text{L}} ϙ^3 - \sum_{\text{R}} ϙ^3 = 0\;},
$$

identically, for every state and every charge. This is the algebraic statement that the framework's abelian group factor is **vector-like**, and it is the reason that factor cannot be weak hypercharge: hypercharge is chiral, with independent left and right charges, and it is precisely the independent left and right charges that make the cubic sum a condition rather than a tautology. The companion articles on chiral fermions and on the Standard Model article make the same point.

## Anomaly Cancellation on the Standard Model Spectrum

**The conditions.** For $SU(3)_c\times SU(2)_L\times \mathrm{U}(1)_Y$ the vanishing of the triangle coefficients gives four independent conditions on the matter content of one generation, all read with the left-handed minus right-handed convention:

$$
\sum Y=0\quad(\text{gravitational}/\mathrm{U}(1)_Y),
\qquad
\sum Y^3=0\quad(\mathrm{U}(1)_Y^3),
$$

$$
\sum_{\text{doublets}} Y=0\quad(SU(2)_L^2\,\mathrm{U}(1)_Y),
\qquad
\sum_{\text{triplet}} Y=0\quad(SU(3)_c^2\,\mathrm{U}(1)_Y).
$$

The doublet sum carries the triplet multiplicity of each doublet and the sum over the triplet index carries the weak multiplicity of each non-singlet state, so both run over all states of the multiplet. The remaining conditions vanish identically rather than by adjustment. $SU(3)_c^3$ vanishes because the triplet content of the quarks is vector-like: writing $A$ for the cubic triplet coefficient of a representation, the doublet supplies $2A(3)$ from its two components and the two right-handed quarks supply $-A(3)$ each, so the sum is $2A(3)-A(3)-A(3)=0$. $SU(2)_L^3$ vanishes because there is no cubic $SU(2)$ Casimir. Every condition with at most one non-abelian generator — an $SU(3)$ generator with two $U(1)$ charges, one $SU(3)$ with one $SU(2)$ and one $U(1)$, and so on — contains a single trace of an $SU(3)$ or an $SU(2)$ generator as a factor, $Y^2\mathrm{Tr}\,[T_a]$ or $Y\,\mathrm{Tr}\,[T_{a,c}]\,\mathrm{Tr}\,[T_{b,L}]$, and both single traces are zero; the reason is the vanishing of a trace, not a property of any particular fermion's charges. The two conditions with a *pair* of generators of the same factor are the exception and they are the two above: $\mathrm{Tr}\,[T_aT_b]\propto\delta_{ab}$ does not vanish, and the content enters through one power of $Y$, so the sum is a real constraint on the hypercharges rather than an identity.

**The spectrum.** One generation, with hypercharge $Y=ϙ-T_3$:

| field | $SU(3)_c$ | $SU(2)_L$ | $Y$ | chirality |
|---|---|---|---|---|
| $Q_L=(u_L,d_L)$ | $3$ | $2$ | $1/6$ | L |
| $u_R$ | $3$ | $1$ | $2/3$ | R |
| $d_R$ | $3$ | $1$ | $-1/3$ | R |
| $L_L=(\xi_{\mathrm{neu},L},e_L)$ | $1$ | $2$ | $-1/2$ | L |
| $e_R$ | $1$ | $1$ | $-1$ | R |

**The verification.** Each condition was computed exactly in rational arithmetic, for one generation, with the left-handed minus right-handed sign convention:

| condition | value (recomputed) |
|---|---|
| $\sum_L Y-\sum_R Y$ | $0$ |
| $\sum_L Y^3-\sum_R Y^3$ | $0$ |
| $SU(2)_L^2\mathrm{U}(1)_Y$ ($\sum_{\text{doublets}}Y$, weighted by the diagonal) | $0$ |
| $SU(3)_c^2\mathrm{U}(1)_Y$ ($\sum_{\text{triplet}}Y$, weak-weighted) | $0$ |

The arithmetic is instructive in one respect: the cubic sum does **not** vanish separately for left- and right-handed fields — for the left-handed content it is $-2/9$ and for the right-handed content it is also $-2/9$ — so the cancellation is a genuine left–right conspiracy and not a per-field accident. That is the sense in which anomaly cancellation *bites*: it relates an assignment to its own mirror image rather than to nothing, which is what makes the conditions restrictive rather than automatic.

**What the conditions constrain, and what they do not.** Anomaly cancellation constrains the hypercharges, the triplet assignments, and the weak representations. It does **not** fix the values uniquely, since four homogeneous equations on several charges have a family of solutions that only further input reduces to the observed spectrum; it does not fix the overall hypercharge normalisation; it says nothing about symmetry singlets; and it does **not** constrain the number of generations, because each generation contributes the sums above independently and $N_g$ copies contribute $N_g$ times zero. The framework's position is the constraint itself: it can state and verify the conditions, and it cannot select the spectrum. The companion article on the number of generations takes up the counting.

**A consistency remark on the chiral assignment.** The conditions are statements about a **chiral** assignment of charges to a state, with independent charges on its two chiral parts: $ϙ_L$ on $\tilde{Ξ}_{L}$ and $ϙ_R$ on $\tilde{Ξ}_{R}$. The framework's own centre does not supply such an assignment; a chiral abelian symmetry can be *written* on a state by giving the two parts independent charges, and it is covariant, with the companion article on chiral fermions deriving from the mass term the selection rule $ϙ_L=ϙ_R$; but it is not generated by the algebra. The Standard Model's hypercharge is therefore an input on the state, and the cancellation is verified on it rather than derived from it.

**A sterile fermion is unconstrained.** A right-handed neutrino, carrying $Y=0$ and no triplet or weak charge, contributes zero to every one of the four sums. Anomaly cancellation therefore gives **no information** about the existence or the number of sterile fermions, and a symmetry singlet Majorana mass for such a field is not forbidden by any anomaly condition. This is the fermion-sector statement that makes the see-saw mechanism of the companion article possible at all: the heavy state whose mass suppresses the light neutrino mass carries no symmetry quantum numbers, and the spectrum that cancels the anomalies is silent about it.

## The Framework's Own Structure is Anomaly-Free

Two statements, both exact, close the loop between the algebra and the consistency condition.

- **The central $\mathrm{U}(1)$ is vector-like and therefore anomaly-free.** The centre $\mathbb{B}_{C}$ acts as a scalar; every coefficient of every state carries the same charge, the left and right spectra coincide, and $\sum_L ϙ^3-\sum_R ϙ^3=0$ identically. The framework's abelian factor cannot produce an anomaly.
- **The $\mathrm{SU}(2)$ inside $\mathbb{B}_{\Phi}$ is anomaly-free identically.** Its triangle coefficient vanishes for every representation by the computation above, and the sign rule makes the statement independent of the fermion content. The framework's non-abelian factor cannot produce an anomaly either.

The consequence is worth stating plainly: **the biquaternion framework's own connections pass the anomaly consistency test automatically.** A anomaly is a failure mode the framework does not have. What the framework also does not have is a **chiral** symmetry group — a factor assigning independent left and right charges — and it is exactly the chiral factors that make anomaly cancellation a nontrivial condition. So the framework is anomaly-free for the simple reason that it is not chiral where it is made local, and the Standard Model's nontrivial cancellation lives in the part of its group that the framework does not generate.

**The global anomaly.** There is a second consistency condition, discrete rather than perturbative: Witten's global $SU(2)$ anomaly makes an $SU(2)$ connection theory with an odd number of Weyl doublets inconsistent, because the fermion determinant changes sign under a large local transformation. For the framework's $\mathrm{SU}(2)$ the fermion content on the algebra is vector-like, so its Weyl doublets come in pairs and their number is even, and the condition is satisfied immediately; on the Standard Model's $SU(2)_L$ the number of doublets per generation is four — three copies of $Q_L$ and the lepton doublet $L_L$ — which is even, so the condition is satisfied by the spectrum. The statement is standard and is recorded here as the discrete counterpart of the triangle condition.

## The Anomaly as a Topological Density

**The density is a total derivative.** In four dimensions the abelian anomaly density is the divergence of a Chern–Simons current, in the normalisation of the companion article on instantons,

$$
\langle\tilde\nabla_\Phi,\tilde J_{\Phi,\mathrm{CS}}\rangle_{\natural} = \tfrac12\,\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma} ,
\qquad
J_{\mathrm{CS},\imath} = \sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath} F_{\rho\sigma} ,
$$

so the anomaly is invisible in the local equations of motion of the connection and is detected only by the charge it transports. Integrating the divergence over a region whose spatial boundary carries no flux,

$$
\delta Q_5=\int d^4r\,\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5}\rangle_{\natural}
=-\frac{e^2}{16\pi^2}\int d^4r\,\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}
=-\frac{e^2}{8\pi^2}\,\delta N_{\mathrm{CS}},
\qquad
N_{\mathrm{CS}}=\int d^3r\,J_{\mathrm{CS},r'_t} .
$$

The coefficient and the two minus signs are one chain: the boxed divergence carries the minus of the all-low notation, and $\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=2\,\partial\cdot J_{\mathrm{CS}}$ turns the density into a divergence, so the axial charge is minus $\frac{e^2}{8\pi^2}$ times the change in Chern–Simons number. The magnitude is the standard one; only the sign of $J_{\mathrm{CS}}$ is a convention, and the article fixes it once here.

The axial charge therefore follows the Chern–Simons charge and changes only when the latter does — by a large local transformation, which in the Euclidean continuation is an instanton. This is the standard topological interpretation of the anomaly, and the companion article on instantons supplies the framework's form of the topological charge: its density is the invariant $I_2=\vec E\cdot\vec B$, whose integral over a configuration is the instanton number. In the biquaternion language the anomaly transports axial charge into the winding of the material-sector connection; both are framework objects, and neither needs an object beyond the algebra.

**The index.** The integrated anomaly is twice the index of the massless Dirac operator,

$$
\int d^4r\,\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5}\rangle_{\natural} = 2\,\mathrm{ind}(D) ,
\qquad
\mathrm{ind}(D)=n_R-n_L ,
$$

where $D$ is the massless Dirac operator of the pair above, the representative of $\tilde\nabla_\Phi$ on the state, taken on the Euclidean continuation so that the index is defined on a compact manifold, and $n_R$ and $n_L$ are the numbers of right- and left-handed zero modes of $D$ in the background. The general statement is the Atiyah–Singer theorem, and the zero-mode count and the index theorem belong to the corpus's general connection apparatus rather than to the fermion sector. The two facts the fermion sector uses are immediate consequences and are all that is needed here: the **integrated** anomaly is an integer, which is why the coefficient cannot be renormalised — no continuous parameter interpolates between integers. The integer is the charge normalised with the coupling, $N=\frac{e^2}{32\pi^2}\int d^4r\,\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$, which is what charge quantisation makes integral; the unnormalised Chern–Simons number above is related to it by $N=\frac{e^2}{16\pi^2}N_{\mathrm{CS}}$. The boxed coefficient then reads $\delta Q_5=-2\delta N$, so a unit of topological charge violates the axial charge by **two** units per fermion flavour — the factor two being the two chiralities the index counts as $n_R-n_L$. The divergence identity, the density, and the integer are one statement.

**The consistency of the picture.** The three interpretations of the anomaly — the triangle diagram with its trace, the Chern–Simons divergence with its boundary charge, and the index of the Dirac operator — are three faces of one object. The triangle gives the coefficient; the total-derivative form gives its topological character; the index gives its integrality. In the framework the coefficient is the standard spinor trace weighted by the basis operator, the density is a field invariant ($I_2$), and the integral is a winding number of the material-sector connection. The article has stated the weight and the density and referred the integral to the general apparatus.

## The Non-Abelian Anomaly and Its Consistency

**The consistency problem.** For a Yang–Mills theory the anomalous divergence is not simply $\langle\tilde\nabla_\Phi,\tilde J_{\Phi,a}\rangle_{\natural}\propto\sum_{b,c}A_{abc}\,\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$; the current itself is defined only up to a local polynomial in the connection (the Bardeen counterterm), and the requirement is not just that the coefficient vanish but that the anomaly be expressible as the transformation of a local functional — the Wess–Zumino term — so that the local variation of the effective action is local and the theory remains consistent. The condition on the matter spectrum is the vanishing of the symmetrised trace $A_{abc}=\mathrm{Tr}_R[T_a\{T_b,T_c\}]$ used above; the finer statement is that the anomaly is a **consistent** (Bardeen) anomaly, whose form is fixed by the Wess–Zumino consistency condition rather than by the covariant triangle alone. Both are standard, and the corpus transcribes them; the fermion sector needs only the condition $A_{abc}=0$.

**The obstruction to a covariant current.** One structural point belongs here because it is easy to state wrongly. In four dimensions the anomaly is a total derivative, yet one cannot have a current that is simultaneously **covariant** and **conserved**: the covariant current has a nonzero divergence, the conserved current is not covariant, and the two differ by the Chern–Simons term. The framework's connection currents, built on the $\mathrm{SU}(2)$ connection of the companion articles, inherit this; there is nothing in the algebra that removes it, and the resolution is the standard Bardeen counterterm, not a biquaternion identity. The condition for consistency is the vanishing of $A_{abc}$, and the framework's own $A_{abc}$ vanishes identically, so the framework never has to face the obstruction for its own connections.

**Anomaly matching.** A further standard consequence is 't Hooft's anomaly matching: the anomaly coefficients of the unbroken global symmetries must be the same in the ultraviolet and in the infrared, because the anomaly is one-loop-exact and cannot be generated or destroyed by the strong dynamics. For quantum chromodynamics this is one of the constraints on the spectrum of massless composite fermions. The framework has no confinement and no composite spectrum, so it cannot use the matching conditions; it records them as a property of the anomaly that survives any dynamics, and therefore as a constraint any future framework completion would have to satisfy.

## The 't Hooft Vertex and the $\mathrm{U}(1)_A$ Problem

**The vertex.** The axial anomaly can be written as an effective interaction. For $N_f$ massless flavours, a single instanton of the strong connection generates a $2N_f$-fermion vertex — the 't Hooft determinant — which is chirally non-invariant:

$$
\mathcal{L}_{\text{'t Hooft}} \;\propto\; \det_{f,f'}\big(\tilde{Ξ}_{fL}^{\dagger}iR_{\mathrm{axf},\vec e_x}\tilde{Ξ}_{f'R}\big) + \text{h.c.},
$$

with one factor of each left- and each right-handed field, the determinant running over the flavour labels $f,f'$. The operator has the quantum numbers of the anomaly, it breaks the axial $\mathrm{U}(1)_A$, and it leaves the non-abelian chiral symmetry $SU(N_f)_L\times SU(N_f)_R$ intact. In the fermion sector this is the anomalous counterpart of the condensate: where the condensate breaks the axial symmetry **spontaneously**, the 't Hooft vertex breaks its axial $\mathrm{U}(1)$ subgroup **explicitly**, and the two together are what resolve the $\mathrm{U}(1)_A$ problem of quantum chromodynamics. The vertex is a six-fermion operator for $N_f=3$; the framework carries it as a product of the bilinears it already has, since each factor $\tilde{Ξ}_{fL}^{\dagger}iR_{\mathrm{axf},\vec e_x}\tilde{Ξ}_{f'R}$ is the linear chiral pairing of the mass term.

**What is not treated.** The resolution of the $\mathrm{U}(1)_A$ problem in full involves the $\theta_{\mathrm{vac}}$ parameter, the vacuum angle, and — if it is a symmetry — the axion; the $\theta_{\mathrm{vac}}$ parameter belongs to the corpus's general connection apparatus, and the axion to the spin-$0$ subcategory. This article states only the fermion-sector fact: the anomaly generates a chirally non-invariant multifermion vertex, and the divergence identity of the section *The Axial Anomaly* is its local form.

## The Objects Involved, and the One That Is Not

**Two traces, and only two.** Every anomaly coefficient in this article is a product of two independent traces: the **spinor trace**, over the four complex dimensions of the algebra, which supplies $\epsilon_{\imath\jmath\rho\sigma}$, and the **symmetry trace** over the representation, which supplies $A_{abc}=\mathrm{Tr}_R[T_a\{T_b,T_c\}]$. In the abelian case the second is the cubic charge sum. The two are computed separately because they act on different indices, and the anomaly is their product.

**The chiral trace is a difference.** The basis operator takes two values, and the trace of a composite with $\mathsf{V}_{\mathrm{vol}}$ is the trace on the part where the value is $-1$ minus the trace on the part where it is $+1$. The chirality-weighted trace is therefore a **difference** and not a sum, which is the algebraic origin of the left-minus-right rule: a left-handed state contributes with one sign and a right-handed one with the other, and the anomaly is their difference. On the identity action the two parts have the same dimension and the difference vanishes,

$$
\mathrm{tr}(\mathsf{V}_{\mathrm{vol}})=0 ,
$$

the identity that keeps the chirality-weighted trace free of an identity term, so that the anomaly is a total derivative rather than a shift of the vacuum energy.

**The object that is not involved.** The framework's state pairing, $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, is the pairing of the Hermitian sector $\mathbb{B}_{\Psi}$: it is the scalar part of a product, doubled by the dimension of the $2\times2$ image. It is **not** the object that computes an anomaly. The anomaly reads two matrices, the $4\times4$ array of the algebra's regular representation and the array of the symmetry representation; neither is the scalar-part pairing, and substituting one for the other would be a category error. The pairing of $\mathbb{B}_{\Psi}$ is used in the companion articles for expectation values of observables. The distinction is stated here because older places in the series call both "the trace".

## What the Framework Supplies, Transcribes, and Does Not Supply

| Item | Status |
|---|---|
| The $\epsilon_{\imath\jmath\rho\sigma}$ of the anomaly | **Transcribed** from the standard spinor trace; written out under its gamma names in the legacy section, not re-derived |
| The anomaly's chiral weight as an element of the algebra: $\mathsf{V}_{\mathrm{vol}}$, the basis operator the mass applies and $i$ times the fifth basis operator, with $\mathrm{tr}(\mathsf{V}_{\mathrm{vol}})=0$ | **Supplied** by the corpus's own display (*Special Element Conventions*, §*The Chirality Convention*); chirality is not an extra ingredient, and the vanishing trace is what makes the anomaly a total derivative |
| The axial anomaly density as a multiple of the framework's invariant $I_2=\vec E\cdot\vec B$ | **Supplied** (with the instanton article's normalization); the coefficient is standard, the density being $-\frac{e^2}{2\pi^2}I_2$ |
| The exactness of the anomaly coefficient (Adler–Bardeen) | **Transcribed**; the index-theoretic reason belongs to the general connection apparatus |
| The Standard Model's cancellation conditions and their verification | **Transcribed** and recomputed exactly |
| Anomaly-freedom of the framework's own $\mathrm{U}(1)$ and $\mathrm{SU}(2)$ | **Supplied**; vector-like centre and no cubic Casimir |
| A chiral symmetry group, and the spectrum it would constrain | **Not supplied**; the centre is vector-like and the $\mathrm{SU}(2)$ acts vector-like on the algebra |
| The $\theta_{\mathrm{vac}}$ parameter, the $\mathrm{U}(1)_A$ problem, and the axion | **Outside**; the $\theta_{\mathrm{vac}}$ parameter belongs to the general connection apparatus, the axion to the spin-$0$ subcategory |
| The number of generations | **Not constrained** by cancellation; treated separately |

## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, $\gamma_0^2=I_4$ and $\gamma_{\imath}^2=-I_4$. The frame belongs to the coordinate, not to the array.

The gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb{C})=M_4(\mathbb{C})$, not a different algebra. The left and right multiplications act by $L_a\tilde{Ξ}=a\tilde{Ξ}$ and $R_b\tilde{Ξ}=\tilde{Ξ} b$, and the five basis operators of the body become

$$
\gamma_0=iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\quad \gamma_1=iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},\quad \gamma_2=iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\quad \gamma_3=iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y},\quad \gamma_5=-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z} .
$$

The same in the axis-free display:

$$
\gamma_0=iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x},\quad \gamma_1=iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y},\quad \gamma_2=iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y},\quad \gamma_3=iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y},\quad \gamma_5=-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z} .
$$

$\gamma_5$ is that basis operator under its gamma name; the central grading $\xi_{\mathrm{ad}}=i\tilde{Ζ}_{\mathrm{ad}}$ — the difference of the two central idempotents of the complexified algebra, so $\xi_{\mathrm{ad}}^2=e_t$ — is a different object, represented by $\gamma_5$ on the Dirac module.

The dictionary is complex-linear; over $\mathbb{R}$ the products span $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$ and the basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$.

**The body's basis operators under their gamma names.** Because $L_{\mathrm{pau},e_t}$ is the identity, $\gamma_5=-iR_{\mathrm{pau},\vec e_z}$: the chirality basis operator of the body is $\gamma_5$ itself, and the identity $\mathrm{tr}(\gamma_5)=0$ of the traces section is its vanishing signed trace. The generator basis operator of the coordinate $x_{\imath}$ is $\gamma_{\imath}$, and the fifth basis operator is $\gamma_0\gamma_1\gamma_2\gamma_3=-i\gamma_5$. The single collapse behind every simplification in the body is

$$
i\,\gamma_{\imath}=-L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}} ,
$$

In the axis-free display:

$$
i\,\gamma_{\imath}=-L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}} ,
$$

so multiplying a generator basis operator by $i$ trades it for a plain one; four such basis operators therefore carry $i^4=+1$ and no residual unit. Under these names the five-index trace the anomaly needs is the one in the display below; the body does not state it, because its value is the standard one and this article does not re-derive it.

**The identities the body cites.** In the $\gamma$ reading, with $\epsilon_{0123}=+1$,
$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad
(\gamma_{\imath})^2=-I_4,\qquad
\gamma_5^2=I_4,\qquad
\{\gamma_{\imath},\gamma_5\}=0,
\qquad \varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1),$$
$$
[\gamma_{\imath},\gamma_{\jmath}]=2\gamma_{\imath}\gamma_{\jmath}\quad(\imath\ne\jmath),\qquad
[\gamma_a,S_{cd}]=\varepsilon_a\delta_{ac}\gamma_d-\varepsilon_a\delta_{ad}\gamma_c,\qquad
S_{cd}=\tfrac14[\gamma_c,\gamma_d],
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath})=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\mathrm{tr}(\gamma_5\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)=-4i\,\epsilon_{\imath\jmath\rho\sigma},
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)
=4\bigl(\varepsilon_{\imath}\delta_{\imath\jmath}\varepsilon_\rho\delta_{\rho\sigma}-\varepsilon_{\imath}\delta_{\imath\rho}\varepsilon_{\jmath}\delta_{\jmath\sigma}+\varepsilon_{\imath}\delta_{\imath\sigma}\varepsilon_{\jmath}\delta_{\jmath\rho}\bigr).
$$
The first display is the anticommutation relations the body's basis operators obey, together with the basis operator's square and its anticommutation; the second gives the Lorentz generators $S_{cd}$ and their commutator with a generator; the last two give the traces the anomaly needs. All of them were recomputed on the module's explicit $4\times4$ representation, the five-index trace over all $4^4$ index assignments.

**The display.** Every array printed in this section is given twice: in the Peirce display first, labelled $\mathrm{pau}$, whose arrays are the ones the literature prints, and in the axis-free display after it, labelled $\mathrm{axf}$, which is the display of the body and of the corpus. The two are carried into one another by $L_{\mathrm{axf},e_{\imath}}=C_{\Pi}L_{\mathrm{pau},e_{\imath}}C_{\Pi}^{-1}$, and a conjugation by $C_{\Pi}$ changes no product, no anticommutator, no trace and no determinant, so every identity of the section holds in both. An array is a statement about one display; a basis operator named in the running text keeps the Peirce label, and its axis-free array is the conjugate. The label names the array and not the operator.

## Summary

An anomaly is a quantum breaking of a classical symmetry. The axial anomaly is the failure of the chiral rotation to preserve the measure; for a charged Dirac fermion its divergence is the standard Adler–Bell–Jackiw result,

$$
\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5}\rangle_{\natural} = 2m\,\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}\bigl(\tilde{Ξ}\,\vec e_z\bigr) - \frac{e^2}{16\pi^2}\,\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma},
$$

where the two imaginary units of the mass term have been reduced by $i(-i)=+1$. The contraction in it evaluates to $+8\,\vec E\cdot\vec B$ all-low, so the anomaly density is $-\frac{e^2}{2\pi^2}\,I_2$, the textbook value, a fixed multiple of the framework's second field invariant $I_2=\vec E\cdot\vec B$: the anomaly's pseudoscalar density is the biquaternion field's own pseudoscalar invariant. The $\epsilon$ tensor of the anomaly is the standard spinor trace and is transcribed, not re-derived. What the framework supplies is the chirality of the algebra as the anomaly's chiral weight, $\mathsf{V}_{\mathrm{vol}}$ being the basis operator the mass applies and $i$ times the fifth basis operator, so that the anomaly's pseudoscalar density is the algebra's own invariant $I_2$.

The anomaly is the triangle coefficient $\mathrm{Tr}_R[T_a\{T_b,T_c\}]$, and its vanishing is a consistency condition on the chiral spectrum. The article verified the Standard Model's four conditions — $\sum Y=0$, $\sum Y^3=0$, $\sum YT_3^2=0$, and the sum over the triplet index — exactly, for one generation, with a left-minus-right sign convention; the cubic sum does not vanish on either chirality alone — the raw sums are $-2/9$ for the left-handed content and $-2/9$ for the right-handed content — so it cancels only when the left-minus-right sign rule is applied.

The framework's **own** structure is anomaly-free identically: the central $\mathrm{U}(1)$ is vector-like, so its cubic charge sum vanishes, and $\mathrm{SU}(2)\subset\mathbb{B}_{\Phi}$ has no cubic Casimir, so its triangle coefficient vanishes for every representation. A anomaly is therefore a failure mode the framework does not have — for the structural reason that the framework is not chiral where it fixing conditions. The Standard Model's chiral spectrum, on which cancellation is nontrivial, is an input the framework hosts and constrains but does not select.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | The biquaternion algebra; *Algebra and Element Conventions* |
| $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$ | Informational (Hermitian) and material (anti-Hermitian) sectors |
| $\mathbb{B}_{C}$ | The centre; the vector-like abelian factor |
| $\tilde\nabla_\Phi$, $\Box_\Phi$ | Gradient and d'Alembertian in the material reading; the symbols are the conventions' (*Algebra and Element Conventions*, *Operator and Calculus Conventions*) |
| $L_{a}R_{b}$ | The two-sided basis operator, named only where the operator itself is the subject (*Operator Family Conventions*) |
| $Q\mapsto ie_{\imath} Q\vec e_{\mathrm{spt}(\imath)}$ | The frame basis operator of the coordinate $x_{\imath}$ by what it does; the basis operator is *Matrix Representations Conventions* |
| $\tilde{Ξ}$, $\tilde{Ξ}_{L}$, $\tilde{Ξ}_{R}$ | The state and its two values under $\mathsf{V}_{\mathrm{vol}}$; *Special Element Conventions*, §*The Chirality Convention* |
| $\mathsf{V}_{\mathrm{vol}}:\ Q\mapsto-iQ\vec e_z$ | The basis operator; $i$ times the fifth basis operator |
| $\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}$ | Dirac adjoint; a pairing of two states, not an action |
| $\mathrm{tr}(\mathsf{V}_{\mathrm{vol}})=0$ | The chirality-weighted trace of the identity vanishes |
| $\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R}$ | The one-sided Dirac pair, one equation per chirality |
| $(\tilde\nabla_\Phi)^{\natural}F=-im\bar{F}\vec e_z$ | Two-sided Dirac equation; the mass term is the basis operator applied to $\bar{F}$ |
| $-R_{\mathrm{axf},\vec e_z}$, the four frame basis operators composed in the order $z,y,x,t$ | The fifth basis operator; the basis operator is $i$ times it |
| $\mathrm{tr}$, $\mathrm{Tr}_R$ | The diagonal sum of a $4\times4$ matrix standing in the same display, and of the matrix of the symmetry representation |
| $\epsilon_{\imath\jmath\rho\sigma}$ | Alternating symbol, written all-low with $\epsilon_{0123}=+1$; raising all four indices multiplies it by the product of the four weights, $\prod_{\imath}\varepsilon_{\imath}=-1$, so the textbook's upper-index contraction is the negative of the all-low one, and the anomaly term carries an explicit minus in this notation |
| $j_{\imath}=\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}\,(ie_{\imath}\tilde{Ξ}\vec e_{\mathrm{spt}(\imath)})$, $j_{5\imath}=\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}\,(e_{\imath}\tilde{Ξ}\vec e_z\vec e_{\mathrm{spt}(\imath)})$ | Vector and axial currents; the axial current is the basis operator inserted between the frame basis operator and the state, the right multiplier being $\vec e_z\vec e_{\mathrm{spt}(\imath)}$ in that order |
| $\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5}\rangle_{\natural}=\sum_{\imath}\partial j_{5\imath}/\partial R_{\imath}=2m\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}(\tilde{Ξ}\vec e_z)-\dfrac{e^2}{16\pi^2}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$ | Axial anomaly (ABJ), with the mass term reduced by $i(-i)=+1$; the minus is the lower-index notation, and the divergence is the plain sum, the metric being inside the frame basis operators |
| $F_{\imath\jmath}=\partial \mathcal{A}_{\jmath}/\partial x_{\imath}-\partial \mathcal{A}_{\imath}/\partial x_{\jmath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$, $\kappa=\frac{2\pi ϙ}{h}$ | Non-abelian field strength, in components |
| $I_1=\vec E^2-c^2\vec B^2$, $I_2=\vec E\cdot\vec B$ | Biquaternion field invariants |
| $\tilde{F}=i\vec E-c\vec B$ | Biquaternion field strength |
| $A_{abc}=\mathrm{Tr}_R[T_a\{T_b,T_c\}]$ | Triangle anomaly coefficient |
| $\sum_L-\sum_R$ | Left-handed minus right-handed anomaly sum |
| $T_a$ | $SU(2)$ generators; the symmetrised trace of three vanishes for every representation |
| $Y=ϙ-T_3$ | Hypercharge convention |
| $D$, $\mathrm{ind}(D)=n_R-n_L$ | Massless Dirac operator of the pair; representative of $\tilde\nabla_\Phi$ on the state; its index, with $\int d^4r\,\langle\tilde\nabla_\Phi,\tilde J_{\Phi,5}\rangle_{\natural}=2\,\mathrm{ind}(D)$ |
| $N=\frac{e^2}{32\pi^2}\int d^4r\,\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$, $N_{\mathrm{CS}}=\int d^3r\,J_{\mathrm{CS},r'_t}$ | Topological charge, integral by charge quantisation; $N=\frac{e^2}{16\pi^2}N_{\mathrm{CS}}$ and $\delta Q_5=-2\delta N$ |
| $SU(3)_c\times SU(2)_L\times \mathrm{U}(1)_Y$ | Standard-model symmetry group (standard notation, not framework objects) |
| $c=1/\sqrt{\epsilon\mu}$, $c_0$ | Speed of light in the medium; in vacuum |
| $a,b,c$; ${\imath},\jmath$ | Internal triplet and spacetime indices, both written low; every contraction over them is an explicit sum |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- S. L. Adler, "Axial-vector vertex in spinor electrodynamics," *Physical Review* **177** (1969) 2426–2438, for the axial anomaly and the triangle diagram.
- J. S. Bell and R. Jackiw, "A PCAC puzzle: $\pi_\to\gamma\gamma$ in the $\sigma$-model," *Nuovo Cimento A* **60** (1969) 47–61, for the anomaly and its physical consequence.
- S. L. Adler and W. A. Bardeen, "Absence of higher-order corrections in the anomalous axial-vector divergence equation," *Physical Review* **182** (1969) 1517–1536, for the exactness of the one-loop anomaly.
- W. A. Bardeen, "Anomalous Ward identities in spinor field theories," *Physical Review* **184** (1969) 1848–1857, for the non-renormalisation of the anomaly and the consistent anomaly.
- C. Bouchiat, J. Iliopoulos, and P. Meyer, "An anomaly-free version of Weinberg's model," *Physics Letters B* **38** (1972) 519–523, for the hypercharge assignments required by anomaly cancellation.
- D. J. Gross and R. Jackiw, "Effect of anomalies on quasi-renormalizable theories," *Physical Review D* **6** (1972) 477–493, for the consistency condition on a chiral connection theory.
- E. Witten, "An $SU(2)$ anomaly," *Physics Letters B* **117** (1982) 324–328, for the global (discrete) anomaly.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the triangle calculation, the trace identities, and the Standard Model cancellation conditions.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 2 (Cambridge, 1996), for the anomaly, its topological character, and the $\mathrm{U}(1)_A$ problem.
- K. Fujikawa, "Path-integral measure for gauge-invariant fermion theories," *Physical Review Letters* **42** (1979) 1195–1198, for the path-integral derivation of the anomaly.
- M. F. Atiyah and I. M. Singer, "The index of elliptic operators: III," *Annals of Mathematics* **87** (1968) 546–604, for the index theorem that makes the anomaly coefficient topological.
