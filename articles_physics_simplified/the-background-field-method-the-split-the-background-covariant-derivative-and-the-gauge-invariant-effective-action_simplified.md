# __The Background-Field Method: The Split, the Background Covariant Derivative and the Gauge-Invariant Effective Action (simplified)__

----> <a href="../articles_physics/the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The ordinary effective action $\Gamma[\tilde A]$ is not gauge invariant — it depends on $\xi$ — so a number extracted from it must be shown gauge-independent afterwards. The background-field method computes a different functional, $\Gamma[\tilde B]$, invariant under **background** transformations by construction, in which the coupling's renormalisation is the background field's wavefunction renormalisation: one self-energy gives the coefficient whole.

## The Load-Bearing Ideas

### 1. The split is exact, because connections live on an affine space

$\tilde A=\tilde B+\tilde a$ is not an expansion: the difference of two connections is a tensor. **In the algebra this is literal** — the connection is $\mathfrak{k}$-valued and $\mathfrak{k}$ is a vector space, so the sum of two connections is a connection, with no exponential and no geodesic. That simplicity is real and it is the framework's.

The split is not a split of the group ($\tilde B$ and $\tilde a$ are not subgroup and coset), and $\tilde B$ is not the classical field of the Legendre transform: it is a fixed external configuration, not integrated.

### 2. The gauge-fixing term's form is forced

$$
\mathcal L_{\mathrm{gf}}=\frac{1}{2\xi}\big\langle\tilde D(\tilde B)\tilde a,\ \tilde D(\tilde B)\tilde a\big\rangle ,
\qquad
\tilde D(\tilde A)=\tilde D(\tilde B)+\mathrm{ad}_{\tilde a}.
$$

Two requirements pull apart: the fixing must involve the fluctuation alone (or it fixes the background's gauge and destroys the invariance), and it must be background-covariant (or it transforms inhomogeneously). The only term satisfying both is built from $\tilde D(\tilde B)\tilde a$ with
$$
\tilde B\mapsto\tilde U\tilde B\tilde U^{-1}+\tilde U\partial\tilde U^{-1},
\qquad
\tilde a\mapsto\tilde U\tilde a\tilde U^{-1}.
$$
The fixing is not a convenience; it is the unique term of the required type.

### 3. What is invariant, precisely

$$
\Gamma[\tilde B]=-i\frac{1}{2\pi}\log Z[\tilde B],\qquad
Z[\tilde B]=\int\mathcal{D}\tilde a\,e^{i\theta_{\mathrm{act}}[\tilde B+\tilde a]+i\theta_{\mathrm{gf}}+i\theta_{\mathrm{ghost}}},
$$

is invariant under the **simultaneous** transformation of $\tilde B$ and $\tilde a$ — not under $\tilde B$ alone. The ordinary $\Gamma[\tilde A]$ is invariant under nothing: it depends on $\xi$ and on the gauge choice. The corpus must never write "the effective action is gauge invariant".

The two functionals differ off shell by an equation-of-motion term and agree on shell. So the method's $S$-matrix numbers are trustworthy and its effective *potential* is not the ordinary one — the potential is off shell, and its gauge dependence is the Nielsen identity's.

### 4. The Ward identity, and the economy

$$
Z_g\,Z_B^{1/2}=1\quad\Longleftrightarrow\quad Z_g=Z_B^{-1/2}.
$$

In ordinary quantisation $Z_g=Z_1Z_3^{-3/2}$ and the beta function is assembled from three constants. In the background method the invariance forbids a separate vertex renormalisation, so one self-energy gives the coefficient. The identity does not say the two self-energies are equal: the ordinary transverse part is $-\frac53C_A$ and the background one $\frac{11}{3}C_A$, and the difference is exactly the $2C_A$ the vertex supplies. The background self-energy is the whole coefficient, the ordinary one a proper part of it.

### 5. The instance, cited not rewritten

[The Background-Field Gauge](../articles_physics/the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.html) does the computation: $\Pi^{BB}|_{\mathrm{pole}}=\frac{11}{3}C_A\frac{g^2}{16\pi^2}\frac{1}{\bar\epsilon}$, $Z_B=1-\frac{11}{3}C_A\frac{g^2}{16\pi^2}\frac{1}{\bar\epsilon}$, $b_0=\frac{11}{3}C_A$, ghost share $\frac16C_A$, and the reconciliation with $\frac53C_A+2C_A$. This article adds the four statements the instance uses: the split's affine origin, the fixing's forced form, the invariance's scope, and the identity's content. The coefficient now has three independent routes — ordinary sum, background self-energy, NSVZ theorem — and their agreement is the corpus's strongest one-loop check.

## What the Article Does Not Claim

- It does not make the ordinary $\Gamma$ gauge invariant; it computes a different functional.
- It does not claim the background method removes gauge dependence from intermediate steps — the $\xi$-cancellation is the Ward identity's work, not a triviality.
- It does not extend to a background that is not a connection (it needs $\tilde D(\tilde B)$ and $\tilde B$'s transformation law).
- It does not give the effective potential's gauge dependence; that is the Nielsen identity's and the Standard Model pack's.
- It does not recompute $\frac{11}{3}C_A$.

## Five-Sentence Summary

1. The ordinary effective action is gauge dependent, so the background-field method computes instead a functional of a fixed background that is invariant by construction.
2. The split into background and fluctuation is exact because connections live on an affine space — literally so in the algebra, where the connection is a vector-space element.
3. The gauge fixing must use only the fluctuation and must be covariant, and the unique term of that type is the one built from the background covariant derivative.
4. Background invariance forces $Z_g=Z_B^{-1/2}$, so a single self-energy gives the one-loop coefficient, and the corpus's instance spends that on $\frac{11}{3}C_A$.
5. What the method does not do is make the ordinary effective action invariant or give the effective potential's gauge dependence.

## One-Sentence Version

The background-field method splits an affine connection into a fixed background and a fluctuation, fixes the fluctuation covariantly, and computes an effective action invariant under background transformations in which the coupling's constant is the background field's wavefunction — one self-energy for the whole coefficient.

## What This Simplification Omits

- The full argument that the two effective actions differ by an equation-of-motion term.
- The ghost sector's construction under the background fixing, and its share of the number.
- The algebraic witness at the rung's trace.
- The three-route agreement on $\frac{11}{3}C_A$, at its full length.
- The summary-of-notation table and the further reading.
