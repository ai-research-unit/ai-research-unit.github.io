# __The Feynman Rules of the Primordial Model: The Vertices of the Fifteen and the Sixteen (simplified)__

----> <a href="../articles_physics/the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The group is one group, the coupling is one coupling, and the rules follow from three lines — the fifteen are the generators of $\mathfrak{su}(4)$, the sixteen are two quartets and two antiquartets of Weyl fields, one covariant derivative couples them — and everything in the rules is transcription plus one integer rotation and one rescaling, the rescaling being the only place a convention can go wrong.

## The Load-Bearing Ideas

### 1. Four things carry the weight

The vertex list, read entry by entry off the printed arrays: $60$ nonzero entries on the quartet half and $60$ on the conjugate half, so $120$ in all, the split being $48+12$ per half — twelve planes at two entries each and three frame directions at two, each counted with its two copies; a printed list that takes $iD$ as a member gives $48+8+8=64$ instead, and $8$ of those belong to a sum of three arrays, not to a sixteenth. The normalisation: all fifteen printed arrays have $\operatorname{tr}(G^{\dagger}G)=2$ and three pairs among the diagonal are not orthogonal, so a canonical kinetic term forces one integer rotation and one rescaling of the diagonal family, $t_j=-A_j/\sqrt8$ with $A_j=\sum_kM_k-2M_j$ and $t_{15}=-D/\sqrt{24}$; the corner is not one of the fifteen, and the $1/\sqrt6$ of an older basis belonged to a sum, not to a member. The two-index rule: every fermion–connection vertex is $X\otimes\mathbb{1}_2$, an array on the quartet times the identity on the copy index — a representative rotation cannot tell the two copies apart, and that one bracket decides the shape of the whole table. And one coupling with no ratio: $g_4$ stays symbolic, so the model has no second coupling to fix a ratio against and no matching problem to inherit.

What the article does not do: it does not derive a fermion action from the algebra — the matrices are exact, but the dynamical statement that a fermion propagates with them is the imported half, and it is marked as such wherever it is used.

### 2. Every propagator is massless, and the degeneracy is exact

| field | count | $m^2$ | propagator |
|---|---|---|---|
| the fifteen connections | $15$ | $0$ | $i\delta_{ab}(-g_{\imath\jmath}+k_{\imath}k_{\jmath}/k^2)/(k^2+i\epsilon)$ |
| the fifteen ghosts | $15$ | $0$ | $i\delta_{ab}/k^2$ |
| the sixteen fermions | $16$ | $0$ | $i\bar\sum_{\imath}\varepsilon_{\imath}\sigma_{\imath}k_{\imath}/k^2$ per Weyl field |
| $\Xi$'s sixteen components | $16$ | $0$ | $i/k^2$ per real component |

Above VR the vacuum is $\Xi=0$, so no direction of the adjoint is distinguished, $D$ does not exist, and $m^2(X)=v^2\operatorname{tr}(X^{\dagger}[D,[D,X]])$ has nothing to act with. There is no mixing matrix to invert, and the reason is stronger here than below VR: not because a mass matrix came out diagonal but because there is no mass matrix — one factor, no rotation, no mixing. All fifteen sit at $k^2=0$ because the vacuum is symmetric, and a split here would be a vacuum in disguise: the nine-and-six split at $32v^2$ is made by the condensate and belongs to the restructuring.

### 3. The vertex list, and what each family does to a fermion line

The vertex is $ig_4\gamma_{\imath}(t_a)_{ij}$ for a fermion in the quartet and $ig_4\gamma_{\imath}(-t_a^{\mathsf{T}})_{ij}$ for one in the conjugate; the list is short because the group is one group — fifteen fields, sixteen fermions, one table.

| family | the array | the lines it joins | the charge it carries |
|---|---|---|---|
| planes $A_{ab}$, $a,b$ both spatial | $2$ entries, spatial–spatial | quark to quark | a gluon below $M_{\mathrm{VR}}$, $B-L=0$ |
| planes $A_{ta}$, $iS_{ta}$ | $2$ entries, $t$ to spatial | lepton to quark | $B-L=\mp\tfrac43$, $Q=\mp\tfrac23$ |
| spatial-block diagonals | $2$ entries, spatial–spatial | quark to quark | a gluon below $M_{\mathrm{VR}}$, $B-L=0$ |
| the corner $iD$ | $4$ entries, diagonal | lepton to lepton, quark to quark | $B-L=0$ |

The leptoquark vertex conserves $B-L$ exactly, and the arithmetic is one line: the lepton line carries $B-L=-1$, the spatial line $+\tfrac13$, and the boson $-\tfrac43$, so $-1=\tfrac13-\tfrac43$ — the charge read off $[iD,E_{ta}]=-4iE_{ta}$, so the boson's $D$-eigenvalue is $-4$ and its $B-L$ is $-4/3$ under $B-L=\tfrac13D$. The corner couples to every line and to none of them twice: $iD$ is diagonal with entries $-3,1,1,1$, giving one vertex on each of the four lines and none off the diagonal — which is why it is the direction the condensate can sit on, a diagonal generator not moving a fermion between cells.

The count of vertex positions moves with the basis while the selection rule does not: $iD$'s four entries sit on the same four diagonal cells the three frame directions already occupy, two each.

### 4. The three-connection vertices are structure constants

$$
\Gamma_{abc,\imath\jmath\ell}(k_1,k_2,k_3)=g_4f_{abc}\bigl[(k_1-k_2)_{\ell}G_{\imath\jmath}+(k_2-k_3)_{\imath}G_{\jmath\ell}+(k_3-k_1)_{\jmath}G_{\ell\imath}\bigr].
$$

Of the $\binom{15}{2}=105$ pairs, $80$ have a nonzero bracket in either basis; the number of distinct index triples is $31$ in the printed basis and $29$ once $d_2,d_3$ are rotated to $c_2,c_3$, because the rotation mixes the two spatial diagonals and lets two triples that were separate stand on one — the rules are written in the orthonormal basis, so the vertex runs over $29$ triples.

Six brackets, computed: $[A_{tx},A_{ty}]=-A_{xy}$; $[A_{tx},iS_{tx}]=2i(E_{tt}-E_{xx})$; $[d_2,d_3]=0$; $[iD,d_2]=0$; $[iD,A_{ta}]=-4iS_{ta}$; $[iD,iS_{ta}]=-4iA_{ta}$. The last two are the grading and the reason the sextet is a sextet: $D$ does not commute with a plane carrying a $t$ index, it maps the real plane to the imaginary one and back with the same factor $-4$, so the six mixed planes form three two-dimensional blocks of definite $D$-charge and the whole sextet is heavy for one reason. The four-connection vertex is the contact term $g_4^2f_{abc}f_{cde}$ and it is dense: it is fixed by the same $29$ triples and introduces no new number.

### 5. Ghosts, the fixing, and the scalar vertices

One fixing parameter, because there is one group: the Feynman–'t Hooft choice $\mathcal{L}_{\mathrm{gf}}=-\tfrac{1}{2\xi}\sum_a(\partial_{\imath}A_{a,\imath})^2$ gives fifteen ghosts, one per generator, all fifteen massless above VR — a second fixing parameter would be a symptom of a second factor, and the model has none. The ghost–connection vertex is $g_4f_{abc}k_{\imath}$ with the momentum on the outgoing ghost, and the count of nonzero vertices is again $29$ triples.

The scalar vertices come from the kinetic term and the potential, and the model fixes neither coupling: the two-point vertex is the kinetic term alone above VR, since there is no mass matrix to restrict, and the three-point vertex is $-2ig_4$ times $\operatorname{tr}(\partial_{\imath}\Xi[t_a,\Xi])$, with the $2$ from the commutator's two orderings and the $i$ from the covariant derivative — a vertex quoted as $g_4$ times the commutator is off by that factor. The potential is written with two quadratics and four quartics and the model predicts none of them, the two quadratics being above-VR parameters; and the two quadratics that carry the trace shift no vector mass, because the identity commutes with all fifteen generators. Nothing is eaten above VR and the count is sixteen: all sixteen real components of $\Xi$ propagate, because there is no condensate to absorb one into a longitudinal polarisation — the $16=6+10$ split is the restructuring's, and a table listing sixteen scalar propagators is right here and wrong below VR.

### 6. What the rules do not contain

No $W$, no $Z$, no photon: the model has one unbroken $\mathrm{U}(1)$ and, below $M_{\mathrm{VR}}$, eight gluons, while the electroweak connections arrive at $M_{\mathrm{VR}}$ and so do their vertices — a rule set that printed a $Wff$ vertex would be printing a vertex of a different Lagrangian. No fermion masses and no mixing angles, since the sixteen Weyl fields are massless above VR and the Yukawa matrix that masses them is made by the condensate; no CKM matrix and no PMNS matrix, both needing two factors and a second condensate. No value for $g_4$ and no loop correction: the coupling is symbolic throughout and the rules are tree level. And no prediction from the algebra: every vertex here is a transcription, the model's content being the group and the content and not the rules — and the rules are the place where a transcription error would be invisible.

## Five-Sentence Summary

1. One group, one coupling, one covariant derivative: the rules are transcription plus one integer rotation and one rescaling, with $60$ nonzero fermion–connection entries per half and $120$ in all.
2. Every propagator is massless — fifteen connections, fifteen ghosts, sixteen fermions, sixteen real scalars — and the degeneracy is exact because there is no mass matrix to rotate.
3. The leptoquark couples lepton to quark with $B-L=-4/3$ from $[iD,E_{ta}]=-4iE_{ta}$, and the corner's diagonal entries $-3,1,1,1$ make it the direction a condensate can sit on.
4. The three-connection vertex is $g_4f_{abc}$ times the standard momentum structure, running over $29$ triples in the orthonormal basis out of $80$ nonzero brackets among $105$ pairs, and the grading $[iD,A_{ta}]=-4iS_{ta}$ is why the sextet is heavy for one reason.
5. The rules contain no $W$, $Z$ or photon, no fermion masses, no mixing and no value of $g_4$; they are tree-level transcriptions in which a convention error would be invisible.

## One-Sentence Version

Fifteen generators, sixteen massless Weyl fields and one symbolic $g_4$ give $120$ fermion–connection entries, all-massless propagators, $29$ three-connection triples and one fixing parameter — a transcription whose only real danger is the rescaling.

## What This Simplification Omits

- The frame section's basis-change details, the conventions section's coordinate and naming rules, the Lagrangian section, the checks table, the summary, the notation table and further reading.

Kept: all four load-bearing elements with $48+12$ and the $64$ trap; the propagator table; the no-mixing argument and the $32v^2$ split's location; both vertex formulas; the entry counts; the family table with $B-L$ arithmetic; the $iD$ entries; the three-connection formula with $105$/$80$/$31$/$29$; the six brackets and the grading; the four-connection density; the single fixing parameter and ghost vertex; the scalar two- and three-point vertices with the $2$ and $i$; the six unpredicted coefficients; the sixteen-propagator warning; and all four absences.
