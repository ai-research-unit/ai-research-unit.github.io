# __The Chain of the Massless-Traceless Case: A Gaussian With Zero Modes and the Determinant That Needs the Loop (simplified)__

----> <a href="../articles_physics/the-chain-of-the-massless-traceless-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The chain is the parent's, but its scalar Gaussian has no gap in fifteen directions. At
$\bar\Xi=0$ the Hessian is $\operatorname{diag}(0,\dots,0,4\mu_{s})$, so the scalar determinant factorises into
fifteen massless factors and one massive one, and the massless factor is both infrared-divergent and
field-independent. The one-loop potential is therefore not a correction to a mass term but the first object that
depends on the amplitude.

## The Load-Bearing Ideas

### 1. The functional is the parent's

Six measures, one source per carrier, the Faddeev–Popov insertion; the only change inside $S$ is the missing
$\mu_{\Xi}\operatorname{tr}\Xi^{2}$.

### 2. The fermion step

$$
\det\bigl(\mathbf{D}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1\bigr)\ \longrightarrow\ \det(\mathbf{D})
\ \text{at }\Xi=0 .
$$

Unchanged in form, because neither Yukawa row moved.

### 3. The scalar Gaussian

$$
S^{(2)}=\int\eta\bigl(-D^{2}+H(\bar\Xi)\bigr)\eta,
\qquad
H(0)=\operatorname{diag}\bigl(\underbrace{0,\dots,0}_{15},4\mu_{s}\bigr),
$$

so

$$
\det\bigl(-D^{2}+H(0)\bigr)=\det(-D^{2})^{15}\det(-D^{2}+4\mu_{s}).
$$

### 4. The massless determinant is divergent and trivial

$\ln\det(-D^{2})$ carries no scale and no field dependence. Its infrared divergence is removed by the
regularisation and it contributes to no physical quantity. It is a bookkeeping artefact of the Gaussian.

### 5. The reorganisation

In a massive theory the loop expansion is organised about a gap $\mu_{\Xi}$. Here there is no gap: the quartics
are marginal, the classical potential is scale invariant, and the one-loop term is the first term that depends
on the amplitude at all. That is why the central computation *generates* rather than *corrects*.

### 6. The expansion parameter

The quartics over $16\pi^{2}$, with $\alpha_{4}/\pi=1.85\%$ at $M_{\mathrm{VR}}$ and falling as the energy
rises. Small enough that one loop is a good approximation; the two-loop term is a correction.

### 7. What the counting does not fix

Whether the one-loop term has a minimum, and where. That is a question about the coefficients, answered by the
determinant.

### 5. The free determinant is a constant

At $\Xi=0$ the operator is $-\partial^{2}$ on sixteen components, so the determinant is field-independent up to
the volume factor $V^{-16}$: it cancels between configurations and contributes nothing to the differences the
case studies.

### 6. The flat volume is the logarithm

The integral over the flat direction is $\int d\ln\phi$, and $A\ln(\phi^{2}/\mu^{2})$ is exactly that
integral. So "the flat volume" and "the logarithm" are two names for one object: the flat direction is flat
classically and logarithmically curved at one loop.

## Checks

1. Only the $\mu_{\Xi}$ term is missing from $S$.
2. The Hessian at the origin is $(0\times15,\,4\mu_{s})$.
3. The determinant factorises; the massless factor is field-independent.
4. The loop expansion is organised by the quartics, not by a mass.

## One-Sentence Version

Fifteen massless determinants contribute nothing and one massive determinant contributes a constant; what
remains is the background-dependent determinant that generates the scale.
