# __SU(3) Representations and the Gell-Mann–Okubo Mass Formula in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The $\mathrm{SU}(3)$ representation theory used to organise the hadron spectrum — traceless bisymmetric tensors of degree $N(n,n_{\mathrm{dyn}})$, the Okubo basis with its three $\mathfrak{su}(2)$ subalgebras, the admissibility condition $n-m\equiv0\pmod3$, the octet's reduction and the Gell-Mann–Okubo formula — is not an algebra of $\mathbb{B}$; it is external machinery the corpus transcribes because the spinor-structure programme attaches it to the spinor factors.

The standing, stated at the outset so it is not misread as a framework result: the algebra's compact structure reaches $\mathrm{SU}(2)$ and stops, so no $\mathfrak{su}(3)$ with an octet of generators can be built from $\mathbb{B}$ — the Okubo matrices are $3\times3$, and the algebra of three-by-three matrices is not the biquaternion algebra.

## The Load-Bearing Ideas

### 1. Representations as traceless bisymmetric tensors

An irreducible representation is carried by a traceless bisymmetric tensor $L_{a_1\dots a_n}R_{\,b_1\dots b_{n_{\mathrm{dyn}}}}$, the first group fundamental and the second antifundamental, symmetric within each group of indices and traceless on any contraction. The pair $(n,n_{\mathrm{dyn}})$ of non-negative integers labels it, and its degree — the particle count of the supermultiplet — is

$$
N(n,n_{\mathrm{dyn}})=\tfrac12(n+1)(n_{\mathrm{dyn}}+1)(n+n_{\mathrm{dyn}}+2).
$$

| $N(n,n_{\mathrm{dyn}})$ | $n_{\mathrm{dyn}}=0$ | $n_{\mathrm{dyn}}=1$ | $n_{\mathrm{dyn}}=2$ | $n_{\mathrm{dyn}}=3$ | $n_{\mathrm{dyn}}=4$ | $n_{\mathrm{dyn}}=5$ | $n_{\mathrm{dyn}}=6$ |
|---|---|---|---|---|---|---|---|
| $n=0$ | $1$ | $3$ | $6$ | $10$ | $15$ | $21$ | $28$ |
| $n=1$ | $3$ | $8$ | $15$ | $24$ | $35$ | $48$ | $63$ |
| $n=2$ | $6$ | $15$ | $27$ | $42$ | $60$ | $81$ | $105$ |
| $n=3$ | $10$ | $24$ | $42$ | $64$ | $90$ | $120$ | $154$ |
| $n=4$ | $15$ | $35$ | $60$ | $90$ | $125$ | $165$ | $210$ |
| $n=5$ | $21$ | $48$ | $81$ | $120$ | $165$ | $216$ | $273$ |
| $n=6$ | $28$ | $63$ | $105$ | $154$ | $210$ | $273$ | $343$ |

The singlet is $(0,0)$, degree $1$; the fundamental triplet is $(1,0)$, degree $3$, and its conjugate $(0,1)$; the adjoint (the octet) is $(1,1)$, degree $8$; the decuplet is $(3,0)$, degree $10$; $(2,2)$ is the $27$ — the degrees the programme's assignments use.

### 2. The Okubo basis and the three $\mathfrak{su}(2)$ subalgebras

Okubo's basis $A_{i\imath}$ of $\mathfrak{su}(3)$ has

$$
A_{11}=\operatorname{diag}\bigl(\tfrac23,-\tfrac13,-\tfrac13\bigr),\quad A_{22}=\operatorname{diag}\bigl(-\tfrac13,\tfrac23,-\tfrac13\bigr),\quad A_{33}=\operatorname{diag}\bigl(-\tfrac13,-\tfrac13,\tfrac23\bigr),
$$

with $A_{11}+A_{22}+A_{33}=0$ and the off-diagonal units carrying one entry; the pair is mixed, the first slot fundamental and the second antifundamental, so the position records the representation and not a frame slot. The commutators are

$$
\bigl[A_{i\imath},A_{l\,n_{\mathrm{mag}}}\bigr]=\delta_{im}A_{l\imath}-\delta_{l\imath}A_{im}.
$$

Projecting with a fixed index gives $a_{ij}=A_{ij}-\tfrac12\delta_{ij}\sum_{\imath}A_{\imath\imath}$, whose units satisfy the $\mathfrak{su}(2)$ relations, so I-spin is $\mathfrak{su}(2)$ in the $(1,2)$ plane. Since the rank is two, any Cartan operator is a combination of $A_{11}$ and $A_{33}$, and the three choices of which $\mathfrak{su}(2)$ to single out give

$$
I_3=A_{11}+\tfrac12A_{33},\qquad U_3=A_{33}+\tfrac12A_{11},\qquad V_3=A_{11}+\tfrac12A_{22},
$$

the I-, U- and V-spin of the eightfold way. A charge operator on a representation of degree $N$ then has the form

$$
\varrho^{(N)}=\alpha\,A_{11}(N)+\beta\,A_{33}(N)+\gamma\,\mathbf{1}_N,
$$

with $\gamma$ a shift; the three subalgebras matter because different mass relations are statements in different ones — Gell-Mann–Okubo is a U-spin statement and the decuplet's equal spacing an I-spin statement.

### 3. Admissible supermultiplets

Hadrons sit in supermultiplets of equal baryon number, spin and parity, one per irreducible representation, and a representation can carry hadrons only if the charge and hypercharge eigenvalues on it are integers. That selects the admissible representations

$$
n-m\equiv0\pmod3,
$$

that is $n-m\in\{0,\pm3,\pm6,\dots\}$, with admissible degrees

$$
1,\,8,\,10,\,27,\,28,\,35,\,55,\,64,\,80,\,81,\,91,\,125,\,136,\,143,\,154,\dots
$$

For example $N(0,0)=1$, $N(1,1)=8$, $N(3,0)=N(0,3)=10$, $N(2,2)=27$, $N(0,6)=N(6,0)=28$, $N(4,1)=N(1,4)=35$, $N(0,9)=55$, $N(1,7)=80$, $N(5,2)=81$, $N(3,3)=64$, $N(4,4)=125$, $N(3,6)=N(6,3)=154$, all satisfying $n-m\equiv0\pmod3$. The non-admissible degrees — $3$, $6$, $15$, $24$, $42$, $48$, $60$, $\dots$ — correspond to fractional charge eigenvalues: the quark and antiquark are the degrees of freedom, which is why the triplet is not an admissible hadron supermultiplet while the octet built from it is.

### 4. The octet reduction into isospin multiplets

On $\mathrm{SU}(2)\subset\mathrm{SU}(3)$ the adjoint is reducible, and its reduction is

$$
\mathrm{sym}_0^{(1,1)}=\Xi_3\oplus\Xi_2\oplus\Xi^{*}_2\oplus\Xi_0,
$$

an isospin triplet, a doublet, its conjugate and a singlet, with dimensions $3+2+2+1=8$. The baryon octet $F_{1/2}$ reduces to $\Xi_3=\{\Sigma_{+},\Sigma_{0},\Sigma_{-}\}$, $\Xi_2=\{p,n\}$, $\Xi^{*}_2=\{\Z_{-},\Z_{0}\}$, $\Xi_0=\{\Lambda\}$, and the meson octets $B_0$ (spin $0$, negative parity) and $B_1$ (spin $1$, negative parity) reduce in the same pattern, with $\Xi_3=\{\pi_+,\pi_,\pi_\}$, $\Xi_2=\{K_-,K_{0}\}$, $\Xi^{*}_2=\{K_+,K_{0}\}$ conjugate, $\Xi_0=\{\digamma_{\mathrm{mes}}\}$ for $B_0$. That is the representation-theoretic content of "the eightfold way": the eight states fall into one triplet, two doublets and one singlet, the doublets conjugate because they carry opposite hypercharge; the spin–charge article's charge multiplets are this reduction, each isospin multiplet carrying its members' charge values.

### 5. The Gell-Mann–Okubo formula

Within a supermultiplet the masses differ, and $\mathrm{SU}(3)$ alone predicts the form of the splitting, following the Zeeman analogy: in the atomic Zeeman effect $H=H_0+H_1$ with $H_1=\sum_{\alpha,\beta}d_{\alpha\beta}H_{\alpha\beta}$, a magnetic moment contracted with the field; the mass operator splits in the same way,

$$
m^2=m_0^2+\delta m^2,
$$

where $m_0^2$ is $\mathrm{SU}(3)$-symmetric — proportional to the identity on the representation — and $\delta m^2=\sum_{i,\imath}D_{i\imath}Z_{\imath i}$ is a $*$-unitary moment $D$ contracted with a $*$-unitary field $Z$,

$$
D_{i\imath}=\digamma_{\mathrm{cff}}\delta_{i\imath}\mathbf{1}+\mu A_{i\imath}+\jmath\sum_lA_{il}A_{l\imath}+\dots,
$$

$$
Z=C\begin{pmatrix}\tfrac13&0&0\\0&\tfrac13&0\\0&0&-\tfrac23\end{pmatrix}+C_2\begin{pmatrix}\tfrac23&0&0\\0&-\tfrac13&0\\0&0&-\tfrac13\end{pmatrix},\qquad |C_2|\ll|C|.
$$

The first term of $Z$ splits the supermultiplet into I-multiplets of different hypercharge $Y$; the second, much smaller, splits the members within an I-multiplet by charge $\varrho$. Writing the two contributions as $\delta m^2=\zeta A_{33}+\digamma_{\mathrm{mes}}\sum_lA_{3l}A_{l3}$ and $\delta m_2^2=\zeta_2A_{11}+\digamma_{\mathrm{mes,2}}\sum_lA_{1l}A_{l1}$ with $\zeta_2=\theta\zeta$, $\digamma_{\mathrm{mes,2}}=\theta\digamma_{\mathrm{mes}}$, $|\theta|\ll1$, and expressing them through the Casimirs of $\mathrm{SU}(3)$ and $\mathrm{SU}(2)$, gives

$$
m^2=m_0^2+\alpha+\beta Y+\gamma\Bigl(I(I+1)-\tfrac14Y^2\Bigr)+\alpha_2+\beta_2Y+\gamma_2\Bigl(U(U+1)-\tfrac14\varrho^2\Bigr),\qquad \frac{\alpha_2}{\alpha}=\frac{\beta_2}{\beta}=\frac{\gamma_2}{\gamma}=\theta,
$$

the subscript-2 terms the charge splitting, the others the hypercharge splitting, and $\theta$ the small parameter. Since the charge splitting is small, the leading hypercharge splitting is the linear form

$$
m=m_0+\alpha+\beta Y+\gamma\Bigl(I(I+1)-\tfrac14Y^2\Bigr),
$$

valid when $\delta m^2/m_0^2\ll1$.

For the baryon octet $F_{1/2}$ the hypercharge splitting gives four masses — $\Z$ at $I=\tfrac12$, $Y=-1$ with $m_{\mathrm{exp}}=1318$; $\Sigma$ at $I=1$, $Y=0$ with $1192$; $\Lambda$ at $I=0$, $Y=0$ with $1115$; $N$ at $I=\tfrac12$, $Y=1$ with $939$ — and eliminating $m_0,\alpha,\beta,\gamma$ gives

$$
m_\Z+m_N=\tfrac12\bigl(3m_\Lambda+m_\Sigma\bigr),\qquad m_\Z+m_N=2m_0+2\alpha+\gamma,
$$

the first being the Gell-Mann–Okubo relation for the baryon octet and the second identifying that combination with the sum, so that with $m_0=\tfrac14(m_N+m_\Lambda+m_\Sigma+m_\Z)$ the relation becomes a statement about the octet average.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The check, with the Particle Data Group values $m_N=3.0680\times10^{-20}$, $m_\Lambda=3.6456\times10^{-20}$, $m_\Sigma=3.8988\times10^{-20}$, $m_\Z=4.3067\times10^{-20}$:

$$
m_N+m_\Z=7.375\times10^{-20},\qquad \tfrac12(3m_\Lambda+m_\Sigma)=7.418\times10^{-20},
$$

a discrepancy of $0.58\%$ — the relation satisfied to better than one percent by the physical masses, the standard statement of $\mathrm{SU}(3)$ flavour symmetry's accuracy, and a genuine test because the four masses are independent inputs.

### 6. The supermultiplet mass $m_0$

$m_0$ is $\mathrm{SU}(3)$-invariant and therefore not determined by $\mathrm{SU}(3)$: it is an external parameter, one value per supermultiplet, the average of the masses of the charge multiplets — for the baryon octet

$$
m_0=\tfrac14\bigl(m_N+m_\Lambda+m_\Sigma+m_\Z\bigr).
$$

The programme closes the system by identifying $m_0$ with the mass of the spin representation carrying the supermultiplet — the companion formula's $m^{(s)}=\frac{\mu_0}{4}\deg\tau_{l\bar l}$, with $l,\bar l$ the octet's spin line — so the representation degree fixes the *centre* of the mass multiplet and the Gell-Mann–Okubo formula fixes the *splitting* about that centre; the companion numbers $1770\,m_e$, $2278\,m_e$ and $264.5\,m_e$ for the nucleon, $\Sigma$ and $\pi$ are these centres.

### 7. The biquaternion reading

What the framework can host is the *structure* of the splitting: the formula separates a symmetric part $m_0$ from a symmetry-breaking part $\delta m$ built from Cartan directions, and the framework knows the analogous separation — a central, $\mathrm{SU}(2)$-invariant part and a breaking part along a distinguished direction — in its own sector structure and in the hypercharge direction of the charge factor. Whether the hypercharge splitting has a biquaternion image is not established here; the honest statement is that the algebra hosts the singlet/triplet/doublet structure and not the $3\times3$ matrices.

One point the programme itself flags: the $*$-unitary field $Z$ — the analogue of the external magnetic field — has, by its own statement, no known physical sense; it differs between supermultiplets only by two real parameters, and it is suggested that it be read as a non-local substrate in the sense of decoherence, a field whose coupling localises particles into a supermultiplet's energy levels.

Established and recomputed: the degree formula and table values; the admissibility condition and the degree list; the octet reduction with $3+2+2+1=8$; and the Gell-Mann–Okubo relation against the PDG masses, a $0.58\%$ discrepancy. Transcribed, not derived: the Okubo basis, commutators, three subalgebras and charge operator; the Zeeman analogy and the derivation through the Casimirs; and the particle content together with the identification of $m_0$ with Varlamov's formula. Gaps left visible: $\mathrm{SU}(3)$ is not an algebra of $\mathbb{B}$; the physical sense of $Z$ is unknown; and $\theta$ with $\alpha,\beta,\gamma$ are fitted to measured masses, symmetry predicting the form of the splitting and not its size.

## Five-Sentence Summary

1. Irreducible $\mathrm{SU}(3)$ representations are traceless bisymmetric tensors with degree $N(n,n_{\mathrm{dyn}})=\tfrac12(n+1)(n_{\mathrm{dyn}}+1)(n+n_{\mathrm{dyn}}+2)$, giving $1$, $3$, $8$, $10$, $27$ for the familiar cases.
2. Only representations with $n-m\equiv0\pmod3$ can carry hadrons, since charge and hypercharge must be integral — hence the admissible degrees $1,8,10,27,28,35,55,64,80,81,91,125,136,143,154,\dots$ and not the triplet.
3. The Okubo basis with $A_{11}+A_{22}+A_{33}=0$ yields the I-, U- and V-spin $\mathfrak{su}(2)$ subalgebras, and the adjoint reduces as $\Xi_3\oplus\Xi_2\oplus\Xi^{*}_2\oplus\Xi_0$, $3+2+2+1=8$.
4. The mass splitting follows a Zeeman analogy and gives the linear Gell-Mann–Okubo form $m=m_0+\alpha+\beta Y+\gamma(I(I+1)-\tfrac14Y^2)$, whose octet consequence $m_\Z+m_N=\tfrac12(3m_\Lambda+m_\Sigma)$ holds to $0.58\%$ against the PDG masses.
5. None of this is an algebra of $\mathbb{B}$: the machinery is external, $m_0$ is an external parameter per supermultiplet, $\theta$ and the coefficients are fitted, and the field $Z$ has no known physical sense.

## One-Sentence Version

The $\mathrm{SU}(3)$ representation theory and the Gell-Mann–Okubo splitting are transcribed external machinery, giving degrees, admissibility, the octet reduction and a $0.58\%$-accurate mass relation, none of it an algebra of the biquaternions.

## What This Simplification Omits

- The summary, the notation table, further reading and the open-questions list (including the hypercharge-image question in full); and the extended discussion of the decuplet's equal spacing and the Gell-Mann–Oakes–Renner comparison.

Kept: the claim and the standing paragraph with the $3\times3$ argument; the traceless bisymmetric tensor description; the degree formula and the full $7\times7$ table; the named degrees $1,3,3,8,10,27$; the Okubo diagonal entries with $A_{11}+A_{22}+A_{33}=0$; the commutator display; the $a_{ij}$ projection and the $(1,2)$ plane; the $I_3$, $U_3$, $V_3$ display; the charge-operator display with $\gamma$; the I-spin/U-spin attribution of the two relations; the admissibility congruence with its set and the full degree list; the named degree correspondences; the non-admissible list and the fractional-charge reason; the octet reduction display with $3+2+2+1=8$; the baryon and meson multiplet contents including $\digamma_{\mathrm{mes}}$; the Zeeman paragraph with $H_1$; the $m^2$ splitting; the $D$ and $Z$ displays with $|C_2|\ll|C|$; the $\zeta$, $\digamma_{\mathrm{mes}}$, $\theta$ relations; the full quadratic formula with the $\theta$ ratio; the linear form and its validity condition; the four baryon masses with $I$ and $Y$; both octet relations; the $m_0$ average; the PDG check with all four masses and the $0.58\%$ discrepancy; the external status of $m_0$; the Varlamov identification with $1770\,m_e$, $2278\,m_e$, $264.5\,m_e$; the reading on the structure of the splitting; the no-known-sense status of $Z$; and the established/transcribed/gap ledger.
