# __The Chain After the Action: From the Integral to the Cross Section (simplified)__

----> <a href="../articles_physics/the-chain-after-the-action-from-the-integral-to-the-cross-section.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Eight rungs carry the promoted field to a number a detector reads — $S\to Z[J]\to W[J]\to\Gamma[\Xi_{\mathrm{cl}}]\to\{1\text{PI}\}\to\{\text{amputated}\}\to S_{\mathrm{matrix}}\to\sigma$ — and each rung is one removal: the integral removes the configuration, the logarithm the disconnected part, the Legendre transform the source, amputation the external leg, the mass shell the off-shellness, the square the phase. Two rows of the table are the corpus's own: one factor of $\frac{1}{2\pi}$ in every exponent and never two, and a sector split that factorises every functional rung but dies at the amplitude.

## The Load-Bearing Ideas

### 1. Rungs, not sections

A section is a place an article is read; a rung is a step an object passes through. The category's second half was cut along the rungs, but not cleanly enough to be read as one column: the coefficient that records a residue sits two sections after the subtraction that made it, and the cross section — the only rung an experiment sees — has no section at all, because a cross section belongs to a process and not to a chain.

### 2. The eight rungs and what each discards

| # | rung | functional of | discarded below |
|---|---|---|---|
| 1 | $S[\tilde\Xi]$ | the field configuration | the configuration itself — the integral sums over all |
| 2 | $Z[\tilde J_{\Phi}]$ | the source | the disconnected part — $Z[0]$-division leaves one insertion |
| 3 | $W[\tilde J_{\Phi}]$ | the source | the source dependence — the transform inverts it |
| 4 | $\Gamma[\tilde\Xi_{\mathrm{cl}}]$ | the classical field | the reducible part — a derivative of $\Gamma$ is 1PI |
| 5 | $\{\Gamma^{(n)}\}$ | the field about the stationary point | the field dependence — what remains is vertices |
| 6 | $\{\mathcal M\}$ | the momenta | the off-shellness — amputation drops the leg |
| 7 | $S_{\mathrm{matrix}}$ | on-shell momenta and spins | the phase — the modulus squared is blind to it |
| 8 | $\sigma$ | the beam and the detector | nothing; it is the last rung |

The discard column is the useful one: it says what each rung *cannot* tell you, and therefore which rung answers which question a reader brings.

### 3. Four functionals, three operations

Integration, logarithm, Legendre transform — that is the whole of rungs 1 to 4, and each operation is stated once and used everywhere. After rung 4 the chain leaves the functionals: the 1PI set is the Taylor coefficients of $\Gamma$, the amputated set divides out the external propagators, the $S$-matrix evaluates them on shell, the cross section squares them. The passage from a functional to a number is not one step but four.

### 4. One factor of $\frac{1}{2\pi}$, in the exponent and never twice

$\theta_{\mathrm{act}}:=2\pi\,\mathrm{Re}\,S$ and $\theta_{\mathrm{src}}:=2\pi\langle\tilde J_{\Phi},\tilde\Xi\rangle$, so

$$
Z[\tilde J_{\Phi}]=\int\mathcal{D}\tilde\Xi\;\exp\big(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\big),\qquad
W[\tilde J_{\Phi}]=-i\frac{1}{2\pi}\log Z[\tilde J_{\Phi}],
$$

and the loop expansion at rung 4 is in powers of $\frac{1}{2\pi}$. The failure the row prevents is a **second normalisation**: $e^{iS}$ written beside $e^{2\pi iS}$ is two normalisations for one constant and puts a spurious $2\pi$ into a result. The chain has exactly one place where the quantum enters — the exponent at rung 2 — and the promotion's bracket writes the same constant in another chart.

### 5. The sector split factorises five rungs and not the last three

A central kinetic operator preserves each sector and the sectors are orthogonal under the real form, so

$$
Z_0=Z_-Z_+ ,\qquad W=W_-+W_+ ,\qquad \Gamma=\Gamma_-+\Gamma_+ ,
$$

and the 1PI set inherits it coefficient by coefficient. The amplitude does not: an external state is labelled by its spin, the spin label is not a sector label, and an amplitude couples a leg of one sector to a leg of the other. The product structure is a property of the functionals and is destroyed the moment a leg is put on shell.

## What the Article Does Not Claim

- It does not derive any rung. Every object is an article's, and the table's last column says whose.
- It does not repeat the quantisation hub's sixteen rows, which are the promotion and the state space and not the chain.
- It does not claim the chain is complete: a lattice, a bound state and a non-perturbative statement are all outside it, and the article says so.
- It does not claim the section boundaries are wrong. It claims a reader who wants the chain rather than the shelf needs the eight in one column.

## Five-Sentence Summary

1. Eight rungs carry the promoted field to a measurable number, in an order that is forced rather than chosen.
2. Each rung is a removal — configuration, disconnected part, source, reducible part, field dependence, off-shellness, phase — and no removal is performed twice.
3. Four functionals and three operations come first; four sets of numbers and four subtractions come after.
4. The corpus's own contribution is one factor of $\frac{1}{2\pi}$ in every exponent and never two, which is what stops a spurious $2\pi$ entering a result.
5. Its second is that the sector split factorises every functional rung and dies at the amplitude, which is why the scattering articles are not written twice.

## One-Sentence Version

The action block of *Biquaternion Universe Material Physics* closes with one chain of eight rungs from the action to the cross section, each rung a stated removal, indexed here in one column with an address for every row.

## What This Simplification Omits

- The argument, rung by rung, that the order cannot be permuted.
- The discussion of why two of the eight addresses sit outside the category.
- The three sections on what the chain does not do, at their full length.
- The summary-of-notation table and the further reading.
