# __The Chain of the Degenerate-Scalar Case: A Gaussian Without Zero Modes and a Determinant That Splits at One Loop (simplified)__

----> <a href="../articles_physics/the-chain-of-the-degenerate-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The chain is the parent's with a one-determinant Gaussian. The scalar operator is
$-\Box+\mu_{\Xi}$ on sixteen components, so the free Gaussian is the sixteenth power of one scalar Gaussian,
no zero mode exists, and no infrared regulator is needed. The vertices are the parent's seven types.

## The Load-Bearing Ideas

### 1. The generating functional

$$
Z[J,\bar\eta,\eta]=\int\mathcal D A\,\mathcal D\xi\,\mathcal D\bar\xi\,\mathcal D\Xi\;
e^{\,iS_{\mu_{s}=0}+i\int(J\Xi+\bar\eta\xi+\bar\xi\eta+A\cdot J_{A})}.
$$

Same sources, same measure, same ghost sector. One quadratic operator changed.

### 2. The free Gaussian

$$
Z_{0,\mathrm{scalar}}
=\bigl[\det(-\Box+\mu_{\Xi})\bigr]^{-1/2\,\times\,16}
=\bigl[\det(-\Box+\mu_{\Xi})\bigr]^{-8}.
$$

The sixteenth power counts the components; the eighth power is what a real scalar's Gaussian contributes. In
the parent it is
$[\det(-\Box+\mu_{\Xi})]^{-15/2}[\det(-\Box+\mu_{\Xi}+4\mu_{s})]^{-1/2}$: two determinants and a mass ratio,
which the case does not have.

### 3. No zero mode

$\mu_{\Xi}>0$, so $-\Box+\mu_{\Xi}$ has no kernel and the determinant needs no zero-mode subtraction. No
infrared regulator, no zero-mode projection, no choice of vacuum — the three obstructions of the massless
leaves are absent together.

### 4. Where the factorisation holds

A scalar loop sums over sixteen equal masses, so it factorises:

$$
\sum_{a=1}^{16}(\text{group factor})_{a}\times I(\mu_{\Xi})=(\text{trace over the sixteen})\times I(\mu_{\Xi}).
$$

It stops holding where a quartic vertex enters, because the quartic's group factor is not a single trace — that
is where the $\mathbf{15}\oplus\mathbf{1}$ split appears in the functional.

### 5. The one-loop potential, and its second derivative

$$
V_{1}=\frac{1}{64\pi^{2}}\sum_{a}\bigl(M^{2}_{a}\bigr)^{2}
\Bigl(\ln\frac{M^{2}_{a}}{\mu^{2}}-\frac32\Bigr).
$$

At a nonzero background this gives the existing $0.0570\lambda_{1}^{2}$ coefficient. At $\Xi=0$ all eigenvalues
are $\mu_{\Xi}$, and the case's object is not $V_{1}$ but $\partial^{2}V_{1}$, the mass matrix. The two are
different computations: one asks whether another vacuum is better, the other asks whether the degeneracy
survives.

## What This Simplification Omits

- The checks list, the notation table, the determinant's factorisation and the background expansion, and further reading.

Kept: the generating functional; the free Gaussian; no zero mode; where the factorisation holds; the one-loop potential, and its second derivative.
