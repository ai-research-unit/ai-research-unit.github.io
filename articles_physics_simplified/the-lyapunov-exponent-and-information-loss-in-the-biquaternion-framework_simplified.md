# __The Lyapunov Exponent and Information Loss in the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/the-lyapunov-exponent-and-information-loss-in-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Measured in the sector's own biquaternion norm, the informational sector's reversible rotor flow has every Lyapunov exponent exactly zero, every irreversible channel semigroup has every exponent non-positive, and the dephasing semigroup has the spectrum $\{0,-\Gamma,-\Gamma\}$ — so the framework's information loss is contraction and never chaos, and the Kolmogorov–Sinai entropy of its linear flows is zero.

**Symbols:** $\varkappa_{\mathrm{lyp}}(v)$ the Lyapunov exponent of a tangent vector $v$ (the rate of separation), $r'_t=t'$ the material length, $\delta\tilde{Ϛ}_{\Psi}$ a tangent element of the stratum $\mathbb B_\Psi$, $\langle\cdot\rangle_{\natural}$ the biquaternion norm (quadratic, hence the factor $\frac12$), $\mathrm{Sc}$ the scalar part; $\tilde u(r'_t)$ a matrix-$*$-unitary rotor, $\tilde H_{\Psi,\mathrm{ham}}$ its Hermitian generator, $\tilde u^{*}$ the conjugate; $\vec s_{\Psi}$ the Bloch vector ($|\vec s_{\Psi}|\le1$), $s=|\vec s_{\Psi}|$, $s_\perp$ its transverse component; $Ξ_{r'_t}$ a channel semigroup, $L(r'_t)$ its Bloch linear part, $\vec t(r'_t)$ its translation, $\sigma_{\imath}$ singular values, $A$ the generator; $\Gamma$ the dephasing rate; $\mathcal S$ the entropy functional; $h_{\rm KS}$ the Kolmogorov–Sinai entropy; $\vec\nabla_\Phi\cdot f$ the flow's divergence.

## The Load-Bearing Ideas

### 1. The exponent, and three imported facts

For a flow $\xi_{\mathrm{flw},r'_t}$ the exponent is $\varkappa_{\mathrm{lyp}}(v)=\lim_{r'_t\to\infty}\frac{1}{r'_t}\log\frac{\lVert D\xi_{\mathrm{flw},r'_t}v\rVert}{\lVert v\rVert}$; on the sector, with the norm in place of the Euclidean norm and the factor $\frac12$ because the biquaternion norm is quadratic, it is $\varkappa_{\mathrm{lyp}}(v)=\lim_{r'_t\to\infty}\frac{1}{2r'_t}\log\frac{|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}|}{|\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}|}$. Three standard facts are imported, not re-derived: the sum of the exponents is the average volume rate, $\sum_{\imath}\varkappa_{\mathrm{lyp},\imath}=\lim\frac{1}{r'_t}\log|\det D\xi_{\mathrm{flw},r'_t}|=\langle\vec\nabla_\Phi\cdot f\rangle$, so a Hamiltonian flow's exponents come in pairs $\pm\varkappa_{\mathrm{lyp}}$ summing to zero; Pesin's formula, $h_{\rm KS}=\sum_{\varkappa>0}\varkappa_{\mathrm{lyp},\imath}$, makes positive exponents the rate of information *production*; and two-dimensional Hamiltonian flows are integrable, so all their exponents vanish.

### 2. Reversible rotor flow is Lyapunov-neutral

The reversible evolution is rotor conjugation, $\tilde{Ϛ}_{\Psi}(r'_t)=\tilde u(r'_t)\tilde{Ϛ}_{\Psi}(0)\tilde u(r'_t)^{*}$ with $\tilde u(r'_t)=\exp(-ir'_t\tilde H_{\Psi,\mathrm{ham}})$ and $\tilde u\tilde u^{*}=e_t$; the tangent map is the same conjugation on the scalar-free part. The biquaternion norm is invariant because the rotor is $*$-unitary and the norm multiplicative: $\langle\tilde u\tilde Q\tilde u^{*}\rangle_{\natural}=\tilde u\tilde Q\tilde Q^{\natural}\tilde u^{*}=\langle\tilde Q\rangle_{\natural}\tilde u\tilde u^{*}=\langle\tilde Q\rangle_{\natural}$, and the same holds for the scalar pairing since conjugation is an automorphism. Hence $|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}|=|\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}|$ for all $r'_t$, and every exponent vanishes identically — with no averaging, since the invariance is exact. In Bloch coordinates the conjugations are rotations of the ball, $|\vec s_{\Psi}(r'_t)|=|\vec s_{\Psi}(0)|$, and the tangent flow is the corresponding rotation of the tangent plane.

### 3. Irreversible channel semigroups are contractions

A coarse-graining semigroup acts affinely on the Bloch vector, $\vec s_{\Psi}(r'_t)=L(r'_t)\vec s_{\Psi}(0)+\vec t(r'_t)$, with the translation vanishing for a unital semigroup; the tangent map is $L(r'_t)$ alone, so the exponents are $\varkappa_{\mathrm{lyp},\imath}=\lim_{r'_t\to\infty}\frac{1}{r'_t}\log\sigma_{\imath}(L(r'_t))$ — the real parts of the generator's eigenvalues when $L(r'_t)=\exp(r'_tA)$. The physical constraint does the work: every completely positive trace-preserving map is a contraction in the trace distance, and for a qubit the trace distance is half the Euclidean distance, so $|L(r'_t)(\vec s_{\Psi}-\vec s)|\leq|\vec s_{\Psi}-\vec s|$ — $L(r'_t)$ is a Euclidean contraction, $\sigma_1(L(r'_t))\leq1$, and therefore every exponent is non-positive. The unital case follows also from the Kadison–Schwarz inequality.

| Class of dynamics | Tangent map | Lyapunov exponents |
| --- | --- | --- |
| Reversible rotor flow | conjugation by a $*$-unitary rotor | all exactly $0$ |
| General channel semigroup | $L(r'_t)$, a Euclidean contraction | all $\leq0$ |
| Dephasing semigroup | $\mathrm{diag}(e^{-\Gamma r'_t},e^{-\Gamma r'_t},1)$ | $0,-\Gamma,-\Gamma$ |

### 4. The dephasing semigroup: spectrum, norm exponent, entropy

Dephasing along an axis $\vec u$ decays the transverse components at rate $\Gamma$ and leaves the axial one untouched: in the frame $(\vec u_\perp,\vec u_{\perp,2},\vec u)$, $\vec s_{\Psi}(r'_t)=(e^{-\Gamma r'_t}s_x,e^{-\Gamma r'_t}s_y,s_z)$ and $L(r'_t)=\mathrm{diag}(e^{-\Gamma r'_t},e^{-\Gamma r'_t},1)$, so the spectrum is $\varkappa_{\mathrm{lyp},1}=0$ and $\varkappa_{\mathrm{lyp},2}=\varkappa_{\mathrm{lyp},3}=-\Gamma$. The zero exponent is the pointer axis, along which the state is unchanged; the negative ones are the transverse directions, where distinctions decay at rate $\Gamma$. The sum is $-2\Gamma=\frac{\mathrm{d}}{\mathrm{d}r'_t}\log\det L(r'_t)$: the Bloch ball shrinks in volume at rate $2\Gamma$ and the state is driven onto the pointer diameter. A tangent displacement is $\delta\tilde{Ϛ}_{\Psi}=\frac i2\delta\vec s_{\Psi}$ with norm $-\frac14|\delta\vec s_{\Psi}|^{2}e_t$, so $|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}|=\frac14|\delta\vec s_{\Psi}(r'_t)|^{2}$ and a transverse vector has $\lim\frac{1}{2r'_t}\log\exp(-2\Gamma r'_t)=-\Gamma$ — the same value as the vector exponent, as it must be: the exponent of the length is the vector exponent, while the logarithm of the quadratic form decays at twice that rate, $\frac{1}{r'_t}\log\frac{|\langle\delta\tilde{Ϛ}_{\Psi}(r'_t)\rangle_{\natural}|}{|\langle\delta\tilde{Ϛ}_{\Psi}(0)\rangle_{\natural}|}=-2\Gamma$, and the factor $\frac12$ removes it. With $s_\perp(r'_t)=e^{-\Gamma r'_t}\sqrt{r_1(0)^{2}+r_2(0)^{2}}$ and $s=|\vec s_{\Psi}(r'_t)|$, the entropy functional $\mathcal S=h(r)$ with $\mathrm{d}h/\mathrm{d}r=-\mathrm{artanh}\,r$ gives $\frac{\mathrm{d}\mathcal S}{\mathrm{d}r'_t}=\Gamma\frac{s_\perp(r'_t)^{2}}{s(r'_t)}\mathrm{artanh}\,s(r'_t)\geq0$ — quadratic in the transverse component and carrying the full factor $e^{-2\Gamma r'_t}$; using the initial $s_\perp(0)$ instead would overstate it for every $r'_t>0$.

### 5. Positive exponents: where they cannot come from

Contraction forbids them for channels: $\sigma_1(L(r'_t))\leq1$ gives every exponent $\leq0$ without exception, and a positive exponent would need a map increasing the trace distance, which no completely positive trace-preserving map does — the loss of information is forced, however the channel is chosen. Isometry forbids them for rotor flow, where the exponents are exactly zero. The compact orbit is too small for chaos: the natural nonlinear classical system is a Hamiltonian flow on the coadjoint orbit, the two-sphere $|\vec S|=\text{const}$, and a Hamiltonian flow on a two-dimensional symplectic manifold is integrable; a positive exponent needs at least four phase-space dimensions, i.e. two degrees of freedom, while the sector supplies three in total and only the sphere's two at fixed radius. So positive exponents are a property of a nonlinear flow on a sufficiently large phase space: a nonlinear Hamiltonian on a larger algebra or on the four-dimensional material sector could in principle have them, but that is a statement about the Hamiltonian, not the algebra — the algebra supplies the norm, not the nonlinearity. By Pesin's formula the Kolmogorov–Sinai entropy of every flow here is zero, a point distinct from the entropy produced by coarse-graining.

## What the Article Does Not Claim

It does not derive the dephasing rate $\Gamma$, nor select which channel is realised. It has no positive exponent and therefore no chaos in its linear part. It makes no prediction differing from the standard Lyapunov analysis of a two-level system. It does not claim the absence of chaos is a property of the algebra: a nonlinear Hamiltonian on a larger phase space could have positive exponents, and that is about the Hamiltonian. It does not claim coarse-graining entropy and chaos entropy are the same: the first is produced, the second is zero by Pesin's formula. It does not claim positive exponents can be manufactured from a channel, nor that isometry allows them.

## Five-Sentence Summary

1. The exponent is defined with the biquaternion norm and the factor $\frac12$, matching the Euclidean growth rate of the Bloch displacement.
2. Rotor conjugation leaves the norm and pairing invariant, so reversible flow has every exponent exactly zero.
3. Channel semigroups act affinely through $L(r'_t)$, and trace-distance contractivity forces all exponents non-positive.
4. Dephasing has spectrum $\{0,-\Gamma,-\Gamma\}$, volume contraction $2\Gamma$, and entropy production $\Gamma(s_\perp^{2}/s)\mathrm{artanh}\,s$.
5. No positive exponent is available — not from isometry, not from contraction, not from a two-dimensional integrable orbit — so the information loss is contraction, not chaos.

## One-Sentence Version

In the biquaternion norm the informational sector's reversible flow is exactly Lyapunov-neutral, its channels contract, its dephasing decays at $\{0,-\Gamma,-\Gamma\}$, and its information loss is therefore contraction with zero Kolmogorov–Sinai entropy rather than chaos.

## What This Simplification Omits

- The coadjoint-orbit argument in full; the Kadison–Schwarz route; the numerical checks on the transverse tangent vector; the notation table and further reading.

Kept: the claim; the symbol list; the exponent definition and three imported facts; the rotor invariance computation; the channel contraction; the dephasing spectrum, norm decay factor, and entropy rate; the three-way table; the no-positive-exponent argument; every non-claim.
