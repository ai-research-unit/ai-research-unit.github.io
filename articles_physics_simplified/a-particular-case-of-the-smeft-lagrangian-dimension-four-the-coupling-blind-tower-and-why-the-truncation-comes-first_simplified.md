# __A Particular Case of the SMEFT Lagrangian: Dimension Four, the Coupling-Blind Tower, and Why the Truncation Comes First (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** *Biquaternion Universe Force-Free* is a particular case of the SMEFT Lagrangian, reached by three operations in a fixed order — truncate the tower at dimension four, de-gauge, then cut the field content to one field per spin — and the order is forced because the tower is coupling-blind: contact operators survive the de-gauging ray untouched and Higgs-multiplicity operators diverge under it.

**Symbols:** $\mathcal{L}_{\mathrm{SMEFT}}=\mathcal{L}^{(4)}+\sum_{d\ge5}\frac{C_i}{\Lambda^{d-4}}\mathcal{O}_i$; $\Lambda$ the new-physics scale; $C_i$ the Wilson coefficients; $p$ the momentum; $v$ the vacuum expectation value; $H$ the Higgs doublet with $H^{\dagger}H=(v+h)^2/2$; $g$, $g_{\mathrm{Y}}$, $y_f$, $\varpi_{\mathrm{cpl}}$ the couplings the de-gauging ray touches; $\mathcal{O}_{ll}$ a four-lepton contact operator; $\mathcal{O}_6=(H^{\dagger}H)^3$; $G_F$ the Fermi constant; $M_W$ the $W$ mass.

## The Load-Bearing Ideas

### 1. Three objects have been called the theory, and they have three parameter counts

| Object | What it is | Parameters |
|---|---|---|
| $\mathcal{L}_{\mathrm{SMEFT}}$ | every operator the fields admit | $19$ plus $\Lambda$ plus the $C_i$, a countable infinity |
| $\mathcal{L}^{(4)}$ | the display, the census | $19$ |
| $\mathcal{L}_{\mathrm{free}}$ | the de-gauged leading term | $10$ |

The SMEFT field content is the broken phase's — twelve gauge fields, one real scalar, twelve species in twenty-four chiral slots — and the census's four conditions are: a Lorentz scalar, invariant under the residual group, built from those fields, and of dimension at most four. The fourth condition is the truncation, and with it the enumeration returns forty-seven invariant rows plus two Proca rows, forty-nine; and $18$ constants plus the vacuum angle, $19$.

So "the theory has nineteen parameters" is a statement about the leading term and nothing else — and the tower's count is $19$ plus $\Lambda$ plus the $C_i$, a countable infinity, not $19$.

### 2. The chain, and what each operation is

$$
\mathcal{L}_{\mathrm{SMEFT}}\xrightarrow[\text{remove the tower}]{\ p/\Lambda\to0\ }\mathcal{L}^{(4)}\xrightarrow[\text{change }19\to10]{\text{de-gauging}}\mathcal{L}_{\mathrm{free}}\xrightarrow[\text{reduce the multiplicity}]{\text{field-content truncation}}\mathcal{L}_{\text{Force-Free}}
$$

The first operation removes a parameter set — $\Lambda$ and every $C_i$ — and it is an expansion, so its error is a power of $p/\Lambda$; the second changes the surviving set from nineteen to ten; the third changes no parameter's kind and only reduces the multiplicity.

The last link is inclusion, not identity: $\mathcal{L}_{\mathrm{free}}$ carries twelve vectors, twelve fermions and one real scalar, because de-gauging removes vertices and not multiplicities, while the category carries one field per spin. So "particular case" means: every equation of the force-free category is an Euler–Lagrange equation of the dimension-four SMEFT Lagrangian after de-gauging, restricted to the fields the category keeps.

### 3. The tower is coupling-blind

De-gauging acts on $g$, $g_{\mathrm{Y}}$, $y_f$ and $\varpi_{\mathrm{cpl}}$ and nothing else — it is a path in the space of the display's couplings at $v\to\infty$ with the masses held — whereas a tower coefficient $C_i$ is not a function of those couplings.

Two behaviours, and neither is zero.

Contact operators pass through untouched: $\mathcal{O}_{ll}=\tfrac12\sum_{\imath}\varepsilon_{\imath}(\bar\ell\mathbf{g}_{\imath}\ell)(\bar\ell\mathbf{g}_{\imath}\ell)$ with coefficient $C_{ll}/\Lambda^2$ contains no $g$, no $y_f$, no $v$ and no $H$, so the ray leaves it and its four-point vertex in place — a theory carrying it has a non-zero vertex count however the couplings are chosen.

Higgs-multiplicity operators diverge: $\frac{C_6}{\Lambda^2}(H^{\dagger}H)^3=\frac{C_6}{8\Lambda^2}(v+h)^6$ contains $\frac{C_6}{8\Lambda^2}h^6+\frac{3C_6v}{4\Lambda^2}h^5+\frac{15C_6v^2}{8\Lambda^2}h^4+\frac{5C_6v^3}{2\Lambda^2}h^3$. The six-point vertex carries no $v$ and every vertex below it grows — $v^1$, $v^2$, $v^3$ — so the operator is not merely present in the limit but present at every order below it, unbounded as $v\to\infty$. Gauge-field operators sit in the first class with a qualification: a dimension-six three-gluon operator carries powers of $g_s$ through the field strength's definition.

### 4. Why the truncation comes first

| Order | What is computed | Is it the free layer? |
|---|---|---|
| truncate, then de-gauge | $\mathcal{L}^{(4)}\big\lvert_{\text{ray}}=\mathcal{L}_{\mathrm{free}}$ | yes, finite and vertex-free |
| de-gauge, then truncate | $\mathcal{L}^{(4)}\big\lvert_{\text{ray}}$ plus the tower at every order | no, at any truncation order |

The second row is not a different answer but an undefined procedure: truncating at dimension $D$ leaves the contact operators of every dimension up to $D$ in place, so the result has vertices for every finite $D$, and letting $D\to\infty$ leaves the Higgs-multiplicity class growing. This is a third non-commutation of limits in the corpus, after the two the approximation lattice carries, and it makes the derivative cut a precondition of the de-gauging rather than a neighbour of it.

### 5. The one qualification that keeps the claim honest

If the tower is not written by hand but generated by the display's own fields — integrated out, as the $W$ is integrated out to produce the Fermi operator — then its coefficients carry $g^2$ and do vanish under the ray: $\frac{G_F}{\sqrt2}=\frac{\hat g^2}{8M_W^2}\to0$ at fixed $M_W$.

In that reading the two operations do commute, and the reason is that the tower has stopped being independent: a generated tower is a function of the display's parameters, a general tower is not. The two readings must be kept apart — and the distinction cuts both ways, because the Fermi operator is the tower's archetype and exactly the operator the free layer is defined by not containing.

### 6. What this changes, and what it does not

The de-gauging arithmetic is untouched, because all of it is at dimension four: $49\to29$ rows, $53\to0$ vertices, $20\to10$ blocks, $19\to10$ parameters, and the trichotomy $10+1+8$. The lattice is untouched: its sixth coordinate is the derivative cut, so the lattice already contained the operation whose priority is established here — what is new is an ordering constraint between coordinates. The free layer's content is untouched: the polar forms, momentum-space forms, free fluids and $\mathrm{SU}(1)$ reading are rewritings, and the chain says where those equations come from, not how they are written.

What changes is one sentence in three places: the de-gauging article's general case becomes the leading term of the SMEFT Lagrangian, the category's introduction becomes a particular case at that order, and the reader's "particular case of what?" gets an answer.

## Five-Sentence Summary

1. The SMEFT Lagrangian is $\mathcal{L}^{(4)}$ plus a tower, carrying $19$ parameters plus $\Lambda$ plus every $C_i$; the corpus's display is the first term with its dimension-at-most-four condition acting as the truncation.
2. The free layer is reached by truncating, de-gauging $19\to10$, and cutting the field content to one field per spin, the last being inclusion because de-gauging removes vertices and not multiplicities.
3. The tower is coupling-blind: $\mathcal{O}_{ll}$ carries no coupling and keeps its four-point vertex through the ray, while $\mathcal{O}_6$ produces $h^6$ and lower vertices scaling as $v$, $v^2$, $v^3$, unbounded as $v\to\infty$.
4. Hence truncate-then-de-gauge is finite and vertex-free while de-gauge-then-truncate has vertices at every order — an ordering constraint, not a new coordinate.
5. A tower generated by the display's own fields has $G_F/\sqrt2=\hat g^2/(8M_W^2)\to0$ and does commute, but that is a different reading from a hand-written tower and must not be merged with it.

## One-Sentence Version

The force-free layer is the dimension-four SMEFT Lagrangian de-gauged and cut to one field per spin, and the order truncate-then-de-gauge is forced because the tower is coupling-blind — contact operators persist, Higgs-multiplicity operators diverge — unless the tower is generated rather than written, in which case $G_F/\sqrt2=\hat g^2/(8M_W^2)\to0$ and the operations commute.

## What This Simplification Omits

- The introduction's two-errors framing, the enumeration of the broken-phase field content, the table placing the seven Generalities articles, the discussion of why they are one topic rather than seven, the checks list, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the three-object parameter table; the field content and census conditions with the $47+2=49$ and $18+1=19$ counts; the chain with all three operations and their kinds; the inclusion-not-identity argument; the coupling-blind argument with both operator classes and every coefficient in the $\mathcal{O}_6$ expansion; the three-gluon qualification; the order table and the undefined-procedure argument; the third non-commutation; the generated-tower qualification with $G_F$; the sharp either-way consequence; and the untouched/one-sentence-changed ledger including $49\to29$, $53\to0$, $20\to10$, $19\to10$ and $10+1+8$.
