# __The Charged-Current Piece: Two Terms, One CKM Matrix, One Purely Left Vertex (simplified)__

----> <a href="../articles_physics/the-charged-current-piece-two-terms-one-ckm-matrix-one-purely-left-vertex.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The charged current is one block with two terms and not one term,

$$
\mathcal{L}_{\mathrm{CC}}=-\frac{g}{\sqrt2}\Bigl(\sum_{\imath}\varepsilon_{\imath}\bigl(\bar u_L\mathbf{g}_{\imath} V_{\mathrm{CKM}}d_L\,W_{+,\imath}+\bar\nu_L\mathbf{g}_{\imath} e_L\,W_{+,\imath}\bigr)\Bigr)+\mathrm{h.c.},
$$

two rows, one coupling $\frac{g}{\sqrt2}$, and one mixing matrix in the quark row alone — the two terms share a coupling and a purely left-handed vertex and differ in everything else, the first carrying colour and the mixing matrix and the second carrying neither, and the census counts them as two rows because a row is a term with its own coefficient.

Two and not one because a single piece would need one coefficient for both currents and one mixing matrix for both, and neither is available: the quark current is a colour triplet and the lepton current a colour singlet, they couple to the same vector but are different operators, and the sum of two operators with one coefficient is two rows.

**The block.** These two rows are among the five gauge-interaction rows inside $\mathcal L_{1/2}$ in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

## The Load-Bearing Ideas

### 1. The coupling and the $V-A$ structure

The coupling comes from two places: the $W$ field is the combination $W_\pm=(W_1\mp iW_2)/\sqrt2$, which supplies $1/\sqrt2$, and the isospin ladder supplies $\tfrac12$ — so in the projector form the coefficient per value is $g/(2\sqrt2)$, and since $\bar u_L\mathbf{g}_{\imath} d_L=\tfrac12\bar u\mathbf{g}_{\imath}(1-\mathsf{V}_{\mathrm{vol}})d$, the left-handed form carries $g/\sqrt2$.

Both rows annihilate left-handed fields and create right-handed ones, which is the statement that the current is $\bar{\tilde\Xi}_L\mathbf{g}_{\imath}\tilde\Xi_L$ and its conjugate $\bar{\tilde\Xi}_R\mathbf{g}_{\imath}\tilde\Xi_R$ — a vector current would be the sum of the two, and the weak current is one of them.

The conjugate is inside the piece: the $+\mathrm{h.c.}$ doubles the field content and not the piece count, since writing the two terms separately would give four rows, and the census counts a term with its conjugate as one — the two rows here are the twenty-seventh and twenty-eighth of the forty-seven, and $\sum_{\imath}\varepsilon_{\imath}\bar{\tilde\Xi}\mathbf{g}_{\imath}\tilde\Xi W_{\imath}$ has dimension four.

### 2. Why the mixing matrix appears in one piece only

| Sector | Rotations available | What survives | Parameters |
|---|---|---|---|
| quark | up-type and down-type, separately | $V_{\mathrm{CKM}}$ | $4$ (three angles, one phase) |
| lepton | one, and it is unphysical | nothing | $0$ |

The quark sector has two rotations that do not cancel: the mass-basis fields are obtained by rotating the up-type and down-type fields separately, the $W$ couples an up-type field to a down-type one, the product of the two rotations is not the identity, and what survives is $V_{\mathrm{CKM}}$.

The lepton sector has one rotation that is unphysical: the neutrino is massless in this content, so its mass-basis field is defined only up to a rotation, and that rotation can be used to undo the charged lepton's — the leptonic mixing matrix is therefore absent and the lepton piece is diagonal in the mass basis.

What the difference costs: the quark piece carries four parameters, the lepton piece none. A reader who expects a symmetric treatment will look for a PMNS matrix in the second piece and will not find one — its absence is a consequence of the masslessness of the neutrinos and not an omission. Where the matrix would go: if the three neutrinos had Dirac masses, a leptonic matrix would appear in the second piece exactly as the quark matrix appears in the first, with four parameters for three generations.

### 3. The interaction count

This piece is one of the five: the fermion kinetic ancestor produces five interaction rows, and these two are two of them, the other three being the gluon, the photon and the $Z$ ones — the split of the charged current into two is why the number is five and not four.

The split is by colour and not by generation, because colour is a property of the operator while generation is an index on it: the quark piece carries both colour and generation indices, summed over both, and the second sum is contracted with $V_{\mathrm{CKM}}$, which is why one row carries nine numbers.

## Five-Sentence Summary

1. The charged current is two rows, a quark term and a lepton term, sharing the coupling $g/\sqrt2$ and a purely left-handed $V-A$ structure.
2. The coefficient follows from the $W$ normalisation and the chiral projector, $g/(2\sqrt2)$ per value becoming $g/\sqrt2$ on left-handed fields.
3. Only the quark row carries $V_{\mathrm{CKM}}$, because the two quark rotations do not cancel while the neutrino's rotation is unphysical in a content with no right-handed neutrino.
4. The difference costs four parameters in the quark row and none in the lepton row, and a PMNS matrix would appear only if the neutrinos had Dirac masses.
5. These are two of the five interaction rows the fermion kinetic term produces, split by colour rather than generation, which is why the quark row carries nine numbers inside one row.

## One-Sentence Version

Two rows, one coupling and one left-handed vertex, with the CKM matrix present in the quark row alone because only there do two independent rotations fail to cancel.

## What This Simplification Omits

- The summary, notation table, further reading, the ten numbered checks in their original numbering, and the cross-references to the biquaternionic weak-interaction, CKM, census and nine-masses articles.

Kept: the claim with the full piece and its weight sum; the boxed reading; the two-not-one argument from colour and operator identity; the standing; the coupling derivation with both factors and the projector identity; the $V-A$ and conjugate structure; the h.c.-inside-the-piece argument with the four-row counterfactual; the two-rotation and unphysical-rotation arguments; the parameter cost with the PMNS expectation and its absence; the Dirac-mass counterfactual; the five-row context; the colour-not-generation argument with the nine numbers; the row numbering; and the dimension count.
