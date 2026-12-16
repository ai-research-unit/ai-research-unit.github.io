# __SU(3) Representations and the Gell-Mann–Okubo Mass Formula in Biquaternionic Form__

----> <a href="../articles_physics_simplified/su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article records the $\mathrm{SU}(3)$ representation theory and the mass splitting that the spinor-structure programme uses to organise the hadron spectrum: the irreducible representations as traceless bisymmetric tensors of degree $N(n,n_{\mathrm{dyn}})$, the Okubo basis of $\mathfrak{su}(3)$ with its three $\mathfrak{su}(2)$ subalgebras, the condition that selects the "admissible" hadron supermultiplets, the reduction of the octet into isospin multiplets, and the Gell-Mann–Okubo mass formula with its Zeeman-effect interpretation.

It is recorded with an explicit standing, stated at the outset so that it is not misread as a framework result. The companion *The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators* shows that the biquaternion algebra's compact structure reaches $\mathrm{SU}(2)$ and stops, and *The Gluon: An Octet Inside the Carrier's Group* states the boundary. The $\mathrm{SU}(3)$ structure below is therefore **not an algebra of $\mathbb{B}$**. It is the external machinery by which the hadron spectrum is classified, and it appears in the corpus because the spinor-structure programme attaches it to the spinor structure through the spin–charge Hilbert space — the spin factor of that space is the framework's own, the charge factor is this external $\mathrm{SU}(3)$.

The article is organised as follows. A section gives the representations as traceless bisymmetric tensors and the degree formula. A section fixes the Okubo basis and the three $\mathfrak{su}(2)$ subalgebras. A section states the admissibility condition and lists the allowed degrees. A section reduces the octet into isospin multiplets. A section derives and then checks the Gell-Mann–Okubo mass formula. A closing section states the biquaternion interpretation.

- Companion article *The Spin–Charge Hilbert Space and the SU(3) Supermultiplets in Biquaternionic Form*, for the space $\mathcal{H}_S\otimes\mathcal{H}_Q\otimes\mathcal{H}_\infty$ on which these representations act.
- External literature: V. V. Varlamov, for the mass formula $m^{(s)}=\mu_0(l+\tfrac12)(\bar l+\tfrac12)$ that supplies a value for $m_0$ and the representation degrees on the spin lines.
- Companion articles *The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators* and *The Gluon: An Octet Inside the Carrier's Group*, for why $\mathrm{SU}(3)$ is external.
- Corpus article *The Chiral Theory and the Lagrangian: The Pion and the Decay Constant*, for the octet's scalar sector and the Gell-Mann–Oakes–Renner relation, a different mass formula.
- Corpus article *The CKM Matrix and CP Violation in Biquaternionic Form*, for the flavour-factor interpretation of the mixing that $\mathrm{SU}(3)$ does not carry.

## Representations of SU(3)

An irreducible representation of $\mathrm{SU}(3)$ is carried by a **traceless bisymmetric tensor** $L_{a_1\dots a_n}R_{\,b_1\dots b_{n_{\mathrm{dyn}}}}$, with the first group fundamental and the second antifundamental, symmetric within each of its two groups of indices and traceless on any contraction. The pair $(n,n_{\mathrm{dyn}})$ of non-negative integers labels the representation, and its **degree** is

$$
N(n,n_{\mathrm{dyn}}) = \tfrac12\,(n+1)(n_{\mathrm{dyn}}+1)(n+n_{\mathrm{dyn}}+2).
$$

### The Degree Table

The degree counts the particles in the supermultiplet the representation carries. The lower-left corner of the table is

| $N(n,n_{\mathrm{dyn}})$ | $n_{\mathrm{dyn}}=0$ | $n_{\mathrm{dyn}}=1$ | $n_{\mathrm{dyn}}=2$ | $n_{\mathrm{dyn}}=3$ | $n_{\mathrm{dyn}}=4$ | $n_{\mathrm{dyn}}=5$ | $n_{\mathrm{dyn}}=6$ |
|---|---|---|---|---|---|---|---|
| $n=0$ | $1$ | $3$ | $6$ | $10$ | $15$ | $21$ | $28$ |
| $n=1$ | $3$ | $8$ | $15$ | $24$ | $35$ | $48$ | $63$ |
| $n=2$ | $6$ | $15$ | $27$ | $42$ | $60$ | $81$ | $105$ |
| $n=3$ | $10$ | $24$ | $42$ | $64$ | $90$ | $120$ | $154$ |
| $n=4$ | $15$ | $35$ | $60$ | $90$ | $125$ | $165$ | $210$ |
| $n=5$ | $21$ | $48$ | $81$ | $120$ | $165$ | $216$ | $273$ |
| $n=6$ | $28$ | $63$ | $105$ | $154$ | $210$ | $273$ | $343$ |

The singlet is $(0,0)$, degree $1$; the fundamental triplet is $(1,0)$, degree $3$, and its conjugate $(0,1)$, also $3$; the adjoint (the **octet**) is $(1,1)$, degree $8$; the decuplet is $(3,0)$, degree $10$; the $(2,2)$ is the $27$. These are the degrees the programme's particle assignments use.

## The Okubo Basis and the Three SU(2) Subalgebras

To fix a subalgebra $\mathfrak{su}(2)\subset\mathfrak{su}(3)$ it is convenient to use Okubo's basis $A_{i\imath}$ ($i,k=1,2,3$) of $\mathfrak{su}(3)$, with

$$
A_{11}=\mathrm{diag}\bigl(\tfrac23,-\tfrac13,-\tfrac13\bigr),\quad
A_{22}=\mathrm{diag}\bigl(-\tfrac13,\tfrac23,-\tfrac13\bigr),\quad
A_{33}=\mathrm{diag}\bigl(-\tfrac13,-\tfrac13,\tfrac23\bigr),
$$

the off-diagonal units $A_{i\imath}$ ($i\ne k$) carrying one unit entry, and $A_{11}+A_{22}+A_{33}=0$. The pair is mixed, the first slot fundamental and the second antifundamental: the position records the representation, not a frame slot, and every slot is written low. It is what carries the trace $\sum_{\imath\in\{x,y,z\}} A_{\imath\imath}$, the matrix product $\sum_{\imath\in\{x,y,z\}} A_{i\imath}A_{\imath l}$ and the invariant mixed delta $\delta_{i\imath}$, which is not a metric. The commutation relations are

$$
\bigl[A_{i\imath},A_{l\,n_{\mathrm{mag}}}\bigr] = \delta_{im}A_{l\imath}-\delta_{l\imath}A_{im}.
$$

This basis makes the three $\mathfrak{su}(2)$ subalgebras transparent. Projecting with a fixed index gives

$$
a_{ij} = A_{ij}-\tfrac12\delta_{ij}\sum_{\imath\in\{x,y,z\}} A_{\imath\imath},
$$

whose units satisfy the $\mathfrak{su}(2)$ relations, so **I-spin** is $\mathfrak{su}(2)$ in the $(1,2)$ plane. The rank of $\mathfrak{su}(3)$ is two, so any Cartan operator is a combination of $A_{11}$ and $A_{33}$, and the three choices of which $\mathfrak{su}(2)$ to single out give the three spins

$$
I_3 = A_{11}+\tfrac12 A_{33},
\qquad
U_3 = A_{33}+\tfrac12 A_{11},
\qquad
V_3 = A_{11}+\tfrac12 A_{22},
$$

the **I-spin**, **U-spin** and **V-spin** of the eightfold way. A charge operator on a representation of degree $N$ then has the form

$$
Ϙ^{(N)} = \alpha\,A_{11}(N)+\beta\,A_{33}(N)+\gamma\,\mathbf{1}_N,
$$

with the constant $\gamma$ a shift. The three subalgebras matter because different mass relations are statements in different ones: the Gell-Mann–Okubo relation is a U-spin statement, and the equal-spacing relation of the decuplet is an I-spin statement.

## Admissible Supermultiplets

Hadrons are classified into supermultiplets of equal baryon number, spin and parity, one supermultiplet per irreducible representation. A representation can carry hadrons only if the eigenvalues of the charge and hypercharge operators on it are integers. That selects the **admissible** representations

$$
n-m\equiv 0 \pmod 3,
$$

that is, $n-m\in\{0,\pm3,\pm6,\dots\}$. Reading the table above, the admissible degrees are

$$
1,\,8,\,10,\,27,\,28,\,35,\,55,\,64,\,80,\,81,\,91,\,125,\,136,\,143,\,154,\dots
$$

For example $N(0,0)=1$, $N(1,1)=8$, $N(3,0)=N(0,3)=10$, $N(2,2)=27$, $N(0,6)=N(6,0)=28$, $N(4,1)=N(1,4)=35$, $N(0,9)=55$, $N(1,7)=80$, $N(5,2)=81$, $N(3,3)=64$, $N(4,4)=125$, $N(3,6)=N(6,3)=154$; all satisfy $n-m\equiv0\pmod3$. The non-admissible degrees — $3$, $6$, $15$, $24$, $42$, $48$, $60$, $\dots$ — correspond to representations whose charge eigenvalues would be fractional, as the triplet $(1,0)$ and sextet $(2,0)$ illustrate: the quark and antiquark are the degrees of freedom, and their fractional charges are why the triplet is not an admissible hadron supermultiplet while the octet built from three of them is.

## Reduction of the Octet into Isospin Multiplets

### The Octet Reduction

The eightfold way's octets sit on the adjoint representation $(1,1)$. On the subgroup $\mathrm{SU}(2)\subset\mathrm{SU}(3)$ the adjoint representation is reducible, and its reduction is

$$
\mathrm{sym}_0^{(1,1)} = Ξ_3\oplusΞ_2\oplusΞ^{*}_2\oplusΞ_0,
$$

where $Ξ_3$ is an isospin **triplet**, $Ξ_2$ and $Ξ^{*}_2$ are a **doublet** and its conjugate, and $Ξ_0$ is a **singlet**: dimensions $3+2+2+1=8$. The baryon octet $F_{1/2}$ therefore reduces to

$$
Ξ_3=\{\Sigma_{+},\Sigma_{0},\Sigma_{-}\},\qquad
Ξ_2=\{p,n\},\qquad
Ξ^{*}_2=\{Ζ_{-},Ζ_{0}\},\qquad
Ξ_0=\{\Lambda\},
$$

and the meson octets $B_0$ (spin $0$, negative parity) and $B_1$ (spin $1$, negative parity) reduce in the same pattern:

$$
Ξ_3=\{\pi_{+},\pi_,\pi_\},\qquad
Ξ_2=\{K_{-},K_{0}\},\qquad
Ξ^{*}_2=\{K_{+},K_{0}\}\ \text{(conjugate)},\qquad
Ξ_0=\{\digamma_{\mathrm{mes}}\},
$$

for $B_0$. The reduction is the representation-theoretic content behind "the eightfold way": the eight states of the octet fall into one triplet, two doublets and one singlet, and the two doublets are conjugate because they carry opposite hypercharge. The charge multiplet structure of the companion spin–charge article is this reduction, with each isospin multiplet carrying the charge values of its members.

## The Gell-Mann–Okubo Mass Formula

Within a supermultiplet the particles have different masses; the difference is the mass splitting, and $\mathrm{SU}(3)$ symmetry alone predicts its form. The programme's account follows the **Zeeman analogy**. In the atomic Zeeman effect the energy operator splits as $H=H_0+H_1$ with $H_1=\sum_{\alpha,\beta}d_{\alpha\beta}H_{\alpha\beta}$, a magnetic moment contracted with the field; the mass operator of a supermultiplet splits in the same way,

$$
m^2 = m_0^2+\delta m^2,
$$

where $m_0^2$ is $\mathrm{SU}(3)$-symmetric — proportional to the identity on the representation — and $\delta m^2 = \sum_{\imath,\imath}D_{i\imath}Z_{\imath i}$ is a $*$-unitary moment $D$ contracted with a $*$-unitary field $Z$,

$$
D_{i\imath} = \digamma_{\mathrm{cff}}\delta_{i\imath}\mathbf{1}+\mu A_{i\imath}+\jmath\sum_l A_{il}A_{l\imath}+\dots,
$$

$$
Z = C\begin{pmatrix}\tfrac13&0&0\\0&\tfrac13&0\\0&0&-\tfrac23\end{pmatrix}
+C_2\begin{pmatrix}\tfrac23&0&0\\0&-\tfrac13&0\\0&0&-\tfrac13\end{pmatrix},
\qquad |C_2|\ll|C| .
$$

The first term of $Z$ splits the supermultiplet into I-multiplets of **different hypercharge** $Y$; the second, much smaller, splits the members **within** an I-multiplet by charge $Ϙ$. Writing the two contributions as $\delta m^2=\zeta A_{33}+\digamma_{\mathrm{mes}}\sum_l A_{3l}A_{l3}$ and $\delta m_2^2=\zeta_2A_{11}+\digamma_{\mathrm{mes,2}}\sum_l A_{1l}A_{l1}$ with $\zeta_2=\theta\zeta$, $\digamma_{\mathrm{mes,2}}=\theta\digamma_{\mathrm{mes}}$, $|\theta|\ll1$, and expressing them through the Casimir operators of $\mathrm{SU}(3)$ and $\mathrm{SU}(2)$, gives the **Gell-Mann–Okubo mass formula**

$$
m^2 = m_0^2+\alpha+\beta Y+\gamma\Bigl(I(I+1)-\tfrac14Y^2\Bigr)
+\alpha_2+\beta_2Y+\gamma_2\Bigl(U(U+1)-\tfrac14Ϙ^2\Bigr),
\qquad
\frac{\alpha_2}{\alpha}=\frac{\beta_2}{\beta}=\frac{\gamma_2}{\gamma}=\theta .
$$

The terms carrying the subscript $2$ are the charge splitting and those without it the hypercharge splitting; the ratio $\theta$ is the small parameter.

### The Linear Form

Since the charge splitting is small, the leading hypercharge splitting is

$$
\boxed{\;m = m_0+\alpha+\beta Y+\gamma\Bigl(I(I+1)-\tfrac14 Y^2\Bigr)\;},
$$

the **linear** Gell-Mann–Okubo formula, valid when $\delta m^2/m_0^2\ll1$.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

### The Baryon Octet

For the baryon octet $F_{1/2}$ the hypercharge splitting gives the four masses

| multiplet | $I$ | $Y$ | $m_{\mathrm{exp}}$ | $m_{\text{th}}$ |
|---|---|---|---|---|
| $Ζ$ | $\tfrac12$ | $-1$ | $4.307\times10^{-20}$ | $m_0+\alpha-\beta+\tfrac12\gamma$ |
| $\Sigma$ | $1$ | $0$ | $3.895\times10^{-20}$ | $m_0+\alpha+2\gamma$ |
| $\Lambda$ | $0$ | $0$ | $3.643\times10^{-20}$ | $m_0+\alpha$ |
| $N$ | $\tfrac12$ | $1$ | $3.068\times10^{-20}$ | $m_0+\alpha+\beta+\tfrac12\gamma$ |

Eliminating the four parameters $m_0,\alpha,\beta,\gamma$ gives the relations

$$
\boxed{\;m_Ζ+m_N = \tfrac12\bigl(3m_\Lambda+m_\Sigma\bigr)\;},
\qquad
m_Ζ+m_N = 2m_0+2\alpha+\gamma .
$$

The first is the Gell-Mann–Okubo relation for the baryon octet. The second identifies the combination $2m_0+2\alpha+\gamma$ with the sum, so that with $m_0=\frac14(m_N+m_\Lambda+m_\Sigma+m_Ζ)$ the relation becomes a statement about the octet average.

**Check.** With the Particle Data Group values $m_N=3.0680\times10^{-20}$, $m_\Lambda=3.6456\times10^{-20}$, $m_\Sigma=3.8988\times10^{-20}$, $m_Ζ=4.3067\times10^{-20}$:

$$
m_N+m_Ζ = 7.375\times10^{-20},
\qquad
\tfrac12(3m_\Lambda+m_\Sigma) = 7.418\times10^{-20},
$$

a discrepancy of $0.58\%$. The relation is satisfied to better than one percent by the physical masses, which is the standard statement of $\mathrm{SU}(3)$ flavour symmetry's accuracy, and it is a genuine test because the four masses are independent inputs.

## The Supermultiplet Mass $m_0$

The parameter $m_0$ is $\mathrm{SU}(3)$-invariant and therefore **not determined by $\mathrm{SU}(3)$**; it is an external parameter, one value per supermultiplet, and it is the average of the masses of the charge multiplets in the supermultiplet. For the baryon octet,

$$
\boxed{\;m_0 = \tfrac14\bigl(m_N+m_\Lambda+m_\Sigma+m_Ζ\bigr)\;}.
$$

The programme closes the system by identifying $m_0$ with the mass of the spin representation that carries the supermultiplet. That is the companion mass formula's $m^{(s)}=\frac{\mu_0}{4}\deg\tau_{l\bar l}$, with $l,\bar l$ the representation of the octet's spin line. The two chapters therefore connect: the representation degree fixes the **centre** of the supermultiplet's mass multiplet, and the Gell-Mann–Okubo formula fixes the **splitting** about that centre. The companion article's numbers — $1770\,m_e$, $2278\,m_e$, $264.5\,m_e$ for the nucleon, $\Sigma$ and $\pi$ — are these centres, and the splittings about them are the $\pm\beta\mp\tfrac12\gamma$ and $2\gamma$ of the table above.

## The Biquaternion Reading

The interpretation is short because the framework's own limit is known. The $\mathrm{SU}(3)$ representations, the Okubo operators $A_{i\imath}$, the $*$-unitary field $Z$ and the mass splitting are **not elements of the biquaternion algebra**. The companion *Ceiling of the Symmetry Group* shows the algebra's compact structure stops at $\mathrm{SU}(2)$, so no $\mathfrak{su}(3)$ with an octet of generators can be built from $\mathbb{B}$; the Okubo matrices are $3\times3$, and the algebra of three-by-three matrices is not the biquaternion algebra. The $\mathrm{SU}(3)$ machinery is external, and the article's purpose is to record it accurately beside the framework's own statements, not to claim it.

What the framework can host is the **structure of the splitting**. The Gell-Mann–Okubo formula separates a symmetric part $m_0$ from a symmetry-breaking part $\delta m$ built from the Cartan directions of the algebra; the framework knows the analogous separation — a central, $\mathrm{SU}(2)$-invariant part and a breaking part along a distinguished direction — in its own sector structure and in the hypercharge direction of the charge factor. Whether the hypercharge splitting has a biquaternion image is not established here; the honest statement is that the algebra hosts the singlet/triplet/doublet isospin reduction (since those are $\mathrm{SU}(2)$ representations) and not the octet of $\mathrm{SU}(3)$.

One further point is worth recording because the programme itself flags it. The **$*$-unitary field** $Z$ — the analogue of the external magnetic field in the Zeeman effect — has, the programme says, no known physical sense; it differs between supermultiplets only by two real parameters, and it is suggested that it be read as a non-local substrate in the sense of decoherence, a field whose coupling localises particles into the energy levels of a supermultiplet. The corpus's companion articles on information in the orbit and on the Higgs mechanism as erasure are the natural place to compare such an interpretation; here it is recorded as the programme's speculation, not as a framework claim.

## What the Framework Establishes, Transcribes, and Does Not

**Established, and recomputed.**

- The degree formula $N(n,n_{\mathrm{dyn}})=\frac12(n+1)(n_{\mathrm{dyn}}+1)(n+n_{\mathrm{dyn}}+2)$ and the table: $N(0,0)=1$, $N(1,1)=8$, $N(3,0)=10$, $N(2,2)=27$, $N(0,6)=28$, $N(4,1)=35$, $N(1,7)=80$, $N(5,2)=81$, $N(3,3)=64$, $N(4,4)=125$, $N(3,6)=154$.
- The admissibility condition $n-m\equiv0\pmod3$ and the resulting degree list $1,8,10,27,28,35,\dots$; consistent with the table.
- The octet reduction $\mathrm{sym}_0^{(1,1)}=Ξ_3\oplusΞ_2\oplusΞ^{*}_2\oplusΞ_0$, dimensions $3+2+2+1=8$.
- The Gell-Mann–Okubo relation $m_Ζ+m_N=\frac12(3m_\Lambda+m_\Sigma)$ against the PDG baryon masses: $7.375\times10^{-20}$ versus $7.418\times10^{-20}$, a $0.58\%$ discrepancy.

**Transcribed, not derived.**

- The Okubo basis, the commutators, the three $\mathfrak{su}(2)$ subalgebras and the charge operator.
- The Zeeman analogy, the $*$-unitary moment and field, and the derivation of the formula through the Casimirs.
- The particle content of the octets and the identification of $m_0$ with the value of Varlamov's mass formula.

**Gap, left visible.**

- $\mathrm{SU}(3)$ is not an algebra of $\mathbb{B}$; the whole structure is external to the framework, and the article says so in its opening and its closing sections.
- The physical sense of the $*$-unitary field $Z$ is unknown, by the programme's own statement.
- The charge-splitting parameter $\theta$ and the constants $\alpha,\beta,\gamma$ are fitted to the measured masses; $\mathrm{SU}(3)$ symmetry predicts the *form* of the splitting, not its size.

## Open Questions

1. **Does the hypercharge direction have a biquaternion image?** The corpus has a preferred direction, the $i r'_t$ axis of the material sector, and a central phase. Is the hypercharge splitting's distinguished direction one of these, or is the correspondence spurious? The localisation ceiling article implies the latter unless a larger algebra is used.

2. **$m_0$ and the mass formula.** The identification of $m_0$ with Varlamov's $m^{(s)}$ is a choice. Does the equality hold for the meson octets as well as the baryon octet, and does that formula's error (a few percent) propagate into the average?

3. **The decuplet's equal spacing.** The decuplet $(3,0)$ obeys equal spacing, $m_\Omega-m_{Ζ^*}=m_{Ζ^*}-m_{\Sigma^*}=m_{\Sigma^*}-m_{\mathcal,\mathrm{dec}}{B}$, a different relation from the octet's. Is it a statement in I-spin or U-spin, and is the corpus's representation ring able to derive the two relations at once?

4. **The $*$-unitary field and decoherence.** The programme's speculation that $Z$ describes a non-local substrate that localises particles overlaps the corpus's information-theoretic articles. Is there a biquaternion interpretation of $Z$ that is not a fitting parameter?

5. **Charm and the fourth flavour.** The programme records that adding the charm quark extends $\mathrm{SU}(3)$ to $\mathrm{SU}(4)$. Does the admissibility condition generalise, and does the degree formula have an $\mathrm{SU}(N)$ form the corpus can state?

## Summary

An irreducible representation of $\mathrm{SU}(3)$ is a traceless bisymmetric tensor labelled by $(n,n_{\mathrm{dyn}})$ with degree $N(n,n_{\mathrm{dyn}})=\frac12(n+1)(n_{\mathrm{dyn}}+1)(n+n_{\mathrm{dyn}}+2)$; the singlet is $(0,0)$, the triplets $(1,0)$ and $(0,1)$, the octet $(1,1)$ of degree $8$, the decuplet $(3,0)$ of degree $10$. Hadron supermultiplets are the admissible representations with $n-m\equiv0\pmod3$, degrees $1,8,10,27,28,35,\dots$. The octet reduces on $\mathrm{SU}(2)$ as $Ξ_3\oplusΞ_2\oplusΞ^{*}_2\oplusΞ_0$, the triplet, the nucleon doublet, its conjugate and the $\Lambda$. Within a supermultiplet the mass splits as $m=m_0+\alpha+\beta Y+\gamma(I(I+1)-\frac14Y^2)$ in the hypercharge direction, giving the Gell-Mann–Okubo relation $m_Ζ+m_N=\frac12(3m_\Lambda+m_\Sigma)$, which the physical masses satisfy to $0.58\%$. The centre $m_0$ is $\mathrm{SU}(3)$-invariant and is the value of Varlamov's mass formula.

The framework's relation to all this is negative and clean: $\mathrm{SU}(3)$ is not an algebra of the biquaternion algebra, the symmetry group ceiling stops at $\mathrm{SU}(2)$, and the Okubo matrices are three-by-three. The article records the structure accurately, checks its numerical content, and states that the splitting pattern — not the group — is what borders the framework's own sector structure.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $(n,n_{\mathrm{dyn}})$, $n,n_{\mathrm{dyn}}\in\mathbb{Z}_{\ge0}$ | Labels of an irreducible representation of $\mathrm{SU}(3)$ |
| $L_{a_1\dots a_n}R_{\,b_1\dots b_{n_{\mathrm{dyn}}}}$ | Traceless bisymmetric tensor carrying the representation; the first group fundamental, the second antifundamental |
| $N(n,n_{\mathrm{dyn}})=\tfrac12(n+1)(n_{\mathrm{dyn}}+1)(n+n_{\mathrm{dyn}}+2)$ | Degree of the representation |
| $A_{i\imath}$ | Okubo basis of $\mathfrak{su}(3)$, traceless and Hermitian |
| $i,k,l$ | flavour representation slots of a 3×3 matrix: $i$ fundamental, $k$ antifundamental; not frame slots |
| $I_3,U_3,V_3$ | I-spin, U-spin, V-spin of the three $\mathfrak{su}(2)$ subalgebras |
| $Y,Ϙ,I,U$ | Hypercharge, charge, and the I-spin and U-spin quantum numbers |
| $m^2=m_0^2+\delta m^2+\delta m_2^2$ | Mass operator split into symmetric and breaking parts |
| $Z$, $D_{i\imath}$ | $*$-Unitary field and $*$-unitary moment of the Zeeman analogy |
| $\theta$ | Ratio of charge to hypercharge splitting, $\lvert\theta\rvert\ll1$ |
| $m_Ζ+m_N=\tfrac12(3m_\Lambda+m_\Sigma)$ | Gell-Mann–Okubo relation, baryon octet |
| $n-m\equiv0\pmod3$ | Admissibility condition for a hadron supermultiplet |

## Further Reading

- M. Gell-Mann, "Symmetries of baryons and mesons," *Physical Review* **125** (1962) 1067–1084, for the eightfold way and the mass formula.
- Y. Ne'eman, "Derivation of strong interactions from a gauge invariance," *Nuclear Physics* **26** (1961) 222–229, for the independent proposal of the $\mathrm{SU}(3)$ classification.
- S. Okubo, "Note on unitary symmetry in strong interactions," *Progress of Theoretical Physics* **27** (1962) 949–966, for the mass formula and the Okubo basis.
- S. Okubo, *Introduction to Octonion and Other Non-Associative Algebras in Physics*, and *Lecture Notes in Physics* **94**, for the Okubo operators and the Zeeman analogy.
- M. Gell-Mann and Y. Ne'eman, *The Eightfold Way* (Benjamin, 1964), for the octets, the decuplet and the mass relations.
- Particle Data Group, *Review of Particle Physics*, for the hadron masses used in the checks.
- V. V. Varlamov, "Spinor Structure and Internal Symmetries," *International Journal of Theoretical Physics* **54** (2015) 3533–3576 (arXiv:1409.1400), for the representation theory, the Zeeman analogy and the identification of $m_0$ recorded here.
- A. Gsponer, "Explicit closed-form parametrization of SU(3) and SU(4) in terms of complex quaternions and elementary functions," arXiv:math-ph/0211056v2, 2002, for an $\mathrm{SU}(3)$ written as $3\times3$ matrices of biquaternions, i.e. on the enlarged carrier $M_3(\mathbb{B})\cong M_6(\mathbb{C})$ and not in $\mathbb{B}$, which is consistent with the standing asserted above; the paper's Table 1, which offers a dictionary between its functions and the Gell-Mann parameters, is inconsistent as printed and is **not** transcribed here.
- Companion articles: [The Spin–Charge Hilbert Space and the SU(3) Supermultiplets in Biquaternionic Form](the-spin-charge-hilbert-space-and-the-su3-supermultiplets-in-biquaternionic-form.html); [The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators](the-compact-subalgebra-of-the-biquaternions-is-u2.html); [The Gluon: An Octet Inside the Carrier's Group](the-gluon-an-octet-outside-the-biquaternion-algebra.html); [The Chiral Theory and the Lagrangian: The Pion and the Decay Constant](the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant.html).
