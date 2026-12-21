# __Nullness Is Not Radiation: A Static Null Field, Its Divergence-Free Flux, and the Source Radiation Needs (simplified)__

----> <a href="../articles_physics/nullness-is-not-radiation-a-static-null-field-its-divergence-free-flux-and-the-source-radiation-needs.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Nullness is a pointwise algebraic condition: equal electric and magnetic magnitudes, orthogonality, $\lvert\vec S\rvert=W$. Radiation is a process: a bounded source, changing in time, sending energy to infinity. The static null field of the worked example satisfies the first and radiates nothing; its flux is steady, divergence-free on the punctured domain, and supplied entirely by its own string. The acceleration field of a moving charge satisfies the same pointwise algebra and radiates, because its congruence is fixed by a changing source.

**Symbols:** $I_1=\vec E\cdot\vec E-\vec H\cdot\vec H$, $I_2=\vec E\cdot\vec H$ the invariants; $W$ and $\vec S$ the energy density and flux; $\digamma_{\mathrm{amp}}=e^{i\theta_{\mathrm{azm}}}/(2r\cos^{2}(\theta/2))$ the amplitude of the example; $\beta=r'_t+r$ the advanced null coordinate.

## The Load-Bearing Ideas

### 1. The criterion is pointwise and invariant

$I_1=I_2=0$ is equivalent to $\lvert\vec S\rvert=W$. Both are algebraic at a point and both are scalars, so a field null in one frame is null in all. That is all "in every frame" asserts: a pointwise relation has no destination in it.

### 2. The example satisfies it and does not move

$W=\lvert\digamma_{\mathrm{amp}}\rvert^{2}=1/(4r^{2}\cos^{4}(\theta/2))$ and $\vec S=-W\vec u_r$, so $\lvert\vec S\rvert=W$ exactly. Nothing depends on $r'_t$; the field is static.

### 3. The flux is steady and fed by the string

$r^{2}W$ is independent of $r$, so $\nabla\cdot\vec S=0$. The flux through every sphere is the same, $\pi[\csc^{2}(\varepsilon/2)-1]$, and it equals the flux through a tube around the string. The string supplies it at a constant rate forever.

### 4. What radiation needs

A bounded source that changes: the Liénard–Wiechert field carries the retarded position, velocity and acceleration, and its congruence is the retarded family. Energy crosses a large sphere per unit time and the energy inside decreases.

### 5. A charge at rest has no acceleration field

The Coulomb field has $I_1=\vec E^{2}\ne0$: not null, no congruence. The static example is not the limit of the radiation field; it is the same construction applied to a point at rest.

### 6. The two agree in the misleading place

Both have $W\sim1/r^{2}$, so a reader who looks at the power law sees one object. What decides is the bookkeeping of the source: the string for the example, the changing motion for the charge.

### 7. The energy statement

The total flux of the example is infinite, and the divergence is a property of the idealised singular solution. It is not a claim that the field radiates an infinite amount.

## The Accounting

| Statement | Status | Where it comes from |
| --- | --- | --- |
| The example is null pointwise | Derived | $\lvert\vec E_1\rvert=\lvert\vec H_1\rvert$, $\vec E_1\perp\vec H_1$ |
| The example is static | Derived | no $r'_t$ in $G$ or $d\beta$ |
| Its flux is divergence-free | Derived | $r^{2}W$ independent of $r$ |
| Its flux is fed by the string | Derived | the divergence theorem on the shell |
| Radiation needs a changing source | Stated | the retarded field and the Coulomb limit |

## The Last Line

The null relation says what the field is doing at a point; it cannot say where the energy goes. Radiation is a statement about a source, and the example has none but its own singularity.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Here the declared axis is the axis of the flux, which is null, and the projection read is the sign of the flow.

### The Oriented Orthonormal Basis

$e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; the flux is along $-\vec u_{\mathrm r}$ and the transverse plane carries $\vec E_1,\vec H_1$.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

$\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ are the two rays of the axis, and the inward flow of the example is the ray $i\tilde\Pi_{\mathrm{id},++}$; the identities are stated in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).
