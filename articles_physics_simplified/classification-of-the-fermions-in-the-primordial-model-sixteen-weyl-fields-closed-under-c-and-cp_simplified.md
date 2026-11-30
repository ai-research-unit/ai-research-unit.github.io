# __Classification of the Fermions in the Primordial Model: Sixteen Weyl Fields, Thirty-Two States, Closed Under $C$ and $CP$ (simplified)__

----> <a href="../articles_physics/classification-of-the-fermions-in-the-primordial-model-sixteen-weyl-fields-closed-under-c-and-cp.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** $2\cdot\mathbf4+2\cdot\bar{\mathbf4}=16$ Weyl fields per generation and thirty-two states, closed under charge conjugation $C$ — which sends $\mathbf4_{\imath}\mapsto\bar{\mathbf4}_{\imath}$ and is a permutation of the sixteen rather than an enlargement — and therefore closed under $CP$, while the electric charge is not fixed and the two copies of each quartet are an index the group does not act on, not a local doublet.

## The Load-Bearing Ideas

### 1. The count is a product, not a sum of squares

$$
\underbrace{4}_{\text{quartet}}\times\underbrace{2}_{\text{copy}}\times\underbrace{2}_{\text{quartet or antiquartet}}=16,\qquad 2\cdot\mathbf4+2\cdot\bar{\mathbf4}=8+8=16 .
$$

A fermion carries one value of every index, so the count is a product: one quartet value and one copy value per quartet type, and the two quartets of the first type and the two of the second distribute the product. The sum of squares is the wrong operation: $4^2+2^2+2^2=24$ counts the components of a tensor product of three spaces, which is a boson's adjoint content — a fermion is not a bilinear of the frame but a vector in one representation, fixed once the quartet index and the copy index are fixed. The product is the count of vectors; the sum of squares is the count of operators.

### 2. The sixteen on the grid, and $B-L$ read off the cells

A fermion is one quartet index and one copy index, and the $B-L$ of a row is the eigenvalue of that cell. On the two quartets $\mathbf4_{\imath}$: $\nu_{\imath}$ and $e_{\imath}$ on the $t$ cell with $B-L=-1$, and $u_{\imath,\alpha}$, $d_{\imath,\alpha}$ on the three spatial cells $\alpha=r,g,b$ with $B-L=+\tfrac13$. On the two antiquartets $\bar{\mathbf4}_{\jmath}$ the same cells with every $B-L$ reversed: $\bar\nu_{\jmath}$, $\bar e_{\jmath}$ at $+1$ and $\bar u_{\jmath,\alpha}$, $\bar d_{\jmath,\alpha}$ at $-\tfrac13$.

Three remarks about the pairing. The two copies carry the same $B-L$ and the same triplet index — that is the definition of an index: $\imath=1,2$ is a label the group does not see, so it cannot change an eigenvalue; the splitting of the two copies happens below $M_{\mathrm{VR}}$, and it is where the up/down and neutrino/electron distinctions are made. A massive fermion needs both halves: $\mathbf4$ and $\bar{\mathbf4}$ are one Dirac field read twice, the electron is the pair and not either row alone — so a count of fields is sixteen and a count of particles is fewer. And three generations multiply the table by three: forty-eight Weyl fields and ninety-six states, the number of generations not fixed by the grid.

### 3. The charge the model does not fix

The model fixes $B-L$ and it does not fix $Q$ (electric charge). $B-L$ is a generator of the algebra, so every entry of every quartet has a definite value of it; $Q$ is not a generator of $\mathrm{SU}(4)$, and no combination of the fifteen is the electric charge of a fermion, because the two copies of a quartet carry the same $B-L$ and the same triplet index and differ in nothing the group acts on. What supplies the difference is a weak factor: a local $\mathrm{SU}(2)$ acting on the copy index, with $T_3=\pm\tfrac12$, gives

$$
Q=T_3+\tfrac12\bigl(B-L\bigr),
$$

and the familiar charges come back — $0$ and $-1$ on the lepton line, $+\tfrac23$ and $-\tfrac13$ on each spatial line — but that equation belongs below $M_{\mathrm{VR}}$ and is not used in the tables here: a table of $Q$ values in an $\mathrm{SU}(4)$-only article would be a table of charges this model does not carry, and the honest column reads "not fixed".

### 4. Charge conjugation: a permutation, not an enlargement

$$
C:\ \mathbf4_{\imath}\longmapsto\bar{\mathbf4}_{\imath},\qquad C^2=\mathbb{1},
$$

acting on the representation label — and it is a permutation of the sixteen fields, because for every $\mathbf4_{\imath}$ the list contains a $\bar{\mathbf4}_{\imath}$. A chiral content would fail exactly here: a content of the form $(\mathbf4,\mathbf{2},\mathbf{1})\oplus(\bar{\mathbf4},\mathbf{1},\mathbf{2})$ would send $(\mathbf4,\mathbf{2},\mathbf{1})$ under $C$ to a representation not in the list, so such a model is closed under $CP$ and not under $C$. This content is vector-like and closed under both, and the reason is a count: two copies on each side.

Reversal of the quartet reverses the eigenvalue:

$$
B-L\bigl(\bar{\mathbf4}\bigr)=-\bigl(B-L\bigr)(\mathbf4):\qquad (-1,\tfrac13,\tfrac13,\tfrac13)\longmapsto(+1,-\tfrac13,-\tfrac13,-\tfrac13),
$$

the trace of the conjugate being minus the trace of the original and both vanishing — $(-\tfrac33+\tfrac13+\tfrac13+\tfrac13)=0$ and its negative — so conjugation preserves the tracelessness of the algebra and reverses the charge of every state, which is what "antiparticle" means stated as a statement about a diagonal.

### 5. The count, and the anomaly as a count

| what | count | why |
|---|---|---|
| Weyl fields per generation | $16$ | $2\cdot4+2\cdot\bar4$ |
| states per generation | $32$ | each Weyl field has two helicities |
| fields with $B-L=-1$ | $4$ | $\nu_1,\nu_2,e_1,e_2$ |
| fields with $B-L=+1$ | $4$ | the four conjugates |
| fields with $B-L=+\tfrac13$ | $6$ | $u,d$ in three lines, two copies |
| fields with $B-L=-\tfrac13$ | $6$ | their conjugates |
| the sum of $B-L$ over the sixteen | $4(-1)+4(+1)+6(\tfrac13)+6(-\tfrac13)$ | $0$ |

The last row is the anomaly check in one line, and it is a count: the $\mathrm{SU}(4)^3$ coefficient is $+1$ on $\mathbf4$ and $-1$ on $\bar{\mathbf4}$, so $2(+1)+2(-1)=0$ — vector-like content cancels by counting and needs no repair term. That is the structural gain of the $\mathrm{SU}(4)$-only frame: the cancellation is visible in the field list and does not rest on a coincidence between different multiplets.

### 6. What charge conjugation does not do

- It does not add a field: the sixteen are closed, so $C$ permutes them; there is no second sixteen and no missing partner.
- It does not reverse the triplet index: the quartet and the antiquartet both carry the three cell labels, with opposite $B-L$; the representation of $\bar u$ is $\bar{\mathbf{3}}$, and its *label* is still one of the three — a reader who expects $C$ to exchange $r$ with $\bar r$ has conflated the label with the representation.
- It does not give the mass: $C$ is a symmetry of the content and not a mass term; a mass needs a scalar converting $\mathbf4$ into $\bar{\mathbf4}$, which exists — the fourth-line scalar $\Xi$ — and whose vacuum breaks the group, the Yukawa sector being downstream of this count.

### 7. Distinctions that are easy to lose

An index is not a factor — the copy index $\imath=1,2$ is invisible to the group, a local doublet is not. A label is not a representation — the three cell labels are the same on both sides of the conjugate pair, while the representation is $\mathbf{3}$ on one side and $\bar{\mathbf{3}}$ on the other. $B-L$ is not $Q$ — the model fixes the first, and the second needs the weak factor. And closed under $C$ is not the same as closed under $CP$ — this model has both because the content is vector-like, while a chiral content would have only the second.

## Five-Sentence Summary

1. The fermion count is a product, $4\times2\times2=16$, written as $2\cdot\mathbf4+2\cdot\bar{\mathbf4}=8+8$, with thirty-two states once the two helicities are counted, and the sum of squares $24$ is the count of operators and not of vectors.
2. $B-L$ is read off the grid — $-1$ on the lepton cell, $+\tfrac13$ on each spatial cell, reversed on the antiquartets — while $Q$ is not fixed, since the two copies differ in nothing the group acts on and the charge needs a weak factor with $Q=T_3+\tfrac12(B-L)$ below $M_{\mathrm{VR}}$.
3. Charge conjugation sends $\mathbf4_{\imath}$ to $\bar{\mathbf4}_{\imath}$ with $C^2=\mathbb{1}$ and permutes the sixteen without adding a field, which is why the vector-like content is closed under $C$ and hence under $CP$ where a chiral content would be closed only under $CP$.
4. The sum of $B-L$ over the sixteen is $4(-1)+4(+1)+6(\tfrac13)+6(-\tfrac13)=0$, and the $\mathrm{SU}(4)^3$ coefficient is $2(+1)+2(-1)=0$, so anomaly cancellation is visible in the field list and needs no repair term.
5. Conjugation adds no field, does not reverse the triplet label, and gives no mass — the mass needs the scalar $\Xi$ — and the distinctions between index and factor, label and representation, $B-L$ and $Q$, and $C$-closure and $CP$-closure are the ones easiest to lose.

## One-Sentence Version

Sixteen Weyl fields per generation as two quartets and two antiquartets make a count that is a product, a $B-L$ that is read off the grid, an anomaly that cancels as $2(+1)+2(-1)=0$, and a charge conjugation that permutes the set rather than enlarging it — with the electric charge and the generation number both left unfixed.

## What This Simplification Omits

- The introduction's status paragraphs, the checks table, the summary, and the notation table and further reading.

Kept: both count arithmetic forms with the sum-of-squares control; the full $B-L$ assignment on both grids; the three remarks on the pairing with the three-generation multiplication; the $Q=T_3+\tfrac12(B-L)$ statement and its phase restriction; the conjugation operation with the chiral contrast and the trace statement; the full count table with both anomaly lines; all three "does not do" items; and the four distinctions.
