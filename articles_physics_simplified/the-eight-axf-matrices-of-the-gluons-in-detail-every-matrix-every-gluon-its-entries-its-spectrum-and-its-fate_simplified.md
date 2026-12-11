# __The Eight AXF Matrices of the Gluons in Detail: Every Matrix, Every Gluon, Its Entries, Its Spectrum and Its Fate (simplified)__

----> <a href="../articles_physics/the-eight-axf-matrices-of-the-gluons-in-detail-every-matrix-every-gluon-its-entries-its-spectrum-and-its-fate.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The eight gluon arrays are the spatial block's six planes and two of its three diagonal directions — $9-1=8$ on a $3\times3$ block exactly as $16-1=15$ on a $4\times4$ quartet — every one anti-Hermitian, traceless, of spectrum $0,0,\pm i$ and mass zero, closing under the bracket, and each sitting at an address that is a pair of rows and not a property.

What the article does not claim: the eight are directions of $\mathfrak{su}(4)$ at every scale. Above $M_{\mathrm{VR}}$ no $\mathrm{SU}(3)$ is a factor, so the eight are eight directions and there is no group for them to be the adjoint of; below $M_{\mathrm{VR}}$ the first breaking leaves the block's eight directions as the connections of a real factor, and *gluon* is a fair name there. Nothing here derives that factor and nothing here builds a three-dimensional module for it.

The frame, unaltered: the quartet is ordered $(t,x,y,z)$, $E_{jk}$ is the matrix unit in that order, the multiplication is $\vec e_x\vec e_y=\vec e_z$ cyclically, and the arrays are

$$
A_{jk}=E_{jk}-E_{kj},\qquad iS_{jk}=i\bigl(E_{jk}+E_{kj}\bigr),\qquad d_{2}=i\bigl(E_{xx}-E_{yy}\bigr),\qquad d_{3}=i\bigl(E_{yy}-E_{zz}\bigr).
$$

## The Load-Bearing Ideas

### 1. The eight, indexed

| gluon | what it does to the three lines | array | cells | spectrum | $m^2$ above $M_{\mathrm{VR}}$ |
| --- | --- | --- | --- | --- | --- |
| $g_1$ | real turn of the red–green plane | $A_{xy}$ | $(x,y)$, $(y,x)$ | $0,0,\pm i$ | $0$ |
| $g_2$ | complex turn of the red–green plane | $iS_{xy}$ | $(x,y)$, $(y,x)$ | $0,0,\pm i$ | $0$ |
| $g_3$ | red against green by opposite phases | $d_2=i(E_{xx}-E_{yy})$ | $(x,x)$, $(y,y)$ | $0,0,\pm i$ | $0$ |
| $g_4$ | real turn of the red–blue plane | $A_{xz}$ | $(x,z)$, $(z,x)$ | $0,0,\pm i$ | $0$ |
| $g_5$ | complex turn of the red–blue plane | $iS_{xz}$ | $(x,z)$, $(z,x)$ | $0,0,\pm i$ | $0$ |
| $g_6$ | real turn of the green–blue plane | $A_{yz}$ | $(y,z)$, $(z,y)$ | $0,0,\pm i$ | $0$ |
| $g_7$ | complex turn of the green–blue plane | $iS_{yz}$ | $(y,z)$, $(z,y)$ | $0,0,\pm i$ | $0$ |
| $g_8$ | green against blue by opposite phases | $d_3=i(E_{yy}-E_{zz})$ | $(y,y)$, $(z,z)$ | $0,0,\pm i$ | $0$ |

One array per gluon, eight arrays, and the ledger is a bijection: six planes give twelve cells in six pairs and two diagonal directions give four cells in two differences.

The mass column is zero for a reason that does not use the vacuum: every one of the eight commutes with $D=\operatorname{diag}(-3,1,1,1)$, so $[D,g_a]=0$ and the mass form $v^2\operatorname{tr}\bigl(g_a^{\dagger}[D,[D,g_a]]\bigr)$ vanishes identically.

### 2. Entries, exponentials, and the lepton line

Each array carries entries only on its own cells — $+1$ and $-1$ for a real plane, $+i$ and $+i$ for a complex one, $+i$ and $-i$ for a diagonal difference — is anti-Hermitian as it stands, has trace zero and norm $2$.

The exponentials: $\exp(\theta A_{xy})\vec e_x=\cos\theta\,\vec e_x-\sin\theta\,\vec e_y$, with $e_t$ and $\vec e_z$ fixed, giving $(0,\,0.9211,\,-0.3894,\,0)$ at $\theta=0.4$ — real and orthogonal, so a rotation of the quartet and not a boost. For the complex partner, $\exp(\theta\,iS_{xy})\vec e_x=\cos\theta\,\vec e_x+i\sin\theta\,\vec e_y$, giving $(0,\,0.9211,\,0.3894i,\,0)$ at $\theta=0.4$ — unitary and not orthogonal, so it does not act on the real quartet. For the diagonal, $\exp(\theta d_3)=\operatorname{diag}(1,1,e^{i\theta},e^{-i\theta})$: two opposite phases at $\theta=0.4$ and two fixed lines. The star carries a plane to its mixed partner, $\star A_{xy}=+A_{tz}$, $\star A_{xz}=-A_{ty}$, $\star A_{yz}=+A_{tx}$ — three spatial planes and three mixed, paired.

All eight are supported on cells among $x,y,z$ and on no cell that touches $t$, so all eight annihilate $e_t$ and their rotors fix the lepton line at every angle: that is the $8+7$ partition of the fifteen — eight rotors that leave the lepton line where it is, and seven that do not.

### 3. The address, and why a plane is one field and not two

The plane's two cells are the two orientations of one pair of rows, and a real plane is antisymmetric, so the pair of oriented cells is one rotation and not two particles — the address is written $r\bar g$ on one cell and $g\bar r$ on the other, the two writings being the two signs of the same entry, which is the whole content of "a gluon carries a pair of indices": a pair, and not an ordered pair.

$g_2$ sits on the same cells as $g_1$ and is the second amplitude of the same address: the pair $\{g_1,g_2\}$ is one complex field, because the two arrays are conjugates under transpose-and-$i$, so the count of gluons is the count of addresses and not the count of cells.

The two Cartans: $g\bar g-b\bar b$ is a difference of two rows with the third left out, and with $g_3$ it gives the two independent phase directions of the block; the pair is a basis of the Cartan and not a pair of particles chosen from a list. $g_8$ commutes with the other seven — the abelianness of the torus — and the two Cartans exponentiate into a two-angle torus with no correction term,

$$
\exp(\beta d_2+\gamma d_3)=\operatorname{diag}\bigl(1,\,e^{i\beta},\,e^{i(\gamma-\beta)},\,e^{-i\gamma}\bigr),
$$

exact because commuting matrices compose additively in the exponent.

### 4. The eight close: the bracket table

That the eight are a Lie algebra is a computation, and it is three lines: the bracket is a matrix commutator, so it is automatically antisymmetric and satisfies Jacobi; what is not automatic is that it lands in the span, and it does — all $28$ brackets are combinations of the eight, and $27$ of the $28$ are nonzero.

$$
[g_1,g_2]=2g_3,\qquad [g_4,g_5]=2\bigl(g_3+g_8\bigr),\qquad [g_6,g_7]=2g_8,\qquad [g_3,g_8]=0.
$$

The first and third are the same statement on two planes; the second needs both Cartan directions, since a plane through red and blue closes on a difference of its own pair, a combination of the two printed Cartans and of no single one of them; and $[g_3,g_8]=0$ is the only vanishing bracket of the twenty-eight.

The printed basis is not the orthogonal one: $\operatorname{tr}(d_2d_3)=+1$ while every other pair has $\operatorname{tr}(g_a^{\dagger}g_b)=2\delta_{ab}$; rotating the two Cartan entries to an orthogonal pair makes the constants totally antisymmetric and changes no number of the physics — eigenvalues, masses, count and closure are invariant.

The vertices follow and are not independent: the field strength of the block is the commutator $G_{\imath\jmath}=\partial_{\imath}G_{\jmath}-\partial_{\jmath}G_{\imath}+g_s[G_{\imath},G_{\jmath}]$, so the three-gluon vertex carries one bracket and the four-gluon vertex two; an independent three- or four-gluon coupling would mean a field strength that is not a commutator.

### 5. The ninth cell is not a gluon

The block has nine cells, six planes in three pairs use twelve of them, and the diagonal has three cells for two generators; the count $9-1=8$ is the count $16-1=15$ one size down, and the deletion is the same deletion: the trace.

The block's identity is a real diagonal with $1$ on the three spatial cells and $0$ on the lepton cell, and it is not traceless in the quartet — its trace is $3$, not $0$ — so it is not a direction of $\mathfrak{su}(4)$; its traceless part is the corner:

$$
\operatorname{diag}(0,1,1,1)=\tfrac34\,\mathbb{1}+\tfrac14\,D,\qquad D=\operatorname{diag}(-3,1,1,1).
$$

So the ninth cell of the block is not a ninth gluon: read in the quartet it is the direction the vacuum is built from, and it is $B-L$ up to the factor of three; the trace of the block's identity is the count of spatial lines, the same $3$ that makes the corner entry $-3$.

A singlet vector of the block would weight the three spatial lines equally, and such a direction exists in $\mathfrak{u}(3)$ and not in $\mathfrak{su}(4)$, because in the quartet it always carries the lepton line with it — so the octet is eight and not nine for the same reason the fifteen are fifteen and not sixteen, and a ninth gluon is excluded by an arithmetic identity and not by a dynamical argument.

What the exclusion does not explain: why the strong residual is three lines rather than four or two — that is declaration (A), the lepton line being the temporal line; the arithmetic of eight is derived, the choice of three is declared.

### 6. The three letters, introduced last

The carrier's letters are an address and nothing more: $(t,x,y,z)\leftrightarrow(\ell,r,g,b)$, $E_{ij}\leftrightarrow i\bar j$ — $E_{ij}$ moves line $j$ into line $i$ and its label reads "line $i$ on line anti-$j$", columns being sources and rows targets, so the grid is the table of entries and the six planes are the three unordered pairs of spatial rows.

A letter is a coordinate of the table: sixteen cells with the trace removing one direction leaves fifteen, the spatial block's nine with the trace removing one leaves eight. The letters name rows and columns; they are not eigenvalues, not conserved numbers, not observables.

Three tests, and a charge fails all three: under relabelling, the sentence does not survive a permutation of $x,y,z$ — the letters do not, the count $8$ does; under a basis rotation, the label is not invariant under a local transformation, since $r\bar g$ rotates into combinations of other addresses and the eight rotate among themselves; and under degeneracy, nothing distinguishes one address above $M_{\mathrm{VR}}$, all eight being massless with no factor local there.

The octet's own numbers read off the tests: $8=3^2-1$ is the count that survives, the addresses do not, because a local transformation moves one address into another and only the dimension is invariant — the precise sense in which the word is a name for a basis and not a property, and why the strong sector's observable content is the group's dimension, its rank two, and the exclusion of the singlet.

The empirical ground: a colour is never observed in nature, and confinement, imported as standard physics, keeps every non-singlet state out of the asymptotic spectrum, so no measurement returns a colour — the measurements fix the count three and the dimension eight and nothing else. The word is kept in exactly three articles — this one, the fifteen-boson matrices article, and the conceptual conventions — and every other article says *the strong group*, *the triplet index*, *the spatial block* or *the count*.

### 7. The checks, and what they do not show

Sixteen checks, each a line of arithmetic: the count $6+2=8$ and the two subtractions; anti-Hermiticity $g_a^{\dagger}=-g_a$; tracelessness; the norm $\operatorname{tr}(g_a^{\dagger}g_b)=2\delta_{ab}$ except $\operatorname{tr}(d_2d_3)=+1$; the spectrum $0,0,\pm i$ for all eight, which is why the mass column is one value; $g_ae_t=0$ for all eight; $[g_a,D]=0$ for all eight; all $28$ brackets landing in the span with $27$ nonzero and $[g_3,g_8]=0$ the only zero; the three plane brackets; the exact torus; that $g_1,g_4,g_6$ are orthogonal exponentials and the other five unitary; the star pairing; the ninth-cell decomposition; three real turns, three complex turns, two phases — six rotations and two phases, not eight rotations; the six addresses in three pairs and two differences, none used twice and none missing; and the dimension count.

What the sixteen do not show: that a local $\mathrm{SU}(3)$ exists above $M_{\mathrm{VR}}$ — it does not; a three-dimensional module — the carrier's modules have even complex dimension; or confinement — that is imported. What they show is that the eight arrays are eight, that they close, that they are massless, and that each address is a pair of rows.

## Five-Sentence Summary

1. The eight are the spatial block's six planes and two of its three diagonals, $9-1=8$ as $16-1=15$, all anti-Hermitian, traceless, of norm $2$ and spectrum $0,0,\pm i$.
2. They are massless at every step because each commutes with $D=\operatorname{diag}(-3,1,1,1)$, so the mass form vanishes identically, and all eight annihilate $e_t$, giving the $8+7$ partition of the fifteen.
3. A real plane is one rotation and a plane's real and imaginary partners are one complex field, so the count is of addresses, not cells; the two Cartans commute and exponentiate into an exact two-angle torus.
4. The bracket computation closes all $28$ brackets with $27$ nonzero and $[g_3,g_8]=0$ the sole zero, with the three-gluon and four-gluon vertices following from the commutator rather than being independent.
5. The ninth cell is the corner, $\operatorname{diag}(0,1,1,1)=\tfrac34\mathbb{1}+\tfrac14D$, not a gluon; the letters are addresses that fail relabelling, basis rotation and degeneracy; and above $M_{\mathrm{VR}}$ no $\mathrm{SU}(3)$ factor exists.

## One-Sentence Version

The eight gluon arrays are the block's six planes and two Cartans, closing, massless and of spectrum $0,0,\pm i$, with the ninth cell being the corner rather than a gluon and the letters being coordinates rather than charges.

## What This Simplification Omits

- The section-by-section per-array catalogue (the individual entries, exponentials and fates of $g_2$ through $g_7$ in their own sections), the further reading, the place-of-the-word discussion, and the full sixteen-check enumeration with its prose.

Kept: the claim and the eight-way count with $9-1=8$ and $16-1=15$; the does-not-claim paragraph with $M_{\mathrm{VR}}$ and both scales; the frame display; the octet table with every array, cell pair, spectrum and zero mass; the bijection and cell count; the mass reason with $D=\operatorname{diag}(-3,1,1,1)$ and the mass form; the entry types, norm $2$, spectrum; the $\theta=0.4$ images $(0,0.9211,-0.3894,0)$ and $(0,0.9211,0.3894i,0)$; the rotation-versus-boost distinction; the $d_3$ exponential; the three star relations; the $8+7$ partition; the $r\bar g$/$g\bar r$ address argument; the $\{g_1,g_2\}$ complex-field point; the Cartan basis statement; $[g_3,g_8]=0$ and the torus display; the bracket count $28$ and $27$; the three plane brackets; $\operatorname{tr}(d_2d_3)=+1$ against $2\delta_{ab}$; the vertex argument with $G_{\imath\jmath}$; the trace $3$ and the corner decomposition; the $\mathfrak{u}(3)$-versus-$\mathfrak{su}(4)$ singlet point; declaration (A); the letter dictionary; the fifteen-and-eight cell counts; the three-test table; $8=3^2-1$; the confinement ground; the three-article rule for the word; the sixteen checks in brief; what they do not show; and the dimension-count caveat.
