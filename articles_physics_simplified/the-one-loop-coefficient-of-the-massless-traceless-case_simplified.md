# __The One-Loop Coefficient of the Massless-Traceless Case: $A(\mathsf U_{\mathrm{dir}})$ and the Three Computations It Is Confused With (simplified)__

----> <a href="../articles_physics/the-one-loop-coefficient-of-the-massless-traceless-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coefficient of $\phi^{4}\ln(\phi^{2}/\mu^{2})$ is

$$
A(\mathsf U_{\mathrm{dir}})=\frac{1}{64\pi^{2}}\Bigl(\operatorname{tr}H^{2}+3g_{4}^{4}\sum_{a}w_{a}^{2}-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\Bigr),
$$

a sum of three sectors' fourth powers of masses. It is not $0.0570\lambda_{1}^{2}$ (a ceiling), not the
direction rule, and not the spectrum at the minimum — three different computations with one name.

## The Load-Bearing Ideas

### 1. The three sectors

| sector | $n$ | $k_{i}$ | term |
|---|---|---|---|
| fifteen scalars | $+1$ | $h_{i}$ | $+\operatorname{tr}H^{2}$ |
| fifteen connections | $+3$ | $g_{4}^{2}w_{a}$ | $+3g_{4}^{4}\sum w_{a}^{2}$ |
| four Dirac | $-4$ | $y^{2}\lambda_{i}^{2}$ | $-4y^{4}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ |

### 2. The Hessian's fourth powers

At $\lambda_{2}=0$: $D$ has nine at $\tfrac12\lambda_{1}$, six at $\tfrac76\lambda_{1}$, one at
$\tfrac92\lambda_{1}$; $E$ has eight at $\lambda_{1}$, eight at $3\lambda_{1}$; the identity has sixteen at
$\tfrac32\lambda_{1}$. So

$$
\operatorname{tr}H^{2}\big|_{D}=\tfrac{269}{12}\lambda_{1}^{2}+86\lambda_{1}\lambda_{2}+92\lambda_{2}^{2},
\quad
\operatorname{tr}H^{2}\big|_{E}=\tfrac{71}{4}\lambda_{1}^{2}+70\lambda_{1}\lambda_{2}+92\lambda_{2}^{2},
\quad
\operatorname{tr}H^{2}\big|_{\mathbb 1}=36\lambda_{1}^{2}+108\lambda_{1}\lambda_{2}+96\lambda_{2}^{2}.
$$

### 3. The connection eigenvalues

At $D$: six at $\tfrac43$, nine at $0$. At $E$: eight at $1$, seven at $0$. So

$$
\sum w_{a}^{2}\big|_{D}=\tfrac{32}{3},\qquad \sum w_{a}^{2}\big|_{E}=8,
\qquad \sum w_{a}=2\bigl(4-(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2}\bigr)=8 \ \text{at every traceless }\mathsf U_{\mathrm{dir}} .
$$

Only the sum of squares is direction-dependent, and it is larger at $D$: six broken generators against eight,
but each four-thirds against one. The sum itself is direction-blind and vanishes at the identity, where nothing
is broken.

### 4. The coefficient at the two ends

$$
\begin{aligned}
A(D)&=\frac{1}{64\pi^{2}}\Bigl[\tfrac{269}{12}\lambda_{1}^{2}+86\lambda_{1}\lambda_{2}+92\lambda_{2}^{2}+32g_{4}^{4}-\tfrac73y^{4}\Bigr],\\
A(E)&=\frac{1}{64\pi^{2}}\Bigl[\tfrac{71}{4}\lambda_{1}^{2}+70\lambda_{1}\lambda_{2}+92\lambda_{2}^{2}+24g_{4}^{4}-y^{4}\Bigr].
\end{aligned}
$$

$$
A(D)-A(E)=\frac{1}{64\pi^{2}}\Bigl[\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}+8g_{4}^{4}-\tfrac43y^{4}\Bigr] .
$$

Three sectors, three answers: the scalar prefers $D$ when $\lambda_{1}>0$ and $E$ when $\lambda_{1}<0$; the
gauge always prefers $D$; the fermion always prefers $E$. So the loop prefers $D$ when $8g_{4}^{4}$ beats the
scalar bracket plus $\tfrac43y^{4}$ — at $g_{4}=0.854$ that is $4.25$ against a few tenths.

### 5. The three computations, kept apart

- **$0.0570\lambda_{1}^{2}$** is $A$ at $\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$: sixteen degenerate masses
  $\tfrac32\lambda_{1}\phi^{2}$, no gauge term, no direction. It is three times a doublet's
  $3\lambda^{2}/16\pi^{2}$, and it is a ceiling.
- **The direction rule** maximises $A e^{-2(f+B)/A}$: a comparison of $A$ across directions against $f$.
- **The spectrum shift** is $\partial^{2}V_{\text{eff}}$ at the minimum: loop-induced masses of order
  $A\phi_{*}^{2}$. Neither a coefficient nor a logarithm.

### 6. What $A$ is not

- Not a mass: dimension zero.
- Not a spectrum: two spectra with the same $\operatorname{tr}H^{2}$ give the same $A$.
- Not scheme-dependent: the scheme constants multiply $k_{i}^{2}$, and $A$ carries $\ln k_{i}$; so $A$ is
  scheme-independent and the minimum's location is not.

## Checks

1. Three sectors, $n=+1,+3,-4$, nothing else.
2. Traces of $H^{2}$ at $D$, $E$, $\mathbb 1$ as above.
3. $\sum w^{2}=32/3$ at $D$, $8$ at $E$; $\sum w=8$ at both, $0$ at the identity.
4. Fermion term $-\tfrac73y^{4}$ at $D$, $-y^{4}$ at $E$: it prefers $E$.
5. $\Delta A=\tfrac{14}{3}\lambda_{1}^{2}+16\lambda_{1}\lambda_{2}+8g_{4}^{4}-\tfrac43y^{4}$: scalar sign $=\operatorname{sign}\lambda_{1}$, gauge $+$, fermion $-$.
6. $A$ is scheme-independent.

## One-Sentence Version

$A$ is the sum of three sectors' mass-fourth-powers, direction-dependent through the Hessian, the connection
sum of squares and the fermion trace, scheme-independent, and regularly confused with a ceiling, a rule and a
spectrum — and the fact that the scalar prefers the direction the tree disprefers while the gauge prefers the
other one is the origin of the case's whole difficulty.
