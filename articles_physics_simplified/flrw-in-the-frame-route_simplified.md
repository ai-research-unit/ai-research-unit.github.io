# __FLRW in the Frame Route (simplified)__

----> <a href="../articles_physics/flrw-in-the-frame-route.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The FLRW metric is the Gram matrix of a frame written in one line — $\tilde E_{\Phi,0}=iN(r'_t)e_t$, $\tilde E_{\Phi,i}=a(r'_t)\vec e_i$, giving $\mathrm{diag}(-N^{2},a^{2},a^{2},a^{2})$ — and the curved slices cost only a Cholesky factor, so the carrier obstructs nothing about the scale factor while deriving no equation for it, whereas the local-scale reading of the same diagonal form produces a coordinate reparametrisation and no expansion.

**Symbols:** $\mathbb B_\Phi=\{ir'_te_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z\}$ the material sector, $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{\natural})$ its bilinear form, $\mathrm{Sc}$ the scalar part; $\tilde E_{\Phi,\imath}$ the frame legs, $N(r'_t)$ the lapse, $a(r'_t)$ the scale factor, $g_{\imath\jmath}$ the Gram matrix; $\gamma_{ij}=a^{2}\bar\gamma_{ij}$ the slice three-metric, $\bar\gamma_{ij}=4\delta_{ij}/(1+kr^{2})^{2}$ in stereographic coordinates, $r^{2}=x_1^{2}+x_2^{2}+x_3^{2}$, $k\in\{-1,0,+1\}$, $\delta_{ij}$ the flat three-metric, $L$ the Cholesky factor with $LL^{\mathsf T}=a^{2}\bar\gamma$; $\theta$ the expansion, $u$ the comoving congruence, $\nabla$ the covariant derivative, $\dot a$ the time derivative, $t$ the time coordinate; $c_{\mathrm{loc}}$ the local light speed, $\tau$ a rescaled time, $\epsilon,\mu$ the medium parameters; $G$ Newton's constant, $c$ the light speed.

## The Load-Bearing Ideas

### 1. The frame, written out in one line

With a lapse $N$ and a scale factor $a$, both functions of the time coordinate only, the four legs $\tilde E_{\Phi,0}=iN(r'_t)e_t$ and $\tilde E_{\Phi,i}=a(r'_t)\vec e_i$ for $i=1,2,3$ are elements of $\mathbb B_\Phi$, the first scaled on the time axis and the three scaled equally on the space axes. Their Gram matrix is $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}=\mathrm{diag}(-N^{2},a^{2},a^{2},a^{2})$, because $\langle ie_t,ie_t\rangle_{\natural}=-1$, $\langle\vec e_i,\vec e_j\rangle_{\natural}=\delta_{ij}$, and the time leg is orthogonal to the spatial legs — the three cross terms vanishing with no condition on $N$ or $a$. So a spatially flat FLRW metric with arbitrary lapse and arbitrary scale factor is the Gram matrix of a frame that fits on one line; the lapse is pure gradient in this reading, a reparametrisation of the time coordinate.

### 2. Spatial curvature at no extra cost

For a slice of constant curvature the three-metric is $\gamma_{ij}=a^{2}\bar\gamma_{ij}$ with $\bar\gamma_{ij}=4\delta_{ij}/(1+kr^{2})^{2}$, the unit sphere for $k=+1$, the flat metric for $k=0$ and the unit hyperboloid for $k=-1$. Because $a^{2}\bar\gamma$ is positive definite it has a Cholesky factor $L$ with $LL^{\mathsf T}=a^{2}\bar\gamma$, and the frame $\tilde E_{\Phi,i}=\sum_jL_{ij}\vec e_j$ has Gram matrix $\sum_{\imath\in\{x,y,z\}}L_{i\imath}L_{j\imath}=(LL^{\mathsf T})_{ij}=a^{2}\bar\gamma_{ij}$ — a pointwise linear map from the tangent space into $\mathbb B_\Phi$. Two checks were run: the Cholesky reconstruction reproduces $a^{2}\bar\gamma$ exactly, and the $k=+1$ metric $\bar\gamma$ is the pullback of the unit-sphere embedding $X=(2x_1,2x_2,2x_3,r^{2}-1)/(1+r^{2})$. The cost is smaller than the general case suggests because in stereographic coordinates the slice metric is conformally flat, $a^{2}\bar\gamma=a^{2}f(x)\delta_{ij}$ with $f=4/(1+kr^{2})^{2}$; and for $k=-1$ the chart covers $r<1$, where $\bar\gamma$ is positive definite and the Cholesky factor real — beyond the coordinate horizon the chart fails before the construction does.

### 3. What the frame buys: the expansion

The comoving congruence is the time leg, $u=\tilde E_{\Phi,0}$, normalised so that $u\cdot u=-1$ when $N=1$, and its expansion is $\theta=\sum_\imath(g^{-1})_{\imath\imath}\nabla_\imath u_\imath=(1/(Na^{3}))\partial_t(Na^{3})$, which with $N=1$ is $\theta=3\dot a/a$. Computed directly from the connection for $a=1+\frac12t$, this came out as $3\dot a/a=1$ at $t=1$, matching the formula, and the shear vanishes identically because the spatial frame is isotropic. The Raychaudhuri equation then gives the standard acceleration relation once the curvature term is supplied, and the two Friedmann equations are what the Einstein equations become on this ansatz — a step not available here. What the frame does supply, and it is the honest positive result, is that nothing about the scale factor is obstructed at the level of the carrier: an arbitrary $a(t)$ gives a frame and an arbitrary $N(t)$ gives a frame.

### 4. Why the local-scale route cannot do this

Taking $c_{\mathrm{loc}}=c_{\mathrm{loc}}(r'_t)$ and $g=\mathrm{diag}(-c_{\mathrm{loc}}(r'_t)^{2},1,1,1)$, the substitution $d\tau=c_{\mathrm{loc}}(r'_t)dr'_t$ turns the metric into $-d\tau^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$, so the class is flat and the function is a reparametrisation of the time coordinate, not an expansion. Taking instead a spatially varying $c_{\mathrm{loc}}(\vec r)$ gives a genuinely curved class, but its spatial slices stay flat, $g_{ij}=\delta_{ij}$, so no member has a non-constant scale factor or a non-zero spatial curvature. The two readings of the same diagonal form therefore have opposite characters: the frame route's $a$ multiplies the spatial triple and produces expansion; the local-scale route's $c$ multiplies the time axis and produces a reparametrisation.

### 5. What is carried and what is not

Carried: the FLRW metric for any $k$, any $a(t)$ and any lapse, with an explicit frame; the induced three-metric and its scalar curvature $6k/a^{2}$; the expansion $3\dot a/a$; and the shear-free property of the comoving congruence. Not carried and not derived: the scale factor itself, since no equation fixes $a(t)$ and $a$ is a supplied function throughout; and the Friedmann equations, which are the Einstein equations on this ansatz. Isotropy has a home — the spatial frame $a\vec e_i$ is invariant under the unit real quaternions acting on the left, the algebraic form of a three-parameter rotation symmetry — while homogeneity does not. The article's result is therefore narrow and complete: the frame exists explicitly, for flat and curved slices; the scale factor stays free; and nothing in the framework fixes it.

## What the Article Does Not Claim

It does not derive the scale factor: $a(t)$ is supplied. It does not derive the Friedmann equations: they are the Einstein equations on this ansatz. It does not claim homogeneity: only isotropy has an algebraic home. It does not claim the local-scale route gives cosmology: it gives a reparametrisation, and its spatially varying branch gives flat slices. It does not claim the curved-slice chart covers $k=-1$ everywhere: it covers $r<1$. It does not claim a prediction: the carrier is an identity about the bilinear form.

## Five-Sentence Summary

1. A frame with a lapse on the time leg and a common scale on the three space legs has Gram matrix $\mathrm{diag}(-N^{2},a^{2},a^{2},a^{2})$, the flat FLRW metric.
2. Curved slices cost one Cholesky factor of $a^{2}\bar\gamma$, checked by exact reconstruction and by the unit-sphere pullback.
3. The comoving congruence's expansion is $(1/(Na^{3}))\partial_t(Na^{3})$, equal to $3\dot a/a$ at $N=1$ and verified at $a=1+\frac12t$ to give $1$ at $t=1$.
4. The local-scale reading of the same diagonal form is flat under a time rescaling, or curved with flat slices, and so produces no expansion.
5. The carrier obstructs no scale factor, derives none, gives curvature $6k/a^{2}$, and leaves the Friedmann equations outside.

## One-Sentence Version

The FLRW metric is explicitly the Gram matrix of a one-line frame for any curvature, scale factor and lapse, with curvature and expansion computable on it, but with the scale factor free and no Friedmann equation derived.

## What This Simplification Omits

- The general Cholesky argument in full; the Raychaudhuri reduction; the further reading.

Kept: the claim; the symbol list; the frame and Gram matrix; the Cholesky construction, both checks and the $r<1$ qualification; the expansion formula, the $a=1+\frac12t$ check and the vanishing shear; the two local-scale branches; what is carried and not; every non-claim.
