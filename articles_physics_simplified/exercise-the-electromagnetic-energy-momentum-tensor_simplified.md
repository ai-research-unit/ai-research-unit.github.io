# __Exercise: The Electromagnetic Energy–Momentum Tensor (simplified)__

----> <a href="../articles_physics/exercise-the-electromagnetic-energy-momentum-tensor.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** No biquaternion can be the electromagnetic energy–momentum tensor, because a symmetric rank-two tensor in four dimensions has ten independent components and a biquaternion only eight real ones, so the tensor is the scalar part of a bilinear with a unit inserted on each side, $\Pi_{\imath\jmath}=\frac{\epsilon}{2}\operatorname{Sc}(\tilde F e_{\imath}\tilde F^*e_{\jmath})$.

**Symbols:** $\tilde F=i\vec E-c\vec B$ the field-strength biquaternion; $\vec E$, $\vec B$, $\vec H$ the electric, magnetic-induction and magnetic fields; $\epsilon$, $\mu$ the permittivity and permeability with $c^2\epsilon\mu=1$; $W=\frac12(\epsilon\vec E^2+\mu\vec H^2)$ the energy density; $\vec S=\vec E\times\vec H$ the Poynting vector; $\sigma_{\jmath\imath}=\epsilon E_{\jmath} E_{\imath}+\mu H_{\jmath} H_{\imath}-W\delta_{\jmath\imath}$ the Maxwell stress; $\tilde F^*$ the Hermitian conjugate; $x_{\imath}=(r_t^{\prime},r_x,r_y,r_z)$ the real chart with $Q_t=iq_t^{\prime}$; $f_{\jmath}$ the lower-index four-force density; $\nu_{\Phi,\imath}$ the wave four-vector.

## The Load-Bearing Ideas

### 1. The counting forces a bilinear

A symmetric rank-two tensor in four dimensions has ten independent components — the trace and nine traceless parts — while a biquaternion has four complex coefficients, that is eight real dimensions, so no single biquaternion can be $T_{\imath\jmath}$. The pair of directions is supplied by the four units read on the material coordinate: inserting $e_{\imath}$ and $e_{\jmath}$ into the Hermitian form $\tilde F(\cdot)\tilde F^*$ and taking the scalar part turns one biquaternion into a rank-two object, because each unit supplies one vector direction. The first index, the unit between the field and its conjugate, is the row; the second, the unit multiplied on the right, is the column.

### 2. The Hermitian form, and why the real form fails

With $\vec F=\tilde F$ a pure vector, $\tilde F^{\natural}=-\vec F$ and $\tilde F^*=-\vec F^*=i\vec E+c\vec B$; for two pure vectors $\vec F\vec G=-\vec F\cdot\vec G+\vec F\times\vec G$, so $\tilde F\tilde F^*=-\vec F\cdot\tilde F^*+\vec F\times\tilde F^*$. The dot product is $-(\vec E^2+c^2\vec B^2)=-2W/\epsilon$ and the cross product is $2ic\,\vec E\times\vec B=(2i/c\epsilon)\vec S$, using $\vec S=\vec E\times\vec B/\mu$ and $c^2\epsilon\mu=1$, so $\tilde F\tilde F^*=\frac{2W}{\epsilon}e_t+\frac{2i}{c\epsilon}\vec S$ — an element of the Hermitian subspace, real scalar part, purely imaginary vector part.

The form easily miswritten is the real one, $\tilde\Sigma_{\mathrm{re}}=W+\frac1c\vec S$, with real scalar and real vector parts: the two differ by a factor of $i$ on the Poynting part, $\frac{\epsilon}{2}\tilde F\tilde F^*=W+\frac{i}{c}\vec S$, and only one of them can be the object whose biquaternionic gradient is the power–force density. The test settles it: $\operatorname{Sc}(\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}})=-i\partial W/\partial r_t^{\prime}-\frac1c\operatorname{div}\vec S$, in which the time-derivative term carries an $i$ the divergence term does not, while the Poynting theorem is real, $\partial W/\partial r_t^{\prime}+\operatorname{div}\vec S+\vec J\cdot\vec E=0$. The witness is a free plane wave, $\vec E=E_0\cos(kz-\omega r_t^{\prime}/c)\vec u_x$ and $\vec H=(E_0/\mu c)\cos(kz-\omega r_t^{\prime}/c)\vec u_y$ with $k=\omega/c$, for which $W=\epsilon E_0^2\cos^2(kz-\omega r_t^{\prime}/c)$, $\vec S=cW\vec u_z$ and $\operatorname{Sc}(\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}})=\frac{1-i}{c}\partial W/\partial r_t^{\prime}$ — nonzero whenever $\cos\sin\neq0$; a conservation law that fails on a free plane wave is not a conservation law.

### 3. The components, ordered and symmetrised

The bilinear's components, with the first index the row and noting that a time slot carries one factor $i$ from $Q_t=iq_t^{\prime}$ while two time slots carry $i^2$:

| component | value | what it is |
| --- | --- | --- |
| $\Pi_{00}$ | $-W$ | minus the energy density |
| $\Pi_{0\jmath}$ | $\frac1cS_{\jmath}$ | energy flux |
| $\Pi_{\jmath0}$ | $-\frac1cS_{\jmath}$ | minus momentum density times $c$ |
| $\Pi_{\jmath\imath}$ | $-\sigma_{\jmath\imath}$ | minus the Maxwell stress |

The ordered object is not symmetric, and that is correct: $\Pi_{0\jmath}$ and $\Pi_{\jmath0}$ are built through different slots and come out with opposite signs. The symmetrised tensor is the same bilinear with its time column multiplied by $i^2=-1$, $T_{\imath 0}=-\Pi_{\imath 0}$ and $T_{\imath k}=\Pi_{\imath k}$, giving $T_{00}=W$, $T_{0j}=T_{j0}=\frac1cS_j$ and $T_{j\imath}=-\sigma_{j\imath}$, symmetric because $\sigma$ is. The identity that does the work is $\tilde F\vec e_{\jmath}\tilde F^*=\frac{2i}{c\epsilon}S_{\jmath} e_t+\frac{2}{\epsilon}\sigma_{\jmath k}\vec e_{\imath}$, obtained because $\vec e_{\jmath}\tilde F^*=-F^*_{\jmath}+\vec e_{\jmath}\times\tilde F^*$ and the scalar part reduces to $\frac{2}{\epsilon}(\epsilon E_{\jmath} E_{\imath}+\mu H_{\jmath} H_{\imath}-W\delta_{\jmath k})$.

### 4. Tracelessness, with a caution about the trace

The trace of the ordered object is the plain sum $\sum_{\imath}\Pi_{\imath\imath}=-W-\sum_{\imath\in\{x,y,z\}}\sigma_{\imath\imath}$; the Maxwell stress's trace is $\epsilon\vec E^2+\mu\vec H^2-3W=2W-3W=-W$, so the trace is $-W-(-W)=0$ identically, for every field configuration. The caution: the trace is $-T_{00}+\sum_{\imath\in\{x,y,z\}}T_{\imath\imath}$, not the flat sum, the minus being the $i^2$ in $Q_t=iq_t^{\prime}$ sitting on the time slot.

### 5. The conservation law

For a field with free charge density $\rho$ and current $\vec J$ satisfying Maxwell's equations and charge conservation, $\sum_{\imath}\partial\Pi_{\imath\jmath}/\partial x_{\imath}=-f_{\jmath}$ with the lower-index four-force density $f_0=-\frac1c\vec E\cdot\vec J$ and $f_{\imath}=(\rho\vec E+\vec J\times\vec B)_{\imath}$, whose upper time component is $+\frac1c\vec E\cdot\vec J$ — the sign being the square of the $i$ in $Q_t=iq_t^{\prime}$. The energy component is $\partial(-W)/\partial r_t^{\prime}+\partial(-\frac1cS_{\imath})/\partial x_{\imath}=-\left(\partial W/\partial r_t^{\prime}+\frac1c\operatorname{div}\vec S\right)=\frac1c\vec E\cdot\vec J=-f_0$, using the Poynting theorem $c\partial W/\partial r_t^{\prime}+\operatorname{div}\vec S=-\vec E\cdot\vec J$: the field loses energy to the work it does on the charges. The momentum component is $\frac1c\partial\vec S/\partial r_t^{\prime}-\vec\nabla_\Phi\cdot\boldsymbol\sigma=-(\rho\vec E+\vec J\times\vec B)$, so $\sum_{\imath}\partial\Pi_{\imath k}/\partial x_{\imath}=-f_{\imath}$. For a source-free field the divergence vanishes and energy and momentum are conserved.

### 6. The free plane wave is a null field

For the plane wave of the earlier problem the only surviving entries are $T_{00}=W$, $T_{03}=T_{30}=\frac1cS_z=W$ and $T_{33}=-\sigma_{33}=W$, since $\sigma_{33}=-W$ and $\sigma_{11}=\sigma_{22}=0$; so $T_{\imath\jmath}=W\begin{pmatrix}1&0&0&1\\0&0&0&0\\0&0&0&0\\1&0&0&1\end{pmatrix}=\frac{W}{(\omega/c)^2}2\pi\nu_{\Phi,\imath}2\pi\nu_{\Phi,\jmath}$ with $2\pi\nu_{\Phi,\imath}=(\omega/c,0,0,k)$ and $k=\omega/c$. The tensor is manifestly rank one: one nonzero eigenvalue $2W$, along the null direction $\vec\nu_\Phi$, annihilating every vector orthogonal to $k$, and its trace vanishes, $-T_{00}+T_{33}=-W+W=0$. The rank-one character is the energy–momentum expression of the vanishing biquaternion norm: a null field, $\langle\tilde F\rangle_\natural=0$, is $N$-degenerate, a zero divisor, and its energy–momentum tensor collapses to one direction — which is also the case on which the real form's conservation law fails and on which the Hermitian form and the constructed tensor both work.

## What the Article Does Not Claim

- It does not adopt the real four-component form.
- It does not settle the Abraham–Minkowski question.
- It does not extend tracelessness, symmetry or conservation to a non-commutative arena.
- It does not identify the source's classical trace anomaly with the corpus's conformal anomaly.

## Five-Sentence Summary

1. A biquaternion has eight real dimensions and the tensor has ten components, so each index must be supplied by a unit inserted into a bilinear.
2. The Hermitian form scaled by $\epsilon/2$ is $We_t+\frac{i}{c}\vec S$, and the real form differs by a factor of $i$ on the Poynting part and fails conservation on a free plane wave.
3. The bilinear gives $\Pi_{00}=-W$, $\Pi_{0\jmath}=\frac1cS_{\jmath}$, $\Pi_{\jmath0}=-\frac1cS_{\jmath}$ and $\Pi_{\jmath\imath}=-\sigma_{\jmath\imath}$, and multiplying the time column by $i^2$ makes it symmetric.
4. The tensor is traceless for every configuration, and its divergence is minus the four-force density, vanishing for a source-free field.
5. On a plane wave it is rank one, proportional to the outer product of the wave four-vector with itself, the energy–momentum expression of the field's vanishing norm.

## One-Sentence Version

The electromagnetic energy–momentum tensor is the scalar part of $\tilde Fe_{\imath}\tilde F^*e_{\jmath}$ scaled by $\epsilon/2$, an ordered object that must be symmetrised on its time column, traceless, conserved up to the four-force density, and rank one on a null plane wave.

## What This Simplification Omits

- The further problems, the matrix-formulation remark, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the ten-versus-eight counting and the row/column convention; the conjugate and both parts of $\tilde F\tilde F^*$ with the $2W/\epsilon$ and $2i/c\epsilon$ results; the real form, the $\epsilon/2$ comparison, the scalar-divergence display, the plane-wave witness and its non-zero result; the component table; the non-symmetry and its reason; the symmetrisation rule; the $\tilde F\vec e_{\jmath}\tilde F^*$ identity; the trace computation with $\sigma_{\imath\imath}=-W$ and the minus-on-time caution; both conservation components with the force-density vector and the source-free case; and the plane-wave matrix, the $2W$ eigenvalue and the zero-divisor reading.
