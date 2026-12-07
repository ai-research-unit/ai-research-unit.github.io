# __The Complete Action of the Primordial Model: The Integral of the Density (simplified)__

<!-- migration: pending, not exempt. The article's Conventions states that the constants may not be set to one, and the dimension section carries that choice through three normalisations: a mass to its wave number (c over h), a coupling to the square root of 2 pi over h c, and the phase 2 pi S over h. Migrating it means re-deriving those three in the Original Planck Units, where all three are one, and rewriting the say-not-natural-units paragraph that argues the opposite. Recorded here so the gate reports the debt instead of a clean corpus. Do not cite this page as a precedent. -->

----> <a href="../articles_physics/the-complete-action-of-the-primordial-model-the-integral-of-the-density.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Integrating the dimension-four density over the four coordinates of the material four-position, with the conversion $1/c$ in front, produces the action —

$$
S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal{L}_{\mathrm{PMEFT}}^{(4)},\qquad [S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h]
$$

— and the integral is linear and carries no coefficient, so every count of the density survives it, while the one thing it changes is the dimension, by the measure.

## The Load-Bearing Ideas

### 1. The dimension is fixed twice over, and the two constants of action differ by $2\pi$ only

The measure is four lengths, $[d^{4}r_{\Phi}]=[dr'_{t}]\,[dr_{x}]\,[dr_{y}]\,[dr_{z}]=L^{4}$, the temporal coordinate being the length $r'_{t}=ct'$ and not the time; the conversion is $[1/c]=TL^{-1}$; and the density is an energy per volume,

$$
[\mathcal{L}]=\frac{ML^{2}T^{-2}}{L^{3}}=ML^{-1}T^{-2},\qquad [S]=[1/c]\,[\mathcal{L}]\,[d^{4}r_{\Phi}]=TL^{-1}\cdot ML^{-1}T^{-2}\cdot L^{4}=ML^{2}T^{-1},
$$

a joule-second, an energy times a time, a momentum times a length — the exponents add and that is the whole of the dimension. In SI units $[\mathcal{L}]=\mathrm{J\,m^{-3}}$, $[d^{4}r_{\Phi}]=\mathrm{m^{4}}$, $[1/c]=\mathrm{s\,m^{-1}}$ and $[S]=\mathrm{J\,s}$, and the four-volume of the older writing returns as $\mathrm{m^{3}\,s}$.

Read without the $1/c$, the integral is $cS$, of dimension $ML^{3}T^{-2}$ — an action times a velocity, which is also an energy times a length and a mass times a velocity squared times a length, and in SI units a joule-metre. The velocity in it is the speed of light and nothing else, and dividing by $c$ removes exactly the velocity that would have converted the fourth length into a time: divided by $hc$ the integral is $S/h$, a pure number.

$$
[S]=\left[h\right]=\left[\frac{h}{2\pi}\right],\qquad \left[\frac{2\pi S}{h}\right]=1,\qquad \left[\frac{S}{h/2\pi}\right]=1,
$$

the two writings being one number: $2\pi S/h$ measures the action in units of $h$ and $S/(h/2\pi)$ in units of $\frac{h}{2\pi}$, and which is used is a choice of display and not of physics. The constant is needed in one place: the path integral weights a configuration by $e^{2\pi iS/h}$, whose exponent must be a pure number, so $2\pi S/h$ is an angle in radians; the classical limit is the stationary-phase limit $\delta S=0$, and the equations of motion are the stationarity conditions of the integral and not of the density. No row is proportional to $h$ and no row is proportional to $c$: a mass enters a quadratic row as its wave number $mc/h$, a coupling enters a cubic row as $g_4\sqrt{\frac{h}{2\pi}c}$, and the derivative's $c$ stands in the coordinate — so $h$ and $c$ are constants and not parameters, a parameter being a number that multiplies a row.

### 2. What the integral adds, and none of it is a row

A functional rather than a function: $\mathcal{L}(r)$ depends on the fields and their first derivatives at one point, while $S$ depends on the configuration over the whole region, so two configurations that agree at a point and differ elsewhere have the same density there and different actions — the density is local and the action global, and every statement about a functional belongs to the integral. A variational principle: the equations of motion are the stationarity conditions $\delta S/\delta A_{a,\imath}(r)=0$, $\delta S/\delta\Xi(r)=0$, $\delta S/\delta\bar\xi_f(r)=0$, which are the Yang–Mills equation with the currents on its right, a matrix equation with one line index up and one down, and the Weyl equation — each a differential equation at a point and each the stationarity condition of an integral, and only the action states what is held fixed at the boundary. A coupling to the phase: the action is what the path integral exponentiates, and no local density is exponentiated or has a stationary-phase limit. And a global object with boundary data: two Lagrangians differing by a total derivative give the same equations of motion and different actions on a region with a boundary, and the vacuum angle is the case where the difference is a parameter.

What it does not add: no parameter, because the integral is linear; no vertex, because the vertices are inside the rows; no field, because the measure integrates the fields the density is built from; and no row, because the only local term that integrates to something with no density counterpart is a total derivative. The fixing and the ghosts are not added by the integral either — they are already in the density's expression, and the integral is where their necessity becomes visible.

### 3. Boundary terms, the vacuum angle, and the zero

A total derivative integrates to a surface term:

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\sum_{\imath}\varepsilon_{\imath}\frac{\partial V_{\imath}}{\partial r_{\imath}}=\oint_{\partial\Omega}\sum_{\imath}\varepsilon_{\imath}d\Sigma_{\imath}\,V_{\imath},
$$

so such a term contributes nothing to the equations of motion in the interior and a boundary term to the action, which is why the census excludes it before the row count begins — the action is where the exclusion becomes a boundary condition rather than a deletion.

The one parameter with no row is a property of the integral. The vacuum angle multiplies the topological density,

$$
\mathcal{L}_{\theta_4}=\theta_4\frac{g_4^2}{16\pi^2}\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda},
$$

with the trace normalised by $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$, and with that trace the factor $g_4^2/(16\pi^2)$ is exactly what makes $\frac{g_4^2}{16\pi^2}\int\operatorname{tr}(F\tilde F)$ an integer — without it the integral is $16\pi^2/g_4^2$ times the integer and the angle is not quantised in units of $2\pi$. So the structure is a total derivative, absent as a row and present as a parameter, but its integral need not vanish: on a configuration of finite action it is an integer $n$ times the quantum of topological charge,

$$
S_{\theta_4}=\frac{h}{2\pi}\,\theta_4\,n,\qquad e^{2\pi iS_{\theta_4}/h}=e^{i\theta_4 n},
$$

and the parameter is an angle whose period is the one the sixteen's chiral rotation supplies and not $2\pi$ by assumption.

Above $M_{\mathrm{VR}}$ the angle is removable, and that is a statement about the action and not the density: the sixteen are massless, so a common chiral rotation shifts $\theta_4$ and multiplies both Yukawa matrices by one phase, and the Yukawa block has eight numbers and no phase, so nothing invariant moves. The load-bearing assumption is stated: the removal holds precisely when the two Yukawa matrices carry no relative phase, so the invariant combination is $\theta_4-\arg\det y$ and moves with $\theta_4$ alone; a block with a physical phase would make that combination the observable and the angle would not be removable by itself — only $\bar\theta=\theta_4-\arg\det y$ is then physical. Below $M_{\mathrm{VR}}$ the fermions are massive and the same rotation moves a physical phase, which is why the strong $CP$ problem is created by the restructuring rather than inherited. So the density carries a parameter the action can rotate away, and only the action knows it.

And the zero of the action is not fixed by the density: adding a constant $\mathcal{C}$ to $\mathcal{L}$ changes the action by $\mathcal{C}\int_{\Omega}d^{4}r_{\Phi}/c$ and no equation of motion, and the term is built from no field, so "the complete action" means complete at dimension four in the fields and not complete in the zero — the letter $\Lambda$ being reserved for the cut-off, so the added constant is written $\mathcal{C}$.

### 4. The fixing and the ghosts are inside, and the integral is why

The density is covariant and fixes nothing about the representative of a gauge orbit, so a path integral over the connection integrates over orbits, the exponential is constant along each, and the integral diverges. The repair is the Faddeev–Popov construction: insert unity as $1=\int\mathcal{D}\omega\,\delta(F_a-\omega_a)\det\frac{\delta F_a}{\delta\alpha_b}$ with $F_a=\sum_{\imath}\varepsilon_{\imath}\frac{\partial A_{a,\imath}}{\partial r_{\imath}}$, average over $\omega$ with a Gaussian of width $\zeta$, and represent the determinant by fifteen Grassmann pairs in the adjoint — the first factor being the fixing row and the second the ghost row. A broken phase has a physical field basis, the Goldstones are eaten and unitary gauge exists, which is why the broken-phase expression carries neither row; a phase with no vacuum has no such basis, so its action carries the fixing and its ghosts or it cannot be used, and that is the one line on which the two complete expressions differ — a property of the vacuum the theory does not have, not a counting convention. Neither is physical: $\zeta$ cancels from every observable, and the fifteen ghosts are complex Grassmann scalars in the adjoint, thirty real components, contributing minus two degrees of freedom per generator in a loop and nothing on shell — a reader who counts them among the fields has counted the gauge choice and not the content.

### 5. The truncation, the tower, and what integration leaves alone

$S_{\mathrm{PMEFT}}$ is the leading term of an effective action, and the tower adds integrals of higher-dimension operators:

$$
S_{\mathrm{PMEFT}}=\frac{1}{c}\int d^{4}r_{\Phi}\left[\mathcal{L}_{\mathrm{PMEFT}}^{(4)}+\sum_{d\ge5}\sum_i\frac{C_i}{\Lambda^{d-4}}\,\mathcal{O}_i^{(d)}\right].
$$

The first four excluded operators are a fermion anomalous moment $\bar\xi\sigma_{\imath\jmath}\xi F_{\imath\jmath}$ at dimension $5$, a mass $\bar\xi\xi\operatorname{tr}\Xi^2$ at $5$, a four-fermion contact $(\bar\xi\xi)^2$ at $6$, and a third-order gauge self-coupling $\operatorname{tr}F_{\imath\jmath}F_{\jmath\kappa}F_{\kappa\imath}$ at $6$. The tower leaves the dimension alone: $\mathcal{O}_i^{(d)}$ has dimension $d$, $C_i/\Lambda^{d-4}$ has $4-d$, and the product carries four powers like every row — so the tower changes the value of $S$, not its dimension. The scale is the phase's one unnamed quantity: the broken phase has a floor $\Lambda>M_W$ because the $W$ is in the content, while above $M_{\mathrm{VR}}$ the content is complete by construction, so nothing bounds $\Lambda$ from below and the error is $\delta\mathcal{L}/\mathcal{L}\sim(E/\Lambda)^{d-4}$, the first excluded dimension giving $E/\Lambda$; $\Lambda=M_P$ makes the cut invisible, $\Lambda=M_X$ makes it fail at the very scale the coupling is matched at, and $\Lambda>M_X$ is a requirement the phase cannot quantify — and $M_{\mathrm{VR}}$ is not $\Lambda$, one being where the description ends from below and the other where it ends from above.

The loop expansion is an expansion in the constant of action, $\Gamma=S+\frac{h}{2\pi}\Gamma_1+\left(\frac{h}{2\pi}\right)^2\Gamma_2+\cdots$ with $\Gamma_1$ dimensionless, so every term carries that dimension; the zeroth term is the tree-level corner, eleven rows at loop order zero, with $\frac{\alpha_4}{\pi}=1.85\%$ at $M_X$ and $0.53\%$ at $M_P$ as the correction it leaves out.

And nothing that counts pieces is touched:

| quantity | in the density | in the action | why the number is the same |
|---|---|---|---|
| rows | $11$ | $11$ | the integral of a sum of eleven rows is a sum of eleven integrals |
| vertex types | $7$ | $7$ | the types are read off the rows, and the integral changes no row |
| constants | $15$ | $15$ | the integral carries no coefficient |
| parameters | $17$ | $17$ | fifteen in the rows, one in the fixing, one in no row |
| rows the count excludes | $2$ | $2$ | the fixing and the ghosts are in the expression in both readings |
| candidates | $19=11+6+1+1$ | $19$ | the ladder is the density's |
| rows counted | $19=11+6+2$ | $19$ | the two additions are the same two |
| dimension of each row | $ML^{-1}T^{-2}$ | $ML^{2}T^{-1}$ | the measure gives $L^{4}$ and the conversion $TL^{-1}$, so $L^{3}T$ |

The one entry that changes is a dimension, and it changes by the measure: the integral multiplies by $d^{4}r_{\Phi}/c$ and sums, so a density becomes an action, which is the density times $L^{3}T$. The row count is closed under integration — a closed list of eleven rows whose pieces all carry the density's dimension integrates to a closed list of eleven integrals, and no term of the action is anything but the integral of a row or of a total derivative: a reader who wants to enumerate the action enumerates the density and writes an integral sign in front.

## Five-Sentence Summary

1. The action is one integral of the density over four lengths with $1/c$ in front, and its dimension is $ML^{2}T^{-1}$, the dimension of $h$ and of $\frac{h}{2\pi}$ alike.
2. That dimension is the measure's $L^{4}$, the conversion's $TL^{-1}$ and the density's $ML^{-1}T^{-2}$ multiplying out, and without the $1/c$ the integral is an action times the very velocity that would have converted the fourth length into a time.
3. The integral adds a functional, a variational principle, an exponent for the path integral and boundary data, but no parameter, vertex, field or row.
4. The vacuum angle survives as a parameter with no row because its structure is a total derivative and its integral counts a winding, $S_{\theta_4}=\frac{h}{2\pi}\theta_4 n$, and it is removable above $M_{\mathrm{VR}}$ only because the fermions are massless and the Yukawa block carries no relative phase, so $\theta_4-\arg\det y$ moves with $\theta_4$ alone.
5. The fixing and the ghosts sit inside because a path integral over orbits diverges, the tower above dimension four changes the value of $S$ and not its dimension, and every count — eleven rows, seven types, ten constants, seventeen parameters, both nineteens — is untouched.

## One-Sentence Version

The action is the linear integral of the dimension-four density over four lengths divided by $c$, which leaves every count of the density intact and changes only a dimension, while making visible that the fixing and ghosts are needed and that the vacuum angle is a parameter the action can rotate away.

## What This Simplification Omits

- The unit and convention section ($M$, $L$, $T$ kept separate, the unit metric $\delta_{\imath\jmath}$, the weight $\varepsilon=(1,-1,-1,-1)$, the four index letters, the region $\Omega$), the five checks, the summary, and the notation table and further reading.

Kept: the definition and dimension identity; the SI form and the $cS$ reading; both ratio statements and the path-integral exponent; the $mc/h$, $g_4\sqrt{\frac{h}{2\pi}c}$ conversions; the four additions and four non-additions; the surface-term formula; the $\theta_4$ density with its integer normalisation, quantisation and $e^{i\theta_4n}$; the removability with $\theta_4-\arg\det y$ and the strong-$CP$ remark; the zero of the action with $\mathcal{C}$; the Faddeev–Popov argument with $\zeta$ and the thirty real ghost components; the tower display, its four operators, the $\Lambda$ ignorance with $E/\Lambda$; the loop expansion with both percentages; and the invariance table.
