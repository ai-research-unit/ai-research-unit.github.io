# __The Discipline of a Limit: Truncation, Error Bar, Arrow and Check (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every corner of the approximation lattice is reached by discarding something from the eight-line Lagrangian, every discard costs a known amount, and four requirements make that cost explicit — a truncation with its error, an arrow, a known check and a named failure — so that a calculation omitting any of them is a claim rather than a result.

$$
\text{truncation with error}\;\to\;\text{arrow}\;\to\;\text{known check}\;\to\;\text{named failure.}
$$

All four attach to one subtraction, $\mathcal{L}_{\mathrm{corner}}=\mathcal{L}^{(4)}-\mathcal{L}_{\mathrm{discarded}}$, and the second column's contents differ in kind between corners: for most it is a ratio of terms, for the classical corner it is the loop sum $\sum_{n\ge1}\left(\frac{1}{2\pi}\right)^n\mathcal{L}_n$ — which is not a set of terms of $\mathcal{L}$ at all — and for the large-coupling corner it is the expansion itself rather than a term.

Why four and not one: an error bar alone says how wrong the answer might be but not what the answer is; the arrow says what was discarded and therefore what the answer should be; the check says whether the arrow was drawn correctly, by comparing against a case already known independently; and the failure says where the corner ends, which a reader needs to know before using it.

## The Load-Bearing Ideas

### 1. The four requirements

| # | Requirement | What it forces | What its absence looks like |
|---|---|---|---|
| 1 | the truncation and its error | a number and a size, e.g. "to $\mathcal{O}(v^2/c^2)$, tree level, error $\approx10^{-5}$" | a limit quoted as exact, with the first neglected term larger than the effect discussed |
| 2 | the arrow | an explicit derivation from the eight-line Lagrangian to the corner | a corner asserted as a separate theory, with no statement of what was dropped |
| 3 | the known check | a result already established independently, reproduced | a formalism validated only against itself |
| 4 | the named failure | the effect the corner cannot produce, stated | a corner presented as universal, and an unexplained discrepancy later |

The fourth is what distinguishes a systematic study from a collection of claims: a corner that reproduces five known results and silently misses a sixth has been validated on the five, and the sixth is where the reader learns the boundary.

### 2. Requirement one: the truncation and its error

The statement has a fixed form — "to $\mathcal{O}(x^n)$ in the coordinate $x$, with the other coordinates at the stated values, the error is the size of the first neglected term" — and nothing shorter is usable, because the reader cannot reconstruct which coordinate dominated.

The worked example, in hydrogen: the electron's speed is $v=Z\alpha c$ (with $Z$ the nuclear charge and $\alpha$ the fine-structure constant), so the non-relativistic coordinate is $Z\alpha=7.3\times10^{-3}$ and its square is $5.3\times10^{-5}$, so a calculation kept to $\mathcal{O}(v^2/c^2)$ carries a relative error of order $10^{-5}$ from that coordinate alone, and the honest statement is "error $\approx10^{-5}$, dominated by the relativistic expansion".

Dominance and quadrature: errors from independent coordinates add in quadrature and errors from the same coordinate do not — a calculation at $\mathcal{O}(\alpha)$ and $\mathcal{O}(v^2/c^2)$ has two independent remainders, of order $2.3\times10^{-3}$ and $5.3\times10^{-5}$, whose sum in quadrature is $2.3\times10^{-3}$; the electroweak one dominates by a factor of forty, and quoting $10^{-5}$ as "the" error would be false. One coordinate can swamp another completely: a matching coefficient computed to $\mathcal{O}(p^2/\Lambda^2)$ but used at $p/\Lambda=1$ has no error bar at all, because the expansion has no small parameter where it is being used, and in that case the requirement is to say so and change corner rather than to quote a number.

### 3. Requirement two: the arrow

An arrow is a derivation, and there are only three ways to draw one: substitute an ansatz — write the field as an amplitude times a phase $e^{iS2\pi}$ and read real and imaginary parts — integrate out a heavy field, solving its equation of motion and substituting or expanding the propagator at low momentum — or expand in a basis, projecting on operators of increasing dimension or powers of $1/m$.

Every arrow starts at a row of the complete Lagrangian: the scalar's kinetic row produces the phase and hence the Hamilton–Jacobi function, the $W$ mass row with the charged-current rows produces the four-fermion operator, and the fermion kinetic row expanded in $1/m$ produces the Pauli terms — an arrow that cannot be traced to a row is not an arrow.

The arrow also fixes what is *not* dropped: integrating out the $W$ does not merely delete it, since the deletion generates a contact term with a coefficient fixed by the mass and the coupling that were removed — a corner with no generated term is a truncation and not an integration, and the difference matters as soon as a loop is computed inside the corner.

### 4. Requirement three: the known check

Each corner has a result it must reproduce, and reproducing it validates the arrow: the classical relativistic corner gives the Hamilton–Jacobi equation from the phase, the Proca and Klein–Gordon dispersion laws, and $g=2$; the classical non-relativistic corner gives the Thomas factor $\tfrac12$ in the spin–orbit term and the Bohr spectrum; the quantum non-relativistic corner gives the Lamb shift, hyperfine splitting and $a_e$; the WKB corner gives Bohr–Sommerfeld quantisation and the Born amplitude from the eikonal phase; the low-energy corner gives the muon lifetime from $G_F$ and $\beta$ decay; the mean-field corner gives the Euler and continuity equations with quantised circulation $h/m$; and the large-coupling corner gives the instanton action $8\pi^2/g^2$ and the $\mathrm{U}(1)$ anomaly.

The check is independent or it is nothing: reproducing a result used to construct the corner proves only consistency, while the Thomas factor is a genuine check because it is measured, the muon lifetime because $G_F$ is measured at low energy, and the instanton action because the exponential is invisible in every order of perturbation theory.

### 5. Requirement four: the named failure

Every corner fails somewhere and the failure is part of its specification: the classical relativistic corner has no anomalous moment, predicting $a_e=0$ against a measured $1.16\times10^{-3}$, so a reader using it for a magnetic moment is wrong in the third digit with no way to know from within the corner.

The classical non-relativistic corner loses the Lamb shift twice over: its fine structure has the right $j$-dependence and the right Thomas factor and keeps the $2s_{1/2}$–$2p_{1/2}$ degeneracy the Dirac spectrum has, while the Lamb shift breaks that degeneracy by $1.4295\times10^{-34}$ and is a loop effect the $h\to0$ corner cannot produce at any order of its own expansion. The quantum non-relativistic corner loses pair production and therefore positronium, and the running of $\alpha$ above $2m_e$ with it.

The WKB corner fails at a turning point, where the wavefunction diverges and the region must be replaced by an Airy function with connection formulas — a localised and repairable failure, which is what makes the corner useful. The low-energy corner cannot produce the $W$'s own width, since the $W$ is integrated out and its decay is a matching condition on the four-fermion coefficient. The mean-field corner has no quantum potential, dropping the term that produces interference between separated packets, so it reproduces the Euler equation and quantised circulation but not the double slit. And the large-coupling corner has no error bar, which is its honest failure: in general there is no expansion parameter there, and a number computed is either exact by a symmetry, controlled by a lattice spacing, or uncontrolled.

### 6. The failure ledger

One table is the most useful page of the section: each corner with what it reproduces and what it cannot — classical relativistic (field equations, $g=2$, tree widths; not $a_e$, running, anomalies, $h\to\gamma\gamma$); classical non-relativistic (Thomas factor, Bohr spectrum; not the Lamb shift, degeneracy breaking, $a_e$); quantum non-relativistic (Lamb shift, hyperfine, $a_e$; not pairs, positronium, running above $2m_e$); WKB (Bohr–Sommerfeld, eikonal phase, spin precession; not tunnelling, caustics beyond the Airy repair); low energy (muon lifetime, $\beta$ decay, the $d\le4$ list; not the $W$ as a propagating field); mean field (Euler, continuity, quantised circulation; not the quantum potential, the double slit, the discrete spectrum); large coupling (instanton action, anomaly, confinement; nothing with a controlled error bar in general). A reader who knows which row their problem is in knows which corner to use and which of its failures will bite.

## Five-Sentence Summary

1. Four requirements — truncation with error, arrow, known check, named failure — discipline every subtraction that produces a corner of the lattice.
2. The truncation must quote a number, a size and the dominating coordinate, as in hydrogen where $(Z\alpha)^2=5.3\times10^{-5}$ and the electroweak remainder $2.3\times10^{-3}$ dominates by a factor of forty.
3. The arrow must be one of three derivations traceable to a row of the eight-line Lagrangian, and an integration must generate the contact term it implies.
4. The check must be independent of the corner's construction, which the Thomas factor, the muon lifetime and the instanton action each are.
5. Every corner names its failure — $a_e=0$ against $1.16\times10^{-3}$, no Lamb shift at $1.4295\times10^{-34}$, no positronium, no turning-point accuracy, no $W$ width, no double slit, no error bar in general.

## One-Sentence Version

A corner counts as a result only when it states its truncation and error, derives itself from a row of the complete Lagrangian, reproduces an independently known number, and names the effect it cannot produce.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the eight-row subtraction table, the per-case arrow-technique table, the per-case known-check table with its "what success means" column, and the cross-references to the lattice, large-coupling and individual corner articles.

Kept: the claim with the boxed arrow chain; the subtraction and the differing kinds of $\mathcal{L}_{\mathrm{discarded}}$; the why-four argument; the four-row requirements table; the fixed truncation form; the hydrogen values $7.3\times10^{-3}$, $5.3\times10^{-5}$ and $10^{-5}$; the quadrature rule with $2.3\times10^{-3}$ and the factor of forty; the swamp case; all three arrow techniques with the phase ansatz; the row-provenance examples and the no-arrow rule; the contact-term rule; all seven known checks with $g=2$, $\tfrac12$, $G_F$, $h/m$ and $8\pi^2/g^2$; the independence argument; all seven named failures with $1.16\times10^{-3}$ and $1.4295\times10^{-34}$; and the full ledger in prose.
