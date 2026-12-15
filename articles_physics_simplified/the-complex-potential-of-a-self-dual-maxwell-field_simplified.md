# __The Complex Potential of a Self-Dual Maxwell Field (simplified)__

**External charge convention.** This page records the algebrodynamical programme in the source's own Gaussian normalization, where its charge parameter is $q_{\mathrm{alg}}$ and the elementary charge is $1/4$. That parameter is not the corpus elementary charge $e$ with $e^{2}=\alpha_u=1/861.023$; the conversion is $e=4\sqrt{\alpha_u}\,q_{\mathrm{alg}}$, equivalently $q_{\mathrm{alg}}=e/(4\sqrt{\alpha_u})$. Do not identify $q_{\mathrm{alg}}$ with $e$ or with the signed charge $q=Qe$.


----> <a href="../articles_physics/the-complex-potential-of-a-self-dual-maxwell-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A complex four-potential $(\Pi,\vec C)$ produces a complex field whose homogeneous Maxwell equations reduce to the duality-purity condition $\vec E+i\vec H=0$, and that whole system collapses to one complex scalar $G$ obeying the wave equation, with the elementary charge fixed at $\tfrac14$ by a first-order constraint that the wave equation cannot see.

**Symbols:** $\Pi$ the complex scalar potential, $\vec C$ the complex vector potential; $\vec E=-\partial\vec C/\partial h_t-\vec\nabla_\Phi\Pi$ and $\vec H=\vec\nabla_\Phi\times\vec C$; $\vec N=\vec E+i\vec H$; $h_t$ the time coordinate; $u=t+z$, $v=t-z$, $w=x-iy$, $\bar w=x+iy$ the null coordinates with $z=(u-v)/2$; $C_u=\Pi+C_z$, $C_v=\Pi-C_z$, $C_w=C_x-iC_y$, $C_{\bar w}=C_x+iC_y$; $G$ the superpotential; $\Box_\Phi$ the d'Alembertian with $\Box_\Phi G=4(\partial^2G/\partial u\partial v-\partial^2G/\partial w\partial\bar w)$; $r=\sqrt{w\bar w+z^2}$; $q_{\mathrm{alg}}$ the charge parameter.

## The Load-Bearing Ideas

### 1. The complex potential, and duality purity

With complex $\Pi$ and $\vec C$ on complexified Minkowski space, $\vec E=-\partial\vec C/\partial h_t-\vec\nabla_\Phi\Pi$, $\vec H=\vec\nabla_\Phi\times\vec C$ and $\vec N=\vec E+i\vec H$, the homogeneous Maxwell equations are equivalent to the single complex vector equation $\partial\vec C/\partial h_t+\vec\nabla_\Phi\Pi-i\vec\nabla_\Phi\times\vec C=0$ — three complex conditions on four complex unknowns — and equivalent again to $\vec E+i\vec H=0$, the duality-purity condition. In the corpus's naming, where $\vec H$ is read as $\vec B$, $\vec E+i\vec H=0$ is the anti-self-dual sign, since the corpus calls $\vec E-ic\vec B=0$ self-dual. The system is invariant under an arbitrary smooth complex phase function, so one further condition may be imposed, the useful one being the complex Lorenz condition.

### 2. Null coordinates turn it into a matrix and then into two components

In the null coordinates $u=t+z$, $v=t-z$, $w=x-iy$, $\bar w=x+iy$, with $\partial/\partial u=\tfrac12(\partial/\partial h_t+\partial/\partial r_z)$ and its companions, the potential is the $2\times2$ matrix $C=\begin{pmatrix}C_u&C_w\\C_{\bar w}&C_v\end{pmatrix}$, and the Lorenz condition is the divergence $\partial C_u/\partial u+\partial C_v/\partial v+\partial C_w/\partial w+\partial C_{\bar w}/\partial\bar w=0$. The split is not $C_x=\operatorname{Re}C_{\bar w}$, $C_y=\operatorname{Im}C_{\bar w}$: the null combination is $C_{\bar w}=C_x+iC_y$ with a factor one, and the covariant $C_w=C_x-iC_y$ vanishes when $C_x=C_y$, so both Cartesian components are constrained together. Self-duality plus the Lorenz condition then admits a representative in which only $C_{\bar w}$ and $C_v$ survive, and the system reduces to the pair $\partial C_{\bar w}/\partial\bar w=\partial C_v/\partial u$ and $\partial C_{\bar w}/\partial v=\partial C_v/\partial w$ — the Weyl system of a massless two-spinor in these coordinates.

### 3. One scalar solves the pair

Put $C_{\bar w}=\partial G/\partial u$ and $C_v=\partial G/\partial\bar w$: the first equation then holds identically, being the equality of mixed partials $\partial^2G/\partial\bar w\partial u=\partial^2G/\partial u\partial\bar w$, and the second is the wave equation itself, $\partial^2G/\partial v\partial u=\partial^2G/\partial w\partial\bar w$, that is $\Box_\Phi G=0$. So the pair is not a differential system to be solved: one equation is an identity on any $G$ and the other is the wave equation, and every solution of the reduced system comes from differentiating one complex solution of the wave equation. The field strengths are the second derivatives of that same scalar: $E_3=-\partial^2G/\partial u\partial\bar w$, $E_+:=E_1+iE_2=\partial^2G/\partial u^2$ and $E_-:=E_1-iE_2=-\partial^2G/\partial\bar w^2$, the symmetric triple $(E_+,E_3,E_-)$ being the spinor of the field strength.

### 4. The Coulomb case, and a printed factor that is wrong

Taking $G=\bar w/(z+r)$ with $r=\sqrt{w\bar w+z^2}=\sqrt{r_x^2+r_y^2+r_z^2}$ — the stereographic projection $S^2\to\mathbb{C}$ from one pole, which satisfies both $\Box_\Phi G=0$ and the eikonal — gives $C_{\bar w}=-\bar w/(2r(r_z+r))$ and $C_v=1/(2r)$, and the field $\vec E=-i\vec H=\frac14\vec r/r^3$, with $E_3=z/(4r^3)$, $E_+=\bar w/(4r^3)$ and $E_-=w/(4r^3)$: the Coulomb field of a charge $\tfrac14$, $\vec H$ purely imaginary and $\vec E$ purely real, so the real part is the ordinary Coulomb field and the imaginary part the dual field of a magnetic monopole of the same modulus. The source prints $G=4q_{\mathrm{alg}}\bar w/(z+r)$ together with $C_{\bar w}=-2q_{\mathrm{alg}}\bar w/(z+r)$, and differentiating its own $G$ gives $-2q_{\mathrm{alg}}\bar w/(r(r_z+r))$, so the printed $C_{\bar w}$ is missing a factor $1/r$. This is not cosmetic: with the corrected component the reduced system holds to order $10^{-11}$ at the test point, while with the printed one its two equations fail there by $2.4\times10^{-2}$ and $2.7\times10^{-1}$.

### 5. A complex duality-pure field carries no energy, and that is not a contradiction

Imposing $\vec H=i\vec E$ kills every bilinear combination, the invariant and the stress alike: $E_jE_j+H_jH_j=E_jE_j-E_jE_j=0$, $\vec E\times\vec H=i\vec E\times\vec E=0$, and every entry of the bilinear stress $E_jE_{\imath}+H_jH_{\imath}=0$, vanishing component by component rather than only in trace — checked at the Coulomb solution and at a generic complex self-dual field to $5.5\times10^{-17}$.

| object | built with | at a duality-pure complex field |
| --- | --- | --- |
| bilinear | no conjugation | vanishes identically |
| sesquilinear | Hermitian conjugation | the energy of the real field |

The corpus's energy–momentum tensor is the sesquilinear one, $\Pi_{\imath\jmath}=\tfrac12\operatorname{Sc}(\tilde F\mathcal E_{\imath}\tilde F^*\mathcal E_{\jmath})$, built from the Hermitian form, so it is the energy of a real field; the vanishing bilinear is the statement that a duality-pure complex field has no energy of its own. Energy returns when the complex field is split into real and imaginary parts, the corpus's material–informational division: $\vec E=\vec E_r+i\vec E_i$ and $\vec H=\vec H_r+i\vec H_i$ give $\frac12(\epsilon|\vec E|^2+\mu|\vec H|^2)=\frac12(\epsilon|\vec E_r|^2+\mu|\vec H_r|^2)+\frac12(\epsilon|\vec E_i|^2+\mu|\vec H_i|^2)$, each part a real Maxwell field obeying the ordinary conservation laws — at the Coulomb solution $0.182+0.182=0.364$ in the units of the article.

### 6. The elementary charge is the unique normalisation

The Coulomb scalar is the first member of the family $G_{q_{\mathrm{alg}}}=q_{\mathrm{alg}}\bar w/(z+r)$, with charge $q_{\mathrm{alg}}/4$, and the wave equation does not fix $q_{\mathrm{alg}}$: $\Box_\Phi G=0$ is linear and the eikonal is quadratic in derivatives, so both are satisfied for every $q_{\mathrm{alg}}$. What fixes it is the pair of first-order constraints $\partial G/\partial w=G\,\partial G/\partial u$ and $\partial G/\partial v=G\,\partial G/\partial\bar w$ — the conditions that make $G$ come from the programme's generating function, i.e. from the Kerr equation — which are linear on the left and quadratic on the right, so a rescaling $G\mapsto q_{\mathrm{alg}}G$ multiplies the two sides by different powers. Explicitly, $\partial G_{q_{\mathrm{alg}}}/\partial w=-q_{\mathrm{alg}}\bar w^2/(2r(r_z+r)^2)$ while $G_{q_{\mathrm{alg}}}\partial G_{q_{\mathrm{alg}}}/\partial u=-q_{\mathrm{alg}}^2\bar w^2/(2r(r_z+r)^2)$, so the first constraint is $q_{\mathrm{alg}}=q_{\mathrm{alg}}^2$, and the second gives the same with $\partial G_{q_{\mathrm{alg}}}/\partial v=q_{\mathrm{alg}}\bar w/(2r(r_z+r))$ and $G_{q_{\mathrm{alg}}}\partial G_{q_{\mathrm{alg}}}/\partial\bar w=q_{\mathrm{alg}}^2\bar w/(2r(r_z+r))$. Hence $q_{\mathrm{alg}}=1$ and $|q_{\mathrm{alg}}|=\tfrac14$: the elementary charge is the unique normalisation at which the two sides of a first-order condition have the same degree, while the scale-invariant eikonal and wave equation allow a continuum.

### 7. The reduced system is strictly weaker than self-duality

The reduced pair is implied by self-duality in the two-component representative, and it is strictly weaker: the plane-wave superpotential $G=\exp i(2\pi\vec\nu_\Phi\cdot\vec r-\omega h_t)$ with $\omega^2=2\pi\vec\nu_\Phi\cdot2\pi\vec\nu_\Phi$ satisfies the pair exactly, being $\Box_\Phi G=0$ together with an identity, yet the potential built from it does not satisfy duality purity, and the failure is of the order of the field itself — checked at five wave vectors, $|\vec E+i\vec H|$ is between $1.1$ and $1.3$ times $|\vec E|$, and $|\vec E-i\vec H|$ between $0.86$ and $0.96$ times it. This is the linear face of induced nonlinearity: the linear equations of the potential admit far more solutions than the self-dual fields, and what restricts them is a nonlinear condition on the generating function, imposed not for convenience but as the definition of the admissible class.

## What the Article Does Not Claim

- It does not identify the source's bilinear with the corpus's sesquilinear energy density.
- It does not make the reduced system equivalent to self-duality.
- It does not contradict the corpus's energy–momentum tensor.

## Five-Sentence Summary

1. A complex potential produces a complex field, and the homogeneous Maxwell equations are exactly the duality-purity condition $\vec E+i\vec H=0$, three complex conditions on four complex unknowns.
2. In null coordinates the potential is a $2\times2$ matrix, and in the two-component representative the system reduces to a Weyl pair solved by one scalar $G$ whose only real content is $\Box_\Phi G=0$.
3. The field is the triple of second derivatives of $G$, and $G=\bar w/(z+r)$ gives the Coulomb field of a charge $\tfrac14$, with a factor $1/r$ missing from the source's printed potential.
4. A duality-pure complex field has vanishing bilinear invariants, so it carries no energy of its own; energy returns on splitting into real and imaginary parts, $0.182+0.182=0.364$.
5. The wave equation allows every $q_{\mathrm{alg}}$, but the first-order constraints force $q_{\mathrm{alg}}=q_{\mathrm{alg}}^2$, hence $|q_{\mathrm{alg}}|=\tfrac14$, and the reduced pair alone is weaker than self-duality, as a plane wave shows.

## One-Sentence Version

A self-dual complex Maxwell field is one scalar $G$ obeying the wave equation, whose Coulomb member has charge $\tfrac14$ because the first-order constraint on $G$ is linear on one side and quadratic on the other.

## What This Simplification Omits

- The summary, the notation table, the further reading, and the detailed conventions about the source's raised-index and opposite-sign choices.

Kept: the claim; the symbol list; the field definitions, the single equation, the counting, the anti-self-dual naming and the gauge remark; the null coordinates, the matrix, the $C_{\bar w}$ factor-one caution, the representative and the Weyl pair; the superpotential substitution with the identity and the wave equation and the second-derivative triple; the Coulomb solution with the charge $\tfrac14$ and imaginary $\vec H$; the printed-factor defect with $10^{-11}$, $2.4\times10^{-2}$ and $2.7\times10^{-1}$; the vanishing bilinear with $5.5\times10^{-17}$, the two-row table, and the $0.182+0.182=0.364$ split; the $q_{\mathrm{alg}}=q_{\mathrm{alg}}^2$ argument with both constraints written out; and the plane-wave counterexample with $1.1$–$1.3$ and $0.86$–$0.96$ and the induced-nonlinearity reading.
