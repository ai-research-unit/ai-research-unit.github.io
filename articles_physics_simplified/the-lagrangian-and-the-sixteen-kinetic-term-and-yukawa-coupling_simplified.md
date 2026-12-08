# __The Lagrangian and the Eight: The Kinetic Term and the Yukawa Coupling (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The eight Weyl fields contribute two pieces and two coefficients:

$$
\mathcal{L}_{\xi}=\sum_{f=1}^{8}\bar\xi_f\,i\mathbf{g}_{\imath}D_{\imath}\,\xi_f,\qquad \mathcal{L}_{\mathrm{Yuk}}=y\,\bar\xi\,\Xi_0\,\xi+y'\,\bar\xi\,\tfrac14(\operatorname{tr}\Xi)\,\xi+\text{h.c.},
$$

one covariant derivative with fifteen matrices of each kind, and one complex coefficient per Yukawa structure — the kinetic term fixed by the representation and carrying no free number, the Yukawa block carrying three real numbers.

## The Load-Bearing Ideas

### 1. The kinetic term, and why the coupling is the same $g_4$

$$
D_{\imath}\xi_i=\partial_{\imath}\xi_i-ig_4A_{a,\imath}\sum_j\bigl(t_a\bigr)_{ij}\xi_j,\qquad D_{\imath}\bar\xi_i=\partial_{\imath}\bar\xi_i+ig_4A_{a,\imath}\sum_j\bar\xi_j\bigl(t_a\bigr)_{ji},
$$

with $t_a$ the fifteen generators in whichever representation the field sits in, and the sign difference the statement that the two fields sit in conjugate representations. A local symmetry has one coupling per simple factor and $\mathrm{SU}(4)$ is one factor, so the identity of the coupling across representations is what makes the sector one sector.

The content: four Weyl fields in the $\mathbf{4}$ with the matrices $t_a$, $4\times4$; four in the $\bar{\mathbf{4}}$ with $-t_a^T$, $4\times4$; eight fields and sixteen states. Two states per Weyl field, and the pairing is what makes a mass possible — which is why declining to write a bare mass is a choice and not a prohibition.

### 2. The Yukawa operator is forced to be a trace

$$
\bar\xi\,\Xi\,\xi\to\mathbf{1}\quad\Longleftrightarrow\quad \bar{\mathbf{4}}\otimes\bigl(\mathbf{15}\oplus\mathbf{1}\bigr)\otimes\mathbf{4}\supset\mathbf{1} .
$$

$\bar{\mathbf{4}}\otimes\mathbf{4}=\mathbf{15}\oplus\mathbf{1}$ is exactly the space $\Xi$ occupies, so $\bar\xi\Xi\xi$ is invariant for all sixteen components — the trace and the fifteen traceless ones alike, the traceless ones being the part the condensate uses because $\operatorname{tr}D=0$.

The quartet would have given nothing at all: $\bar{\mathbf{4}}\otimes\mathbf{4}\otimes\mathbf{4}$ has no singlet because $\mathbf{4}\otimes\mathbf{4}=\mathbf{6}\oplus\mathbf{10}$ and neither summand is $\bar{\mathbf{4}}$, so a scalar in the fundamental has no Yukawa coupling to these eight fermions. The operator's existence is therefore an argument for the trace and not a convention about it.

**Three numbers, not eight.** The matter carries one index, so $y$ and $y'$ are complex numbers: four real parameters, less one axial rotation of the Dirac pair, which multiplies both by $e^{2i\alpha}$. What remains is $\lvert y\rvert$, $\lvert y'\rvert$ and $\arg(y'/y)$.

### 3. The mass matrix after the condensate, and the ratio that falsifies the sector

With $\Xi=\Xi_0+\delta\Xi$ and $\Xi_0=v_CD$, the Yukawa term becomes a mass term plus a coupling, the condensate entering as a diagonal matrix with entries $(-3,1,1,1)$:

| line | the condensate entry | the mass |
|---|---|---|
| lepton | $-3$ | $3\lvert y\rvert v_C$ |
| spatial, each of three | $+1$ | $\lvert y\rvert v_C$ |

So a lepton and a down-type quark have masses in the ratio $3:1$, which is $m_e=3m_d$ **with no identification to make**: one coefficient multiplies all four lines and the ratio is the ratio of two diagonal entries of $D$. The one condition is a traceless condensate, which the potential supplies only for $\lambda_{5}=-\lambda_{1}$; otherwise the ratio is a one-parameter function of the trace. An earlier reading needed the lepton and the down quark to sit in the same copy of a doubled content; at $\mathbf4\oplus\bar{\mathbf4}$ there is no copy, so the prediction is forced.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The number: with $m_d=1.5269\times10^{-22}$ and $m_e=1.6697\times10^{-23}$ at the scales where they are quoted,

$$
\frac{3m_d}{m_e}=\frac{3\times4.67}{0.511}=27.4,
$$

so the model says $1$ and the world says $27.4$ — a refutation by a factor of twenty-seven, not an arithmetic slip.

### 4. Where the eight numbers are, and where the scale is not

The eight numbers belong to the doubling: at $M_{\mathrm{VR}}$ the condensate's doublet index makes each structure $2\times2$ and the pair carries $16-8=8$.

And the scale is not a prediction. $v_C=2.2220\times10^{-15}$ comes from the matching $M_X=4g_4v_C$, the three Yukawa numbers are free, and the lightness of the observed fermions is an input the model reproduces by small entries and does not explain.

## Five-Sentence Summary

1. The kinetic term is fixed by the representation: eight Weyl fields, two representations, fifteen matrices of each kind, sixteen states, and no free coefficient at dimension four.
2. The Yukawa operator exists only as a trace, because $\bar{\mathbf4}\otimes(\mathbf{15}\oplus\mathbf1)\otimes\mathbf4$ has one singlet and $\bar{\mathbf4}\otimes\mathbf4\otimes\mathbf4$ has none.
3. The matter carries one index, so the block is two complex coefficients, four real numbers and one axial rotation: three.
4. The condensate's entries $(-3,1,1,1)$ give $3:1$ with no identification to make, so $m_e=3m_d$ is forced at the traceless point and wrong by $27.4$.
5. The scale is not predicted: $v_C=2.2220\times10^{-15}$ is matched, the three Yukawa numbers are free, and the lightness of fermions is an input.

## One-Sentence Version

Minimal coupling fixes the kinetic term and the only free numbers are the three in a Yukawa block that exists solely as a trace, one of whose consequences — $m_e=3m_d$ — is wrong by a factor of twenty-seven.

## What This Simplification Omits

- The vertex count table, the current's divergence, the matching check, the checks table and the notation table.

Kept: the kinetic term with one $g_4$; eight fields and sixteen states; the trace argument and the quartet's zero; three numbers from four; the $3:1$ table and the factor $27.4$; the doubling's eight; $v_C$ from the matching.
