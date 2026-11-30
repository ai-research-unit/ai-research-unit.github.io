# __The Quantized Scalar Field in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-quantized-scalar-field-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The companion article *Canonical Quantization of the Biquaternion Klein–Gordon Field* promotes the classical central-valued field $\tilde{Ξ}=\xi\,e_t$ to an operator, imposes the equal-time commutators, expands it in the parent's plane waves, and obtains the mode algebra, the Fock space and the Hamiltonian. It leaves one object unexamined for its own sake: the **field operator** $\tilde{Ξ}_{\mathrm{fop}}(\tilde R_\Phi)$ itself. This article is about that object — what kind of thing it is, how it splits, what its algebra is, how it transforms, and what its correlation functions are.

The distinction from the companion quantization is the same as the distinction between the Dirac equation article and the *solutions* article of the spin-$\tfrac12$ sector. There the field equation was one subject and the space of its solutions, with the plane waves, normalizations and spin sums, was another. Here the mode algebra was one subject, and the field operator built from it is another. The article's question is exact:

> In what sense is the operator-valued field of the framework a **biquaternionic** object, and in what sense is it merely an operator constructed on a module?

Three answers organise the article, and they are not the same answer.

1. **Its value space.** The field is central-valued: at each event it is an operator times $e_t$, so its value-space indices are trivial, its Lorentz transformation has no spin part, and it commutes with every element of the algebra. This is the operator form of the statement that spin $0$ lives in the centre.
2. **Its algebra.** The field is an operator-valued distribution, unbounded, and its commutator with its adjoint is a **multiple of the identity**, the commutator function. The field therefore generates a CCR algebra whose brackets are central; the non-commutativity of the field is a fixed c-number function, not an operator. This is what makes the scalar field bosonic, and it is the structure $\mathbb{B}$ cannot host, as the companion article *Fock Space and Creation/Annihilation Operators in Biquaternionic Form* proves.
3. **Its phases.** The only biquaternion structure the field carries is the transport of the central phase $\exp(\pm i\theta_{\mathrm{pwp}})$, with the mode angle $\theta_{\mathrm{pwp}}=\mathrm{Sc}(\tilde P_{\Phi}\tilde{R}_\Phi^{\natural})\frac{2\pi}{h}$ real because a scalar part over $\frac{h}{2\pi}$ is a real number, and the transport of the central phase $\exp(\pm i\theta_{\mathrm{pwp}})$ and the centrality of that phase. The mass shell is a level set of the biquaternion norm; the exponentials are central unitaries; the Lorentz rotors act trivially on them.

The article is organised as follows. The next section treats the field as an operator-valued distribution and fixes its value space. The following section separates its positive- and negative-frequency parts. The next section treats the real and complex cases and charge conjugation. The section after that establishes the c-number character of the field commutator. The next section gives the two-point functions and the propagator, read through the biquaternion norm. A section treats the transformation of the field operator under the Poincaré group and the central phase. The final section separates what is standard from what is open.

- Companion article *Canonical Quantization of the Biquaternion Klein–Gordon Field*, for the Lagrangian, the equal-time commutators, the mode algebra, and the Hamiltonian.
- Companion article *The Klein–Gordon Equation in Biquaternionic Form*, for the field equation, its two branches, and the mass-shell condition.
- Companion article *Noether's Theorem in Biquaternionic Form*, for the $\mathrm{U}(1)$ current $\tilde J_{\Phi}\in\mathbb{B}_{\Phi}$ and the energy–momentum tensor.
- Companion article *Four-Vectors and the Interval*, for the material four-wavevector, the biquaternion norm, and the plane-wave phase.
- Companion article *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, for the trace argument that excludes a bosonic mode from $\mathbb{B}$ and for the Fock construction the field acts on.
- Companion article *The Spin–Statistics Theorem in Biquaternionic Form*, for the connection between spin and the c-number commutator.

## The Field Operator and Its Value Space

Quantization replaces the classical field by an operator-valued distribution. For a test function $f$ on spacetime, the smeared field is

$$
\tilde{Ξ}_{\mathrm{fop}}(f)=\int d^4r\,f(x)\,\tilde{Ξ}_{\mathrm{fop}}(\tilde R_\Phi),
\qquad
\tilde{Ξ}_{\mathrm{fop}}(f)^\dagger=\int d^4r\,f^*(x)\,\tilde{Ξ}_{\mathrm{fop}}(\tilde R_\Phi)^{*},
$$

and it is this smeared object, not the point value, that is a well-defined operator on the Fock space. The point value is recovered formally as $f\to\delta^{(4)}(x-x_0)$. The field is unbounded, as any field with an infinite ladder must be, and its domain is the finite-particle subspace of the Fock space.

The value space of the field is the centre. In the mode expansion

$$
\tilde{Ξ}_{\mathrm{fop}}(\tilde R_\Phi)=\xi_{\mathrm{fop}}(r_x)\,e_t,
\qquad
\xi_{\mathrm{fop}}(r_x)=\int\!\frac{d^3p}{h^{3}}A_{\vec p}
\left(a_{\mathrm{fop},\vec p}\exp(-i\theta_{\mathrm{pwp}})+{b_{\mathrm{fop},\vec p}}^\dagger \exp(+i\theta_{\mathrm{pwp}})\right),
$$

where $A_{\vec p}^{2}=\frac{h c}{4\pi E_{\vec p}}$, a length: the mode amplitude is named through its square, because a root of the mode energy is a half power of the base units.

Here $\theta_{\mathrm{pwp}}:=\frac{2\pi p\cdot x}{h}=\omega_{\vec p}r'_t-\vec p\cdot\vec r$ is the plane-wave angle in momentum notation: $p$ and $x$ are real, so the exponent is $i$ times a real number and the mode factor is a phase of modulus one.

every coefficient multiplies the central unit $e_t$. Three consequences follow immediately and are worth stating separately.

- **The field commutes with the algebra.** For every $\tilde Q\in\mathbb{B}$ and every test function, $[\tilde{Ξ}_{\mathrm{fop}}(f),\tilde Q]=0$ in the sense that the field carries no value-space index on which $\tilde Q$ could act. The algebra's action on the state module and the field's action on the Fock space are independent; the field is a scalar with respect to $\mathbb{B}$.
- **There is no spin part to its Lorentz transformation.** A field in a nontrivial representation of the Lorentz group transforms by a rotor $\tilde U\in\mathbb{B}_{\Psi}$ acting on its indices. A central element is fixed by rotor conjugation, $\tilde U\tilde{Ξ}\tilde U^{*}=\tilde{Ξ}$, because $\tilde{Ξ}$ commutes with $\tilde U$ and $\tilde U\tilde U^{*}=e_t$. The triviality of the spin-$0$ representation is thus an algebraic identity about the centre, not an assumption.
- **The field is not an element of $\mathbb{B}$.** Its coefficients $a_{\mathrm{fop},\vec p},b_{\mathrm{fop},\vec p}$ are not in the algebra, as the trace argument below shows; the field is an operator on the Fock space built from a module, and the centre is only its value space.

## The Positive- and Negative-Frequency Parts

The decomposition of the field into its two exponential branches is the operator form of the two-branch structure of the parent equation. Define

$$
\xi_{\mathrm{fop}}^{(+)}(x)=\int\!\frac{d^3p}{h^{3}}A_{\vec p}\,a_{\mathrm{fop},\vec p}\,\exp(-i\theta_{\mathrm{pwp}}),
\qquad
\xi_{\mathrm{fop}}^{(-)}(x)=\int\!\frac{d^3p}{h^{3}}A_{\vec p}\,{b_{\mathrm{fop},\vec p}}^\dagger\,\exp(+i\theta_{\mathrm{pwp}}),
$$

so that $\xi_{\mathrm{fop}}=\xi_{\mathrm{fop}}^{(+)}+\xi_{\mathrm{fop}}^{(-)}$ and $\xi_{\mathrm{fop}}^{\dagger}=\xi_{\mathrm{fop}}^{(+)\dagger}+\xi_{\mathrm{fop}}^{(-)\dagger}$, with $\xi_{\mathrm{fop}}^{(+)\dagger}$ containing ${a_{\mathrm{fop},\vec p}}^\dagger$ and $\xi_{\mathrm{fop}}^{(-)\dagger}$ containing $b_{\mathrm{fop},\vec p}$. Two facts fix the interpretation.

**The positive-frequency part annihilates the vacuum.** Because $a_{\mathrm{fop},\vec p}|0\rangle=0$ for every $\vec p$,

$$
\xi_{\mathrm{fop}}^{(+)}(x)|0\rangle=0,
\qquad
\langle0|\xi_{\mathrm{fop}}^{(-)}(x)=0 ,
$$

so $\xi_{\mathrm{fop}}^{(+)}$ is the **annihilation part** and $\xi_{\mathrm{fop}}^{(-)}$ the **creation part**. The same statement in the biquaternion notation is that the annihilation part is the transport of the vacuum by the positive-frequency central phase.

**The frequency split is Lorentz invariant.** The split is defined by the sign of the energy, and the sign of the energy is preserved by orthochronous Lorentz transformations; equivalently, the positive-frequency part continues analytically in the upper half of the complex time plane when the phase is written $\exp(-i\theta_{\mathrm{evo}})$. This is the standard statement that the Wightman function is the boundary value of an analytic function, and the framework's central phase $\exp(-i\theta_{\mathrm{pwp}})$ is the phase in which the statement is made.

The angle is $\theta_{\mathrm{evo}}$, the scalar part of $\tilde H_\Psi$ times the interval over $\frac{h}{2\pi}\,c$: the generator is anti-Hermitian, so its scalar part is purely imaginary and the angle is real.

## Real and Complex Scalar Fields

The framework admits both cases, and their difference is the standard one, sharpened by the algebra's conjugation structure.

**The complex (charged) field.** Here $\xi_{\mathrm{fop}}^{\dagger}\ne\xi_{\mathrm{fop}}$, and the expansion contains two independent operator sets, $a_{\mathrm{fop},\vec p}$ and $b_{\mathrm{fop},\vec p}$. The field carries a conserved $\mathrm{U}(1)$ charge, with $[Ϙ_{\mathrm{fop}},\xi_{\mathrm{fop}}]=-\xi_{\mathrm{fop}}$ and $[Ϙ_{\mathrm{fop}},\xi_{\mathrm{fop}}^{\dagger}]=+\xi_{\mathrm{fop}}^{\dagger}$, so the field operator has a definite charge and its conjugate has the opposite one. The charge is the Noether charge of the current $\tilde J_{\Phi}\in\mathbb{B}_{\Phi}$ of the companion article *Noether's Theorem in Biquaternionic Form*.

**Charge conjugation.** The map that exchanges particles and antiparticles is

$$
\mathcal{C}:\ \xi_{\mathrm{fop}}\ \longmapsto\ \xi_{\mathrm{fop}}^{{}\mathcal{C}}=\xi_{\mathrm{fop}}^{\dagger} ,
\qquad
a_{\mathrm{fop},\vec p}\leftrightarrow b_{\mathrm{fop},\vec p},
\qquad
Ϙ_{\mathrm{fop}}\longmapsto-Ϙ_{\mathrm{fop}} ,
$$

and it leaves the commutators and the Hamiltonian invariant. It is an antiunitary-or-$*$-unitary operation according to the convention for the mode operators; the corpus's concern is only that it is the map that reverses the charge, and it is the standard one.

**The real (neutral) field.** Imposing $\xi_{\mathrm{fop}}^{\dagger}=\xi_{\mathrm{fop}}$ forces $b_{\mathrm{fop},\vec p}=a_{\mathrm{fop},\vec p}$ and reduces the expansion to a single set of modes,

$$
\xi_{\mathrm{fop}}(x)=\int\!\frac{d^3p}{h^{3}}A_{\vec p}
\left(a_{\mathrm{fop},\vec p}\exp(-i\theta_{\mathrm{pwp}})+{a_{\mathrm{fop},\vec p}}^\dagger \exp(+i\theta_{\mathrm{pwp}})\right),
$$

in which the field creates and destroys its own antiparticle. The charge vanishes identically, and the $\mathrm{U}(1)$ symmetry of the complex case is not present. In the framework's terms the real field is a **Hermitian central-valued** operator field, while the complex field is a central-valued field whose conjugate is a distinct operator.

**The real structure is not charge conjugation.** The algebra carries the anti-Hermitian conjugation $\tilde{Ξ}^{\flat}=-\tilde{Ξ}^{*}$, which on a central element is $\xi\,e_t\mapsto-\xi^*e_t$. This is the algebra's real structure; it is not the particle–antiparticle exchange, because it acts on the value space rather than on the mode operators and it carries a minus sign. The two operations coincide only after a further convention is fixed, and the framework does not fix one. The four levels at which the corpus uses the name charge conjugation are tabulated in *Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form*. What the framework does supply is the **central phase** $\exp(i\theta_{\mathrm{cen}})$ under which $\xi_{\mathrm{fop}}\to \exp(-i\theta_{\mathrm{cen}})\xi_{\mathrm{fop}}$, generated by the charge; this $\mathrm{U}(1)$ is the group that the companion articles *Goldstone's Theorem in Biquaternionic Form* and *The Higgs Mechanism in Biquaternionic Form* take as the framework's canonical continuous symmetry.

## The Field Algebra: Commutators as c-Numbers

The defining property of a bosonic field is that its commutator is a c-number. From the mode algebra,

$$
\boxed{\;\big[\xi_{\mathrm{fop}}(x),\xi_{\mathrm{fop}}^{\dagger}(y)\big]
=\int\!\frac{d^3p}{h^{3}\,\frac{h c}{4\pi E_{\vec p}}}
\left(\exp(-ip\cdot(x-y)\frac{2\pi}{h})-\exp(+ip\cdot(x-y)\frac{2\pi}{h})\right)
\equiv i\mathcal{P}_{\mathrm{PJ}}(x-y)\;},
$$

while

$$
\big[\xi_{\mathrm{fop}}(x),\xi_{\mathrm{fop}}(y)\big]=0,
\qquad
\big[\xi_{\mathrm{fop}}^{\dagger}(x),\xi_{\mathrm{fop}}^{\dagger}(y)\big]=0 .
$$

The right-hand side of the first relation is a multiple of the identity, so the field generates a **CCR algebra** whose brackets are central; the field is an operator, but the failure of its operators at two events to commute is a fixed function of the separation and not an operator. This is the precise sense in which the scalar field is a classical field with operator coefficients. For the Dirac field the analogous object is an operator-valued matrix, and the difference is exactly the difference between bosonic and fermionic quantization.

The field commutator has the three physical properties recorded for it in the companion quantization. At equal times it vanishes, because the momentum integrand is odd; for spacelike separation it vanishes, which is microcausality; and its support is the light cone and its interior, which is the causal structure the quantization preserves.

## The Two-Point Functions and the Propagator

The field operator's content is exhausted by its correlation functions. The basic one is the **Wightman function**

$$
\boxed{\;W(x-y)=\langle0|\xi_{\mathrm{fop}}(x)\xi_{\mathrm{fop}}^{\dagger}(y)|0\rangle
=\int\!\frac{d^3p}{h^{3}\,\frac{h c}{4\pi E_{\vec p}}}\,\exp(-ip\cdot(x-y)\frac{2\pi}{h})\;},
$$

which is precisely the positive-frequency part of the commutator function and is annihilated by the Klein–Gordon operator in each variable,

$$
\left(\Box_{\Phi}-\mu^2\right)W(x-y)=0,
$$

because every mode in the integral is on shell. The Feynman propagator is the time-ordered combination

$$
\mathcal{G}_F(x-y)=\langle0|T\,\xi_{\mathrm{fop}}(x)\xi_{\mathrm{fop}}^{\dagger}(y)|0\rangle
=\mathrm{J}(x_0-y_0)W(x-y)+\mathrm{J}(y_0-x_0)W(y-x),
$$

whose momentum-space form is

$$
\mathcal{G}_F(p)=\frac{-i}{N+\mu^{2}-i\epsilon},
\qquad
N=-\omega^{2}+\vec p^{2} ,
$$

with the $i\epsilon$ prescription that selects the positive-frequency part for the forward propagation. Its scalar two-point function is the Green's function of the parent equation; the companion article *The Feynman Propagator in Biquaternionic Form* constructs the analogous object for the spin-$\tfrac12$ field, and the scalar case is the standard one.

The biquaternion interpretation of the propagator is a rewriting of the denominator. With the material four-wavevector $\tilde P_{\Phi}=i\omega\,e_t+\vec p$, the biquaternion norm is $\langle\tilde P_{\Phi}\rangle_{\natural}=(-\omega^2+\vec p^2)e_t$, so that $N=-\langle\tilde P_{\Phi}\rangle_{\natural}$ and

$$
\boxed{\;-\bigl(N+\mu^{2}\bigr)=-\left(\langle\tilde P_{\Phi}\rangle_{\natural}+\mu^2\right),
\qquad
\mathcal{G}_F(\tilde P_{\Phi})=\frac{-i}{N+\mu^{2}-i\epsilon}\;}.
$$

The denominator is the mass-shell function of the parent article: the pole of the propagator is the level set $\langle\tilde P_{\Phi}\rangle_{\natural}=-\mu^2$, and the $i\epsilon$ prescription displaces the pole off the real axis. The two-point function is thus the biquaternion norm's inverse, shifted by the mass; the companion article *The Scalar Field Path Integral in Biquaternionic Form* makes the same statement for the free Gaussian, whose width is the shifted biquaternion norm, and this identification of the pole with the mass-shell level set is the only place where the propagator's biquaternion form is more than a rewriting.

## Transformation of the Field Operator

The Poincaré group acts on the field by

$$
U(\Lambda,a)\,\tilde{Ξ}_{\mathrm{fop}}(\tilde R_\Phi)\,U(\Lambda,a)^{-1}
=\tilde{Ξ}_{\mathrm{fop}}\big(\Lambda\tilde R_\Phi+a\big),
$$

the defining property of a scalar field: no matrix acts on the value space, and the argument is transported by the Lorentz transformation and the translation. In the framework's notation the Lorentz part is a rotor $\tilde U\in\mathbb{B}_{\Psi}$ acting on the material coordinate by conjugation, $\tilde R_\Phi\mapsto\tilde U\tilde R_\Phi\tilde U^{*}$, and the rotor acts trivially on the central value, $\tilde U e_t\tilde U^{*}=e_t$. The spin-$0$ representation is thus the trivial representation of $SU(2)$ on the centre.

The internal symmetry acts by the central phase,

$$
U_{\mathrm{fop},\theta_{\mathrm{cen}}}=\exp(\,i\theta_{\mathrm{cen}} Ϙ_{\mathrm{fop}}),
\qquad
U_{\mathrm{fop},\alpha}\,\tilde{Ξ}_{\mathrm{fop}}\,U_{\mathrm{fop},\alpha}{}^{-1}
=\exp(-i\theta_{\mathrm{cen}})\,\tilde{Ξ}_{\mathrm{fop}},
\qquad
U_{\mathrm{fop},\alpha}\,\tilde{Ξ}_{\mathrm{fop}}^{{*}}\,U_{\mathrm{fop},\alpha}{}^{-1}
=\exp(+i\theta_{\mathrm{cen}})\,\tilde{Ξ}_{\mathrm{fop}}^{{*}} ,
$$

and it commutes with the Poincaré action. The generator $Ϙ_{\mathrm{fop}}$ is the Noether charge of the current $\tilde J_{\Phi}\in\mathbb{B}_{\Phi}$; the phase is central, so it multiplies the field by a central $*$-unitary and does not act on the state module's spinor structure. In this sense the framework's canonical internal symmetry is the group of central phases, and the scalar field is its simplest charged representation.

Two statements must be kept apart, because the corpus uses both. The phase $\exp(-i\theta_{\mathrm{cen}})$ is the **active** $\mathrm{U}(1)$ transformation of the field operator, generated by the charge. The Wick-rotated weight $\exp(-\frac{2\pi S_{E}}{h})$ is a **weight** in a functional integral on the centre, not a transformation of the field; the two are distinct and are not to be identified. The former is a symmetry, the latter is a convergence factor.

## The Schrödinger Functional and the Field Basis

The field operator's representation on states can be made explicit with the field-basis wave functionals, and the connection to the functional-integral formulation of the scalar sector becomes transparent. A state is a functional $\tilde{Ξ}[\xi]$ of configurations; the field acts by multiplication and the momentum by differentiation,

$$
\langle\xi|\xi_{\mathrm{fop}}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)|\tilde{Ξ}\rangle=\xi(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\,\tilde{Ξ}[\xi],
\qquad
\langle\xi|\pi_{\mathrm{fop}}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)|\tilde{Ξ}\rangle=-\frac{i\,h\,\tilde{Ξ}}{2\pi \xi\,(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)},
$$

so the canonical commutator is the identity $\delta\xi(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)/\delta\xi(\vec y)=\delta^{(3)}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-\vec y)$ and the field-basis representation is the functional analogue of the coordinate representation of quantum physics. In this representation the Hamiltonian is a differential operator and the Schrödinger equation is a functional differential equation.

For the free scalar the ground-state functional is an explicit Gaussian. With the Hamiltonian of the companion quantization and the real field for economy,

$$
\tilde{Ξ}_{0}[\xi]\;\propto\;\exp\!\left(-\frac{1}{2}\int\frac{d^3p}{h^{3}}\,E_{\vec p}\,\big|\xi(\vec p)\big|^2\right)
=\exp\!\left(-\frac{1}{2}\int d^3r\,d^3y\;\xi(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\,K(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-\vec y)\,\xi(\vec y)\right),
$$

where $K$ has Fourier symbol $E_{\vec p}=\sqrt{\vec p^2+\mu^2}$; the vacuum wave functional is the exponential of a positive quadratic form, and its width is the energy $E_{\vec p}$. The Gaussian integral of this functional over configurations is the vacuum-to-vacuum amplitude of the scalar functional integral, and the transition functional $\tilde{Ξ}[\xi_f,r'_{t,f}]=\int\mathcal{D}\xi_i\,K(\xi_f,r'_{t,f};\xi_i,r'_{t,i})\tilde{Ξ}[\xi_i,r'_{t,i}]$ is its kernel. The framework's interpretation is that the wave functional is a functional of **central-valued** configurations, $\tilde{Ξ}[\xi]=\tilde{Ξ}[\xi\,e_t]$, and that it is a complex number for each configuration rather than an element of $\mathbb{B}$; the informational sector's density operators are recovered only in finite-dimensional truncations, as the Fock-space companion records.

## What Is Standard and What Is Open

**Standard, and transcribed.** The operator-valued-distribution status of the field and its smearing; the positive/negative frequency split and the vacuum annihilation property; the real and complex cases and charge conjugation; the c-number commutator, microcausality and the support of the commutator function; the Wightman function, the Feynman propagator and the $i\epsilon$ prescription; the Poincaré transformation law of a scalar field and the $\mathrm{U}(1)$ phase. None of this is new, and none of it depends on the biquaternion structure beyond the kinematical conventions.

**Open in the biquaternion framework.**

- **The intrinsic operator field.** The field is central-valued because the classical field is. Whether a genuinely algebra-valued operator field, transforming in a representation of $\mathbb{B}$ rather than trivially, is available for spin $0$, is not decided; the centre is the only value space that carries no spinor index.
- **The real structure and charge conjugation.** The algebra's $\flat=-{}^{*}$ and the particle–antiparticle exchange are distinct operations, and whether the framework prefers one over the other as the real structure of the scalar sector is a convention it does not fix.
- **The propagator's intrinsic derivation.** The scalar propagator is the inverse of the biquaternion norm shifted by the mass, but whether the framework derives the $i\epsilon$ prescription from its own complex structure — rather than importing it from the time-ordering of the operator formalism — is open, as the companion article *The Feynman Propagator in Biquaternionic Form* records for the spin-$\tfrac12$ case.
- **The bosonic gap.** The field's CCR algebra is not an object of $\mathbb{B}$: no pair in the algebra realizes $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$. Whether an infinite-dimensional module canonically attached to $\mathbb{B}$ can carry the scalar ladder is the structural question, and it is not answered here.
- **Empirical content.** Whether the operator field as constructed yields a prediction distinguishing the framework from standard scalar field theory is open.

## Summary

The quantized scalar field of the framework is an operator-valued distribution whose value space is the centre $\mathbb{B}_{C}$: at each event it is an operator times $e_t$, it commutes with every element of $\mathbb{B}$, and the Lorentz rotors act on it trivially, which is the algebraic content of spin $0$. It splits into an annihilation part $\xi_{\mathrm{fop}}^{(+)}$, which annihilates the vacuum and is the positive-frequency transport of the central phase, and a creation part $\xi_{\mathrm{fop}}^{(-)}$, its adjoint; the split is Lorentz invariant because the sign of the energy is. The complex field carries a $\mathrm{U}(1)$ charge, with $[Ϙ_{\mathrm{fop}},\xi_{\mathrm{fop}}]=-\xi_{\mathrm{fop}}$, and charge conjugation is the exchange $a_{\mathrm{fop}}\leftrightarrow b_{\mathrm{fop}}$; the real field is the Hermitian case $b_{\mathrm{fop}}=a_{\mathrm{fop}}$ with vanishing charge. The algebra's real structure $\flat=-{}^{*}$ is not charge conjugation.

The defining property of the field is that its commutator is a c-number,

$$
\big[\xi_{\mathrm{fop}}(x),\xi_{\mathrm{fop}}^{\dagger}(y)\big]=i\mathcal{P}_{\mathrm{PJ}}(x-y),
\qquad
\big[\xi_{\mathrm{fop}}(x),\xi_{\mathrm{fop}}(y)\big]=0,
$$

so the field generates a CCR algebra with central brackets; at equal times the commutator vanishes, and for spacelike separation it vanishes as well, which is microcausality. The two-point function is the positive-frequency Wightman function, annihilated by the Klein–Gordon operator, and the Feynman propagator is its time-ordered continuation with $\mathcal{G}_F(\tilde P_{\Phi})=-i/(\langle\tilde P_{\Phi}\rangle_{\natural}+\mu^2-i\epsilon)$; its pole is the mass-shell level set of the biquaternion norm. The field transforms as a scalar under the Poincaré group and by the central phase under the $\mathrm{U}(1)$, and the phase is central because the field's value space is.

The biquaternion content of the field operator is therefore confined to its value space and its phases: central-valuedness, the trivial rotor action, and the biquaternion-norm interpretation of the mass shell and the propagator pole. The ladder, the Fock space and the correlation functions are the standard bosonic construction on an imported module, and the algebra supplies no part of them; the companion article *Fock Space and Creation/Annihilation Operators in Biquaternionic Form* proves the exclusion by the vanishing scalar part of a commutator. The field is a scalar with respect to $\mathbb{B}$ and a standard bosonic operator field on the outside.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$ | Centre; the field's value space |
| $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Material coordinate |
| $\tilde\nabla_\Phi=-i\,e_t\partial/\partial r'_t+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial r_{\imath}$, $\Box_\Phi=\Delta_\Phi-\partial^2/\partial {r'_t}^2$ | The material gradient and the d'Alembertian |
| $\tilde{Ξ}_{\mathrm{fop}}(\tilde R_\Phi)=\xi_{\mathrm{fop}}(r_x)e_t$ | Quantized scalar field (central-valued) |
| $\xi_{\mathrm{fop}}^{(+)},\xi_{\mathrm{fop}}^{(-)}$ | Annihilation (positive-frequency) and creation parts |
| $a_{\mathrm{fop},\vec p},b_{\mathrm{fop},\vec p}$ | Particle and antiparticle annihilation operators |
| $Ϙ_{\mathrm{fop}}$ | Conserved $\mathrm{U}(1)$ charge; $[Ϙ_{\mathrm{fop}},\xi_{\mathrm{fop}}]=-\xi_{\mathrm{fop}}$ |
| $\mathcal{C}:\xi_{\mathrm{fop}}\mapsto\xi_{\mathrm{fop}}^{\dagger}$ | Charge conjugation, $a_{\mathrm{fop}}\leftrightarrow b_{\mathrm{fop}}$, $Ϙ_{\mathrm{fop}}\mapsto-Ϙ_{\mathrm{fop}}$ |
| $i\mathcal{P}_{\mathrm{PJ}}(x-y)=[\xi_{\mathrm{fop}}(x),\xi_{\mathrm{fop}}^{\dagger}(y)]$ | Commutator function (c-number) |
| $W(x-y)=\langle0|\xi_{\mathrm{fop}}(x)\xi_{\mathrm{fop}}^{\dagger}(y)|0\rangle$ | Wightman function (positive frequency) |
| $\mathcal{G}_F=\mathrm{J}(x_0-y_0)W(x-y)+\mathrm{J}(y_0-x_0)W(y-x)$ | Feynman propagator (time-ordered Wightman function) |
| $\mathcal{G}_F(\tilde P_{\Phi})=-i/(\langle\tilde P_{\Phi}\rangle_{\natural}+\mu^2-i\epsilon)$ | Propagator in material notation; pole at $\langle\tilde P_{\Phi}\rangle_{\natural}=-\mu^2$ |
| $\tilde P_{\Phi}=i\omega\,e_t+\vec p$, $\langle\tilde P_{\Phi}\rangle_{\natural}=\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}$ | Material four-wavevector and biquaternion norm |
| $U_{\mathrm{fop},\theta_{\mathrm{cen}}}=\exp(i\theta_{\mathrm{cen}} Ϙ_{\mathrm{fop}})$, $\xi_{\mathrm{fop}}\to \exp(-i\theta_{\mathrm{cen}})\xi_{\mathrm{fop}}$ | Central $\mathrm{U}(1)$ phase |
| $\tilde U\in\mathbb{B}_{\Psi}$, $\tilde U e_t\tilde U^{*}=e_t$ | Lorentz rotor; trivial action on the centre |
| $2\,\mathrm{Sc}(e_t)=2$, $2\,\mathrm{Sc}[\tilde Q_2,\tilde Q_1]=0$ | Scalar-part identity; no bosonic mode in $\mathbb{B}$ |

## Further Reading

- P. Jordan and W. Pauli, "Zur Quantenelektrodynamik ladungsfreier Felder," *Zeitschrift für Physik* **47** (1928) 151–173, for the commutator formulation of the quantized scalar field.
- W. Pauli and V. F. Weisskopf, "Über die Quantisierung der skalaren relativistischen Wellengleichung," *Helvetica Physica Acta* **7** (1934) 709–731, for the charged scalar field and the particle–antiparticle interpretation.
- A. S. Wightman, "Quantum field theory in terms of vacuum expectation values," *Physical Review* **101** (1956) 860–866, for the two-point function as the basic object of the theory.
- R. F. Streater and A. S. Wightman, *PCT, Spin and Statistics, and All That* (Benjamin, 1964), for the analyticity and positivity properties of the Wightman functions.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Fields* (McGraw-Hill, 1965), for the field operator, its smearing, and the commutator function.
- C. Itzykson and J.-B. Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), and M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the real and complex scalar fields, charge conjugation, and the Feynman propagator.
- R. Haag, *Local Quantum Physics: Fields, Particles, Algebras* (Springer, 1996), for the field as an operator-valued distribution and the algebraic formulation of the field net.
