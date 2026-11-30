# __The Lagrangian and the Sixteen: The Kinetic Term and the Yukawa Coupling__

----> <a href="../articles_physics_simplified/the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What do the sixteen Weyl fields contribute to the $\mathrm{SU}(4)$ action, and what does the scalar couple to them through?

**The answer.** Two pieces and two matrices.

$$
\boxed{\;\mathcal{L}_{\xi}=\sum_{f=1}^{16}\bar\xi_{f}\,i\gamma_{\imath}D_{\imath}\,\xi_{f},
\qquad
\mathcal{L}_{\mathrm{Yuk}}=\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}Ξ\,\xi_{\beta}+\text{h.c.}\;}
$$

**One covariant derivative with fifteen matrices of each kind, and one Yukawa matrix on the copy index.** The kinetic term is fixed by the representation and carries no free number; the Yukawa term is one $2\times2$ complex matrix and carries two real numbers.

**What this article does.** It writes both pieces, counts the states and the vertices, derives why the Yukawa operator needs the matrix index, extracts the mass matrix after the condensate, and computes the one ratio the sector predicts — the ratio that falsifies it.

**What it does not do.** It does not diagonalise the Yukawa matrix or run the masses; that is [The Yukawa Sector](the-yukawa-sector-of-the-primordial-model-one-matrix-and-its-diagonalisation.html)'s, and this article stops where that one begins. **Nor does it repeat the masslessness argument**, which is [The Sixteen Weyl Fields Above $M_{\mathrm{VR}}$](the-sixteen-weyl-fields-above-m-c.html)'s.

## The Kinetic Term

**Sixteen Weyl fields, two representations, one derivative.**

$$
D_{\imath}\xi_{i}=\partial_{\imath}\xi_{i}-ig_4A_{a,\imath}\sum_{j}\bigl(t_{a}\bigr)_{ij}\xi_{j},
\qquad
D_{\imath}\bar\xi_{i}=\partial_{\imath}\bar\xi_{i}+ig_4A_{a,\imath}\sum_{j}\bar\xi_{j}\bigl(t_{a}\bigr)_{ji},
$$

with $t_{a}$ the fifteen generators in whichever representation the field sits in, and the sign difference the statement that the two fields sit in conjugate representations.

**Why the coupling is the same $g_4$ and not a second one.** A local symmetry has one coupling per simple factor, and $\mathrm{SU}(4)$ is one factor. **The identity of the coupling across representations is what makes the sector a sector**, and it is the sense in which the primordial force is one force.

**The content and the state count.**

| representation | Weyl fields | states | the generator matrices |
| --- | --- | --- | --- |
| $\mathbf4$ | $2$ per copy value | $2\times2\times2=8$ | $t_{a}$, $4\times4$ |
| $\bar{\mathbf4}$ | $2$ per copy value | $8$ | $-t_{a}^{T}$, $4\times4$ |
| **total** | $16$ | $\mathbf{32}$ | |

**Thirty-two states, sixteen fields, and the pair is what makes a mass possible.** A Dirac mass needs a left-handed and a right-handed field of the same charge, and the content supplies them in conjugate pairs — **which is why the corpus's choice not to write a bare mass is a choice and not a prohibition.** [The Sixteen Weyl Fields Above $M_{\mathrm{VR}}$](the-sixteen-weyl-fields-above-m-c.html) states what that choice costs.

**The current the kinetic term produces.**

$$
j_{\xi,a,\imath}=\sum_{f=1}^{16}\bar\xi_{f}\gamma_{\imath}t_{a}\xi_{f},
$$

**a vector current, bilinear in the fields, and the only source of the connection above $M_{\mathrm{VR}}$ apart from the scalar's.** Its ordinary divergence is not zero; its covariant divergence is. **So no symmetry charge exists in this phase**, and the corpus's conserved charges are properties of the residual group below $M_{\mathrm{VR}}$.

**The vertices, counted.** Each of the fifteen generators gives one vertex per Weyl field it acts on, and the count is read off the representation:

| vertex | count | why |
| --- | --- | --- |
| $\bar\xi A\xi$ for $\xi\in\mathbf4$ | $15$ | one per generator, per field, summed over the eight |
| $\bar\xi A\xi$ for $\xi\in\bar{\mathbf4}$ | $15$ | the conjugate matrices, the same count |
| distinct Lorentz structures | $1$ | $\gamma_{\imath}$, no $\sigma_{\imath\jmath}$ at dimension four |

**At dimension four there is no Pauli term and no dipole coupling**, because $\bar\xi\sigma_{\imath\jmath}F_{\imath\jmath}\xi$ has dimension five. **The kinetic term is therefore minimal and the connection vertex is fixed by the representation alone**, with no free coefficient to adjust.

## The Yukawa Operator

**The operator is forced to be a trace, and the trace is what needs the matrix index.**

$$
\bar\xi_{\alpha}\,Ξ\,\xi_{\beta}\to\mathbf1
\quad\Longleftrightarrow\quad
\bar{\mathbf4}\otimes\bigl(\mathbf{15}\oplus\mathbf1\bigr)\otimes\mathbf4\supset\mathbf1 .
$$

**The singlet exists for the whole matrix, and what is unique is the pairing.** $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$ is exactly the space $Ξ$ occupies, so $\bar\xi_{\alpha}\Xi\xi_{\beta}$ is invariant for all sixteen components — the trace and the fifteen traceless ones alike, the traceless ones being the part the condensate uses, since $\operatorname{tr}D=0$ and the mass matrix below is $y\,v_C D$. **One $\bar\xi$ and one $\xi$ admit one contraction**, so the operator carries no index beyond the copy pair, and the Yukawa matrix is $2\times2$ rather than a matrix per block. **What the group does not do is tie the two pieces together**: written in terms of $\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$, the term $y\,\bar\xi\Xi\xi$ is the pair $y\,\bar\xi\Xi_{0}\xi+\tfrac14y(\operatorname{tr}\Xi)\bar\xi\xi$, and an independent coefficient on the second piece is invariant. **This article writes one, which is the choice $y'=\tfrac14y$**, and [the census above $M_{\mathrm{VR}}$](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html) counts the two structures separately so that the choice is visible.

**The quartet would have given nothing at all.** $\bar{\mathbf4}\otimes\mathbf4\otimes\mathbf4$ has no singlet because $\mathbf4\otimes\mathbf4=\mathbf6\oplus\mathbf{10}$, and neither summand is $\bar{\mathbf4}$. **A scalar in the fundamental has no Yukawa coupling to these sixteen fermions**, so the operator's existence is an argument for the matrix index and not a convention about it.

**The copy index is what the matrix $y$ acts on.** $\alpha,\beta$ run over the two values, and the sector is blind to them: no vertex in the kinetic term carries $\alpha$. **So the Yukawa matrix is the only place where the two copies mix**, and its diagonalisation is a change of basis that no connection interaction can see.

**Two real parameters, and their count.** A $2\times2$ complex matrix has eight real entries. **The copy index carries no gauge quantum number** — every generator acts as $X\otimes\mathbb 1_2$ — so a global $\mathrm{U}(2)$ acts on $\xi_{\alpha}$ and an independent one on $\bar\xi_{\alpha}$, and the redefinition group is $\mathrm{U}(2)\times\mathrm{U}(2)$ with eight real parameters. **A generic $y$ is fixed by two of those eight** (the diagonal phases that leave it alone), so six are removed and **$8-6=2$ survive: the two singular values.** That is the singular-value decomposition, and it exists for every $2\times2$ matrix. **The count must not be made with phases alone**: rephasing removes four and stopping there leaves four, which double-counts, because the copy basis itself is unobservable. [The Yukawa Sector](the-yukawa-sector-of-the-primordial-model-one-matrix-and-its-diagonalisation.html) tabulates the same derivation step by step.

## The Mass Matrix After the Condensate

**Substitute $Ξ=Ξ_{0}+\delta Ξ$ with $Ξ_{0}=v_{C}D$ and the Yukawa term becomes a mass term plus a coupling.**

$$
\mathcal{L}_{\mathrm{Yuk}}\supset \sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}\bigl(v_{C}D\bigr)\xi_{\beta}+\text{h.c.}
=y_{\alpha\beta}\,v_{C}\,\bar\xi_{\alpha,i}D_{ij}\xi_{\beta,j}+\text{h.c.}
$$

**The condensate enters as a diagonal matrix with entries $(-3,1,1,1)$**, so a fermion on the lepton line gets $-3v_{C}$ times its Yukawa entry and a fermion on a spatial line gets $+v_{C}$ times its own.

**The ratio is three, and it is the sector's only prediction.**

| line | the condensate entry | the mass |
| --- | --- | --- |
| lepton | $-3$ | $3\lvert y\rvert v_{C}$ |
| spatial, each of three | $+1$ | $\lvert y\rvert v_{C}$ |

**So a lepton and a down-type quark with the same Yukawa entry have masses in the ratio $3:1$**, which is the statement $m_{e}=3m_{d}$ once the two entries are identified.

**The identification is the weak point and it is stated.** $y$ is one matrix on the copy index, so the lepton and the down quark receive the *same* $y$ only if they sit in the same copy — and the copy index is precisely what becomes the right-handed weak index at the restructuring. **The corpus makes that identification explicitly**, and the whole content of the prediction is that it is made.

**The number.** With $m_{d}=4.67\ \mathrm{MeV}$ and $m_{e}=0.511\ \mathrm{MeV}$ at the scales where they are quoted,

$$
\frac{3m_{d}}{m_{e}}=\frac{3\times4.67}{0.511}=27.4 .
$$

**The model says $1$ and the world says $27.4$**, so the sector is falsified by a factor of twenty-seven and the falsification is not an arithmetic slip. **The article that owns this comparison says the same number and treats it as the model's sharpest failure**; this article's contribution is to show that the factor comes from the condensate's entries and from nowhere else.

## The Scale the Yukawa Sector Sits At

**Two numbers tie the pieces together, and both are computed from the matching.**

$$
v_{C}=\frac{M_X}{4g_4}=\frac{2.33\times10^{5}}{4\times0.8544}=6.82\times10^{4}\ \mathrm{GeV},
\qquad
M_X^{2}=16\,g_4^{2}v_{C}^{2} .
$$

**So the condensate is sixty-eight TeV**, and a fermion with $y=1$ has a mass of order $v_{C}$. **Every fermion in the model that is not protected is therefore at the restructuring scale**, and the corpus's light fermions are light because their Yukawa entries are small and not because their scale is.

**The check is the inverse.** $16(0.730)(6.818\times10^{4})^{2}=5.43\times10^{10}\ \mathrm{GeV}^{2}$, whose square root is $2.33\times10^{5}\ \mathrm{GeV}$ — the matching scale the coupling article uses. **The two numbers are the same number twice**, and that is what a matching relation is.

**What the Yukawa sector does not fix.** $v_{C}$ is fixed by the matching and not by the Yukawa; $y$'s four numbers are free; and the light fermion masses come from small entries and not from a hierarchy mechanism. **The model has a hierarchy problem and this article does not solve it**: it states that the ratio $m_e/m_d$ is a group prediction and that the smallness of all the masses is not.

## The Checks

| claim | check | result |
| --- | --- | --- |
| the Weyl count | $2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}$ | $16$ |
| the state count | $2$ per Weyl | $32$ |
| the connection vertices per representation | one per generator per field | $15$ |
| Lorentz structures at dimension four | $\gamma_{\imath}$ only | $1$ |
| the Yukawa singlets | $\bar{\mathbf4}\otimes(\mathbf{15}\oplus\mathbf1)\otimes\mathbf4$ | exactly $1$, from the $\mathbf1$ |
| the quartet's singlets | $\bar{\mathbf4}\otimes\mathbf4\otimes\mathbf4$ | $0$ |
| the Yukawa parameters | $8$ real minus $3$ rephasings minus $1$ overall | $4$ |
| the mass ratio from the condensate | $\lvert-3\rvert:\lvert+1\rvert$ | $3:1$ |
| the predicted ratio against the measured | $3m_{d}/m_{e}$ | $27.4$ $\Rightarrow$ falsified |
| $v_{C}$ from the matching | $M_X/(4g_4)$ | $6.82\times10^{4}\ \mathrm{GeV}$ |

## Summary

**The kinetic term is minimal and fixed**: sixteen Weyl fields, two representations, fifteen matrices of each kind, thirty-two states, one vertex per generator per field, and no free coefficient at dimension four.

**The Yukawa operator exists only for the matrix index.** $\bar{\mathbf4}\otimes(\mathbf{15}\oplus\mathbf1)\otimes\mathbf4$ has one singlet and $\bar{\mathbf4}\otimes\mathbf4\otimes\mathbf4$ has none, so the quartet reading would leave the sixteen with no mass operator anywhere in the theory.

**The condensate's entries $(-3,1,1,1)$ give a $3:1$ mass ratio**, and identifying the two copy entries gives $m_{e}=3m_{d}$, which is wrong by a factor $27.4$. **That number is the sector's whole output and it is a refutation**, not a fit.

**And the scale is not a prediction.** $v_{C}=68\ \mathrm{TeV}$ comes from the matching, the four Yukawa numbers are free, and the lightness of the observed fermions is an input the model reproduces by small entries and does not explain.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\xi_{f}$, $\bar\xi_{f}$ | the sixteen Weyl fields, $f=1,\dots,16$, of $2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}$ |
| $t_{a}$ | the fifteen generators in the $\mathbf4$; $-t_{a}^{T}$ in the $\bar{\mathbf4}$ |
| $y_{\alpha\beta}$ | the $2\times2$ Yukawa matrix on the copy index, two physical parameters |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, the condensate's shape |
| $v_{C}$ | the condensate's magnitude, $6.82\times10^{4}\ \mathrm{GeV}$ |
| $M_X$ | $\sqrt{16g_4^{2}v_{C}^{2}}=2.33\times10^{5}\ \mathrm{GeV}$ |

## Further Reading

- [The Yukawa Sector of the Primordial Model](the-yukawa-sector-of-the-primordial-model-one-matrix-and-its-diagonalisation.html). The diagonalisation this article stops short of, and the falsification in full.
- [The Sixteen Weyl Fields Above $M_{\mathrm{VR}}$](the-sixteen-weyl-fields-above-m-c.html). Why the content is massless above the restructuring, and what the vector-like pairing costs.
- [The Lagrangian and the Primordial Model](the-lagrangian-and-the-primordial-model.html). Both pieces inside the full display.
- [The Primordial Coupling](the-primordial-coupling.html). $g_4$ at $M_X$, from which $v_{C}$ is computed here.
