# __Construction of the AXF Matrices of the Fifteen Generators: Fifteen Arrays and Six $\mathfrak{so}(4)$ Halves (simplified)__

----> <a href="../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Everything on the page is built from six arrays — the axis-free left and right multiplication arrays of $\vec e_x,\vec e_y,\vec e_z$ — by three operations only, halving, multiplying by $i$, and adding and subtracting in pairs, and the fifteen generators of $\mathfrak{su}(4)$ come out in three steps as $\underbrace{16}_{4\times4}-\underbrace{1}_{\text{trace}}=15$ and $\underbrace{6}_{\text{pairs}}\times2+\underbrace{3}_{\text{diagonals}}=15$, with the six halved arrays a second basis of a six-dimensional subspace and not generators.

## The Load-Bearing Ideas

### 1. The raw material: eight arrays, six of them distinct

The array of an operator is read by columns, the $j$-th column being the product with the $j$-th unit:

$$
L_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=\bigl[\tilde Qe_{\jmath}\bigr]_{\imath},\qquad R_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=\bigl[e_{\jmath}\tilde Q\bigr]_{\imath},\qquad e_{\imath}\in\{e_t,\vec e_x,\vec e_y,\vec e_z\},
$$

with the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$, the product $\vec e_x\vec e_y=\vec e_z$ cyclically, and $E_{jk}$ the matrix unit; the scalar unit $e_t$ is the identity, so the temporal line is the lepton line of the model. $L$ and $R$ name the side of the multiplication in the algebra and not a chirality: the six arrays they index are a real basis of $\mathfrak{so}(4)\subset\mathfrak{su}(4)$, no fermion chirality is assigned to a side, and the chirality assignment is a declaration made below $M_{\mathrm{VR}}$.

Both families are linear in the algebra element, so the eight $L_{\mathrm{axf}}(e_{\imath})$, $R_{\mathrm{axf}}(e_{\jmath})$ are the whole input; six are distinct and two coincide, because $L_{\mathrm{axf}}(e_t)=R_{\mathrm{axf}}(e_t)=\mathrm{I}_4$. The six distinct ones — $\ell_x,\ell_y,\ell_z,r_x,r_y,r_z$ — are each a signed permutation, orthogonal, of determinant $+1$ and trace $4\delta_{\imath t}$, and $\mathrm{I}_4$ is the degenerate member of the same family, one signed permutation with no transpositions; nothing here is a frame chosen for the occasion — the eight arrays are the multiplication table read twice, once from each side.

The six halved arrays $T_{L,a}:=\tfrac12L_{\mathrm{axf}}(\vec e_a)$, $T_{R,a}:=\tfrac12R_{\mathrm{axf}}(\vec e_a)$ are not generators of the model: they are the six planes of $\mathfrak{so}(4)$, a real six-dimensional subalgebra of the fifteen with rank two, adding no direction to it, printed first because they are the input of the construction — the raw arrays $\ell_a,r_a$ are twice them.

### 2. Step 2: sixteen words, one deleted, nine multiplied by $i$

A word is a product of one left array with one right array, $W_{\imath\jmath}:=L_{\mathrm{axf}}(e_{\imath})R_{\mathrm{axf}}(e_{\jmath})$; the sixteen are a basis of $M_4(\mathbb{R})$, orthogonal in the trace form, $\operatorname{tr}(W_{\imath\jmath}^{\mathsf{T}}W_{\imath'\jmath'})=4\delta_{\imath\imath'}\delta_{\jmath\jmath'}$, both checks recomputed: $256$ pairs, $256$ hits.

The six with one scalar index are the raw arrays again, $W_{ta}=r_a$ and $W_{at}=\ell_a$, real antisymmetric and therefore anti-Hermitian as they stand; the nine with both indices vector are real symmetric, so they need the factor $i$ and nothing else, $iN_{jk}:=iW_{jk}=i\ell_jr_k$. Why the factor $i$ is forced and not chosen: every generator of $\mathfrak{su}(4)$ is anti-Hermitian, a real antisymmetric array is already anti-Hermitian, and a real symmetric one is Hermitian and must be multiplied by $i$ — the split $6+9$ is the count of scalar indices, and the $i$ is the sign of the nine.

Deleting the trace is deleting one word, and that is why the count is fifteen: exactly one of the sixteen has a trace, namely $W_{tt}=\mathrm{I}_4$ — so "remove the trace" is not an operation on a sum but the deletion of a single word, and $16-1=15$ is a count of index pairs, the same fifteen as the cells of the $4\times4$ grid with the corner dropped. The fifteen as they stand — six raw arrays and nine products times $i$, nothing added, halved or rescaled — are the maths base, with $\operatorname{tr}(G^{\dagger}G)=4$ on each; and what it spends is that a word moves four cells, so no generator of this basis is one cell wide.

### 3. Step 3: the six pairs, halved and differenced, give array-per-plane

For each of the six unordered pairs $\{\mu,\nu\}$ replace the two words by their half-sum and half-difference:

$$
P_{+,\imath\jmath}:=\tfrac12\bigl(W_{\imath\jmath}+W_{\jmath\imath}\bigr),\qquad P_{-,\imath\jmath}:=\tfrac12\bigl(W_{\imath\jmath}-W_{\jmath\imath}\bigr).
$$

It works because the two words of a pair are the same signed permutation and differ only in the signs of one of the two planes they move: the sum keeps the plane on which they agree, the difference the plane on which they disagree, and both results are supported on a single plane — two four-cell words give two two-cell arrays. Steps 1 and 2 are forced; Step 3 is one choice, and it is the choice that puts one plane in one array, the only basis of the fifteen in which the adjoint $M^2$ is diagonal.

The halves relate to the fifteen by

$$
A_{ta}=-\bigl(T_{L,a}+T_{R,a}\bigr),\qquad A_{bc}=-\epsilon_{abc}\bigl(T_{L,a}-T_{R,a}\bigr),
$$

inverted as $T_{L,a}=-\tfrac12(A_{ta}+\epsilon_{abc}A_{bc})$ and $T_{R,a}=-\tfrac12(A_{ta}-\epsilon_{abc}A_{bc})$, with $A_{bc}$ written for $b<c$ and $\epsilon_{abc}=+1$ for a cyclic order — the $\epsilon$ a convention and not a sign of the algebra: write the pairs in cyclic order and $\epsilon=+1$ everywhere. The half in the definition of $T$ is exactly what makes those two lines integral, and the six relations are independent, so the six add no direction: the rank is fifteen with them and fifteen without, each of the six distinct from the fifteen — one array per generator, and six arrays that are two-term sums of the other fifteen.

The normalisation, said once: the fifteen are Gaussian-integer arrays, every entry in $\{0,\pm1,\pm i\}$, with $\operatorname{tr}(X^{\dagger}X)=2$ on all fifteen; the entry $-3$ survives only in the sum $D=M_x+M_y+M_z$, which is not a generator, and its norm $\lvert D\rvert^2=12$ is the norm of the sum and not of any member; the six are real half-integer arrays, entries in $\{0,\pm\tfrac12\}$, and no display mixes them.

### 4. The grid, and one boson per array

The grid is $4\times4$, cell $(i,j)$ moving index $j$ into index $i$; each cell carries a name, and a pair of mirrored cells holds the two amplitudes of one plane, hence two particles.

| block | cells | arrays | bosons | mass below VR |
|---|---|---|---|---|
| the $t$ row and column, off the corner | $6$ | $A_{ta}$, $iS_{ta}$ | the sextet $X_a$, $\bar X_a$ | $32v^2$ |
| the $3\times3$ spatial block, off the diagonal | $6$ | $A_{bc}$, $iS_{bc}$ | the off-diagonal gluons | $0$ |
| the diagonal frame | $4$ cells, $3$ generators | $iM_j$ | the frame; below VR $T_{c,3}$, $T_{c,8}$, $B'$ | $0$ |
| the corner cell | $1$ | none: the trace | not a generator; $iD$ is the sum of the frame | — |
| $T_{L,a}$, $T_{R,a}$ (not on the grid) | $4$ cells each | half-planes | no boson | $32v^2$ on one half, $0$ on the other |

$$
\underbrace{6}_{\text{leptoquarks}}+\underbrace{8}_{\text{gluons}}+\underbrace{1}_{B-L}=15,\qquad \underbrace{6}_{\text{mixed cells}}+\underbrace{9}_{3\times3}+\underbrace{1}_{(t,t)}=16 .
$$

Above $M_{\mathrm{VR}}$ every mass entry is $0$, because no vacuum has formed and the mass matrix has nothing to act with; the nonzero entries are the condensate's. Two conventions live in the table: which of a plane's two amplitudes carries which name is a choice, and the real and imaginary amplitudes of one plane are the two components of one complex field, so calling $A_{tx}$ the particle and $iS_{tx}$ the antiparticle is the $i$ convention and not a physical distinction. What is not a choice is the count: fifteen arrays, two amplitudes per plane, one boson per amplitude — with the six $\mathfrak{so}(4)$ arrays outside the count, coherences of a heavy and a massless direction and therefore not bosons at all. Nine massless and six massive is the model's whole spectrum; there is no $W$, no $Z$ and no photon here, and their absence is not a gap — they need the weak factors, the three neutral directions and the second vacuum, all arriving at the restructuring.

### 5. The mass, and the one difference that decides it

The scalar that breaks $\mathrm{SU}(4)$ takes its value along the lepton line, $\Xi_0=vD$ with $D=\operatorname{diag}(-3,1,1,1)$, and the adjoint mass matrix is

$$
M^2_{XY}=\operatorname{tr}\bigl([X,\Xi_0]^{\dagger}[Y,\Xi_0]\bigr),\qquad M^2=2v^2\bigl(\lambda_j-\lambda_k\bigr)^2\ \text{on a plane }\{j,k\},\qquad \lambda=\operatorname{eig}(D),
$$

which in the physics basis is one display:

$$
M^2=\operatorname{diag}\bigl(\underbrace{32v^2,\dots,32v^2}_{6},\underbrace{0,\dots,0}_{9}\bigr).
$$

Read $32$ off the eigenvalues: $32=2\times4^2$, and $4=1-(-3)$ is a diagonal entry minus the lepton eigenvalue. The strong group is unbroken because $D$ is a multiple of the identity on the three spatial lines, and every diagonal direction is untouched because $[iM_j,D]=0$ for all three, so the corner is too; the nine zeros are those two facts and nothing else. The kernel is nine-dimensional, $\mathfrak{su}(3)\oplus\mathfrak{u}(1)_{B-L}$.

### 6. Three things the arrays do not do

- They do not boost: no exponential of the fifteen is a Lorentz boost; the generator of a boost in a plane is the Hermitian $-i$ times the cell, and it is not in the algebra.
- They do not identify the carrier with spacetime: the quartet is a formal copy of the carrier, and a rotor of its three-space is a rotor of that three-space.
- They do not fix a coupling: the model's one coupling is symbolic, so the numbers in the mass column are coefficients of $v^2$ and not measured masses.

## Five-Sentence Summary

1. Six arrays — the axis-free left and right multiplication arrays of the three vector units, with two coincident identities making eight — are the whole raw material, and the six halved ones are the planes of $\mathfrak{so}(4)$, not generators.
2. The sixteen words $W_{\imath\jmath}=L(e_{\imath})R(e_{\jmath})$ are an orthogonal basis of $M_4(\mathbb{R})$ with $\operatorname{tr}(W^{\mathsf{T}}W)=4$, and deleting the single word that carries the trace, $W_{tt}=\mathrm{I}_4$, leaves fifteen, of which the six antisymmetric need nothing and the nine symmetric need the factor $i$.
3. Halving and differencing the six index pairs turns two four-cell words into two two-cell arrays each, giving twelve plane arrays plus three diagonals — $6\times2+3=15$ — the basis in which the adjoint mass matrix reads as its six entries.
4. The fifteen all have entries in $\{0,\pm1,\pm i\}$ and norm two, the trace direction has norm twelve and is not among them, and one array per generator carries one boson: six leptoquarks at $32v^2$ and nine massless.
5. The mass comes from $\Xi_0=vD$ with $D=\operatorname{diag}(-3,1,1,1)$, giving $2v^2(\lambda_j-\lambda_k)^2$ and $32=2\times4^2$, and the arrays neither boost, nor identify the carrier with spacetime, nor fix the coupling.

## One-Sentence Version

Six halved multiplication arrays generate all fifteen $\mathfrak{su}(4)$ generators by halving, multiplying by $i$ and pairing, one array per plane and one boson per array, with the six $\mathfrak{so}(4)$ halves a subspace basis and the mass $32v^2$ on six planes and zero on nine.

## What This Simplification Omits

- The explicit numerical arrays ($\ell_a$, $r_a$, the nine $iN_{jk}$), the full pair table of half-sums and half-differences, the six-family property table, the twenty-nine-row checks table, and the summary, notation table and further reading.

Kept: the reading convention and the $L/R$ warning; the eight-to-six reduction; the word basis with its orthogonality; the deletion of $W_{tt}$ and the forced $i$; the pair resolution, the six relations with the $\epsilon$ convention and the rank statement; the normalisation with $|D|^2=12$; the block table with the boson assignment, both conventions and the nine-and-six spectrum; the mass formula with $32=2\times4^2$ and the nine-dimensional kernel; and all three "do not" statements.
