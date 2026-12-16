# __Several Factors: One Coefficient Per Group, and No Mixing at One Loop (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/several-factors-one-coefficient-per-group-and-no-mixing-at-one-loop.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** "Any non-Abelian gauge group" means a simple group, or a product with one coefficient per simple factor and none between; an Abelian factor is not of this form at all, needing a normalisation to state its coefficient and admitting a kinetic mixing that is not a coefficient.

## The Load-Bearing Ideas

### 1. What a product has

One coupling $g_i$ and one $b_0^{(i)}$ per factor; matter in $(R_1,R_2,\dots)$ contributing its index to each; and, if two factors are Abelian, one extra dimension-four parameter, the kinetic mixing.

### 2. Why simple factors cannot mix

The mixed two-point function $\Pi_{\imath\jmath,ab'}$ with $a$ in one factor and $b'$ in another would need an invariant tensor $\delta_{ab'}$, and there is none: the factors rotate independently, and Schur's lemma gives a map only for equivalent representations. The correlator therefore *vanishes identically*, at every order — not because a diagram cancels. Hence a diagonal beta-function matrix *at one loop*; at two loops a vertex correction to $g_i$ can contain a $j$-boson loop, and the Standard Model's two-loop matrix is not diagonal.

Matter charged under both factors contributes twice, once to each diagonal entry — a complex $(\mathbf2,\mathbf3)$ scalar gives $-\frac16$ to each — and creates no off-diagonal entry.

$$
b_0^{(i)}=\frac{11}{3}C_A^{(i)}-\frac43\sum_{\text{Dirac}}T_{R_i}(f)-\frac16\sum_{\text{real}}T_{R_i}(s).
$$

### 3. The Abelian coefficient, and why its normalisation matters

$$
b_0=-\frac43\sum_{\text{Dirac}}Q_f^2-\frac13\sum_{\text{complex}}Q_s^2,\qquad C_A=0 .
$$

Under $g\to\lambda g$: $Q\to Q/\lambda$, so $b_0\to b_0/\lambda^2$ while $\beta_g\to\lambda\beta_g$. The running is invariant; the *number* is not. For a simple group Schur's lemma removes the freedom, which is the sharpest difference between the two cases.

Hypercharge, both ways: $-\frac23\cdot10-\frac16\cdot1=-\frac{41}{6}$ in ordinary normalisation; with $g_1=\sqrt{5/3}\,g_Y$, $b_0^{(1)}=\frac35\left(-\frac{41}{6}\right)=-\frac{41}{10}$.

### 4. The Standard Model's three

$$
\left(b_0^{(1)},b_0^{(2)},b_0^{(3)}\right)=\left(-\tfrac{41}{10},\ +\tfrac{19}{6},\ +7\right):
$$

three factors, three numbers, no fourth.

### 5. The Abelian exception

Two $\mathrm{U}(1)$'s admit $\varepsilon F_{1,\imath\jmath}F_{2,\imath\jmath}$: dimension four, gauge invariant, generated at one loop with a coefficient $\propto g_1g_2\sum Q_1Q_2$. It renormalises the off-diagonal field strength, not a coefficient, so the theory gains a parameter and not a $b_0$. For a pair of distinct simple factors the analogous term is not invariant; for two isomorphic factors it is, but removable by a rotation of the gauge fields, so the exception proper is Abelian.

### 6. Where the corpus stands

One simple factor $\mathrm{SU}(4)$: one coupling, one coefficient $\frac{34}{3}$, nothing to mix. Below $M_{\mathrm{VR}}$ the group *changes*, which is a matching and not a product structure.

## Five-Sentence Summary

1. A product of simple groups has one coefficient per factor and none between, because no invariant tensor joins two factors' adjoint indices.
2. The mixed correlator vanishes identically at every order, so the one-loop beta matrix is diagonal for a structural reason and not a cancellation.
3. Matter charged under several factors contributes its index to each diagonal entry and never creates an off-diagonal one.
4. An Abelian factor's coefficient depends on the charge normalisation — $-\frac{41}{6}$ or $-\frac{41}{10}$ — while its physical running does not.
5. Two Abelian factors can mix kinetically, which is a parameter of the theory and not a coefficient; the corpus has one factor and none of this.

## One-Sentence Version

One coefficient per simple factor, none between them by gauge invariance, and an Abelian factor that needs a normalisation and can mix — three clauses that make "any non-Abelian gauge group" precise.

## What This Simplification Omits

- The breaking-pattern remark, the "what would break it" paragraph, the derivation of the Abelian beta function's invariance in full, the \(\mathrm{SU}(4)\)-below-$M_{\mathrm{VR}}$ discussion, and the notation table.
- The check list is folded into the six ideas.

Kept: the product's three structures; the Schur-lemma argument with the "identically, not order by order" wording; the double-charged scalar example; the per-factor formula; the Abelian coefficient with its $\lambda$ scaling and both hypercharge numbers; the Standard Model triple; the kinetic-mixing exception with its loop coefficient and its "parameter, not coefficient" status; and the corpus's one-factor position.
