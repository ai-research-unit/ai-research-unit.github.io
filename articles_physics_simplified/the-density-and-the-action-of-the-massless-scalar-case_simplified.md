# __The Density and the Action of the Massless-Scalar Case: The Nine-Row Display at $\mu_{\Xi}=\mu_{s}=0$ (simplified)__

----> <a href="../articles_physics/the-density-and-the-action-of-the-massless-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The action is the parent's nine-row display with the two quadratic terms removed; the potential is
the four quartics alone, homogeneous of degree four; and because every surviving coefficient is dimensionless
the classical action is invariant under dilatations. The quartic stabilises the sixteen and chooses neither a
scale nor, generically, a direction.

## The Load-Bearing Ideas

### 1. The expression, and the one line that differs

$$
\begin{aligned}
\mathcal L={}&-\tfrac14\operatorname{tr}F_{\imath\jmath}F_{\imath\jmath}
+\bar\xi\,\mathbf{D}\,\xi+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{2}\\
&-\lambda_{1}\operatorname{tr}\Xi^{4}-\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
-\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}
-\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}
+y\,\bar\xi\Xi_{0}\xi+y'(\operatorname{tr}\Xi)\bar\xi\xi+\text{h.c.}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+\mathcal L_{\theta_{4}}.
\end{aligned}
$$

The parent's scalar block begins with $-\mu_{\Xi}\operatorname{tr}\Xi^{2}-\mu_{s}(\operatorname{tr}\Xi)^{2}$;
this one begins with the first quartic. Every other character, sign and normalisation is the parent's.

### 2. The potential and the four reference values

$$
V_{0}=\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
+\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}
+\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}
=\phi^{4}f(\mathsf U_{\mathrm{dir}}).
$$

| direction | $\operatorname{tr}\mathsf U_{\mathrm{dir}}$ | $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ | $f$ |
|---|---|---|---|
| $D=\operatorname{diag}(-3,1,1,1)/\sqrt{12}$ | $0$ | $7/12$ | $7\lambda_{1}/12+\lambda_{2}$ |
| $E=\operatorname{diag}(1,1,-1,-1)/2$ | $0$ | $1/4$ | $\lambda_{1}/4+\lambda_{2}$ |
| $I=\tfrac12\mathbb 1$ | $2$ | $1/4$ | $\lambda_{1}/4+\lambda_{2}+4\lambda_{3}+16\lambda_{4}$ |
| $P=\operatorname{diag}(1,0,0,0)$ | $1$ | $1$ | $\lambda_{1}+\lambda_{2}+\lambda_{3}+\lambda_{4}$ |

The differences are the direction rule's raw material: $f_{D}-f_{E}=\lambda_{1}/3$, $f_{I}-f_{E}=4\lambda_{3}+16\lambda_{4}$,
$f_{P}-f_{E}=3\lambda_{1}/4+\lambda_{3}+\lambda_{4}$. Along $\Xi=\tfrac12\rho\mathbb 1$,
$V_{0}=\tfrac14\rho^{4}(\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4})$, so the identity ray is
stationary iff $\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}=0$; otherwise only $\rho=0$ is stationary.

### 3. Three blocks, eight constants, nine rows

Gauge, fermion and scalar kinetic rows carry $g_{4}$; the four quartics carry $\lambda_{1},\dots,\lambda_{4}$;
the two Yukawa rows carry $y,y'$; $\zeta$ sits in the gauge-fixing row and $\theta_{4}$ has no row. Hence
$8=1+4+3$ constants in three blocks over nine rows, and the ledger $13=8+5$.

### 4. The dilatation, term by term

With $[x]=-1$, $[A]=1$, $[\xi]=3/2$, $[\Xi]=1$ and every coefficient of dimension zero, the action is invariant
under

$$
x\mapsto e^{-\omega}x,\qquad \Xi\mapsto e^{\omega}\Xi,\qquad \xi\mapsto e^{3\omega/2}\xi,\qquad A_{\imath}\mapsto e^{\omega}A_{\imath}.
$$

Every term has dimension four, so the measure and the derivatives cancel. The current is
$J^{D}_{\imath}=x_{\jmath}\Theta_{\imath\jmath}$ up to improvement, classically conserved. The symmetry is accidental:
$\mathrm{SU}(4)$ contains no scale generator, and a nonzero $\mu_{\Xi}$ or $\mu_{s}$ would break it explicitly.

### 5. What the quartic does

Inside the boundedness cone the quartic grows as $\phi^{4}$ in every direction, so the potential is bounded
below and masslessness at the origin is not flatness at infinity. It does not choose a scale: a homogeneous
quartic's stationary points are the origin or, on the cone's boundary, whole rays. And it does not choose a
direction unless $f$ is degenerate on the sphere. The ray inequalities
$\lambda_{1}+\lambda_{2}+\lambda_{3}+\lambda_{4}\ge0$ and $\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}\ge0$
are necessary checks at the reference directions, not the cone; the sufficient condition is a copositivity
property the article states as an open analysis rather than a result.

### 6. The invariance is classical

The dilatation says the classical theory has no scale, which is exactly what makes the quantum scale a generated
quantity. It does not say the quantum theory is scale invariant; the anomaly is the gauge-identity article's and
the generated scale is the effective-theory article's.

## What This Simplification Omits

- The checks list, the notation table, the paragraph on signs, and further reading; the explicit expression for
  the improved current.

Kept: the full density with the one-line difference; the potential; the four reference values with their three
differences; the identity condition; the block ledger; the dimension table in words and the invariance
statement; the current; the accidental character; and both "does not" statements about scale and direction.
