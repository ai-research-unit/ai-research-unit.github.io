# __The Symmetric Diagonal Frame of the Fifteen: Rank Three, and the Fourth Line the Eight Lacks (simplified)__

----> <a href="../articles_physics/the-symmetric-diagonal-frame-of-the-fifteen.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A symmetric diagonal frame of the fifteen exists — three traceless two-cell arrays $M_x$, $M_y$, $M_z$ permuted among themselves by the group $S_3$ (the six relabellings of the three spatial directions) — and the same construction cannot exist in $\mathfrak{su}(3)$, because the fourth, scalar line $\epsilon_t$ is what supplies the $-1$ that tracelessness needs.

$$
M_x=E_{xx}-E_{tt},\qquad M_y=E_{yy}-E_{tt},\qquad M_z=E_{zz}-E_{tt},
$$

and the trace direction is not one of them but their sum, $M_x+M_y+M_z=\operatorname{diag}(-3,1,1,1)=D$ — so above the restructuring the frame does not name the lepton line, and below it the lepton line appears as a sum.

Three qualifications belong up front: the object is a basis of the Cartan (the diagonal subalgebra), three of the fifteen generators, not a basis of the full algebra, which needs the twelve off-diagonal arrays as well; the permutation is spatial, the labels $x$, $y$, $z$ being the three vector units of the algebra, so $S_3$ here is a relabelling of three directions in space, not an internal symmetry, and it is not gauged and nothing is spontaneously broken by it; and the symmetry that is lost is a symmetry of the frame, not of the representation — the eight-dimensional adjoint of $\mathfrak{su}(3)$ is a perfectly good $S_3$-module, and what fails is the existence of a basis adapted to it.

**Model coupling normalization.** The primordial and left–right model couplings $g_4$, $g_L$ and $g_R$ are rationalized amplitude gauge couplings, with $\alpha_i=g_i^{2}/(4\pi)$ (the same convention as QCD's $\alpha_s=g_s^{2}/(4\pi)$). They are distinct from the corpus unrationalized electromagnetic charge symbols $e,g,g_{\mathrm Y}$ and therefore do not take the hat used in the Standard Model amplitude conversion; every mass display using $g_4$, $g_L$ or $g_R$ is already in this model amplitude normalization.

## The Load-Bearing Ideas

### 1. The symmetric triple

$$
M_x=\operatorname{diag}(-1,1,0,0),\qquad M_y=\operatorname{diag}(-1,0,1,0),\qquad M_z=\operatorname{diag}(-1,0,0,1),
$$

in the order $(t,x,y,z)$. Each is traceless, and each is anti-Hermitian after multiplication by $i$, so

$$
G_j=iM_j,\qquad j=x,y,z,\qquad \operatorname{tr}\bigl(G_j^{\dagger}G_j\bigr)=2,
$$

lies in $\mathfrak{su}(4)$. The set is closed under the six permutations of the three vector labels — a transposition exchanges the corresponding two arrays and fixes the third, so every image of every element is again an element, verified by conjugation with all six permutation matrices — and the three are independent: the matrix of rows is unit lower triangular, so its rank is $3$, verified exactly.

$$
\operatorname{tr}\bigl(M_jM_k\bigr)=2\delta_{jk}+\bigl(1-\delta_{jk}\bigr),
$$

that is $2$ on the diagonal and $1$ off it: the three directions are at $60^\circ$ to each other, all of the same length — and that obliqueness is the one cost of the frame. The sum is the trace direction, $M_x+M_y+M_z=D=\operatorname{diag}(-3,1,1,1)$ with $|D|^2=12$, verified exactly, the coefficient being $+1$ and not $-\tfrac13$: the sum of the frame is the vacuum direction itself, written with the same integers as the twelve arrays.

### 2. What makes the triple traceless

Look at one element, $M_x=\operatorname{diag}(-1,1,0,0)$: its three spatial entries are $+1$, $0$, $0$, and the entry on $\epsilon_t$ is $-1$ — nothing in the spatial block forces the total to vanish, and the $-1$ on the fourth line does.

The mechanism is easiest to see by removing the fourth line: in $\mathfrak{su}(3)$ the analogous object is the democratic triple $\operatorname{diag}(1,1,-2)$, $\operatorname{diag}(1,-2,1)$, $\operatorname{diag}(-2,1,1)$, which is permuted by $S_3$ and traceless with equal lengths, but sums to zero — so the three are dependent with a two-dimensional span, verified: the rank is $2$, and a spanning set of this shape exists while a basis does not.

Generally, let $v=(v_t,\alpha,\beta,\beta)$ be a traceless diagonal in the fifteen, with the odd entry $\alpha$ on one vector line and $\beta$ on the other two: its orbit under $S_3$ has size three, since its stabiliser is the transposition of the two equal lines of order two, and

$$
\langle v_x,v_y\rangle=v_t^2+2\alpha\beta+\beta^2,
$$

while tracelessness gives $\alpha+v_t+2\beta=0$, so substituting,

$$
v_t^2-2\beta v_t-3\beta^2=(v_t-3\beta)(v_t+\beta)=0 .
$$

So a size-three orbit is orthogonal exactly in two families, $v_t=-\beta$ and $v_t=3\beta$; delete the fourth line as in $\mathfrak{su}(3)$ and $v_t$ has nowhere to live, the constraint becoming $\alpha+2\beta=0$, the sum of the orbit vanishing and the rank dropping to $2$ — the fourth line is not a decoration, it is what makes the symmetric triple a basis.

### 3. The orthogonal sibling

With $v_t=-\beta$ and $\beta=1$,

$$
A_x=(-1,-1,1,1),\qquad A_y=(-1,1,-1,1),\qquad A_z=(-1,1,1,-1),
$$

the three spatial words $W_{jj}=\mathbb{1}-2E_{tt}-2E_{jj}$; with $v_t=3\beta$ and $\beta=1$, $(3,-5,1,1)$, $(3,1,-5,1)$, $(3,1,1,-5)$, whose sum is $-3D$ and whose elements have norm $36$. Both are orthogonal, $4\,\mathbb{1}$ and $36\,\mathbb{1}$, so the symmetric triple comes in two shapes, and only the first has unit entries and a sum equal to $D$ with coefficient $+1$, verified:

$$
\operatorname{tr}\bigl(A_jA_k\bigr)=4\delta_{jk},\qquad \sum_jA_j=D,\qquad |A_j|^2=4 .
$$

The two frames are integer images of one another, $A_j=\sum_kM_k-2M_j$ — that is, $A$ is obtained from $M$ by the integer matrix $J-2\mathbb{1}$, invertible with eigenvalue $-1$ on the sum direction and $+1$ on the other two, verified for all three $j$.

| frame | elements | norm² | Gram | sum | $\operatorname{tr}(t_at_b)$ |
| --- | --- | --- | --- | --- | --- |
| $M$ | $E_{jj}-E_{tt}$ | $2$ | $2\,\mathbb{1}$ with $1$ off | $D$ | $\tfrac12\delta_{jk}+\tfrac14(1-\delta_{jk})$ |
| $A$ | $W_{jj}$ | $4$ | $4\,\mathbb{1}$ | $D$ | $\tfrac12\delta_{jk}$ |

The frame adopted for the fifteen is $M$, because its arrays have the same width and norm as the twelve off-diagonal arrays — two cells, unit entries, norm $2$ — and the orthogonal form is $A$, related by the integer matrix above and the form in which the trace form is diagonal.

### 4. The eight

No basis of the eight generators of $\mathfrak{su}(3)$ can be permuted by $S_3$ acting on the three lines. First form, by characters: the trace of a permutation matrix counts the lines it fixes — $3$ for the identity, $0$ for a three-cycle, $1$ for a transposition on three lines, and on four lines with $\epsilon_t$ fixed the same three values rise by one to $4$, $1$, $2$; on the adjoint of $\mathfrak{su}(n)$ the character is $|\operatorname{tr}g|^2-1$.

| group | identity | three-cycle | transposition |
| --- | --- | --- | --- |
| $S_3$ on $\mathfrak{su}(3)$, three lines | $\lvert3\rvert^2-1=8$ | $\lvert0\rvert^2-1=-1$ | $\lvert1\rvert^2-1=0$ |
| $S_3$ on $\mathfrak{su}(4)$, $t$ fixed | $\lvert4\rvert^2-1=15$ | $\lvert1\rvert^2-1=0$ | $\lvert2\rvert^2-1=3$ |

With the three irreducible representations of $S_3$ of dimensions $1$, $1$, $2$ and characters $(1,1,1)$, $(1,1,-1)$, $(2,-1,0)$, the multiplicities solve $a+b+2c=8$, $a+b-c=-1$, $a-b=0$, giving $(a,b,c)=(1,1,3)$ and $\mathbf{8}=\mathbf{1}\oplus\mathbf{1}'\oplus3\cdot\mathbf{2}$; and $a+b+2c=15$, $a+b-c=0$, $a-b=3$, giving $(a,b,c)=(4,1,5)$ and $\mathbf{15}=4\cdot\mathbf{1}\oplus\mathbf{1}'\oplus5\cdot\mathbf{2}$.

Now suppose a set of eight elements of $\mathfrak{su}(3)$ is permuted by $S_3$: it spans a permutation module whose trivial multiplicity equals the number of orbits — that multiplicity is $1$, so there is exactly one orbit, of size $8$ — but $S_3$ has orbits of size $1$, $2$, $3$ and $6$ only, a contradiction. The fifteen is unaffected because its trivial multiplicity is $4$, so at most four orbits are allowed, and $6+3+3+3=15$ is exactly achievable, one six-element orbit and three three-element orbits, the module arithmetic checking since a six-element orbit spans $\mathbf{1}\oplus\mathbf{1}'\oplus2\cdot\mathbf{2}$ and a three-element orbit spans $\mathbf{1}\oplus\mathbf{2}$.

Second form, by the diagonal alone: the $\mathfrak{su}(3)$ Cartan has dimension $2$, and a symmetric basis would be a single orbit of size two, hence a stabiliser of order three, hence a vector invariant under the three-cycle, hence three equal entries, hence zero by tracelessness — no such pair exists.

| representative | orbit size | stabiliser | rank |
| --- | --- | --- | --- |
| $(1,1,-2)$ | $3$ | transposition | $2$ |
| $(1,-1,0)$ | $6$ | trivial | $2$ |
| $(1,2,-3)$ | $6$ | trivial | $2$ |

So a stable set either spans the Cartan with three elements or more, never with two: the eight cannot carry a symmetric diagonal frame because the traceless condition has already spent one dimension, while in $\mathfrak{su}(4)$ the Cartan has dimension three, the fourth line supplies the $-1$ tracelessness needs, and the symmetric triple fits. The invariant subspace makes the same point without orbits: the commutant of $S_3$ in $M_3$ is $\operatorname{span}\{\mathbb{1},J\}$ of dimension two, so tracelessness leaves one invariant direction, whereas in $M_4$ with $t$ fixed the commutant has dimension five and the fifteen carry four, verified by solving the commutation conditions exactly.

### 5. What is broken and what is not

The adjoint representation is not broken by the permutation: $\mathbf{8}=\mathbf{1}\oplus\mathbf{1}'\oplus3\cdot\mathbf{2}$ is a decomposition into genuine submodules, and the relabelling of lines is a symmetry of the algebra throughout — nothing forbids it and nothing removes it.

The frame is what changes, in two steps: above $M_{\mathrm{VR}}$ the frame is $M$, symmetric in $x,y,z$, and the permutation acts on it without a fixed element, no member naming the lepton line; below $M_{\mathrm{VR}}$ the vacuum is the direction $D$, which lies on the invariant line and is fixed by the whole permutation, and the frame adapted to the broken phase is $\{D,T_{c,3},T_{c,8}\}$, symmetric only under the transposition of two spatial lines, that is under $S_2$ — so the passage from $S_3$ to $S_2$ is the frame's motion, and it is the content of the breaking in the diagonal sector.

No Goldstone boson follows: $S_3$ is not gauged, so its loss removes no continuous symmetry and produces no massless mode — the eleven massless generators of the broken phase come from $\operatorname{ad}(D)$ and its kernel, not from this discussion. And the eight cannot repeat the construction because a symmetric frame needs one line outside the permutation, and $\mathfrak{su}(3)$ has no fourth line: the symmetric frame is a property of the four-line theory and not of its three-spatial part.

### 6. The twelve and their recombination

The diagonal triple is symmetric with no recombination; the twelve off-diagonal arrays are not, and the reason is a sign. Writing $A_{bc}=E_{bc}-E_{cb}$ for a pair of indices, under the transposition of $b$ and $c$ it maps to $-A_{bc}$ — verified by conjugation, $\text{swap}(x,y):A_{xy}\mapsto-A_{xy}$ — and a set containing both $A_{xy}$ and $-A_{xy}$ is dependent over $\mathbb{R}$, so no real array can sit in a permuted set of twelve.

Over $\mathbb{C}$ the repair costs nothing: the pair $X=(1+i)E_{bc}-(1-i)E_{cb}$ and $-Y=-(1-i)E_{bc}+(1+i)E_{cb}$ is stable, with $X\mapsto-Y$ and $-Y\mapsto X$ under the transposition, both anti-Hermitian, traceless and independent, verified. So a fully symmetric fifteen exists, but its off-diagonal part is the twelve recombined in complex pairs, not the twelve as printed — the diagonal part needs nothing of the kind, and that asymmetry between the two parts is worth remembering when the frame is used.

## The Normalisation

The corpus fixes the generators by $t_a=iG_a/\sqrt{2n_a}$ with $n_a=\operatorname{tr}(G_a^{\dagger}G_a)$, so that the kinetic term is canonical, which requires $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ and therefore the $G_a$ to be mutually orthogonal. The twelve off-diagonal arrays have $n_a=2$ and are orthogonal; the frame has $n_j=2$ as well, so all fifteen printed arrays share one norm and all fifteen are anti-Hermitian, and the canonical generators $t^{(M)}_j=iG_j/2=-\tfrac12M_j$ satisfy $\operatorname{tr}(t^{(M)}_jt^{(M)}_j)=\tfrac12$ — but the three are not orthogonal,

$$
\operatorname{tr}\bigl(t^{(M)}_jt^{(M)}_k\bigr)=\tfrac12\delta_{jk}+\tfrac14\bigl(1-\delta_{jk}\bigr),
$$

so the kinetic term is not diagonal in the frame and one rotation is needed, the integer rotation to the orthogonal sibling: $A_j=\sum_kM_k-2M_j$, $t^{(A)}_j=i(iA_j)/\sqrt{8}=-A_j/\sqrt{8}$, $\operatorname{tr}(t^{(A)}_jt^{(A)}_k)=\tfrac12\delta_{jk}$. With the orthogonal form the three diagonal generators have $n_a=4$ and the twelve have $n_a=2$, so the rescaling of the structure constants $F_{cab}=\sqrt{n_c/2n_an_b}\,f_{cab}$ is not uniform across the fifteen.

The trace direction is a combination whose coefficient is not one: because $D=\sum_jM_j$ and $|D|^2=12$, the canonical generator of the vacuum direction is $t_{15}=i(iD)/\sqrt{24}=-D/\sqrt{24}$ with $\operatorname{tr}(t_{15}t_{15})=\tfrac12$, and in the two frame sets it reads

$$
t_{15}=\frac{1}{\sqrt6}\sum_jt^{(M)}_j=\frac{1}{\sqrt3}\sum_jt^{(A)}_j .
$$

The coefficients differ because the two sets are normalised differently, and both give $\operatorname{tr}(t_{15}t_{15})=\tfrac12$: $\bigl|-\tfrac12D\bigr|^2=3$ and $\bigl|-D/\sqrt{8}\bigr|^2=\tfrac32$ — a sum of three of the fifteen is not one of the fifteen, and this is the only coefficient in the normalisation that is a sum's rather than a single array's. Every statement about $D$ survives unchanged, because those statements concern $\operatorname{ad}(D)$ and not the frame: $|D|^2=12$, the eigenvalues $0$ nine times and $\pm4i$ three times each, $32v^2=2(1-(-3))^2v^2$ and $M_X^2=16g_4^2v_C^2$ — the frame is bookkeeping, the direction is physics.

## Five-Sentence Summary

1. Three traceless arrays $E_{jj}-E_{tt}$ are permuted by the spatial $S_3$, span a rank-three Cartan and sum to the vacuum direction $D$ with coefficient $+1$.
2. The fourth line is what makes them traceless and independent: without it the democratic triple in $\mathfrak{su}(3)$ sums to zero and has rank two.
3. The symmetric triple has an orthogonal sibling $A_j=\sum_kM_k-2M_j$ with Gram $4\,\mathbb{1}$, and the two are integer images of one another.
4. The eight of $\mathfrak{su}(3)$ cannot carry such a frame, by characters its trivial multiplicity is one and by the diagonal its stable sets all have rank two.
5. Only the frame moves, from $S_3$ symmetry above $M_{\mathrm{VR}}$ to $S_2$ below it, with no Goldstone and no change to any statement about $\operatorname{ad}(D)$.

## One-Sentence Version

A symmetric triple of diagonal generators exists in the fifteen because a fourth line supplies the $-1$ tracelessness requires, its sum is the vacuum direction, and the eight of $\mathfrak{su}(3)$ cannot imitate it because it has no fourth line.

## What This Simplification Omits

- The checks table of fourteen recomputed statements, the summary, the notation table and further reading; the introduction's four-line indexing setup.

Kept: the defining displays; the three up-front qualifications; the closure, independence, Gram and sum with $|D|^2=12$; the fourth-line mechanism and the $\mathfrak{su}(3)$ democratic triple with rank $2$; the general orbit factorisation $(v_t-3\beta)(v_t+\beta)=0$; both sibling families with norms $4$ and $36$ and sum $-3D$; the two-frame table; the character table with $|\operatorname{tr}g|^2-1$; both multiplicity systems with $(1,1,3)$ and $(4,1,5)$; the orbit-size contradiction; the six-plus-three-plus-three arithmetic; the diagonal-alone form and its rank table; the commutant dimensions $1$ and $4$; the not-broken-adjoint statement; the $S_3$-to-$S_2$ frame motion with $\{D,T_{c,3},T_{c,8}\}$; the no-Goldstone remark; the sign obstruction on the twelve with its complex repair $X$, $-Y$; the $iG_a/\sqrt{2n_a}$ normalisation with both Grams; the $F_{cab}$ rescaling; and $t_{15}$ in both frames with $\sqrt6$ and $\sqrt3$.
