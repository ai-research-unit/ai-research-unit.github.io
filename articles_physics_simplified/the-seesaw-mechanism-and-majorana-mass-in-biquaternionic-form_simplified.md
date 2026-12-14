# __The Seesaw Mechanism and Majorana Mass in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-seesaw-mechanism-and-majorana-mass-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The seesaw explains the tiny neutrino mass by mixing two masses of different kinds — a Dirac mass $m_D$ and a heavy Majorana mass $M_R$ — in the symmetric matrix $\binom{0\ \ m_D}{m_D\ \ M_R}$, whose light eigenvalue is $m_{\xi_{\mathrm{neu}}}\simeq-m_D^2/M_R$, and the biquaternion framework supplies exactly those two kinds as distinct objects: the linear chiral pair and the antilinear self-conjugate pairing.

**Symbols:** $\xi_{\mathrm{neu},L}$ the left-handed neutrino in the doublet $S$; $\xi_{\mathrm{neu},R,c}=\mathcal{C}\xi_{\mathrm{neu},R}$ the conjugate right-handed singlet; $m_D$ the Dirac mass; $M_R$ the heavy Majorana mass; $\mathcal{C}$ the charge conjugation, an antilinear involution with $\mathcal{C}^2=1$ whose fixed space has real dimension four; $v=8.05\times10^{-18}$ the electroweak vacuum value; $\Lambda$ the new-physics scale; $c_5$ the Weinberg coefficient; $y$ the Yukawa coupling; $\theta_{\mathrm{pha}}$ the central phase; $\eta_\pm$ the mass eigenvalues.

## The Load-Bearing Ideas

### 1. Two kinds of mass, and the difference is the mechanism

The Dirac mass is the linear chiral pair $\tilde{\nabla}_\Phi\tilde{\Xi}_R=\lambda_{m_D}^{-1}\tilde{\Xi}_L$, $(\tilde{\nabla}_\Phi)^{\natural}\tilde{\Xi}_L=\lambda_{m_D}^{-1}\tilde{\Xi}_R$, coupling the two chiral halves and conserving the vector (fermion-number) central phase, which passes through the mass because it is central.

The Majorana mass is a self-conjugate pairing: it pairs a field with its own charge conjugate $\tilde{\Xi}_c=\mathcal{C}\tilde{\Xi}$, an antilinear involution on the module with $\mathcal{C}^2=1$ and a four-real-dimensional fixed space.

The seesaw needs both, plus one absence: a Dirac mass $m_D$ connecting $\xi_{\mathrm{neu},L}$ to $\xi_{\mathrm{neu},R,c}$; a Majorana mass $M_R$ for the right-handed singlet, $\tfrac12M_R\xi_{\mathrm{neu},R,c}^{\mathsf{T}}C^{-1}\xi_{\mathrm{neu},R,c}+\text{h.c.}$, which requires the singlet to be its own conjugate; and no direct Majorana mass for $\xi_{\mathrm{neu},L}$ at the renormalisable level, because it sits in an $SU(2)_L$ doublet. It is precisely the *difference* of the two masses that produces the suppression.

The singlet is anomaly-silent: a right-handed neutrino is a symmetry singlet with vanishing triplet, weak and hypercharge charges, so it contributes zero to every anomaly cancellation condition and a Majorana mass for it is forbidden by no consistency requirement.

### 2. The matrix, its exact eigenvalues, and the decoupling

In the basis $(\xi_{\mathrm{neu},L},\xi_{\mathrm{neu},R,c})$ the mass terms of one generation are $-\mathcal{L}_{\mathrm{mass}}=\tfrac12(\xi_{\mathrm{neu},L}\ \xi_{\mathrm{neu},R,c})\binom{0\ \ m_D}{m_D\ \ M_R}\binom{\xi_{\mathrm{neu},L}}{\xi_{\mathrm{neu},R,c}}+\text{h.c.}$, the matrix symmetric rather than Hermitian because both entries are Majorana-type couplings, and the zero in the upper-left corner is the forbidden renormalisable pairing.

A real symmetric matrix has $\eta_\pm=\frac{M_R\pm\sqrt{M_R^2+4m_D^2}}{2}$, and for $m_D\ll M_R$ the exact form of the light root avoids the cancellation: $\eta_-=-\frac{2m_D^2}{M_R+\sqrt{M_R^2+4m_D^2}}\simeq-\frac{m_D^2}{M_R}$ and $\eta_+\simeq M_R+\frac{m_D^2}{M_R}$. Recomputed:

| $m_D$ | $M_R$ | heavy $\eta_+$ | light $\eta_-$ | $-m_D^2/M_R$ |
|---|---|---|---|---|
| $3.268\times10^{-18}$ | $3.266\times10^{-5}$ | $3.266\times10^{-5}$ | $-3.266\times10^{-31}$ | $-3.266\times10^{-31}$ |
| $3.268\times10^{-18}$ | $3.266\times10^{-8}$ | $3.266\times10^{-8}$ | $-3.266\times10^{-28}$ | $-3.266\times10^{-28}$ |
| $3.268\times10^{-18}$ | $3.266\times10^{-14}$ | $3.266\times10^{-14}$ | $-3.266\times10^{-22}$ | $-3.266\times10^{-22}$ |

The third row checks the exact formula against the approximation at a resolvable scale; the first is the physical regime — a Dirac mass at the electroweak scale and a heavy mass of $3.27\times10^{-5}$ give a light mass of $-3.27\times10^{-31}$.

The matrix is diagonalised by a rotation with $\tan2\theta=\frac{2m_D}{M_R}$ and $\theta\simeq\frac{m_D}{M_R}\ll1$, so the light state is almost purely $\xi_{\mathrm{neu},L}$ with an admixture of order $m_D/M_R\sim10^{-13}$ — the technical statement of decoupling. For $N_g$ generations the light mass matrix is $m_{\xi_{\mathrm{neu}}}\simeq-m_DM_R^{-1}m_D^{\mathsf{T}}$, complex symmetric, exact to relative order $(m_D/M_R)^2$, requiring only that $M_R$ be invertible and heavy.

Two suppressions, not one: the light mass is small because the Dirac mass is at the electroweak scale while the Majorana mass is heavy, and because the light state has only a small admixture of the heavy one.

### 3. The biquaternion reading: a mixing, not one equation

The three blocks are three different framework objects: the upper-left zero is the absence of a renormalisable Majorana pairing for $\xi_{\mathrm{neu},L}\in S$; the mixing entry $m_D$ is the linear chiral pair with the central phase passing through it; and the lower-right $M_R$ is the conjugate self-pairing on the singlet, the object that violates fermion number by two and that the companion articles keep separate from the linear pair.

The seesaw is therefore not a single biquaternion equation but a mixing of the two kinds of mass — the framework's separation of them is what makes the mixing expressible, and the light eigenvalue is the double suppression of the linear pairing by the conjugate pairing. The mass eigenstates are then not states of definite fermion number: the Dirac block conserves it and the Majorana block violates it by two units.

Sector placement: the Dirac coefficient is central and lies on the scalar line $\mathbb{B}_C$, and the seesaw-generated light mass is likewise central; the Majorana pairing is the antilinear object, placed by the module's real structure. What the algebra does not decide: it does not select the heavy scale, does not forbid or require a heavy singlet, and does not relate $m_D$ to the electroweak scale.

### 4. States, and why the doublet has no renormalisable mass

The Majorana condition identifies a spinor with its conjugate, and the fixed space of the antilinear involution halves the components: a Dirac field is equivalent to two Majorana fields of equal mass, because the module splits through the real structure into two copies of the fixed space. For one generation the seesaw replaces a Dirac neutrino of four components by two Majorana neutrinos of two components each — the count is preserved. The heavy state is its own antiparticle, which is why it is invisible to the vector current.

A renormalisable mass for $\xi_{\mathrm{neu},L}$ would be a dimension-four operator $\xi_{\mathrm{neu},L}^{\mathsf{T}}C^{-1}\xi_{\mathrm{neu},L}$ that transforms as a component of a triplet under $SU(2)_L$ and so cannot be built from a doublet alone; the singlet's operator $\xi_{\mathrm{neu},R,c}^{\mathsf{T}}C^{-1}\xi_{\mathrm{neu},R,c}$ transforms trivially, is dimension four, and is allowed. The tower is therefore dimension four for the singlet, dimension five for the doublet by multiplying two Higgs doublets, and nothing below five for the doublet.

The singlet mass is unprotected: no local symmetry forbids it, and its smallness needs no explanation, which is why $M_R$ can be heavy; the ratio $m_D/M_R$ is stable against radiative corrections because the chiral symmetry keeps $m_D$ small and the two scales renormalise multiplicatively without quadratic sensitivity. But this does not explain *why* the scale is $3.3\times10^{-6}$–$3.3\times10^{-5}$ rather than any other value; naturalness permits any large $M_R$.

### 5. The Weinberg operator, the scale, and the equivalence of the two routes

Below the heavy scale the mechanism is the unique dimension-five operator $\mathcal{L}_5=\frac{c_5}{\Lambda}(LH)(LH)+\text{h.c.}$, which after breaking with $\langle H\rangle=v$ gives $m_{\xi_{\mathrm{neu}}}=\frac{c_5v^2}{\Lambda}$; it violates lepton number by two units and is the model-independent statement of the seesaw. Recomputed with $v=8.05\times10^{-18}$:

| $\Lambda$ | $m_{\xi_{\mathrm{neu}}}=c_5v^2/\Lambda$ |
|---|---|
| $3.26\times10^{-6}$ | $1.98\times10^{-29}$ |
| $3.26\times10^{-5}$ | $1.98\times10^{-30}$ |
| $3.26\times10^{-4}$ | $1.98\times10^{-31}$ |

The observed scale, inferred from $\delta m^2_{\mathrm{atm}}\simeq2.67\times10^{-60}$ and $\delta m^2_{\mathrm{sol}}\simeq8.00\times10^{-62}$, is of order $1.61\times10^{-30}$, so $\Lambda$ of order $3.3\times10^{-6}$–$3.3\times10^{-5}$ is what matching requires.

The two descriptions are the same physics at different scales: matching gives $c_5/\Lambda\sim m_D^2/(M_Rv^2)$, so $m_{\xi_{\mathrm{neu}}}\sim m_D^2/M_R$ when $m_D\sim v$. Deriving it rather than diagonalising: with $\mathcal{L}=y\bar{L}\tilde{H}_\Psi N_R+\text{h.c.}+\frac{M_R}{2}\overline{N_{R,c}}N_R$, the heavy field's algebraic equation of motion $\overline{N_{R,c}}=-\frac{y}{M_R}\bar{L}\tilde{H}_\Psi$ eliminates it exactly at tree level, giving $\mathcal{L}_5=-\frac{y^2}{M_R}(\bar{L}\tilde{H}_\Psi)(\tilde{H}_\Psi^{\mathsf{T}}L_{c})$ and hence $m_{\xi_{\mathrm{neu}}}=\frac{y^2v^2}{M_R}=\frac{m_D^2}{M_R}$ with $m_D=yv$ — the same result, by elimination rather than rotation. Below $M_R$ the heavy field cannot be produced and its only trace is the operator it generates, which is what the Appelquist–Carazzone theorem states.

### 6. What data fix, and what the framework does not

Oscillations measure the two mass-squared differences and the leptonic mixing angles but not the absolute scale, which is bounded above by cosmology at about $3.23\times10^{-30}$ for the sum and below only by the requirement that the heaviest state be at least $1.61\times10^{-30}$. The framework adds nothing quantitative here: it supplies the two kinds of mass and their mixing and inherits the translation, but does not relate leptonic mixing to the heavy sector and does not select the ordering.

The type-I seesaw is only approximately framework-native, since the framework has no module carrying the trivial representation of the compact factor and a fermionic character at once. Type II needs a scalar $SU(2)_L$ triplet and type III a fermionic triplet; both are standard, and they belong outside — the scalar sector to the spin-$0$ subcategory. Not supplied: the values of $m_D$, $M_R$ and $\Lambda$, which are empirical, and leptogenesis, for which the framework has no CP-violating heavy phase and no Boltzmann machinery.

## Five-Sentence Summary

1. The seesaw mixes a Dirac mass with a heavy Majorana mass, and the framework already distinguishes those two objects — the linear chiral pair and the antilinear self-conjugate pairing on the module's real structure.
2. The symmetric matrix $\binom{0\ \ m_D}{m_D\ \ M_R}$ has eigenvalues $\eta_\pm=\frac{M_R\pm\sqrt{M_R^2+4m_D^2}}{2}$, so $\eta_-\simeq-m_D^2/M_R$: with $m_D=3.268\times10^{-18}$ and $M_R=3.266\times10^{-5}$ the light mass is $-3.266\times10^{-31}$, and the mixing is of order $10^{-13}$.
3. The light singlet's absence of a direct mass is a dimension-four statement about the doublet, while the heavy singlet's Majorana mass is allowed because the singlet is anomaly-silent, so the mechanism's suppression is one of two distinct kinds of mass rather than of one kind.
4. Below the heavy scale the same physics is the Weinberg operator with $m_{\xi_{\mathrm{neu}}}=c_5v^2/\Lambda$, which matches $m_D^2/M_R$ and reproduces $1.61\times10^{-30}$ for $\Lambda$ of order $3.3\times10^{-6}$–$3.3\times10^{-5}$.
5. The framework supplies both pairings and their mixing but not the values, the heavy scale's origin, superseding mechanisms or leptogenesis, so the light masses are related to inputs it does not fix.

## One-Sentence Version

The seesaw suppresses the light neutrino mass to $m_D^2/M_R$ by mixing a Dirac mass with a heavy Majorana mass, and in this framework that mixing is exactly a coupling of two distinct objects it already possesses — the linear chiral pair and the antilinear self-pairing — with the scale, the couplings and the heavy mass left as empirical inputs.

## What This Simplification Omits

- The introduction's division into established, transcribed and gap items, the reading order, the companion-article list, the discussion of the two suppressions in full, the Appelquist–Carazzone statement beyond one sentence, the type-II and type-III mechanism details, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; both mass definitions with the central phase and $\mathcal{C}^2=1$; the three ingredients and the absence; the anomaly-silent singlet; the mass matrix, its symmetry and the corner zero; the exact eigenvalues with the cancellation-avoiding form; all three table rows; the mixing angle and the $10^{-13}$ admixture; the general $N_g$ formula; the two-suppression statement; the block-by-block framework reading; the fermion-number remark; the sector placement and the not-decided list; the Majorana counting with four components against two; the operator tower; the unprotected singlet and stability of the ratio; the scale's unexplained size; the Weinberg operator and all three table rows; the observed $1.61\times10^{-30}$ and the two mass-squared differences; the matching relation; the tree-level elimination with the equation of motion and $m_D=yv$; the data's bounds; and the type-I/II/III placement with the not-supplied list.
