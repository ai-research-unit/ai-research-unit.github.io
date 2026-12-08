# __The Action From the Density on a Frame: The Measure, the Boundary and the Dimension (simplified)__

----> <a href="../articles_physics/the-action-from-the-density-on-a-frame-the-measure-the-boundary-and-the-dimension.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The integral of a density on a frame is $\int_{\Omega}d^{4}r_{\Phi}\sqrt{|g|}\,\mathcal L$: it gains exactly one factor, $\sqrt{|g|}$, that factor is dimensionless, so the dimension of the action is the flat one, $ML^{3}T^{-2}=1$, and the flat integral is recovered exactly at $g=\digamma_{\mathrm{met}}$ because $\sqrt{|\det\digamma_{\mathrm{met}}|}=1$. The measure's neutrality makes the curvature ledger a table of dimensions — $[R]=L^{-2}$, so $\Lambda$ is an energy density, $\xi$ dimensionless, and $\xi_{R}$ the only relevant matter–curvature coupling. The frame forces one thing the flat article can leave optional: the Gibbons–Hawking–York boundary term, at half the bulk's coefficient, on a boundary that is itself a three-frame. And the one respect in which a frame changes what the integral *means* is the zero of the action: a constant added to a flat density is a convention, and the same constant on a frame is $\Lambda$, measured.

**Symbols:** $d^{4}r_{\Phi}$ four lengths, the temporal one the time; $\sqrt{|g|}$ the volume density, dimensionless; $\tilde E_{\Phi,\imath}$, $g_{\imath\jmath}$, $G_{\imath\jmath}$ the frame, its Gram matrix and inverse; $h_{ab}$, $K$ the boundary's Gram matrix and extrinsic-curvature trace; $S_{\mathrm{GHY}}$ the boundary term; $\Lambda$ energy density; $\theta_{4}$, $\theta_{\mathrm{QCD}}$ the $\theta$ coefficients; $\varepsilon^{\imath\jmath mn}$ the alternating symbol; $\Theta_{\imath\jmath}$ the source; $\mathcal G_{\imath\jmath}$ the Einstein tensor of the Gram metric.

## The Load-Bearing Ideas

### 1. One factor, and it is 1 at flat curvature

The flat measure is four lengths, and the conversion is one: the temporal one is the time. On a frame the coordinates are still four lengths, but the frame varies from point to point, so $d^{4}r_{\Phi}$ is no longer the volume the density is written against and the Gram determinant supplies the Jacobian. That is the whole of the change:

$$
S=\int_{\Omega}d^{4}r_{\Phi}\;\sqrt{|g|}\,\mathcal L .
$$

$d^{4}r_{\Phi}$ is untouched, one symbol is new. At the corpus's own flat array $g=\digamma_{\mathrm{met}}=\mathrm{diag}(-1,1,1,1)$ the weight is $\sqrt{|-1|}=1$, so the frame action reduces to *The Complete Action*'s expression exactly. A frame action that failed that check would be a different theory in flat space, and the corpus's whole flat programme would be a limit that does not exist.

### 2. The weight is dimensionless, and cannot be otherwise

The Gram matrix is the pairing of two frame legs; the legs are unit elements of $\mathbb{B}_{\Phi}$, not displacement vectors; so $g_{\imath\jmath}$ is a pure number and $\sqrt{|g|}$ is a pure number. The coordinates carry the length, the legs carry none, and the weight carries none. This is also why the frame's bookkeeping is cheaper than the tetrad's: $\det E=\sqrt{|g|}$ by the definition of $g$, so the fermion's measure is not a second factor. The object general relativity bolts on to write a spinor is here the object the measure was built from.

### 3. The dimension is the flat one, checked twice

$$
[S]=ML^{-1}T^{-2}\cdot L^{4}\cdot1=ML^{3}T^{-2}=1.
$$

The exponents close: $L$ as $-1+4=3$, $T$ as $-2$, $M$ as one, and $ML^{3}T^{-2}$ is an action times a velocity with the velocity one. A frame cannot move any of them, because it is the factor whose dimension is zero — that is the previous section read as arithmetic.

### 4. The ledger is a dimension table

Because the measure contributes nothing, every coefficient's dimension is the operator's dimension and nothing else. With $[R]=L^{-2}$: $\Lambda$ is an energy density; $1/16\pi G$ is $ML^{-3}T^{2}$, which is $L^{-2}$, the inverse length squared that $R$ carries; $\xi$ is dimensionless; $\xi_{R}$ has dimension one and is therefore the *only* relevant matter–curvature coupling; the two $\xi R\operatorname{tr}\Xi^{2}$ channels and the curvature squares are four; $RF^{2}$ is six. Had $\sqrt{|g|}$ carried a dimension, all nine would shift together and "only one is relevant" would be an accident of the shift rather than a fact. The Einstein equation inherits the check: $[8\pi G\Theta]=L^{-2}=[\mathcal G]$.

### 5. The frame makes the boundary compulsory

In flat space the boundary terms may fall off. On a frame $R$ carries second derivatives of the Gram matrix, so its variation produces a surface term identically, and a principle that is to give $\mathcal G_{\imath\jmath}$ must cancel it:

$$
S_{\mathrm{GHY}}=\frac{1}{8\pi G}\int_{\partial\Omega}d^{3}r_{\Phi}\;\sqrt{|h|}\,K ,
\qquad
[S_{\mathrm{GHY}}]=L^{-2}\cdot L^{-1}\cdot L^{3}=1.
$$

The coefficient is half the bulk's, and the factor two is exact — the boundary supplies exactly what the second-derivative structure produces. The boundary is a three-frame with its own Gram matrix $h_{ab}$, so the data are richer than flat space's single item. This term belongs to the integral and not to any model: every model on a frame has it, with the same coefficient.

### 6. Linearity survives, and the frame grows the integrand, not the integral

$S=\sum_{k}S^{(k)}$ on a frame as in flat space, so the integration adds no coefficient and removes no row. What the frame does grow is $\mathcal L$: the primordial content's nine additions and the Standard Model's four are curvature couplings of the *density*. **The measure decides the dimension, the integrand decides the count, and a frame changes neither by being a frame.** Because the weight is dimensionless, no term of $\Theta$ acquires a scale from it, which is the arithmetic behind the dictionary's being pointwise.

### 7. One term the measure cannot touch

Every term carries $\sqrt{|g|}$ except $\theta$'s: $\mathcal L_{\theta}=\theta_{4}\frac{g_{4}^{2}}{32\pi^{2}}\sum\varepsilon^{\imath\jmath mn}\operatorname{tr}(F_{\imath\jmath}F_{mn})$, where $d^{4}r_{\Phi}$ carries the Jacobian and $\varepsilon$ carries its inverse, so the product is already invariant. Inserting a weight would break coordinate invariance. So $\theta_{4}$ and $\theta_{\mathrm{QCD}}$ do not move on a frame. The rule is not "multiply by $\sqrt{|g|}$" but **each term must be a scalar density of weight one**, and the measure is the factor that makes it so — $\sqrt{|g|}$ where the weight is zero, nothing where it is already one.

### 8. The zero of the action stops being a convention

Flat: $\mathcal L\to\mathcal L-\Lambda$ changes $S$ by a constant times the volume and changes no equation. Frame: the same shift is $\Lambda\sqrt{|g|}$, which has a metric in it, so it enters $\Theta$ as $-\Lambda g_{\imath\jmath}$ and gravitates:

$$
\mathcal G_{\imath\jmath}+8\pi G\,\Lambda\,g_{\imath\jmath}=8\pi G\,\Theta^{(\mathrm{matter})}_{\imath\jmath}.
$$

**The freedom to shift a density by a constant is the freedom to choose $\Lambda$, and a frame turns a convention into a measurement.** Three corpus results become one sentence under it: $\Lambda$ is entry one of every menu because it is the only entry flat space cannot see; the primordial phase has $V(0)=0$ so its classical $\Lambda$ is exactly zero and wholly quantum; the broken phase has $V_{\min}<0$ so its classical $\Lambda$ is a definite negative number. The one-loop vacuum energies of the two companion articles are computations of $\Lambda$'s quantum part.

### 9. The two divergences land on the two coefficients

Because the measure is neutral, the frame's two divergent loop integrals have nowhere to go but the two terms that can absorb them, and which is which is a dimension statement. The quartic divergence is dimensionless times $\Lambda$, which is the density's own dimension; the quadratic one is a curvature, so it lands on $1/16\pi G$ and renormalises $1/G$. A third, logarithmic divergence lands on $\xi$, which is dimensionless and therefore marginal. Nothing else in the ledger can absorb anything, and that is why the two one-loop companions' vacuum energies are computations of $\Lambda$ and of the running of $1/G$ and of nothing else.

### 10. What each of the four instances takes from this article

The primordial tree article takes the measure, the one-factor rule and the weight-one test, and adds nothing: its nine-row ledger is the integrand's growth. The Standard Model tree article takes the same three — its three rules are the fourth missing, which is $\theta$'s exception stated here. The primordial one-loop article takes the zero-of-the-action section, because its vacuum energy is the coefficient flat space cannot see, and the Standard Model one-loop article takes the dimension table, because the quartic divergence is absorbed by $\Lambda$ and the quadratic one by $1/G$.

## What This Article Does Not Do

It does not vary the frame: the functional whose frame variation is $\mathcal G_{\imath\jmath}$ is still absent. It does not choose a model, and it does not quantise — the phase is named and not computed. It does not derive the Gibbons–Hawking–York sign convention beyond "the variation must vanish", and it does not treat a boundary with corners, where the term acquires a joint contribution the corpus nowhere needs.

## The Checks, in Brief

1. $\sqrt{|\det\digamma_{\mathrm{met}}|}=1$: the frame action reduces to the flat one exactly.
2. $ML^{-1}T^{-2}\cdot L^{4}=ML^{3}T^{-2}$, an action times a velocity with the velocity one.
3. $[1/G]=L^{-2}$, and $\times L^{-2}$ gives the density's dimension.
4. $[8\pi G]=L^{2}$, and $\times$ an energy density gives $L^{-2}$.
5. $S_{\mathrm{GHY}}$ has the action's dimension and half the bulk's coefficient.
6. $d^{4}r_{\Phi}\cdot\varepsilon$ is invariant, so no $\sqrt{|g|}$ on the $\theta$ term.
7. Shifting $\mathcal L$ by $-\Lambda$ adds $-\Lambda g_{\imath\jmath}$ to $\Theta$: the cosmological term.
8. $\det E=\sqrt{|g|}$ by definition, so one measure and not two.
