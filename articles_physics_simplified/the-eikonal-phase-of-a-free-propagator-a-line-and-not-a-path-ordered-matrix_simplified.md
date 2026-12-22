# __The Eikonal Phase of a Free Propagator: A Line and Not a Path-Ordered Matrix__ (simplified)

----> <a href="../articles_physics/the-eikonal-phase-of-a-free-propagator-a-line-and-not-a-path-ordered-matrix.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The eikonal phase is $e^{ip\cdot x}$, a number, because there is no connection to order along the path. The corner's object is one-dimensional where the strong sector's is $\mathrm{SU}(3)$-valued, and the only structure the phase carries is the constant polarisation it transports.

$$
\boxed{\;W_{\mathrm{free}}=e^{ip\cdot x}\in\mathrm{U}(1)
\qquad\text{against}\qquad
W_{\mathrm{QCD}}=\mathcal P\exp\left(ig_s\oint A_{\imath}\mathrm dx_{\imath}\right)\in\mathrm{SU}(3).\;}
$$

## The Load-Bearing Ideas

### 1. The phase is the pole's residue

$$
G(x-y)=\int \mathrm d^{4}p\,\frac{e^{-ip\cdot(x-y)}}{p^{2}-m^{2}+i\epsilon}.
$$

At short wavelength the integral is dominated by the pole, and the stationary-phase line is straight because the free
action $p\cdot(x-y)$ is linear. The result is a phase and a direction.

### 2. Path ordering needs non-commuting factors

A Wilson line is ordered because the gluon field at different points does not commute with itself. With one factor,
or with no field at all, the product is ordered vacuously. Here $A_{\imath}=0$ and $g_s=0$, so the line is $1$.

### 3. The dimension count is the content

| object | group | entries | here |
|---|---|---|---|
| eikonal phase | $\mathrm{U}(1)$ | $1$ | $e^{ip\cdot x}$ |
| Wilson line | $\mathrm{SU}(3)$ | $9$ | $1$ |
| Aharonov–Bohm | $\mathrm{U}(1)$ | $1$ | no potential |
| Berry phase | $\mathrm{U}(1)$ | $1$ | no loop |

The surplus in the second row — eight generators, nine entries — is the interaction the ray deleted.

### 4. The accumulated phase is the corner's number

$$
\Phi=\frac{2\pi L}{\lambda_m}=\frac1\varepsilon_{\mathrm{ad}}
=1.6\times10^{11}
$$

for the electron at $L=6.19\times10^{32}$: the number of reduced carrier wavelengths in the apparatus, equal to $pL$ when
$p=m$. It is large, and it is what the eikonal expansion is in.

### 5. Three phases and why two are absent

The Aharonov–Bohm phase needs a flat but non-zero potential; the layer has no potential at all. The Berry phase needs
a parameter loop; the layer has no varying parameter. The eikonal phase is dynamical, and it is the only one present.

### 6. What the phase carries

A direction, a magnitude and a polarisation. The polarisation is the little-group label and it does not rotate,
because there is no connection. That is the whole object: a line, a phase, and a constant vector.

### 7. The stationary phase is exact for a quadratic action

$$
K(x,x')=\left(\frac{m}{2\pi i T}\right)^{3/2}
\exp\!\left(i\frac{m|\mathbf x-\mathbf x'|^{2}}{2T}\right).
$$

For a quadratic action the stationary-phase evaluation is the integral, not an approximation to it, and the Van Vleck
factor depends only on the endpoints. So the phase of the free propagator *is* the classical action, with no
correction at any order.

An interacting theory's same formula carries a series: the determinant's logarithm is one loop, the cubic terms two
loops, each term a diagram. The layer's series stops at the first term, for the same reason its diagram is empty.

## What the Article Does Not Claim

- It does not claim the Wilson line is trivial in QCD; it is trivial here because the field is absent.
- It does not claim the eikonal approximation is bad here; it is exact for a plane wave.
- It does not conflate the free phase with a flat connection; there is no connection.
- It does not claim the phase is unobservable; two paths interfere and the phase is the argument.

## Five-Sentence Summary

1. The free propagator's short-wavelength limit is a phase along a straight line.
2. The phase is a $\mathrm{U}(1)$ number because there is no connection to order along the path.
3. The strong sector's Wilson line is an $\mathrm{SU}(3)$ matrix because the gluons do not commute.
4. The dimension count — one entry against nine — is the interaction the ray deleted.
5. The accumulated phase is $2\pi L/\lambda_m=1.6\times10^{11}$ for the electron at $L=6.19\times10^{32}$, the
   reciprocal of $\varepsilon_{\mathrm{ad}}$.

## One-Sentence Version

The free eikonal phase is a single $\mathrm{U}(1)$ number along a straight line rather than an $\mathrm{SU}(3)$ path-ordered matrix, and the missing matrix is exactly the interaction.

## What This Simplification Omits

- The conventions preamble, the three-link chain, the stationary-phase derivation, the neighbouring-phases section, the effective-theory section, the six checks, the notation table and the further reading.

Kept: the pole-dominated propagator; the vacuous ordering; the dimension table; the accumulated phase; the three absent phases; what the phase carries.
