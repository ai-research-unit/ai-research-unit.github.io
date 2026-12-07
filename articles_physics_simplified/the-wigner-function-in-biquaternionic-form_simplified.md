# __The Wigner Function in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-wigner-function-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The biquaternionic Wigner function is the standard $x$–$p$ Wigner transform of the field taken in the algebra — $\tilde W_\Xi(r,\vec p)=\int d^{3}s\,e^{-i\theta_{\mathrm{spa}}}\tilde\Xi^{*}(r-\vec s/2)\tilde\Xi(r+\vec s/2)$ ($\theta_{\mathrm{spa}}=2\pi\vec\nu_\Phi\cdot\vec r$ the real spatial phase angle, $\tilde\Xi$ the field element, $\tilde\Xi^{*}$ its conjugate) — an element of $\mathbb{B}$ at each phase-space point, whose two marginal moments are the density and the current, and whose $\varepsilon_{\mathrm{cls}}\to0$ limit is the phase-space density of the polar-form fluid on the mass shell.

## The Load-Bearing Ideas

### 1. The definition, and the four conventions that fix it

For a complex-valued field $\Xi$ on $\mathbb{R}^{3}$ the standard transform is $W(\vec r,\vec p)=\int d^{3}s\,e^{-i\theta_{\mathrm{spa}}}\Xi^{*}(\vec r-\vec s/2)\Xi(\vec r+\vec s/2)$, and the article takes: the relative coordinate $\vec s$ with a half offset, so the two field arguments are symmetric about $\vec r$; the kernel $e^{-i\theta_{\mathrm{spa}}}$ with $\vec p$ as transform variable, so a plane wave of momentum $\vec p_0$ sits at $\vec p=\vec p_0$ and not $-\vec p_0$; the conjugate field at the lower offset, fixing the ordering; there is no normalisation prefactor, so $\int d^{3}p\,W=\Xi^{*}\Xi$ and $\int d^{3}r\,d^{3}p\,W=1$.

The second and third conventions must agree, and the cost of getting them wrong is a sign in the momentum. A definition pairing $e^{-i\theta_{\mathrm{spa}}}$ with the opposite ordering is internally consistent but puts momentum $\vec p_0$ at $-\vec p_0$ — an error invisible for a real wave function, exactly the case that cannot catch it. The check is the plane wave, and it is the first thing to run on any implementation: with the convention above a packet of mean momentum $p_0$ is centred at $p_0$, and the reverse convention puts it at $-p_0$. The half-offset is fixed by the requirement that the first moment be the current and not twice it; with the full offset the wrong factor of two cannot be repaired by any normalisation.

The biquaternionic version applies the same transform to the element with the element's own conjugation, the product being the algebra's and not a pointwise one:

$$
\tilde W_\Xi(r,\vec p)=\int d^{3}s\;e^{-i\theta_{\mathrm{spa}}}\;\tilde\Xi^{*}\Bigl(r-\frac{\vec s}{2}\Bigr)\tilde\Xi\Bigl(r+\frac{\vec s}{2}\Bigr).
$$

Three properties follow at once: at $\vec s=0$ the product is the element $\tilde\Xi^{*}\tilde\Xi$ whose scalar part is $\lVert\tilde\Xi\rVert^{2}$, so the density is present before any integration — the scalar part and the element coincide only when the field is central; the element is an element — no matrix, no basis; and the definition is pointwise in the frame, no derivative appearing, so no metric enters and it carries to curved bookkeeping unchanged, provided $\vec s$ is taken along a geodesic and the offset is by half the proper length. Two conjugations exist in the corpus and must not be interchanged: the Wigner transform uses the complex conjugation of coefficients only; the central $i$ is untouched, because the transform's kernel is complex and not quaternionic.

### 2. The marginals are the density and the current

Zeroth moment. With $\int d^{3}p\,e^{-i\theta_{\mathrm{spa}}}=\delta^{3}(\vec s)$,

$$
\int d^{3}p\;\tilde W_\Xi=\mathrm{Sc}\bigl[\tilde\Xi^{*}(r)\tilde\Xi(r)\bigr]=\lVert\tilde\Xi\rVert^{2}=\rho_{\mathrm{num}}(r),
$$

exact and needing no approximation. The step that carries a general element to a number is $\mathrm{Sc}$ (the scalar part), and that is the whole of the column-independence: the momentum marginal *is* the element $\tilde\Xi^{*}\tilde\Xi$ at the event, and the density the fluid articles call $\rho_{\mathrm{num}}$ is its scalar part. What this does not say: it does not say the Wigner element is non-negative, so it does not say a phase-space density exists — a positive marginal is compatible with a distribution negative somewhere, and the marginal statement is the weakest of the properties and the one that survives unconditionally.

First moment. From $\int d^{3}p\,p_{\imath}e^{-i\theta_{\mathrm{spa}}}=i\frac{1}{2\pi}\partial_{\imath}\delta^{3}(\vec s)$ and one integration by parts,

$$
\int d^{3}p\;p_{\imath}\tilde W_\Xi=\frac{1}{4\pi i}\Bigl[\tilde\Xi^{*}\frac{\partial\tilde\Xi}{\partial r_{\imath}}-\frac{\partial\tilde\Xi^{*}}{\partial r_{\imath}}\tilde\Xi\Bigr],
$$

and with the polar-form identity for the bracket and $\partial S_{\tilde\Xi}/\partial r_{\imath}=p_{\imath}$ ($S_{\tilde\Xi}$ the real action),

$$
\mathrm{Sc}\int d^{3}p\;p_{\imath}\tilde W_\Xi=\lVert\tilde\Xi\rVert^{2}p_{\imath}=m\,j_{\imath},\qquad j_{\imath}=\rho_{\mathrm{num}}p_{\imath}/m .
$$

The scalar part is written because the two orderings of the quaternionic product differ by a commutator whose scalar part vanishes, so the scalar part of the marginal is ordering-independent even where the element itself is not; the current is a real vector and it is read from the scalar part.

Temporal slot. With $E=-c\,\partial S_{\tilde\Xi}/\partial r'_t$ and $\gamma=E/(mc^{2})$ the boost factor, the temporal slot of the current is imaginary ($v_{\Phi,t}=ic\gamma$), so

$$
\int d^{3}p\;\frac{E}{c}\tilde W_\Xi=\frac{E}{c}\rho_{\mathrm{num}}=-i\,m\,J_{\Phi,t},\qquad \int d^{3}p\;\Bigl(\frac{E}{c},\vec p\Bigr)\tilde W_\Xi=m\bigl(-iJ_{\Phi,t},\vec j\bigr),
$$

the four-current with the $i$ where the letters put it: the spatial moment is the current density times the mass, the temporal moment the same quantity with the temporal slot's $i$ restored.

### 3. What the element carries beyond its scalar part

The definition contains no carrier; the reading of its zeroth moment does. At the central rungs $\tilde\Xi^{*}\tilde\Xi=\lVert\tilde\Xi\rVert^{2}e_t$ and the two quadratures exhaust it. At indexed rungs the same product is an object in the internal space and the density is its scalar part:

- Dirac rung: $\tilde\Xi^{\dagger}\tilde\Xi$ is Hermitian, its scalar part the number density and its non-scalar part the spin density (vector part in the algebra's reading, traceless part in the module's) — the second is not a decoration: the spin-half fluid's equations are the scalar part's plus a transport equation for the non-scalar part.
- Proca rung: the product is already a number and the content sits one rank higher — the bilinear $A^{*}_{\imath}A_{\jmath}$, whose $\varepsilon$-weighted trace is the density and whose antisymmetric part the polarization, carried in the *first* moment, the opposite of the Dirac rung; a reader who transposes the entry gets the wrong rank.
- Matrix rung: $\tilde\Xi$ Hermitian, $\tilde\Xi^{*}\tilde\Xi=\Xi^{2}$ a $4\times4$ matrix whose trace is the total density and whose eigenvalues are the four partial densities; negativity is then a statement per eigenvalue, and Hudson's theorem has no single-matrix form.

The consequence the fluid articles need: the second moment is an internal tensor whose scalar part is the quantum pressure, the anisotropic part a separate observable the one-component column cannot see. Not claimed: that the matrix-valued positivity has been characterised (it has not), or that the Dirac or Proca Wigner element has been constructed in these letters (neither has); what is claimed is the rank and location of the internal content at each rung.

### 4. The element splits into two quadratures

For a fixed unit element $u$ ($u^{*}u=1$) times a complex coefficient, $\tilde\Xi=u(a+ib)$ with $a,b$ real,

$$
\tilde W_\Xi=\bigl(W[a]+W[b]\bigr)+i\bigl(W[a,b]-W[b,a]\bigr),
$$

exact, $W[a]$ the self-transform and $W[a,b]$ the cross transform: the real part is the total phase-space density of the pair of real fields, the imaginary part measures the local correlation of the two quadratures, vanishing when they are uncorrelated at every scale. The polar form identifies them as $a=\lVert\tilde\Xi\rVert\cos2\pi S_{\tilde\Xi}$, $b=\lVert\tilde\Xi\rVert\sin2\pi S_{\tilde\Xi}$, with $a^{2}+b^{2}=\rho_{\mathrm{num}}$ — so the real part is the phase-space image of the density and the imaginary part the phase-space image of the phase gradient's correlation.

Where the algebra exceeds a complex number — the rotor. With $\tilde\Xi=\lVert\tilde\Xi\rVert\tilde U_{\mathrm{rot}}\xi$, the rotor appears twice, once conjugated at each offset, giving $\tilde U_{\mathrm{rot}}^{*}(r-\vec s/2)\tilde U_{\mathrm{rot}}(r+\vec s/2)=1+\vec s\cdot(\text{rotor gradient})+\cdots$: a constant rotor cancels — a uniformly spinning field has the same Wigner function as a spinless one with the same density and phase, the Wigner statement that a global spin rotation is invisible in the scalar marginals — while a varying rotor does not cancel, its gradients appearing at first order in $\vec s$, i.e. in the imaginary part the first moment reads. The decomposition is basis-dependent for a turning unit element; the invariant objects are the scalar part and the norm, and those are what the marginals use.

### 5. The classical limit is the fluid, and its width is the quantum potential

Expanding the two offsets to first order with $\tilde\Xi=\lVert\tilde\Xi\rVert e^{i\theta_{\mathrm{phs}}}u$,

$$
\tilde\Xi^{*}\Bigl(r-\frac{\vec s}{2}\Bigr)\tilde\Xi\Bigl(r+\frac{\vec s}{2}\Bigr)=\rho_{\mathrm{num}}(r)e^{i\theta_{\mathrm{sft}}}\bigl(1+\mathcal{O}(s^{2})\bigr),\quad \theta_{\mathrm{sft}}=2\pi\vec s\cdot\vec\nabla_\Phi S_{\tilde\Xi}\in\mathbb{R},
$$

$$
\tilde W_\Xi\ \longrightarrow\ \rho_{\mathrm{num}}(r)\,\delta^{3}\bigl(\vec p-\vec\nabla_\Phi S_{\tilde\Xi}\bigr)\qquad(\varepsilon_{\mathrm{cls}}\to0\ \text{at fixed}\ r,\vec p),
$$

the fluid's phase-space density supported on the momentum the flow carries, hence on the mass shell — the fluid picture is the $\varepsilon_{\mathrm{cls}}\to0$ limit of the Wigner picture and not an independent description, the correction controlled by the distribution's width divided by the potential's variation scale.

The width is the quantum. For a normalised Gaussian of position width $\sigma$,

$$
\mathrm{Var}(p)=\frac{1}{16\pi^{2}\sigma^{2}}=\frac{1}{4\pi^{2}}\frac{1}{4\sigma^{2}},\qquad Q_{\mathrm{qnt}}(r_0)=-\frac{1}{8\pi^{2}\nu_m}\frac{\Box_\Phi\lVert\tilde\Xi\rVert}{\lVert\tilde\Xi\rVert}\bigg|_{r_0}=\frac{1}{16\pi^{2}m\sigma^{2}}=\frac{\mathrm{Var}(p)}{m},
$$

at the packet's centre, the same quantum potential that modifies the shell, $E^{2}/c^{2}-\lvert\vec p\rvert^{2}=m^{2}c^{2}+2mQ_{\mathrm{qnt}}$: the fluid's momentum is the mean of a distribution of non-zero width, and how far the mean sits off the classical shell is set by that width. The dimension clause: the display is one-dimensional; in three dimensions the Laplacian contributes one term per direction, the ratio at the centre is $-3/(2\sigma^{2})$, and the identity reads $Q_{\mathrm{qnt}}(r_0)=\mathrm{Var}_{\mathrm{tr}}(p)/m$ with $\mathrm{Var}_{\mathrm{tr}}$ the trace of the momentum covariance — per component there is exactly a factor of three and no other. The identity is exact for the Gaussian only: for a general state the relation involves the density's third derivatives, and the Gaussian is the family in which they vanish; the article states the Gaussian identity and does not generalise it.

### 6. Negativity forbids an exact equation of state

The Wigner element of a non-Gaussian pure state is negative somewhere, and that is the precise sense in which the fluid picture is incomplete. By Hudson's theorem a pure state has a non-negative Wigner function if and only if it is Gaussian, a mixed state if and only if it is a mixture of Gaussians; the oscillator ground state is as positive as a distribution can be, and a superposition of two levels is not. A phase-space density is non-negative by definition; the Wigner element is not; so the fluid description is a projection of the Wigner description onto its first moments, and the projected-out part is not zero — the consequence is that no equation of state can be exact.

The numerical checks, with positions in units of $1/\nu_m$, momenta in units of $mc$, $\sigma=0.5$, $x_0=0.3$, $p_0=1.7$, on a grid of $241$ positions, $301$ momenta and $2001$ relative coordinates spanning $\lvert s\rvert\le10$:

| quantity | value |
|---|---|
| $\max\lvert\int dp\,W-\Xi^{*}\Xi\rvert$ | $7.1\times10^{-7}$ |
| $\int dx\,dp\,W$ | $0.999\,999\,1$ |
| $\max\lvert\int dp\,p\,W-\Xi^{*}\Xi\,p_0\rvert$ | $4.0\times10^{-6}$ |
| $W(x_0,p_0)$ and $2$ | $2$ (both) |
| $\mathrm{Var}(p)$ from the Wigner distribution / $\frac{1}{4\pi^{2}}/(4\sigma^{2})$ | $0.0253286$ / $0.0253$ |
| $Q_{\mathrm{qnt}}$ at the centre, finite differences | $0.0252741$ |
| minimum of $W$ for $(\lvert0\rangle+\lvert1\rangle)/\sqrt2$ | $-0.712\,261\,129\,8$ |
| fraction of grid with $W<0$ | $1.89\%$ |

The peak agrees with $2$ to the last digit a double can hold — the check that the normalisation is right, since an error of $\pi$ or $2\pi$ moves it and nothing else in the table. The two quantum-potential values agree to about $2\times10^{-3}$, the accuracy of a second difference on a grid of spacing $0.033$, while the exact values agree identically — and a plus sign on the quantum potential would give $-0.0253$ in that row, visible at once.

## What Is Established and What Is Interpretation

Established: the definition and its reduction to the standard transform in the fixed-unit case; the column table of the zeroth moment (scalar part the density at all four rungs, remainder the spin density, the polarization one rank higher, or the four partial densities); the zeroth and first moments as density and current, the first stated on the scalar part and justified by the vanishing commutator's scalar part; the temporal moment with the element's $i$ restored; the exact quadrature decomposition in the fixed-unit case; the classical limit; the Gaussian identity; and every number in the table.

Interpretation: that the Wigner element mediates between the quantum state and the fluid, and that the fluid description is its $\varepsilon_{\mathrm{cls}}\to0$ projection — both standard readings; the article's contribution is the letters and the explicit separation of what is imported from what is supplied. The imported column is the physics and is entirely standard; the supplied column is a set of spellings and one genuine addition, the rotor — and even that is an addition of *representation*, the standard treatment carrying the same information in a matrix. A reader who wants new predictions will not find them in this article.

Not claimed: that the Wigner element is non-negative; that the quadrature decomposition is basis-independent; that the Gaussian quantum-potential identity holds for general states; that the Dirac Wigner element has been constructed in these letters.

## Five-Sentence Summary

1. The biquaternionic Wigner function is the standard transform taken in the algebra, with the conjugate at the lower offset, the half-offset and the momentum kernel fixed by the plane-wave check that a real wave function cannot perform.
2. Its zeroth moment is $\mathrm{Sc}[\tilde\Xi^{*}\tilde\Xi]=\lVert\tilde\Xi\rVert^{2}=\rho_{\mathrm{num}}$ exactly, its first moment the mass times the current read from the scalar part, and its temporal moment the same with the slot's $i$ restored.
3. At indexed rungs the remainder of the zeroth moment carries spin density, polarization one rank higher, or four partial densities, so the density is column-independent only as the scalar part.
4. The element splits exactly into the two quadratures' Wigner functions plus their cross term, and in the $\varepsilon_{\mathrm{cls}}\to0$ limit it collapses to $\rho_{\mathrm{num}}\delta^{3}(\vec p-\vec\nabla_\Phi S_{\tilde\Xi})$ on the mass shell, with the Gaussian width equal to the quantum potential times the mass.
5. Non-Gaussian pure states are negative somewhere — minimum $-0.712\,261\,129\,8$ over $1.89\%$ of the grid for the first two oscillator levels superposed — so the fluid picture is a projection whose projected-out part is not zero and no equation of state can be exact.

## One-Sentence Version

The biquaternionic Wigner element is the standard phase-space transform written as an algebra element, its scalar marginals are exactly the density and the current, its $\varepsilon_{\mathrm{cls}}\to0$ limit is the fluid's shell-supported phase-space density with a Gaussian width equal to the quantum potential, and its negativity is the exact measure of what the fluid picture cannot capture.

## What This Simplification Omits

- The introduction's normalisation comparison with the Bell-inequality article, the detailed polar-form derivations of the bracket identity, the rotating-rotor expansion beyond first order, the stress-tensor cross-reference discussion, the imports/supplies table, and the summary, notation table and further reading.

Kept: the definition with all four conventions and the plane-wave check; the conjugation distinction; the zeroth, first and temporal moments with the scalar-part reasons; the internal-index inventory at all four rungs; the exact quadrature decomposition and the rotor; the classical limit; the width/quantum-potential identity with its dimension clause and Gaussian restriction; Hudson's theorem with all checked numbers; and every "not claimed" item.
