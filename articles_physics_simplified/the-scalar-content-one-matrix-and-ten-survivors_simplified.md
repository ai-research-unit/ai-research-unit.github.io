# __The Scalar Content: One Matrix, Sixteen Components, Six Eaten and Ten Survivors (simplified)__

----> <a href="../articles_physics/the-scalar-content-one-matrix-and-ten-survivors.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The scalar that carries the vacuum at $M_{\mathrm{VR}}$ is one Hermitian $4\times4$ matrix in $\mathbf{15}\oplus\mathbf{1}$: sixteen real components, of which six are eaten by the six broken generators and ten survive as an octet, a singlet and a radial mode.

$$
\Xi\in\mathbf{15}\oplus\mathbf1:\ 16\ \text{real},\ 6\ \text{eaten},\ 10\ \text{survive};\qquad 16=6+10
$$

The count starts at fifteen and stops at sixteen: $\dim\mathrm{SU}(4)=4^2-1=15$, and the traceless Hermitian $4\times4$ has exactly that many real entries. The dimension is the algebra's and the space is not: $\mathfrak{su}(4)$ is the traceless anti-Hermitian matrices — the generators $K$ of the corpus carry $K^{\dagger}=-K$ — and the traceless Hermitian matrices are $i\mathfrak{su}(4)$, reached by multiplying by $i$; the scalar sits in the second space, because $U\Xi U^{\dagger}$ is Hermitian whenever $\Xi$ is, and the derivation $[K,\cdot\,]$ of an anti-Hermitian $K$ keeps it there. The trace is one more real number and the scalar may carry it, so the content is $\mathbf{15}\oplus\mathbf1$ and the count is $15+1=16$; no further doubling is available, since the matrix is Hermitian and its off-diagonal entries are not independent complex numbers.

The trace is a mode and not a constraint: no condition is imposed on $\Xi$, and the count is taken at the field's sixteen and not at the vacuum's fifteen — tracelessness belongs to the vacuum and not to the field, since $U\Xi U^{\dagger}$ leaves $\operatorname{tr}\Xi$ alone, so the trace is a symmetry singlet and a dynamical degree of freedom, with the minimum at $\operatorname{tr}\Xi=0$ put there by a positive quadratic coefficient. The tempting wrong count is "fifteen generators, so fifteen scalar directions", which confuses the algebra with the field: a generator is traceless because $\mathfrak{su}(4)$ removes the trace, and that removal says nothing about a boson that is not a generator.

## The Load-Bearing Ideas

### 1. The field

| object | real parameters | what it is |
| --- | --- | --- |
| the traceless Hermitian $4\times4$ | $16-1=15$ | the adjoint, $\mathbf{15}$ |
| the trace | $1$ | the singlet, $\mathbf{1}$ |
| $\Xi$ | $\mathbf{16}$ | $\mathbf{15}\oplus\mathbf1$ |

Why Hermitian and not general complex: the kinetic term is $\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)$ and the potential is built from $\Xi^{\dagger}\Xi$, so a general complex matrix would carry a phase per entry that no term in the action depends on — those phases are not dynamical and are removed by the same argument that removes a would-be Goldstone of a not-made-local symmetry, and the physical field is the Hermitian one.

Why not a quartet — the mass operator decides it:

$$
\bar\xi\,\Xi\,\xi\to\mathbf1\quad\Longleftrightarrow\quad \bar{\mathbf{4}}\otimes\Xi\otimes\mathbf{4}\supset\mathbf1\quad\Longleftrightarrow\quad \Xi\in\bar{\mathbf{4}}\otimes\mathbf{4}=\mathbf{15}\oplus\mathbf1,
$$

and $\mathbf{4}\otimes\mathbf{4}=\mathbf{6}\oplus\mathbf{10}$ contains no $\bar{\mathbf{4}}$, so a scalar in the fundamental forms no operator with one $\bar\xi$ and one $\xi$ at all.

| candidate $\Xi$ | $\bar\xi\,\Xi\,\xi$ | invariant? |
| --- | --- | --- |
| $\mathbf{4}$ | needs $\mathbf{4}\subset\mathbf{4}\otimes\mathbf{4}=\mathbf{6}\oplus\mathbf{10}$ | no |
| $\mathbf{15}\oplus\mathbf1=\mathbf{4}\otimes\bar{\mathbf{4}}$ | $\bar{\mathbf{4}}\otimes(\mathbf{4}\otimes\bar{\mathbf{4}})\otimes\mathbf{4}\to\mathbf1$ | yes |
| $\mathbf{6}$ | needs two conjugates, $\bar{\mathbf{4}}\otimes\bar{\mathbf{4}}\otimes\mathbf{6}$ | yes, but not with one $\xi$ |

So the matrix is not a preference; it is forced by the existence of a mass term, and its size is then fixed by the algebra and by nothing else.

### 2. The blocks under the residual group

$$
\Xi=v_C\,D+\text{fluctuations},\qquad D=\operatorname{diag}(-3,1,1,1),\qquad \operatorname{tr}D=0,
$$

with $v_C$ the vacuum's scale: the stabiliser of $D$ is $\mathrm{U}(3)$ on the last three lines, and the sixteen decompose under it by where the entries sit in the matrix,

$$
\mathbf{15}\oplus\mathbf1\ \longrightarrow\ \mathbf{8}_0\oplus\mathbf3_{+\frac43}\oplus\bar{\mathbf{3}}_{-\frac43}\oplus\mathbf1_0\oplus\mathbf1_0 .
$$

The triplet's charge is positive, $+\tfrac43$, because moving the lepton into a spatial slot raises $B-L$ by $\tfrac13-(-1)$; the antitriplet carries the minus. Count the real components block by block, not by multiplying complex entries:

| block | where it sits | real components | eaten | survivors |
| --- | --- | --- | --- | --- |
| $\mathbf8_0$ | the traceless $3\times3$ corner | $8$ | $0$ | $8$ |
| $\mathbf3\oplus\bar{\mathbf3}$ | the row and column through the fourth line | $6$ | $6$ | $0$ |
| $\mathbf1_0$ | the trace of the $3\times3$ corner | $1$ | $0$ | $1$ |
| $\mathbf1_0$ | the $(4,4)$ entry | $1$ | $0$ | $1$ |
| total | | $\mathbf{16}$ | $\mathbf{6}$ | $\mathbf{10}$ |

The arithmetic of the rows: a Hermitian $3\times3$ has nine real entries, eight traceless and one trace; the off-diagonal block — three entries in the fourth row and their three conjugates in the fourth column — is three complex numbers, hence six real; the $(4,4)$ entry is one real — so $9+6+1=16$, and the four rows are the same sixteen.

Six is the count of broken generators, and the two routes agree: fifteen generators, nine of which commute with $D$, so six are broken, and the $\mathbf3\oplus\bar{\mathbf3}$ block has exactly six real components — the Goldstone theorem is the statement that these are the same count, and here it can be read off the matrix. The octet loses nothing, since the vacuum is a singlet and no generator acting on $\mathbf8_0$ is broken; all eight real octet components survive as octets with $B-L=0$, heavy at $M_{\mathrm{VR}}$ because their mass is the condensate's scale. And the two singlets are one radial mode and one physical scalar: the vacuum lies along one combination of the two singlet directions, and the mode along the vacuum is the radial excitation, the orthogonal combination a physical scalar — so the ten are $8+1+1$.

### 3. The ledger

$$
\underbrace{16}_{\Phi}=\underbrace{6}_{\text{eaten at }M_{\mathrm{VR}}}+\underbrace{10}_{\text{surviving}} .
$$

The ten split as eight octet, one singlet, one radial; no other scalar exists in the content at this scale, and any count reporting a different total has doubled an index that no generator acts on.

The doublet is a different field: the electroweak doublet $H$ that the weak sector uses is blind to the block, four real components, three eaten at $v$ and one the Higgs — it is not part of this matrix and is not counted here. And the doublet cannot be a component of $\Xi$: $\Xi$ carries two indices and no left index, so its survivors are octets and singlets, and a singlet is neutral under the left factor — the standard Higgs mechanism needs a field that transforms under the left factor and carries hypercharge, and no component of a spatial matrix does.

### 4. What the sixteen cost

The number is a liability, stated before the checks: an octet of eight real scalars survives $M_{\mathrm{VR}}$ and couples to two gluons through the kinetic term, its mass being the condensate's scale times a quartic coefficient, so it is heavy by construction and the model cannot say why beyond that, because the only scale available is $M_{\mathrm{VR}}$. One extra singlet mixes with the doublet below $v$, so the lightest neutral scalar is a mixture and not $H$ alone — "one doublet that waits" describes the breaking correctly and the spectrum only approximately. And for proton decay the dangerous block is $\mathbf3\oplus\bar{\mathbf3}$, eaten at $M_{\mathrm{VR}}$, while the octet adds loop-level channels, none computed here.

What a smaller sector would need: a singlet scalar would decouple from the strong sector entirely and could form no Yukawa operator for these fermions — the sixteen is the price of the mass operator, and it is paid here rather than in a later article.

The checks that matter: the two routes to six agree, one counting generators ($15-9$) and the other real components, because the Goldstone theorem is the statement that the two counts are the same count, and a census that has them disagree has multiplied something. Otherwise $4^2-1=15$, $15+1=16$, the blocks $8+6+1+1=16$, the massless vectors $15-6=9=\dim\mathfrak{u}(3)$, the survivors $16-6=10$, the block sum $8+1+1=10$, the Yukawa one contraction per block so two operators, and the scalar's effect on $b_0$ with $N_s=16$ real at weight $\tfrac16$ giving a scalar term $-\tfrac23$.

## Five-Sentence Summary

1. The scalar is one Hermitian $4\times4$ — fifteen traceless components plus a trace, sixteen real — forced by the requirement that $\bar\xi\Xi\xi$ be a singlet.
2. Under the residual $\mathrm{U}(3)$ it decomposes as $\mathbf8_0\oplus\mathbf3_{+\frac43}\oplus\bar{\mathbf3}_{-\frac43}\oplus\mathbf1_0\oplus\mathbf1_0$, counted block by block as $8+6+1+1=16$.
3. The six of the triplet block are eaten, agreeing with the six broken generators out of fifteen, which is the Goldstone theorem read off the matrix.
4. Ten survive as an octet, a singlet and a radial mode, and the electroweak doublet is a different field that cannot be a component of $\Xi$.
5. The sixteen costs an octet, an extra singlet and loop-level proton-decay channels, and it is the price of the mass operator.

## One-Sentence Version

One Hermitian matrix gives sixteen real scalars, six eaten and ten surviving as an octet, a singlet and a radial mode, and the matrix form itself is forced by the Yukawa operator.

## What This Simplification Omits

- The checks table in full, the "distinctions easy to lose" list, the summary, the notation table and further reading; the surrounding position paragraphs.

Kept: the boxed ledger; the fifteen-to-sixteen count with the Hermitian-versus-anti-Hermitian distinction; the trace-as-mode paragraph and the wrong-count warning; the field table; the Hermiticity argument; the mass-operator chain and the candidate table with the $\mathbf6$ row; the vacuum and decomposition displays; the $+\tfrac43$ origin; the block table and its row arithmetic; the two-routes-to-six agreement; the octet and singlets' fate; the $16=6+10$ ledger; the doublet-not-here and doublet-cannot-be-a-component arguments; the three costs; the smaller-sector price; and the $15$, $16$, $8+6+1+1$, $9$, $10$ and $-\tfrac23$ checks.
