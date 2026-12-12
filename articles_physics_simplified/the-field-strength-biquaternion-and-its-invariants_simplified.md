# __The Field-Strength Biquaternion and Its Invariants (simplified)__

----> <a href="../articles_physics/the-field-strength-biquaternion-and-its-invariants.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The field strength is the pure-vector biquaternion $\tilde F=i\vec E-c\vec B$, and its biquaternion norm is a single complex scalar whose real and imaginary parts are the two classical invariants $I_1=\vec E^2-c^2\vec B^2$ and $I_2=\vec E\cdot\vec B$ — so the field's own object is two numbers, while $\vec E$ and $\vec B$ separately are frame-dependent readings.

**Symbols:** $\tilde F=\sum_{\imath} F_{\imath}\vec e_{\imath}$ with $F_{\imath}=iE_{\imath}-cB_{\imath}$; $\vec E$ the electric field, $\vec B=\mu\vec H$ the magnetic induction; $\epsilon$, $\mu$ the permittivity and permeability with $c=1/\sqrt{\epsilon\mu}=1/n$, a dimensionless ratio, one in vacuum and $2/3$ at $n=3/2$; and $Z=\sqrt{\mu/\epsilon}=c\mu$; $\langle\tilde Q\rangle_\natural=\operatorname{Sc}(\tilde Q\tilde Q^\natural)$ the biquaternion norm; $^{\natural}$ the quaternion conjugate; $\vec N=\vec E+ic\vec B$ the Riemann–Silberstein vector; $\star$ the Hodge dual with $\star^2=-1$; $\theta_{\mathrm{dua}}$ the duality angle; $\sigma$, $\omega$ the flow's rates.

## The Load-Bearing Ideas

### 1. The field strength is a pure vector with a split signature

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

$\tilde F=\vec F=i\vec E-c\vec B=\sum_{\imath} F_{\imath}\vec e_{\imath}$ with $F_{\imath}=iE_{\imath}-cB_{\imath}$, and its scalar part vanishes identically, $\operatorname{Sc}(\tilde F)=0$, so $\tilde F$ is pure-vector. Each complex component combines an electric piece $iE_{\imath}$, purely imaginary, with a magnetic piece $-cB_{\imath}$, real — the electric field carrying the time index in the $ir_t^{\prime}$ convention. No medium factor sits inside the field: both halves are field strengths in the same unit, $\vec E$ by definition and $c\vec B=c\mu\vec H=Z\vec H$ because $Z=c\mu$ is the wave impedance. And $\tilde F$ is not a four-vector: unlike the four-potential, whose scalar part is imaginary and vector part real, it is obtained from $\tilde A_\Phi=ia_t^{\prime}+\vec A$ by differentiation with the gradient.

### 2. The norm is one complex number carrying the two invariants

For a pure vector $\tilde F^\natural=-\vec F$ and $\vec F\times\vec F=0$, so $\tilde F\tilde F^\natural=\langle\tilde F\rangle_\natural e_t$ with $\langle\tilde F\rangle_\natural=\sum_{\imath} F_{\imath}^2$; substituting and using $i^2=-1$ gives $\langle\tilde F\rangle_\natural=-\vec E^2+c^2\vec B^2-2ic\,\vec E\cdot\vec B$. Hence $\operatorname{Re}\langle\tilde F\rangle_\natural=-(\vec E^2-c^2\vec B^2)$ and $\operatorname{Im}\langle\tilde F\rangle_\natural=-2c\,\vec E\cdot\vec B$, so with $I_1=\vec E^2-c^2\vec B^2$ and $I_2=\vec E\cdot\vec B$ one has $\langle\tilde F\rangle_\natural=-[I_1+2icI_2]$, $I_1=-\operatorname{Re}\langle\tilde F\rangle_\natural$ and $I_2=-\frac{1}{2c}\operatorname{Im}\langle\tilde F\rangle_\natural$. These are the only two: the norm is the fully contracted object built from the field strength with no derivatives and no extra vectors, so nothing else of that kind exists. The Hermitian conjugate carries the same two, $\langle\tilde F^*\rangle_\natural=\langle\tilde F\rangle_\natural^*$, so nothing new appears there either.

### 3. Vanishing norm is the null field

Because $\tilde F$ is a pure vector, $\tilde F^2=-\vec F\cdot\vec F\,e_t=-\langle\tilde F\rangle_\natural e_t$, so the norm vanishes if and only if $\tilde F$ squares to zero: $\langle\tilde F\rangle_\natural=0$ if and only if $I_1=0$ and $I_2=0$ if and only if $\tilde F$ is a zero divisor, nilpotent in that case. The vanishing of the norm is therefore the algebraic statement that the field is null (radiative): $\vec E\perp\vec B$ and $|\vec E|=c|\vec B|$ pointwise.

### 4. The invariants are the object; the fields are the reading

Under a boost of velocity $\vec v$ with $\gamma=1/\sqrt{1-v^2/c^2}=\cosh\theta_{\mathrm{rap}}$, the fields transform as $\vec E_2=\gamma(\vec E+\vec v\times\vec B)-\frac{\gamma-1}{v^2}(\vec v\cdot\vec E)\vec v$ and $\vec B_2=\gamma(\vec B-\frac{1}{c^2}\vec v\times\vec E)-\frac{\gamma-1}{v^2}(\vec v\cdot\vec B)\vec v$ — components parallel to the boost unchanged, transverse components acquiring a contribution from the other field — and substitution gives $\vec E_2^2-c^2\vec B_2^2=\vec E^2-c^2\vec B^2$ and $\vec E_2\cdot\vec B_2=\vec E\cdot\vec B$. So both invariants are unchanged while the fields themselves are not: $I_1$ and $I_2$ are what a frame cannot alter, $\vec E$ and $\vec B$ are what it can. Two qualifications: in a material medium a boost changes the medium, so the transformation shown is the formal one with $c$ the medium speed, and it is the vacuum transformation that is the physical Lorentz transformation; and under a spatial reflection $\vec q\mapsto-\vec q$ the electric field reverses and the magnetic one does not, so $I_1\to I_1$ but $I_2\to-I_2$ — $I_1$ is a scalar, $I_2$ a pseudoscalar, and both are invariants only of the proper orthochronous group.

### 5. The Riemann–Silberstein vector is the same object up to a constant

$\vec N=\vec E+ic\vec B$ gives $i\vec N=i\vec E-c\vec B=\tilde F$, so the two differ only by the constant $i$ and carry identical information. Then $\vec N\cdot\vec N=\vec E^2-c^2\vec B^2+2ic\,\vec E\cdot\vec B=I_1+2icI_2$ and $\langle\tilde F\rangle_\natural=i^2\vec N\cdot\vec N=-(I_1+2icI_2)$, in agreement with the direct computation. The vector also linearizes the source-free equations: $ic\,\partial\vec N/\partial r_t^{\prime}=c\,\vec\nabla_\Phi\times\vec N$ and $\vec\nabla_\Phi\cdot\vec N=0$, the first of Schrödinger form with Hamiltonian $\vec\nabla_\Phi\times$, the second the transverse condition. And the dual, defined by $(\vec E,\vec B)\mapsto(c\vec B,-\vec E/c)$ with $\star^2=-1$, acts on $\vec N$ as multiplication by $-i$: $F+i\star F$ corresponds to $2\vec N$ and $F-i\star F$ to $2\vec N^*$, so the self-dual and anti-self-dual halves are the two helicities.

### 6. Duality rotates the electric and magnetic parts into one another

For a real angle $\theta_{\mathrm{dua}}$, $\vec E\mapsto\vec E\cos\theta_{\mathrm{dua}}+c\vec B\sin\theta_{\mathrm{dua}}$ and $\vec B\mapsto\vec B\cos\theta_{\mathrm{dua}}-\frac{1}{c}\vec E\sin\theta_{\mathrm{dua}}$, which on $\vec N$ is the phase rotation $\vec N\mapsto e^{-i\theta_{\mathrm{dua}}}\vec N$ and $\vec N^*\mapsto e^{+i\theta_{\mathrm{dua}}}\vec N^*$; the classical electric–magnetic duality is the case $\theta_{\mathrm{dua}}=\pi/2$. It is a symmetry of the source-free equations only, and it is not a Lorentz transformation: it is an independent $\mathrm{U}(1)$ symmetry of those equations. Its effect on the invariants is to rotate the pair $(I_1,2cI_2)$ by the angle $-2\theta_{\mathrm{dua}}$, since $\vec N\cdot\vec N\mapsto e^{-2i\theta_{\mathrm{dua}}}\vec N\cdot\vec N$, so $I_1\mapsto I_1\cos2\theta_{\mathrm{dua}}+2cI_2\sin2\theta_{\mathrm{dua}}$ and $2cI_2\mapsto 2cI_2\cos2\theta_{\mathrm{dua}}-I_1\sin2\theta_{\mathrm{dua}}$. Each of $I_1$ and $I_2$ is separately Lorentz invariant, but duality mixes them, and only $I_1^2+4c^2I_2^2=|\vec N\cdot\vec N|^2=|\langle\tilde F\rangle_\natural|^2$ is invariant under both.

### 7. The invariants classify the field into four types

Null fields: $I_1=I_2=0$, so $\vec E\perp\vec B$ and $|\vec E|=c|\vec B|$ at every event, the norm vanishes and the field strength is a zero divisor — no Lorentz frame changes that. Electric and magnetic types: $I_2=0$ with $I_1\neq0$, so $\vec E$ and $\vec B$ are perpendicular; if $I_1>0$ the electric magnitude dominates and there is a frame with $\vec B=0$, and if $I_1<0$ the magnetic one does and there is a frame with $\vec E=0$. Generic fields: $I_2\neq0$, so no frame can make either field vanish, since $I_2$ would then vanish too; instead there is a frame where $\vec E$ and $\vec B$ are parallel, with $I_2=E_0B_0$, $I_1=E_0^2-c^2B_0^2$ and $E_0^4-I_1E_0^2-c^2I_2^2=0$.

| invariants | frame that exists | field type |
| --- | --- | --- |
| $I_1=I_2=0$ | none that changes it | null |
| $I_2=0$, $I_1>0$ | $\vec B=0$ | electric |
| $I_2=0$, $I_1<0$ | $\vec E=0$ | magnetic |
| $I_2\neq0$ | $\vec E\parallel\vec B$ | generic |

Read as a generator, the field is a bivector — an element of the Lorentz Lie algebra — and its flow $U(t)=\exp(\frac12t\tilde F)$ carries the same pair: with $\vec N=(\sigma+i\omega)\tilde u$, $\tilde u\cdot\tilde u=e_t$ and $\tilde F=i(\sigma+i\omega)\tilde u$, one has $\sigma^2-\omega^2=I_1$, $\sigma\omega=cI_2$ and $\sigma^2+\omega^2=\sqrt{I_1^2+4c^2I_2^2}$, so an electric field boosts at rate $\sigma/c$, a magnetic one rotates at $\omega/c$, a null one is a null rotation, and a generic one is a boost composed with a rotation. Checked over $100$ random fields with $c$ drawn from $[0.6,1.8]$ and $t=0.4,0.9$: the trace of the defining representation agreed with $2\cosh(t\sigma/c)+2\cos(t\omega/c)$ to $3\times10^{-15}$ and $\det\Lambda(t)=1$ held to $8\times10^{-15}$.

## What the Article Does Not Claim

- It does not give the self-dual split as a Lorentz-covariant factorisation.
- It does not let the invariants determine the field.
- It does not supply dynamics.

## Five-Sentence Summary

1. The field strength is a pure-vector biquaternion $\tilde F=i\vec E-c\vec B$, with imaginary electric and real magnetic parts and no scalar part at all.
2. Its norm is $-[I_1+2icI_2]$ with $I_1=\vec E^2-c^2\vec B^2$ and $I_2=\vec E\cdot\vec B$, and these are the only two derivative-free invariants.
3. A vanishing norm is a zero divisor and means a null field with $\vec E\perp\vec B$ and $|\vec E|=c|\vec B|$.
4. Both invariants survive every boost while the fields do not, and $I_2$ is a pseudoscalar that changes sign under reflection.
5. Duality rotates the pair into one another while preserving $I_1^2+4c^2I_2^2$, and the two invariants classify the field as null, electric, magnetic or generic.

## One-Sentence Version

The field-strength biquaternion's norm is a single complex scalar whose two real parts, $\vec E^2-c^2\vec B^2$ and $\vec E\cdot\vec B$, are the complete frame-independent content of the electromagnetic field, vanishing exactly on null fields.

## What This Simplification Omits

- The section on the field strength's place in the algebra and the Clifford decomposition, the flow's detailed rotor algebra and its four-type classification in Herglotz's naming, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the definition with the imaginary/real split, the impedance remark and the not-a-four-vector contrast; the norm with both parts, the two invariants and the completeness argument; the square-to-zero argument with the zero-divisor and null-field equivalences; the boost transformation, both invariance results, the medium qualification and the reflection/scalar-pseudoscalar qualification; the Riemann–Silberstein identification, the norm recomputation, the linearized equations and the self-dual/anti-self-dual halves; the duality rotation, its phase form, its source-free scope, the mixing of the pair, the invariant combination and the non-Lorentz character; the four field types with the parallel-frame quartic; the four-row table; the generator reading with $\sigma$, $\omega$ and the type map; and the numerics $100$, $[0.6,1.8]$, $3\times10^{-15}$ and $8\times10^{-15}$.
