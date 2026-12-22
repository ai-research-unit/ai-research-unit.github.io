# __The Three Lines in $\mathrm{SU}(3)$: A Coordinate Label on the Eight, Not a Charge (simplified)__

----> <a href="../articles_physics/the-three-lines-in-su3-a-coordinate-label-on-the-eight-not-a-charge.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Below $M_{\mathrm{VR}}$ the labels $r\bar g$ on the eight gluons are still coordinates — now coordinates of a group that is made local — and eight is $3^2-1$ with rank two, the ninth triplet–antitriplet slot being not a missing gluon but the $B-L$ vector the model already contains.

What the article does not establish: that the strong group exists above $M_{\mathrm{VR}}$ — it does not — nor that the group is derived, the residual being $\mathrm{SU}(3)$ given the quartet, with $N_c=4-1=3$. Above $M_{\mathrm{VR}}$ there are fifteen coordinates and no group to be charged under; below it there are eight coordinates and a group; the coordinates did not change their nature, what changed is that there is now something for them to be coordinates of.

## The Load-Bearing Ideas

### 1. The group is $\mathrm{SU}(3)$, and the rank says so

$$
\mathrm{SU}(3)_c=\mathrm{Stab}_{\mathrm{SU}(4)}(e_t),\qquad \dim_{\mathbb{R}}\mathfrak{su}(3)=8,\qquad \operatorname{rank}\mathfrak{su}(3)=2.
$$

The strong group is never broken: the vacuum is $D=\operatorname{diag}(-3,1,1,1)$ in the $(\ell,r,g,b)$ order, and on the spatial block it is a multiple of the identity, so $[D,X]=0$ for every $X$ of the block. That one line is why the eight are exactly massless below $M_{\mathrm{VR}}$ and not merely light: the mass form $M^2_{XY}=\operatorname{tr}([X,D]^{\dagger}[Y,D])$ vanishes on all eight, and the vanishing is a symmetry statement rather than a numerical accident.

And it is why the residual is $\mathrm{SU}(3)$ and not $\mathrm{SO}(3)$: the rank is the number of independent diagonal generators, and the candidates differ — $\mathrm{SU}(3)_c$ has dimension $8$, rank $2$, two diagonal bosons; $\mathrm{SO}(3)\cong\mathrm{SU}(2)/\mathbb{Z}_2$ has dimension $3$, rank $1$, one. A rank-one residual gives one diagonal boson, and the strong group has two; a group that gave one would be an $\mathrm{SU}(2)$ in disguise, the shape the weak sector takes. The check is arithmetic and needs no groups named: the spatial block is $3\times3$, so it has three diagonal cells, one combination is removed, and two remain.

### 2. The nine slots and the eight

$$
\mathbf{3}\otimes\bar{\mathbf{3}}=\mathbf{8}\oplus\mathbf{1},\qquad 8+1=9,
$$

nine slots, eight gluons, and the ninth is the singlet:

| slot | where it sits | in the octet |
| --- | --- | --- |
| $r\bar g$, $r\bar b$, $g\bar r$, $g\bar b$, $b\bar r$, $b\bar g$ | the six off-diagonal cells | yes |
| $r\bar r$, $g\bar g$, $b\bar b$ | the three diagonal cells | two combinations yes, the third no |
| the trace $r\bar r+g\bar g+b\bar b$ | the sum of the three | no, this is the singlet |

The six off-diagonal slots are four independent generators plus their reverses — six directions, three planes, two amplitudes per plane — and the three diagonal slots are three directions, of which the trace is not a generator of $\mathrm{SU}(3)$, because $\mathfrak{su}(3)$ is traceless. So the diagonal carries two gluons and not three, and the reason is not a choice of basis: the removed direction is the one the $S$ in $\mathrm{SU}$ removes; a reader who rotates the three spatial lines freely moves the two gluons among the diagonal cells and does not produce a third.

$$
\underbrace{6}_{\text{off-diagonal}}+\underbrace{2}_{\text{diagonal}}=8=\underbrace{3^2-1}_{\dim\mathfrak{su}(3)}.
$$

### 3. The two diagonal gluons, and why the pair is not canonical

The invariant statement comes first, because it can be checked without choosing a pair: a general element of the Cartan is $a\,iD+b\,d_2+\,d_3$, and its entry on the lepton line is

$$
\bigl(a\,iD+b\,d_2+\,d_3\bigr)_{\ell\ell}=-3ia+0+0,
$$

which vanishes if and only if $a=0$. So the Cartan directions that lie inside the spatial block are exactly the span of $d_2$ and $d_3$, and that span is two-dimensional — that, and not any choice of pair, is what "two of the three diagonals stay inside the octet" means; the third direction is the only one that touches the lepton line, and it leaves.

The arrays, from the diagonal words $\ell_jr_j$, each a signed permutation with eigenvalue $-1$ on the $\{t,j\}$ block:

$$
W_{xx}=\operatorname{diag}(-1,-1,1,1),\quad W_{yy}=\operatorname{diag}(-1,1,-1,1),\quad W_{zz}=\operatorname{diag}(-1,1,1,-1),
$$

whose sum is the vacuum direction, $W_{xx}+W_{yy}+W_{zz}=\operatorname{diag}(-3,1,1,1)=D$ — which is why $iD$ is traceless and why the sum is taken rather than the differences — while the two differences give

$$
d_2=\tfrac{i}{2}\bigl(W_{yy}-W_{xx}\bigr)=\operatorname{diag}(0,i,-i,0),\qquad d_3=\tfrac{i}{2}\bigl(W_{zz}-W_{yy}\bigr)=\operatorname{diag}(0,0,i,-i).
$$

Against Gell-Mann the comparison is exact and corrects three natural guesses:

$$
d_2=i\lambda_{\mathrm{emb},3},\qquad d_3=i\Bigl(-\tfrac12\lambda_{\mathrm{emb},3}+\tfrac{\sqrt3}{2}\lambda_{\mathrm{emb},8}\Bigr),
$$

with $\lambda_{\mathrm{emb},3}=\operatorname{diag}(0,1,-1,0)$ and $\lambda_{\mathrm{emb},8}=\tfrac{1}{\sqrt3}\operatorname{diag}(0,1,1,-2)$. The factor $i$ is a convention, not a rescaling, the corpus's generators being anti-Hermitian and Gell-Mann's Hermitian; the individual norms agree, $\operatorname{tr}(d_a^{\dagger}d_a)=2$ and $\operatorname{tr}(\lambda_a\lambda_b)=2\delta_{ab}$, so $d_2$ is literally $i\lambda_{\mathrm{emb},3}$ with no normalisation difference; and the change of basis is not orthogonal, $d_3$ being a unit-coefficient combination of the two with $\operatorname{tr}(d_2^{\dagger}d_3)=-1$, so the corpus's pair is a sheared basis of the same plane.

The Gram, in the pairing $-\operatorname{tr}(XY)$ on anti-Hermitian arrays:

$$
G=\begin{pmatrix}\operatorname{tr}(d_2^{\dagger}d_2)&\operatorname{tr}(d_2^{\dagger}d_3)\\[2pt]\operatorname{tr}(d_3^{\dagger}d_2)&\operatorname{tr}(d_3^{\dagger}d_3)\end{pmatrix}=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
$$

with $\det G=3$ and eigenvalues $1$ and $3$ — positive definite, so the pair is a genuine basis; not diagonal, so it is not an orthogonal one. Hence the corpus's sentence that $\operatorname{tr}(d_2d_3)=+1$ is the array form of the statement that a line basis is a choice and the algebra is not, and an orthogonal pair is one free rotation away, the result being $(\lambda_3,\lambda_8)$ up to signs and order; nothing computed from the octet depends on which pair a calculation starts from. The pair is a by-product of the chain order $x\to y\to z$: chain it $z\to y\to x$ and another non-orthogonal pair spans the same plane. In the declared frame the same plane has a natural pair, the differences $M_x-M_y$ and $M_y-M_z$ of $M_j=E_{jj}-E_{tt}$, orthogonal but not normalised, $\operatorname{tr}((M_x-M_y)^2)=6$.

The asymmetry worth naming: $d_2$ is exactly $i\lambda_{\mathrm{emb},3}$ because the chain starts at the $x$–$y$ difference, which *is* Gell-Mann's third generator, while $d_3$ is where the shear enters, since it takes the difference of the next pair rather than the trace-orthogonal complement — a reader who checks only $d_2$ will conclude the conventions agree, and will be right about that entry and wrong about the pair. What is canonical is the two-dimensional space of diagonal generators that act only on the spatial block; above $M_{\mathrm{VR}}$ the question "which pair?" does not arise, because the construction never consults a Cartan basis, while below it the split into octet and singlet forces a choice — the choice is free, the split is not.

### 4. The ninth slot is the $B-L$ vector, and that is why the grid closes

Take the spatial-block identity and complete it tracelessly in four dimensions: $\operatorname{diag}(0,1,1,1)$, zero on the lepton line and one on each spatial line, has trace three and so is not a generator of $\mathfrak{su}(4)$; subtract a quarter of the $4\times4$ identity:

$$
\operatorname{diag}(0,1,1,1)-\tfrac34\mathbb{1}=\bigl(-\tfrac34,\tfrac14,\tfrac14,\tfrac14\bigr)=\tfrac14\operatorname{diag}(-3,1,1,1)=\tfrac14D.
$$

So the ninth slot, made traceless, is the corner: the spatial-block trace and the $B-L$ direction are one direction once the four-dimensional trace is removed, and that identification is why the grid holds fifteen generators and not sixteen.

The singlet is not an absent gluon but a different particle: it is abelian with no self-coupling against the eight's non-abelian self-coupling, it has its own coupling that mixes downstream, and it is massless until a second vacuum mixes it. It is a connection of the unbroken strong group in the same sense the eight are, but it is not a gluon, because a gluon is a boson of the non-abelian factor — calling it a ninth gluon would be the same error as calling the photon a fourth weak boson. The exclusion is $\dim\mathfrak{su}(3)=8$ rather than $9$; the model happens to possess a ninth vector, and that vector is not in the adjoint; a theory with a $\mathrm{U}(3)$ symmetry group would have nine and be a different theory with a different spectrum.

### 5. The labels are coordinates here too

The connection is still $A_{\imath}=\sum_a\varepsilon_aA_{a,\imath}t_a$, the index is still a coordinate, and a local transformation still rotates the components:

$$
A_{\imath}\longmapsto UA_{\imath} U^{\dagger}+\tfrac{i}{g_3}U\partial_{\imath} U^{\dagger},\qquad \sum_aA_{a,\imath}\longmapsto\sum_bR_{ab}A_{b,\imath}+\text{inhomogeneous},
$$

so a field carrying $r\bar g$ in one representative carries a combination of all eight in another; the label is a coordinate on the adjoint, and a coordinate that a symmetry rotates away is not a property of a particle. What changed at $M_{\mathrm{VR}}$ is not the status of the label but the status of the group: the map became a map of something.

The invariants are the measurable part, each computed from dimension and rank with no reference to a letter:

$$
C_F=\frac{N^2-1}{2N}=\frac43,\qquad C_A=N=3,\qquad T_R=\tfrac12,
$$

structural, following from $N=3$ alone; what no experiment can decide is whether the third line is called blue, because a relabelling of the three lines is an automorphism of the description and not a change in the world. The four facts, checkable without naming a letter, are $G=\mathrm{SU}(3)_c$, $\dim_{\mathbb{R}}\mathfrak{g}=8$, $\operatorname{rank}\mathfrak{g}=2$, and the singlet excluded; what is chosen is everything a relabelling can move — the letters, the label of a given slot, which two combinations are $\lambda_3$ and $\lambda_8$, which diagonal slot is called missing, and the sheared pair against the orthogonal one.

### 6. The rank ledger: $3=3$

"The rank drops from three to two" is false of the algebra:

$$
\operatorname{rank}\mathfrak{su}(4)=3,\qquad \operatorname{rank}\mathfrak{u}(3)=3.
$$

The rank is unchanged at this breaking and no direction moves between factors: all three diagonal directions commute with the vacuum $D$, so all three survive, and the torus below the restructuring is the same maximal torus as above it; rank is monotone downwards inside an algebra and here is simply conserved. The kernel is one algebra, $\mathfrak{u}(3)$ — nine directions, the ones that do not move $e_t$ — and the phrase "the octet plus an abelian direction" partitions it by the frame, not by a movement of Cartan directions. The ledger must close at three: a breaking that removed a diagonal direction and added nothing would leave a rank-two algebra with a rank-three's worth of Cartan directions; the corner is where the third direction goes, the same statement read on the ranks instead of the cells.

And the masses separate: the eight have mass $0$, exact, because $[D,X]=0$ on the spatial block, while the sextet has mass $32v^2$ since $D$ differs across the lepton line.

## Five-Sentence Summary

1. The residual is $\mathrm{Stab}_{\mathrm{SU}(4)}(e_t)$, of dimension $8$ and rank $2$, and it is never broken since $D$ is a multiple of the identity on the spatial block, so all eight are exactly massless.
2. Rank two, not rank one, is what makes it $\mathrm{SU}(3)$ and not $\mathrm{SO}(3)$, and the arithmetic confirms it: a $3\times3$ block has three diagonal cells, one combination is removed by tracelessness, and two remain.
3. The tensor product $\mathbf{3}\otimes\bar{\mathbf{3}}=\mathbf{8}\oplus\mathbf{1}$ gives nine slots of which eight are gluons, six off-diagonal plus two diagonal.
4. The two diagonal gluons are not a canonical pair: what is invariant is the two-dimensional space with zero lepton-line entry, and the printed pair $d_2,d_3$ is a sheared basis with $\operatorname{tr}(d_2^{\dagger}d_3)=-1$, Gram determinant $3$ and eigenvalues $1,3$.
5. The ninth slot, made traceless, is $\tfrac14D$, the $B-L$ vector — a different particle, not a gluon — the labels remain coordinates while the dimension, rank, singlet exclusion and Casimirs $4/3$, $3$, $\tfrac12$ are what survives, and the rank ledger closes at $3=3$.

## One-Sentence Version

Below $M_{\mathrm{VR}}$ the eight gluons are the octet of $\mathrm{SU}(3)_c$ of dimension $8$ and rank $2$ with the singlet slot occupied by the $B-L$ corner, and the line labels coordinatise that structure without naming any property of a particle.

## What This Simplification Omits

- The summary, the notation table, further reading and the companion-article cross-references; the checks table in full; the detailed discussion of what is less certain below $M_{\mathrm{VR}}$ as a separate section and the status tables; and the elaboration on Gell-Mann comparison beyond the three corrections.

Kept: the claim and the does-not-establish paragraph with $N_c=4-1=3$ and the fifteen/eight contrast; the stabiliser display with dimension $8$ and rank $2$; $D=\operatorname{diag}(-3,1,1,1)$ and $[D,X]=0$ with the mass form and the exact-masslessness point; the $\mathrm{SU}(3)$ versus $\mathrm{SO}(3)$ rank comparison with dimensions $8$, $3$; the $3\times3$ diagonal count; the tensor-product display and the nine-slot table; the off-diagonal/diagonal reading and the $S$-removal; the $6+2=8=3^2-1$ display; the lepton-entry display and $a=0$; the three diagonal words with their sum $D$ and the two differences $d_2$, $d_3$; the Gell-Mann comparison display with both embeddings; the three corrections including $\operatorname{tr}(d_a^{\dagger}d_a)=2$ and $\operatorname{tr}(d_2^{\dagger}d_3)=-1$; the Gram display with $\det3$ and eigenvalues $1,3$; the quoted sentence on $\operatorname{tr}(d_2d_3)=+1$; the sheared-basis and rotation-freedom points; the chain-order remark and the $z\to y\to x$ alternative; the $M_j$ differences with $\operatorname{tr}((M_x-M_y)^2)=6$; the $d_2$-versus-$d_3$ asymmetry; the canonical-space statement and the free-choice/forced-split distinction; the ninth-slot subtraction display; the three singlet properties; the ninth-gluon error and the $\mathrm{U}(3)$ alternative; the connection and transformation displays; the coordinate argument; the Casimir display with $4/3$, $3$, $\tfrac12$; the four-fact box in prose and the chosen list; the rank displays with $\operatorname{rank}\mathfrak{su}(4)=3$; the kernel $\mathfrak{u}(3)$ and nine directions; the ledger-closing argument; and the masses $0$ versus $32v^2$.
