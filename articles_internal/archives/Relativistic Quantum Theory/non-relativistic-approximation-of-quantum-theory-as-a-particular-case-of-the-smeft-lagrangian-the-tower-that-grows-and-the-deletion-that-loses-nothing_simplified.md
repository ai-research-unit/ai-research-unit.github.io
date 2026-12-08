# __Non Relativistic Approximation of Quantum Theory as a Particular Case of the SMEFT Lagrangian: The Tower That Grows, and the Deletion That Loses Nothing (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="non-relativistic-approximation-of-quantum-theory-as-a-particular-case-of-the-smeft-lagrangian-the-tower-that-grows-and-the-deletion-that-loses-nothing.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** This corner is Case $4$ of the $(h,v/c)$ quadrants — the velocity coordinate cut and the loop coordinate kept — and it is unlike the other three because the expansion generates an infinite tower of higher-dimension operators ($\mathbf D^{2}/2m$, $\mathbf D^{4}/8m^{3}$, $c_F\,e\boldsymbol\sigma\cdot\mathbf B/2m$, $c_D\,e\nabla\cdot\mathbf E/8m^{2}$, and on) while the parameter count stays at $19\to19$ with no coefficient free, the deleted pair survives compressed into $c_F$, the error is $e^{-2mr}$ rather than a power of the expansion parameter, and $\frac{1}{2\pi}$ enters as an axiom.

**Symbols:** $h$ Planck's constant and $\frac{1}{2\pi}$ the reduced constant; $v/c$ the velocity coordinate; $m$ the fermion mass; $\mathbf D=\nabla-ie\mathbf A$ the gauge-covariant derivative and $D_0=\partial_0+ieA_0$; $\boldsymbol\sigma$ the Pauli matrices; $\mathbf B$ and $\mathbf E$ the magnetic and electric fields; $c_F,c_D$ matching coefficients; $a_e$ the electron anomalous moment; $\alpha$ the fine-structure constant and $Z$ the nuclear charge; $r$ distance and $r_j,p_k$ position and momentum components; $\delta_{jk}$ the Kronecker delta; $\Box_\Phi$ the d'Alembertian of the material sector.

## The Load-Bearing Ideas

### 1. The quadrant, and why its scope is a consequence

The four quadrants of the $(h,v/c)$ plane are relativistic quantum theory (both kept, Case $1$), relativistic non-quantum (loop cut, Case $2$), non-relativistic non-quantum (both cut, Case $3$), and this category (velocity cut, loop kept, Case $4$). The loop's presence is measurable in three places: the Lamb shift at $1.4295\times10^{-34}$, the hyperfine splitting at $1.9194\times10^{-34}$, and the anomalous moment to twelve digits, $a_e=1.15965218059(13)\times10^{-3}$; a corner without the loop could produce none of the three. No article here uses $\Box_\Phi$: the kinetic operator is $\mathbf D^{2}/2m$ plus corrections, the spin-$0$ field equation is the Schrödinger equation, and time is a parameter rather than a coordinate on the cone. The corner covers the fermion and Maxwell rows, which is NRQED, and its scope is a consequence of the quadrant rather than editorial history: quantum information is a non-relativistic subject — no protocol needs the antiparticle and none needs a loop — so the quadrant keeping $\frac{1}{2\pi}$ while cutting $v/c$ is exactly where the information-theoretic content lives.

### 2. One cut, and the other half of it

The velocity cut acts on the fermion row and produces a two-component field; the antiparticle does not vanish, it is integrated out: $\bar{\tilde\Xi}(i\sum_\mu\varepsilon_\mu\gamma_\mu D_\mu-m)\tilde\Xi\xrightarrow{v/c\to0}\tilde\Xi^{\dagger}(iD_0+\frac{\mathbf D^{2}}{2m}+\frac{\mathbf D^{4}}{8m^{3}}+c_F\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf B+c_D\frac{e}{8m^{2}}\nabla\cdot\mathbf E)\tilde\Xi$. The field row passes untouched because Maxwell's density is already velocity-free — which is why the electromagnetic corner keeps its radiation while the matter corner loses its pairs. Three routes reach the same operator list and must agree: Foldy–Wouthuysen block-diagonalises the Dirac Hamiltonian in powers of $1/m$; elimination solves for the small component, whose energy cost is $2m$, and substitutes; matching writes every allowed operator and fixes its coefficient against full QED. The third route makes the corner predictive beyond its leading terms because it produces $c_F$ rather than assuming it, and the second is where the pair goes: the small component is heavy, so removing it is an integration at $2m$, paid for with contact terms. Deleting a field and deleting a coordinate are different operations with different price structures: here the deletion is of a field at a scale far above the physics of interest.

### 3. The ledger that goes up

This is the article's central result, and its fourth row's two entries do not move together:

| Case | Move | Rows | Parameters |
| --- | --- | --- | --- |
| $1$ | nothing cut | $49\to5$ (one carrier at a time) | $19\to4$ |
| $2$ | loop cut | $49\to49$ | $19\to19$ |
| $3$ | both cut, ordered | $49\to49$, one term generated | $19\to19$ |
| $4$ | velocity cut | rows generated: an infinite tower | $19\to19$, and no coefficient is free |

A reader who has absorbed the pattern expects rows and parameters to move together — de-gauging takes $49$ to $29$ and $19$ to $10$, the restriction takes $49$ to $5$ and $19$ to $4$ — and Case $4$ breaks the pattern by growing rows while adding none. Matching writes every operator allowed by Hermiticity, rotational invariance, parity, charge conjugation and the residual $\mathrm U(1)$ with an arbitrary coefficient, then fixes the coefficients by requiring the corner and full QED to agree on one observable each, so the tower is a faithful compression of the physics that was cut, ordered by the power of $v/c$ at which it acts. The tower terminates in practice, since the expansion is in $v/c$ and $1/m$, so a finite prefix is a calculation with a stated remainder: a reader counting parameters finds nineteen, a reader counting operators finds infinitely many.

### 4. Deletion is not loss

Four corners delete something and only one keeps what it deleted: Case $2$ deletes the loop sum and nothing remains ($a_e=0$, constant couplings, no $h\to\gamma\gamma$); Case $3$ deletes the pair and the dynamical $\mathbf B$ and an exponential tail remains, $e^{-2mr}$, with a coefficient $1/2m^{2}c^{2}$ recording the removed relativity; Case $4$ deletes the pair as an external state and its whole content remains in $c_F$, $c_D$ and the rest. The thesis in one line: $c_F=1+\frac{\alpha}{\pi}+\cdots$ is where the antiparticle went — not absent from the corner but inside a coefficient. This distinguishes a corner from a truncation: a truncation drops terms and pays a remainder, while an effective theory integrates out a scale and pays with coefficients, so no information about the deleted physics is lost at the order computed. The test: ask whether a deleted effect is recoverable from the corner's own coefficients at higher order — if yes, the deletion was an integration, if no, a truncation; $a_e$ is not recoverable in Case $2$ at any order. One boundary: in Case $4$ the pair is deleted as an external state, not as an internal line, so positronium and $e^{+}e^{-}\to\ldots$ are outside while the pair's virtual effects are inside by construction.

### 5. The error smaller than its parameter, and the fourth failure mode

The discipline requires an error bar equal to the first neglected term, and this corner's number is far below the rule's estimate: the non-relativistic expansion gives $(Z\alpha)^{2}=5.3\times10^{-5}$, the omitted pair terms give $e^{-2mr}$ — $e^{-2/\alpha}\approx e^{-274}$ at the Bohr radius — the matching coefficients are $\mathcal O(\alpha^{n})$ known to high order, and the actual limitation is an external input, the proton radius. The second row is the exception: a corner deleting a field heavier than the inverse distance of interest pays an exponential rather than a power, because the deleted field's propagator at distance $r$ carries $e^{-2mr}$; so the corner's accuracy is not set by $v/c$ at all. That is why NRQED computes the electron's moment to twelve digits and the hydrogen spectrum to $10^{-15}$ — a corner whose error were $(Z\alpha)^{2}=5.3\times10^{-5}$ could do neither. The corner adds a fourth failure mode to the section's three (the moved coordinate, $5.3\times10^{-5}$; the absent loop, $1.2\times10^{-3}$; the algebra refusing — no three-level system); the new one is an imported coefficient, the proton radius, about $4\%$ between its electronic-hydrogen and muonic-hydrogen determinations, with the muonic-hydrogen Lamb shift measured to $202.37\ \mathrm{meV}$. The corner is not the limit — the limit is the radius — so the largest error term in a precision calculation is neither of the two coordinates.

### 6. $\frac{1}{2\pi}$ as an axiom

Across the four quadrants $\frac{1}{2\pi}$ has three different statuses, and this quadrant's is the strictest: it is an axiom, $[r_j,p_k]=i\frac{1}{2\pi}\delta_{jk}$, not a derived object, and the corner inherits the canonical commutator rather than generating it. Not claimed: the corner is not new physics with new knobs, and its tower is not an infinite-parameter theory in use but an ordered series; the quadrant's scope excludes positronium and pair production as external states; and no coefficient of the tower is free.

## Five-Sentence Summary

1. Case $4$ cuts the velocity coordinate and keeps the loop, giving non-relativistic quantum theory, verified by the Lamb shift at $1.4295\times10^{-34}$, the hyperfine splitting at $1.9194\times10^{-34}$ and $a_e=1.15965218059(13)\times10^{-3}$.
2. The velocity cut turns the Dirac field into a two-component field plus a tower of $1/m$ operators, with the pair integrated out at $2m$.
3. The ledger grows rows while parameters stay at $19\to19$, every coefficient fixed by matching.
4. The deleted pair survives inside $c_F=1+\frac{\alpha}{\pi}+\cdots$, so deletion is integration rather than truncation.
5. The error is $e^{-2mr}$, about $e^{-274}$ at the Bohr radius, far below $(Z\alpha)^{2}=5.3\times10^{-5}$, and the practical limit is the proton radius at about $4\%$.

## One-Sentence Version

Cutting velocity while keeping the loop yields an effective theory that grows an infinite operator tower without adding a single free parameter, keeps the deleted antiparticle inside $c_F$, and pays an exponential rather than a power — with $\frac{1}{2\pi}$ as an axiom.

## What This Simplification Omits

- The introduction's full section map; the corner-versus-category scope discussion; the checks and corners-inside-it sections; the established-versus-interpretation summary; the notation table and further reading.

Kept: the claim; the symbol list; the quadrant and its measurable loop content; the cut with its three routes; the ledger table; the deletion thesis with its test; the error analysis with the fourth failure mode; and the axiom status of $\frac{1}{2\pi}$.
