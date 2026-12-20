# __The Unruh Effect in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-unruh-effect-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Conventions.** *Invertible* means $N=\langle\tilde Q\rangle_{\natural}\neq0$ and *non-invertible* means $N=0$; *radial* means $B^2=Q_x^2+Q_y^2+Q_z^2\neq0$ and *non-radial* means $B^2=0$.

## Introduction

The **Unruh effect** is the statement that a uniformly accelerated observer in the Minkowski vacuum does not see a vacuum. On a trajectory of constant proper acceleration $a$, the observer registers a thermal bath at the **Unruh temperature**

$$
T =\frac{a}{4\pi^{2}},
$$

with a Planckian spectrum in the frequency conjugate to the observer's proper time. The effect is not a property of the detector or of the acceleration mechanism; it is a property of the state of the field as seen from the accelerated frame. This article develops that statement inside the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, in the notation of the companion articles.

Three structures carry the effect, and all three have a definite home in the framework.

1. **The Rindler wedge.** The accelerated trajectory is confined to a wedge of Minkowski space, the **right Rindler wedge** $R=\{x>|r'_{t}|\}$. Its boundary is the light cone — which, in the material sector $\mathbb{B}_{\Phi}$, is exactly the **zero-divisor cone** of the algebra. The wedge, its horizon, and its boost flow are material-sector objects.
2. **The boost as the modular Hamiltonian.** By the Bisognano–Wichmann theorem, the modular operator of the vacuum restricted to the wedge is $\mathcal{M}_{\mathrm{mod}}=\exp(-2\pi H_{\mathrm{modular,boost}})$, where $H_{\mathrm{modular,boost}}$ is the generator of boosts. The modular flow is therefore the boost flow. The boost generator is a Hermitian element of the algebra; for a boost along $\vec e_x$ it is $G_1=i\vec e_x\in\mathbb{B}_{\Psi}$.
3. **The KMS condition.** The KMS condition of the companion article states that the correlation functions of a thermal state are analytic in a strip of width $\beta=\frac{1}{2\pi T}$ in the complex time plane and satisfy a boundary relation that exchanges the operators. The wedge vacuum satisfies that condition with respect to the boost flow, and the width of the strip is what fixes the temperature.

The trap in this subject is to *assert* the thermality — to write down the exponential spectrum and the temperature as if the algebra had produced them. It has not. Thermality is a statement about the **analyticity of the two-point function**, and the section that derives it shows the step: the two-point function along the accelerated orbit is an explicit function whose analytic continuation to imaginary proper time is periodic, and the period *is* the KMS width. The temperature is then recomputed a second time, from the **surface gravity** of the boost orbit, so that it is not a single formula asserted twice.

**Relation to the parent.** *The KMS Condition and the Biquaternion Framework* is the parent article. It establishes two facts that this article uses unchanged: the imaginary time of the material sector is intrinsic, and the modular Hamiltonian $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ of a finite-dimensional Gibbs state is a Hermitian element of $\mathbb{B}_{\Psi}$. It also leaves a gap, which is stated here rather than filled silently. Its modular Hamiltonian is defined through a density matrix in a **finite-dimensional** setting. The wedge-restricted Minkowski vacuum is a state on a field algebra; it is not given by a density matrix, and the parent neither defines the modular operator $\mathcal{M}_{\mathrm{mod}}$ nor the modular flow in that setting. The identification of the modular flow with the boost is the **Bisognano–Wichmann theorem** — established physics, imported here, not derived from the biquaternion algebra. What this article does with the gap is make the flow geometric in the one case where the standard theorem supplies it, and label precisely what remains outside the framework.

- **Established, and recomputed below.** In the right wedge, the boost Killing vector $\zeta=r_x\partial/\partial r'_t+r'_t\partial/\partial r_x$ is future-directed; a boost by rapidity $\theta_{\mathrm{rap}}$ shifts Rindler time $\upsilon_{\mathrm{rnd}}$ by $\upsilon_{\mathrm{rnd}}\mapsto\upsilon_{\mathrm{rnd}}-\theta_{\mathrm{rap}}$ under the Lorentz rotor $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec e_x$; the rotor lies in $\mathbb{B}_{\Psi}$, preserves $\mathbb{B}_{\Phi}$ and preserves the biquaternion norm. The massless two-point function along the orbit $\rho=\text{const}$ is $W=-\tfrac{1}{16\pi^2\rho^2}\sinh^{-2}\!\big(\tfrac{1}{2}(\delta\upsilon_{\mathrm{rnd}}-i\epsilon)\big)$ in the normalization used here; it is even and periodic under $\delta\upsilon_{\mathrm{rnd}}\mapsto\delta\upsilon_{\mathrm{rnd}}+2\pi i$, equivalently in imaginary proper time with period $\beta=2\pi/a$, giving the KMS strip $0<\mathrm{Im}\,\delta\tau<\beta$ and the boundary relation $W(\delta\tau+i\beta)=W(-\delta\tau)$. The surface gravity of the redshift-normalized boost $\xi=a\zeta$ is $\kappa=a$ on the horizon, so $T=\kappa/(4\pi^2)=a/(4\pi^2)$.
- **Standard, and imported.** The Unruh effect itself; the Bisognano–Wichmann theorem; the KMS characterization of thermal equilibrium; the massless Wightman function and its pole structure; the definition of surface gravity.
- **Interpretation.** Reading the modular flow as the biquaternionic boost flow, and the Rindler horizon as the zero-divisor cone, are structural interpretations of the standard construction. The algebra is consistent with them; it does not by itself force the thermal interpretation.
- **Gaps, left visible.** The general modular operator of a field algebra is not constructed in the framework; the algebra of observables of a quantum field theory is infinite-dimensional, so the finite-dimensional interpretation of the modular flow as an inner automorphism is a model, not a derivation; and the framework does not derive thermality, only house it. These are collected in the open questions.

The article is organized as follows. The next section fixes the wedge, the Rindler coordinates, and the boost. The section after that states the modular Hamiltonian and identifies the flow, with the parent's gap stated explicitly. The next section computes the two-point function and derives the KMS relation from its analytic strip. Two short sections recompute the temperature, one from the imaginary-time period and one from the surface gravity. A section isolates what the biquaternion framework adds and what it only transcribes, and a short section records the statistics. The article closes with the established/interpretation split, open questions, and the summary.

## The Rindler Wedge and the Boost

### The Wedge and Its Horizon

Work in the material sector and restrict to the $x$--$r'_t$ plane, setting $y=z=0$. A point is

$$
\tilde R_\Phi = i r'_{t}\,e_t + r_x\,\vec e_x \in \mathbb{B}_{\Phi}, \qquad \langle\tilde R_\Phi\rangle_{\natural} = -{r'_{t}}^2 + r_x^2 .
$$

The **right Rindler wedge** is the region

$$
R = \{(r'_t,r_x): r_x > |r'_{t}|\},
$$

and the **left wedge** is its mirror $L=\{(r'_t,r_x): r_x<-|r'_{t}|\}$. The boundary

$$
\langle\tilde R_\Phi\rangle_{\natural} = 0 \quad\Longleftrightarrow\quad x = \pm r'_{t}
$$

is the light cone. In the algebra the light cone of $\mathbb{B}_{\Phi}$ is the **zero-divisor cone**: a nonzero $\tilde R_\Phi\in\mathbb{B}_{\Phi}$ satisfies $\tilde R_\Phi\tilde{R}_\Phi^{\natural}=0$ exactly on $\langle\tilde R_\Phi\rangle_{\natural}=0$ (the companion article on $\mathbb{B}_{\Phi}$ establishes this and identifies its two components). The horizon of an accelerated observer is therefore not an extra geometric object imported into the algebra: it is the algebraic null cone of the material sector.

Inside $R$ the biquaternion norm $N=\langle\tilde R_\Phi\rangle_{\natural}$ is positive, $N>0$. Introduce **Rindler coordinates** $(\rho,\upsilon_{\mathrm{rnd}})$ by

$$
x = \rho\cosh\upsilon_{\mathrm{rnd}}, \qquad r'_{t} = \rho\sinh\upsilon_{\mathrm{rnd}}, \qquad \rho>0,\ \upsilon_{\mathrm{rnd}}\in\mathbb{R},
$$

so that $\tilde R_\Phi = i\rho\sinh\upsilon_{\mathrm{rnd}}\,e_t+\rho\cosh\upsilon_{\mathrm{rnd}}\,\vec e_x$ and $\langle\tilde R_\Phi\rangle_{\natural}=\rho^2$. The curves of constant $\rho$ are the orbits of a uniformly accelerated observer. Their proper time $\tau$ and proper acceleration $a$ are

$$
d\tau = \rho\,d\upsilon_{\mathrm{rnd}}, \qquad a = \frac{1}{\rho},
$$

so the orbit of proper acceleration $a$ sits at $\rho=1/a$. These read $\tau=\rho\upsilon_{\mathrm{rnd}}$ and $a=1/\rho$; we use these below. The horizon $N=0$ is the limit $\rho\to0$, reached only asymptotically, which is why the accelerated observer has a causal horizon.

### The Boost and Its Direction

The **boost Killing vector** is

$$
\zeta = r_x\,\partial/\partial r'_t + r'_t\,\partial/\partial r_x .
$$

It is future-directed on the right wedge and past-directed on the left. Its orbits in $R$ are the constant-$\rho$ hyperbolas above, with $\upsilon_{\mathrm{rnd}}$ the affine parameter: $\zeta=\partial/\partial\upsilon_{\mathrm{rnd}}$. The acceleration is the rate at which the boost parameter grows along the orbit, and this will become the surface gravity.

The corresponding element of the algebra is the **boost generator**

$$
G_1 = i\,\vec e_x \in \mathbb{B}_{\Psi},
$$

which is Hermitian, $G_1^\dagger=G_1$, and satisfies $G_1^2=e_t$. Its exponential is the **boost rotor** of the companion article on the Lorentz transformation,

$$
\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}}) = \exp\!\Big(\frac{\theta_{\mathrm{rap}}}{2}G_1\Big) = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec e_x \in \mathbb{B}_{\Psi},
$$

which is Hermitian and of unit norm, $\tilde U_{\Psi,\mathrm b}\tilde U_{\Psi,\mathrm b}^{\natural}=e_t$. It acts on the material sector by **rotor conjugation**

$$
\tilde R_\Phi \longmapsto \tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})\,\tilde R_\Phi\,\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}}),
$$

where we have used $\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b}$. This is the two-sided action of the companion article on curved spacetime, not the commutator: for the boost generator the two differ, and it is the two-sided form that implements the boost.

**The direction, computed.** On $\tilde R_\Phi=i r'_t e_t+r_x\vec e_x$ (with $r'_t=r'_t$, $r_x=x$; we drop $r_y,r_z$, which are untouched), rotor conjugation gives

$$
r'_t \longmapsto r'_t\cosh\theta_{\mathrm{rap}} - r_x\sinh\theta_{\mathrm{rap}}, \qquad
r_x \longmapsto r_x\cosh\theta_{\mathrm{rap}} - r'_t\sinh\theta_{\mathrm{rap}} .
$$

On the orbit $r_x=\rho\cosh\upsilon_{\mathrm{rnd}}$, $r'_t=\rho\sinh\upsilon_{\mathrm{rnd}}$ this is

$$
r'_t \longmapsto \rho\sinh(\upsilon_{\mathrm{rnd}}-\theta_{\mathrm{rap}}), \qquad r_x \longmapsto \rho\cosh(\upsilon_{\mathrm{rnd}}-\theta_{\mathrm{rap}}),
$$

so the rotor of **positive** rapidity $\theta_{\mathrm{rap}}$ shifts the Rindler time by $\upsilon_{\mathrm{rnd}}\mapsto\upsilon_{\mathrm{rnd}}-\theta_{\mathrm{rap}}$. Equivalently, the generator $G_1$ acts infinitesimally as

$$
r'_t \longmapsto r'_t - 2s\,r_x, \qquad r_x \longmapsto r_x - 2s\,r'_t
$$

for the flow parameter $s=\theta_{\mathrm{rap}}/2$. This is the sign that has to be fixed before anything else can be done; we record it explicitly and use the inverse orientation that advances $\upsilon_{\mathrm{rnd}}$ when we need a direction. The same computation shows that the boost preserves the biquaternion norm, $\langle\tilde U_{\Psi,\mathrm b}\tilde R_\Phi\tilde U_{\Psi,\mathrm b}\rangle_{\natural}=\langle\tilde R_\Phi\rangle_{\natural}$, so $R$ is mapped to itself and the horizon to itself. Two checks beyond the case that suggested the formulas are recorded in the companion: the rotor maps $\upsilon_{\mathrm{rnd}}$ to $\upsilon_{\mathrm{rnd}}-\theta_{\mathrm{rap}}$ on an independently chosen orbit, and the biquaternion norm is preserved on a general element of $\mathbb{B}_{\Phi}$.

**Which wedge.** The two wedges have opposite orientation. The boost generator whose flow is future-directed on $R$ is past-directed on $L$, so the modular Hamiltonians of the two wedges satisfy $H_{\mathrm{modular},L}=-H_{\mathrm{modular},R}$, and the surface gravities have opposite signs. The temperature is built from $|\kappa|=a$, so it is the same for both; but a statement about "the modular Hamiltonian" that omits the wedge is ambiguous, and we keep the wedge explicit.

## The Boost as the Modular Hamiltonian

### What the Parent Establishes, and the Gap It Leaves

The parent article defines the modular Hamiltonian, in a finite-dimensional setting, by

$$
H_{\mathrm{modular}}=-\log\mathcal{M}_{\mathrm{mod}}, \qquad \mathcal{M}_{\mathrm{mod}}=\rho \ \ (\text{finite dimension}),
$$

so that $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ is Hermitian and therefore lies in $\mathbb{B}_{\Psi}$. It states that the KMS correlation functions are analytic in the strip $0<\mathrm{Im}\,t'<\beta$ and satisfy

$$
F_{\tilde Q_2\tilde{Q}_1}(t'+i\beta) = F_{\tilde{Q}_1\tilde Q_2}(-t'),
$$

and it records the imaginary time of $\mathbb{B}_{\Phi}$ as intrinsic.

The gap is the one anticipated in the introduction. In a quantum field theory the state of the vacuum restricted to a wedge is not given by a density matrix: the local algebra is a von Neumann algebra of type III, on which no trace, and hence no $\rho$, exists. The parent's $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ therefore does **not** extend to this case, and the parent says nothing about a modular **flow** $\alpha_s$ for a field algebra. The step from "there is a modular Hamiltonian" to "the modular flow is the boost at this temperature" is not in the parent and is not supplied by the biquaternion algebra. It is supplied by a theorem.

### The Bisognano–Wichmann Identification

For the vacuum state of a Wightman quantum field theory and the right Rindler wedge $R$, the **Bisognano–Wichmann theorem** states that the modular operator is

$$
\mathcal{M}_{\mathrm{mod}} = \exp(-2\pi H_{\mathrm{modular,boost}}),
$$

where $H_{\mathrm{modular,boost}}$ is the generator of the boosts that preserve $R$, normalized so that $\zeta=\partial/\partial\upsilon_{\mathrm{rnd}}$. The modular flow is

$$
\alpha_s(\tilde Q_2) = \mathcal{M}_{\mathrm{mod}}^{is}\,\tilde Q_2\,\mathcal{M}_{\mathrm{mod}}^{-is} = \exp(-i\theta_{\mathrm{unr}}\tilde H_{\mathrm{modular,boost}})\,\tilde Q_2\,\exp(i\theta_{\mathrm{unr}}\tilde H_{\mathrm{modular,boost}}),\qquad \theta_{\mathrm{unr}}=2\pi s\in\mathbb{R},
$$

which is the boost by rapidity $2\pi s$. This is established physics and is imported here; the article does not derive it, and says so. Its content for us is that the abstract modular flow of the parent acquires a **geometric realization**: it is the boost flow, and the modular parameter $s$ is the Rindler time measured in units of $2\pi$.

### The Flow in Biquaternion Form

The generator $H_{\mathrm{modular,boost}}$ is the boost Hamiltonian, whose biquaternion representative is the Hermitian element $G_1=i\vec e_x\in\mathbb{B}_{\Psi}$ of the preceding section, up to the normalization of the modular generator (the flow below is conjugation by $\tilde U_{\Psi,\mathrm b}(-2\pi s)=\exp(-\pi sG_1)$). The one-parameter modular flow therefore acts on the material sector by rotor conjugation,

$$
\alpha_s:\ \tilde R_\Phi \longmapsto \tilde U_{\Psi,\mathrm b}(-2\pi s)\,\tilde R_\Phi\,\tilde U_{\Psi,\mathrm b}(-2\pi s),
$$

the argument $-2\pi s$ being the orientation that advances $\upsilon_{\mathrm{rnd}}$ (the opposite sign gives the left wedge). The sign is the one fixed above: the abstract boost by rapidity $2\pi s$ is represented here by the **inverse** rotor $\tilde U_{\Psi,\mathrm b}(-2\pi s)$ precisely because $\tilde U_{\Psi,\mathrm b}(+\theta_{\mathrm{rap}})$ shifts $\upsilon_{\mathrm{rnd}}$ by $-\theta_{\mathrm{rap}}$. Three features of this are worth separating.

- **The generator is in $\mathbb{B}_{\Psi}$.** The modular Hamiltonian is represented by a Hermitian element of the informational sector, in agreement with the parent's algebraic fact that $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ lies in $\mathbb{B}_{\Psi}$. Here the element is $G_1=i\vec e_x$, the boost generator, and the agreement is exact up to that normalization rather than analogical.
- **The flow is an inner automorphism of the algebra** by a one-parameter family of unit-norm Hermitian rotors in $\mathbb{B}_{\Psi}$. In the finite-dimensional model in which observables are elements of $\mathbb{B}$, this realizes the modular flow as conjugation. In a genuine field theory the observable algebra is infinite-dimensional and the flow is not inner; the identification is a model, and it is flagged as such.
- **The flow acts on the field algebra, not on spacetime points.** The rotor conjugation above is the Lorentz action on the four-vector representative $\tilde R_\Phi$; identifying the boost flow of spacetime with the modular flow of the field algebra is exactly the content of Bisognano–Wichmann, not a consequence of the notation.

The imaginary-time shift of the KMS condition is a shift along the time direction of $\mathbb{B}_{\Phi}$, which is $i r'_t$. This is the parent's structural point, and the accelerated frame gives it a geometric meaning: the complexified direction in which the KMS analyticity takes place is the complexification of the Rindler time, $\mathbb{B}_{\Phi}\oplus i\mathbb{B}_{\Phi}=\mathbb{B}$, and the thermal circle lies along the material time axis.

## The Two-Point Function and the Analyticity Strip

This is the section in which thermality is derived rather than asserted.

### The Two-Point Function on the Orbit

Let $\xi_{\mathrm{scl}}$ be the massless real scalar field and $W$ its Wightman function,

$$
W(r_x,r_{2x}) = \langle \xi_{\mathrm{scl}}(r_x)\,\xi_{\mathrm{scl}}(r_{2x})\rangle_{\mathrm{vac}}
= \frac{1}{4\pi^2}\,\frac{1}{|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-(r_{2x}\,\vec e_x+r_{2y}\,\vec e_y+r_{2z}\,\vec e_z)|^2-(r'_t-r'_{t,2}-i\epsilon)^2},
$$

with the standard $i\epsilon$ prescription. Evaluate it at two points of the same accelerated orbit, $(r'_t,r_x)=(\rho\sinh\upsilon_{\mathrm{rnd}},\rho\cosh\upsilon_{\mathrm{rnd}})$ and the point labelled by $\upsilon_{\mathrm{rnd,2}}$, and set $\delta\upsilon_{\mathrm{rnd}}=\upsilon_{\mathrm{rnd}}-\upsilon_{\mathrm{rnd,2}}$. Using

$$
\delta x^2 - \mathcal{M}_{\mathrm{mod}} {r'_{t}}^2 = \rho^2(\cosh\upsilon_{\mathrm{rnd}}-\cosh\upsilon_{\mathrm{rnd,2}})^2-\rho^2(\sinh\upsilon_{\mathrm{rnd}}-\sinh\upsilon_{\mathrm{rnd,2}})^2
= -4\rho^2\sinh^2\frac{\delta\upsilon_{\mathrm{rnd}}}{2},
$$

which we have checked symbolically, the Wightman function becomes

$$
W(\delta\upsilon_{\mathrm{rnd}}) = -\frac{1}{16\pi^2\rho^2}\,
\frac{1}{\sinh^2\!\big(\tfrac{1}{2}(\delta\upsilon_{\mathrm{rnd}}-i\epsilon)\big)} .
$$

Since $\delta\tau=\rho\,\delta\upsilon_{\mathrm{rnd}}$ on the orbit of radius $\rho$, and $a=1/\rho$,

$$
\boxed{\;W(\delta\tau) = -\frac{a^2}{16\pi^2}\,
\frac{1}{\sinh^2\!\big(\tfrac{a}{2}(\delta\tau-i\epsilon)\big)}\;}.
$$

All of the thermal content is now in this elementary function.

### The Strip and the Boundary Relation

Write $\mathcal W(z)$ for the same expression with the $i\epsilon$ removed, as a function of the complex variable $z=\delta\tau$. The double poles of $\sinh^{-2}$ are at $z=2\pi i n/a$, $n\in\mathbb{Z}$; the nearest to the real axis are at $\pm2\pi i/a$. Hence:

1. $\mathcal W(z)$ is **analytic in the strip** $-2\pi/a<\mathrm{Im}\,z<2\pi/a$, and in particular in the KMS strip
$$
0<\mathrm{Im}\,z<\beta,\qquad \beta=\frac{2\pi}{a},
$$
and it is continuous on the closure.
2. $\sinh^2$ is invariant under the imaginary shift by $i\pi$ in its argument, and $\sinh^2$ is even. With the argument $\tfrac{a}{2}z$, the shift $z\mapsto z+2\pi i/a$ adds $i\pi$, and $z\mapsto-z$ changes the sign. Therefore
$$
\mathcal W\!\Big(z+\frac{2\pi i}{a}\Big)=\mathcal W(z), \qquad \mathcal W(-z)=\mathcal W(z).
$$
3. Consequently, on the boundary of the strip,
$$
\boxed{\;W(\delta\tau+i\beta) = W(-\delta\tau), \qquad \beta=\frac{2\pi}{a}\;}.
$$

The last display is the **KMS boundary relation** of the parent, with $A=B=\xi_{\mathrm{scl}}(0)$: the two-point function continued to imaginary time $\delta\tau+i\beta$ equals the reversed two-point function at $-\delta\tau$. The step that produces it is the pair of elementary identities in item 2; without them, "the accelerated observer sees a thermal state" is an assertion. The $i\epsilon$ in the displayed two-point function fixes which boundary values are meant, and the relation above is the standard one between the two edges of the strip in that convention; we do not re-fix the convention here.

Two remarks keep the derivation honest.

- **The relation is a periodicity, not a decay.** The two-point function is periodic in imaginary proper time with period $\beta$; it is not that the correlations fall off. Periodicity in imaginary time is exactly the parent's characterization of a thermal state, and it is what makes the Matsubara formalism work.
- **The operator exchange is automatic here.** The general KMS relation exchanges $\tilde Q_2$ and $\tilde{Q}_1$. For the two-point function of a single Hermitian field, $W$ is even, so $W(\delta\tau+i\beta)=W(-\delta\tau)$ also reads $W(\delta\tau+i\beta)=W(\delta\tau)$. The general relation is recovered by keeping the operators distinct, as in the parent.

### Frequency Space and the Planck Factor

The KMS relation is equivalent, in frequency space, to a **detailed-balance** relation. Writing the Wightman function in terms of the Rindler frequency $\omega$ conjugate to $\upsilon_{\mathrm{rnd}}$,

$$
W(\delta\upsilon_{\mathrm{rnd}})=\int\frac{d\omega}{2\pi}\,W^{\wedge}(\omega)\,\exp(-i\theta_{\mathrm{pwt}}),
$$

the boundary relation $W(\delta\upsilon_{\mathrm{rnd}}+2\pi i)=W(-\delta\upsilon_{\mathrm{rnd}})$ is equivalent, for the boundary values selected by the $i\epsilon$ of the displayed two-point function, to a **detailed-balance** relation among the spectral weights,

$$
W^{\wedge}(-\omega) = \exp(-2\pi\omega)\,W^{\wedge}(\omega) \qquad (\omega>0),
$$

where we have written the transform in the convention $W^{\wedge}(\omega)=\int d\upsilon_{\mathrm{rnd}}\,\exp(i\theta_{\mathrm{pwt}})W(\upsilon_{\mathrm{rnd}})$ inverse to the display above. The two boundary edges of the strip differ by exactly the Boltzmann factor, so the exponent's sign is fixed by which edge is called $W$; we state it with the same $i\epsilon$ as the two-point function and do not read it off independently of that convention. This is the **Planck factor**: the ratio of the excitation and de-excitation weights of a detector of gap $\omega$ is $\exp(-2\pi\omega)$ rather than $1$, which is the mark of a thermal bath at inverse temperature $\beta_{\imath}=2\pi$ in the Rindler time. Computing the Fourier transform of the displayed function explicitly — the poles of $\coth$ at $2\pi i n+i\epsilon$ are enclosed in the upper half plane for $\omega>0$, and the $n=0$ pole must be included — gives

$$
W^{\wedge}(\omega) = \frac{1}{16\pi^2\rho^2}\cdot\frac{8\pi\omega}{1-\exp(-2\pi\omega)}\quad(\omega>0),
$$

whose ratio at $\pm\omega$ is $\exp(-2\pi\omega)$. The transform has been checked numerically at two frequencies ($\omega=0.5$ and $\omega=1$), where the measured ratios $4.3\times10^{-2}$ and $1.87\times10^{-3}$ agree with $\exp(-\pi)$ and $\exp(-2\pi)$ to the accuracy of the regulator; this is recorded in the companion, together with the first attempt that omitted the $n=0$ pole and returned a ratio of $1$.

The angle is $\theta_{\mathrm{pwt}}$, a real frequency times a real interval, $\omega r'_t$, so the angle is real.

## The Temperature from the Imaginary-Time Period

From the previous section, the width of the KMS strip in **proper time** is

$$
\beta = \frac{2\pi}{a}.
$$

Since $\beta=\frac{1}{2\pi T}$, the temperature is

$$
\boxed{\;T = \frac{1}{2\pi \beta} = \frac{a}{4\pi^{2}}\;}
$$

This is the Unruh temperature. In the orbit parametrization used here, $a=1/\rho$, so the temperature of the orbit of radius $\rho$ is $T=\frac{1}{4\pi^{2}\rho}$; the near-horizon orbits, $\rho\to0$, are the hot ones, which is the field-theoretic reason a horizon is hot. Equivalently, the same period expressed in imaginary **Rindler time** is $2\pi i$, and $\beta=2\pi/a$ follows from $\tau=\rho\upsilon_{\mathrm{rnd}}$; the two statements are the same period in different time variables, and we have checked the conversion.

**A case not used to derive it.** The formulas were extracted from the massless scalar; the numerical value of the temperature is independent of that choice. For an acceleration equal to terrestrial gravity, $a=g=4.42\times10^{-51}$,

$$
T=\frac{g}{4\pi^{2}}=1.12\times10^{-52},
$$

which is unobservably small — the reason the effect is a theoretical structure rather than a laboratory signal. The companion records the numerical evaluation.

## The Temperature from the Surface Gravity

The second route uses the geometry of the boost directly and does not pass through the two-point function. The **surface gravity** $\kappa$ of a Killing horizon generated by a Killing field $\xi$ is defined on the horizon by the contraction of $\xi$ with the antisymmetric part of its own derivative. The chart is flat, so the covariant derivative is the plain partial derivative and the sum is written out over the four coordinates:

$$
\sum_{\jmath}\varepsilon_{\jmath}\,\xi_{\jmath}\frac{\partial\xi_{\imath}}{\partial r_{\jmath}} = \kappa\,\xi_{\imath} .
$$

For the boost $\zeta=r_x\partial/\partial r'_t+r'_t\partial/\partial r_x$, whose horizon is $x=|r'_{t}|$, one finds on the horizon $\sum_{\jmath}\varepsilon_{\jmath}\,\zeta_{\jmath}\,\partial\zeta_{\imath}/\partial r_{\jmath} = \zeta_{\imath}$, so $\kappa_\zeta=1$ for the unnormalized boost. The redshift-normalized field whose orbits have unit norm at the observer's trajectory is $\xi=a\,\zeta$; its surface gravity is

$$
\kappa = a .
$$

We have checked this directly: with $\xi=a(r_x\partial/\partial r'_t+r'_t\partial/\partial r_x)$, the identity $\sum_{\jmath}\varepsilon_{\jmath}\,\xi_{\jmath}\partial\xi_{\imath}/\partial r_{\jmath}=\kappa\xi_{\imath}$ holds with $\kappa=a$ on the horizon $r_x=r'_t$. The Unruh temperature is then

$$
T=\frac{\kappa}{4\pi^{2}}=\frac{a}{4\pi^{2}},
$$

in agreement with the imaginary-time route. The two computations are independent in the sense that one uses the pole structure of the two-point function and the other the normalization of the boost on its horizon; that they agree is a check on the whole construction, not a restatement. The relation between them is transparent once stated: the imaginary-time period is $2\pi$ in the boost parameter, and the boost parameter is the Rindler time whose gradient is the surface gravity. The **surface gravity is the rate of change of the boost rapidity per unit proper time**, and the imaginary-time period $\beta=2\pi/\kappa$ fixes the temperature $T=\frac{1}{2\pi}\kappa/(2\pi)$ — equivalently, the period is $2\pi$ times the reciprocal of the surface gravity.

## The Polar Word at the Horizon

The boost is invertible for every finite rapidity, so its polar word has scale one and no phase:

$$
\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad
\varrho=1,\quad \theta_{\mathrm{pha}}=0,\quad \tilde u_{\mathrm r}=e_t,
$$

with the boost factor equal to the element itself. The rapidity is twice the Hamilton angle of that factor, and the complete polar decomposition has no other content. The horizon is not a value of this word; it is the boundary of the chart in which the word is written.

**The scale collapse.** Write the rotor on the two idempotents of its axis, $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec e_x)$:

$$
\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=e^{\theta_{\mathrm{rap}}/2}\,\tilde\Pi_{\mathrm{id},+} + e^{-\theta_{\mathrm{rap}}/2}\,\tilde\Pi_{\mathrm{id},-} .
$$

At finite $\theta_{\mathrm{rap}}$ both terms are nonzero. As $\theta_{\mathrm{rap}}\to\infty$ the second vanishes and the first diverges, so the rotor has no limit in the algebra. The **renormalised** rotor does:

$$
e^{-\theta_{\mathrm{rap}}/2}\,\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})\longrightarrow\tilde\Pi_{\mathrm{id},+},
\qquad \theta_{\mathrm{rap}}\to\infty,
$$

with the error $e^{-\theta_{\mathrm{rap}}}/2$ on each coefficient. The limit is a Hermitian idempotent and therefore a null element, $\langle\tilde\Pi_{\mathrm{id},+}\rangle_{\natural}=0$. This is the boundary value computed at infinite rapidity: the scale $\varrho=e^{-\theta_{\mathrm{rap}}/2}$ collapses, the rapidity diverges, and the direction $e_t+i\vec e_x$ survives.

**The rate.** The rapidity is not a free parameter along the orbit; it is the Rindler time. On the orbit $\rho=\text{const}$ the proper time is $\tau=\rho\upsilon_{\mathrm{rnd}}$, and a boost by $\theta_{\mathrm{rap}}$ advances $\upsilon_{\mathrm{rnd}}$ by $\theta_{\mathrm{rap}}$, so

$$
\frac{d\theta_{\mathrm{rap}}}{d\tau}=\frac{1}{\rho}=a,
$$

the proper acceleration. This is the statement of the preceding section read on the word: the surface gravity is the rate of the rapidity, and at the horizon the rate is the redshifted one, $\kappa$. The temperature is the period of the imaginary rapidity: the continuation $\theta_{\mathrm{rap}}\mapsto\theta_{\mathrm{rap}}+2\pi i$ closes the thermal circle, and the proper-time period is $\beta=2\pi/\kappa$. In the polar language, the thermal circle is the compactification of the imaginary rapidity of the boost factor, and the horizon is where the real part of that rapidity diverges.

**The reading.** The horizon is the boundary of the polar chart, not a point of the algebra. The boost is invertible at every finite rapidity; the limit that reaches the horizon is a null idempotent, and the physical frame there is lightlike. The word supplies three things and no more: the two-term splitting that makes the collapse visible, the identification of the rapidity rate with the proper acceleration, and the period $2\pi$ of the imaginary angle that fixes the temperature. It does not supply the horizon geometry, the two-point function, or the thermal interpretation; those are the preceding sections' inputs.

**The boundary.** Do not read the limit as a Lorentz transformation. $\tilde\Pi_{\mathrm{id},+}$ is not invertible and does not act as a frame change; it is the boundary value of a family of frames none of which is lightlike. The divergence is in the chart, not in the algebra: every finite-rapidity rotor is a regular Hermitian unit. This is the distinction the massless-limit article draws between a value of the word and a boundary value of its family.

## What the Biquaternion Framework Adds, and What It Transcribes

**What it adds (algebra and structure).**

- *The flow generator is in $\mathbb{B}_{\Psi}$.* The modular Hamiltonian of the wedge is represented by the Hermitian boost generator $G_1=i\vec e_x$, up to the normalization of the modular generator noted above. This is the exact form of the parent's statement that $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ — the same Hermitian element that rotates $\mathbb{B}_{\Phi}$ by rotor conjugation is the generator of the thermal flow — and it is not an analogy.
- *The horizon is the zero-divisor cone.* The Rindler horizon of the accelerated observer is the null cone of the material sector, the zero-divisor set of the algebra. The wedge is a connected region on which the biquaternion norm has one sign; the horizon is where it changes.
- *The thermal circle lies along the material time.* The KMS analyticity is a continuation in the $i r'_t$ direction, i.e. the complexification of the Rindler time, and the flow that acts is an inner automorphism by rotors in $\mathbb{B}_{\Psi}$. The material sector supplies the time in which the state is thermal; the informational sector supplies the operator that generates the flow.
- *The boost is two-sided.* The generator acts on $\mathbb{B}_{\Phi}$ through the rotor anticommutator $G_1\tilde R_\Phi+\tilde R_\Phi G_1$, not through the commutator. This is the curved-spacetime companion's caution, and the Unruh flow is a case where it is load-bearing: the commutator generates a rotation in the plane orthogonal to the boost (it vanishes on the boost plane itself) and does not produce the boost.
- *The horizon is the boundary of the polar chart.* The boost rotor is invertible at every finite rapidity; the renormalised word collapses to a null idempotent as the rapidity diverges, and the surface gravity is the rate of the divergence. The algebra contains the boundary value, not the horizon geometry.

**What it only transcribes.**

- *The Unruh effect itself.* The effect is a theorem of quantum field theory in flat spacetime. The algebra houses the wedge and the flow; it does not produce the effect.
- *The Bisognano–Wichmann identification.* That the modular flow is the boost is imported. It is the hinge on which the whole construction turns, and the framework does not supply it.
- *The two-point function.* The massless Wightman function and its pole structure are standard. What the framework does is express the orbit and the invariant in $\mathbb{B}_{\Phi}$ notation, and identify the imaginary direction with $i r'_t$.
- *The surface gravity.* The definition and the computation are standard Lorentzian geometry.

## The Statistics

The Unruh temperature does not depend on the statistics of the field. The KMS boundary relation $F_{\tilde Q_2\tilde{Q}_1}(t'+i\beta)=F_{\tilde{Q}_1\tilde Q_2}(-t')$ is the same for bosons and fermions; what differs is the **time-ordered** correlation function, which is antiperiodic for fermions and periodic for bosons, the parent's statement. The strip, and therefore the temperature, is the same. What changes for a fermionic field is the response of a detector and the sign structure of the Matsubara sum; that is the parent's fermionic twist, and it needs the $\mathbb{Z}/2$ grading that the parent records as absent from $\mathbb{B}$ in general and that the Fock-space article realizes only for a single mode. The thermal character of the accelerated vacuum is thus statistics-independent, and the framework's open grading question is orthogonal to the Unruh temperature.

## What Is Established, What Is Interpretation, and the Gaps

**Established (physics).** The Unruh effect and the temperature $T=\frac{a}{4\pi^{2}}$; the Bisognano–Wichmann theorem; the KMS characterization of thermal equilibrium and its boundary relation; the massless Wightman function and its pole structure; the definition of surface gravity and its value $\kappa=a$ for the redshift-normalized boost.

**Established (algebra), recomputed here.** The boost rotor $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec e_x$ lies in $\mathbb{B}_{\Psi}$, is Hermitian and of unit norm, and preserves $\mathbb{B}_{\Phi}$ and the biquaternion norm; it shifts the Rindler time by $\upsilon_{\mathrm{rnd}}\mapsto\upsilon_{\mathrm{rnd}}-\theta_{\mathrm{rap}}$; its generator is $G_1=i\vec e_x\in\mathbb{B}_{\Psi}$ with the two-sided action; the horizon is the zero-divisor cone of $\mathbb{B}_{\Phi}$.

**Interpretation.** Reading the modular flow as the biquaternionic boost flow, and the Rindler horizon as the zero-divisor cone, are structural interpretations. The algebra is consistent with them and makes the flow explicit in the finite-dimensional model; it does not force the thermal interpretation.

**Gaps.**

- *The modular operator in the field setting.* The parent's $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ is finite-dimensional and does not extend to the wedge algebra; the article imports Bisognano–Wichmann for the flow and does not construct $\mathcal{M}_{\mathrm{mod}}$ in the framework.
- *The inner-automorphism model.* Realizing the flow as conjugation by rotors in $\mathbb{B}_{\Psi}$ uses the finite-dimensional algebra as a model of the observables. The physical algebra is infinite-dimensional, where the modular flow is not inner. The model is stated as a model.
- *Derivation of thermality.* The framework houses the effect; it does not derive it. The calculation of the two-point function is standard field theory written in the framework's coordinates.
- *Curved spacetime.* The Hawking effect is the same KMS structure with the surface gravity of a black-hole horizon, and it lies outside this article. The companion article on curved spacetime records that the framework generates no dynamics, and the same limitation applies.

## Open Questions

1. **The modular operator for a biquaternion field algebra.** The parent defines $H_{\mathrm{modular}}$ through a density matrix and this article imports the geometric flow. Can a modular operator be defined intrinsically on a subalgebra attached to the wedge, without the Bisognano–Wichmann input?

2. **The flow beyond the model.** The modular flow is inner in the finite-dimensional model. Is there a biquaternionic structure — a crossed product, or a module with a trace — in which the wedge flow becomes inner in a controlled infinite-dimensional sense?

3. **The horizon as an algebraic object.** The horizon is the zero-divisor cone. Do the zero divisors, which have no inverse, play the role of the horizon's degeneracy in a derivation of the temperature, rather than only in its description? The question is answered in [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra: The Light Cone as a Zero-Divisor Cone](idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone-in-the-biquaternion-algebra-the-light-cone.html), §*The Cone as a Horizon*: the cone supplies the locus and the flow and not the scale, so a derivation from the degeneracy alone fixes the shape of the answer and imports the one rate it needs.

4. **The detector.** The Planck factor was obtained from the field two-point function. A biquaternionic treatment of the Unruh–DeWitt detector, including the detector's internal two-level structure (which the Fock-space article realizes for one fermionic mode), is not given here.

5. **The fermionic twist at a horizon.** The statistics does not change the temperature, but the antiperiodicity does change the time-ordered correlators. Does the single-mode grading of the Fock-space article extend to a module statement about the Rindler horizon?

6. **Hawking radiation.** The same argument with the surface gravity of a black-hole horizon should give the Hawking temperature. Whether the biquaternion framework adds anything there, or only transcribes the standard derivation, is taken up in [Hawking Radiation in Biquaternionic Form](hawking-radiation-in-biquaternionic-form.html), whose verdict is that the framework houses the argument and does not derive it.

7. **Empirical contact.** As everywhere in the framework, the question is whether any of this yields a prediction distinguishing it from standard quantum field theory. The Unruh effect as presented is a reformulation.

## Summary

An observer of constant proper acceleration $a$ in the Minkowski vacuum is confined to a Rindler wedge, and the vacuum restricted to that wedge is a thermal state with respect to the boost flow. In the biquaternion framework the wedge is a region of the material sector $\mathbb{B}_{\Phi}$ bounded by the **zero-divisor cone**, and the boost flow is generated by the Hermitian element $G_1=i\vec e_x\in\mathbb{B}_{\Psi}$ acting on $\mathbb{B}_{\Phi}$ by the two-sided rotor conjugation $\tilde R_\Phi\mapsto\tilde U_{\Psi,\mathrm b}\,\tilde R_\Phi\,\tilde U_{\Psi,\mathrm b}$ with $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec e_x$.

By the Bisognano–Wichmann theorem — imported, not derived — the modular operator of the vacuum on the wedge is $\mathcal{M}_{\mathrm{mod}}=\exp(-2\pi H_{\mathrm{modular,boost}})$, so the modular flow is the boost by rapidity $2\pi s$; this realizes the parent's abstract modular Hamiltonian as the boost generator, whose image in the algebra is the Hermitian element $i\vec e_x\in\mathbb{B}_{\Psi}$. The thermality is derived from the two-point function. Along the accelerated orbit the massless Wightman function is

$$
W(\delta\tau) = -\frac{a^2}{16\pi^2}\,\frac{1}{\sinh^2\!\big(\tfrac{a}{2}(\delta\tau-i\epsilon)\big)},
$$

whose poles at $\delta\tau=2\pi i n/a$ and the identity $\sinh^2(z+i\pi)=\sinh^2 z$ give the strip $0<\mathrm{Im}\,\delta\tau<\beta$ and the KMS boundary relation $W(\delta\tau+i\beta)=W(-\delta\tau)$ with

$$
\boxed{\;\beta = \frac{2\pi}{a}, \qquad T=\frac{1}{2\pi \beta}=\frac{a}{4\pi^{2}}\;},
$$

The temperature is recomputed independently from the surface gravity of the redshift-normalized boost $\xi=a\zeta$, for which $\sum_{\jmath}\varepsilon_{\jmath}\,\xi_{\jmath}\partial\xi_{\imath}/\partial r_{\jmath}=a\xi_{\imath}$ on the horizon, giving $T=\kappa/(4\pi^2)=a/(4\pi^2)$.

The framework supplies the algebraic home: the horizon as the zero-divisor cone, the generator in the informational sector $\mathbb{B}_{\Psi}$, the thermal circle along the material time $i r'_t$, and the two-sided action that distinguishes the boost from a rotation. It does not supply the Unruh effect, the Bisognano–Wichmann theorem, or a modular operator for a field algebra; those are imported, and the gap in the parent is left visible.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Material-sector coordinate $\in\mathbb{B}_{\Phi}$ |
| $\langle\tilde R_\Phi\rangle_{\natural}=\tilde R_\Phi\tilde{R}_\Phi^{\natural}$ | Biquaternion norm, inertia $(3,1)$ on $\mathbb{B}_{\Phi}$ |
| $R=\{x>\lvert r'_{t}\rvert\}$ | Right Rindler wedge; $L$ its mirror |
| $\rho,\upsilon_{\mathrm{rnd}}$ | Rindler radius and Rindler time, $x=\rho\cosh\upsilon_{\mathrm{rnd}}$, $r'_{t}=\rho\sinh\upsilon_{\mathrm{rnd}}$ |
| $\tau$ | Proper time along the accelerated orbit, $d\tau=\rho\,d\upsilon_{\mathrm{rnd}}$ |
| $a=1/\rho$ | Proper acceleration of the orbit |
| $\zeta=r_x\partial/\partial r'_t+r'_t\partial/\partial r_x$ | Boost Killing vector, $\zeta=\partial/\partial\upsilon_{\mathrm{rnd}}$ |
| $\xi=a\zeta$ | Redshift-normalized boost; $\kappa=a$ its surface gravity |
| $\kappa$ | Surface gravity of the boost horizon |
| $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec e_x)$ | Idempotents of the boost axis; the horizon limit of the renormalised rotor is $\tilde\Pi_{\mathrm{id},+}$ |
| $d\theta_{\mathrm{rap}}/d\tau=a$ | Rapidity rate along the orbit; the redshifted rate is $\kappa$ |
| $G_1=i\vec e_x\in\mathbb{B}_{\Psi}$ | Boost generator (Hermitian) |
| $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec e_x$ | Boost rotor (Hermitian, unit norm) |
| $\tilde R_\Phi\mapsto\tilde U_{\Psi,\mathrm b}\tilde R_\Phi\tilde U_{\Psi,\mathrm b}$ | Boost = rotor conjugation on $\mathbb{B}_{\Phi}$ |
| $H_{\mathrm{modular,boost}},\ \mathcal{M}_{\mathrm{mod}}=\exp(-2\pi H_{\mathrm{modular,boost}})$ | Boost Hamiltonian; modular operator (Bisognano–Wichmann) |
| $\alpha_s$ | Modular flow = boost by rapidity $2\pi s$ |
| $H_{\mathrm{modular}}=-\log\mathcal{M}_{\mathrm{mod}}$ | Modular Hamiltonian (parent's notation) |
| $W(\delta\tau)$ | Massless two-point function on the orbit |
| $\beta=2\pi/a$ | KMS strip width in imaginary proper time |
| $T=\frac{a}{4\pi^{2}}$ | Unruh temperature |
| $W^{\wedge}(\omega)$ | Rindler-frequency transform of $W$; $W^{\wedge}(-\omega)=\exp(-2\pi\omega)W^{\wedge}(\omega)$ |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Scalar-part reading of the plain form (inherited) |

## Further Reading

- W. G. Unruh, "Notes on black-hole evaporation," *Physical Review D* **14** (1976) 870–892, for the original Unruh effect.
- [The Non-Invertible Radial Stratum: Scaled Idempotent Elements](the-non-invertible-radial-stratum-scaled-idempotent-elements.html), for the infinite-rapidity limit and the two strata of the cone.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), for the scale collapse and the two regimes of the word.
- [Black Hole Thermodynamics in Biquaternionic Form](black-hole-thermodynamics-in-biquaternionic-form.html), for the boundary datum and the area law.
- P. C. W. Davies, "Scalar production in Schwarzschild and Rindler metrics," *Journal of Physics A* **8** (1975) 609–616, for the independent discovery of the acceleration temperature.
- S. A. Fulling, "Nonunitary Bogoliubov transformations and extension of Wick's theorem," *Nuovo Cimento A* **26** (1973) 375–397, for the Rindler quantization and the inequivalent vacua.
- J. J. Bisognano and E. H. Wichmann, "On the duality condition for a Hermitian scalar field," *Journal of Mathematical Physics* **16** (1975) 985–1007, and "On the duality condition for quantum fields," **17** (1976) 303–321, for the modular identification used here.
- R. Kubo, "Statistical-mechanical theory of irreversible processes. I," *Journal of the Physical Society of Japan* **12** (1957) 570–586; P. C. Martin and J. Schwinger, "Theory of many-particle systems. I," *Physical Review* **115** (1959) 1342–1373; and R. Haag, N. M. Hugenholtz, and M. Winnink, "On the equilibrium states in quantum statistical mechanics," *Communications in Mathematical Physics* **5** (1967) 215–236, for the KMS condition and its characterization of thermal equilibrium.
- M. Takesaki, *Tomita's Theory of Modular Hilbert Algebras and Its Applications* (Springer, 1970), for the modular theory of von Neumann algebras.
- N. D. Birrell and P. C. W. Davies, *Quantum Fields in Curved Space* (Cambridge, 1982), and R. M. Wald, *Quantum Field Theory in Curved Spacetime and Black Hole Thermodynamics* (Chicago, 1994), for the standard derivations of the temperature from the two-point function and from surface gravity.
- R. Haag, *Local Quantum Physics: Fields, Particles, Algebras* (Springer, 1996), for the algebraic setting in which the wedge-restricted vacuum is a KMS state.
- S. Takagi, "Vacuum noise and stress induced by uniform acceleration," *Progress of Theoretical Physics Supplement* **88** (1986) 1–142, for the detector response and the Planck spectrum.
- Companion articles: [The KMS Condition and the Biquaternion Framework](the-kms-condition-and-the-biquaternion-framework.html); [The Partition Function in Biquaternionic Form](the-partition-function-in-biquaternionic-form.html); [Canonical Quantization of the Biquaternion Maxwell Field](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html); [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html); [Four-Vectors and the Interval](four-vectors-and-the-interval.html); [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); [Curved Spacetime and the Biquaternion Framework](curved-spacetime-and-the-biquaternion-framework.html); [The Lorentz Transformation as a Biquaternionic Rotation](the-lorentz-transformation-as-a-biquaternionic-rotation.html); *The Lorentz Group in Biquaternionic Form: Structure and Representations*; [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html).
