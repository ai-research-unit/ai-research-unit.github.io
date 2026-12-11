# __Construction of the AXF Matrices of the Rotors: One Closed Form per Array, Half Angles That Add (simplified)__

----> <a href="../articles_physics/construction-of-the-axf-matrices-of-the-rotors.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every one of the fifteen arrays squares to a diagonal matrix, so its exponential is elementary — one two-term formula with a single frequency for fourteen of them and the same formula twice, at frequencies $3$ and $1$, for the corner — and the six composites $T_{L,a}$, $T_{R,a}$ are not a sixteenth family: each is a half-sum of two of these circles, so the half angle is what a rotation looks like read in a basis half way between two rotors.

## The Load-Bearing Ideas

### 1. The one formula, and why no eigen-decomposition is needed

$$
G^2=-\omega^2P,\quad P^2=P\qquad\Longrightarrow\qquad \exp(\theta G)=\mathbb{1}+\frac{\sin\omega\theta}{\omega}G+\frac{1-\cos\omega\theta}{\omega^2}G^2,
$$

because $G^3=-\omega^2PG=-\omega^2G$ makes the series close after two powers, the coefficients being the sine and the versine; nothing about the dimension or the carrier is used beyond that identity.

| family | count | $G^2$ | $\omega$ | $\operatorname{tr}G^2$ |
|---|---|---|---|---|
| real planes $A_{jk}$ | $6$ | $-\bigl(E_{jj}+E_{kk}\bigr)$ | $1$ | $-2$ |
| imaginary planes $iS_{jk}$ | $6$ | $-\bigl(E_{jj}+E_{kk}\bigr)$ | $1$ | $-2$ |
| spatial diagonals $d_2,d_3$ | $2$ | $-\bigl(E_{jj}+E_{kk}\bigr)$ | $1$ | $-2$ |
| corner $iD$ | $1$ | $-\operatorname{diag}(9,1,1,1)$ | $3$ on $e_t$, $1$ on the triple | $-12$ |
| the halves $T_{L,a}$, $T_{R,a}$ | $6$ | $-\tfrac14\mathbb{1}$ | $\tfrac12$ | $-1$ |

The corner is the one array whose square is not a scalar multiple of a projector, and it is handled as two blocks of the same formula — $\omega=3$ on the lepton line and $\omega=1$ on the three spatial lines — which is the whole of its exceptional treatment and what produces four phases rather than two. The formula was checked against a Taylor series at $\theta=0.37$ for all fifteen arrays, maximum deviation $9.3\times10^{-16}$.

Every rotor has determinant one, in one line: since $\operatorname{tr}G_a=0$ for all fifteen, $\det R_a(\theta)=\exp(\theta\operatorname{tr}G_a)=1$ — so all fifteen rotors sit in $\mathrm{SU}(4)$, and the six whose arrays are real sit in $\mathrm{SO}(4)$. One rotor per array, one parameter per rotor, $R_a(\theta)=\exp(\theta G_a)$ with $G_a$ anti-Hermitian; the Hermitian reading $\exp(i\theta\,iG_a)=\exp(-\theta G_a)=R_a(-\theta)$ loses and gains nothing.

### 2. The six real planes: rotations of the quartet, of period $2\pi$

$$
\exp(\theta A_{tx})=\begin{pmatrix}\cos\theta&\sin\theta&0&0\\ -\sin\theta&\cos\theta&0&0\\ 0&0&1&0\\ 0&0&0&1\end{pmatrix},\qquad \exp(\theta A_{xy})=\begin{pmatrix}1&0&0&0\\ 0&\cos\theta&\sin\theta&0\\ 0&-\sin\theta&\cos\theta&0\\ 0&0&0&1\end{pmatrix},
$$

the action on a basis vector being read off one column, $e_t\mapsto\cos\theta\,e_t-\sin\theta\,\vec e_x$ and $\vec e_x\mapsto\cos\theta\,\vec e_x-\sin\theta\,\vec e_y$: the plane is turned by $\theta$ and the two complementary lines are fixed. The period is $2\pi$, and $\exp(\pi A_{xy})=\operatorname{diag}(1,-1,-1,1)$ — at half a turn the rotor is not a rotation by $\pi$ in the plane alone but the diagonal sign flip that also fixes the two untouched lines, the element a reader meets again as a $\mathbb{Z}_2$ of the group; at a full turn it returns to the identity. The six split three and three: the three $A_{bc}$ turn the three lines and fix the lepton line ($R_{A_{bc}}(\theta)e_t=e_t$ for every $\theta$), the three $A_{ta}$ carry the lepton line into a spatial line ($R_{A_{ta}}(\theta)e_t\ne e_t$ as soon as $\theta\ne0$) — the geometric content of the strong group being a stabiliser and the leptoquarks not.

### 3. The six imaginary planes: the same square, one factor of $i$

$$
\exp(\theta iS_{tx})=\begin{pmatrix}\cos\theta&i\sin\theta&0&0\\ i\sin\theta&\cos\theta&0&0\\ 0&0&1&0\\ 0&0&0&1\end{pmatrix},
$$

symmetric where the real plane's is antisymmetric, and not real — so $R_{iS}(\theta)$ does not preserve the real quartet for general $\theta$; it preserves the complexified carrier and on that carrier is a rotation in the same plane, real only at the half-turns, where $\exp(\pi iS_{xy})=\exp(\pi A_{xy})$.

### 4. The corner: the only rotor that reaches the centre, four times a turn

$$
\exp(\theta iD)=e^{i\theta}\operatorname{diag}\bigl(e^{-4i\theta},1,1,1\bigr),\qquad \exp\Bigl(k\tfrac{\pi}{2}iD\Bigr)=i^k\,\mathbb{1},\qquad k=0,1,2,3,
$$

the lepton line turning three times as fast as each spatial line, with relative phase four times the parameter — the display the charge-quantisation article prints character for character, its $N\theta$ relative phase and this factor $3$ against $1$ being the same statement computed from different starting points. The rotor is central exactly four times a turn, at the fourth roots of unity, and it is the only array of the fifteen that reaches the centre inside a single turn: the six planes and the two spatial diagonals are central only at $\theta\in2\pi\mathbb{Z}$ with value $+1$, and the six composites at $\theta\in2k\pi$ with value $(-1)^k$ — the half angle again. This is the rotor-side reading of the corpus's "central four times a turn".

The two spatial diagonals give opposite phases and no mixing: $\exp(\theta d_2)=\operatorname{diag}(1,e^{i\theta},e^{-i\theta},1)$ and $\exp(\theta d_3)=\operatorname{diag}(1,1,e^{i\theta},e^{-i\theta})$ — the pair is the diagonal of an $\mathrm{SU}(2)$ on two of the three spatial lines, with the third playing the role of the trace. And the three commute, so the composition is exact, with no Baker–Campbell–Hausdorff correction because no bracket is nonzero — the one place among the arrays where a multi-parameter rotor is written in closed form:

$$
\exp\bigl(\alpha iD+\beta d_2+\gamma d_3\bigr)=\operatorname{diag}\Bigl(e^{-3i\alpha},\,e^{i(\alpha+\beta)},\,e^{i(\alpha-\beta+\gamma)},\,e^{i(\alpha-\gamma)}\Bigr),
$$

four phases with one relation among them, which is rank three.

### 5. Where the half angle comes from: it belongs to a composite, not to a generator

The composite $T_{L,x}$ squares to $-\tfrac14\mathbb{1}$, so its rotor is a half-angle rotation of two planes at once:

$$
\exp\bigl(\theta T_{L,x}\bigr)=\mathbb{1}\cos\frac{\theta}{2}+2T_{L,x}\sin\frac{\theta}{2},
$$

and the two $2\times2$ blocks are identical — the matrix form of "one generator, two planes, the same angle", the $tx$ and $yz$ planes turned together; the right-handed partner turns the same $tx$ plane and the opposite $yz$ plane, the sign difference sitting entirely in the second block. The period is $4\pi$ in the parameter and $\pi$ in each plane, with $\exp(2\pi T_{L,a})=-\mathbb{1}$ and $\exp(4\pi T_{L,a})=+\mathbb{1}$ — the one structural difference between the two kinds of rotor: a real plane returns to the identity after one turn of its parameter, a half after two, because of the factor $\tfrac12$, so the half's image circle is traversed twice by its parameter, a statement about the map and not about the subgroup.

And the two combinations are the real planes in disguise: $T_{L,x}+T_{R,x}=-A_{tx}$ and $T_{L,x}-T_{R,x}=-A_{yz}$ — the sum turning the leptoquark plane and the difference the spatial plane, the whole content of the vector-and-axial split in this basis. Since the two triples commute,

$$
\exp\bigl(\theta A_{ta}\bigr)=\exp\bigl(-\theta T_{L,a}\bigr)\exp\bigl(-\theta T_{R,a}\bigr),\qquad \exp\bigl(\theta A_{bc}\bigr)=\exp\bigl(-\theta T_{L,a}\bigr)\exp\bigl(+\theta T_{R,a}\bigr),
$$

and the arithmetic that makes this a real rotation is the arithmetic of half angles: each factor turns its plane by $\theta/2$, the two factors turn the same plane when summed and opposite planes when subtracted, so the sum turns one plane by $\theta/2+\theta/2=\theta$ and leaves the other alone — which is why a half has period $4\pi$ and a real plane $2\pi$. Both the algebra and the rotor identity were verified for all six at $\theta=0.37$ and $\theta=1.1$, to $10^{-9}$, and the one sign reversal in the six, for $A_{xz}$, is the reversed orientation of $A_{zx}$.

The consequence is a count, and it is the article's main claim: fifteen independent directions, and six halves that are sums of them — the rank of the fifteen flattened arrays is $15$, the six real planes are linear combinations of the six composites, and no relation exists among the fifteen, so the fifteen rotors are fifteen independent circles and the six composites are exactly what a redundant basis adds. One qualification, now the whole point: the rotor identity is a statement about the quartet; on the model's sixteen fermions only the fifteen act, each as $t_a\otimes\mathbb{1}_2$ on the copy index, and the six composites are not operators of that representation at all — it is not carried to the fermion module, where it has no meaning.

### 6. What the fifteen rotors are not

- They are not the group: fifteen rotors are fifteen one-parameter curves in a fifteen-dimensional group; a general element is $\exp(\sum_a\theta_aG_a)$, which for non-commuting generators is not the product $\prod_a\exp(\theta_aG_a)$ and in general is not any one of the fifteen — the Cartan is the exception, where the product and the exponential of the sum coincide.
- They are not rotations of space: the quartet's three spatial indices are the carrier's, and the identification of the carrier's triple with laboratory space is an extra input and not a result.
- None is a boost: $G_a$ is anti-Hermitian for all fifteen, so the rotor is unitary with unit-modulus eigenvalues and $\operatorname{tr}G_a^2$ is negative — $-2$ on the twelve planes and two spatial diagonals, $-12$ on the corner, never positive — while a boost in the $tx$ plane has $\operatorname{tr}K^2=+2$; the sign alone separates the fifteen from every boost, and no hyperbolic function appears in any of the fifteen.
- Nine are not rotors of a real plane: the six imaginary planes and the three diagonals are complex, so their rotors leave the real quartet at every $\theta$ except the half-turns — six rotors of $\mathbb{R}^4$ and nine of $\mathbb{C}^4$ is the honest split, and the title's fifteen counts the curves, not fifteen real rotations.

## Five-Sentence Summary

1. All fifteen arrays square to diagonal matrices, so the exponential is a two-term formula with a single frequency for fourteen of them and two frequencies, $3$ and $1$, for the corner, checked against Taylor at $\theta=0.37$ to $9.3\times10^{-16}$.
2. All fifteen are traceless, so every rotor has determinant one and sits in $\mathrm{SU}(4)$, with the six real ones in $\mathrm{SO}(4)$; the real planes rotate the quartet by $\theta$ with period $2\pi$ and sign flip $\operatorname{diag}(1,-1,-1,1)$ at the half-turn, and the imaginary planes are their symmetric, complex counterparts, real only at half-turns.
3. The corner gives $e^{i\theta}\operatorname{diag}(e^{-4i\theta},1,1,1)$, is central four times a turn with values $i^k$, and with the two spatial diagonals forms an exact three-angle torus because the Cartan is abelian.
4. The composites square to $-\tfrac14\mathbb{1}$ and have period $4\pi$, and because $A_{ta}=-(T_{L,a}+T_{R,a})$ and $A_{bc}=-(T_{L,a}-T_{R,a})$ with commuting triples, the half angles of two composites add to the full angle of a real plane, verified at two parameters to $10^{-9}$.
5. Fifteen independent directions plus six redundant halves, no boost among them since $\operatorname{tr}G^2$ is never positive, six real rotors and nine complex, and the half-angle identity a quartet statement not carried to the fermion module.

## One-Sentence Version

Every one of the fifteen arrays squares to a diagonal, so its rotor is a closed two-term form — rotations of the quartet with period $2\pi$, complex rotations of the complexified carrier, a corner central four times a turn with values $i^k$, and an exact three-angle torus — and the six composites are half-sums of these circles whose half angles add to full rotations, so the half angle belongs to a redundant basis and not to any boson of the model.

## What This Simplification Omits

- The explicit matrices of the six composites, the full six-row table of real planes as pairs with coefficients, the checks table of eighteen rows, and the summary, notation table and further reading.

Kept: the two-term formula with its proof and the family table; the determinant line and the Hermitian-convention remark; both plane families with their matrices, periods and half-turn values; the corner's display, centrality and the charge-article identity; the torus; the half-angle section with $4\pi$, the sum-and-difference displays, both rotor identities, the $10^{-9}$ verification, the rank count and the fermion qualification; and all four "are not" statements.
