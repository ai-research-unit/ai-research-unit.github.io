# __The Eight Corners in One Table (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-eight-corners-in-one-table.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The section has eight corners, and each is specified by the same four things — the coordinates moved and how far, the theory that results, the result it reproduces, and the effect it cannot produce — so that written in one table the lattice becomes a lookup for a reader with an observable in hand.

$$
8\ \text{corners},\quad 4\ \text{kinds of error bar},\quad 1\ \text{corner with none},\quad \text{and }2\ \text{pairs of limits that do not commute.}
$$

The table is not for reference alone: two of its numbers — the proton radius and the hadronic vacuum polarisation — show that a single measured quantity can require three or four corners at once, and that the accuracy of the answer is set by the *worst* corner used, not by the best.

## The Load-Bearing Ideas

### 1. The lookup table

| Case | Coordinates moved | Resulting theory | Error |
|---|---|---|---|
| 1 | none | the eight-line Lagrangian | the measurement's |
| 2 | $h\to0$ | classical field equations; Dirac as a spinning particle | $\alpha/\pi\approx2.3\times10^{-3}$ |
| 3 | $h\to0$, then $v/c\to0$ | Newton with spin; Pauli then Schrödinger | $10^{-5}$ from $v^2/c^2$, $10^{-3}$ from the loop |
| 4 | $v/c\to0$ | NRQED | $(Z\alpha)^2$ for the bound-state series, beaten by $e^{-2mr}$; $a_e$ set by the $\alpha$ series |
| 5 | $h\to0$, $\partial S$ large | Hamilton–Jacobi with BMT; WKB; eikonal | $\epsilon\sim Z\alpha$ |
| 6 | $p/\Lambda\to0$ | the renormalisable theory: the eight lines | $m_\mu^2/M_W^2=1.7\times10^{-6}$ |
| 7 | $1/N\to0$, gradients | the relativistic spin fluid | $(\ell/L)^2$ and $1/3$ |
| 8 | $\alpha_s$ large | instantons, condensates, confinement | none in general |

What each reproduces and refuses, in one line apiece: case 2 gives $g=2$, the Proca and Klein–Gordon dispersions and tree widths, but not $a_e$, running or $h\to\gamma\gamma$; case 3 gives the Thomas factor $\tfrac12$, the Bohr spectrum and the $j$-splitting, but not the Lamb shift or degeneracy breaking; case 4 gives the Lamb shift, the hyperfine splitting and $a_e$ to twelve digits, but not pairs, positronium or running above $2m_e$; case 5 gives Bohr–Sommerfeld, the Born limit and storage-ring precession, but not tunnelling, non-stationary paths or caustics beyond one Airy repair; case 6 gives the muon lifetime, $\beta$ decay and the $d\le4$ list, but not a $W$ resonance, logs or loop vertices; case 7 gives continuity, Euler and quantised circulation $h/m$, but not interference, spectrum, tunnelling or fluctuations; and case 8 gives $8\pi^2/g^2$, the anomaly and the lattice spectrum, but no diagrammatic expansion at all.

Case 1's row is the display, and the section's Case 1 article is a restriction of it: the row says *everything* because the display is the whole theory, while relativistic quantum theory takes Case 1's two expansions, moves neither coordinate, and cuts the field content to one species instead.

### 2. Three structural lessons

First, the lattice is not a line: the eight corners are not ordered by accuracy and the ordering that exists is partial — case 4 is the most accurate corner in physics, case 7 the least, and case 2 is better than case 5 for spin and worse for interference, so a reader assuming a single ordering will use the wrong corner for the wrong observable.

Second, the errors are of different kinds: case 2's is a power of $\alpha$, case 4's a power of $Z\alpha$ beaten by an exponential, case 7's a power of a number that is $1/3$, and case 8's does not exist — a table putting these in one column is already doing violence, and the violence is worth naming: four different kinds of error bar share a column because they share a function.

Third, the corners are used together: nothing in the section computes a real observable from one corner alone, and the two worked examples are the demonstration.

### 3. Worked example one: the hydrogen spectrum

Six contributions, four corners and one matching coefficient: the Bohr levels at $4.4439\times10^{-28}$ from case 3; the fine structure $2p_{3/2}$–$2p_{1/2}$ at $1.4822\times10^{-33}$ from case 3, or case 4 for the loop-corrected version; the Lamb shift $2s_{1/2}$–$2p_{1/2}$ at $1.4295\times10^{-34}$ from case 4, and impossible in case 3; the hyperfine $1s$ at $1.9194\times10^{-34}$ from case 4, limited by the proton's magnetism; the proton charge radius at $2.0734\times10^{19}$ from case 6, as a matching coefficient; and finite-nuclear-size corrections of $\mathcal{O}(r_p^2)$ from case 6 at higher orders.

The lesson is in the fifth item: the proton radius is not computed by any corner of this lattice but measured and fed into case 4 as an input — the muonic-hydrogen Lamb shift is measured to $202.37\ \mathrm{meV}$ and the theory is limited by this input, whose electronic and muonic determinations differ by about $4\%$, so a prediction "to twelve digits" is a prediction to twelve digits *given* a number known only to a few per cent. The lesson generalises: every corner has such inputs, they are always matching coefficients from a corner below, and a calculation that does not say which coefficients it took as inputs has hidden its largest error.

### 4. Worked example two: the muon anomalous moment

One number, four corners, and a disagreement that is itself the point: $a_\mu$ (the muon's anomalous moment) is built from the tree value $g=2$ at case 2 as the baseline, the QED loops at case 4 giving $1.16\times10^{-3}$ as the dominant term, the electroweak loops at case 6 matched at $1.5\times10^{-9}$, the hadronic vacuum polarisation at case 8 matched into case 6 at $6.9\times10^{-8}$, and the hadronic light-by-light at case 8 matched into case 6 at $9\times10^{-10}$.

The measured value is $a_\mu=116592059(22)\times10^{-11}$; the prediction is $116591810(43)\times10^{-11}$ when the hadronic vacuum polarisation is taken from $e^+e^-$ data, which is a $5.2\sigma$ difference ($249$ against $\sqrt{22^2+43^2}=48$, added in quadrature), and it moves towards the measurement when the same quantity is taken from the lattice, reducing the difference to about $1\sigma$.

The disagreement is therefore not between theory and experiment in any single corner but between two determinations of one non-perturbative quantity — the hadronic vacuum polarisation, which is case 8, the corner with no error bar — so the most precise measurement in the section is limited by the least controlled corner in it, and the four-corner assembly is what makes that visible.

### 5. The scoreboard

Best accuracy achieved, by corner, against what sets it: case 2 reaches $10^{-3}$ set by $\alpha/\pi$; case 3 reaches $10^{-5}$ of the fine structure set by $(Z\alpha)^2$; case 4 reaches $10^{-12}$ in $a_e$ set by the $\alpha$ series and not the $1/m$ series; case 5 reaches $10^{-2}$ in hydrogen set by $\epsilon\sim Z\alpha$; case 6 reaches $10^{-6}$ set by $m_\mu^2/M_W^2$; case 7 reaches $30\%$ set by $1/N=1/3$; case 8 has no general statement, by the absence of an expansion; and case 1 is set by the measurement. The accuracy is not monotone in any coordinate — that is the section's final structural claim, and it is why the lattice had to be drawn in six dimensions rather than one.

## Five-Sentence Summary

1. Eight corners, each fixed by the coordinates moved, the theory produced, the result reproduced and the effect refused, fit into one lookup table with four distinct kinds of error bar and one corner that has none.
2. The lattice is not a line: accuracy is not monotone in any coordinate, and the four error kinds — a power of $\alpha$, of $Z\alpha$ beaten by an exponential, of $1/3$, and none — share a column only because they share a function.
3. The hydrogen spectrum needs four corners at once, from Bohr's $4.4439\times10^{-28}$ and the $1.4295\times10^{-34}$ Lamb shift to the $2.0734\times10^{19}$ proton radius taken as a matching coefficient, so a twelve-digit prediction is limited by a few-per-cent input.
4. The muon moment needs four corners too, and its $5.2\sigma$ discrepancy ($249$ against $48$) is between two determinations of the hadronic vacuum polarisation, which belongs to the corner with no error bar.
5. Every prediction is therefore limited by its worst corner and by the coefficients it took as inputs, which is why the lattice needs six dimensions and not one.

## One-Sentence Version

Written as one table, the eight corners show that accuracy is not monotone, that the error bars are of four different kinds and one is absent, and that any real prediction is a multi-corner assembly limited by its worst member.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the eight printed modified Lagrangians, the per-corner reproductions column in table form, and the cross-references to the lattice, Case 1, mean-field and large-coupling articles.

Kept: the claim with the boxed count; the not-for-reference-alone statement; the eight-row lookup table with every error entry; the reproduce/refuse list for all seven nontrivial cases; the Case 1 restriction remark; all three structural lessons including the shared-column violence; the full hydrogen assembly with $4.4439\times10^{-28}$, $1.4822\times10^{-33}$, $1.4295\times10^{-34}$, $1.9194\times10^{-34}$, $2.0734\times10^{19}$, $202.37\ \mathrm{meV}$ and the $4\%$ input; the generalisation about hidden inputs; the full $a_\mu$ assembly with $1.16\times10^{-3}$, $1.5\times10^{-9}$, $6.9\times10^{-8}$, $9\times10^{-10}$, $116592059(22)\times10^{-11}$, $116591810(43)\times10^{-11}$, $5.2\sigma$, $249$, $48$ and the $\sim1\sigma$ lattice shift; and the eight-entry scoreboard with the non-monotonicity claim.
