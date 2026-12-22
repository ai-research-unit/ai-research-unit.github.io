# __The Complete Action of the Standard Model: The Integral of the Density (simplified)__

----> <a href="../articles_physics/the-complete-action-of-the-standard-model-the-integral-of-the-density.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The action is the five-block density integrated over the four coordinates of the material four-position in Original Planck Units,

$$
S\equiv\int d^{4}r_{\Phi}\;\mathcal{L},\qquad [S]=1,\qquad \frac{1}{2\pi}\text{ when a }2\pi\text{ is explicit}.
$$

The integral is linear, so it distributes over the five blocks: the action is the sum of five block actions. No block is added, removed or reweighted, and the only thing that changes is the dimension.

The scope is the same as the density article's: this is $S_{\mathrm{SM}}$, the integral of the dimension-four truncation, the leading term of the SMEFT action and not the whole of it. The tower above dimension four adds integrals of higher-dimension operators, changes the value of $S$ and leaves its dimension alone.

## The Load-Bearing Ideas

### 1. The five block actions

$$
S_{\mathrm{SM}}=S_{1}+S_{1/2}+S_{0}+S_{1/2\otimes0}+S_{1,\mathrm{top}},
\qquad
S_{i}=\int_{\Omega}d^{4}r_{\Phi}\;\mathcal L_{i},
$$
with the compact integrand of the density article:

$$
\begin{aligned}
\mathcal L_{1}&=-\tfrac14\sum_a\sum_{\imath\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath},\\
\mathcal L_{1/2}&=\sum_f\sum_{\imath}\bar\psi_f\,\mathbf D\psi_f,\\
\mathcal L_{0}&=\sum_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}&=
-\sum_{u,d,e}\left(y_u\bar Q_L\tilde H u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)+\mathrm{h.c.},\\
\mathcal L_{1,\mathrm{top}}&=\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
\end{aligned}
$$

The five blocks are the density's own — the strong and electroweak contributions regrouped by spin — and the integral puts one sign in front of each and changes nothing inside them.

| Block | Integrand | Integral |
|---|---|---|
| $\mathcal L_{1}$ | gauge kinetic and the six gauge self-interactions | $S_{1}$ |
| $\mathcal L_{1/2}$ | fermion kinetic with gauge interactions inside $D_{\imath}$ | $S_{1/2}$ |
| $\mathcal L_{0}$ | Higgs kinetic, vector masses and potential | $S_{0}$ |
| $\mathcal L_{1/2\otimes0}$ | the chiral Yukawa couplings | $S_{1/2\otimes0}$ |
| $\mathcal L_{1,\mathrm{top}}$ | the $\theta_{\mathrm{QCD}}$ density | $S_{1,\mathrm{top}}$ |

### 2. The measure and the dimension

The measure is four lengths: $d^{4}r_\Phi=dr'_t\,dr_x\,dr_y\,dr_z$, the product of the four coordinates of the material four-position, each a length. The older writing $d^{4}x=dt\,d^{3}x=dr'_t\,d^{3}r=d^{4}r_\Phi$ shows that the two displays are the same number.

The dimension is a four-volume:

$$
[d^{4}r_\Phi]=L^{4},
$$

and the density is an energy per volume, $[\mathcal{L}]=ML^{-1}T^{-2}$, so

$$
[S]=[\mathcal{L}][d^{4}r_\Phi]=ML^{-1}T^{-2}\cdot L^{4}=ML^{3}T^{-2},
$$

an action times a speed, and the speed is one, so this is the dimension of an action and the pure number $1$. The measure is $L^{4}$, a four-volume, and it meets the density as the four-volume did; no conversion stands between them, because the temporal coordinate is a length already.

Units are honest: the action is a pure number, the constant of action is $1$, and it is written $\frac{1}{2\pi}$ when a factor of $2\pi$ is explicit, never given a private name.

### 3. What the integral adds, and what it does not

A functional rather than a function: $\mathcal{L}(r)$ depends on the fields and their first derivatives at one point, while $S$ depends on the field configuration over the whole region, so two configurations agreeing at a point and differing elsewhere have the same density there and different actions.

A variational principle: the equations of motion are the stationarity conditions of $S$ under variations vanishing on the boundary,

$$
\frac{\delta S}{\delta\tilde{\Xi}(r)}=\frac{\partial\mathcal{L}}{\partial\tilde{\Xi}}-\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial r_{\imath}}\frac{\partial\mathcal{L}}{\partial\bigl(\partial\tilde{\Xi}/\partial r_{\imath}\bigr)}=0,
$$

so only the action states what is held fixed at the boundary and why the boundary term may be dropped.

A coupling to the phase: the action is what the path integral exponentiates, and $2\pi S$ must be an angle. A global object with boundary data: two Lagrangians differing by a total derivative give the same equations of motion and different actions on a region with a boundary.

What the integral does not add: no parameter, because it is linear and carries no coefficient; no vertex, because the vertices sit inside the curvatures and the covariant derivatives; no field, because the measure integrates the fields the density is built from; and no block, because the only local term integrating to something with no density counterpart is a total derivative.

### 4. Boundary terms and the parameter outside the blocks

A total derivative integrates to a surface term,

$$
\int_\Omega d^{4}r_\Phi\sum_{\imath}\varepsilon_{\imath}\frac{\partial V_{\imath}}{\partial r_{\imath}}=\oint_{\partial\Omega}\sum_{\imath}\varepsilon_{\imath}\,d\Sigma_{\imath} V_{\imath},
$$

so such a term contributes nothing to the equations of motion in the interior and a boundary term to the action. The density is truncated at dimension four and counts no total derivative as a separate block.

The vacuum angle multiplies the topological density, which is a total derivative. It is absent as a separate local term and present as a parameter. Its integral need not vanish: on a finite-action configuration

$$
\int_{\Omega}d^{4}r_{\Phi}\;\frac{g_s^{2}}{32\pi^{2}}\sum\varepsilon\varepsilon G\tilde G=\frac{1}{2\pi}\,n,
\qquad
S_\theta=\frac{1}{2\pi}\,\theta_{\mathrm{QCD}}\,n,
$$

so the phase is $e^{i\theta_{\mathrm{QCD}}n}$ and the parameter is an angle. Only the action knows that it is periodic.

### 5. The truncation and the tower

$S_{\mathrm{SM}}$ is the leading term of an effective action,

$$
S_{\mathrm{SMEFT}}=\int d^{4}r_\Phi\Bigl[\mathcal{L}_{\mathrm{SM}}^{(4)}+\sum_{d\ge5}\sum_i\frac{C_i}{\Lambda^{d-4}}\,\mathcal{O}_i^{(d)}\Bigr],
$$

with $\Lambda$ the scale of the tower: an operator $\mathcal{O}_i^{(d)}$ has mass dimension $d$ and its coefficient has dimension $4-d$, so the product carries four powers like every term of the truncation — the tower changes the value of $S$, not its dimension.

The loop expansion is an expansion in the constant of action, $\Gamma=S+\frac{1}{2\pi}\Gamma_1+\left(\frac{1}{2\pi}\right)^2\Gamma_2+\cdots$ with $\Gamma_1$ dimensionless, so every term carries the dimension of the action. The dimension of the action is therefore the expansion parameter of the quantum theory, the classical action being its zeroth term.

### 6. What the integral does not change

| Block | In the density | In the action | Why the block is the same |
|---|---|---|---|
| $\mathcal L_{1}$ | gauge kinetic and the six self-interactions | $S_{1}$ | the curvature terms are integrated unchanged |
| $\mathcal L_{1/2}$ | fermion kinetic inside $D_{\imath}$ | $S_{1/2}$ | the covariant derivative is untouched |
| $\mathcal L_{0}$ | Higgs kinetic, vector masses and potential | $S_{0}$ | the $(v+h)^2$ squares are untouched |
| $\mathcal L_{1/2\otimes0}$ | the chiral Yukawa couplings | $S_{1/2\otimes0}$ | the Yukawa matrix and its h.c. are untouched |
| $\mathcal L_{1,\mathrm{top}}$ | $\theta_{\mathrm{QCD}}$ density | $S_{1,\mathrm{top}}$ | the total derivative integrates to a surface term |
| dimension of each block | $ML^{-1}T^{-2}$ | $ML^{3}T^{-2}$ | the measure contributes the three extra lengths |

The one entry that changes is a dimension, and it changes by the measure. Everything that counts blocks is untouched; the only consequence is that a density becomes an action, which is the density times $L^{4}$.

The invariance remark: the density before a gauge is fixed is a gauge scalar, and the display is one representative of that scalar in unitary gauge, so its gauge invariance is not manifest.

## Five-Sentence Summary

1. The action is the five-block density integrated over four lengths, with the integrand unchanged from the density article.
2. By linearity it is the sum of five block actions, one per spin block plus the topological term.
3. Its dimension is fixed by the measure $L^{4}$ and the density $ML^{-1}T^{-2}$, giving $ML^{3}T^{-2}$, an action times a speed of one; the temporal coordinate is a length, so no conversion stands in front of the integral.
4. The integral adds a functional, a variational principle, a phase coupling with $2\pi S$ an angle, and boundary data, and adds no parameter, vertex, field or block.
5. Total derivatives integrate to surface terms, which is why they are not separate blocks and why the vacuum angle is a parameter of the action, while the tower above dimension four changes the value of $S$ and not its dimension.

## One-Sentence Version

The action is the integral of the five-block density; linearity keeps the five blocks and changes only the dimension, from an energy per volume to the action.

## What This Simplification Omits

- The notation table, further reading, the detailed field-dimension checks, the discussion of the point $r$ and the index letters, the gauge-fixing and ghost discussion, and the five checks section.

Kept: the claim with the boxed action and dimension; the scope statement with the SMEFT caveat; the five block actions with the compact integrand; the measure and dimension derivation; the full list of what the integral adds and does not add; the surface-term identity and the vacuum angle; the SMEFT action and the loop expansion; the six-row unchanged-counts table; and the invariance remark.
