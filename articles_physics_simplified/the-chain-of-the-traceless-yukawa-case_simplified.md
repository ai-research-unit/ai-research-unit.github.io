# __The Chain of the Traceless-Yukawa Case (simplified)__

----> <a href="../articles_physics/the-chain-of-the-traceless-yukawa-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The fermion integral produces $\det(iD\!\!\!/\,+y\Xi_{0})$, which depends on $\Xi_{0}$ alone and therefore on fifteen components and not on the trace. The whole fermion sector — and the whole gauge sector, since $[t_{a},\mathbb 1]=0$ — is trace-blind. The scalar potential is not, so the case has a split of *carriers*, not a factorisation of the integral.

## The Load-Bearing Ideas

### 1. The determinant

$$
\int\mathcal D\xi\,\mathcal D\bar\xi\;\exp\Bigl(\frac{2\pi i}{h}\int\bar\xi\bigl(iD\!\!\!/\,+y\Xi_{0}\bigr)\xi\Bigr)
=\det\bigl(iD\!\!\!/\,+y\Xi_{0}\bigr).
$$

The parent's argument is $iD\!\!\!/\,+y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$. The case's differs by the trace term alone.

### 2. Trace blindness

$$
\Xi\mapsto\Xi+c\mathbb 1
\quad\Rightarrow\quad
\Xi_{0}\mapsto\Xi_{0},
$$

for every $c$, so the determinant is unchanged. This is an invariance of the fermion sector, not a symmetry of the theory: the kinetic term and the potential do depend on $t$.

### 3. What it does depend on

$\operatorname{tr}\Xi_{0}^{2}$, $\operatorname{tr}\Xi_{0}^{3}$, $\operatorname{tr}\Xi_{0}^{4}$. On $\Xi=t\mathbb 1+vD$:

$$
\operatorname{tr}M^{2}=12y^{2}v^{2},
\qquad
\operatorname{tr}M^{4}=84y^{4}v^{4},
\qquad
\det M=-3y^{4}v^{4},
$$

and the determinant is one factor at $9y^{2}v^{2}$ and three at $y^{2}v^{2}$.

$\operatorname{tr}M=0$ says nothing about the product: the trace is a sum, the determinant is a product.

### 4. What does depend on the trace

$$
V=\mu_{\Xi}\operatorname{tr}\Xi_{0}^{2}+4\mu_{\Xi}t^{2}+16\mu_{s}t^{2}
+\lambda_{1}\bigl(\operatorname{tr}\Xi_{0}^{4}+4t\operatorname{tr}\Xi_{0}^{3}+6t^{2}\operatorname{tr}\Xi_{0}^{2}+4t^{4}\bigr)+\dots
$$

The linearly-tilted term $4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}$ is the one to notice: the trace direction is not a spectator, and the tilt vanishes only where $\operatorname{tr}\Xi_{0}^{3}=0$.

### 5. The split, exactly

$\mathcal D\Xi=\mathcal Dt\,\mathcal D\Xi_{0}$ up to a constant, so

$$
Z=\int\mathcal D\Xi_{0}\,\mathcal D\xi\,\mathcal D\bar\xi\,\mathcal DA\,e^{\frac{2\pi i}{h}S_{\text{rest}}(\Xi_{0})}
\int\mathcal Dt\;e^{-\frac{2\pi i}{h}\int V(t,\Xi_{0})}.
$$

The $t$-integral is a weight and a function of $\Xi_{0}$. It is free of fermions; it is not free of $\Xi_{0}$. That is why the menu calls the split one of carriers.

### The determinant's route

The same conclusion by the determinant: $\operatorname{tr}\ln(i\not{D}+y\Xi_{0})$ is a function of the quartet's eigenvalues, so the effective action's $t$-dependence stops at the tree potential. The Gaussian route and the determinant route agree, which is the check.

## At a Glance

| object | depends on $t$ |
|---|---|
| fermion determinant | no |
| gauge vertices | no |
| scalar kinetic term | no |
| scalar potential | yes, through $t^{2}$, $t^{4}$ and a linear term |
| measure | splits exactly |

No diagram needs a trace-direction propagator attached to a fermion line.
