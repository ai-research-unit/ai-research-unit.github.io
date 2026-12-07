# __Dirac Matter: Graphene, Dirac Cones and Topological Insulators in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/dirac-matter-graphene-dirac-cones-and-topological-insulators-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Dirac matter — graphene and topological insulators — has low-energy electrons obeying $H=v_F\boldsymbol\sigma\cdot\vec p$ with $E=\pm v_F\lvert\vec p\rvert$, and the framework transcribes this exactly (the two-component spinor is a minimal ideal, the kinetic term its massless Dirac operator, the gap its mass term), while it supplies no lattice and no valley structure: the two Peirce ideals are copies of one module, so they give a copy index and not a chirality, and renaming "left and right" as "$K_+$ and $K_-$" is not a derivation.

**Symbols:** $\boldsymbol\sigma$ the Pauli matrices acting on the sublattice spinor; $\vec p$ the momentum; $v_F$ the Fermi velocity; $\mathcal G_{\mathrm{gap}}$ the gap; $m=\mathcal G_{\mathrm{gap}}/v_F^{2}$ the Dirac rest mass; $g_v=2$ the valley degeneracy; $\sigma_{xy}$ the Hall conductivity; $\mathcal T$ the time-reversal operator; $e$ the charge quantum; $h$ Planck's constant; $N$ the Landau index.

## The Load-Bearing Ideas

### 1. Why lattice electrons look relativistic, and the cone

Graphene is bipartite — a triangular Bravais lattice with a two-atom basis $A,B$ — and expanding the tight-binding bands about a zone corner gives $H=v_F\boldsymbol\sigma\cdot\vec p$ with $v_F\approx3.34\times10^{-3}\approx1/300$, the massless Dirac equation in two spatial dimensions with $v_F$ in place of the invariant speed. Its energies are $E(\vec p)=\pm v_F\lvert\vec p\rvert$, linear and vanishing at $\vec p=0$: the bands touch at the Dirac point with no gap; adding $\mathcal G_{\mathrm{gap}}\sigma_z$ gives $E=\pm\sqrt{v_F^{2}p^{2}+\mathcal G_{\mathrm{gap}}^{2}}$, the Dirac equation with rest mass $m=\mathcal G_{\mathrm{gap}}/v_F^{2}$. The two bands meeting linearly form a cone; the six zone corners give six cones, of which two, $K_+$ and $K_-$, are inequivalent and the rest are related by symmetry. The half-integer Hall offset $\sigma_{xy}=\pm4(N+\frac12)e^{2}$ follows: the $\frac12$ is the Berry phase $\pi$ of a massless Dirac fermion winding about the Dirac point, and the factor $4$ is spin degeneracy times the valley degeneracy $g_v=2$.

### 2. Two isospins, and why the framework's two ideals are not them

Graphene's spinor carries two two-valued labels that must be kept apart: the sublattice pseudospin (an orbital isospin, existing because the cell has two sites, not the electron's spin) and the valley isospin ($K_+$ versus $K_-$, a momentum-space label protected by the large valley separation); with the genuine spin the full count is $2_{\mathrm{sublattice}}\times2_{\mathrm{valley}}\times2_{\mathrm{spin}}=8$ complex components. The algebra $\mathbb B\cong M_2(\mathbb C)$ has two minimal left ideals as Peirce carriers, but they are isomorphic copies of one module, so the index separating them is a copy index and not a chirality; the pair the fifth basis operator separates is instead its eigenspaces $S$ and $S_{\mathrm{c}}$. The arithmetic invites a comparison — a biquaternion field has eight real components, the same count as sublattice$\times$valley for one spin species — but the field is also meant to carry the electron's spin, so the counts do not line up as an identification. This is the article's central caution: the valley structure is a property of the lattice, and the algebra is indifferent to which lattice sits on it.

### 3. The gap is the framework's mass, and that is where it speaks clearly

In the parent the mass term is the linear pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, in which the gradient is off-diagonal between the two chiralities; the gap-opening perturbation has exactly this shape, as the coefficient relating the two components of the pair. Two further gap-opening mechanisms share the algebraic shape: the Haldane mass breaks time-reversal symmetry and gives a gapped state with quantised Hall conductance but no net magnetic flux, and the Kane–Mele mass is spin-dependent and time-reversal-symmetric.

### 4. Topological insulators: bulk gap, protected boundary, $\mathbb Z_2$

A topological insulator has a bulk gap and gapless boundary states whose existence follows from the bulk band structure — bulk–boundary correspondence — not from surface chemistry. For time-reversal-symmetric insulators the invariant takes values in $\mathbb Z_2$, a single bit; time reversal is essential because on a spin-$\frac12$ state $\mathcal T^{2}=-1$, which forces every $\mathcal T$-invariant Hamiltonian to have an even-degenerate spectrum — Kramers degeneracy — and the two partners cannot be split by any time-reversal-symmetric perturbation. The two-dimensional boundary states are helical: counter-propagating modes with spin locked at right angles to momentum, up for one direction and down for the other. In three dimensions the surface carries a two-dimensional gapless Dirac cone traversing the bulk gap, with spin locked to momentum in the surface plane — the same object as in graphene, but living on the boundary.

### 5. Klein tunnelling, and the ledger of transcription

A $p$–$n$ junction is an electrostatic step for the massless cone, and the massless Dirac electrons show the Klein effect of the companion article: the step is transparent rather than reflecting. The transcription of Dirac matter into the framework is exact:

| Material object | Framework object |
| --- | --- |
| two-component spinor | minimal left ideal |
| $v_F\boldsymbol\sigma\cdot\vec p$ | massless Dirac operator with the invariant speed replaced by $v_F$ |
| $E=\pm v_F\lvert\vec p\rvert$ | mass shell in the massless limit |
| gap-opening term | mass term, relating the two components of the pair |
| helical edge states | spinor structure with the Kramers sign |
| Klein tunnelling | massless step problem |

What the framework adds is not a derivation: the location of the mass (the term coupling $S$ and $S_{\mathrm{c}}$), the sign structure of protection ($\mathcal T^{2}=-e_t$ in the algebra, with the commutant a quaternionic line, the algebraic content of $\mathbb Z_2$), and the counting caution above. What it does not supply: the honeycomb lattice, the hopping $\gamma_0$, the Fermi velocity $v_F$, the positions of the Dirac points, the valley degeneracy $g_v=2$, the Berry phase $\pi$, the $\mathbb Z_2$ value of any material, or the band inversion producing it.

### 6. A step in the mass cannot exchange the roots

The potential is **central** and only shifts the mass shell, so a large step can carry the transmitted state onto the other root. The mass is the **chirality-mixing** pair, so a step in the mass moves no frequency and cannot exchange the roots: the wave turns evanescent instead. **Only a term with diagonal action on the letters can produce a pair** — which is why the Klein literature varies the potential and never the mass, and why a spatially varying gap in graphene bounds states instead of creating pairs.

### 7. The one-particle truncation, and the size of its error

Scattering one wavefunction off a step and reading a transmission coefficient is a truncation to one particle. The exact amplitude is $A_1+A_3+\cdots$, and the dropped terms are of order $e^{-\pi m^{2}/(2qE)}=e^{-\pi E_c/(2E)}$ — first order in the pair amplitude, with a half in the exponent because an extra pair costs half the vacuum's action. The error is therefore **not** of order $q^{2}$; it is exponential and depends on $E/E_c$ alone. Safe below $E_c/10$, where the transmission coefficient is right at leading order; meaningless near $E_c$, where the dropped terms are as large as the kept one.

### 8. A step emits, a well keeps

A step and a well create the same pair by the same mass shift, and differ afterwards. The step's transmitted wave is negative-frequency, so the charge leaves as a current and nothing accumulates. A well of finite width keeps the crossed level in place: once the level is degenerate with the filled sea an electron occupies it at no cost, a positron is emitted, and the well is left with $-e$ per crossed level ($-2e$ in three dimensions with both spin projections). That is spontaneous positron emission and a **charged vacuum**. The step's answer is transport and sits in a transmission coefficient; the well's is spectral, and a one-particle truncation cannot see it.

## Five-Sentence Summary

1. Graphene's low-energy electrons obey $H=v_F\boldsymbol\sigma\cdot\vec p$ with $v_F\approx3.34\times10^{-3}$, giving gapless cones $E=\pm v_F\lvert\vec p\rvert$.
2. A gap term $\mathcal G_{\mathrm{gap}}\sigma_z$ is a Dirac mass $m=\mathcal G_{\mathrm{gap}}/v_F^{2}$, and the half-integer Hall offset records a Berry phase $\pi$ with degeneracy $4$.
3. Sublattice pseudospin, valley isospin and spin are three distinct labels, and the framework's two ideals are copies, so they do not supply the valley.
4. Topological insulators have bulk gaps and protected boundary states, classified by $\mathbb Z_2$ with $\mathcal T^{2}=-1$ Kramers degeneracy and helical locking.
5. The framework transcribes the equations exactly, adds the location of the mass and the sign of protection, and supplies none of the material data.

## One-Sentence Version

Dirac matter transcribes exactly into the framework's massless Dirac operator and mass term, but its lattice, valley and material data stay outside the algebra.

## What This Simplification Omits

- The introduction's roadmap; the honeycomb tight-binding derivation; the detailed Peirce-carrier discussion; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the cone and its parameters; the isospin-versus-ideal caution with the component count; the gap mechanisms; the topological-insulator structure; and the transcription table with what is added and not supplied.
