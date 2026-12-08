# __Local and Low Energy: The Derivative Cut and the Fermi Theory (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="local-and-low-energy-the-derivative-cut.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Move the derivative coordinate, $p/\Lambda\to0$ (momentum over the heavy scale), and keep everything else: every operator of dimension five and above is suppressed by a power of $\Lambda$, so the theory reduces to the renormalisable one — the eight lines, forty-nine rows, nineteen parameters — which is the corner this category has been written in from the beginning.

$$
\mathcal{L}=\mathcal{L}^{(4)}+\sum_{d\ge5}\frac{C_i}{\Lambda^{d-4}}\,\mathcal{O}_i\;\xrightarrow{\ p/\Lambda\to0\ }\;\mathcal{L}^{(4)}\quad\text{— and }\Lambda\text{ is in none of the eight lines.}
$$

Why this is the category's own corner: the census rule admits a piece when it is a Lorentz scalar, invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, built from the broken-phase fields, and of mass dimension at most four — and that fourth condition is this article's limit, stated once and applied to every row.

## The Load-Bearing Ideas

### 1. A truncation of a truncation, with two error bars

The heavy field is integrated out after the tower is cut, and the four-fermion row that appears is the corner's own content:

$$
\mathcal{L}_{\mathrm{corner}}\supset-\frac{G_F}{\sqrt2}\bigl(\bar{\tilde{\Xi}}\gamma_\mu(1-\gamma_5)\tilde{\Xi}\bigr)\bigl(\bar{\tilde{\Xi}}\gamma_\mu(1-\gamma_5)\tilde{\Xi}\bigr),\qquad \frac{G_F}{\sqrt2}=\frac{g^2}{8M_W^2},
$$

with $G_F$ the Fermi constant, $g$ the weak coupling and $M_W$ the $W$ mass. So the corner's Lagrangian is $\mathcal{L}^{(4)}$ with exactly one pair of rows rewritten: the charged currents of rows 27–28 and the neutral current of row 29 are replaced by their $1/M_W^2$ images — the propagator $\frac{1}{p^2-M_W^2}=-\frac{1}{M_W^2}\bigl(1+\frac{p^2}{M_W^2}+\cdots\bigr)$ truncated at its leading term, which is the same derivative cut applied inside the $d=4$ part.

That makes this a truncation of a truncation, with two error bars rather than one: the tower contributes $(p/\Lambda)^2$ and the propagator contributes $p^2/M_W^2$, and the second is the larger at every energy the corner is used at — so the corner that is exact by construction in its derivative counting is the one of the eight whose accuracy is set by a mass ratio nobody chose.

### 2. The arrow: the Fermi theory as archetype

Step one, the $W$ propagator at low momentum: the charged-current rows couple fermions to $W$ with strength $g/\sqrt2$, and exchanging a $W$ between two currents gives, at momentum transfer $q\ll M_W$,

$$
\frac{g^2/2}{q^2-M_W^2}\longrightarrow-\frac{g^2}{2M_W^2}\Bigl(1+\frac{q^2}{M_W^2}+\cdots\Bigr).
$$

Step two, the contact term: the leading piece is a four-fermion operator with no propagator, and its coefficient defines the Fermi constant, $\frac{G_F}{\sqrt2}=\frac{g^2}{8M_W^2}=1.0924\times10^{34}$.

Step three, the corrections are the tower: the terms in $q^2/M_W^2$ are the dimension-six operators of the local expansion and are the size of the error — so the arrow has produced both the leading term and its own error bar.

The other thresholds are the same arrow: integrating out the $Z$ gives the neutral-current contact terms; integrating out the top gives the $W$ and $Z$ self-energies and the $h\gamma\gamma$, $hgg$ couplings; integrating out the Higgs gives the $W$ and $Z$ masses as matching conditions rather than as a condensate — each is a coefficient, and none is a row.

### 3. The tower, and where the category stops

| Order | Examples | Status in the category |
|---|---|---|
| $d=4$ | the forty-seven rows | the list |
| $d=5$ | the Weinberg operator $\ell\ell HH$; $h\sum_{\mu\nu}\varepsilon_\mu\varepsilon_\nu F_{\mu\nu}F_{\mu\nu}$ | omitted |
| $d=6$ | four-fermion contact terms, dipole moments, $H^\dagger H\,F^2$ | excluded by dimension |

The size of the tower is the reason for the cut: the dimension-six basis, counted with flavour, is thousands of operators and thousands of coefficients, and the dimension-eight basis is larger again — a list including them would have no end and no nineteen, and a theory with thousands of unknown coefficients is not a theory but a parameterisation.

The cut is also a physical statement: every $d>4$ operator is suppressed by a power of a scale that has not been observed, so the category's claim that the eight lines describe the data at the accuracy the data has is testable — a deviation from the eight lines at the $10^{-3}$ level in a four-fermion process would be a dimension-six coefficient.

### 4. What the corner reproduces

The muon lifetime: $\tau_\mu=2.1969811\ \mu s$ measured, and the corner gives $192\pi^3/(G_F^2m_\mu^5)$ with phase-space and radiative corrections — the prediction uses no $W$ and no $M_W$, the corner having one number $G_F$ measured in the same decay, so the check is on the *corrections*, which are known to two loops.

$\beta$ decay and the whole charged-current phenomenology: neutron, pion and kaon decay are each a four-fermion process with a coefficient fixed by $G_F$ and a matrix element — the language in which nuclear and particle physics was written before the $W$ was seen.

And the $d\le4$ list itself: this is the only corner whose content is a finite list, and reproducing the list — that no other $d\le4$ piece exists — is the check performed in the completeness article.

### 5. What the corner cannot reproduce

The $W$ as a propagating field: above its threshold the $W$ is a degree of freedom with a width and a resonance shape, while the corner has a contact term and a contact term has no resonance — the $W$ width, $6.8129\times10^{-20}$, is a matching condition here and a process in the uncut corner.

The logarithms above the threshold: a process at $3.2676\times10^{-16}$ in a theory matched at $m_Z$ has logs of $3.2676\times10^{-16}/m_Z$ that the corner cannot generate and that must be resummed by the renormalisation group — a corner without resummation is accurate to one logarithm and no further.

The loop-induced vertices are coefficients and not loops: here $h\to\gamma\gamma$ is a contact term whose coefficient was computed by matching, so if that coefficient is set to its tree-level value, which is zero, the corner predicts zero — the failure that makes the derivative cut and the loop cut non-commuting.

And the parameter values are inputs: the nineteen numbers are matching coefficients of the local expansion and the corner says nothing about their values, so a reader expecting it to explain why $m_\mu/m_e=206.77$ has mistaken the corner for the origin — the origin has the same nineteen numbers and does not explain them either.

### 6. The error bar, and the radius

| Source | Size | Note |
|---|---|---|
| the leading correction, $\mathcal{O}(m_\mu^2/M_W^2)$ | $1.7\times10^{-6}$ | the first dimension-six coefficient |
| the next order | $3\times10^{-12}$ | and negligible |
| the un-resummed logarithm | $\alpha_s\log(Q/m)$ | the real limitation at high $Q$ |

The corner's radius is the threshold itself: below $M_W$ it is accurate to a part in $10^6$ in the muon sector and better elsewhere; above $M_W$ it is not a description at all, because the field it deleted is the one being produced — the radius is not a matter of accuracy but of field content.

## Five-Sentence Summary

1. Sending $p/\Lambda\to0$ cuts the tower of dimensions five and above and leaves $\mathcal{L}^{(4)}$ — the census rule's dimension-four condition stated as a limit.
2. Integrating out the $W$ inside that cut replaces the charged and neutral currents by contact terms with $G_F/\sqrt2=g^2/8M_W^2=1.0924\times10^{34}$.
3. The corner therefore has two error bars, $(p/\Lambda)^2$ and $p^2/M_W^2$, and the second is always the larger.
4. It reproduces the muon lifetime at $2.1969811\ \mu s$, $\beta$ decay, and the finiteness of the $d\le4$ list, with leading error $1.7\times10^{-6}$ and next order $3\times10^{-12}$.
5. It cannot produce a $W$ resonance of width $6.8129\times10^{-20}$, large logarithms above its matching scale, a loop-induced vertex at its tree value, or any explanation of the nineteen numbers.

## One-Sentence Version

Cutting the derivative tower at dimension four leaves a theory that is exact in its own counting but limited by $m_\mu^2/M_W^2=1.7\times10^{-6}$ and by the threshold it deleted.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the tower's dimension-eight remark in full, and the cross-references to the census rule, loop-induced pieces, completeness and lattice articles.

Kept: the claim with the boxed limit and the "Λ is in none of the eight lines" clause; the census-rule derivation; the four-fermion contact term with $G_F$; the two-error-bar statement with both ratios; all three arrow steps with the propagator expansion and $1.0924\times10^{34}$; the other thresholds; the tower table; the thousands-of-coefficients reasoning; the $10^{-3}$ testability statement; the muon lifetime with $2.1969811\ \mu s$ and $192\pi^3/(G_F^2m_\mu^5)$; $\beta$ decay and the list check; all four failures with $6.8129\times10^{-20}$, $3.2676\times10^{-16}$, the zero tree-level $h\to\gamma\gamma$ and $206.77$; and the three-row error table with the threshold radius and the part-in-$10^6$ accuracy.
