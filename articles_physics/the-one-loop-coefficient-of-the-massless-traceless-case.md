# __The One-Loop Coefficient of the Massless-Traceless Case: $A(\mathsf U_{\mathrm{dir}})$ and the Three Computations It Is Confused With__

----> <a href="../articles_physics_simplified/the-one-loop-coefficient-of-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The one-loop potential in a background $\Xi=\phi\mathsf U_{\mathrm{dir}}$ has the form
$\phi^{4}[A(\mathsf U_{\mathrm{dir}})\ln(\phi^{2}/\mu^{2})+B(\mathsf U_{\mathrm{dir}})]$. What is $A(\mathsf U_{\mathrm{dir}})$, what does it depend on, and what is
it not?

**The answer.**

$$
\boxed{\;A(\mathsf U_{\mathrm{dir}})=\frac{1}{64\pi^{2}}\Bigl(\operatorname{tr}H^{2}+3g_{4}^{4}\sum_{a}w_{a}^{2}-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\Bigr),\;}
$$

with $H$ the mass-squared matrix of the fifteen at $\phi=1$, $w_{a}$ the connection mass eigenvalues in units of
$g_{4}^{2}\phi^{2}$, and the three terms the scalar, connection and fermion sectors.

**The three statements.** First, the coefficient is a sum of three positive-definite-or-not contributions, each
the fourth power of a mass, and the only direction-dependent inputs are the Hessian's spectrum and
$\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$. Second, it is *not* the number $0.0570\lambda_{1}^{2}$: that number is the
coefficient at the identity background, where there is no direction at all, and it is a ceiling. Third, the
coefficient is not a mass and not a spectrum: it is the coefficient of a logarithm, and the masses at the
minimum are a second derivative of a different object.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$, at one loop, in minimal subtraction.

**Position.** The coefficient article of *Biquaternion Universe Primordial Model Massless-Traceless*. It
assembles $A$ from the three sectors and separates it from the two other computations the corpus calls by the
same name; the minimisation is §*The Effective Theory*'s.

## The Three Sectors

The one-loop potential's logarithm is a sum over every field of $\pm\tfrac14 m^{4}\ln(m^{2}/\mu^{2})$, rewritten
in the background $\Xi=\phi\mathsf U_{\mathrm{dir}}$ with $m^{2}=\phi^{2}k$:

$$
V_{\text{loop}}=\frac{\phi^{4}}{64\pi^{2}}\sum_{\imath}n_{i}k_{i}^{2}\Bigl(\ln\frac{\phi^{2}k_{i}}{\mu^{2}}-c_{i}\Bigr)
=\phi^{4}\Bigl[A\ln\frac{\phi^{2}}{\mu^{2}}+B\Bigr],
$$

with $n_{i}=+1$ for a real scalar, $+3$ for a connection, $-4$ for a Dirac fermion, and $c_{i}=\tfrac32$ for
scalars and fermions, $\tfrac56$ for connections.

| sector | multiplicity | $k_{i}$ | its term in $A$ |
| --- | --- | --- | --- |
| fifteen scalars | $15$ | eigenvalues $h_{i}$ of $H$ | $+\operatorname{tr}H^{2}/64\pi^{2}$ |
| one trace | $1$ | $4\mu_{s}/\phi^{2}$ | included in $\operatorname{tr}H^{2}$ |
| fifteen connections | $15$ | $g_{4}^{2}w_{a}$ | $+3g_{4}^{4}\sum w_{a}^{2}/64\pi^{2}$ |
| eight Weyl = four Dirac | $4$ | $y^{2}\lambda_{i}^{2}$ | $-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}/64\pi^{2}$ |

**The scalar term.** $\operatorname{tr}H^{2}$ is the sum of the fourth powers of the tree masses at
$\phi=1$. The counting needs one sentence of care, because the trace is a sixteenth scalar with a mass of its
own. In the normalisation $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$, which is the one that makes
$\operatorname{tr}(\partial\Xi)^{2}=\tfrac12\sum(\partial\chi_{a})^{2}+\tfrac14(\partial s)^{2}$, the
fifteen's masses at $\lambda_{2}=0$ are

| background | the fifteen | the trace |
| --- | --- | --- |
| $D$ | $8\times\tfrac12\lambda_{1}$, $6\times\tfrac76\lambda_{1}$, $1\times\tfrac72\lambda_{1}$ | $\tfrac92\lambda_{1}$ |
| $E$ | $8\times\tfrac12\lambda_{1}$, $7\times\tfrac32\lambda_{1}$ | $\tfrac32\lambda_{1}$ |
| $\mathbb 1$ | $15\times\tfrac32\lambda_{1}$ | $\tfrac32\lambda_{1}$ |

At the identity all sixteen masses coincide at $\tfrac32\lambda_{1}\phi^{2}$, which is the corpus's
$36\lambda_{1}^{2}/64\pi^{2}=9\lambda_{1}^{2}/16\pi^{2}$; the fifteen's share is $\tfrac{135}{4}\lambda_{1}^{2}$
and the trace's is $\tfrac94\lambda_{1}^{2}$. Including the trace at its quartic mass — the $\mu_{s}=0$
reading, which is the one the identity number uses — the three sums are

$$
\operatorname{tr}H^{2}\big|_{D}=\frac{269}{12}\lambda_{1}^{2}+86\lambda_{1}\lambda_{2}+92\lambda_{2}^{2},
\qquad
\operatorname{tr}H^{2}\big|_{E}=\frac{71}{4}\lambda_{1}^{2}+70\lambda_{1}\lambda_{2}+92\lambda_{2}^{2},
$$

$$
\operatorname{tr}H^{2}\big|_{\mathbb 1}=36\lambda_{1}^{2}+108\lambda_{1}\lambda_{2}+96\lambda_{2}^{2}.
$$

The difference of the first two is the object the direction rule needs:

$$
\operatorname{tr}H^{2}\big|_{D}-\operatorname{tr}H^{2}\big|_{E}=\frac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2},
$$

and its sign is $\operatorname{sign}\lambda_{1}$ on the whole bounded cone: for $\lambda_{1}>0$ the
$\lambda_{1}\lambda_{2}$ term is bounded below by $-\tfrac14\lambda_{1}^{2}$ and the bracket is at least
$\tfrac23\lambda_{1}^{2}$, while for $\lambda_{1}<0$ it is at most $-\tfrac{34}{3}\lambda_{1}^{2}$. So the
scalar determinant **always prefers the direction the tree disprefers** — $D$ when $\lambda_{1}>0$ and the even
split when $\lambda_{1}<0$. That is the first of the three sectors' statements, and it is the one a reader is
most likely to get backwards.

**The connection term.** The masses are $g_{4}^{2}\phi^{2}w_{a}$ with $w_{a}$ the eigenvalues of
$-\bigl(2\operatorname{tr}([t_{a},\mathsf U_{\mathrm{dir}}][t_{b},\mathsf U_{\mathrm{dir}}])\bigr)$ in the same normalisation. At $D$ six
eigenvalues equal $\tfrac43$ and nine vanish; at $E$ eight equal $1$ and seven vanish. So

$$
\sum_a w_a^2\Big|_{D}=\frac{32}{3},
\qquad
\sum_a w_a^2\Big|_{E}=8,
\qquad
\sum_a w_a=2\bigl(4-(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2}\bigr)=8\ \text{at every traceless }\mathsf U_{\mathrm{dir}} .
$$

The sum rule is worth a line because it separates the two kinds of direction dependence. Writing
$[t_{a},\mathsf U_{\mathrm{dir}}]$ in the basis and taking the trace gives
$\sum_{a}w_{a}=2\sum_{\imath<j}(u_{i}-u_{j})^{2}=2\bigl(4\operatorname{tr}\mathsf U_{\mathrm{dir}}^{2}-(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2}\bigr)$,
which is direction-blind on the hyperplane and vanishes at the identity, where no generator is broken. The
*sum of squares* is not direction-blind: it counts the broken generators weighted by how far apart the
eigenvalues are, and it is four times larger at $D$ than at $E$ per broken generator. So the gauge sector
prefers $D$, and the identity point — where the gauge determinant contributes nothing at all — is the worst
of the three.

**The fermion term.** The four Dirac masses are $y\phi\lambda_{i}$ with $\lambda_{i}$ the eigenvalues of
$\mathsf U_{\mathrm{dir}}$, so $\sum m^{4}=y^{4}\phi^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ and the term is $-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$.
It is negative, it is smallest in magnitude at $E$ ($\operatorname{tr}E^{4}=\tfrac14$) and largest at $D$
($\tfrac{7}{12}$), so it prefers $E$ — the one sector that does on every branch.

## The Coefficient at the Two Ends

$$
A(D)=\frac{1}{64\pi^{2}}\Bigl[\frac{269}{12}\lambda_{1}^{2}+86\lambda_{1}\lambda_{2}+92\lambda_{2}^{2}
+32g_{4}^{4}-\frac{7}{3}y^{4}\Bigr],
$$

$$
A(E)=\frac{1}{64\pi^{2}}\Bigl[\frac{71}{4}\lambda_{1}^{2}+70\lambda_{1}\lambda_{2}+92\lambda_{2}^{2}
+24g_{4}^{4}-y^{4}\Bigr],
$$

and the difference, which is the object the direction rule uses,

$$
A(D)-A(E)=\frac{1}{64\pi^{2}}\Bigl[\underbrace{\frac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}}_{\text{scalar}}+\underbrace{8g_{4}^{4}}_{\text{gauge}}-\underbrace{\frac43y^{4}}_{\text{fermion}}\Bigr].
$$

**The competition, in one table.**

| sector | prefers | why |
| --- | --- | --- |
| scalar | $D$ if $\lambda_{1}>0$, $E$ if $\lambda_{1}<0$ | the $\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}$ bracket |
| gauge | $D$ always | $\tfrac{32}{3}$ against $8$, six broken generators against eight but far heavier |
| fermion | $E$ always | $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ is $\tfrac14$ at $E$ against $\tfrac{7}{12}$ at $D$ |

So the loop is not committed to either direction: it prefers $D$ when $8g_{4}^{4}$ beats the scalar bracket
plus $\tfrac43y^{4}$, and $E$ otherwise. At the corpus's $\alpha_{4}=0.058$ one has $8g_{4}^{4}\approx4.25$,
so on the $\lambda_{1}>0$ branch — where the scalar also prefers $D$ — the loop prefers $D$ unless
$y^{4}\gtrsim6g_{4}^{4}+\tfrac{7}{2}\lambda_{1}^{2}+12\lambda_{1}\lambda_{2}$; on the $\lambda_{1}<0$ branch
the scalar's $-\tfrac{34}{3}\lambda_{1}^{2}$ opposes the gauge's $+8g_{4}^{4}$, and the crossover sits at
$\lvert\lambda_{1}\rvert\approx0.5$ for $y\approx1$.

**The statement that survives every choice.** $A>0$ in the phase for every bounded quartic set with a
non-fermion-dominated spectrum, and $A>0$ is what makes the one-loop potential bounded below in the
$\phi\to\infty$ direction at fixed $\mathsf U_{\mathrm{dir}}$. What does *not* survive is a single preferred direction: $A(D)$ and
$A(E)$ are within a few per cent of each other, their ordering is one power of the couplings, and the case's
whole difficulty is that the exponent's coefficient and the tree's energy are of the same order.

## The Three Computations Called "the Coefficient"

**The identity-background number.** $0.0570\lambda_{1}^{2}=9\lambda_{1}^{2}/16\pi^{2}$ is $A$ at
$\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$, i.e. along the trace direction, where the sixteen masses are all
$\tfrac32\lambda_{1}\phi^{2}$ and the connection term vanishes because the identity commutes with everything. It
is the right number for the question "how large is the scalar sector's contribution at equal coupling", and it
is three times a doublet's $3\lambda^{2}/16\pi^{2}$. It is **not** the case's coefficient: at the identity
background there is no direction to choose and no $\lambda_{2}$ dependence, and the number is a ceiling for the
fifteen-direction case, as the parent's article says.

**The direction rule.** The second computation is $A(\mathsf U_{\mathrm{dir}})$ minimised together with $f(\mathsf U_{\mathrm{dir}})$: the vacuum's
energy is $-\tfrac12A(\mathsf U_{\mathrm{dir}})\phi_{*}^{4}$ with $\phi_{*}^{4}=\mu^{4}e^{-1-2(f+B)/A}$, so the direction is
chosen by maximising $A e^{-2(f+B)/A}$. This is the case's own computation and it is neither the identity
number nor the spectrum.

**The spectrum shift.** The third computation is the second derivative of $V_{\text{eff}}$ at the minimum,
which gives the physical masses of the fifteen — a loop-induced mass matrix, of order $A\phi_{*}^{2}$ in size,
with its own eigenvalues. A reader who quotes "the mass" of a fifteen from $A$ has conflated a coefficient of a
logarithm with a curvature. The three numbers differ by powers of $\phi_{*}^{2}$ and by logarithms, and the
article's job is to keep them apart.

## What the Coefficient Is Not

**Not a mass.** It has mass dimension zero — it multiplies $\phi^{4}\ln$ and is made of dimensionless couplings.

**Not a spectrum.** Its inputs are fourth powers of masses, so two spectra with the same $\operatorname{tr}H^{2}$
have the same $A$ and different physics.

**Not scheme-independent.** The finite part $B$ depends on the scheme's constants $c_{i}$; $A$ does not, because
the scheme's constants multiply $k_{i}^{2}$ and not $\ln k_{i}$. So $A$ is a scheme-independent number and the
minimum's location is not.

**Not the parent's.** The parent's coefficient has $\mu_{\Xi}$ inside $H$ and inside $B$; the case's has
$\mu_{\Xi}=0$, so the fifteen's contribution is quartic-squared in the quartics alone and vanishes when the
quartics do. That is why the case's coefficient has a different *shape* and the same *form*.

## Checks

1. $A$ is the sum of three sectors with $n=+1,+3,-4$ and no other field.
2. $\operatorname{tr}H^{2}$ at $D$, $E$ and the identity is $\tfrac{269}{12}\lambda_{1}^{2}+86\lambda_{1}\lambda_{2}+92\lambda_{2}^{2}$,
   $\tfrac{71}{4}\lambda_{1}^{2}+70\lambda_{1}\lambda_{2}+92\lambda_{2}^{2}$ and
   $36\lambda_{1}^{2}+108\lambda_{1}\lambda_{2}+96\lambda_{2}^{2}$.
3. $\operatorname{tr}H^{2}|_{D}-\operatorname{tr}H^{2}|_{E}=\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}$,
   whose sign is $\operatorname{sign}\lambda_{1}$ on the cone.
4. $\sum w_{a}^{2}$ is $\tfrac{32}{3}$ at $D$ and $8$ at $E$; $\sum w_{a}=2(4-(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2})$,
   i.e. $8$ at both and $0$ at the identity.
5. The fermion term is $-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$, i.e. $-\tfrac73y^{4}$ at $D$ and $-y^{4}$ at $E$.
6. $A(D)-A(E)=\bigl[\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}+8g_{4}^{4}-\tfrac43y^{4}\bigr]/64\pi^{2}$:
   scalar and gauge prefer $D$ for $\lambda_{1}>0$, the fermion and (for $\lambda_{1}<0$) the scalar prefer $E$.
7. $0.0570\lambda_{1}^{2}$ is the identity-background value and is a ceiling.
8. $A$ is scheme-independent; the minimum's location is not.

## Summary

The one-loop coefficient of the case is a sum of three sectors: the fifteen's Hessian squared, the fifteen
connections' mass-squared eigenvalues squared, and the fermion trace. Its value depends on the direction through
$\operatorname{tr}H^{2}(\mathsf U_{\mathrm{dir}})$, $\sum w_{a}^{2}$ and $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$; the scalar determinant
always prefers the direction the tree disprefers, the gauge determinant always prefers the one-against-three,
and the fermion determinant always prefers the even split. So the loop's own preference is a competition
between $8g_{4}^{4}$ and the scalar bracket, and it is decided by the size of the quartic, not by the algebra. It is not the identity-background number $0.0570\lambda_{1}^{2}$, which is a ceiling; it is not the
direction rule, which minimises it against $f$; and it is not the spectrum, which is a second derivative at the
minimum. Three computations, three different objects, and the case needs all three kept apart.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $H$ | the fifteen's mass-squared matrix at $\phi=1$ |
| $w_{a}$ | connection mass eigenvalues in units of $g_{4}^{2}\phi^{2}$ |
| $k_{i}$ | the general mass-squared eigenvalue in units of $\phi^{2}$ |
| $A(\mathsf U_{\mathrm{dir}})$, $B(\mathsf U_{\mathrm{dir}})$ | the logarithm's coefficient and the finite part |

## Further Reading

- [The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html). $0.0570\lambda_{1}^{2}$ and its derivation.
- [The One-Loop Coefficient of the Case With No Force](the-one-loop-coefficient-of-the-case-with-no-force.html). The same sector with $g_{4}=0$.
- [The Effective Theory of the Massless-Traceless Case](the-effective-theory-of-the-massless-traceless-case.html). What is done with $A$.
