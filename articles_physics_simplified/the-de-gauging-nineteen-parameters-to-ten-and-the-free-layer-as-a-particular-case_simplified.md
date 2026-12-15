# __De-Gauging: Nineteen Parameters to Ten, and the Free Layer as a Particular Case (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Sending every internal coupling to zero along a correlated path leaves the free layer, and it is a particular case of the complete Lagrangian rather than a corner of the approximation lattice:

$$
\kappa\to0\ \text{along}\ v\to\infty:\qquad 49\to29\ \text{rows},\quad 53\to0\ \text{vertices},\quad 20\to10\ \text{blocks},\quad 19\to10\ \text{parameters}.
$$

The lattice's six coordinates are expansions — a ratio taken small, a series truncated, an error a power of the ratio — while de-gauging is a specialisation: nothing is small, no series is truncated, and the "error" is the size of the interaction one has chosen to call zero. A move that changes nineteen cannot be a corner of the structure nineteen defines: de-gauging sets couplings to zero, and a coupling is one of the nineteen — so it is not a discard inside the theory but a change of the theory's parameter space, and the two kinds must be kept apart on the page and not only in the reader's head.

The general case has a name that carries an order: the display is the dimension-four term of the SMEFT Lagrangian, so the free layer is a particular case of SMEFT at its leading order, reached by the ray from $\mathcal{L}^{(4)}$ and not from the tower.

## The Load-Bearing Ideas

### 1. Why the limit is a ray and not a point

The broken phase's internal couplings are $g_s$, $e$ and $\theta_W$ — or $g_s$, $g$ and $g_{\mathrm Y}$ in the symmetric parametrisation — and setting them to zero naively does keep rows 1–4 (the quadratic curvatures) and rows 13–24 (the fermion kinetics). What fails is the masses, because in this phase they are not independent:

$$
M_W=\frac{\hat g\,v}{2},\qquad M_Z=\frac{M_W}{\cos\theta_W},\qquad m_h=\sqrt{2\varpi_{\mathrm{cpl}}}\,v,\qquad m_f=\frac{y_fv}{\sqrt2},
$$

with $v$ the condensate's expectation value, $g$ and $g_{\mathrm Y}$ the gauge couplings, $y_f$ the Yukawa couplings and $\varpi_{\mathrm{cpl}}$ the quartic — at fixed $v$ and fixed $\varpi_{\mathrm{cpl}}$, sending the couplings to zero sends the masses to zero, giving a *massless* free theory: free Maxwell, free Yang–Mills, free massless Dirac, free massless Klein–Gordon. That is not the free layer, which has a free Proca equation and a free massive Dirac equation.

So the limit is not a point but a ray: send the couplings to zero and the vacuum value to infinity at fixed masses,

$$
g,\;g_{\mathrm Y},\;y_f,\;\varpi_{\mathrm{cpl}}\longrightarrow0,\qquad v\longrightarrow\infty,\qquad \text{with}\quad gv,\quad y_fv,\quad \sqrt{\varpi_{\mathrm{cpl}}}\,v\ \text{held fixed}.
$$

Every coefficient of every interaction is then a ratio of a held mass to a runaway $v$ and vanishes; the two-vector rows 48 and 49 hold because their coefficients are $M_W^2$ and $M_Z^2$ rather than $g^2$, the fermion masses hold because $m_f=y_fv/\sqrt2$ is the held combination, and the Higgs mass holds because $m_h=\sqrt2\varpi_{\mathrm{cpl}}^{1/2}v$ is held.

The order of $g$ and $v$ is the whole difference: take $g\to0$ first at fixed $v$ and the Proca mass goes with it, take $v\to\infty$ first at fixed $g$ and the theory does not exist, since $v$ is the scale of the condensate and the couplings have not been sent anywhere — only the correlated path reaches the free layer, and the path is part of the result. In the limit the condensate's expectation value is infinite and its couplings zero, so no condensate survives as a physical object: the layer has a mass parameter per field and no vacuum that produced it.

### 2. The four counts, run over all forty-nine rows

| Rows | Piece | Coefficient | Under the ray |
|---|---|---|---|
| $1$–$4$ | four curvatures | $1$ | survives, quadratically |
| $5$, $6$ | $h$ kinetic, $h$ mass | $1$, $m_h^2$ | survives |
| $7$, $8$ | $hWW$, $hZZ$ | $2M_W^2/v$, $M_Z^2/v$ | dies, $\mathcal{O}(1/v)$ |
| $9$, $10$ | $hhWW$, $hhZZ$ | $M_W^2/v^2$, $M_Z^2/2v^2$ | dies, $\mathcal{O}(1/v^2)$ |
| $11$, $12$ | $h^3$, $h^4$ | $m_h^2/2v$, $m_h^2/8v^2$ | dies, $\mathcal{O}(1/v)$, $\mathcal{O}(1/v^2)$ |
| $13$–$24$ | twelve fermion kinetics | $1$ | survives |
| $30$–$38$ | nine fermion masses | $m_f$ | survives |
| $39$–$47$ | nine $h\bar ff$ | $m_f/v$ | dies, $\mathcal{O}(1/v)$ |
| $48$, $49$ | $W$ and $Z$ masses | $M_W^2$, $M_Z^2$ | survives |

The survivors are $4+2+12+9+2=29$ and the casualties $6+5+9=20$, which add to $49$ — the check that no row was counted twice and none was missed.

The vertices do not merely shrink, they are the rows: the six gauge structures inside the curvatures are the $AAA$ and $AAAA$ terms with coefficients $g_s$, $g$ and $g^2$, and the ray sends all six to zero, while every other vertex was already a row and dies with its row, so the fifty-three is zero. The blocks follow: twenty are $47-27$, the three folded sums costing $11+8+8$, and since the ray deletes the nine $h\bar ff$ rows outright the nine blocks they carried go with them, leaving $29-11-8=10$ — the four curvatures, the two scalar rows, the two Proca rows, one folded fermion kinetic and one folded fermion mass. Rows, vertices, blocks and parameters all move together, which is the signature of a specialisation and the reason no expansion coordinate can mimic it: an expansion leaves all four fixed.

### 3. Four of the eight lines survive, and they are the four free Lagrangian types

Line 1's four quadratic curvatures become the free electromagnetic action $-\tfrac14\sum FF$; line 2 keeps only rows 5 and 6, the free Klein–Gordon action on a real scalar; line 3 keeps both Proca rows, the free Proca action; line 5 keeps rows 13–24 and 30–38, the free Dirac action; and lines 4, 6, 7 and 8 keep nothing.

No free Lagrangian type in the category is missing from the display and no surviving line lacks one — which answers a question the category raises by keeping silent: its four Lagrangians are usually listed with no statement of why four and not five, and four is the number of lines whose coefficients are masses or ones. The one mismatch is the scalar, and it is a mismatch of the field and not of the term: rows 5 and 6 give a real $h$, while the category's Klein–Gordon field is $\mathbb{B}$-valued with a complex coefficient and four real components, so the real field is a particular case of the category's and not the same object.

What the layer adds to the four — polar and momentum-space forms, propagators, the free fluid of each spin, the trivial force group — is not a row, each being a rewriting of a surviving line.

### 4. Nineteen to ten

The corpus already partitions the nineteen as nine fermion masses plus $m_h$ (ten, surviving), one scale $v$ (going to infinity and not a parameter of the layer), and eight dimensionless numbers — $g_s$, $e$, $\theta_W$, four mixing parameters and $\theta_{\mathrm{QCD}}$. Ten survive and nine do not, and the ten are the masses: a mass fixes a dispersion law, a propagator's pole and a rest frame, while a coupling fixes a vertex and the layer has none.

Two of the nine are not simply zeroed. $\theta_W$ does not become zero but stops being free: the angle is fixed by the two held masses through $M_Z=M_W/\cos\theta_W$, so in the layer $\cos\theta_W=M_W/M_Z$ is a determined ratio and not an adjustable one — the field redefinition rotating $(W_{3},B)$ into $(Z,A)$ is still available and still needed, but there is no independent number to choose. $\theta_{\mathrm{QCD}}$ does not become zero either: with $g_s\to0$ the parameter remains in the display and multiplies nothing, the same status it holds in the general display, arrived at twice.

The four mixing parameters are removed rather than set to zero, because the vertex they rotate is absent: with no charged current the flavour basis is defined only up to a rephasing of each of the twelve Dirac fields, so the four are coordinates of a rotation no surviving term sees — a redundancy of the description and not a parameter of the theory. And the layer prints twelve masses and counts ten independent ones, the two extra being the ones the relations $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$ used to tie: the relations do not disappear, they lose their content.

De-gauging composes with the six coordinates rather than replacing them — each corner is a place to stand, and de-gauging is the arrow from the general display to the free layer drawn at that place, giving one particular case per corner, and they are not the same case.

## Five-Sentence Summary

1. De-gauging is a specialisation rather than a corner: it changes the parameter count, which no expansion coordinate can do.
2. The limit must be a ray — couplings to zero with $v$ to infinity at fixed $gv$, $y_fv$ and $\sqrt{\varpi_{\mathrm{cpl}}}\,v$ — because at fixed $v$ the masses would vanish with the couplings.
3. The ray keeps twenty-nine rows and kills twenty, zeroes fifty-three vertices, reduces twenty folded row groups to ten, and reduces the five spin blocks to four.
4. Four of the eight lines survive, and they are exactly the four free Lagrangian types, with the real scalar a particular case of the category's $\mathbb{B}$-valued Klein–Gordon field.
5. Nineteen parameters become ten masses, with $\theta_W$ surviving as a determined ratio, the mixing removed as redundancy, and $\theta_{\mathrm{QCD}}$ multiplying nothing.

## One-Sentence Version

Along the ray that takes the couplings to zero and $v$ to infinity at fixed masses, the general display becomes the free layer — twenty-nine rows, no vertices, ten blocks and ten masses — which makes de-gauging a specialisation and not an expansion.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the printed Lagrangian of the layer, the two-step field-content closure, the composition with each individual corner, the section on what the layer cannot do, and the cross-references to the census, lattice, SMEFT, unitary-gauge and free-layer articles.

Kept: the claim with the full boxed count chain; the specialisation-versus-expansion table's content in prose; the not-a-corner argument; the SMEFT-order qualification; the four mass relations; the massless-theory failure; the full ray with all held combinations; the order-matters argument; the condensate remark; the complete nine-row fate table; the $29=4+2+12+9+2$ and $20=6+5+9$ sums; the vertex and block reductions with $29-11-8=10$; the all-four-move-together signature; the four surviving lines and their free types; the why-four answer; the real-versus-$\mathbb{B}$-valued scalar mismatch; the partition of the nineteen with all three column counts; the $\theta_W$, $\theta_{\mathrm{QCD}}$ and mixing treatments; the twelve-masses-ten-parameters arithmetic; and the composition remark.
