# __The Restructuring of the Primordial Model: $\mathrm{SU}(4)\to\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ and the Mass of the Six Leptoquarks (simplified)__

----> <a href="../articles_physics/the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The breaking of the primordial force is the adjoint action of one diagonal direction on fifteen arrays — a direction with eigenvalue pattern $(-3,1,1,1)$ commutes with nine arrays and moves six, the six it moves are the leptoquarks that acquire mass $32v^2$, and the nine it fixes stay massless — so the breaking costs dimension and keeps the rank. It is the first of the two operations by which the one-$\mathrm{SU}(4)$ primordial model recovers the Standard Model at $M_{\mathrm{VR}}$: the breaking gives $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$, and the same scale adds $\mathrm{SU}(2)_R$ on the stage doublet's right index and $\mathrm{SU}(2)_L$ by the separate chiral assumption (rank $3\to3\to5$), with hypercharge $Y=T_{3R}+\tfrac12(B-L)$ leaving $\mathrm{SU}(3)_c\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ in the interval (rank four) and the electroweak vacuum at $v$ leaving rank three.

$$
iD=\operatorname{diag}(-3i,i,i,i),\qquad \operatorname{ad}(iD):\quad 0^9\oplus(-4i)^3\oplus(+4i)^3,\qquad 15=9+3+3
$$

$$
\ker\operatorname{ad}(iD)=\mathfrak{u}(3)=\mathfrak{su}(3)_c\oplus\mathfrak{u}(1)_{B-L},\qquad \text{the sextet is exactly the }\pm4i\text{ eigenspace}
$$

$$
M^2=2v^2\bigl[D,[D,\cdot\,]\bigr]=\operatorname{diag}\bigl(\underbrace{32v^2,\dots,32v^2}_{6},\underbrace{0,\dots,0}_{9}\bigr)
$$

Nothing here says why the condensate forms — the scalar potential is not derived anywhere in the corpus — and what is established is what follows once it exists.

What "breaking" means here, stated before it is used: two things happen to the six generators at once, the same event seen twice — they are eaten (each becomes the longitudinal mode of a now-massive vector) and they become heavy ($32v^2$ each). Neither is a destruction: the six are absent from the spectrum below the restructuring and present in it above, which is what a condensate does to a redundant direction. And above $M_{\mathrm{VR}}$ the six are massless — exactly zero, not small — because the operator whose spectrum is the mass matrix has nothing to act on until $D$ is the condensate's direction, and because the local symmetry is unbroken there and forbids a mass to every order: the number $32v^2$ is produced by the vacuum at $M_{\mathrm{VR}}$ and does not exist before it, so the unbroken phase has fifteen massless vectors, all of them.

**Model coupling normalization.** The primordial and left–right model couplings $g_4$, $g_L$ and $g_R$ are rationalized amplitude gauge couplings, with $\alpha_i=g_i^{2}/(4\pi)$ (the same convention as QCD's $\alpha_s=g_s^{2}/(4\pi)$). They are distinct from the corpus unrationalized electromagnetic charge symbols $e,g,g_{\mathrm Y}$ and therefore do not take the hat used in the Standard Model amplitude conversion; every mass display using $g_4$, $g_L$ or $g_R$ is already in this model amplitude normalization.

## The Load-Bearing Ideas

### 1. The condensate: one direction

A scalar field acquires a value; in this frame a scalar is a line in the centre, which is why it can multiply the carrier from either side without a choice — the value it acquires is a vector, and the direction of that vector is the whole content of the breaking. The direction is the lepton line and it is not a free choice: the model's one load-bearing declaration is the canonical split that fixes it, so the vacuum is a trace-free diagonal with the lepton entry $-3$ and three spatial entries $1$.

### 2. The six that are eaten, named

$$
\mathfrak{m}=\operatorname{span}_{\mathbb{C}}\{A_{ta},iS_{ta}\ :\ a=x,y,z\},\qquad \dim_{\mathbb{C}}\mathfrak{m}=6,
$$

the $(-4i)$ and $(+4i)$ eigenspaces, spanned by the planes that touch the lepton line and one spatial line. Under the unbroken $\mathrm{SU}(3)_c$ they split as a triplet and an antitriplet, because they carry one index:

$$
\mathfrak{m}=\mathbf{3}_{+4/3}\oplus\bar{\mathbf{3}}_{-4/3},\qquad B-L=\pm\tfrac43,\qquad Q=\tfrac12\bigl(B-L\bigr)=\pm\tfrac23 .
$$

A triplet member with $Q=+\tfrac23$ or $-\tfrac23$ is a leptoquark, written $X$; its conjugate is written $\bar{X}$ — six states, three of charge $+\tfrac23$ and three of charge $-\tfrac23$, each carrying an index.

Why they are eaten, counted in real components: breaking fifteen generators to nine removes six, and the Goldstone theorem gives one real scalar degree of freedom per broken generator, so $15-9=6$ broken means six real components eaten. The scalar supplies them and has room to spare: it is the Hermitian $4\times4$, sixteen real components — fifteen from the algebra and one from the trace, $15+1=16$ — and the representation is forced rather than chosen, since $\bar\xi\Xi\xi$ is a singlet only for $\Xi\in\bar{\mathbf{4}}\otimes\mathbf{4}=\mathbf{15}\oplus\mathbf{1}$, while $\mathbf{4}\otimes\mathbf{4}=\mathbf{6}\oplus\mathbf{10}$ contains no $\bar{\mathbf{4}}$ and a scalar in the fundamental would form no mass operator at all. The vacuum moves exactly six of the sixteen, so the ledger at this scale is $16=6+10$, and the six are the ones named here; the ten are not this article's business, but the count of six for the $\mathrm{SU}(4)$ step does not depend on any of that.

The eaten six are not destroyed, and the distinction matters for everything that follows: a Goldstone mode is a rotation of the condensate, and the condensate can be rotated back — what is absent below the restructuring is the six as asymptotic states, and what is present is the six as longitudinal modes of the six massive vectors.

### 3. The mass the six acquire

$$
\bigl(M^2\bigr)_{XY}=2v^2\operatorname{tr}\bigl([iD,X]^{\dagger}[iD,Y]\bigr)\Big/\operatorname{tr}\bigl(X^{\dagger}Y\bigr),
$$

which is diagonal in the plane basis because $\operatorname{ad}(iD)$ is, so that inserting the spectrum gives $M^2=\operatorname{diag}(32v^2\text{ six times},0\text{ nine times})$.

Why $32$, in one line: $32=2\times4^2$, and $4=1-(-3)$ is the difference between a diagonal entry and the lepton eigenvalue — a plane's mass is twice the square of the eigenvalue difference across it, a plane touching the lepton line sees the difference, a plane inside the three lines does not, and a direction along a line cannot see one at all.

| plane | indices | $m^2$ |
| --- | --- | --- |
| $A_{ta},iS_{ta}$ | lepton and spatial | $32v^2$ |
| $A_{jk},iS_{jk}$ | spatial and spatial | $0$ |
| the three trace directions | diagonal | $0$ |

Six planes heavy, nine directions massless, and no cross terms: the matrix is already diagonal in the basis the algebra hands over, which is why no diagonalisation step appears and why the number $32$ can be read off a spectrum rather than solved for.

The physical normalisation, so the number can be compared with an experiment: with $g_4$ the primordial-model coupling,

$$
M_X^2=16\,g_4^2\,v_C^2,
$$

sixteen, one coupling squared, one vacuum squared and no free number — the $16$ is $(\Delta d)^2=(1-(-3))^2$ with the vacuum written as $\Xi_0=v_CD$ and $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$, and the factor $2$ that turns the Lagrangian's coefficient into a mass is the $\tfrac12$ of $\tfrac12M^2A^2$. The two readings are one statement once the array's vacuum is written in the physical one:

$$
v_C=\frac{\sqrt2\,v}{g_4},\qquad M_X^2=16g_4^2v_C^2=32v^2,
$$

the $\sqrt2$ being arithmetic and not a fit — and every article quoting the sextet's mass uses this conversion. What is not claimed: $32v^2$ is not a mass, because all couplings here are symbolic and the conversion of $v_C$ into a number is an experimental question.

### 4. The nine that survive, and why they are exactly nine

| surviving direction | count | name |
| --- | --- | --- |
| $A_{jk},iS_{jk}$ for $j,k\in\{x,y,z\}$ | $8$ | gluons |
| $iD=T_x+T_y+T_z$ | $1$ | $B'$, the sum of the surviving frame |
| the three frame directions $T_j$ | $3$, of which two are in the eight | $B'$ is the sum; $\lambda_3,\lambda_8$ are the two differences |

The kernel is one algebra, and one of its directions is abelian: $\mathfrak{u}(3)$ is nine-dimensional, and $B'$ is its abelian direction — the fourth-adjoint direction that survives because the strong group is a stabiliser and is therefore not broken.

And the rank does not move:

$$
\operatorname{rank}\mathfrak{su}(4)=3\ \longrightarrow\ \operatorname{rank}\mathfrak{u}(3)=3 .
$$

The breaking costs dimension and not rank: a condensate chooses a direction inside the maximal torus, so the torus survives — which is why the strong group plus one abelian factor is available as an endpoint and the block plus two weak factors is not, since the second is a rank-five statement and rank five is not reachable from rank three by any breaking at all. The weak force is therefore not a fragment of what breaks here: the right triplet arrives on the stage doublet's right index and the left triplet by the separate chiral assumption at the same scale, and that arrival is how the one-$\mathrm{SU}(4)$ model recovers the weak sector of the Standard Model.

### 5. What breaks and what does not

| object | before | after | in what sense |
| --- | --- | --- | --- |
| the group | $\mathrm{SU}(4)$, dimension $15$ | $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$, dimension $9$ | it breaks |
| the six leptoquarks | massless redundant directions | massive vectors, $M_X^2=16g_4^2v_C^2$ | heavy, not absent from the theory |
| the rank | $3$ | $3$ | it does not move |
| the strong group | inside the fifteen | a stabiliser factor | it survives, and survives exactly |

The sentence to keep: the primordial force breaks into the strong group and one abelian factor, and the price of the breaking is six vectors at $32v^2$ and six real scalars absorbed — everything else, the rank, the spatial block, the abelian direction, the vacuum, is unchanged. And the sentence that must not be written: the leptoquarks are destroyed and their debris becomes the weak force — every member of the sextet has $Q=\pm\tfrac23$, so no combination of them reaches $Q=\pm1$, and the breaking produces the strong group, one abelian factor and six heavy vectors; it does not produce a weak doublet.

### 6. The restructuring is a statement about the vacuum, not the theory

Nothing here removes a generator from the model: the fifteen arrays are the same fifteen above and below, and what changes is which of them the ground state commutes with — a condensate is a property of the vacuum, so the restructuring is a property of one phase and not of the Lagrangian, which is one $\mathrm{SU}(4)$ theory at every scale.

What would restore the symmetry, stated as a reading and not as a result: three routes do it — a temperature of order $M_{\mathrm{VR}}$, a field excursion carrying the scalar to the origin, or a region in which the scalar never condensed — and the corpus derives none of the three, because the scalar potential is not in it. The observable is the sextet: no generator of $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ carries a quark into a lepton, triality and $B-L$ both being conserved by the residual group, so a leptoquark seen is not a particle added to the model but one of the fifteen acting — and the null searches bound $M_{\mathrm{VR}}$ from below, that bound being the statement that the unbroken phase has not yet been reached.

## Five-Sentence Summary

1. One diagonal direction $iD=\operatorname{diag}(-3i,i,i,i)$ acts on the fifteen arrays with spectrum $0^9\oplus(-4i)^3\oplus(+4i)^3$, so nine commute with it and six do not.
2. The kernel is $\mathfrak{u}(3)=\mathfrak{su}(3)_c\oplus\mathfrak{u}(1)_{B-L}$, and the $\pm4i$ eigenspace is exactly the leptoquark sextet with $B-L=\pm\tfrac43$ and $Q=\pm\tfrac23$.
3. The six are eaten, $15-9=6$ real components from a sixteen-component scalar, and become heavy with $M^2=32v^2$, the physical form $16g_4^2v_C^2$ with $v_C=\sqrt2v/g_4$.
4. The breaking removes six directions and keeps the rank at $3=2+1$, so the strong group survives as a stabiliser with one abelian factor.
5. Nothing is removed from the theory, the fifteen being read through a vacuum that commutes with nine of them, and no combination of the sextet can reach $Q=\pm1$.

## One-Sentence Version

The adjoint action of one diagonal direction splits the fifteen into nine massless and six heavy, and the six heavy ones are the leptoquarks at $32v^2$ — a breaking that costs dimension, keeps the rank and cannot make a weak doublet.

## What This Simplification Omits

- The checks table of fourteen recomputed statements, the "distinctions easy to lose" list, the summary, the notation table and further reading; the general-vacuum section; the worked adjoint-action derivation of the spectrum; the discussion of the ten scalar components' identities.

Kept: the three boxed displays; the "not established" para; both readings of breaking; the unbroken-phase masslessness with fifteen massless vectors; the condensate as a line in the centre; the sextet's plane span and dimension; the triplet/antitriplet split with both charges; the $15-9=6$ count; the sixteen-component ledger $16=6+10$ with the representation argument; the eaten-not-destroyed remark; the mass-matrix formula; the $32=2\times4^2$ reading; the plane table; the $16g_4^2v_C^2$ normalisation with $\Delta d$, the trace convention and the $\tfrac12$; the $v_C=\sqrt2v/g_4$ conversion; the symbolic-couplings caveat; the nine-row census table; $\mathfrak{u}(3)$ with $B'$; the rank chain; the cost-dimension-not-rank argument with the rank-five remark; the four-row table; the sentence to keep and the sentence not to write; the vacuum-not-theory paragraph; the three restoration routes; the sextet-observable paragraph with triality and $B-L$.
