# __The Chain of the Case With No Force: Three Gaussians and One Yukawa Determinant (simplified)__

----> <a href="../articles_physics/the-chain-of-the-case-with-no-force.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The generating functional reduces to three Gaussian integrals and one determinant: the connections and the ghosts integrate out to constants, the fermions integrate out exactly to $\det M(\Xi)$, and the scalar integral remains, weighted by that determinant.

$$
Z=\bigl[Z_{\mathrm{conn}}\bigr]^{15}\det(\Box)^{15}\int\mathcal D\Xi\;e^{\,i\!\int\mathcal L_{\Xi}}\;\det M(\Xi),
\qquad M(\Xi)=\mathbf{D}_{\partial}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1 .
$$

## The Load-Bearing Ideas

### 1. Why the kernel is block diagonal

A two-point structure pairs two fields, and the census admits no structure pairing a connection with a fermion, a connection with a scalar, or a fermion with a scalar. So the four blocks integrate independently.

| block | integrates to |
|---|---|
| fifteen connections | $[Z_{\mathrm{conn}}]^{15}$, a constant |
| fifteen ghosts | $\det(\Box)^{15}$, a constant |
| eight Weyl fields | $\det M(\Xi)$ |
| scalar | an integral, kept |

The absence of mixing is the no-Proca result read at the level of the quadratic form: the $A$–$\Xi$ mixing that would mass a vector is exactly what is missing.

### 2. The gauge sector leaves a constant

$$
Z_{\mathrm{conn}}=\int\mathcal DA\;e^{\,i\!\int\bigl(\frac14\sum_a F_a^2-\frac{1}{2\zeta}(\partial\cdot A_a)^2\bigr)} .
$$

It depends on no case field, so it multiplies every correlator by the same factor; $\zeta$ drops out of the physical part; the ghost determinant cancels the longitudinal overcount. One should not say it "does nothing" — it does the bookkeeping that makes the thirty-mode count right. What it does not do is contribute a functional of $\Xi$.

### 3. The one nontrivial object

Four properties of $M(\Xi)$, each a statement about the case:

- **Linear, no constant part**: no bare mass, so $M(0)=0$ and the fermions are massless in the vacuum.
- **Splits $15+1$ exactly**: one Yukawa structure on the traceless part, one on the trace — which is why the block carries two constants.
- **Closes as a local functional only for constant backgrounds**: for $\Xi(x)$ the determinant is not a local exponential without the derivative expansion.
- **Reduces to the free Weyl determinant at $y=y'=0$.**

It is the only carrier whose integral is not a constant, because it is the only coupling between two sectors that survives the value.

### 4. Exact for prescribed $\Xi$, not solved

The fermion integral is exact *for a prescribed $\Xi$*. The remaining $\Xi$ integral cannot be done exactly. What is exact is the reduction, not the answer — and $\det M$ is not a one-loop truncation, it is the whole fermion determinant.

### 5. What the functional holds

Two source arguments, not three: the connection sources have been Gaussian-integrated away and do not reach the other carriers. No gauge loop appears (the gauge Gaussian is a constant), and no mixed diagram (nothing mixes the carriers).
