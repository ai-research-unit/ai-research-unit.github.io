# __The Chain of Electrodynamics: The Propagators, the Generating Functional, and the Cross Section (simplified)__

**Charge and coupling convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, and the electron carries $q=-e$. The rationalized amplitude coupling is $\hat e=2\sqrt{2}\,\pi e$; displays of squared amplitudes written with $\hat e$ use that amplitude normalization.


----> <a href="../articles_physics/the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The ladder from the action to the cross section has eight rungs, each a functional of the rung above it, $S\longrightarrow G_n\longrightarrow Z[J,\bar\eta,\eta]\longrightarrow W,\Gamma\longrightarrow D,S\longrightarrow S\text{-matrix}\longrightarrow\mathcal M\longrightarrow\sigma$; in the abelian sector it is short because there is one vertex — two sources, two propagators, one interaction — and no rung adds a parameter.

## The Load-Bearing Ideas

### 1. The eight rungs

The action is the input, a functional of nothing above it. The correlator is a functional of the action through the measure; the generating functional is a functional of the correlators, whose Taylor coefficients they are; $W$ and $\Gamma$ are functionals of $Z$, and the propagators are the second derivative of $W$; the $S$-matrix is the on-shell limit of the correlators, the amplitude the amputated element, and the cross section their square over phase space.

| rung | the object | a functional of |
|---|---|---|
| 1 | the vacuum amplitude | the action |
| 2 | the correlator $G_n$ | the fields at $n$ points |
| 3 | the generating functional $Z[J,\bar\eta,\eta]$ | the two sources |
| 4 | the connected and 1PI functionals | the source and the Legendre transform |
| 5 | the two propagators | the inverse quadratic operators |
| 6 | the $S$-matrix | the asymptotic fields |
| 7 | the amplitude $\mathcal M$ | the amputated correlator |
| 8 | the cross section | the squared amplitude and the flux |

### 2. What each rung discards

The table of discards is why the ladder is a ladder and not a list: each rung projects out information the next never needs. The correlator keeps the $n$ fields at $n$ points, dropping their configuration; the generating functional keeps the source dependence, dropping the source's dynamics; the 1PI functionals keep the irreducible part, dropping what is already in the propagators; the propagators keep the inverse quadratic operator, dropping every interaction; the $S$-matrix keeps the on-shell residue; the amplitude keeps the invariant amplitude, dropping the external wavefunctions; and the cross section keeps the spin-averaged square, dropping the individual polarisations.

### 3. The correlators and the generating functional

The $n$-point correlator is $G_n(x_1,\dots,x_n)=\langle 0|T(\phi(x_1)\cdots\phi(x_n))|0\rangle$. In the free theory $G_1=0$ by the symmetric vacuum, $G_2=D$ is the propagator, $G_3=0$ because a Gaussian's odd moments vanish, and $G_4$ is the sum of the three pairings $D_{12}D_{34}+D_{13}D_{24}+D_{14}D_{23}$ with no connected part. The generating functional is

$$
Z[J,\bar\eta,\eta]=\int\mathcal D A\,\mathcal D\psi\,\mathcal D\bar\psi\;\exp\bigl(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\bigr),
\qquad
\theta_{\mathrm{act}}=2\pi S,
\qquad
\theta_{\mathrm{src}}=2\pi\bigl(\langle J,A\rangle+\langle\bar\eta,\psi\rangle+\langle\bar\psi,\eta\rangle\bigr),
$$

with $J$ coupling to the photon and the Grassmann pair $\bar\eta,\eta$ to the fermion. The sources are external probes, not fields. Both angles are dimensionless because each is an action divided by $1/(2\pi)$, so no separate normalisation for the source is needed. The three operations are: $Z[0]$ is the vacuum amplitude; the division $Z/Z[0]$ removes diagrams with no external point; the logarithm $W=-i\ln(Z/Z[0])$ removes disconnected diagrams of several components; and the Legendre transform of $W$ is the effective action $\Gamma$.

### 4. Wick's theorem and the two propagators

The interaction is one vertex, and the expansion in its power contracts the fields pairwise: $T(\phi(x_1)\cdots\phi(x_n))$ is the sum over pairings of products of propagators, with the fermionic signs. A contraction is the propagator, $\langle 0|T\phi(x)\phi(y)|0\rangle=D(x-y)$, and the number of pairings of $2n$ fields is $(2n-1)!!$ — one, three, fifteen. A fermion contraction is antisymmetric, so a diagram's sign is $(-1)^\sigma$ with $\sigma$ the number of crossings, and the $n!$ ways of assigning $n$ identical vertices cancel the $1/n!$, leaving the distinct pairings. The two propagators are the inverses of the quadratic operators:

$$
D_{\imath\jmath}(k)=\frac{-i}{k^{2}+i\epsilon}\left(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^{2}}\right),
\qquad
S(p)=\frac{i}{\mathbf{g}_{\imath} p_{\imath}-m+i\epsilon}.
$$

Each solves $K(k)D(k)=-i$, the poles are the masses $k^2=0$ and $p^2=m^2$, and the residues are the fields' normalisations. The gauge parameter $\xi$ is a choice of representative, not a parameter of the theory: it cancels from physical amplitudes when the external photons are transverse and the current is conserved, the Ward identity at the propagator.

### 5. The S-matrix and the cross section

The $S$-matrix is the amputated, on-shell limit of the correlator: multiply each external leg by $(p_i^2-m_i^2)$, divide by the wavefunction normalisation $Z_i^{1/2}$, and take $p_i^2\to m_i^2$,

$$
\mathcal M(p_1,\dots,p_n)=\prod_{i=1}^{n}\frac{p_i^{2}-m_i^{2}}{Z_i^{1/2}}\,G_n(p_1,\dots,p_n)\Big|_{\text{on shell}} .
$$

At tree order $Z_i=1$, so amputation is just division by the external propagators; without a vertex $S=1$, and rungs six to eight are empty until the interaction is added. The cross section is flux times spin-summed square times phase space,

$$
\mathrm d\sigma=\frac{1}{4\sqrt{(p_1\cdot p_2)^{2}-m_1^{2}m_2^{2}}}\;\overline{|\mathcal M|^{2}}\;\mathrm d\Phi_n .
$$

For two massless particles the flux is $F=s/2$, so the prefactor is $1/(2s)$; with $\mathrm d\Phi_2=\mathrm d\Omega/(32\pi^{2})$ this gives $\mathrm d\sigma/\mathrm d\Omega=\overline{|\mathcal M|^{2}}/(64\pi^{2}s)$, the whole kinematic dependence being in the amplitude and $1/s$. For $e_{+}e_{-}\to\mu_{+}\mu_{-}$ with $\overline{|\mathcal M|^2}=\hat e^4(1+\cos^2\theta)$,

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{(2\pi\alpha_u)^{2}}{4s}\bigl(1+\cos^{2}\theta\bigr),
\qquad
\sigma=\frac{16\pi^3\alpha_u^{2}}{3s}=\frac{2.23\times10^{-4}}{s},
$$

$2.09\times10^{33}$ at $\sqrt s=3.27\times10^{-19}$. The dimensions close: $\mathcal M$ is dimensionless, $s$ has mass dimension two, and the cross section is an area restored by the phase space; each initial-state spin is averaged by $2$ per fermion and per photon.

### 6. What the ladder implies

Unitarity is the last rung's consistency condition: with $S=1+iT$, $S^\dagger S=1$ reads $2\,\mathrm{Im}\,T=T^\dagger T$, whose diagonal element is the optical theorem — the total cross section is the imaginary part of the forward amplitude with flux $1/(2s)$. At tree order both sides vanish, since the propagators are real away from their poles, so the theorem is the first statement that needs the loop. The ladder is a bookkeeping of dimensions and normalisations; skipping a rung would misplace one.

## What the Article Does Not Claim

- It does not evaluate a loop: every rung above is tree, and the loop is the regulator slot's.
- It does not renormalise: the propagators and the vertex are bare.
- It does not describe a bound state.
- It does not add a parameter: its non-trivial data are the couplings already present.
- It does not put the loops in the ladder: a loop corrects a named object at rung five, and the regulator renormalises objects, not the ladder.

## Five-Sentence Summary

1. The chain has eight rungs — vacuum, correlators, generating functional, connected and 1PI functionals, propagators, $S$-matrix, amplitude, cross section — each a functional of the rung above.
2. The abelian sector has two sources $J$ and $\bar\eta,\eta$, one vertex, and two propagators, and no rung adds a parameter.
3. The generating functional's two angles are $2\pi S$ and the source pairing's, and division, logarithm and Legendre transform give $Z/Z[0]$, $W$ and $\Gamma$.
4. The $S$-matrix is the on-shell amputated correlator, and the cross section is its square times the flux and phase space.
5. For a massless $2\to2$ process $\mathrm d\sigma/\mathrm d\Omega=\overline{|\mathcal M|^2}/(64\pi^2s)$, and annihilation gives $16\pi^3\alpha_u^2/(3s)$.

## One-Sentence Version

Eight rungs carry the action to the cross section, each a functional of the one above and discarding what the next does not need, with two sources, two propagators, one vertex and no parameter added.

## What This Simplification Omits

- The treatment of each rung in full, the free-order derivations, the LSZ four steps in detail, the dimension and normalisation discussion, the spin sums, the loop discussion, the checks list, the notation table, the summary, and the further reading.

Kept: the eight-rung display and table; the discards table; $G_1=G_3=0$ and the three pairings of $G_4$; the generating functional's angles and operations; Wick's theorem with $(2n-1)!!$; the two propagators and the $\xi$ cancellation; the LSZ amputation; the cross-section formula and its massless reduction to $1/(64\pi^2s)$; the $5.65\times10^{-6}$ and $2.09\times10^{33}$ numbers; unitarity; and the disclaimers.
