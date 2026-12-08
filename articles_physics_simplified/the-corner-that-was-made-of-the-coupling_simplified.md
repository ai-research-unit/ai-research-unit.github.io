# __The Corner That Was Made of the Coupling: No Debye Length and Fourteen Charges Nothing Carries (simplified)__

----> <a href="../articles_physics/the-corner-that-was-made-of-the-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At $g_{4}=0$ the high-temperature corner keeps its small parameter and loses its one length: the Debye
length diverges rather than shrinking, and the fourteen independent chemical potentials that appear carry nothing, so
the fugacity limit they seem to license is empty.

$$
\boxed{\;\text{parent}:\ \lambda_{D}\sim\frac{1}{g_{4}T}\ \text{and no potentials};\qquad \text{case}:\ \lambda_{D}\to\infty\ \text{and }14\ \text{independent potentials, none populated.}\;}
$$

## The Load-Bearing Ideas

### 1. The parent's length is made of the coupling

At $g_{4}\neq0$ and $T\gg\mu_{\Xi}$ the temporal component of the connection gets a thermal mass from its own
one-loop self-energy,

$$
m_{D}^{2}=g_{4}^{2}T^{2}\Bigl(\tfrac13 C_{A}+\tfrac16 N_{f}+\cdots\Bigr),\qquad C_{A}=4,\quad N_{f}=4,
$$

with the adjoint term largest and every term positive. The static potential is therefore screened over
$\lambda_{D}\sim1/(g_{4}T)$ — the only length the phase has besides the scalars' Compton wavelength. We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.
The corpus
prints its size once, for the adjoint term alone at $g_{4}=0.854$ and $T=8.17\times10^{-15}$:
$\lambda_{D}\approx2.0\times10^{13}$.

### 2. At the value the length diverges

$m_{D}^{2}$ is proportional to $g_{4}^{2}T^{2}$, so at the value it is zero for the reason a square is zero: the
temporal mode's self-energy has no vertex to be built from. The length is the inverse of the coupling, so it does not
shrink — it becomes infinite. This is the point to hold against the reflex that deleting a coupling deletes a
quantity by making it small.

| object | the parent, $g_{4}\neq0$ | the case, $g_{4}=0$ |
| --- | --- | --- |
| Debye mass | $\propto g_{4}^{2}T^{2}$ | $0$ |
| screening length | $1/(g_{4}T)$ | infinite |
| gauge algebra | non-abelian | abelian |
| chemical potentials | none | fifteen, fourteen independent |
| dimensional endpoint | a $3$d gauge theory | none |

The corpus says it twice: "the free connection gas has no Debye length, and its finite-temperature behaviour is a
blackbody's", and "No dispersion depends on $g_{4}$, because no dispersion could: the coupling is gone from the
equations." Neither is a statement about a small coupling.

### 3. The corner is not empty

At $g_{4}=0$ the algebra is abelian, the fifteen currents close ordinarily, and the state space gains fifteen
chemical potentials:

$$
\mathrm{d}\varepsilon=T\,\mathrm{d}\sigma+\sum_{k}\mu_{k}\,\mathrm{d}\rho_{k}+\sum_{a=1}^{15}\varkappa_{a}\,\mathrm{d}q_{a}.
$$

One is not independent — the condensate's $\mathrm{U}(1)$ direction is the trace flow, its charge a function of
$\sum_{k}\rho_{k}$ — so the count is fifteen currents and fourteen independent potentials. In the parent the fifteen
charges are Gauss constraints: a constraint removes states, a potential labels them.

### 4. The fugacity limit is refused, and more sharply than the parent's

A reader will ask whether $z=e^{\mu/T}\to0$, refused in the parent, is now licensed. It is not: "a chemical potential
whose charge nothing carries is a parameter with no conjugate density, and the honest statement is that the case's
fifteen $\varkappa_{a}$ are unpopulated."

The refusal is stronger than the parent's because the obstacle has moved. In the parent there is no charge variable to
conjugate; in the case there is, and it is zero for every state, so $z\to0$ is satisfied by every state at once. A
limit needs a family the parameter orders; here the derivative $\partial\varepsilon/\partial q_{a}$ exists, is
well defined, and is constant.

### 5. The static sector is a free field's

The Matsubara expansion is unchanged, because it is a property of the measure and not of the vertices. What changes
is what the static mode does: at $g_{4}\neq0$ the heavy modes generate its screening mass, and at the value they
generate zero, so the static mode is a free field with a free field's propagator. The reduction still happens; it
arrives at a free theory.

The count is thirty: two transverse polarisations per label, fifteen labels, with the longitudinal and timelike modes
removed by a Gauss law whose right-hand side is zero. Then

$$
\varepsilon_{\mathrm{cxn}}=\pi^{2}T^{4},\qquad p=\frac{\varepsilon}{3},\qquad s=\frac{4\pi^{2}}{3}T^{3},
$$

because $30\cdot\tfrac{\pi^{2}}{30}=\pi^{2}$ exactly. A different polarisation count would leave a coefficient that
is not $\pi^{2}$, so the number checks the count.

### 6. Two absences, one cause — and the inversion

The same zero deletes the screening length and the equilibration time. The exchange term is
$-g_{4}f_{abc}A_{b}X_{c}$, so the relaxation rate is of order $g_{4}^{2}$ and at the value it is zero: the two baths
keep whatever temperatures their history gave them, and a two-temperature state is generic rather than fine-tuned.
Its stress is not an equilibrium stress, though its trace still vanishes as the sum of two zeros.

| $g_{4}$ | screening length | independent potentials |
| --- | --- | --- |
| $0$ | infinite | $14$ |
| any $g_{4}\neq0$ | $1/(g_{4}T)$ | $0$ |

There is no middle row. The parent's corner has a length and no potentials; the case's has potentials and no length;
no value of $g_{4}$ gives both. The two are exchanged across a point, not traded continuously.

### 7. The endpoint, and what still computes

At $T\gg\mu_{\Xi}$ the parent reduces to a three-dimensional gauge theory, and the reduction's coupling is built from
$g_{4}$ and $T$. At the value there is no dimensionally reduced gauge theory to arrive at, because that coupling is
the one that vanished. What remains is a blackbody with thirty degrees of freedom — the corner's honest output, and a
thermodynamic statement of the same kind the potentials are.

## What Is Not Claimed

- That nothing happens at high temperature. Something does: fourteen independent potentials appear, the static sector
  becomes a free field's, and the connection gas becomes a blackbody.
- That the fugacity limit is licensed. It is available in form and empty in content, and the emptiness is the
  article's second result.
- That the fourteen potentials are a gain in physics, or that they are populated. They are well defined, conserved,
  and conjugate to nothing that a state carries.
- That the value deletes the corner. The parameter $\mu_{\Xi}/T$ survives untouched; only the length it was used to
  reach is gone.
