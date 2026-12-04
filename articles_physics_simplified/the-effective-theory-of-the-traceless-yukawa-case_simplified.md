# __The Effective Theory of the Traceless-Yukawa Case (simplified)__

----> <a href="../articles_physics/the-effective-theory-of-the-traceless-yukawa-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The effective potential is the parent's four terms. The tree potential and the scalar loop depend on the trace coordinate; the gauge loop does not, because $[t_{a},\mathbb 1]=0$; the fermion loop does not, because its mass matrix is $y\Xi_{0}$. On the reference direction the fermion term is one heavy logarithm and three light ones, in the ratio $27$.

## The Load-Bearing Ideas

### 1. The four terms

$$
V_{\mathrm{eff}}=V_{\mathrm{tree}}+V_{1}^{\Xi}+V_{1}^{A}+V_{1}^{\xi}.
$$

| term | depends on $t$ | why |
|---|---|---|
| tree | yes | $t^{2}$, $t^{4}$ and $4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}$ |
| scalar loop | yes | the trace direction's mass $\mu_{\Xi}+4\mu_{s}$ |
| gauge loop | no | the connection mass matrix is built from $[t_{a},\Xi]=[t_{a},\Xi_{0}]$ |
| fermion loop | no | the mass matrix is $y\Xi_{0}$ |

### 2. The fermion loop, computed

$$
V_{1}^{\xi}=-\frac{1}{16\pi^{2}}\sum_{i=1}^{4}m_{i}^{4}\Bigl(\ln\frac{m_{i}^{2}}{\mu^{2}}-\frac32\Bigr).
$$

On $D$: $m_{i}^{2}\in\{9y^{2}v^{2},\,y^{2}v^{2}\times3\}$, so $m_{i}^{4}\in\{81y^{4}v^{4},\,3y^{4}v^{4}\}$ and

$$
V_{1}^{\xi}\big|_{D}
=-\frac{y^{4}v^{4}}{16\pi^{2}}\Bigl[81\ln\frac{9y^{2}v^{2}}{\mu^{2}}+3\ln\frac{y^{2}v^{2}}{\mu^{2}}-126\Bigr].
$$

The $81=3^{4}$ is the heavy line's fourth power; the $3=3\cdot1^{4}$ is the three light lines'. Their ratio is $27$, the cube of the mass ratio.

### 3. The trace-free statement

$$
\partial_{t}V_{1}^{\xi}=0
$$

at every point of field space. The fermion loop contributes nothing to the trace direction's equation of motion, so the potential's $t$-dependence is the tree potential's plus the scalar loop's.

This does not remove the fermion loop from the potential: in the $v$-direction it still contributes a negative, growing term. It confines it to the fifteen traceless directions.

### 4. No new operator

The deletion removes an operator; it generates none. The parameter count is the parent's minus one Yukawa modulus.

### 4. The push along $v$

Differentiating the bracket gives $\partial_{v}V_{1}^{\xi}=-(y^{4}v^{3}/16\pi^{2})[324\ln(9y^{2}v^{2}/\mu^{2})+12\ln(y^{2}v^{2}/\mu^{2})-336]$. For $yv\gg\mu$ it is negative: the fermion loop pushes the symmetric point outward. The trace direction has no such term at all, because $\partial_{t}V_{1}^{\xi}=0$.

### 5. The fork, at the level of the potential

The case's loop is a function of $y\Xi_{0}$; the naive reading of $y'=0$ keeps $y\Xi$. On $\Xi=t\mathbb 1+vD$ both give $84y^{4}v^{4}$ at $t=0$ and differ away from it by a $t$-linear term, $-96y^{4}v^{3}t$. The potential is a second place, after the mass matrix, where the two readings differ.

## At a Glance

| object | on $D$ |
|---|---|
| $m_{i}^{2}$ | $9y^{2}v^{2}$, $y^{2}v^{2}$ (three times) |
| $m_{i}^{4}$ | $81y^{4}v^{4}$, $3y^{4}v^{4}$ |
| $\partial_{t}V_{1}^{\xi}$ | $0$ |
| ratio of fourth powers | $27$ |
