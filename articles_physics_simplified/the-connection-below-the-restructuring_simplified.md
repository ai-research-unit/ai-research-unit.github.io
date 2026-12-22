# __The Connection Below the Restructuring: Three Pieces, Three Couplings, and One Relation from Orthogonality (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-connection-below-the-restructuring.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The one covariant derivative is not rewritten when the group breaks but *restricted* — fifteen connections and one $g_4$ above $M_{\mathrm{VR}}$, twelve connections and three couplings in between, nine massless connections and two couplings below $M_W$ — and hypercharge's coupling is not a fourth input but a combination, $1/g_Y^2=1/g_R^2+1/(2g_{B-L})^2$, with the factor of two being the same $\tfrac12$ that appears in $Y=T_{3R}+\tfrac12(B-L)$.

$$
D_{\imath}=\partial_{\imath}-ig_s\sum_a G_{a,\imath}T_a-ig\sum_a\frac{\tau_a}{2}W_{a,\imath}-ig_YYB_{\imath},
$$

with $a=1,\dots,8$ for the strong group and $a=1,2,3$ for isospin.

$$
g_s=g_4,\qquad g=g_L,\qquad \frac{1}{g_Y^2}=\frac{1}{g_R^2}+\frac{1}{(2g_{B-L})^2},\qquad \frac{1}{e^2}=\frac{1}{g^2}+\frac{1}{g_Y^2},\qquad \tan\theta_W=\frac{g_Y}{g}.
$$

The single idea: the couplings belong to the factors, and the factors change exactly once — at $M_{\mathrm{VR}}$, where one group becomes four. What the article does not establish: no numerical value — $g_4$, $g_L$, $g_R$ are symbols here, and the running that would give them values is a separate article.

## The Load-Bearing Ideas

### 1. One derivative at the top

$$
D_{\imath}=\partial_{\imath}-ig_4A_{A,\imath}T_A,\qquad A=1,\dots,15,
$$

with $T_A$ the fifteen anti-Hermitian generators of $\mathfrak{su}(4)$ — no $W$, no $V$, no $\tau_a$, no $\sigma_a$, since none of those exists above the restructuring.

Fifteen connections, because there are fifteen generators; one coupling, because there is one simple factor. A simple group has one coupling by definition: the generators of $\mathrm{SU}(4)$ cannot carry different couplings without breaking the invariance that makes them a basis of one algebra.

Why *fifteen and one* matters: any statement that separates couplings above $M_{\mathrm{VR}}$ — *the leptoquark coupling is different from the gluon coupling*, *the weak coupling is a second parameter* — is false, because there is one parameter. Below $M_{\mathrm{VR}}$ the four factors are not equal in status: the strong group and $B-L$ are subalgebras of the algebra that carried $g_4$, so their couplings are $g_4$ by inheritance, exactly; the weak pair is not a subalgebra — it is born at $M_{\mathrm{VR}}$ with the index, and its two couplings are free parameters whose equality to $g_4$ is the corpus's threshold assumption and not a derivation.

The reality condition: each connection is real, each generator anti-Hermitian in the physicists' convention or Hermitian with the $i$ absorbed, and the whole expression is anti-Hermitian, $D^{\dagger}=-D$ — which is what makes $D_{\imath}$ a derivative rather than a field, and why the algebra's anti-Hermitian subspace is the one that carries the connection.

### 2. The same derivative in the residual basis

No new object: a change of basis, applied twice, and the restriction is exact.

After $M_{\mathrm{VR}}$, split the fifteen into the eight $\mathfrak{su}(3)$ directions, the one $B-L$ direction and the six leptoquark directions:

$$
g_4A_AT_A\ \longrightarrow\ g_4\sum_a G_aT_a+g_4B\,T_{15}+g_4\Bigl(\sum_a X_{a,\imath}T_{a,t}+\text{h.c.}\Bigr),
$$

with $T_{a,t}$ the six mixed generators — the gluon and $B-L$ pieces residual, the mixed piece heavy. All three carry the same $g_4$: the split is a split of generators, not of couplings.

The weak pieces are not a split of the fifteen: they are new connections, appearing because the two copies of $\mathrm{SU}(2)$ arrive at $M_{\mathrm{VR}}$ with the index the breaking object carries. So the derivative below $M_{\mathrm{VR}}$ is the restriction of the one above it plus six connections whose couplings are not inherited — $g_L$ and $g_R$ are free parameters, matched to $g_4$ only by the threshold assumption — while the six mixed generators are a different object: inside the fifteen, the ones that became heavy, with coupling $g_4$ like the rest.

At $M_{\mathrm{VR}}$ the right triplet splits into a surviving $\mathrm{U}(1)_R$ and two heavy directions, and the surviving piece combines with $B-L$ into hypercharge:

$$
g_4B\,T_{15}+g_RV_{3}\frac{\sigma_{3}}{2}\ \longrightarrow\ g_YB'Y+g_R(\text{heavy neutral}),
$$

with $B'$ the hypercharge field and the heavy neutral the combination orthogonal to it; the mixing angle is fixed by the two couplings, not chosen.

After $M_W$ the left triplet splits into the surviving $\mathrm{U}(1)$ and two heavy directions, and the neutral fields mix again:

$$
gW_{3}\frac{\tau_{3}}{2}+g_YB'Y\ \longrightarrow\ eAQ+g(\text{heavy neutral}),
$$

with $Q=T_{3L}+Y$ and $A$ the photon, and the angle here $\theta_W$.

The observation: in all three lines the heavy field sits in the same bracket as the light one, because both come from the same derivative — the difference between them is not their origin but whether they annihilate the vacuum.

### 3. What each piece multiplies

Three pieces, three modules; a coupling without a module is a number, and a piece with a module is a physical statement.

| piece | coupling | algebra | multiplies | acts on |
| --- | --- | --- | --- | --- |
| gluon | $g_s=g_4$ | $\mathfrak{su}(3)$ | the triplet index of every non-singlet field | $\mathbb{C}^3$ |
| weak | $g=g_L$ | $\mathfrak{su}(2)_L$ | the $L$ doublet index, and only on left fields | $\mathbb{C}^2_L$ |
| hypercharge | $g_Y$ | $\mathfrak{u}(1)_Y$ | the number $Y$ of every field | the whole generation |

The strong piece multiplies nothing but the triplet index: it is blind to flavour, to the value and to the lepton line — in indices $(T_a)_{ij}$ with $i,j\in\{r,g,b\}$ and no other free index. The left piece multiplies the doublet index and is absent on right-handed fields, because the right block has no $L$ index — that absence is what *the weak interaction is chiral* means at the level of the derivative, since a right-handed singlet has no $\tau_a$ to multiply. The hypercharge piece multiplies a number, not an index, and acts on every field of the generation — which is why $Y$ can distinguish $u_R$ from $d_R$ while the strong group cannot, and why the two right-handed states degenerate above $M_{\mathrm{VR}}$ split below it.

The three heavy pieces, for contrast: the leptoquark piece multiplies a triplet index and a lepton index at once; the $W_R$ piece multiplies only the $R$ index; the heavy neutral pieces multiply the two combinations orthogonal to $Y$ and to $Q$ — none appears in the table because none survives.

### 4. The three couplings and the two matching relations

The one relation that is an equality: $g_s=g_{B-L}=g_4$ at the matching scale, because $\mathfrak{su}(3)$ and the $B-L$ direction are subalgebras of $\mathfrak{su}(4)$ — the generators are literally the same generators, so no normalisation enters. The weak pair is not in this class: $\mathrm{SU}(2)_L$ and $\mathrm{SU}(2)_R$ are not subalgebras of $\mathrm{SU}(4)$, they arrive with the index, so $g=g_L$ below $M_{\mathrm{VR}}$ names a free parameter whose equality to $g_4$ is the threshold assumption.

The second relation is a combination: hypercharge is $Y=T_{3R}+\tfrac12(B-L)$, so the field $B'$ is a unit vector in the plane of the two neutral fields, and its component along each is fixed by the coupling:

$$
A_R=\frac{g_Y}{g_R}B',\qquad A_{B-L}=\frac{g_Y}{2g_{B-L}}B',\qquad A_R^2+A_{B-L}^2=B'^2,
$$

and dividing through by $B'^2$ gives $g_Y^2/g_R^2+g_Y^2/(2g_{B-L})^2=1$, hence $1/g_Y^2=1/g_R^2+1/(2g_{B-L})^2$.

The factor of two is the same $\tfrac12$: it is the $\tfrac12$ in $Y=T_{3R}+\tfrac12(B-L)$, passing through the orthogonality of the two fields — and a reader who writes $g_Y^{-2}=g_R^{-2}+g_{B-L}^{-2}$ has normalised $B-L$ by its half-charge. The same construction one step later gives

$$
\frac{1}{e^2}=\frac{1}{g^2}+\frac{1}{g_Y^2},\qquad e=g\sin\theta_W=g_Y\cos\theta_W,\qquad \tan\theta_W=\frac{g_Y}{g},
$$

and the angle is a rotation of the basis, not a coupling.

The unification statement: the model's threshold assumption is $g_4=g_L=g_R$ at one scale — that single equation is what makes the chain a unification rather than a product of three independent theories, and it is also the assumption that the running fails to reproduce.

### 5. Why the couplings are not independent

The relation: $g_Y$ is determined by $g_R$ and $g_{B-L}$ at the matching scale, so the coupling is not carried below $M_{\mathrm{VR}}$ — the low-energy theory has three where the group at the restructuring had four.

The counting:

| stage | factors | independent couplings |
| --- | --- | --- |
| above $M_{\mathrm{VR}}$ | $\mathrm{SU}(4)$ | $g_4$ |
| at $M_{\mathrm{VR}}$ | $\mathrm{SU}(3)$, $\mathrm{U}(1)_{B-L}$, $\mathrm{SU}(2)_L$, $\mathrm{SU}(2)_R$ | $g_s$, $g_{B-L}$, $g_L$, $g_R$ |
| between $M_{\mathrm{VR}}$ and $M_W$ | $\mathrm{SU}(3)$, $\mathrm{SU}(2)_L$, $\mathrm{U}(1)_Y$ | $g_s$, $g$, $g_Y$ |
| below $M_W$ | $\mathrm{SU}(3)$, $\mathrm{U}(1)_{\mathrm{em}}$ | $g_s$, $e$ |

The count runs $1\to4\to3\to2$: it jumps at $M_{\mathrm{VR}}$ and falls twice, and the jump is the point — one factor becoming four leaves four couplings where there was one. They are four values at the threshold, not four independent inputs, and two of them, $g_s$ and $g_{B-L}$, are fixed by inheritance rather than assumed — a counting that reads the four factors back above $M_{\mathrm{VR}}$ gets the first step wrong, and wrong in the direction of more parameters than the model has.

The consequence for a fit: a fit to the low-energy data determines $g$ and $g_Y$, and the model then predicts $g_R$ and $g_{B-L}$ through the relation, given the scale — that prediction is the model's content, and it is the one the running tests.

### 6. What is left out, and where it goes

The heavy pieces are removed, not deleted. Below $M_{\mathrm{VR}}$ the leptoquark piece is absent from the derivative: fields coupled by it are no longer coupled — the lepton and the quark do not share a connection, and the local symmetry that would have related them is gone. The removal leaves operators: four-fermion terms with coefficients $\sim g_4^2/M_X^2$, which is why the leptoquarks can be bounded without being produced.

## Five-Sentence Summary

1. Above $M_{\mathrm{VR}}$ there is one derivative, fifteen connections and one coupling $g_4$, because a simple group has one coupling by definition.
2. Below it the derivative is restricted: the fourteen-to-eight split leaves the gluon and $B-L$ pieces, the six mixed generators go heavy, and six weak connections arrive with the index, their couplings free.
3. $g_s=g_{B-L}=g_4$ by inheritance, while $g_L$ and $g_R$ are matched to $g_4$ only by the threshold assumption $g_4=g_L=g_R$ at one scale.
4. Hypercharge's coupling follows from orthogonality, $1/g_Y^2=1/g_R^2+1/(2g_{B-L})^2$, with the $\tfrac12$ carried over from $Y=T_{3R}+\tfrac12(B-L)$, and $1/e^2=1/g^2+1/g_Y^2$ with $\tan\theta_W=g_Y/g$.
5. The independent couplings run $1\to4\to3\to2$, and the removed heavy pieces leave four-fermion operators of coefficient $\sim g_4^2/M_X^2$.

## One-Sentence Version

One derivative, restricted rather than rewritten: fifteen connections and one $g_4$ above $M_{\mathrm{VR}}$, four couplings at it of which two are inherited, three in between with hypercharge fixed by orthogonality, and two below $M_W$.

## What This Simplification Omits

- The checks table, the summary of notation, further reading and the distinctions section; the cross-references to the matching, rank-five, restructuring, heavy-sector, one-coupling, Weinberg-angle and leptoquark-bound articles; and the generic covariant-derivative construction.

Kept: the claim and both boxed displays; the single idea and the no-numerical-value qualification; the top derivative with all fifteen generators and the absent fields; the simple-group argument; the below-$M_{\mathrm{VR}}$ status asymmetry between inherited and arriving couplings; $D^{\dagger}=-D$ and the anti-Hermitian subspace; the $M_{\mathrm{VR}}$ split display with all three pieces at the same $g_4$; the new-connections statement; the $M_{\mathrm{VR}}$ and $M_W$ combination displays with $B'$, $Q$, $A$ and $\theta_W$; the heavy-in-the-same-bracket observation; the three-piece table with all couplings, algebras, modules and dimensions; the triplet-index, doublet-index and number readings with the $u_R$/$d_R$ remark; the three heavy pieces; the inheritance argument for $g_s$ and $g_{B-L}$; the component orthogonality display and the divided relation; the factor-of-two and half-charge warning; the electromagnetic relations with $e=g\sin\theta_W=g_Y\cos\theta_W$; the threshold assumption $g_4=g_L=g_R$ and its failure under running; the $1\to4\to3\to2$ table and the four-values-not-four-inputs warning; the fit consequence; and the removal leaving $g_4^2/M_X^2$ operators.
