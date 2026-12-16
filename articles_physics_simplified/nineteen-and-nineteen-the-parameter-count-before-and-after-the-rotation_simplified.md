# __Nineteen and Nineteen: The Parameter Count Before and After the Rotation (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/nineteen-and-nineteen-the-parameter-count-before-and-after-the-rotation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Standard Model has nineteen parameters; written in the symmetric phase it displays sixty numbers and nineteen survive, written in the broken phase it displays nineteen and none is redundant, and the two counts agree stratum by stratum:

$$
60\;\xrightarrow[\;41\text{ removed}\;]{}\;19\;\equiv\;19.
$$

The equality is not obvious because the two descriptions do not look alike: one carries three gauge couplings and two scalar parameters, the other one charge, one mixing angle, one vacuum value and one mass; one carries three complex Yukawa matrices, the other nine masses and four mixing parameters — and a reader who counts the letters will get different answers unless the map between the two sets of letters is written.

## The Load-Bearing Ideas

### 1. The symmetric count: sixty written, forty-one removed, nineteen physical

| Sector | Written | Group acting | Stabiliser | Physical |
|---|---|---|---|---|
| gauge | $3$ | — | — | $3$ |
| scalar | $2$ | — | — | $2$ |
| vacuum angle | $1$ | — | — | $1$ |
| quark flavour | $36$ | $U(3)_Q\times U(3)_u\times U(3)_d$, $27$ | $U(1)_B$, $1$ | $10$ |
| lepton flavour | $18$ | $U(3)_L\times U(3)_e$, $18$ | $U(1)^3$, $3$ | $3$ |
| total | $\mathbf{60}$ | $\mathbf{45}$ | $\mathbf{4}$ | $\mathbf{19}$ |

The rule of the count: the physical number is the written number less the dimension of the group that acts, plus the dimension of the subgroup that leaves the couplings in their diagonal form — and the last term is not a fudge, since after diagonalisation a residual abelian group remains and it acts on nothing. The removal graded by sector: the quark sector loses $36-27+1=26$ and the lepton sector $18-18+3=15$, and the two add to forty-one.

The forty-one are the freedom of choice of flavour basis: not small, not approximately zero, and no measurement could ever see them — a count that kept them would be a count of the Lagrangian's letters and not of the theory. The sums are $3+2+1+36+18=60$ written, $60-41=19$ physical.

### 2. The broken count: nineteen written, none removed

By sector: strong $1$, electroweak $2$, scalar $2$, vacuum angle $1$, quark flavour $10$, lepton flavour $3$ — written $19$, removed $0$, physical $19$. Nothing is removed because the mass basis is a choice already made: once the nine masses are numbers, the bi-unitary transformations that produced them have been spent, and the only freedom left is a residual abelian group acting on each species by a phase, which changes nothing — so the count of written numbers is the count of physical ones.

The quark flavour block is ten: six masses and four mixing parameters — a general $3\times3$ unitary has nine parameters, rephasing the six quark fields removes $2N-1=5$ for $N=3$, and four remain. The lepton flavour block is three, all masses and no mixing: in the minimal model there is no right-handed neutrino, so there is no leptonic mixing matrix to count — the matrix exists in principle, but it multiplies a neutrino mass term the model does not have, and a matrix that multiplies nothing is not a parameter.

### 3. The typology: what kind of object each number is

A second cut, by kind of mathematical object, which is the one that says what would have to be built: four *group coordinates* (the mixing parameters, a point in a parameter space the algebra supplies); three *connection normalisations* ($g_s$, $g$, $g_{\mathrm Y}$, the size of a coupling in a covariant derivative); one *central phase* ($\theta_{\mathrm{QCD}}$, the phase of a topological term); ten *eigenvalues* (the nine fermion masses and $M_H$, that is spectra of operators); and one *scale* ($v$, the one dimensionful normalisation) — five kinds summing to nineteen, and the classification is exhaustive, since a number in a Lagrangian is a coupling, a phase, an eigenvalue or a scale, and the mixing angles are coordinates with no other home.

The kinds matter more than the sectors: the sector split is about physics, the kind split about what would have to be built — a group coordinate needs a group and a selection principle, a connection normalisation a connection and a normalisation principle, a central phase a topology and a value, an eigenvalue an operator and a spectral principle, a scale a mechanism that breaks dilatation invariance.

Cut instead by what the framework can represent: eight have a setting — mixing, couplings and vacuum angle, where the group, the connection and the phase are represented but the value is free; nine have an eigenvalue only — the fermion masses, where there is a mass term but no spectral principle; and two have nothing — $v$ and $M_H$, with no scale mechanism and no scalar mass principle.

### 4. The map between the two tables

Row by row: $g_s$ maps to $g_s$ identically; $g$ and $g_{\mathrm Y}$ map to $e$ and $\theta_W$ by $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$ and $\tan\theta_W=g_{\mathrm Y}/g$; $\mu^2$ and $\varpi_{\mathrm{cpl}}$ map to $v$ and $m_h$ by $v^2=\mu^2/\varpi_{\mathrm{cpl}}$ and $m_h^2=2\varpi_{\mathrm{cpl}}v^2$; the three Yukawa matrices $y_u,y_d,y_e$ map to the nine masses and four mixing parameters as singular values and the mismatch of the two diagonalisations; and $\theta_{\mathrm{QCD}}$ maps to itself.

The flavour row is the only one where the map is not a coordinate change on a fixed number of letters: three complex $3\times3$ matrices carry fifty-four real numbers, thirty-six plus eighteen, and the broken side carries thirteen — the difference is the forty-one, and the map is many-to-one, the same thirteen physical numbers arising from a forty-one-dimensional family of matrices, which is what a redundancy is. The gauge and scalar rows are coordinate changes on two-dimensional spaces, invertible, so nothing is removed and nothing is created and the names change because the basis changes.

### 5. Why the count cannot drift

Three ways a count can fail, and none happens here: a piece with no coefficient — impossible, since every quadratic piece carries one and every interaction carries one; a coefficient shared by two pieces in one description and not in the other — the $W_+W_-ZZ$ vertex is fixed by $e$ and $\theta_W$ in the broken phase and by $g$ and $g_{\mathrm Y}$ in the symmetric one, and the sharing is the same sharing under the map; and a parameter multiplying nothing in one description and something in the other — $\theta_{\mathrm{QCD}}$ multiplies nothing in both, because its operator is a total derivative before and after the breaking.

The structural reason is one sentence: the rotation is an invertible change of basis in the space of fields, and a change of basis cannot change the number of independent coefficients of a function of those fields — the count is a property of the function, and the two descriptions are two writings of one function. The cross-check with the piece count agrees: of forty-nine pieces twenty-nine are quadratic, fourteen of the twenty-nine carry unit normalisation by the canonical form, and the other fifteen carry three couplings, two vector masses, one scalar mass and nine fermion masses, $3+2+1+9=15$.

## Five-Sentence Summary

1. The symmetric phase writes sixty numbers and the broken phase nineteen, and the equality holds because forty-one of the sixty are flavour-basis freedom that no measurement can see.
2. The rule is written minus the dimension of the acting group plus the stabiliser, giving $36-27+1=10$ for quarks and $18-18+3=3$ for leptons, and $26+15=41$ removed in all.
3. The broken phase removes nothing because the mass basis is already chosen, leaving six masses and four mixing parameters in the quark block and three masses in the lepton block.
4. Cut by kind, the nineteen are four group coordinates, three connection normalisations, one central phase, ten eigenvalues and one scale — and cut by representability, eight have a setting, nine an eigenvalue only, and two nothing.
5. The flavour map is many-to-one from fifty-four real numbers to thirteen, while the gauge and scalar maps are invertible coordinate changes, so no count can drift and an invertible change of basis cannot alter the number of independent coefficients.

## One-Sentence Version

Sixty written numbers reduce to nineteen in the symmetric phase and nineteen stand unreduced in the broken phase, and the agreement is not a coincidence but the statement that a change of field basis cannot change the number of independent coefficients of the Lagrangian.

## What This Simplification Omits

- The summary, notation table, further reading, and the nine numbered checks in their original numbering, compressed here to the closing cross-check.

Kept: the claim; the boxed chain $60\to19\equiv19$; the not-obvious argument; the full symmetric table with both group dimensions and the $U(1)_B$ and $U(1)^3$ stabilisers; the rule and the non-fudge remark; the $26$ and $15$ removals summing to $41$; the no-measurement argument; the broken table by sector; the mass-basis argument; the $9-5=4$ mixing count; the empty leptonic matrix argument; the full five-kind typology with counts; the kinds-over-sectors argument and all five requirements; the setting/eigenvalue/nothing cut with $8$, $9$, $2$; the five-row map with all relations; the $54\to13$ many-to-one flavour argument; the invertible gauge and scalar rows; the three failure modes with the $W_+W_-ZZ$ and $\theta_{\mathrm{QCD}}$ cases; the change-of-basis argument; and the $49/29/14/15$ cross-check.
