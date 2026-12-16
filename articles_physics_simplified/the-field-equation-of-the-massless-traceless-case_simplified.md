# __The Field Equation of the Massless-Traceless Case: A Massless Traceless Block and a Massive Trace (simplified)__

----> <a href="../articles_physics/the-field-equation-of-the-massless-traceless-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The case's field equations are the parent's with one term removed. The scalar equation loses its only
term linear in $\Xi$ alone, so at $\Xi=0$ the fifteen obey a free massless matrix wave equation and the trace
obeys a massive one at $4\mu_{s}$. The connection equation is untouched and has no mass term; the fermion
equation keeps both Yukawa structures and is massless at the origin.

## The Load-Bearing Ideas

### 1. The scalar equation

$$
D^{2}\Xi+\mu_{s}(\operatorname{tr}\Xi)\mathbb 1+2\lambda_{1}\Xi^{3}
+2\lambda_{2}\operatorname{tr}(\Xi^{2})\Xi
+\lambda_{3}\bigl[(\operatorname{tr}\Xi)\operatorname{tr}(\Xi^{2})\mathbb 1+(\operatorname{tr}\Xi)^{2}\Xi\bigr]
+2\lambda_{4}(\operatorname{tr}\Xi)^{3}\mathbb 1=0 .
$$

The parent's first non-derivative term, $+\mu_{\Xi}\Xi$, is gone. Nothing else changed.

### 2. The linearisation at the symmetric point

$$
D^{2}\delta\Xi+\mu_{s}(\operatorname{tr}\delta\Xi)\mathbb 1=0
\quad\Longrightarrow\quad
D^{2}\delta\Xi_{0}=0,
\qquad
(\square+4\mu_{s})\delta\tau=0 .
$$

The factor four is $\operatorname{tr}\mathbb 1$, and it is what makes the trace mass $4\mu_{s}$ and not
$2\mu_{s}$; the canonical trace field is $\tau=s/\sqrt2$.

### 3. The blocks do not mix at linear order

The only term that could mix them is $\mu_{\Xi}\Xi$, and it is absent. The quartics do couple them, but at
second order in the fluctuation: that is an interaction, not a mass.

### 4. The connection equation is the parent's

$$
D_{\imath}F_{\imath\jmath}=g_{4}\bigl(J_{\text{fermion},\jmath}+J_{\text{scalar},\jmath}\bigr),
\qquad
J_{\text{scalar},\jmath}=i[\Xi,D_{\jmath}\Xi].
$$

At $\Xi=0$ the scalar current vanishes, so the symmetric configuration is a solution with $A=0$. No mass term
appears: a connection mass needs a background with $\operatorname{tr}\Xi^{2}\neq0$, and there is none. The
fifteen connections are massless and the equation is Yang–Mills, not Proca.

### 5. The fermion equation

$$
\bigl(\mathbf{D}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1\bigr)\xi=0 .
$$

Both structures are proportional to the scalar, so at $\Xi=0$ the eight Weyl fields are massless. At a
background the mass matrix is $yvD+4y't\,\mathbb 1$ with eigenvalues $-3yv+4y't$ and $+yv+4y't$; the case does
not change it.

### 6. What the equations do not say

- **They do not select a vacuum.** $\Xi=0$ solves them, and so does every constant configuration with
  $V'(\Xi)=0$ — one point inside the bounded region, a whole orbit at its boundary.
- **They do not fix a scale.** At $\mu_{\Xi}=0$ the equations are invariant under $x\mapsto\lambda x$, so a
  classical solution carries a free amplitude.
- **They do not make the fifteen Goldstones.** Nothing is broken and no vacuum is chosen.

## Checks

1. No term linear in $\Xi$ alone survives in the scalar equation.
2. At $\Xi=0$: $D^{2}\delta\Xi_{0}=0$ and $(\square+4\mu_{s})\delta\tau=0$.
3. The trace mass is $4\mu_{s}$, consistent with $\tau=s/\sqrt2$.
4. The connection equation has no mass term and a vanishing scalar current at the origin.
5. The fermion mass matrix vanishes at $\Xi=0$.
6. The equations are scale invariant at $\mu_{\Xi}=0$.

## One-Sentence Version

One term removed from the scalar equation turns the fifteen into free massless fields and leaves a single
massive trace, with the gauge and fermion equations exactly as the parent wrote them.
