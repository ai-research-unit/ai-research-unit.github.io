# __Exercise: Duality Rotation and the Riemann–Silberstein Vector (simplified)__

----> <a href="../articles_physics/exercise-duality-rotation-and-the-riemann-silberstein-vector.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Electric–magnetic duality is exactly the phase rotation $\vec N\mapsto e^{-i\theta_{\mathrm{dua}}}\vec N$ of the Riemann–Silberstein vector, hence $\tilde F\mapsto e^{-i\theta_{\mathrm{dua}}}\tilde F$ and $\langle\tilde F\rangle_\natural\mapsto e^{-2i\theta_{\mathrm{dua}}}\langle\tilde F\rangle_\natural$, an internal $\mathrm{U}(1)$ symmetry of the source-free equations that leaves the energy density and the Poynting vector untouched.

**Symbols:** $\tilde F=\vec F=i\vec E-c\vec B$ the field strength; $\vec B=\mu\vec H$; $c=1/\sqrt{\epsilon\mu}$; $\vec N=\vec E+ic\vec B$ with $\tilde F=i\vec N$; $I_1=\vec E^2-c^2\vec B^2$, $I_2=\vec E\cdot\vec B$; $\langle\tilde F\rangle_\natural$ the biquaternion norm; $W=\frac12(\epsilon\vec E^2+\mu\vec H^2)$, $\vec S=\vec E\times\vec H$; $\theta_{\mathrm{dua}}$ the real duality angle; $\tilde U$ a unit-norm biquaternion rotor; $\theta_{\mathrm{rpd}}$ the rapidity; $\tilde J_\Phi=ic\rho e_t+\vec J$; $Z=\sqrt{\mu/\epsilon}=1/(c\epsilon)$.

## The Load-Bearing Ideas

### 1. The real rotation of the pair is a phase on the complex vector

For a real angle $\theta_{\mathrm{dua}}$, $\vec E\mapsto\vec E\cos\theta_{\mathrm{dua}}+c\vec B\sin\theta_{\mathrm{dua}}$ and $\vec B\mapsto\vec B\cos\theta_{\mathrm{dua}}-\frac1c\vec E\sin\theta_{\mathrm{dua}}$, which rotates the pair $(\vec E,c\vec B)$ by $-\theta_{\mathrm{dua}}$ with matrix $\begin{pmatrix}\cos&\sin\\-\sin&\cos\end{pmatrix}$, determinant $\cos^2+\sin^2=1$, hence orthogonal. The case $\theta_{\mathrm{dua}}=\pi/2$ is the classical electric–magnetic duality, $\vec E\mapsto c\vec B$ and $\vec B\mapsto-\frac1c\vec E$. Substituting into $\vec N=\vec E+ic\vec B$ gives $\vec N_{\mathrm D}=(\cos\theta_{\mathrm{dua}}-i\sin\theta_{\mathrm{dua}})(\vec E+ic\vec B)=e^{-i\theta_{\mathrm{dua}}}\vec N$, the phase being the central scalar $i$ of the algebra — the same $i$ that appears in $ir_t^{\prime}$ and commutes with the quaternion units — and therefore $\tilde F_{\mathrm D}=e^{-i\theta_{\mathrm{dua}}}\tilde F$, which also follows directly from the two real fields without the abbreviation. For real fields and real angle the transformed fields are real and of the same form, so the rotation maps the physical subspace to itself.

### 2. Duality rotates the invariants and fixes the energy

$\vec N\cdot\vec N=\vec E^2-c^2\vec B^2+2ic\,\vec E\cdot\vec B=I_1+2icI_2$, so under the phase the bilinear acquires $e^{-2i\theta_{\mathrm{dua}}}$ and the pair rotates by the doubled angle: $I_{1,\mathrm D}=I_1\cos2\theta_{\mathrm{dua}}+2cI_2\sin2\theta_{\mathrm{dua}}$ and $2cI_{2,\mathrm D}=2cI_2\cos2\theta_{\mathrm{dua}}-I_1\sin2\theta_{\mathrm{dua}}$. Hence $I_{1,\mathrm D}^2+4c^2I_{2,\mathrm D}^2=I_1^2+4c^2I_2^2=|\vec N\cdot\vec N|^2=|\langle\tilde F\rangle_\natural|^2$: each of $I_1$ and $I_2$ is separately Lorentz invariant, but duality mixes them, and only this combination is invariant under both. The norm follows the same rule, $\langle\tilde F\rangle_\natural\mapsto e^{-2i\theta_{\mathrm{dua}}}\langle\tilde F\rangle_\natural$, because the central scalar is fixed by quaternion conjugation. The Hermitian form is invariant outright: $\tilde F\tilde F^*\mapsto(e^{-i\theta_{\mathrm{dua}}}\tilde F)(e^{-i\theta_{\mathrm{dua}}}\tilde F)^\dagger=e^{-i\theta_{\mathrm{dua}}}\tilde F\tilde F^*e^{i\theta_{\mathrm{dua}}}=\tilde F\tilde F^*$, so $W$ and $\vec S$ are unchanged — confirmed directly by $\vec E_{\mathrm D}^2+c^2\vec B_{\mathrm D}^2=\vec E^2+c^2\vec B^2$ and $\vec E_{\mathrm D}\times\vec B_{\mathrm D}=\vec E\times\vec B$. Duality rotates the field into a different electric–magnetic split but changes neither its energy density nor its energy flow.

### 3. Worked cases: a generic field and a null wave

With $\vec E=(3,0,0)$, $\vec B=(0,4,0)$ and $\theta_{\mathrm{dua}}=\pi/4$: $I_1=9-16=-7$ and $I_2=0$; the rotated fields are $\vec E_{\mathrm D}=(3/\sqrt2,\,4/\sqrt2,\,0)$ and $\vec B_{\mathrm D}=(-3/\sqrt2,\,4/\sqrt2,\,0)$, for which $I_{1,\mathrm D}=25/2-25/2=0$ and $I_{2,\mathrm D}=-9/2+16/2=7/2$. For the plane wave $\vec E=E_0\cos(kz-\omega r_t^{\prime}/c)\vec u_x$, $\vec B=(E_0/c)\cos(kz-\omega r_t^{\prime}/c)\vec u_y$ with $k=\omega/c$, both invariants vanish, the pair is the zero pair that any rotation fixes, and the duality rotation merely rotates the direction of linear polarization while $W$ and $\vec S=cW\vec u_z$ stay the same.

### 4. Why it is a symmetry, and of what

The source-free equations are preserved term by term, since $\operatorname{rot}\vec E_{\mathrm D}=-c\,\partial\vec B_{\mathrm D}/\partial r_t^{\prime}$ and $\operatorname{rot}\vec B_{\mathrm D}=c^{-1}\partial\vec E_{\mathrm D}/\partial r_t^{\prime}$ follow from the same equations, and the divergences are preserved because the rotation is orthogonal and $\operatorname{div}$ is linear. In biquaternion form the statement is one line, $\tilde\nabla_\Phi(e^{-i\theta_{\mathrm{dua}}}\tilde F)=e^{-i\theta_{\mathrm{dua}}}\tilde\nabla_\Phi\tilde F=0$, because the phase is a constant central scalar commuting with the gradient — so duality is an internal $\mathrm{U}(1)$ symmetry generated by the scalar imaginary $i$, not a spacetime symmetry, and it cannot be absorbed into a Lorentz transformation, which preserves $\langle\tilde F\rangle_\natural$ while duality multiplies it. The medium does not restrict this: the factor $c$ in the rotation is the same as rescaling the magnetic field by the medium, so the statement is not vacuum-only. With sources, $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, the transformed field solves the equation only if the current transforms as $\tilde J_\Phi\mapsto e^{-i\theta_{\mathrm{dua}}}\tilde J_\Phi$, since $Z$ is a real scalar carrying no phase; for $\theta_{\mathrm{dua}}\neq0$ the transformed current is not a real electric current, so with only electric sources duality is not a symmetry, and it becomes one only when magnetic sources are admitted alongside.

### 5. Two conjugates, and a notation defect

$\vec N^*=\vec E-ic\vec B$ transforms with the opposite phase, $\vec N_{\mathrm D}^*=e^{+i\theta_{\mathrm{dua}}}\vec N^*$, while the quaternion conjugate of a pure vector is $\vec N^{\natural}=-\vec N$ and transforms with the same phase, $\vec N_{\mathrm D}^{\natural}=e^{-i\theta_{\mathrm{dua}}}\vec N^{\natural}$. The parent's display $\vec N\mapsto e^{-i\theta_{\mathrm{dua}}}\vec N$, $\vec N^*\mapsto e^{+i\theta_{\mathrm{dua}}}\vec N^*$ uses the star, and reading the second line as a statement about $\vec N^{\natural}$ is what produces the apparent contradiction. And $\vec N$ is not half of a pair of independent objects: a complex three-vector has three complex components, that is six real components, exactly the six real components of $(\vec E,c\vec B)$, so no information is lost and no second vector is needed.

### 6. The Lorentz action: a real gap in the parent

For a pure spatial rotation the rotor is a real quaternion $\tilde U=\cos(\theta_{\mathrm{dua}}/2)+\sin(\theta_{\mathrm{dua}}/2)\vec u$ with $\tilde U^*=\tilde U^{-1}$, and the natural candidate $\tilde F\mapsto\tilde U\tilde F\tilde U^*$ reproduces the rotated field, $\tilde U\vec e_x\tilde U^*=\cos\theta_{\mathrm{dua}}\vec e_x+\sin\theta_{\mathrm{dua}}\vec e_y$. On a pure boost along $\vec e_z$ with Hermitian rotor $\tilde U=\cosh(\theta_{\mathrm{rpd}}/2)+i\sinh(\theta_{\mathrm{rpd}}/2)\vec e_z$, where $\tanh\theta_{\mathrm{rpd}}=v_b/c$, the candidate fails: it gives $\tilde U\tilde F\tilde U^*=iE_0\vec e_x$, leaving the transverse electric field unchanged with no $\cosh\theta_{\mathrm{rpd}}$ enhancement and no induced magnetic field, and on $\vec e_z$ it does not even preserve the pure-vector subspace, producing $\cosh\theta_{\mathrm{rpd}}\vec e_z-i\sinh\theta_{\mathrm{rpd}}$ with a scalar part. The ordering that works on the boost is $\tilde F\mapsto\tilde U^{\natural}\tilde F\tilde U=\tilde U^{-1}\tilde F\tilde U$, since $\tilde U^{\natural}\vec e_x\tilde U=\cosh\theta_{\mathrm{rpd}}\vec e_x-i\sinh\theta_{\mathrm{rpd}}\vec e_y$ and $\tilde U^{\natural}\vec e_y\tilde U=\cosh\theta_{\mathrm{rpd}}\vec e_y+i\sinh\theta_{\mathrm{rpd}}\vec e_x$, giving $\tilde F_{\mathrm D}=i\cosh\theta_{\mathrm{rpd}}E_0\vec e_x+\sinh\theta_{\mathrm{rpd}}E_0\vec e_y$.

| case | ordering that reproduces the field | result |
| --- | --- | --- |
| pure rotation | $\tilde U\tilde F\tilde U^*$ | works |
| pure boost | $\tilde U^{\natural}\tilde F\tilde U$ | works |
| both orderings, one boost | $\tilde U\tilde F\tilde U^*$ | fails, no $\cosh$ factor, spurious scalar |

The two cases require different orderings, so no single one of these adjoint actions is the general Lorentz law of $\tilde F$ — that is the gap the parent leaves open.

## What the Article Does Not Claim

- It does not present duality as a Lorentz transformation.
- It does not make duality a symmetry with electric sources alone.
- It does not supply a biquaternion Lorentz transformation law for the field strength.
- It does not verify the parent's claim that the self-dual and anti-self-dual pieces transform independently.

## Five-Sentence Summary

1. The duality rotation of the real fields rotates $(\vec E,c\vec B)$ orthogonally and is exactly a phase on $\vec N$, hence on $\tilde F$.
2. It rotates $(I_1,2cI_2)$ by the doubled angle and preserves $I_1^2+4c^2I_2^2$, while $\tilde F\tilde F^*$, and with it $W$ and $\vec S$, is invariant outright.
3. A worked field with $I_1=-7$ becomes one with $I_1=0$ and $I_2=7/2$, and a null plane wave keeps both invariants zero while its polarization rotates.
4. Duality is a symmetry of the source-free equations because a constant central phase commutes with the gradient, and with sources it requires the current to carry the same phase.
5. The star and quaternion conjugates carry opposite and equal phases respectively, and the natural biquaternion Lorentz action works on rotations but must be reordered for boosts.

## One-Sentence Version

Duality is the central phase rotation $e^{-i\theta_{\mathrm{dua}}}$ on the field strength — an internal $\mathrm{U}(1)$ of the source-free equations that mixes the two invariants while preserving their combination and leaves the energy density and Poynting vector invariant.

## What This Simplification Omits

- The further problems, the summary, the notation table and the further reading, along with the elementary-substitution-symmetry remark and the full term-by-term verification of each Maxwell equation.

Kept: the claim; the symbol list; the rotation matrix and its orthogonality, the $\pi/2$ case, the phase derivation with the centrality remark, the direct recomputation and the real-subspace statement; the $\vec N\cdot\vec N$ expansion, both rotated invariants, the conserved combination, the norm rule, the Hermitian-form invariance and its direct confirmation; the $(3,0,0)$/$(0,4,0)$/$\pi/4$ numbers with $-7$, $0$ and $7/2$; the null-wave polarization remark; the symmetry argument in components and in biquaternion form, the internal-versus-spacetime contrast, the medium remark and the sourced-current condition; the two conjugates, the notation defect and the six-real-components count; and the rotation-versus-boost orderings with the $\cosh$ and $\sinh$ results and the gap statement.
