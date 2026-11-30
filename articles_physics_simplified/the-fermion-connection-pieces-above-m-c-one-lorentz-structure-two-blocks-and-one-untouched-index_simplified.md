# __The Fermion–Connection Pieces Above $M_{\mathrm{VR}}$: One Lorentz Structure, Two Blocks and One Untouched Index (simplified)__

----> <a href="../articles_physics/the-fermion-connection-pieces-above-m-c-one-lorentz-structure-two-blocks-and-one-untouched-index.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Row $2$ produces one interaction — $\bar\xi A\xi$, with one gamma structure, fifteen generators, two representation blocks and the copy index inert — its strength being $g_4$, row $1$'s constant and not a second coupling.

## The Load-Bearing Ideas

### 1. Two blocks, and the same coupling in both

$$
D_{\imath}\xi_i=\partial_{\imath}\xi_i-ig_4\sum_a\sum_jA_{a,\imath}(t_a)_{ij}\xi_j,\qquad D_{\imath}\bar\xi_i=\partial_{\imath}\bar\xi_i+ig_4\sum_aA_{a,\imath}\sum_j\bar\xi_j(t_a)_{ji},
$$

one carrying the index up and the other down, which is the whole of the sign difference; for $\xi\in\bar{\mathbf4}$ the generator matrices are $-t_a^{T}$, the conjugate representation's matrices, and the count of them is the same fifteen. The same $g_4$ in both blocks is the statement that this is one force: a theory with different couplings for $\mathbf4$ and $\bar{\mathbf4}$ would not be a gauge theory of the connection it writes, and the identity of the coupling across representations is what makes the sector a sector.

### 2. One Lorentz structure at dimension four

| candidate | verdict | reason |
|---|---|---|
| $\gamma_{\imath}$ | admitted | vector, dimension four |
| $\sigma_{\imath\jmath}=\tfrac{i}{2}[\gamma_{\imath},\gamma_{\jmath}]$ | excluded | the Pauli term is dimension five |
| $\gamma_{\imath}\gamma_5$ | excluded | parity-odd and equivalent to the vector up to a total derivative, or axial with no partner |
| $\mathbb{1}$ | excluded | a scalar density with a fermion bilinear and no derivative, dimension four but not a current |

So the vertex is one shape and not four; the axial current is a member of the same $\gamma_{\imath}$ structure for a massless field, and it is not written separately because for a Weyl field the vector and axial combinations are the same bilinear.

### 3. One hundred and twenty-eight entries per block, and the copy index nowhere

Each block is a $4\times4$ matrix of gamma structures times a $4\times4$ matrix of generators, so entries per block $=4\times4\times4\times2=128$, counting the four gamma components, the four-by-four generator matrix and the two chiralities of the Weyl field — two blocks give a doubled structure, and the doubling is the representation's and not a second vertex. The vertex is $\bar\xi_f\gamma_{\imath}t_a\xi_f$, with $f$ summed and $\alpha$ nowhere: the copy index is a commutant, $[X\otimes\mathbb{1}_2,\mathbb{1}_4\otimes M]=0$, so no generator sees $\alpha$ and a rotation mixing the two copies commutes with every generator and is not gauged.

### 4. Three consequences of the inert copy index

First, the Yukawa matrix can live on $\alpha$ and nowhere else: it cannot carry a quartet index (invariance), cannot carry a momentum (locality), and can carry $\alpha$ because $\alpha$ is the one label the group does not touch — which is why the Yukawa block is a $2\times2$ matrix and not a $16\times16$ one. Second, flavour has no gauge quantum number above $M_{\mathrm{VR}}$: the two copies are degenerate in every gauge interaction, so the fermion–connection vertex is diagonal in $\alpha$ and the only place flavour appears is the Yukawa. Third, the copy basis is unobservable: a $\mathrm{U}(2)$ acting on $\alpha$ is a symmetry of the whole Lagrangian except the Yukawa, and it is what removes six of a Yukawa matrix's eight entries.

### 5. The current: covariantly conserved, ordinarily not

$$
j_{\xi,a,\imath}=\sum_{f=1}^{16}\bar\xi_f\gamma_{\imath}t_a\xi_f,\qquad \sum_{\imath}\varepsilon_{\imath}\partial_{\imath}j_{\xi,a,\imath}\ne0,\qquad \sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{\xi,a,\imath}=0,
$$

so no conserved charge exists in this phase: a conserved current requires a global symmetry of the full Lagrangian, and the only global symmetry here is the copy $\mathrm{U}(2)$, which acts on $\alpha$ and not on the connection. This is the phase's sharpest difference from the Standard Model: there flavour currents are conserved at tree level and the charges are physical, while here the gauge current is covariantly conserved and its charge is not, because the connection itself carries the charge.

## Five-Sentence Summary

1. Row $2$ gives one vertex with one gamma structure, fifteen generators, two blocks and the same coupling $g_4$ in both.
2. The two blocks differ only by a sign and a transpose, the conjugate representation using $-t_a^{T}$ with the same fifteen matrices.
3. Dimension four admits only $\gamma_{\imath}$, the Pauli term carrying dimension five and the other candidates failing on parity or on being no current.
4. Each block carries $4\times4\times4\times2=128$ entries, and the copy index appears nowhere, being a commutant of the gauge action.
5. That inertness puts the Yukawa matrix on $\alpha$ as a $2\times2$ object, leaves flavour with no gauge quantum number, and makes the copy $\mathrm{U}(2)$ the unobservable basis — while the current is covariantly conserved and ordinarily not, so no conserved charge exists.

## One-Sentence Version

One vertex $\bar\xi A\xi$ with one gamma structure, two blocks and an untouched copy index, and a current whose covariant divergence vanishes while its ordinary divergence does not, so the phase has no conserved charge.

## What This Simplification Omits

- The checks list of seven items, the summary, and the notation table and further reading.

Kept: both covariant derivatives and the conjugate sign; the single-coupling remark; all four Lorentz candidates with reasons and the axial remark; the $128$ count; the commutator statement; all three consequences with the $2\times2$ Yukawa and the six removed entries; the current display; and the Standard Model contrast.
