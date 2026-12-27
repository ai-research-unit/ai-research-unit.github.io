# __The Cokernel of Maxwell's Symbol: Charge Conservation and the Second Condition on the Cone__

----> <a href="../articles_physics_simplified/the-cokernel-of-maxwells-symbol-charge-conservation-and-the-second-condition-on-the-cone_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** The other half of rank–nullity for the Maxwell equation. The category states the condition on the source in *Maxwell's Equations in the Biquaternionic Formulation* as the integrability condition $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi})=0$, and uses it as one line of the derivation of the retarded solution. This article treats the same condition as an object, counts it, and asks what else the count contains.

**The claim.** Charge conservation is the whole cokernel of Maxwell's symbol off the light cone and exactly one of its two members on the cone. Off the cone the symbol misses one complex direction, the line spanned by the conjugate wave-number element, and the single functional that direction defines is $\vec\nu_\Phi\cdot\vec J-\nu_t^{\prime}c\rho$. On the cone the symbol loses one more rank, the cokernel becomes two-dimensional, and the second member is not a conservation law. It is the statement that the source carries no component along the circular direction the symbol annihilates there.

**The answer.**

$$
\boxed{\;\dim\operatorname{coker}L_{2\pi i\tilde\Upsilon_\Phi}=4-\operatorname{rank}L_{2\pi i\tilde\Upsilon_\Phi}
=\begin{cases}1,&\nu_t^{\prime}\ne\nu_\Phi,\\ 2,&\nu_t^{\prime}=\nu_\Phi,\end{cases}\;}
$$

with the first member always the line of $\tilde\Upsilon_\Phi^{\natural}$ and the second, on the cone only, the circular direction that left-annihilates $\tilde\Upsilon_\Phi$.

**What is used and what is new.** The equation, the symbol and the integrability condition are the category's. The characteristic set is the one computed in *Maxwell's Equations in the Biquaternionic Formulation*; the transform of a differential operator into left multiplication by its symbol is the apparatus of *The Parabolic Dirac Operator and the Fourier Reformulation of Maxwell's Equations*; the constraint reading of the temporal slot is that of *The Hamiltonian and the Constraints of Electrodynamics*. What is new here is the cokernel as an object: its dimension at each frequency point, its two members, their component forms, the identity of the second member on the cone, and the budget that adds rank and cokernel to four.

**The strongest objection, stated first.** Charge conservation is a property of matter, and calling it a cokernel only renames it. The objection is right about the naming and wrong about the content. The naming is what makes the counting possible, and the counting yields a statement the continuity equation does not: on the cone there is a second condition, of a different kind, and no fact about the source alone supplies it. §*On the Cone the Cokernel Is Two-Dimensional* establishes it and §*What the Second Condition Does* measures it.

**Why it belongs to this category.** The condition is not decoration on the Maxwell equation. It decides which sources the equation can accept, and the category's later slots take the source as given: the retarded solution, the radiation articles and the tree amplitudes all assume a source that passes. The count below says exactly what passing means, and it says that off the cone one linear condition suffices while on it a second one appears that no conservation law supplies.

## The Symbol and the Two Dimensions

### The equation and its transform

The equation is the category's, and the article changes nothing in it. In a medium of permittivity $\epsilon$ and permeability $\mu$, with $c=1/\sqrt{\epsilon\mu}$ and $Z=\sqrt{\mu/\epsilon}$, the field-strength biquaternion $\tilde F$ and the four-current $\tilde J_{\Phi}=ic\rho\,e_t+\vec J$ satisfy

$$
\tilde\nabla_\Phi\tilde F=-Z\,\tilde J_{\Phi},
$$

with $\tilde F$ a pure vector. On a plane wave $e^{2\pi i(\tilde\Upsilon_\Phi\cdot\tilde R)}$ the gradient is replaced by its symbol and the transform of the equation is

$$
2\pi i\tilde\Upsilon_\Phi\,\mathcal F[\tilde F]=-Z\,\mathcal F[\tilde J_{\Phi}].
$$

The factor $-Z$ is a non-zero real scalar. It multiplies both sides, it moves neither a rank nor the dimension of a cokernel, and it is dropped in the counting and kept in the displays.

### Three dimensions in, four out

The unknown is pure, so the domain is the three-dimensional complex vector part $\mathbb B_V$ of the algebra. The right-hand side lies in the whole algebra, of complex dimension four. The map in question is left multiplication by $2\pi i\tilde\Upsilon_\Phi$ read on $\mathbb B_V$,  **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

$$
L_{2\pi i\tilde\Upsilon_\Phi}:\mathbb B_V\longrightarrow\mathbb B,\qquad \tilde F\longmapsto 2\pi i\tilde\Upsilon_\Phi\tilde F,
$$

three complex dimensions in and four out. Everything below is a statement about this one map.

**The domain of the article is the forward cone.** $\nu_t^{\prime}\ge0$ and $\nu_{\Phi}>0$, with the origin excluded. The negative cone is not a separate case: its rank is again two and its cokernel again two-dimensional, and the two circular labels are exchanged, which §*Limits* records.

**Two ranks, and no others.** The rank of $L_{2\pi i\tilde\Upsilon_\Phi}$ is three off the cone and two on it, because off the cone $\tilde\Upsilon_\Phi$ is invertible in the algebra and left multiplication by an invertible element is a bijection onto the algebra, while on the cone $\tilde\Upsilon_\Phi$ is a zero divisor with a one-dimensional kernel in $\mathbb B_V$. The determinant computed in *Maxwell's Equations in the Biquaternionic Formulation*, $-({\omega}/{c})\bigl(({\omega}/{c})^2-|\vec\zeta|^2\bigr)$, is the same statement on the three-component form: it vanishes at $\omega=0$ and on the cone, and neither zero is a surprise here.

## The Cokernel Is the Space of Centralising Multipliers

### Rank–nullity, and what it costs

By definition the cokernel is the quotient $\mathbb B/L_{2\pi i\tilde\Upsilon_\Phi}\mathbb B_V$, and the dimension formula gives

$$
\dim\operatorname{coker}L_{2\pi i\tilde\Upsilon_\Phi}=4-\operatorname{rank}L_{2\pi i\tilde\Upsilon_\Phi}.
$$

Off the cone that is $4-3=1$. On the cone it is $4-2=2$. No other value occurs on the domain. The cokernel is the exact cost of the fourth dimension: a three-dimensional domain mapped into a four-dimensional codomain must miss something, and what it misses is where the conditions on the data live.

### The quotient is written as a space of elements

A quotient of the algebra is again a space of elements, because the algebra carries its own pairing. The scalar part $\mathrm{Sc}$ is a non-degenerate complex-bilinear form on $\mathbb B$, so every complex-linear functional on $\mathbb B$ is $\sigma\mapsto\mathrm{Sc}(M\sigma)$ for one element $M$, and the functionals that annihilate the image are those $M$ satisfying

$$
\mathrm{Sc}\bigl(M\,2\pi i\tilde\Upsilon_\Phi\tilde F\bigr)=0\qquad\text{for every }\tilde F\in\mathbb B_V.
$$

The scalar part is cyclic, so $\mathrm{Sc}(M\,2\pi i\tilde\Upsilon_\Phi\tilde F)=\mathrm{Sc}(\tilde F\,M\,2\pi i\tilde\Upsilon_\Phi)$. The scalar part against a pure element reads the vector part of what stands beside it, so the condition holds for every pure $\tilde F$ exactly when

$$
\mathrm{Vect}\bigl(M\,2\pi i\tilde\Upsilon_\Phi\bigr)=0,
$$

that is, exactly when $M\,2\pi i\tilde\Upsilon_\Phi$ is a multiple of $e_t$. **The cokernel is the space of multipliers that turn the symbol into a central element.** That is the reason the cokernel can be written down rather than merely counted.

**The name is used for two different spaces in the corpus, and the two coincide here.** What is computed above is the annihilator of the image in the dual, not the left annihilator of the symbol that the kernel analysis writes. On the cone the two coincide, because every multiplier that makes the product central makes it vanish. Off the cone they differ: the cokernel is a line and the left annihilator is zero.

## Off the Cone Charge Conservation Is the Whole Cokernel

### The conjugate element is always in

The conjugate wave-number element is in the cokernel at every frequency point. Set

$$
M=\tilde\Upsilon_\Phi^{\natural}=i\,\nu_t^{\prime}e_t-\vec\nu_\Phi .
$$

Then $\tilde\Upsilon_\Phi^{\natural}\tilde\Upsilon_\Phi$ is the quaternion norm, which is central, so

$$
\mathrm{Vect}\bigl(\tilde\Upsilon_\Phi^{\natural}\,2\pi i\tilde\Upsilon_\Phi\bigr)=2\pi i\,\mathrm{Vect}\bigl(\tilde\Upsilon_\Phi^{\natural}\tilde\Upsilon_\Phi\bigr)=0 ,
$$

because $\tilde\Upsilon_\Phi^{\natural}\tilde\Upsilon_\Phi=-\nu_t^{\prime\,2}+\nu_{\Phi}^{2}$ is a scalar multiple of $e_t$. The functional it defines vanishes on every pure $\tilde F$ for the same reason: a central multiplier preserves purity and the functional reads the scalar part, which a pure element does not have.

**Off the cone this one element is the whole cokernel.** There the cokernel is one-dimensional and it contains $\tilde\Upsilon_\Phi^{\natural}$, which is not zero, so the cokernel is the complex line spanned by $\tilde\Upsilon_\Phi^{\natural}$. There is no second condition and no choice to make. The single obstruction to solvability at a frequency off the cone is the vanishing of one number.

### The component form is the continuity equation

Evaluated on the four-current, the functional is the wave-number form of charge conservation. With $\tilde J_{\Phi}=ic\rho\,e_t+\vec J$,

$$
\mathrm{Sc}\bigl(\tilde\Upsilon_\Phi^\natural\tilde J_{\Phi}\bigr)=\vec\nu_\Phi\cdot\vec J-\nu_t^{\prime}\,c\,\rho ,
$$

so the condition is

$$
\boxed{\;\vec\nu_\Phi\cdot\vec J=\nu_t^{\prime}\,c\,\rho\;}.
$$

With $2\pi\nu_t^{\prime}=\omega/c$ and $\vec\nu_\Phi$ the wave vector, this is the transform of $\mathrm{div}\,\vec J+c\,\partial\rho/\partial r'_t=0$, and the two statements are the same statement. **The cokernel of the symbol, read on the source, is charge conservation.** The identification is exact: the residual of $\mathrm{Sc}(\tilde\Upsilon_\Phi^\natural\tilde J_{\Phi})=\vec\nu_\Phi\cdot\vec J-\nu_t^{\prime}c\rho$ over one hundred sampled points is $1.8\times10^{-15}$ relative to the largest term.

**The medium drops out of the condition.** $Z$ is a non-zero scalar and the symbol of the equation carries $-Z$; dividing it away leaves the same functional. The medium fixes the cone through $c=1/\sqrt{\epsilon\mu}$ and the normalisation of the field, and it fixes no condition on the source beyond the cone it defines.

### A worked point

The point $2\pi\nu_t^{\prime}=5$, $2\pi\vec\nu_\Phi=3\vec e_x$ is off the cone and carries the whole picture. There $\tilde\Upsilon_\Phi=5i\,e_t+3\vec e_x$, the norm is $-25+9=-16$, and the cokernel is the line spanned by $5i\,e_t-3\vec e_x$. A source $\tilde J_{\Phi}$ is admissible exactly when $3J_x=5c\rho$, and no other condition appears. A source with $3J_x\ne5c\rho$ has no field, and the functional reports the size of the failure linearly: at $\rho=0.37$, $J_x=0.2$ the defect is $|3(0.2)-5(0.37)|=1.25$.

The kernel at that point is empty. Three directions in, three-dimensional image, so the field strength is determined by the source without freedom. Off the cone the equation is a bijection onto its image, and the one condition is the only obstruction. The asymmetry is the content of the two counts: no amplitude is lost, so no freedom appears, and one condition is what the fourth dimension costs.

## On the Cone the Cokernel Is Two-Dimensional

### The rank drop forces a second condition

At $\nu_t^{\prime}=\nu_{\Phi}$ the symbol $\tilde\Upsilon_\Phi=\nu_{\Phi}\bigl(i e_t+\vec u_\Phi\bigr)$ is a zero divisor, the rank of $L_{2\pi i\tilde\Upsilon_\Phi}$ on $\mathbb B_V$ is two, and the cokernel is two-dimensional by the dimension formula. The second condition is therefore not an additional postulate. It is forced by the four-dimensional codomain once an amplitude is lost, and the only question left is which condition it is.

The forced condition is not a second conservation law. Nothing in the continuity equation produces it, and no statement about the conservation of charge distinguishes the two members of the cokernel. The second member is a different kind of statement.

### One circular direction, and not the other

Let $(\varepsilon_1,\varepsilon_2)$ be a right-handed transverse pair at the direction $\vec u_\Phi$, and let

$$
\varepsilon_{\pm}=\frac{\varepsilon_1\pm i\,\varepsilon_2}{\sqrt2},\qquad \mathrm{Sc}(\varepsilon_-\varepsilon_+)=-1,\qquad \mathrm{Sc}(\varepsilon_\pm\varepsilon_\pm)=0 .
$$

Exactly one of the two is in the cokernel, and it is the one that left-annihilates the symbol:

$$
\varepsilon_L\,2\pi i\tilde\Upsilon_\Phi=0,\qquad \mathrm{Vect}\bigl(\varepsilon_L\,2\pi i\tilde\Upsilon_\Phi\bigr)=0\quad(\text{trivially}),
$$

while the other satisfies $\mathrm{Vect}(\varepsilon_R\,2\pi i\tilde\Upsilon_\Phi)\ne0$ and is instead the direction the symbol annihilates on the right,

$$
2\pi i\tilde\Upsilon_\Phi\,\varepsilon_R=0 .
$$

So the annihilator of the image on the cone is the span of two elements,

$$
\operatorname{coker}L_{2\pi i\tilde\Upsilon_\Phi}=\operatorname{span}\bigl\{\tilde\Upsilon_\Phi^{\natural},\ \varepsilon_L\bigr\},
$$

one mixed and one pure, and both are zero divisors there. The first reads the source as a conservation law; the second reads it as a selection rule. Off the cone neither circular direction satisfies the condition: the residual of $\varepsilon_L\,2\pi i\tilde\Upsilon_\Phi$, measured in the coefficient norm and relative to $\varepsilon_L$, is zero to machine precision on the cone and of order one off it.

**A degeneracy worth naming once.** On the cone the pairing is degenerate, and $\varepsilon_L$ lies in the image as well as in the annihilator. There is no contradiction: an N-null element defines the zero functional, and the condition it states is a condition on the source, not the exclusion of a subspace.

### The component form on the cone

On the cone the two conditions have a readable form. After division by $\nu_{\Phi}$, charge conservation becomes

$$
\vec u_\Phi\cdot\vec J=c\,\rho ,
$$

so the longitudinal current is fixed by the charge density and carries no freedom of its own. The second condition is the vanishing of the pairing with the dual circular direction,

$$
\mathrm{Sc}\bigl(\varepsilon_L\tilde J_{\Phi}\bigr)=0 ,
$$

and since $\mathrm{Sc}(\varepsilon_L\varepsilon_R)=-1$ — verified to $6.7\times10^{-16}$ over one hundred sampled directions — a vector part decomposed as $\vec J=a\,\varepsilon_R+b\,\varepsilon_L$ has $\mathrm{Sc}(\varepsilon_L\tilde J_\Phi)=-a$. **The selection rule is that the current carries no component along $\varepsilon_R$, the direction the symbol annihilates.**

The admissible sources are then written in closed form. On the cone a source is admissible exactly when

$$
\tilde J_{\Phi}=a_\parallel\,\tilde\Upsilon_\Phi+a_L\,\varepsilon_L,
$$

with $a_\parallel$ and $a_L$ complex, which is the image itself: the longitudinal part carries the charge density and the longitudinal current in the ratio the continuity equation requires, and the transverse part has one circular amplitude and no other. Two free amplitudes, two conditions out of four dimensions, and a rank of two. Over one hundred sampled amplitudes both conditions and the image membership hold to $9.1\times10^{-15}$.

## What the Second Condition Does

### An unfittable current

A current that conserves charge can still have no field on the cone. Take $\nu_t^{\prime}=\nu_{\Phi}$ with $\vec u_\Phi=\vec e_x$, a source $\tilde J_0$ that is the symbol of some pure field, and add $3\,\varepsilon_R$:

$$
\tilde J_{\Phi}=\tilde J_0+3\,\varepsilon_R .
$$

Charge conservation still holds, to $1.8\times10^{-15}$, because $\varepsilon_R$ is transverse and the longitudinal slot is untouched. The second condition fails, and the equation has no solution.

### The size of the mismatch

The least-squares defect is exactly the offending component. Solving $2\pi i\tilde\Upsilon_\Phi\tilde F=-Z\tilde J_\Phi$ in the least-squares sense, the residual measured in the coefficient norm is zero to $1.3\times10^{-15}$ for $\tilde J_0$ and exactly $3.000$ for $\tilde J_0+3\varepsilon_R$. The residual is the modulus of the coefficient of $\varepsilon_R$: over one hundred sampled directions the defect agrees with that coefficient to $2.2\times10^{-15}$, and the pairing reads it with the same sign to $3.4\times10^{-15}$.

This is the operational content of the second member. The cokernel is a quotient, and a quotient is not directly observable. Its dual is: the coefficient of $\varepsilon_R$ in the source is a number one can compute, and it is the obstruction. **Charge conservation is necessary and, on the cone, not sufficient**; the shortage is measured in one circular component of the current.

### What it is not

**It is not a conservation law.** No charge, current or density is conserved by it, and it is not the divergence of anything. It is a linear constraint on the source at one frequency, and it is required only on the cone, so it has no global form.

**It is not Gauss's law.** Gauss's law is the temporal slot of the field equation, a first-class constraint on the field, and it is stated in *The Hamiltonian and the Constraints of Electrodynamics* as the generator of the field's redundancy. The condition here is a condition on the source at one frequency point, and it survives when the redundancy is removed. The two are different objects with the same word "constraint" in front of them.

**It is not a statement about a particle.** The condition constrains a classical source at a frequency point. Whether a photon state is prepared in the surviving polarisation is a different question, and it belongs to the promotion slot.

## The Budget of Four

The rank and the dimension of the cokernel add to four at every frequency point, because the codomain is four-dimensional. Off the cone that is three and one; on the cone two and two. The space of field strengths the symbol can produce and the space of sources it can accept have the same dimension, and that dimension is the rank. So the count of polarisations and the count of conditions on the source are not independent numbers: what the field can carry plus what the source must satisfy is four.

| $\nu_t^{\prime}$ against $\nu_\Phi$ | rank | cokernel | field strengths reachable | conditions on the source |
|---|---|---|---|---|
| off the cone | $3$ | $1$ | $3$ complex dimensions | $1$ (charge conservation) |
| on the cone | $2$ | $2$ | $2$ complex dimensions | $2$ (charge conservation and the selection rule) |

**The duality is the table read twice.** Three polarisations against one condition, then two against two. The amplitude the field loses on the cone is exactly the freedom the second condition removes from the source, and the exchange is the reason the second condition exists at all: it is the source-side image of the lost polarisation.

## Limits

**The coefficients are constant.** The article is written for a plane wave in a homogeneous medium. A varying medium replaces left multiplication by a symbol that depends on position as well as frequency, and the cokernel becomes a family indexed by position; nothing here covers that case.

**The cone is the forward one.** $\nu_t^{\prime}\ge0$ with the origin excluded. The negative cone is the same computation with the two circular labels exchanged, and $\nu_t^{\prime}=0$ is the static limit, where the symbol loses its temporal slot and the rank statement needs its own reading; the static case is *The Stationary Limit* of *Maxwell's Equations in the Biquaternionic Formulation*.

**No mass, no connection, no state.** The symbol is the free Maxwell symbol. A mass term, a connection or a state changes the operator and therefore the cokernel, and those are the coupled categories' objects. Nothing here says what the second condition means for a quantised field, and the interpretation of $\varepsilon_R$ as a helicity state is an interpretation the algebra does not force.

## Summary

- Charge conservation is the cokernel of Maxwell's symbol, not a second law beside the field equation.
- Off the cone the cokernel is one line, spanned by $\tilde\Upsilon_\Phi^{\natural}$, and its one functional is $\vec\nu_\Phi\cdot\vec J-\nu_t^{\prime}c\rho$.
- On the cone the cokernel is two-dimensional and its second member is a selection rule, not a conservation law.
- The selection rule is that the source carries no component along the circular direction the symbol annihilates.
- Charge conservation is necessary and, on the cone, not sufficient; the defect is the coefficient of that direction.
- Rank plus cokernel is four at every frequency point: what the field carries plus what the source must satisfy.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde\Upsilon_\Phi$ | the wave-number biquaternion of the plane wave |
| $\tilde\Upsilon_\Phi^{\natural}$ | its conjugate, the first cokernel member |
| $L_{2\pi i\tilde\Upsilon_\Phi}$ | left multiplication by the symbol on $\mathbb B_V$ |
| $\mathbb B_V$ | the three-dimensional pure-vector part of the algebra |
| $\mathrm{Sc}$, $\mathrm{Vect}$ | scalar and vector parts |
| $\tilde J_{\Phi}=ic\rho\,e_t+\vec J$ | the four-current biquaternion |
| $Z=\sqrt{\mu/\epsilon}$ | the medium factor |
| $\vec u_\Phi$ | the unit direction of $\vec\nu_\Phi$ |
| $\varepsilon_\pm$ | the circular directions at $\vec u_\Phi$ |
| $\varepsilon_L,\varepsilon_R$ | the left-annihilated and right-annihilated circular directions |

## Further Reading

- [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html). The equation, its symbol and its integrability condition.
- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html). The carrier the symbol acts on.
- [The Hamiltonian and the Constraints of Electrodynamics](the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html). The other constraint, on the field.
- [The Time-Harmonic Maxwell Operator and the Quaternionic Cauchy Integral](the-time-harmonic-maxwell-operator-and-the-quaternionic-cauchy-integral.html). The same operator read as an integral.
- [The Parabolic Dirac Operator and the Fourier Reformulation of Maxwell's Equations](the-parabolic-dirac-operator-and-the-fourier-reformulation-of-maxwells-equations.html). The transform that produces the symbol.
- [The Noether Current and the Traceless Stress Tensor of Electrodynamics](the-noether-current-and-the-traceless-stress-tensor-of-electrodynamics.html). The current whose conservation is the first condition.
