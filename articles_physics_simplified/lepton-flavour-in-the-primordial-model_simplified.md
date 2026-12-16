# __Lepton Flavour in the Primordial Model: No Generator Joins Two Lines (simplified)__

----> <a href="../articles_physics/lepton-flavour-in-the-primordial-model.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** No connection vertex changes a lepton's line — the fifteen act as $X\otimes\mathbb{1}_2$, and every array either annihilates the temporal line $\mathbb{C}e_t$, multiplies it by a phase, or sends it into the three spatial lines and never back to itself with a different label — so the model fixes the leptoquark operator exactly and leaves lepton-flavour change undecided, because it has no generation to change.

Two sentences that are easy to confuse, and the article keeps them apart.

- In this model, nothing turns the lepton. The statement is exact, it is a computation on the fifteen, and it does not depend on any coupling.
- Below $M_{\mathrm{VR}}$, a matrix decides. The channel $K_L\to\mu e$ needs a vertex that carries a generation index, and this model has no generation index at all: it has one generation, counted twice.

What the model does fix: the six leptoquarks, their charges, their mass, the equality of the two values' coefficients, the group factor of one, the $\Delta F=0$ contact term that certainly exists, the selection rule that picks $K_L$ over $K_S$, and the fourth-power shape of the rate. It does not fix whether a lepton can change generation, because it has no generation to change.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Model coupling normalization.** The primordial and left–right model couplings $g_4$, $g_L$ and $g_R$ are rationalized amplitude gauge couplings, with $\alpha_i=g_i^{2}/(4\pi)$ (the same convention as QCD's $\alpha_s=g_s^{2}/(4\pi)$). They are distinct from the corpus unrationalized electromagnetic charge symbols $e,g,g_{\mathrm Y}$ and therefore do not take the hat used in the Standard Model amplitude conversion; every mass display using $g_4$, $g_L$ or $g_R$ is already in this model amplitude normalization.

Why the distinction matters: the bound $M_X\gtrsim7.52\times10^{-15}$ is quoted in the literature as the model's strongest statement, and it is not a prediction and not a bound of this model — it is a two-generation channel with the mixing matrix set to one, and it should be quoted as an assumption.

## The Load-Bearing Ideas

### 1. What the model fixes

Integrating out the sextet at tree level gives one four-fermion operator per value:

$$
\frac{g_4^2}{2M_X^2}\Bigl[\sum_{\imath}\varepsilon_{\imath}(\bar q\,\mathbf{g}_{\imath}P_L\ell)(\bar q'\,\mathbf{g}_{\imath}P_L\ell')+(L\to R)\Bigr].
$$

One coupling, so the two values come with equal coefficients, and that equality is exact here: the quartet and the conjugate quartet are made local by the same $g_4$. There is no $LR$ term, because an $LR$ term would need a scalar that carries both values, and $\Xi$ couples $\bar\xi\xi$ of one value.

The group factor is one: the quark legs sit on one spatial line, the leptoquark propagator is diagonal in the line index, and there is no sum over the triplet index to make — a group factor of three would need the two vertices on different spatial lines, which is a different diagram.

The mass of the exchanged boson is not free: the sextet's mass is $M_X^2=32v^2$ from the adjoint mass matrix, that is $16g_4^2v_C^2$ in the physical normalisation $\Xi_0=v_CD$, so the operator's coefficient is $g_4^2/(2M_X^2)=1/(32v_C^2)$ — the coupling cancels and only the condensate survives; a reader who wants a heavy leptoquark has to want a large $v$.

And the $\Delta F=0$ term exists and is unobservable: the diagonal part of the operator shifts the short-distance $d$–$e$ and $s$–$\mu$ couplings by a relative amount of order $(v/M_X)^2=1/32$, and no measurement reaches it, because the same operator's off-diagonal part is what the experiments are built to see and the diagonal part is a renormalisation of a coupling.

### 2. Why no generator joins the two copies

The split is temporal against spatial:

$$
\mathbf{4}=\mathbb{C}e_t\oplus B_V,\qquad B_V=\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\},
$$

and the fifteen act on the two parts in three ways.

| family | on $\mathbb{C}e_t$ | on $B_V$ | can it change a lepton's line |
| --- | --- | --- | --- |
| spatial planes, $\mathfrak{su}(3)$ Cartan ($8$) | $0$ | acts as $\mathfrak{su}(3)$ | no |
| corner $iD$ ($1$) | $-3i$ times itself | $+i$ times itself | no, a phase |
| mixed planes ($6$) | into $B_V$ | into $\mathbb{C}e_t$ | yes, but into a quark |

The third row is the whole of the model's lepton physics: a mixed plane sends a lepton to a quark and never to a lepton, so the only lepton-number-changing vertices are leptoquark vertices, and they change $B-L$ by $\mp\tfrac43$, which is a change of species and not of generation.

The reason is a count of entries: each of the fifteen has at most one entry in the $t$ row and the $t$ column together, except the corner, which has one entry in each and no off-diagonal entry at all — so the space of generators that act within $\mathbb{C}e_t$ is one-dimensional, spanned by $D$, and one dimension cannot produce a second lepton.

There is no second index to help: the algebra is simple, so the only matrix commuting with all fifteen is a multiple of the identity, and no generator joins one cell to another within a line — the statement $[Y,X]=0\Rightarrow Y\propto\mathbb{1}_4$ — and two leptons that differ only in the copy index are the two members of a doublet, not two generations.

### 3. The matrix that would have to exist

A flavour-changing channel needs two matrices that disagree, and this phase has one coefficient and no index for a matrix: the Yukawa sector is one number $y$, and the mass matrix is $y\,vD_{\imath}\delta_{\imath\jmath}$ — a multiple of one diagonal in the quartet index. Two sectors would need two matrices; one number is aligned with itself by construction, so the mixing is the identity and the phase is absent.

The ratio that follows is wrong at the traceless point, and the honest statement is narrower than *falsified*: $m_\ell=3m_q$ there, against a measured $m_e/m_d=0.109$ — wrong by a factor $27$ — and the sign is wrong, not merely the size: $\kappa=(\tau-3)/(\tau+1)$ exactly, the data need $\tau>2.2$, and every minimum of the potential has $\tau<0$, so $\lvert m_{\ell}/m_{q}\rvert\ge2.1$ with the lepton entry of opposite sign — a metastable branch reaches the measured magnitude only by sitting $2.1\,\mu_{\Xi}^{2}$ above the vacuum — so a second matrix below $M_{\mathrm{VR}}$ is what would be needed; the corpus does not write that second matrix, and an article that pretends otherwise is inventing a coefficient.

| statement | status |
| --- | --- |
| no connection vertex changes a lepton's generation | exact in this model, by the table above |
| the leptoquark operator's the two values have equal coefficients | exact, one coupling |
| the group factor is one | exact, one spatial line |
| $M_X^2=32v^2$ | exact, the adjoint mass matrix |
| whether $K_L\to\mu e$ occurs at all | undecided: it needs a matrix this model does not have |
| the size of the mixing | not computed anywhere in the corpus |
| a bound on $M_X$ from the kaon system | conditional on an assumed mixing |

### 4. What a mixing would change, if a successor supplies one

$$
\Gamma(K_L\to\mu e)=\frac{g_4^4\,\lvert U_{de}U_{s\imath}\rvert^2f_K^2m_\mu^2m_K}{128\pi\,M_X^4}.
$$

At $M_X=8.17\times10^{-15}$ with $|U_{de}U_{s\imath}|=1$ this is $3.5\times10^{-12}$, against a measured limit of $4.7\times10^{-12}$ — the corner of parameter space where the matrix is maximal sits at the limit, and that is why the number $7.52\times10^{-15}$ is quoted: it is the floor the maximal assumption produces, and a floor on an assumption.

If the matrix is the identity, every channel is zero: $K_L\to\mu e$, $K_S\to\mu e$, $\mu\to e\gamma$, $\mu\to eee$ and $\mu$–$e$ conversion would all vanish at tree level, and no kaon or muon measurement would constrain $M_X$ at all.

The four powers are the part that does not depend on the assumption: the rate falls as $M_X^{-4}$ whatever the matrix is, because the operator is dimension six and the exchanged field is one — a reader who remembers the power has remembered the model's contribution, and a reader who remembers the bound has remembered an assumption.

### 5. What survives regardless

The selection rule: for a pseudoscalar meson only the axial part of the operator acts, because the vector matrix element vanishes by parity,

$$
\langle0\rvert\bar d\mathbf{g}_{\imath}s\lvert K_{0}\rangle=0,
$$

so the $K_L$ channel is the one that exists and the $K_S$ channel is suppressed by $|\epsilon_K|^2\sim10^{-20}$ — a statement about the operator's Lorentz structure and not about its coefficient.

The group factor of one: two vertices on one spatial line, a propagator diagonal in the line index, and no sum, so the amplitude carries no $N_c$ and no $1/N_c$. The $\Delta F=0$ contact term: it exists whatever the mixing is, it shifts the $d$–$e$ and $s$–$\mu$ couplings by a relative $(v/M_X)^2=1/32$, and it is invisible. The absence of a lepton–lepton vertex: no operator built from the fifteen joins two lepton lines, at any order in $g_4$, because no product of the fifteen can produce an entry in the lepton line's off-diagonal position — the lepton line is one-dimensional and the generators that act inside it are one.

## Five-Sentence Summary

1. No vertex of the fifteen moves a lepton into a lepton: the spatial planes and the corner do not, and the mixed planes send it into a quark.
2. The generators acting inside $\mathbb{C}e_t$ span one dimension, so a second lepton cannot be produced, and the absent index is a doublet slot rather than a generation.
3. The integrated sextet gives one operator with equal chiral coefficients, group factor one, and coefficient $g_4^2/(2M_X^2)=1/(32v_C^2)$.
4. One Yukawa matrix means the mixing is the identity and every flavour-changing channel vanishes, so the $7.52\times10^{-15}$ bound rests on an assumed maximal mixing.
5. What survives is the $K_L$ selection rule with $K_S$ suppressed by $|\epsilon_K|^2\sim10^{-20}$, the unit group factor, the invisible $\Delta F=0$ shift $1/32$, and the absence of any lepton–lepton vertex.

## One-Sentence Version

The model's lepton physics is exact where the operator is concerned — equal chiralities, group factor one, $M_X^2=32v^2$ — and silent where flavour is concerned, so the kaon bound is a bound on an assumed mixing matrix rather than on the model.

## What This Simplification Omits

- The checks table, the summary, the notation table and further reading; the vertex article's proof that the commutant is the identity; and the derivation of the adjoint mass matrix.

Kept: the claim and the no-generator proof sketch; the two-sentences-apart pair; the list of what is fixed and not fixed; the $7.52\times10^{-15}$ attribution; the operator display and the absent $LR$ term; the group-factor-one argument; $M_X^2=32v^2=16g_4^2v_C^2$ with $1/(32v_C^2)$; the $\Delta F=0$ shift of order $1/32$; the $\mathbf{4}=\mathbb{C}e_t\oplus B_V$ split; the three-family table with $-3i$ and $+i$; the $\mp\tfrac43$ species statement; the entry-count argument; the copy-index commutation and the doublet-versus-generation distinction; the one-matrix argument with $m_\ell=3m_q$ and the factor $27$; the seven-row status table; the rate formula with $8.17\times10^{-15}$, $3.5\times10^{-12}$ and $4.7\times10^{-12}$; the identity-matrix list; the $M_X^{-4}$ remark; the parity selection rule with the vanishing matrix element and $|\epsilon_K|^2\sim10^{-20}$; the $N_c$ remark; the invisible contact term; and the no-lepton–lepton-vertex argument.
