# __The Lagrangian and the Sixteen: The Kinetic Term and the Yukawa Coupling (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The sixteen Weyl fields contribute two pieces and two matrices:

$$
\mathcal{L}_{\xi}=\sum_{f=1}^{16}\bar\xi_f\,i\gamma_{\imath}D_{\imath}\,\xi_f,\qquad \mathcal{L}_{\mathrm{Yuk}}=\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}\Xi\,\xi_{\beta}+\text{h.c.},
$$

one covariant derivative with fifteen matrices of each kind, and one Yukawa matrix on the copy index — the kinetic term fixed by the representation and carrying no free number, the Yukawa term one $2\times2$ complex matrix carrying two real numbers.

## The Load-Bearing Ideas

### 1. The kinetic term, and why the coupling is the same $g_4$

$$
D_{\imath}\xi_i=\partial_{\imath}\xi_i-ig_4A_{a,\imath}\sum_j\bigl(t_a\bigr)_{ij}\xi_j,\qquad D_{\imath}\bar\xi_i=\partial_{\imath}\bar\xi_i+ig_4A_{a,\imath}\sum_j\bar\xi_j\bigl(t_a\bigr)_{ji},
$$

with $t_a$ the fifteen generators in whichever representation the field sits in, and the sign difference the statement that the two fields sit in conjugate representations. A local symmetry has one coupling per simple factor and $\mathrm{SU}(4)$ is one factor, so the identity of the coupling across representations is what makes the sector a sector and the sense in which the primordial force is one force.

The content: two Weyl fields per copy value in the $\mathbf{4}$ with the matrices $t_a$, $4\times4$, giving $2\times2\times2=8$ states; two per copy value in the $\bar{\mathbf{4}}$ with the matrices $-t_a^T$, $4\times4$, giving $8$ more; sixteen fields and $\mathbf{32}$ states in total. The pair is what makes a mass possible — a Dirac mass needs a left- and a right-handed field of the same charge, and the content supplies them in conjugate pairs, which is why the corpus's choice not to write a bare mass is a choice and not a prohibition.

The current the kinetic term produces is $j_{\xi,a,\imath}=\sum_f\bar\xi_f\gamma_{\imath}t_a\xi_f$ — a vector current, bilinear in the fields, and the only source of the connection above $M_{\mathrm{VR}}$ apart from the scalar's. Its ordinary divergence is not zero and its covariant divergence is, so no symmetry charge exists in this phase, and the corpus's conserved charges are properties of the residual group below $M_{\mathrm{VR}}$.

The vertices, counted: fifteen for $\xi\in\mathbf{4}$, one per generator per field summed over the eight; fifteen for $\xi\in\bar{\mathbf{4}}$, the conjugate matrices giving the same count; and one distinct Lorentz structure, $\gamma_{\imath}$. At dimension four there is no Pauli term and no dipole coupling, because $\bar\xi\sigma_{\imath\jmath}F_{\imath\jmath}\xi$ has dimension five — so the kinetic term is minimal and the connection vertex is fixed by the representation alone, with no free coefficient to adjust.

### 2. The Yukawa operator is forced to be a trace

$$
\bar\xi_{\alpha}\Xi\xi_{\beta}\to\mathbf{1}\quad\Longleftrightarrow\quad \bar{\mathbf{4}}\otimes\bigl(\mathbf{15}\oplus\mathbf{1}\bigr)\otimes\mathbf{4}\supset\mathbf{1} .
$$

$\bar{\mathbf{4}}\otimes\mathbf{4}=\mathbf{15}\oplus\mathbf{1}$ is exactly the space $\Xi$ occupies, so $\bar\xi_{\alpha}\Xi\xi_{\beta}$ is invariant for all sixteen components — the trace and the fifteen traceless ones alike, the traceless ones being the part the condensate uses, since $\operatorname{tr}D=0$ and the mass matrix is $y\,v_CD$. One $\bar\xi$ and one $\xi$ admit one contraction, so the operator carries no index beyond the copy pair and the Yukawa matrix is $2\times2$ rather than a matrix per block. What the group does not do is tie the two pieces together: written with $\Xi_0=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb{1}$, the term is $y\,\bar\xi\Xi_0\xi+\tfrac14y(\operatorname{tr}\Xi)\bar\xi\xi$, and an independent coefficient on the second piece is invariant — the article writes one, which is the choice $y'=\tfrac14y$, and the census counts the two structures separately so that the choice is visible.

The quartet would have given nothing at all: $\bar{\mathbf{4}}\otimes\mathbf{4}\otimes\mathbf{4}$ has no singlet because $\mathbf{4}\otimes\mathbf{4}=\mathbf{6}\oplus\mathbf{10}$ and neither summand is $\bar{\mathbf{4}}$, so a scalar in the fundamental has no Yukawa coupling to these sixteen fermions — the operator's existence is an argument for the matrix index and not a convention about it. And the copy index is what the matrix $y$ acts on: no vertex in the kinetic term carries $\alpha$, so the Yukawa matrix is the only place where the two copies mix, and its diagonalisation is a change of basis no connection interaction can see.

Two real parameters, and the count: a $2\times2$ complex matrix has eight real entries, the copy index carries no gauge quantum number since every generator acts as $X\otimes\mathbb{1}_2$, so a global $\mathrm{U}(2)$ acts on $\xi_{\alpha}$ and an independent one on $\bar\xi_{\alpha}$ and the redefinition group is $\mathrm{U}(2)\times\mathrm{U}(2)$ with eight real parameters; a generic $y$ is fixed by two of them, so six are removed and $8-6=2$ survive — the two singular values. The count must not be made with phases alone: rephasing removes four and stopping there leaves four, which double-counts, because the copy basis itself is unobservable.

### 3. The mass matrix after the condensate, and the ratio that falsifies the sector

With $\Xi=\Xi_0+\delta\Xi$ and $\Xi_0=v_CD$, the Yukawa term becomes a mass term plus a coupling, the condensate entering as a diagonal matrix with entries $(-3,1,1,1)$:

| line | the condensate entry | the mass |
|---|---|---|
| lepton | $-3$ | $3\lvert y\rvert v_C$ |
| spatial, each of three | $+1$ | $\lvert y\rvert v_C$ |

So a lepton and a down-type quark with the same Yukawa entry have masses in the ratio $3:1$, which is $m_e=3m_d$ once the two entries are identified. The identification is the weak point and it is stated: $y$ is one matrix on the copy index, so the lepton and the down quark receive the same $y$ only if they sit in the same copy — and the copy index is precisely what becomes the right-handed weak index at the restructuring; the corpus makes that identification explicitly, and the whole content of the prediction is that it is made.

The number: with $m_d=4.67\ \mathrm{MeV}$ and $m_e=0.511\ \mathrm{MeV}$ at the scales where they are quoted,

$$
\frac{3m_d}{m_e}=\frac{3\times4.67}{0.511}=27.4 .
$$

The model says $1$ and the world says $27.4$, so the sector is falsified by a factor of twenty-seven and the falsification is not an arithmetic slip — and the factor comes from the condensate's entries and from nowhere else.

### 4. The scale the sector sits at

$$
v_C=\frac{M_X}{4g_4}=\frac{2.33\times10^{5}}{4\times0.8544}=6.82\times10^{4}\ \mathrm{GeV},\qquad M_X^2=16\,g_4^2v_C^2 ,
$$

so the condensate is sixty-eight TeV and a fermion with $y=1$ has a mass of order $v_C$: every fermion in the model that is not protected is at the restructuring scale, and the corpus's light fermions are light because their Yukawa entries are small and not because their scale is. The check is the inverse: $16(0.730)(6.818\times10^{4})^2=5.43\times10^{10}\ \mathrm{GeV}^2$, whose square root is $2.33\times10^{5}\ \mathrm{GeV}$, the matching scale — the two numbers are the same number twice, which is what a matching relation is.

What the sector does not fix: $v_C$ is fixed by the matching and not by the Yukawa, $y$'s four numbers are free, and the light fermion masses come from small entries and not from a hierarchy mechanism — the model has a hierarchy problem and this article does not solve it, stating only that the ratio $m_e/m_d$ is a group prediction and that the smallness of all the masses is not.

## Five-Sentence Summary

1. The kinetic term carries one $g_4$ because $\mathrm{SU}(4)$ is one simple factor, and it is fixed by the representation with fifteen conjugate pairs of matrices, sixteen fields and thirty-two states.
2. The current is bilinear and vector, covariantly but not ordinarily conserved, so there is a current and no charge, and at dimension four there is one Lorentz structure and no Pauli term.
3. The Yukawa operator survives only as a trace because $\bar{\mathbf{4}}\otimes\mathbf{4}$ is exactly what $\Xi$ occupies, and the copy index is the only place the two copies mix.
4. Two real numbers survive from eight after $\mathrm{U}(2)\times\mathrm{U}(2)$, and the condensate's entries $(-3,1,1,1)$ make the lepton three times the spatial mass, giving $3m_d/m_e=27.4$ against the model's $1$.
5. The condensate is $v_C=6.82\times10^{4}\ \mathrm{GeV}$ from the matching $M_X^2=16g_4^2v_C^2$, and the smallness of the fermion masses is an unexplained hierarchy, not a prediction.

## One-Sentence Version

One fixed kinetic term with thirty-two states and one $2\times2$ Yukawa matrix carrying two singular values, whose condensate entries $(-3,1,1,1)$ predict $m_e=3m_d$ and are falsified by a factor of $27.4$.

## What This Simplification Omits

- The checks table, the summary, the notation table and further reading; the cross-references to the diagonalisation, masslessness and census articles.

Kept: both displays; the one-coupling argument; the content and state counts; the current's conservation status; the vertex counts; the trace-forced argument with the $\mathbf{6}\oplus\mathbf{10}$ refusal; the $y'=\tfrac14y$ choice; the eight-minus-six count with the double-counting warning; the mass ratio table; the identification caveat; the $27.4$ computation; and the $v_C$ and $M_X^2$ numbers with the inverse check.
