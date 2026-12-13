# __The Schrödinger Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-schrodinger-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The biquaternionic Schrödinger equation is $i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi$, with $\Xi$ a complex number at each point, $\Delta_\Phi=\sum_{k}\partial^2_{r_k}$ and $V$ real. The field is a scalar in the centre, the operator is real and therefore central, and the two sector labels of the framework classify the operator and not the field.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ the biquaternions; $e_t=1$, $\vec e_x,\vec e_y,\vec e_z$ the quaternion units with $\vec e_{\imath}^{2}=-e_t$; $i$ the central scalar imaginary; $\mathbb B_C$ the centre; $\mathbb B_\Psi$ the Hermitian sector and $\mathbb B_\Phi$ the anti-Hermitian one; $\Xi$ the field, central, with $\mathrm{Sc}\,\Xi=\Xi$; $m$ the mass and $V$ the potential; $\hbar=1/(2\pi)$; $\mathrm{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The field is one complex number, not one element

The case of a glyph carries the coefficient and the tilde the vector part, and a field that stays in the centre carries no vector part and so takes no tilde. The spin-zero field has one amplitude and one phase at each point: $\Xi\in\mathbb B_C=\operatorname{span}_{\mathbb R}\{e_t,ie_t\}$, of complex dimension one. Nothing stands behind it, and the polar form $\Xi=\varrho e^{i\theta}$ is undefined only at $\Xi=0$, a point and not the zero-divisor cone of the element-valued writing.

### 2. The operator is real, and that is forced

A Hermitian element $\tilde H=E e_t+i\vec w$, with $\vec w$ real and nonzero, sends a central field out of the centre: $(E e_t+i\vec w)\Xi=E\Xi e_t+i\Xi\vec w$, whose vector part is nonzero whenever the field is. So a spin-zero Hamiltonian is either a real number, giving a pure phase $e^{-2\pi iEr'_t}$, or the real differential operator of the claim. It lies in the centre, hence in $\mathbb B_\Psi$. The old closure argument for the carrier $\mathbb B$ does not apply: the field is not multiplied by every Hermitian element, because a scalar Hamiltonian is real.

### 3. Two writings, and the sector belongs to the operator

Dividing by the central unit $i$ gives $\partial_{r'_t}\Xi=-i\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi$. The real operator is Hermitian and in $\mathbb B_\Psi$; its product with $-i$ is anti-Hermitian and in $\mathbb B_\Phi$. The first writing names the observable, the second the generator, and the division costs nothing because $i$ is central and the factor $\frac{1}{2\pi}$ is a change of unit. The parenthesis is $2\pi$ times the energy: on a plane wave, $\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi=2\pi E\Xi$ with $E=\frac{k^{2}}{8\pi^{2}m}+V$.

### 4. The unit is the central root, and it is forced

If $Z_{\mathrm{nc}}\partial_{r'_t}\Xi$ is central for a nonvanishing central field, the vector part of the product is $(\partial_{r'_t}\Xi)\vec Z$, so $\vec Z=0$. Among the roots of $-e_t$ only $\pm i$ commute with the field. The non-central roots are the axes of rotors, and they act on fields that carry a vector part; each is $\vec u^{2}=-e_t$ with $\vec u$ anti-Hermitian.

| object | where it lives | central | role |
| --- | --- | --- | --- |
| $i$ | $\mathbb B_C$ | yes | the $i$ of the equation; a phase |
| $\vec e_{\imath}$ | the real quaternion part | no | rotation generators |
| $\vec u$ | unit sphere of that part | no | rotor axes, for a two-component field |

### 5. The rotor, the density, and what collapses

The element-valued solution $Q(r'_t)=\exp(-2\pi i(E e_t+i\vec w)r'_t)=e^{-2\pi iEr'_t}(\cos\theta\,e_t+\sin\theta\,\vec u)$ with $\theta=2\pi\lvert\vec w\rvert r'_t$ is $*$-unitary and is not a scalar: it turns a field that carries a vector part, and the two-component articles are where it belongs. For a scalar field the density is $\rho=\lvert\Xi\rvert^{2}$, the current is $\vec j=\frac{1}{4\pi mi}(\Xi^{\star}\vec\nabla_\Phi\Xi-\Xi\vec\nabla_\Phi\Xi^{\star})=\frac{\hbar}{2mi}(\Xi^{\star}\vec\nabla_\Phi\Xi-\Xi\vec\nabla_\Phi\Xi^{\star})$, and $\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec j=0$. The bilinear state $\Xi\Xi^{\star}/\mathrm{Sc}(\Xi\Xi^{\star})$ collapses to $e_t$, so the von Neumann equation becomes an identity: a scalar state has no spin density matrix to carry, and that is a statement about the field and not a defect of the writing.

**What the algebra adds.** Not a term: the equation is one complex equation on one complex number. It adds the sector of the operator, the location of the spin-zero carrier, and the boundary of the case, since the roots of $-e_t$ other than $\pm i$ are exactly what needs an axis.
