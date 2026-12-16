# __The Adiabatic Thermodynamics Above $M_{\mathrm{VR}}$: A Phase That Supplies the Chemical Potential and a Transport That Is Not Entropy (simplified)__

----> <a href="../articles_physics/the-adiabatic-thermodynamics-above-m-c-a-phase-that-supplies-the-chemical-potential-and-a-transport-that-is-not-entropy.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The eikonal corner supplies exactly one of the closure's three independent data — the frequency, hence the chemical potential, computed and on shell — and cannot supply the other two, because a phase carries one frequency and no occupation; its transport equation is a number current and not the entropy current.

$$
\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{1}{2\pi}\omega_{\imath}\ \text{(supplied)},\qquad \partial\!\cdot\!\bigl(A^2\partial S\bigr)=0\ \text{is the number current, not }\nabla\!\cdot\!s\ \text{(not supplied)}.
$$

A reader who identifies the transport with the entropy current has read a conservation law as a closure.

## The Load-Bearing Ideas

### 1. Where the two words meet

Thermodynamic adiabaticity is $T\,\mathrm{d}\sigma=0$; mechanical adiabaticity here is $\varepsilon_{\mathrm{ad}}=|\partial S|^{-1}|\partial A/A|\ll1$, the ratio of the amplitude's variation to the phase's — with $A$ the slow amplitude, $S$ the fast phase and $\sigma$ the entropy density. The two coincide when the flow's expansion rate is slow against the relaxation rate, a small Knudsen number,

$$
\mathrm{Kn}=\frac{\tau_{\mathrm{rel}}\,\partial\!\cdot\!u}{1}\ll1,
$$

with $\tau_{\mathrm{rel}}$ the relaxation time and $u$ the flow velocity.

Above $M_{\mathrm{VR}}$ that regime exists for a stated reason: the equation of state is $w=\tfrac13$, so the bulk viscosity vanishes and only the shear scale survives, and a shear relaxation time is the shortest one the phase has — so the corner's slowness and the fluid's isentropy are two conditions that can hold together, and neither implies the other. And the corner does not know the Knudsen number: its parameter is $\varepsilon_{\mathrm{ad}}$, while $\mathrm{Kn}$ contains $\tau_{\mathrm{rel}}$, a one-loop transport coefficient the loop cut refuses — so the two adiabaticities can be stated to be compatible and not shown to be simultaneously satisfied without the loop.

### 2. The chemical potential, and the half it does not supply

$$
\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{1}{2\pi}\omega_{\imath},\qquad \omega_{\imath}=\partial_{t'}S,
$$

with $\omega_{\imath}$ the mode's frequency, so a state with one frequency has one chemical potential and no entropy — the $n\to0$ limit of a Bose gas. The corner therefore supplies the $T\to0$, $n\to0$ edge of the closure exactly and supplies nothing at finite occupation.

What it cannot supply is the distribution: the transport equation conserves the amplitude-squared current, and that current is a number current — it counts what flows, not how it is distributed. The entropy current is $\sigma u_{\imath}$ with $\sigma$ a functional of the occupation, and no manipulation of $A$ and $S$ produces it; the two agree only in the degenerate limit, where both reduce to the same single mode. That is why the corner is not a thermodynamics: the closure's first test, determinacy, asks whether the local data fix the state, and here they do not, by one whole function.

### 3. Their solutions

A plane wave in vacuum: $S=k\!\cdot\!x$ with $A$ constant, so $\mu=\frac{1}{2\pi}\omega$, $\sigma=0$ and $\varepsilon_{\mathrm{ad}}=0$ — every relation of the closure holds trivially and none is tested. A slowly varying amplitude: with $A=A(x)$ and $\varepsilon_{\mathrm{ad}}\ll1$ the phase is unchanged to first order and the current is conserved to $O(\varepsilon_{\mathrm{ad}}^2)$, but the state is still a single mode, so the entropy is still zero and the thermodynamics is the degenerate one.

A narrow distribution: if the state is a spread of modes of width $\Delta\omega/\omega\sim\varepsilon_{\mathrm{ad}}$ — the widest the corner can resolve — then the phase is smeared by $\varepsilon_{\mathrm{ad}}$, and the thermal correction and the eikonal error are the same order. That is the corner's one quantitative thermal statement, and it is a statement about the approximation rather than about the world.

### 4. The scope

Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, one fast phase, one slow amplitude, with $h$ restored — and "adiabatic" here never means isentropic.

## Five-Sentence Summary

1. Mechanical adiabaticity (slow amplitude against fast phase) and thermodynamic adiabaticity ($T\,\mathrm{d}\sigma=0$) coincide only at small Knudsen number, which the corner can state but not evaluate without the loop's relaxation time.
2. The chemical potential is exact, $\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{1}{2\pi}\omega_{\imath}$, and corresponds to the $T\to0$, $n\to0$ limit of a Bose gas.
3. The transport equation conserves a number current rather than the entropy current, which is a functional of the occupation.
4. The two currents agree only in the degenerate single-mode limit, so the closure's determinacy test fails by one whole function.
5. A distribution of the corner's own resolvable width smears the phase by the same order as the eikonal error, which is the corner's one quantitative thermal statement and is about the approximation.

## One-Sentence Version

The corner yields the chemical potential exactly from the phase's frequency and nothing thermal beyond it, leaving the entropy unsupplied and its accuracy limited by the same parameter that measures the phase's slowness.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph.

Kept: the boxed supplied/not-supplied pair; the two adiabaticities with $\varepsilon_{\mathrm{ad}}$ and $T\,\mathrm{d}\sigma$; the Knudsen number with $\tau_{\mathrm{rel}}$; the $w=\tfrac13$ reason and the bulk-viscosity vanishing; the loop-cut gap; the chemical-potential display; the Bose $n\to0$ reading; the number-versus-entropy current; the determinacy failure; all three solution cases with $O(\varepsilon_{\mathrm{ad}}^2)$ and $O(\varepsilon_{\mathrm{ad}})$; and the isentropic disclaimer.
