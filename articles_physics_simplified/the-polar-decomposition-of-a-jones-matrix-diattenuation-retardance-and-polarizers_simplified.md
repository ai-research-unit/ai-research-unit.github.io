# __The Polar Decomposition of a Jones Matrix: Diattenuation, Retardance and Polarizers (simplified)__

----> <a href="../articles_physics/the-polar-decomposition-of-a-jones-matrix-diattenuation-retardance-and-polarizers.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Read as a biquaternion, a Jones matrix has a unique Cartan pair $\tilde J_{\mathrm{opt}}=\tilde J_{\mathrm{opt},H}\tilde J_{\mathrm{opt},0}$ — a positive Hermitian factor that is the diattenuation and a $*$-unitary factor that is the retardance — and on the zero-divisor cone, where the matrix becomes a polarizer, the inverse fails and only a generalized partial-isometry pair survives.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}\cong M_2(\mathbb{C})$; $\tilde J_{\mathrm{opt}}$ the biquaternion image of the Jones matrix $\mathsf J$, acting on the Jones vector $\vec J=(E_x,E_y)$; $\tilde J_{\mathrm{opt},H}$ the positive Hermitian factor, $\tilde J_{\mathrm{opt},0}$ the $*$-unitary factor; $\langle\cdot\rangle_{\natural}$ the biquaternion norm, equal to the determinant in the matrix image; $\tilde\Pi_{\mathrm{id},\pm}(\vec u)=\frac12(e_t\pm i\vec u)$ idempotents; $T_1,T_2$ principal amplitude transmissions, $\bar T$ the mean intensity transmission; $D$ the diattenuation; $\tau$ the geometric mean transmission; $\theta_{\mathrm{rpd}}$ the rapidity, $\theta_{\mathrm{rat}}$ the retardance, $\theta_{\mathrm{pha}}$ the central phase, $\theta_{\mathrm{rte}}=\frac12\theta_{\mathrm{rat}}$; $\tilde H_{\Psi,\mathrm{pos}}$, $\tilde Q_{\mathrm p}$ the generalized factors; $\tilde{Ϛ}_\Psi$ the coherency biquaternion.

## The Load-Bearing Ideas

### 1. The Jones matrix is a biquaternion, and the three elementary elements are its three special cases

Every $2\times2$ complex Jones matrix is the image $\mathsf M_2(\tilde J_{\mathrm{opt}})$ of exactly one biquaternion under the algebra-to-matrix isomorphism, and the star operation becomes the matrix adjoint, $\mathsf M_2(\tilde J_{\mathrm{opt}}^{*})=\mathsf M_2(\tilde J_{\mathrm{opt}})^{\dagger}$. The norm is the determinant, $\langle\tilde J_{\mathrm{opt}}\rangle_{\natural}=\det\mathsf M_2(\tilde J_{\mathrm{opt}})$, complex in general.

| element | biquaternion condition | optical name |
| --- | --- | --- |
| Hermitian, positive | $\tilde J_{\mathrm{opt}}=\tilde J_{\mathrm{opt}}^{*}$, spectrum $\ge0$ | diattenuator |
| $*$-unitary | $\tilde J_{\mathrm{opt}}\tilde J_{\mathrm{opt}}^{*}=e_t$ | retarder |
| rank one | $\langle\tilde J_{\mathrm{opt}}\rangle_{\natural}=0$, $\tilde J_{\mathrm{opt}}\neq0$ | polarizer |

A general element is none of the three: not Hermitian, because it has both amplitude and phase anisotropy, and not $*$-unitary, because it absorbs; its norm is a general complex number.

### 2. The Cartan pair, its uniqueness, and its order

For an invertible element $\tilde J_{\mathrm{opt}}=\tilde J_{\mathrm{opt},H}\tilde J_{\mathrm{opt},0}$ with $\tilde J_{\mathrm{opt},H}=\sqrt{\tilde J_{\mathrm{opt}}\tilde J_{\mathrm{opt}}^{*}}$ and $\tilde J_{\mathrm{opt},0}=\tilde J_{\mathrm{opt},H}^{-1}\tilde J_{\mathrm{opt}}$; the positive square root is unique and the $*$-unitary factor is then fixed. In the column-vector convention the element acts as $\tilde J_{\mathrm{opt},0}$ first and $\tilde J_{\mathrm{opt},H}$ second — a retarder followed by a diattenuator. A Jones matrix has eight real parameters, four in each factor, and the decomposition is a bijection on the invertible elements; one of the four in $\tilde J_{\mathrm{opt},0}$ is the global phase, so the physical content is the diattenuation pair and the retardance axis with its angle.

### 3. Diattenuation: transmissions, the $D$ formula, and the boost reading

The positive factor's spectral decomposition is $\tilde J_{\mathrm{opt},H}=T_1\tilde\Pi_{\mathrm{id},+}(\vec u_H)+T_2\tilde\Pi_{\mathrm{id},-}(\vec u_H)$ with orthogonal eigenpolarizations $\pm\vec u_H$ and $T_1\ge T_2\ge0$; the $T$'s are the principal amplitude transmissions, their squares the principal intensity transmissions, and $D=\frac{T_1^{2}-T_2^{2}}{T_1^{2}+T_2^{2}}\in[0,1]$. A pure retarder has $T_1=T_2$ and $D=0$; an ideal polarizer has $T_2=0$ and $D=1$. Every positive Hermitian element is also a scale times a boost, $\tilde J_{\mathrm{opt},H}=\tau(\cosh\frac{\theta_{\mathrm{rpd}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u_H)$ with $\tau=\sqrt{T_1T_2}$ and $\theta_{\mathrm{rpd}}=\ln\frac{T_1}{T_2}$, so that $D=\tanh\theta_{\mathrm{rpd}}$; the half-angle is the boost convention, since the eigenvalues are $\tau e^{\pm\theta_{\mathrm{rpd}}/2}=T_1,T_2$ while the transmission ratio is $e^{\theta_{\mathrm{rpd}}}$. The reading needs $\tilde J_{\mathrm{opt},H}$ positive: a Hermitian matrix with a negative eigenvalue is not a physical diattenuator, since it would multiply an intensity by a negative number.

### 4. Retardance: the phase difference and the rotor

The $*$-unitary factor is $\tilde J_{\mathrm{opt},0}=\exp(i\theta_{\mathrm{pha},1})\tilde\Pi_{\mathrm{id},+}(\vec u_U)+\exp(i\theta_{\mathrm{pha},2})\tilde\Pi_{\mathrm{id},-}(\vec u_U)$, and the retardance is $\theta_{\mathrm{rat}}=\theta_{\mathrm{pha},1}-\theta_{\mathrm{pha},2}\pmod{2\pi}$, with the eigenpolarizations $\pm\vec u_U$ the retarder axes, one fast and one slow, the sign convention fixing which. It splits into a central phase and a real rotor, $\tilde J_{\mathrm{opt},0}=\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r}$ with $\theta_{\mathrm{pha}}=\frac12(\theta_{\mathrm{pha},1}+\theta_{\mathrm{pha},2})$ and $\tilde u_{\mathrm r}=\cos\theta_{\mathrm{rte}}+\sin\theta_{\mathrm{rte}}\vec u_U$, $\theta_{\mathrm{rte}}=\frac12\theta_{\mathrm{rat}}$. The rotor has unit norm and eigenvalues $\exp(\pm i\theta_{\mathrm{rte}})$, so the retardance is twice the rotor's exponent angle — the half-angle object that the double cover of the rotation group supplies. The retardance is defined modulo $2\pi$ and its sign depends on the axis labelling; a polarizer's $*$-unitary factor is only a partial isometry, so a polarizer has no retardance.

### 5. Polarizers are the wall of the cone

An ideal polarizer is rank one: in the algebra an idempotent up to scale, $\tilde\Pi_{\mathrm{id}}(\vec u)^{2}=\tilde\Pi_{\mathrm{id}}(\vec u)$, $\tilde\Pi_{\mathrm{id}}^{*}=\tilde\Pi_{\mathrm{id}}$, $\langle\tilde\Pi_{\mathrm{id}}\rangle_{\natural}=0$ — a zero divisor that kills the orthogonal polarization and cannot be inverted. The classical pair fails there because $\tilde J_{\mathrm{opt},H}^{-1}$ does not exist; the generalized pair replaces it by the Moore–Penrose inverse, $\tilde J_{\mathrm{opt}}=\tilde H_{\Psi,\mathrm{pos}}\tilde Q_{\mathrm p}$ with $\tilde H_{\Psi,\mathrm{pos}}=\sqrt{\tilde J_{\mathrm{opt}}\tilde J_{\mathrm{opt}}^{*}}$ and $\tilde Q_{\mathrm p}=\tilde H_{\Psi,\mathrm{pos}}^{+}\tilde J_{\mathrm{opt}}$, unique once the projections of $\tilde Q_{\mathrm p}$ are fixed to those of $\tilde J_{\mathrm{opt}}$. At the polarizer both factors are the same projection, $\tilde H_{\Psi,\mathrm{pos}}=\tilde Q_{\mathrm p}=\tilde\Pi_{\mathrm{id}}(\vec u)$, so the matrix is $\tilde\Pi_{\mathrm{id}}\tilde\Pi_{\mathrm{id}}$; a rank-one element with different input and output rays is $\tilde J_{\mathrm{opt}}=\sigma\lvert f\rangle\langle i\rvert$. Absorption is monotone: the rank of a product cannot exceed the rank of a factor, so a polarizer anywhere leaves the output rank one, and the absorbed light is not recovered downstream. At the wall $D=1$ and there is no retardance; the limit $T_2\to0$ is singular, since inside the cone the pair is a positive Hermitian and a $*$-unitary factor, and at the wall the second is only a partial isometry.

### 6. Two readings and a worked example

Diattenuation is a purity: for unpolarized input the output has Bloch length $D$ and purity $\frac12(1+D^{2})$, so a polarizer prepares a pure state. Retardance is a fibre: it rotates the state along its phase orbit and leaves the degree of polarization, hence the purity, invariant, and the operator-to-state map discards it. The cone is the wall: polarizers are the zero divisors, the pure states and the non-invertible elements at once, where the reversible description fails and the generalized one takes over. Worked example: $\mathsf J=\operatorname{diag}(1,i/2)$ has $\mathsf H=\operatorname{diag}(1,\frac12)$, $\mathsf U=\operatorname{diag}(1,i)$, so $T_1=1$, $T_2=\frac12$, $\bar T=\frac58$, $D=\frac{1-1/4}{1+1/4}=0.6$, $\tau=\sqrt{\frac12}=0.707106781$, $\theta_{\mathrm{rpd}}=\ln2=0.693147181$, and $D=\tanh 0.693147181=0.6$ checks; the retardance is $\pi/2$ and the central phase $\pi/4$. For unpolarized input the output is $\operatorname{diag}(0.8,0.2)$, with Bloch vector length $0.6$ equal to the diattenuation and purity $\frac12(1+0.6^{2})=0.68$. Contrast a pure retarder $\mathsf J=\operatorname{diag}(1,i)$: $\mathsf H=\mathrm I_2$, $\mathsf U=\mathsf J$, $D=0$, $\theta_{\mathrm{rat}}=\pi/2$.

## What the Article Does Not Claim

It does not derive the Jones calculus: the matrix action, Jones vector and Stokes parameters are standard classical optics, cited as such. It does not treat depolarization: a depolarizing element is not a single Jones matrix, and the polar decomposition of one matrix does not apply. It does not treat frequency dependence: the element is a matrix at one frequency, and birefringence and dichroism as functions of frequency, with their Kramers–Kronig relations, are not read here. It does not give a quantum interpretation: the light is a classical Maxwell field, and no photon, measurement postulate or quantisation is used. It does not claim every element splits into two physical plates: the split is a canonical factorisation of the matrix, not a blueprint of the device.

## Five-Sentence Summary

1. A Jones matrix is one biquaternion, with the star as adjoint and the norm as determinant, and the diattenuator, retarder and polarizer are its positive-Hermitian, $*$-unitary and rank-one cases.
2. The Cartan pair factors an invertible element uniquely into a positive Hermitian diattenuator and a $*$-unitary retarder, acting retarder first.
3. Diattenuation is the normalised transmission difference, equal to the hyperbolic tangent of a rapidity, and retardance is the phase difference, twice the rotor's exponent angle.
4. A polarizer is a rank-one idempotent on the zero-divisor cone, where the inverse fails and a generalized pair with a partial isometry takes over.
5. Diattenuation sets the purity of the prepared state, retardance is a fibre preserving it, and the worked example gives $D=0.6$ and purity $0.68$.

## One-Sentence Version

A Jones matrix is a biquaternion whose unique Cartan pair separates diattenuation — a positive Hermitian factor with $D=\tanh\theta_{\mathrm{rpd}}$ — from retardance — a $*$-unitary factor whose angle is twice the rotor's — and whose behaviour degenerates at the zero-divisor cone where a polarizer has no inverse and only a partial isometry.

## What This Simplification Omits

- The table of mathematical sources; the Mueller-matrix relation and the operator-to-state map; the notation table and further reading; the summary's itemised restatement.

Kept: the claim; the symbol list; the biquaternion identification and the three elementary cases; the Cartan pair, uniqueness, order and parameter count; diattenuation with $D$, the boost reading and the positivity boundary; retardance, the rotor and the mod-$2\pi$ caveat; polarizers, the generalized pair, monotone absorption and the singular limit; the purity and fibre readings; the worked example's numbers; every non-claim.
