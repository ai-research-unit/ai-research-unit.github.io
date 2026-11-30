# __The Yukawa Sector of the Primordial Model: One Matrix and Its Diagonalisation (simplified)__

----> <a href="../articles_physics/the-yukawa-sector-of-the-primordial-model-one-matrix-and-its-diagonalisation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Yukawa sector is one operator with one $2\times2$ matrix on the copy index — two physical parameters, no phase, and the ratio $m_\ell=3m_q$ — so its sharpest statement, $m_e/m_d=3$ against the measured $0.109$, is wrong by $27$, and that is the model's boundary rather than an error to be patched.

$$
\mathcal{L}_Y=\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}^{\dagger}\,\Xi\,\xi_{\beta}+\text{h.c.}
$$

with $y$ a $2\times2$ complex matrix on the copy index: no second Higgs, no second condensate, and no matrix whose diagonalisation could disagree with the first one's.

What it fixes and what it cannot: it fixes the fermion masses up to two numbers; it ties the lepton mass to the quark mass with a ratio of three; it cannot produce a mixing angle or a phase, so the sector conserves $CP$ exactly and the reason is a count; and it cannot produce a hierarchy among the three generations, because the model has no generation index — the copy index is a two-valued degeneracy, not a family label, and the three generations are not in this model.

## The Load-Bearing Ideas

### 1. Why there is no mass term before the restructuring

A Dirac mass needs a left-handed and a right-handed field of the same charge, and the sixteen supply them in pairs, so a mass term $\bar\xi\xi$ is allowed by the local symmetry — and it is not written. The reason is a choice of the model's ledger and not a theorem: $\Xi$ is what gives the sixteen their masses, and a bare mass would be a second source the ledger does not carry. The consequence: every fermion is massless in the symmetric phase, the electroweak-scale ratios are set by $y$ alone, and there is no see-saw, because there is no symmetry singlet mass to give a right-handed neutrino. And the argument is weaker than the Standard Model's: the term is allowed and omitted, and the article says so rather than pretending the group forbids it.

### 2. The one operator and its parameter count

$$
\mathcal{L}_Y=\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha,i}^{\dagger}\,\Xi_{ij}\,\xi_{\beta,j}+\text{h.c.},\qquad i,j\in\{t,x,y,z\},\quad \alpha,\beta\in\{1,2\}
$$

It is invariant and the invariance is one line of representation arithmetic: $\xi$ is a $\mathbf{4}$, $\bar\xi$ a $\bar{\mathbf{4}}$, and $\Xi$ a Hermitian $4\times4$, which is $\mathbf{15}\oplus\mathbf{1}$; $\bar{\mathbf{4}}\otimes\mathbf{4}=\mathbf{15}\oplus\mathbf{1}$ contains the identity, so the product contracts to a singlet, and the contraction is the matrix trace read in the quartet index.

The matrix $y$ is on the copy index and on nothing else: it cannot carry an index (invariance), it cannot carry a momentum (locality), and it cannot carry a generation label (there is none), so the sector's whole freedom is a $2\times2$ complex matrix.

| step | real parameters | what removes them |
| --- | --- | --- |
| $y$ as written | $8$ | — |
| rephasing $\xi_\alpha$ | $-2$ | two independent phase rotations of the quartet fields |
| rephasing $\bar\xi_\alpha$ | $-2$ | two independent phase rotations of the conjugate fields |
| rotating the copy basis | $-2$ | one $\mathrm{U}(2)$ acting on $\alpha$ in both fields at once |
| physical | $\mathbf{2}$ | the two eigenvalues, real and positive by convention |

The count is $8-6=2$, and the six are not approximate: a bi-unitary transformation $y\to W^{\dagger}yV$ with $W,V\in\mathrm{U}(2)$ can always be chosen to make $y$ diagonal with real non-negative entries — the singular-value decomposition, which exists for every $2\times2$ matrix. Those two numbers are masses and nothing else: a mixing angle would need a vertex that changes $\alpha$, and no generator has one; an unobservable angle is not a parameter.

### 3. After the restructuring: the mass matrix and the factor three

$$
M_{\alpha\beta,\imath\jmath}=y_{\alpha\beta}\,v\,D_{\imath}\,\delta_{\imath\jmath},\qquad D=\operatorname{diag}(-3,1,1,1)
$$

The matrix is diagonal in the quartet index and proportional to $y$ in the copy index, and that sentence is the whole structure of the sector. The factor three follows: a fermion on the lepton line gets $-3v\,y_{\alpha\beta}$ and one on a spatial line $+v\,y_{\alpha\beta}$ — the same eigenvalue multiplied by three on the lepton line — and nothing in $y$ can undo it, because $y$ multiplies both.

### 4. Diagonalisation, and why no phase survives

$$
y=W\,\operatorname{diag}(y_1,y_2)\,V^{\dagger},\qquad y_1,y_2\ge0,
$$

with $W,V\in\mathrm{U}(2)$; the two unitary factors are the copy-basis changes of $\bar\xi$ and $\xi$, and neither appears in any vertex, because no vertex carries the copy index. So the mixing matrix is unobservable, and with it the phase: in the Standard Model the product $W_u^{\dagger}W_d$ survives as the CKM matrix because the up and down masses come from two different matrices, while here they come from one, so the product is $W^{\dagger}W=\mathbb{1}$ after diagonalisation and the phase a second matrix would have left behind has nothing to multiply.

The $CP$ statement, exactly: the sector is real in this basis — the structure constants are integers and the generators are real or $i$ times real — and the Yukawa sector is one matrix diagonalisable to real positive entries, so the model conserves $CP$ exactly in both sectors, and the reason is a count: one matrix, not two. That is a statement about this model and not about the world; the observed $CP$ violation belongs below $M_{\mathrm{VR}}$, where a second matrix exists. The Jarlskog invariant is zero in one line: $J=\operatorname{Im}\det[y_uy_u^{\dagger},y_dy_d^{\dagger}]$ vanishes with $y_u=y_d=y$ — two sectors, one matrix, no invariant.

### 5. What this predicts, and the factor $27$

| quantity | the model | the measurement | verdict |
| --- | --- | --- | --- |
| $m_e/m_d$ | $3$ | $0.109$ | wrong by $27$ |
| $m_\nu/m_u$ | $3$ | below $10^{-6}$ | wrong by more than $10^6$ |
| $m_u/m_d$ | free, $y_1/y_2$ | $0.47$ | no statement |
| $m_u/m_c$ | no generation index | $0.0022$ | absent |
| spatial degeneracy | exact | exact | holds |
| $CP$ violation | $0$ | $J\approx3\times10^{-5}$ | absent |

$m_e=0.511$ MeV and $m_d\simeq4.7$ MeV at $2$ GeV give $0.109$; the model gives $3$; the ratio of the two is $27.4$. The reason is structural and cannot be repaired inside the model: the factor three is the ratio of the condensate's entries, $-3$ against $+1$, and it is the same number that makes the leptoquark heavy — a model whose lepton and quark masses differ by a fixed factor has no freedom left to fix them. What the restructuring must add, stated as a requirement and not a promise: a second condensate, so the lepton line and the spatial lines can receive different factors; a second Yukawa matrix, so a phase can survive; and a generation index, so a hierarchy can exist — none of the three is in this model, and the claim is only that the three are necessary.

### 6. Neutrinos

The neutrino is a Dirac fermion here and its mass is tied to the up quark's: the lepton line of the conjugate quartet at $B-L=+1$ is the right-handed neutrino's slot, so the neutrino gets a Dirac mass $3v|y_1|$ and no Majorana mass — a Majorana term would need $\xi\xi$, which is not invariant, because $\mathbf{4}\otimes\mathbf{4}$ does not contain a singlet. There is no see-saw and no light neutrino: $m_\nu=3m_u$ is the sector's statement, and the measurement makes it the sector's worst failure; the corpus's position is that the fault is in the number of condensates and not in the group, the same diagnosis the lepton–quark ratio receives. Not claimed: no PMNS matrix, no mass ordering, no absolute scale — all three need structure below $M_{\mathrm{VR}}$.

## What the Sector Does Not Do

- No three generations: the model has a two-valued copy index and no family label, so a sentence about $m_\mu/m_e$ has no referent here.
- No loop and no running: the masses are tree-level and defined at the scale of the condensate; comparing with $m_d(2\ \mathrm{GeV})$ imports a renormalisation-group evolution the model does not contain, and the factor $27$ survives it, since the evolution moves $m_d$ by tens of per cent, not by a factor of thirty.
- No hadronic physics: $m_d$ is a Lagrangian parameter and no lattice input is used, so the comparison is at the level of parameters, which is the only level at which the model makes a statement.

## Five-Sentence Summary

1. One operator with one $2\times2$ copy-index matrix, $y$, is the whole sector, invariant because $\bar{\mathbf{4}}\otimes\mathbf{4}$ contains the identity.
2. Its eight real parameters reduce to two by rephasing and rotation, $8-6=2$, and those two are masses with no mixing angle, since no vertex carries the copy index.
3. After the restructuring the mass matrix is $y_{\alpha\beta}vD_{\imath}\delta_{\imath\jmath}$, so the lepton line's entry $-3$ makes $m_\ell=3m_q$.
4. One matrix means no CKM-like product survives, so $J=0$ and $CP$ is conserved exactly, the violation belonging below $M_{\mathrm{VR}}$.
5. The prediction $m_e/m_d=3$ against $0.109$ is wrong by $27.4$, and the fixes required are a second condensate, a second Yukawa matrix and a generation index.

## One-Sentence Version

One copy-index matrix gives two masses and the ratio $m_\ell=3m_q$, conserves $CP$ exactly, and is falsified by $m_e/m_d$, which the model puts at $3$ against a measured $0.109$ — wrong by $27.4$.

## What This Simplification Omits

- The checks table, the summary, the notation table and further reading; the referenced proof that no generator changes the copy index; and the detail of the singular-value argument beyond the statement that it always exists.

Kept: the operator display with index ranges; the four bullets of what is fixed and what cannot be; the honest verdict with the factor $27$; the allowed-but-omitted mass term and its consequence for see-saw; the invariance line with $\mathbf{15}\oplus\mathbf{1}$; the locality/invariance/generation argument; the four-step parameter table with $8-6=2$; the singular-value remark; the unobservable-angle statement; the mass matrix display; the factor-three derivation; the diagonalisation display and the CKM comparison; the exact $CP$ statement with $J=0$; the six-row prediction table with $0.109$, $27.4$, $10^{-6}$, $0.47$, $0.0022$ and $3\times10^{-5}$; the structural-repair argument; the three requirements; the neutrino paragraph with $3v|y_1|$ and the absent $\xi\xi$ singlet; the no-PMNS caveat; and all three "does not do" items with the tens-of-per-cent remark.
