# __Lattice Connection Theory and the Biquaternion Path Integral (simplified)__

----> <a href="../articles_physics/lattice-connection-theory-and-the-biquaternion-path-integral.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The lattice is the regulator that turns the biquaternion path integral into a finite-dimensional integral: the link variable is the parallel transporter and, for the algebra's compact factor, a unit quaternion,

$$
\tilde{U}_{\imath}(n)=\exp\bigl(ia\kappa\mathcal{A}_{\imath}(n)\bigr)\in\mathrm{SU}(2)=\{Q\in\mathbb{B}_H:Q\bar{Q}=e_t\},
$$

with $a$ the lattice spacing, $\kappa$ the coupling, $\mathcal{A}_{\imath}$ the continuum connection at the site $n$, and $\mathbb{B}_H=\mathrm{span}_\mathbb{R}\{e_t,\vec{e}_x,\vec{e}_y,\vec{e}_z\}$ the real-quaternion subspace — the unit quaternions being a three-sphere embedded in the algebra.

The continuum object $Z=\int\mathcal{D}\mathcal{A}\exp(i\theta_{\mathrm{ym}})$ is not an integral in the sense of measure theory: $\mathcal{D}\mathcal{A}$ denotes a limit of products of finitely many ordinary integrals, and the limit is not known to exist without a regulator.

## The Load-Bearing Ideas

### 1. The lattice supplies the three things a regulator needs

| Requirement | What the lattice gives |
|---|---|
| finitely many field components | finitely many sites in a finite box |
| finite integrals | a group-valued variable on each link drawn from a compact group |
| invariance of the regulated action | an action built from closed loops, hence invariant |
| a controlled continuum limit | $a\to0$ with the physical scale fixed |

The measure is the finite product of compact-group integrals,

$$
Z=\int\prod_n\prod_{\imath=0}^{3}dU_{\imath}(n)\exp\bigl(-\tfrac{2\pi}{h}S_W[\tilde{U}]\bigr),\qquad dU=\frac{1}{2\pi^2}\sin^2\theta\,d\theta\,d\Omega(\vec{u}),\qquad \int dU=1,
$$

with $dU_{\imath}(n)$ the Haar measure on $\mathrm{SU}(2)$ normalised to unit total mass, in angular coordinates $\tilde{U}=\cos\theta e_t+\sin\theta(\vec{u}\cdot\vec{e})$: the configuration space is a product of copies of the unit-quaternion three-sphere, so this is the biquaternion path integral made finite.

The transformation law is the adjoint law at a point promoted to neighbouring sites, $\tilde{U}_{\imath}(n)\mapsto\tilde{U}(n)\tilde{U}_{\imath}(n)\tilde{U}(n+\vec{u}_{\imath})^{-1}$ for a site-valued $\tilde{U}(n)$, and the derivative becomes the difference $(D_{\imath}\xi)(n)\mapsto\frac1a\bigl(\tilde{U}_{\imath}(n)\xi(n+\vec{u}_{\imath})-\xi(n)\bigr)$, which transforms as $\tilde{U}(n)(D_{\imath}\xi)(n)$ exactly as the continuum covariant derivative does.

### 2. The plaquette is the lattice curvature, and the Wilson action is its deficit

The plaquette is the product of links around an elementary square,

$$
\tilde{U}_{\imath\jmath}(n)=\tilde{U}_{\imath}(n)\tilde{U}_{\jmath}(n+\vec{u}_{\imath})\tilde{U}_{\imath}(n+\vec{u}_{\jmath})^{-1}\tilde{U}_{\jmath}(n)^{-1}=\exp\bigl(ia^2\kappa F_{\imath\jmath}(n)+O(a^3)\bigr),
$$

with $F_{\imath\jmath}$ the continuum curvature; the identity was checked numerically on a constant non-abelian configuration with $\mathcal{A}_{\imath}$ a generic superposition of all three generators $T_a$.

The Wilson action is the sum of plaquette deficits,

$$
S_W[\tilde{U}]=\beta\sum_n\sum_{\imath<\jmath}\Bigl(1-\frac{2}{N}\mathrm{Re}\,\mathrm{Sc}\,\tilde{U}_{\imath\jmath}(n)\Bigr),\qquad N=2,
$$

with $\beta$ the lattice coupling; it is invariant because the scalar part of each plaquette is, real and bounded below because twice that scalar part lies in $[-2,2]$, and its small-$a$ limit is the Yang–Mills action.

Expanding, $\frac{2}{N}\mathrm{Re}\,\mathrm{Sc}\,\tilde{U}_{\imath\jmath}=1-\frac{a^4\kappa^2}{2N}\mathrm{Tr}\bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\bigr)+O(a^6)$, and the numerical check confirmed the coefficient — the ratio of measured deficit to $\frac{a^4\kappa^2}{2N}\mathrm{Tr}(\sum F F)$ was $1$ to better than one part in $10^{3}$ at $a=2\times10^{-3}$.

Matching to the Euclidean density gives $\beta=\frac{2N}{\kappa^2}=\frac{4}{\kappa^2}$ for $N=2$: the lattice coupling is not an independent parameter but the reciprocal square of the continuum coupling, and the continuum limit is $\kappa\to0$, $\beta\to\infty$, with the physical scale fixed.

### 3. No ghosts, and a positive transfer matrix

The Faddeev–Popov determinant and its ghosts are absent, because the integration variable is the group element $\tilde{U}_{\imath}(n)$ itself and not the algebra element $\mathcal{A}_{\imath}$, so the redundancy is a finite-dimensional compact symmetry and the integral converges without fixing a representative — the fixing determinant reappearing only in the continuum description.

The Euclidean theory has a transfer matrix: writing the lattice as a three-dimensional lattice with a time direction, the weight factorises into transfer matrices between consecutive slices, $Z=\mathrm{Tr}\,T^{N_t}$, with the standard positivity properties of the Wilson action.

### 4. Strong coupling: the area law

At small $\beta$ the weight expands in powers of $\beta$, and the group integrals obey $\int dU\,1=1$, $\int dU\,\tilde{U}_{ij}=0$, $\int dU\,\tilde{U}_{ij}\tilde{U}_{\imath l}=0$ for $N\ge3$, and $\int dU\,\tilde{U}_{ij}\tilde{U}^{\dagger}_{\imath l}=\frac1N\delta_{il}\delta_{j\imath}$ — only a link and its conjugate contribute.

For a rectangular Wilson loop of dimensions $R\times T$, the leading strong-coupling contribution tiles the rectangle, each plaquette contributing $\beta/(2N^2)$ for $N\ge3$ and $\beta/N^2$ for $N=2$, so that

$$
\langle W(C)\rangle=\Bigl\langle\frac{2}{N}\mathrm{Sc}\prod_{l\in C}\tilde{U}_l\Bigr\rangle\sim\exp(-\sigma A),\qquad A=RTa^2,\qquad \sigma a^2=-\ln\Bigl(\frac{\beta}{2N^2}\Bigr)+O(1),
$$

with the $O(1)$ denoting perimeter and tiling corrections. For $N=2$, where the fundamental representation is real, the one-plaquette average is $\langle\mathrm{Sc}\,\tilde{U}_{\Box,\Phi}\rangle=\frac{I_2(\beta)}{I_1(\beta)}=\frac\beta4+O(\beta^3)$, an identity checked numerically from the series of the modified Bessel functions, whose exact form $I_0(\beta)/I_1(\beta)-2/\beta$ equals $I_2(\beta)/I_1(\beta)$ by the Bessel recurrence.

The area law is confinement in the lattice formulation: the potential between two static fundamental charges grows as $V(r)\sim\sigma r$, so the charges are never separated to infinity at finite energy cost — and this is a strong-coupling result, established by expansion. What happens at weak coupling is a separate question depending on matter content: for the pure connection theory the area law persists to the continuum limit, confinement being a property of pure Yang–Mills.

### 5. The continuum limit and what the construction is

The limit is $a\to0$ with the physical scale fixed, hence the weak-coupling limit of the lattice theory, and its existence requires the correlation length to grow without bound in lattice units; the running is

$$
\beta_\kappa=-\frac{\kappa^3}{16\pi^2}b_0,\qquad b_0=\frac{11}{3}C_2(G)=\frac{11}{3}\cdot2=\frac{22}{3}
$$

for pure $\mathrm{SU}(2)$ with $C_2(G)=N=2$ the adjoint Casimir — positive, so the coupling decreases as the scale increases, and at fixed lattice spacing it grows at long distances.

Three remarks place the construction: the lattice is a regulator and not a theory, since its correlators have an RG-governed limit in which the spacing disappears; it is the non-perturbative definition, since the continuum perturbative expansion diverges and does not define the theory, while the lattice integral is finite for every $a>0$ — which is why the confinement statement is a lattice statement; and the framework's lattice is the standard $\mathrm{SU}(2)$ lattice, the unit-quaternion measure being the $\mathrm{SU}(2)$ Haar measure, the plaquette the standard plaquette, and the Wilson action the standard action.

What the algebra supplies is the carrier — the compact factor as the unit real quaternions in its Hermitian-generator realisation $T_a=\tfrac12ie_a\in\mathbb{B}_\Psi$, required by unitarity of the link, and the trace as twice the scalar part. What it does not supply: no new symmetry group beyond the compact factor, no fermion content, no chiral structure, no octet, and no proof of confinement beyond strong coupling.

## Five-Sentence Summary

1. The lattice regularises the path integral by putting a unit quaternion on each link, giving finitely many variables, finite Haar integrals and a loop-built invariant action.
2. The plaquette is the lattice curvature, $\tilde{U}_{\imath\jmath}=\exp(ia^2\kappa F+O(a^3))$, and the Wilson action's deficit reproduces the Yang–Mills density with $\beta=2N/\kappa^2=4/\kappa^2$.
3. Because the integration variable is the group element, no gauge fixing and no ghosts are needed, and the transfer matrix is positive.
4. Strong coupling gives the area law with $\sigma a^2=-\ln(\beta/2N^2)+O(1)$, the $N=2$ plaquette average being $I_2(\beta)/I_1(\beta)=\beta/4+O(\beta^3)$.
5. The continuum limit runs with $b_0=22/3$, asymptotically free, and the lattice is a regulator and non-perturbative definition rather than a separate theory.

## One-Sentence Version

The unit-quaternion lattice makes the biquaternion path integral a finite product of Haar integrals whose plaquette deficit reproduces the Yang–Mills action with $\beta=4/\kappa^2$, needs no ghosts, yields an area law at strong coupling, and runs with $b_0=22/3$.

## What This Simplification Omits

- The introduction's companion-article list, the full regulator discussion, the discrete-covariant-derivative variants, the transfer-matrix proof, the strong-coupling derivation in detail, the informational reading of confinement, the section on the algebra's integral orders as a simulation lattice, the summary, the notation table and the further reading.

Kept: the claim with the link variable and the failure of the formal measure; the four-row regulator table; the measure with the Haar element $dU$ and its normalisation; the transformation law and the discrete covariant derivative; the plaquette with the $a^2\kappa F$ identity and the numerical check on a generic configuration; the Wilson action with $N=2$, its invariance and boundedness; the expansion and the one-part-in-$10^3$ check at $a=2\times10^{-3}$; $\beta=2N/\kappa^2=4/\kappa^2$; the absence of ghosts with its reason; the transfer matrix $Z=\mathrm{Tr}\,T^{N_t}$; the four group integrals including the $N\ge3$ vanishing; the area law with $V(r)\sim\sigma r$ and the string tension; the $N=2$ Bessel identity with its exact form; the two-regime remark; the running with $22/3$; the three placing remarks; and the supplied/not-supplied items.
