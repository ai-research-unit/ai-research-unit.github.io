# __The Census Rule of Electrodynamics: One Charge Matrix and the Four-Term List (simplified)__

----> <a href="../articles_physics/the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The rule runs *content → slots → structures → parameters* and returns $N_{\mathrm{rows}}=1+2N_f+3$, $N_{\mathrm{par}}=1+N_f+2$ — for $N_f=9$, twenty-two structures, twelve parameters, ten after the projection — because every step is forced by one of four requirements, and the one diagonal charge matrix fixes $\sum Q^{2}=\tfrac{14}{3}$ and $\sum Q^{4}=\tfrac{98}{27}$.

## The Load-Bearing Ideas

### 1. The four steps

The content is the projection's output: one massless vector, nine charged Dirac species, three neutral neutrinos, an optional charged scalar. The neutrino's zero is a result, not an omission. Each field contributes the slots its spin allows at dimension four; each slot is filled by the unique invariant it admits; each structure carries one coefficient, except the curvature, whose coefficient is the field's normalisation. It is a procedure: another content gives another list. It is not chosen by the rule, and a reader who changes it changes the output, which is the point of stating the rule before the count. Every step is forced by one of four requirements: locality, invariance under the algebra's Lorentz action, invariance under the abelian phase, and dimension four.

### 2. The slots

A slot is a term a spin supports at dimension four:

| field | engineering dimension | the slots at dimension four |
|---|---|---|
| $A_{\imath}$, the connection | $1$ | one: $F^{2}$ |
| $\psi$, Dirac | $\tfrac32$ | two: $\bar\psi\,-i\mathbf{D}_{\partial}\psi$, and $\bar\psi\psi$ with a dimension-one coefficient |
| $\Xi$, scalar | $1$ | three: $(D\Xi)^{\natural}(D\Xi)$, $\Xi^{\natural}\Xi$ with a squared coefficient, $(\Xi^{\natural}\Xi)^{2}$ |

Terms are products whose dimensions sum to four, a derivative carrying one. $A^{2}$ is dimension two — a mass, forbidden by gauge invariance, the first use of uniqueness; $A^{3}$ is dimension three and parity-odd; $A^{4}$ is dimension four but not invariant. So the vector has one slot. A fermion bilinear is dimension three and needs one derivative or one mass, and four fermions make dimension six; a scalar bilinear is dimension two and needs two derivatives or two masses, and a quartic is dimension four with none. That is why the scalar adds three rows and two parameters: the quartic is the one structure no fermion can have at dimension four, because four fermions make dimension six. Each failure is a different requirement at work, and only after all three are imposed is the surviving slot unique — a uniqueness this article assumes and the next proves.

### 3. The structures, and why the vertex is not a fifth kind

Each slot is filled by its unique invariant. $F_{\imath\jmath}F_{\imath\jmath}$ is the only invariant square; $\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$ is the total derivative the next article removes. The kinetic term is $\bar\psi\mathbf{g}_{\imath} D_{\imath}\psi$ with $D_{\imath}=\partial_{\imath}+2\pi ieQA_{\imath}$ — the only place the matrix is read as a matrix. The mass is $\bar\psi\psi$ with coefficient $m_fc$; $\bar\psi\mathsf{V}_{\mathrm{vol}}\psi$ is removed by a chiral rotation. The scalar's three carry $1$, $\mu^{2}$ and $\lambda$, the two quartic contractions being one structure. The vertex is the kinetic term's expansion: multiplying out $D$ gives the free term plus one term linear in $A$, so its coefficient is the charge the kinetic term already carries, counted separately for the diagram slot. The count of structures does not change, because there is one gauge field and one charge matrix; a non-abelian group would have one vertex per generator and self-couplings on top.

### 4. The charge matrix and the two sums

The matrix is diagonal,
$$
Q=\mathrm{diag}\Bigl(\underbrace{\tfrac23,\tfrac23,\tfrac23}_{u,c,t};\,
\underbrace{-\tfrac13,-\tfrac13,-\tfrac13}_{d,s,b};\,
\underbrace{-1,-1,-1}_{e,\imath,\tau}\Bigr),
$$
Diagonal is the whole flavour structure: no mixing, no phase, no flavour-changing vertex, and no off-diagonal entry a loop could generate, since a diagonal matrix commutes with itself and the photon couples to the diagonal combination only. The three copies of each entry are the three families, and the repetition is the statement that the photon cannot tell them apart. One number would not do where the matrix stands: a single charge multiplies the matrix, and the matrix says which species feels what fraction of it. Two sums:
$$
\sum_f Q_f^{2}=3\cdot\tfrac49+3\cdot\tfrac19+3\cdot1=\tfrac43+\tfrac13+3=\tfrac{14}{3},
$$
$$
\sum_f Q_f^{4}=3\cdot\tfrac{16}{81}+3\cdot\tfrac1{81}+3\cdot1=\tfrac{48}{81}+\tfrac{3}{81}+3=\tfrac{98}{27}.
$$
The first is the running's weight — each species contributes $-\tfrac43Q_f^{2}$, so the fermion block is $-\tfrac43\cdot\tfrac{14}{3}=-\tfrac{56}{9}$; the second is the Euler–Heisenberg coefficient. The trace vanishes, $\tfrac23+\tfrac23+\tfrac23-\tfrac13-\tfrac13-\tfrac13-1-1-1=0$: neutrality family by family and the simplest anomaly-freedom, since a nonzero trace would give a photon tadpole, and the triangle's three charge factors cancel for the same reason the tadpole's one does. The two sums are the matrix's whole contribution to the later articles, and both are read off the same diagonal; nothing off-diagonal enters either.

### 5. The four kinds and the two counts

Four kinds. Curvature: one row, no parameter, its coefficient the normalisation of $A$. Kinetic: $N_f$ rows, fixed, each the vertex's parent. Mass: $N_f$ rows, $m_fc$, the only ones pairing chiral values, which is why a mass is a parameter of the matter sector and not of the gauge sector: the gauge field couples to the chiral current, and a mass mixes the values the field keeps apart. Vertex: one, coefficient the charge, the kinetic expansion. So $N_{\mathrm{par}}=1+N_f+2=12$ for $N_f=9$, and the projection leaves ten. The kinetic row is where the gauge principle enters the matter sector, one substitution $\partial\mapsto D$ applied per species. The structure count is $1+18+3=22$; the display's twenty rows are that count with the scalar dropped and the vertex on its own line,
$$
1\ (\text{curvature})+9\ (\text{kinetic})+9\ (\text{mass})+1\ (\text{vertex})=20 .
$$
The two agree because they count different things: a structure is what the Lagrangian holds, a row what the display prints. A reader who finds the numbers disagreeing has compared a structure count with a row count, and the disagreement is the difference between a scalar row that is dropped and a vertex that is printed once.

## What the Article Does Not Claim

- It does not prove no eighth structure exists; slot uniqueness is assumed.
- It does not count the tower above dimension four: the truncation is a choice of order, not a theorem.
- It does not fix coefficient values: a census counts citizens, it does not weigh them.
- It does not count flavour structure, the neutrino (an exact zero), or the gauge-fixing and ghost rows (coordinates).

## Five-Sentence Summary

1. The rule is four steps — content, slots, structures, parameters — each forced by locality, Lorentz invariance, abelian phase or dimension four.
2. Each field contributes the slots its spin allows — one for $A$, two per Dirac species, three for the scalar — and the vertex is the kinetic term's expansion.
3. The charge matrix is diagonal with entries $\tfrac23$, $-\tfrac13$, $-1$, sums $\tfrac{14}{3}$ and $\tfrac{98}{27}$, trace zero.
4. For $N_f=9$ the rule gives twenty-two structures and twelve parameters, ten after projection, while the display's twenty rows are $1+9+9+1$.
5. Structure and row counts differ because they count different things, and the rule's value is that it is a procedure, not a number.

## One-Sentence Version

One diagonal charge matrix and four forced steps turn the abelian content into twenty-two structures, twenty display rows and twelve parameters (ten after projection), with the sums $\tfrac{14}{3}$ and $\tfrac{98}{27}$.

## What This Simplification Omits

- The fuller conventions, the per-slot uniqueness arguments, the higher-dimension tower detail, the twelve checks, the summary of notation, the summary, and the further reading.

Kept: the four steps; the slot table and its arithmetic; the structures with the vertex's status; the diagonal matrix, both sums with the $-\tfrac{56}{9}$ weight and zero trace; the four kinds; the $22$-versus-$20$ explanation and the $12\to10$ count; and the disclaimers.
