# __The Eikonal of Four Carriers: One Phase and Three Transport Rules__

----> <a href="../articles_physics/the-eikonal-of-four-carriers-one-phase-and-three-transport-rules.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is a simplified version. -->

**Claim.** The eikonal phase is one function for all four carriers, obeying the same Hamilton–Jacobi equation. The transport is not one: a massless vector keeps two polarisations, a massive one keeps three and loses the longitudinal component at order $\varepsilon_{\mathrm{ad}}$, a Dirac field transports a spin density and a scalar only a current. The corner's exactness belongs to the scalar alone.

$$
\boxed{\;
\text{scalar}:1,
\qquad
\text{Dirac}:2,
\qquad
\text{massless vector}:2,
\qquad
\text{massive vector}:3
\;}
$$

## The Load-Bearing Ideas

### 1. One ansatz for four carriers

Write each field as $a(x)e^{\frac{2\pi iS(x)}{h}}$, with a slowly varying amplitude and a rapidly varying phase. The phase gradient is the momentum, $\partial_\mu S=p_\mu$, and the leading-order equation is the same for all four carriers.

### 2. The phase equation is universal

To leading order in $\frac{h}{2\pi}$ every carrier gives $g^{\mu\nu}\partial_\mu S\partial_\nu S=m^2c^2$, with $m=0$
for the photon and gluon. The mass and the spin enter only at the next order, so the phase does not know
which carrier it belongs to. The universality is of the equation's form, not of its solution:
$(\partial S-eA)^{2}=m^{2}c^{2}$ contains the charge and the mass, so a scalar and a photon share a phase
only when those agree.

### 3. Three transports

The number of transport equations equals the number of components that can vary along the ray: the scalar
contributes one, the spinor a matrix, the massless vector a parallel transport, the massive vector three.
| carrier | on-shell components | transported quantity | closes? |
|---|---|---|---|
| scalar | $1$ | current $a^2\partial S$ | yes |
| Dirac | $2$ | spin density | no |
| massless vector | $2$ | transverse polarisation | yes |
| massive vector | $3$ | three polarisations | no |

The transport is the next order in the expansion, and it depends on the carrier's spin structure.

### 4. The vector loses the longitudinal mode

A massive vector has three polarisations and a massless one has two. The longitudinal polarisation vector is $\epsilon_L^\mu\sim k^\mu/m$, and its emission amplitude is suppressed by $m/E$, which is $\varepsilon_{\mathrm{ad}}$. At leading eikonal order the massive vector transports like a massless one.

### 5. The Dirac field transports spin

The spinor's amplitude is a spinor, and the transport propagates the spin density along the ray. The leading
term is classical spin precession; the field gradient couples to the spin through the same commutator that
gives the spin–orbit half, and the leading eikonal drops it. The dropped term is the commutator coupling to
the spin, so the spinor's eikonal error is of order $\varepsilon_{\mathrm{ad}}/2$, not merely $\varepsilon_{\mathrm{ad}}$ .

### 6. The scalar closes

The scalar's amplitude is one complex number, and its transport is one real equation for the modulus: $\partial_\mu(a^2\partial^\mu S)=0$. There is no leftover component, so the equation closes on the ansatz and the eikonal is exact at leading order in $\frac{h}{2\pi}$.

### 7. The refusal

The corner refuses a universal transport and a universal polarisation count. The phase is one function; the transport is four. Using the scalar's transport for a vector or a spinor is wrong at order $\varepsilon_{\mathrm{ad}}$, and the counts $1,2,2,3$ are the carriers' own.

## What Is Not Claimed

- It does not derive the eikonal approximation; it compares the four carriers' transports.
- It does not claim the four transports are unrelated; they share the same phase.
- It does not claim the scalar is the only carrier with an eikonal; it is the only one whose transport closes.
- It does not claim exactness for the full quantum theory; exactness is at leading order in $\frac{h}{2\pi}$.

## Five-Sentence Summary

1. The eikonal phase obeys one Hamilton–Jacobi equation for all four carriers.
2. The transport equation depends on the carrier's spin and polarisation.
3. The scalar's transport is one conservation law and closes.
4. The Dirac and vector transports are matrix equations, truncated at leading order in $\varepsilon_{\mathrm{ad}}$.
5. The massive vector's third polarisation survives only at order $\varepsilon_{\mathrm{ad}}$.

## One-Sentence Version

The eikonal gives one phase and four transports, and its exactness belongs to the scalar because only the scalar's transport closes on a single amplitude.

## What This Simplification Omits

- The eikonal derivation, the spin-transport matrix, the Goldstone equivalence, and the further reading.

Kept: the ansatz; the universal phase equation; the transport table; the longitudinal suppression; the spin transport; the scalar closure; the two refusals.
