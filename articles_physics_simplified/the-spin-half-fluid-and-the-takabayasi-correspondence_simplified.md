# __The Spin-Half Fluid and the Takabayasi Correspondence (simplified)__

----> <a href="../articles_physics/the-spin-half-fluid-and-the-takabayasi-correspondence.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion polar word and Takabayasi's 1957 tensor formulation describe the same spin-half fluid, and the correspondence is graded: three of its five rows are identities of the algebra, the momentum row is a reading that holds only where his curl vanishes, and the angle row is forced by the count — with two consequences computed here, that his density is the current's modulus while the mass term couples to $\Omega=\rho\cos\theta$, and that the equation of state fixes the trace but not the shear.

**Symbols:** $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the word, with $\varrho$ the scale, $\theta_{\mathrm{pha}}$ the phase, $\tilde U_{\Psi,\mathrm b}$ the Hermitian boost, $\tilde u_{\mathrm r}$ the real rotor of angle $\theta_{\mathrm{rot}}$; $\rho_{\mathrm{num}}=\varrho^2$ and $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}=\gamma(i e_t+\vec v)$ the unit timelike velocity; $\tilde\Upsilon_\Phi=\tilde\nabla_\Phi\theta_{\mathrm{pha}}$ the phase gradient; $\nu_m=m$; Takabayasi's $\rho$ the rest density, $v_{\imath}$ the unit four-velocity, $w_{\imath}$ the unit spin vector, $\nu_{\imath}$ the momentum with $2\pi\nu_{\imath}=p_{\imath}/(m)$, and $\theta$ the internal angle with $\Omega=\rho\cos\theta$, $\Omega_{\mathrm{ps}}=\rho\sin\theta$ the scalar and pseudoscalar bilinears; $T_{\imath\jmath}$ the stress; $q_{\imath}$ the heat flow; $\epsilon$ the energy density; $p$ the pressure; $\pi$ the traceless part.

## The Load-Bearing Ideas

### 1. The variable mapping, with its grades

| Takabayasi | polar word | grade |
|---|---|---|
| $\rho$, the rest density | $\varrho^2$, the scale squared | identity |
| $v_{\imath}$, the unit four-velocity | $\tilde U_{\Psi,\mathrm b}$, the Hermitian boost | identity |
| $w_{\imath}$, the unit spin vector | $\tilde u_{\mathrm r}$, the real rotor | identity |
| $\nu_{\imath}$, the momentum | $\tilde\Upsilon_{\imath}/\nu_m$, the phase gradient in units of the mass wave number | reading, with a qualifier |
| $\theta$, the internal angle | $\theta_{\mathrm{rot}}$, the rotor angle | forced by the count, given the first four rows |

Two rows carry a unit as well as a comparison: Takabayasi defines $2\pi\nu_{\imath}=p_{\imath}/(m)$, so his $\nu_{\imath}$ is dimensionless, while the word's momentum is the phase gradient.

The count closes twice over: the word has $1+1+3+3=8$ parameters (scale, phase, boost, rotor) and his list has $1+1+3+2+1=8$ effective functions, matching the field's four complex coefficients, that is eight real functions at each event. Two further arguments support the angle row and neither is a computation: his two densities are $\Omega=\rho\cos\theta$ and $\Omega_{\mathrm{ps}}=\rho\sin\theta$, a shift of $\theta$ by $2\pi$ leaving both and multiplying the field by $-1$, while a shift by $\pi$ flips both, which is no invariance; and a chiral rotation of the field is a right multiplication by $e^{\alpha\vec e_z}$ about the declared axis, so, the rotor being the rightmost factor, it moves $\tilde u_{\mathrm r}$ alone — the scale and phase being central — while the mass term depends on the boost and nothing else, so the mass does not couple the rotor angle and the chiral rotation is a broken symmetry rather than an exact one. What the identification is not: it is not a theorem, nothing computes $\theta$ from $\theta_{\mathrm{rot}}$ in a given solution, and the two are defined differently — his as the argument of a bilinear ratio, the corpus's as a parameter of the factorisation.

The qualifier on the momentum row: the word's momentum is a gradient by construction, so his curl is the freedom of the phase — his second subsidiary fixes the curl of $\nu_{\imath}$ and leaves the gradient part free, and the free part is one function, which the word names the phase and whose gradient it calls the momentum.

### 2. The four brackets and the non-closure

Differentiating the word separates the derivative into four terms of four different types: $\frac{\partial\tilde\Xi}{\partial R_{\imath}}=\tilde\Xi[\frac12\frac{\partial\ln\rho_{\mathrm{num}}}{\partial R_{\imath}}+i\frac{\partial\theta_{\mathrm{pha}}}{\partial R_{\imath}}+\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\frac{\partial\tilde U_{\Psi,\mathrm b}}{\partial R_{\imath}})\tilde u_{\mathrm r}+\tilde u_{\mathrm r}^{-1}\frac{\partial\tilde u_{\mathrm r}}{\partial R_{\imath}}]$ — a real central scalar (continuity of the density), a central imaginary (guidance, $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$), a Hermitian bracket (transport of the velocity) and a real vector part (transport of the spin direction).

The equation constrains the four and does not determine them: the Dirac equation is one equation for the element, hence eight real equations for the eight parameters, but not eight equations for the four brackets taken separately, because the brackets are of four types and no rule of the algebra mixes them. This is exactly the situation Takabayasi's subsidiary condition answers — his equations close the count and leave $\nu_{\imath}$ undetermined, and he adds a condition on its curl — and the non-closure is where the non-uniqueness enters, since a closing condition is a choice: his is one, the spin-transport laws of the classical-spin literature are others.

### 3. The current and the spin separate the same way, for different reasons

Both formulations separate current from spin: his current is $\rho v_{\imath}$ and the word's is $\rho_{\mathrm{num}}\tilde V_\Phi$, reading $\rho_{\mathrm{num}}$, $\theta_{\mathrm{rap}}$ and $\vec u_{\mathrm b}$; his spin density is $\rho w_{\imath}$ and the word's is $\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec s$, reading $\rho_{\mathrm{num}}$, $\theta_{\mathrm{rot}}$ and $\vec u_{\mathrm r}$; neither reads the other's angle, his $\theta$ or the word's $\theta_{\mathrm{pha}}$. The separation is the same and the reason is not: in the tensor formulation the current and the spin are different bilinears, while in the word the current reads the Hermitian factor and the spin reads the real rotor.

### 4. The domain is smaller in the word

Takabayasi assumes $\rho>0$ and derives; the word needs $N(\tilde\Xi)\neq0$, the condition that the element be invertible, and the two conditions are different — the factorisation $\rho v_{\imath}$ with unit $v_{\imath}$ needs only $\rho\neq0$.

Two families of Dirac fields have $\rho\neq0$ everywhere and no word anywhere: elements of definite value, where $\tilde X\vec e_z=\pm i\tilde X$ makes $\tilde X(\vec e_z\mp ie_t)=0$ a zero divisor at every amplitude, so every field of definite value is of this kind; and one-sided plane waves with $\tilde\Upsilon_\Phi\tilde\Xi_0=0$ and $\tilde\Upsilon_\Phi$ null, nowhere zero with a density that never vanishes and a word that does not exist. The second matters physically, because a one-sided wave is what a massless helicity eigenstate is; his $\rho$, $v_{\imath}$, $w_{\imath}$ are defined on it since $\rho>0$, and whether his formulation proceeds on it is his question. What survives on the cone is the two-factor decomposition $\tilde\Xi=\tilde\Xi_H\tilde\Xi_0$ with $\tilde\Xi_H$ Hermitian positive semidefinite and $\tilde\Xi_0$ a partial isometry. This is a finding and not a criticism: his variables are defined for the fields he treats, the cone is outside his scope, and what the comparison adds is the identification of the boundary — the price of the word.

### 5. Two densities, the Eckart frame, and the heat flow

His density is the current's modulus and his scalar bilinear is a different number: $\rho^2=\Omega^2+\Omega_{\mathrm{ps}}^2=\sum_{\imath}\varepsilon_{\imath} j_{\imath} j_{\imath}$ by Fierz's identity, whose largest deviation on twenty random spinors is $9\times10^{-14}$. So $v_{\imath}=S_{\imath}/\rho$ is a unit vector because $\rho$ is the modulus, and nothing is imposed: his $\rho>0$ is a definition, not a restriction. The mass term couples to $m\Omega=m\rho\cos\theta$ while the particle density is $\rho$, the two differing by $\cos\theta$.

A plane wave is where they agree in magnitude — $\Omega_{\mathrm{ps}}$ vanishes for a free plane wave, exactly and not numerically, because the two chiral halves differ by the Hermitian factor — and away from it the difference is a mass defect: a two-mode superposition gives $\cos\theta=0.9986$, $0.9739$ and $0.8777$ at three events of one field, and a particle–antiparticle superposition gives $0.045$ and $0.037$ at two events. The sign of the mass density is the particle content, and charge conjugation flips it while leaving the density alone: an antiparticle-dominated field has $\Omega<0$ with $\rho>0$, and two antiparticle modes give $\cos\theta=-0.9987$.

His velocity is the current's direction, whose standard name is the Eckart frame, as opposed to the energy frame. The heat flow $q_{\imath}=\sum_{\imath}\varepsilon_{\imath} T_{\imath k}u_{\imath}-\epsilon u_{\imath}$ with $\epsilon=\sum_{k,\rho}\varepsilon_{\imath}\varepsilon_\rho T_{k\rho}u_{\imath} u_\rho$, computed on the Belinfante stress, whose divergence vanishes to $2\times10^{-16}$ on every case checked: a single plane wave has none, and the check that separates the angle from the superposition is two plane waves of the same momentum and opposite spins, which give $\cos\theta=1$ and $\lVert q\rVert/|\epsilon|\le5\times10^{-17}$ — so the heat flow is not the interference but the spread.

### 6. The trace is one line, the shear is not

The stress has a fixed trace, and that trace is his mass term: $\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}=m\Omega=m\rho\cos\theta$, the improvement that symmetrises the tensor being a divergence whose own trace vanishes. In the flow's frame the trace is $\epsilon-3p$, hence $p=\frac13(\epsilon-m\rho\cos\theta)$: the isotropic part is a function of the state, since $\epsilon$ and $\cos\theta$ are.

At fixed density and fixed angle the rest of the stress is not fixed. Two positive-energy modes, the first at momentum $(0.7,0.3,0)$ and the second at $(-\digamma_{\mathrm{cmp}},0.4,0.2)$, both of amplitude one, at one event, with momentum in units of $m$: at $\digamma_{\mathrm{cmp}}=0.2$, $\rho=4.1355$, $\cos\theta=0.99823$, $\epsilon/\rho=1.20121$, $p/\rho=0.06766$, $\lVert\pi\rVert/\rho=0.16573$; at $0.6$, $4.1292$, $0.99880$, $1.42017$, $0.14046$, $0.34405$; at $1.0$, $4.1204$, $0.99948$, $1.70057$, $0.23370$, $0.57244$; at $1.6$, $4.1087$, $0.99999$, $2.18642$, $0.39548$, $0.96872$; at $2.4$, $4.0998$, $0.99948$, $2.89036$, $0.63029$, $1.54390$. The density moves by under one percent and the cosine by two tenths of a percent, so the state is the same state in every row, while the energy density per particle more than doubles and the pressure and shear each grow by a factor nine. The missing datum is a derivative, not a value: what separates the rows is the spread of the momentum about its mean, the dispersion of the phase gradient, not the gradient.

### 7. What the correspondence adds and does not

It adds the origin of the spin-half fluid — Takabayasi constructs it from bilinears, the word reads it from the factorisation of one element, so the construction becomes a reading — and the explanation of the subsidiary condition: the non-closure is the algebraic independence of four brackets of four types, and his condition is one way to close it. It does not add a prediction or a solution: the two formulations make the same predictions, no experiment separates them, a plane wave is a plane wave in both, the closing condition is still a choice, and the spin-half fluid's place among the three fluids belongs to the companion articles. The one-sentence ledger: the equation, no; the coordinates, yes — his tensor calculus is the equation in tensor form, the polar word the coordinates in which the equation's structure is algebraic. It is not claimed that the two are the same in the sense of a dictionary with no residue: three rows are exact, one is forced, one is read, and a reader who wants a single theorem will not find one — what is offered is a mapping with its grades named. Also not claimed: that the heat flow and the mass-density statements are his; the identification of his condition with the non-closure is an identification and not a derivation.

## Five-Sentence Summary

1. The five-row mapping is graded: density, velocity and spin are identities, the momentum is a reading with a qualifier, and the internal angle is forced by the count of eight functions on both sides.
2. The derivative of the word separates into four brackets of four types, so the Dirac equation constrains but does not determine them, which is the algebraic content of Takabayasi's subsidiary condition.
3. The current and the spin separate in both formulations — current from the Hermitian factor, spin from the rotor — but the word's domain is smaller, excluding fields of definite value and one-sided null waves.
4. His density is the current's modulus by Fierz's identity, while the mass couples to $\rho\cos\theta$, giving a mass defect in superpositions and an Eckart-frame heat flow that is the momentum spread, not the interference.
5. The stress trace is fixed at $m\rho\cos\theta$ with $p=\frac13(\epsilon-m\rho\cos\theta)$, but at fixed density and angle the shear is undetermined, varying by a factor nine across the computed rows.

## One-Sentence Version

The polar word and Takabayasi's tensor formulation map onto each other with three exact rows, one qualified reading and one count-forced identification, and the mapping yields a modulus density distinct from the mass density and a stress whose trace is known while its shear is not.

## What This Simplification Omits

- The detailed construction of Takabayasi's sixteen bilinears and his equations of motion, the mass-term and stress-splitting discussion, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the full five-row graded mapping table with the dimensionless-momentum remark; the double count of eight functions; both supporting arguments for the angle row (the $2\pi$ and $\pi$ shifts, the chiral rotation and broken symmetry); the not-a-theorem qualification; the momentum-row qualifier with the curl as the phase's freedom; the four-bracket decomposition with all four types and their fluid readings; the eight-real-equations non-closure and the choice of closing condition; the current–spin separation with the reason for its difference; the domain with both counterexample families, the chirality zero divisor, the one-sided null wave, the Hermitian–partial-isometry factorisation and the boundary-as-price reading; Fierz's identity at $9\times10^{-14}$; the definition-not-restriction remark; the mass coupling $m\rho\cos\theta$; the plane-wave exactness; all five $\cos\theta$ values (0.9986, 0.9739, 0.8777, 0.045, 0.037, $-0.9987$); charge conjugation; the Eckart frame and the heat-flow formula with divergence $2\times10^{-16}$ and the $5\times10^{-17}$ same-momentum check; the trace identity and the pressure formula; all five numeric rows with density, cosine, energy, pressure and shear; the factor-nine growth and the under-one-percent stability; the dispersion-not-gradient reading; and the adds/does-not-add/ledger statements.
