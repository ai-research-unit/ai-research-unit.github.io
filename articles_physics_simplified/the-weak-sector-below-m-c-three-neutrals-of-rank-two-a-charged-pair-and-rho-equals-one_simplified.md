# __The Weak Sector Below $M_{\mathrm{VR}}$: Three Neutrals of Rank Two, a Charged Pair, and $\rho=1$ at Tree Level (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.

**Model coupling normalization.** The primordial and left–right model couplings $g_4$, $g_L$ and $g_R$ are rationalized amplitude gauge couplings, with $\alpha_i=g_i^{2}/(4\pi)$ (the same convention as QCD's $\alpha_s=g_s^{2}/(4\pi)$). They are distinct from the corpus unrationalized electromagnetic charge symbols $e,g,g_{\mathrm Y}$ and therefore do not take the hat used in the Standard Model amplitude conversion; every mass display using $g_4$, $g_L$ or $g_R$ is already in this model amplitude normalization.


----> <a href="../articles_physics/the-weak-sector-below-m-c-three-neutrals-of-rank-two-a-charged-pair-and-rho-equals-one.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Below the restructuring, seven weak vector fields — three neutral and two charged pairs — are acted on by two vacua, and the answer is one line per half: the neutral half is a $3\times3$ matrix of rank two, leaving one null direction (the photon) and two masses, $\tfrac25g^2v^2$ and $\tfrac58g^2v_C^2$, while the charged half is diagonal because each vacuum carries one weak index and no field carries both, giving $M_W^2=\tfrac14g_L^2v^2$ and $M_{W_R}^2=\tfrac14g_R^2v_C^2$; the two halves are one article because they meet in one number, $\rho=M_W^2/(M_Z^2\cos^2\theta_W)$, which is exactly $1$ at tree level for that same reason.

What the article is not: it does not fix a coupling, does not compute beyond tree level, and does not derive the weak factors from the fifteen — their arrival at $M_{\mathrm{VR}}$ — the right triplet with the stage doublet's right index, the left triplet by the separate chiral assumption — the one postulate of [Rank Five From Three](../articles_physics/rank-five-from-three-the-weak-factors-as-a-condensate-index.html), is how the primordial $\mathrm{SU}(4)$ model recovers the weak sector; and it does not claim these seven vectors are generators of the model — the fifteen are nine massless and six at $32v_C^2$, and every field here is counted below the restructuring.

## The Load-Bearing Ideas

### 1. Seven fields, three neutral by necessity

Above the restructuring there is one factor $\mathfrak{su}(4)$, of rank three and dimension fifteen; below it the weak sector is seven real vector fields, and six of them arrive — the right triple $W_R$ with the doublet index of $\Delta_R$, the left triple $W_L$ by the separate chiral assumption — while the seventh is $B'\equiv A_{15}$, the model's own fifteenth Cartan, which was there all along. None of the six is a generator of the model; $B'$ is.

Neutral connections are those with $Q=0$ (the electric charge): $W_{L,3}$, $W_{R,3}$, and the $\mathrm{SU}(4)$ Cartan direction that survives the first breaking — the other two $\mathrm{SU}(4)$ Cartans, $T_{c,3}$ and $T_{c,8}$, are neutral but belong to the spatial block and never mix, because the strong group is unbroken. So the mixing sector is exactly three fields, and none of them is one of the scalar sector's neutral states. Before the first breaking the neutral sector is one-dimensional, the corner $B'$; the weak Cartans do not exist yet.

### 2. The neutral matrix: rank two, one null direction

Why they mix: the first vacuum, along the unit line, is annihilated by $Y=T_{3R}+\tfrac12(B-L)$ (hypercharge) and the second, along the doublet direction, by $Q=T_{3L}+Y$ — two conditions on three fields leave exactly one direction, and that direction is the photon. With the two vacuum vectors written in the basis of couplings,

$$
\mathcal{M}^2=v_C^2\,a_1a_1^{\mathsf T}+v^2\,a_2a_2^{\mathsf T},\qquad a_1=\bigl(0,\tfrac12,-\sqrt{\tfrac38}\bigr),\qquad a_2=\bigl(-\tfrac12,0,\sqrt{\tfrac38}\bigr),
$$

where the entries are the eigenvalues of $(T_{3L},T_{3R},T_{15})$ on the field that takes the vev, $T_{15}$ being the Cartan normalised by $\operatorname{tr}(T_{15})^2=\tfrac12$ and hence $B-L=\sqrt{8/3}\,T_{15}$. So $a_1$ is the lepton line — $T_{3R}=+\tfrac12$, $B-L=-1$, hence $T_{15}=-\sqrt{3/8}$ — and $a_2$ is the lower component of the electroweak doublet $H$ — $T_{3L}=-\tfrac12$, $T_{3R}=0$, $B-L=+1$, hence $T_{15}=+\sqrt{3/8}$.

The two annihilations fix the relative signs: hypercharge is unbroken on the first vacuum, and both vacua must leave the photon massless under $Q=T_{3L}+T_{3R}+\tfrac12(B-L)$, which in this normalisation is the vector $(1,1,\sqrt{2/3})$ — giving $0+\tfrac12+\sqrt{2/3}\cdot(-\sqrt{3/8})=0$ on $a_1$ and $-\tfrac12+0+\sqrt{2/3}\cdot\sqrt{3/8}=0$ on $a_2$. The two vectors are antiparallel in their $B-L$ components and parallel in nothing else, which is why they stay independent and the rank stays two; only the products $a_ia_i^{\mathsf T}$ enter, so an overall sign of each $a_i$ is free but the relative signs are not.

The rank: a sum of two rank-one matrices has rank at most two, so at least one zero eigenvalue, and exactly one because $a_1$ and $a_2$ are independent, with $a_1\cdot a_2=-\tfrac38v_Cv\neq0$. So there is one massless neutral and two massive, always, for any two independent neutral vacua — a frame with two neutral vacua and no massless neutral would violate this, and that is the structural reason the photon is not optional.

### 3. The photon is a mixture, not a factor

The unbroken abelian factor at the end of the chain is generated by $B'$, but the photon is not $B'$: it is the combination of $W_{L,3}$, $W_{R,3}$ and $B'$ that annihilates both vacua, with coefficients the null vector of the mass matrix,

$$
a_1\times a_2\ \propto\ \bigl(\sqrt{\tfrac38},\sqrt{\tfrac38},\tfrac12\bigr)\qquad\Longrightarrow\qquad A_{\imath}\ \propto\ W_{3,L,\imath}+W_{3,R,\imath}+\sqrt{\tfrac23}\,B'_{\imath},
$$

that is $(1,1,\sqrt{2/3})$ up to an overall sign no measurement can fix; the third component is fixed by the normalisation of $T_{15}$ and by nothing dynamical. The pattern holds for any couplings, since it is a rank statement about a sum of two rank-one matrices: only the numerical size of each coefficient moves with the couplings.

### 4. The two massive neutrals

The light neutral lands on the Standard Model relation, $M_Z^2=\tfrac14(g_L^2+g_Y^2)v^2$; at equal couplings, with $g_Y^2=\tfrac35g^2$ from the matching relation, the predicted $\tfrac14(g_L^2+g_Y^2)v^2=\tfrac25g^2v^2$ and the light eigenvalue $0.4\,g^2v^2$ are the same number — which is the check, since the normalisations entering $a_1$ and $a_2$ reproduce the Standard Model's relation and not merely its group. The agreement is the leading term in $v/v_C$: the eigenvalue is $0.3986\,g^2v^2$ at $v/v_C=10^{-1}$, which is the sense in which the Standard Model is recovered below $M_{\mathrm{VR}}$ at tree level.

The heavy neutral's coefficient is $\tfrac58$:

$$
M_{Z_R}^2=\tfrac58\,g^2v_C^2,
$$

the heavy eigenvalue at $v\to0$ being $0.625\,g^2v_C^2$, and the $\tfrac58$ is nothing but $|a_1|^2=\tfrac14+\tfrac38$ — one quarter from $T_{3R}$, three eighths from the $B-L$ normalisation. At $v=0$ the matrix is rank one and the other two eigenvalues vanish, so the $Z_R$ mass is entirely $M_{\mathrm{VR}}$'s and the light neutral's entirely $v$'s; the $Z_R$ is heavier than the $W_R$ by $\sqrt{(5/8)/(1/4)}=\sqrt{5/2}\simeq1.58$ at equal couplings, and with the couplings split the squared ratio is $1+\tfrac32(g_4/g_R)^2$. These two numbers are the vacuum's and not the couplings': which multiplet component takes the vev fixes the coefficient, the scalar sector fixes the vev's normalisation, the coupling article its overall size.

### 5. The charged block is diagonal, and $\rho=1$

The charged block is spanned by $W_{+,L}$ and $W_{+,R}$, fed by two fields each with one weak index — $H$ a left doublet and right singlet, $\Xi$ the reverse — so each field gives a mass to its own pair and to nothing else, and no operator connects $W_L$ to $W_R$ at tree level:

$$
\mathcal{M}^2_\pm=\frac14\begin{pmatrix}g_L^2v^2&0\\0&g_R^2v_C^2\end{pmatrix}.
$$

The diagonality is not an assumption about numbers; it is the statement that no scalar in the content carries both indices. Hence the physical $W$ is $W_L$ exactly — the eigenvectors of a diagonal matrix are the unit vectors, so no $W_R$ admixture survives — and therefore

$$
\rho=\frac{M_W^2}{M_Z^2\cos^2\theta_W}=1
$$

at tree level with no correction to absorb; the departure from $1$ needs a scalar with both weak indices, and the measured $1.00038\pm0.00020$ says the mixing is at most of order $10^{-4}$ — a statement about the content, not a tuning. The charged masses' ratio is the leptoquark ratio, $M_X^2/M_{W_R}^2=64g_4^2/g_R^2$, with the $8$ belonging to the group and the ratio free — a test of the arrival, not a prediction of a number.

### 6. The bidoublet extension, and why it is excluded

A scalar in $(\mathbf1,\mathbf2,\mathbf2)$ carries both weak indices, so its vacuum can mix the two charged pairs and move $\rho$; the minimal content has no such field, and the section is the ledger of what adding one would cost. With $\langle B\rangle=\operatorname{diag}(\kappa,\kappa')$ and $v^2=\kappa^2+\kappa'^2$, the two diagonal entries neutral and the two off-diagonal charged, the charged block becomes

$$
\mathcal{M}^2_\pm=\frac14\begin{pmatrix}g_L^2v^2&\pm2g_Lg_R\kappa\kappa'\\ \pm2g_Lg_R\kappa\kappa'&g_R^2v^2\end{pmatrix},
$$

whose determinant is $\bigl(\tfrac{g_Lg_R}{4}\bigr)^2(\kappa^2-\kappa'^2)^2\ge0$ — vanishing exactly when $\kappa=\kappa'$, where the block is rank one with null vector $(g_R,-g_L)$. A massless charged boson is a physical catastrophe, so whatever the vacuum is, $\kappa\neq\kappa'$. At equal couplings the eigenvalues are $M^2_\pm=\tfrac14g^2v^2(1\mp\sin2\beta)$ with $\tan\beta=\kappa'/\kappa$, and the eigenvectors are $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$ at every $\beta$ — so the extension predicts a $W$ that is half $W_L$ and half $W_R$, mixing angle $\pi/4$ at equal couplings.

And that is why the minimal content has none of it: a half-right-handed $W$ is excluded by the charged-current couplings, and the same block moves $\rho=1-\sin2\beta$, which at $\beta=0.1$ is $0.8013=1-\sin0.2$ against the measured $1.00038\pm0.00020$; the measurement reads it as $\tan\beta=-(1.9\pm1.0)\times10^{-4}$, so the mixing must vanish to four orders. A bidoublet is not a variant of the minimal content but a different model; a second bidoublet adds more angles of the same excluded kind, and a $(\mathbf{15},\mathbf2,\mathbf2)$ is a different model again, whose octet components would break the strong group and lose the two-block split.

## Five-Sentence Summary

1. Below the restructuring the weak sector is seven real vectors — three neutrals $W_{L,3}$, $W_{R,3}$, $B'$ and two charged pairs — six arriving — $W_R$ with the doublet index of $\Delta_R$ and $W_L$ by the separate chiral assumption — and $B'$ being the model's fifteenth Cartan.
2. The neutral mass matrix is a sum of two rank-one pieces from two independent vacua vectors $a_1=(0,\tfrac12,-\sqrt{3/8})$ and $a_2=(-\tfrac12,0,\sqrt{3/8})$, so it has rank two and yields one massless neutral plus the masses $\tfrac25g^2v^2$ and $\tfrac58g^2v_C^2$.
3. The photon is the null combination $(1,1,\sqrt{2/3})$ and not the factor $B'$, and its direction is fixed by rank while only the coefficient sizes move with the couplings; the light eigenvalue reproduces $M_Z^2=\tfrac14(g_L^2+g_Y^2)v^2$ to $0.3986\,g^2v^2$ at $v/v_C=10^{-1}$.
4. The charged block is diagonal with $\tfrac14g_L^2v^2$ and $\tfrac14g_R^2v_C^2$ because no scalar carries both weak indices, so the physical $W$ is $W_L$ exactly and $\rho=1$ at tree level, against a measured $1.00038\pm0.00020$.
5. A bidoublet would mix the pairs at $\pi/4$, shift $\rho$ to $1-\sin2\beta$ and need $\tan\beta$ of order $10^{-4}$ to survive, so the minimal content excludes it.

## One-Sentence Version

Three neutrals and a charged pair below the restructuring give one massless photon, a light neutral at $\tfrac25g^2v^2$ and a heavy at $\tfrac58g^2v_C^2$, two unmixed charged masses, and $\rho=1$ exactly at tree level — all from the single fact that no scalar in the content carries both weak indices.

## What This Simplification Omits

- The summary, notation table, further reading, the eighteen-recomputation check list, "What the Extension Does Not Touch" beyond its summary sentence, and the corpus cross-references to the classification, photon, Weinberg-angle and scalar-content articles.

Kept: the claim with both halves' masses and the $\rho$ statement; the is-not list; the $\mathfrak{su}(4)$ dimension and rank; the six-plus-$B'$ arrival; the neutrality argument with $T_{c,3}$ and $T_{c,8}$; the three-field set and $B'\equiv A_{15}$; the pre-breaking one-dimensional remark; the hypercharge and charge annihilations; the matrix with both vacuum vectors and the $T_{15}$ normalisation; both component readings with their signs; the charge-vector test with both arithmetics; the antiparallel/parallel argument and the sign freedom; the rank proof with $a_1\cdot a_2=-\tfrac38v_Cv$; the null-vector cross product with $(1,1,\sqrt{2/3})$; the any-couplings rank argument; $M_Z^2$ with the matching $g_Y^2=\tfrac35g^2$ and $0.4$ against $0.3986$ at $v/v_C=10^{-1}$; $M_{Z_R}^2=\tfrac58g^2v_C^2$ with $0.625$, $|a_1|^2=\tfrac14+\tfrac38$, and $\sqrt{5/2}\simeq1.58$ with $1+\tfrac32(g_4/g_R)^2$; the ownership of the coefficient; the diagonal charged block with both mass terms; the eigenvectors argument; $\rho=1$ with $1.00038\pm0.00020$ and the $10^{-4}$ reading; the leptoquark ratio; the bidoublet vacuum, covariant derivative, block, determinant bound, the $\kappa\neq\kappa'$ argument, the $\sin2\beta$ eigenvalues and $\pi/4$ eigenvectors; $\rho=1-\sin2\beta$ with $0.8013$ and $\tan\beta=-(1.9\pm1.0)\times10^{-4}$; and the second-bidoublet and $(\mathbf{15},\mathbf2,\mathbf2)$ exclusions.
