# __The Ray Limit of a Free Field Is Exact for a Plane Wave and Wrong by $\varepsilon_{\mathrm{ad}}$ for a Packet__ (simplified)

----> <a href="../articles_physics/the-ray-limit-of-a-free-field-is-exact-for-a-plane-wave-and-wrong-by-epsilon-for-a-packet.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** With zero curvature the transport equation is trivial and the polarisation is constant along a straight ray, so a plane wave is reproduced exactly at every order. The entire remainder is the diffraction of a packet, of order $\varepsilon_{\mathrm{ad}}$. At $L=2.468\,312\times10^{32}$ the electron gives $\varepsilon_{\mathrm{ad}}=9.5326\times10^{21}/(2\pi\times2.468\,312\times10^{32})=6.1\times10^{-12}$, and that single number is the whole budget.

$$
\boxed{\;\text{plane wave}:\ \text{remainder}=0;\qquad
\text{packet}:\ \text{remainder}=\mathcal O(\varepsilon_{\mathrm{ad}})=6.1\times10^{-12}.\;}
$$

## The Load-Bearing Ideas

### 1. Two equations from one substitution

$$
\phi=A(x)e^{iS(x)/\varepsilon_{\mathrm{ad}}},
\qquad
k_{\imath}=\partial_{\imath} S,
$$

give the dispersion $k^{2}-m^{2}=0$ at order $\varepsilon_{\mathrm{ad}}^{-2}$ and the transport equation
$k\cdot\partial A+\tfrac12(\partial\cdot k)A=0$ at order $\varepsilon_{\mathrm{ad}}^{-1}$. The corner is the statement that the
first equation is the whole story.

### 2. In a free theory the transport is trivial

The dispersion has no $x$-dependence, so $k_{\imath}$ is constant along the ray, $\partial\cdot k=0$, and

$$
k\cdot\partial A=0 .
$$

The envelope is constant along the ray and the polarisation does not rotate. That is why the corner needs no
connection here: there is nothing to parallel-transport against.

### 3. A plane wave is exact, not approximate

For constant $A$ and $S=k\cdot x$ the ansatz is the exact solution. The remainder is zero at every order, because
there is no dropped term to estimate. The corner is an identity on this class of solutions.

### 4. A packet is where the error lives

For a packet of width $w$ the dropped $\nabla^{2}A$ gives an amplitude error of order

$$
\frac{1}{k^{2}w^{2}}=\left(\frac{\lambda}{2\pi\,w}\right)^{2}=(2\pi\varepsilon_{\mathrm{ad}})^{2},
$$

and a phase error of order $\varepsilon_{\mathrm{ad}}$. The corner's budget is the phase: $2\pi\varepsilon_{\mathrm{ad}}=3.8\times10^{-11}$ rad
for the electron at $L=2.468\,312\times10^{32}$.

The Fresnel number is the same statement in the apparatus:
$N_F=a^{2}/(\lambda L)=4.2\times10^{7}$ for $a=2.468\,312\times10^{31}$ and $L=2.468\,312\times10^{32}$, so the geometric error is
$1/N_F=2.4\times10^{-8}$. The two parameters agree when the aperture is comparable to the apparatus.

### 5. The external numbers

| carrier | $\lambda_m$ | $\varepsilon_{\mathrm{ad}}$ at $L$ |
|---|---|---|
| electron | $9.5326\times10^{21}$ | $6.1\times10^{-12}$ |
| proton | $5.1835\times10^{18}$ | $3.3\times10^{-15}$ |
| top | $2.8139\times10^{16}$ | $1.8\times10^{-17}$ |

The corner is better for heavier carriers, for the same reason the non-relativistic corner is: the mass is the
theory-side scale.

### 6. The transport equation is trivial when the ray is straight

$$
A(x)=a(x)\,e^{i\Phi(x)/\varepsilon_{\mathrm{ad}}},
\qquad
\partial\cdot\left(a^{2}\,\partial\Phi\right)=0 .
$$

With $\partial\Phi$ constant — which it is when no curvature bends the ray — the transport equation becomes
$\partial\Phi\cdot\partial(a^{2})=0$: the amplitude is constant along the ray and unconstrained across it. No
focusing, because focusing needs neighbouring rays to converge, and convergence is curvature.

The polarisation is constant too, since with $F=0$ there is no birefringence. For a plane wave every correction
vanishes; the whole remainder is the packet's diffraction, $O(\varepsilon_{\mathrm{ad}})$.

## What the Article Does Not Claim

- It does not claim the corner is uniformly good; it is exact on plane waves and approximate on packets.
- It does not claim the packet error is a defect of the layer; it is a property of the object.
- It does not claim $\varepsilon_{\mathrm{ad}}$ and $1/N_F$ are the same parameter; they agree when $a\sim L$.
- It does not claim the polarisation rotates; with no connection it cannot.

## Five-Sentence Summary

1. The eikonal substitution gives a dispersion and a transport equation.
2. In a free theory the transport equation says the envelope is constant along a straight ray.
3. A plane wave is therefore reproduced exactly, with no remainder at any order.
4. A packet diffracts, and the diffraction is of order $\varepsilon_{\mathrm{ad}}$.
5. For the electron at $L=2.468\,312\times10^{32}$ that number is $6.1\times10^{-12}$, and it is the corner's whole budget.

## One-Sentence Version

The ray limit is exact for a plane wave because a free transport equation is trivial, and wrong by $\varepsilon_{\mathrm{ad}}=6.1\times10^{-12}$ for a packet, because a packet is the only object with an envelope to diffract.

## What This Simplification Omits

- The conventions preamble, the bicharacteristic derivation, the curved-background comparison, the applications to beams and interference, the six checks, the notation table and the further reading.

Kept: the two eikonal equations; the trivial transport; the exact plane wave; the packet's $(2\pi\varepsilon_{\mathrm{ad}})^{2}$ and $\varepsilon_{\mathrm{ad}}$ errors; the Fresnel number; the table of carriers.
