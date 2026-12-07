# __The Chain After the Action: From the Integral to the Cross Section__

----> <a href="../articles_physics_simplified/the-chain-after-the-action-from-the-integral-to-the-cross-section_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this page is.** The eight rungs that turn the promoted field into a number a detector can compare with, in the order a computation uses them, and for each rung one row: what it is a functional of, what the rung above must supply, what the rung below discards, and the corpus address where it is written. It is the twin of [The Quantisation Hub](the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.html), which does the same job for the first half of the category and for the sixteen imported articles. The two pages are the category's map, one on each side of the promotion, and neither is a derivation.

**Why the rungs and not the sections.** A section is a place where an article is read; a rung is a step an object passes through. The sections after the promotion were cut along the rungs — *The Chain* collects the action, the integral and the connected functional, *The Diagram and the Cross Section* collects the diagram and the amplitude, *The Regulator and the Subtraction* collects the removal of the divergence — but a reader who wants the chain rather than the shelf does not get it from the section list: the coefficient that records a residue is two sections after the subtraction that produced it, so the reading order crosses a section boundary twice, and the amplitude's square, which is the only rung an experiment sees, has no section of its own at all.

**The order is forced and not chosen.** Each rung's *discard* column is what makes the next rung possible, and the discards are not interchangeable. The integral removes the single configuration, so that a source can ask about all of them at once. The logarithm removes the disconnected part, so that a derivative counts one process and not a product of two. The Legendre transform removes the source, so that the object which remains is a functional of the field. Breaking the external legs removes the propagation, so that what remains is the vertex. The mass shell removes the off-shellness, so that what remains is an amplitude. Squaring removes the phase, so that what remains is a rate. Every entry of the table below is one of those removals, and a rung cannot be skipped because the removal it performs is not performed anywhere else.

**What the page does not do.** It does not derive a rung; every object here is an article's, and the address column says whose. It does not repeat the hub's sixteen rows, which are the promotion and the state space and not the chain. It does not decide the physics, and it does not compute.

## The Eight Rungs in One Column

$$
S[\tilde\Xi]\;\longrightarrow\;Z[\tilde J_{\Phi}]\;\longrightarrow\;W[\tilde J_{\Phi}]\;\longrightarrow\;\Gamma[\tilde\Xi_{\mathrm{cl}}]
\;\longrightarrow\;\{\Gamma^{(n)}\}\;\longrightarrow\;\{\mathcal M\}\;\longrightarrow\;S_{\mathrm{matrix}}\;\longrightarrow\;\sigma .
$$

The first four are functionals, and each is obtained from the one before it by an operation that is stated once and used everywhere: integration, logarithm, Legendre transform. The last four are not functionals at all. The 1PI set is the Taylor coefficients of $\Gamma$ about its stationary point; the amputated set is the 1PI set with the external legs' propagators divided out; the $S$-matrix is the amputated set evaluated on the mass shell; the cross section is the modulus squared of the $S$-matrix element, multiplied by the flux and the phase space. The passage from a functional to a set of numbers is therefore not one step but four, and it is the part of the chain the corpus had never written down as a chain.

The two functionals at the head of the column are not the corpus's invention and neither is the transform between them. What the corpus supplies is the object they are functionals of — a section of the rung's module, with the real bilinear form that makes the exponent a number — and the two statements in §*Two Rows No Textbook Has* that the column forces and that a generic treatment does not make.

## The Rungs, Row by Row

| # | rung | functional of | supplied by the rung above | discarded by the rung below | written in |
|---|---|---|---|---|---|
| 1 | $S[\tilde\Xi]$ | the field configuration | the density and its four declarations | the configuration itself — the integral sums over all of them | [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html) |
| 2 | $Z[\tilde J_{\Phi}]$ | the source | the action and the measure | the disconnected part — the division by $Z[0]$ leaves only what a single source insertion reaches | [The Generating Functional: The Source, the Vacuum Subtraction and the Taylor Expansion](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html) |
| 3 | $W[\tilde J_{\Phi}]$ | the source | $Z$, through the logarithm | the source dependence — the Legendre transform inverts it | the same article, §*Connected and All: The Exponential Formula* |
| 4 | $\Gamma[\tilde\Xi_{\mathrm{cl}}]$ | the classical field | $W$, through the Legendre transform | the reducible part — a derivative of $\Gamma$ is 1PI and carries no propagator that a lower-order diagram could produce | [The Generating Functional and the Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html) |
| 5 | $\{\Gamma^{(n)}\}$ | the field, about the stationary point | $\Gamma$, by differentiation | the field dependence — what remains is a set of vertices | the same article, §*The Effective Action and the Loop Expansion* |
| 6 | $\{\mathcal M\}$ | the momenta | the 1PI set, with the external propagators removed | the off-shellness — amputation keeps the vertex and drops the leg | [The LSZ Reduction Formula](the-lsz-reduction-formula-in-biquaternionic-form.html) |
| 7 | $S_{\mathrm{matrix}}$ | the on-shell momenta and spins | the amputated set, on the mass shell | the phase — the modulus squared is blind to it | [The S-Matrix](the-s-matrix-in-biquaternionic-form.html) |
| 8 | $\sigma$ | the beam and the detector | the $S$-matrix element | nothing; it is the last rung, and what it discards is instead the whole off-shell structure | [Møller Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html), and [Jets, the QCD Cross Section and the Infrared Structure](../articles_physics/jets-the-qcd-cross-section-and-the-infrared-structure.html) |

Two of the addresses are not in this category, and both are named rather than linked when they sit outside it: the cross section is written where the process is, in *Crossing in Electrodynamics: One Amplitude, Four Processes* for Møller and Bhabha and *Biquaternion Universe Strong Force* for the jets, because a cross section is a statement about a process and not about a chain. The chain's last rung is therefore the one rung whose address is the model's, and this is not an accident of filing: rungs 1 to 7 are the same for every process a theory contains, and rung 8 is different for each.

**How to read the discard column.** It is the column that makes the page useful. A reader who knows what a rung discards knows what it cannot tell him: the integral cannot tell him which configuration dominated, the logarithm cannot tell him about two independent processes at once, the transform cannot tell him the source, amputation cannot tell him the wavefunction renormalisation, and the cross section cannot tell him the phase. Every one of those limitations is a question the corpus is asked and answers by naming a different rung, and the table is the index of which rung answers which.

**What the rows make visible about order.** Read down the supplied-by column, the chain is a single thread: nothing after row 2 exists without the measure, nothing after row 4 exists without the Legendre transform, nothing after row 6 exists without the mass shell. Read down the discard column, the chain is a sequence of subtractions, and the sequence is the reason the corpus's second half has twelve sections and not four.

## Two Rows No Textbook Has

The table could be written for any quantum field theory. Two of its entries could not, and they are the page's deposit.

### The single factor of $\frac{1}{2\pi}$, in every exponent and never twice

The corpus carries one quantum of action, written $\frac{1}{2\pi}$, and the chain's every exponent carries it as one factor. The action's angle is $\theta_{\mathrm{act}}:=2\pi\,\mathrm{Re}\,S$, the source's is $\theta_{\mathrm{src}}:=2\pi\langle\tilde J_{\Phi},\tilde\Xi\rangle$, and the rung-2 object is

$$
Z[\tilde J_{\Phi}]=\int\mathcal{D}\tilde\Xi\;\exp\big(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\big),
$$

with both angles real, dimensionless, and carrying the same $2\pi$. The connected functional is the logarithm with the same factor restored,

$$
W[\tilde J_{\Phi}]=-i\frac{1}{2\pi}\log Z[\tilde J_{\Phi}],
$$

so that $W$ carries the dimensions of an action and its source-derivative is a field. The loop expansion at rung 4 is an expansion in powers of $\frac{1}{2\pi}$, $\Gamma=S+\frac{1}{4\pi}\mathrm{Tr}\log S^{(2)}+O(\frac{1}{4\pi^{2}})$, and the amplitude at rung 7 carries the phase $e^{i\theta}$ with the same $\theta$. **The failure mode the row exists to prevent is a second normalisation**: a display that writes $e^{iS}$ beside a display that writes $e^{2\pi iS}$ uses two normalisations for one constant and invites a factor of $2\pi$ into a result that never had one. The corpus writes $e^{2\pi iS}$ throughout; no display of this chain names a symbol for the constant, and $[\,\cdot\,]=[h]$ is a dimension statement and not a symbol.

The row is not a convention note. It is the statement that the chain has exactly one place where the quantum enters, and that the place is the exponent at rung 2 — not the commutator at the promotion, which writes the same constant in a different chart. A reader who has followed the first half knows the constant from the bracket; the row says that the second half receives it at the integral and carries it unchanged to the cross section.

### The sector split that factorises five rungs and not the last three

The algebra's central kinetic operator preserves each sector, and the sectors are orthogonal under the real bilinear form. Every rung that is a functional of the field therefore factorises:

$$
Z_0[\tilde J_{\Phi}]=Z_-[J_-]\,Z_+[J_+] ,\qquad
W[\tilde J_{\Phi}]=W_-[J_-]+W_+[J_+] ,\qquad
\Gamma[\tilde\Xi_{\mathrm{cl}}]=\Gamma_-[\tilde\Xi_{\mathrm{cl},-}]+\Gamma_+[\tilde\Xi_{\mathrm{cl},+}] ,
$$

and the 1PI set inherits the factorisation coefficient by coefficient, because the Taylor expansion of a sum is the sum of the Taylor expansions. **The amplitude does not factorise**, and the reason is not a defect: an external state is labelled by its spin, the spin label is not a sector label, and a scattering amplitude couples one leg of one sector to one leg of the other. The product structure that survives from rung 2 to rung 5 is a property of the *functionals*; it is destroyed at rung 6, where a leg is put on shell and the external label is fixed, and it does not return at rungs 7 and 8.

This is the second thing a generic treatment cannot state, because a generic treatment has no sectors to factorise over. It is also the sharpest available statement of what the split is worth: it reduces every functional computation to two independent ones and buys nothing at all for the amplitude, which is why the corpus's scattering articles are not written twice.

## What the Chain Does Not Do

**No lattice.** Rung 1 is an integral over configurations and rung 2 a sum over them; neither is defined by a lattice in this corpus, and the regulator at the ninth step is a continuum regulator. A lattice treatment would replace the chain's first four rungs by a single numerical object and the row would have to be rewritten rather than extended.

**No bound state.** Every rung from 6 onward puts a leg on the mass shell, and a bound state has no leg of that kind. The corpus's bound-state content is in the spin bands and in the strong-force particular cases, not in this chain, and the omission is structural: LSZ's amputation presupposes an asymptotic one-particle state.

**No non-perturbative statement.** The 1PI set is a Taylor expansion about a stationary point, and the expansion is the content of rung 5. A phase in which the expansion does not converge is not a rung the table can hold, and the corpus says so rather than pretending the column is complete.

## Summary

Eight rungs, one column, and for each rung what it is a functional of, what supplies it, what the next rung discards, and where it is written. Four functionals and an operation between each pair: integration, logarithm, Legendre transform. Four sets of numbers and a subtraction between each pair: amputation, the mass shell, the modulus squared. Two rows are the corpus's own — one factor of $\frac{1}{2\pi}$ in every exponent and never two, and the sector split that factorises five rungs and dies at the amplitude — and the rest is imported and labelled. The page is the twin of the quantisation hub and the index of the category's second half.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S[\tilde\Xi]$ | the action, a real scalar functional of the field configuration |
| $Z[\tilde J_{\Phi}]$ | the generating functional, a functional of the source |
| $W[\tilde J_{\Phi}]$ | the connected generating functional, $-i\frac{1}{2\pi}\log Z$ |
| $\Gamma[\tilde\Xi_{\mathrm{cl}}]$ | the effective action, the Legendre transform of $W$ |
| $\Gamma^{(n)}$ | the 1PI correlators, the Taylor coefficients of $\Gamma$ |
| $\mathcal M$ | the amputated amplitude, the 1PI set on the mass shell |
| $S_{\mathrm{matrix}}$ | the $S$-matrix element |
| $\sigma$ | the cross section, the modulus squared with flux and phase space |
| $\theta_{\mathrm{act}},\theta_{\mathrm{src}}$ | the action's and the source's angles, both carrying the same $2\pi$ |

## Further Reading

- [The Quantisation Hub: The Sixteen Articles That Import the Promotion](the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.html), for the map of the first half.
- [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html), for the measure that rung 2 presupposes and does not define.
- [The Diagram and the Cross Section](../physics.html), the section that carries rungs 5 to 8 and their method.
