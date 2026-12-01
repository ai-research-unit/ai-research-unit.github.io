# __The Lagrangian and the Primordial Model: The $\mathrm{SU}(4)$ Action, One Coupling on Fifteen Generators (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-primordial-model.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Above VR the primordial force is one display with one coupling in all three kinetic terms,

$$
\mathcal{L}=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}+\sum_{f}\bar\xi_f\Bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\Bigr)\xi_f+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)-V(\Xi)+\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\mathrm{gh}}+\mathcal{L}_{\mathrm{Yuk}},
$$

with one covariant derivative $D_{\imath}=\partial_{\imath}-ig_4\sum_{a=1}^{15}A_{a,\imath}t_{a}$ — and that identity of coupling is the whole content of the words *one force*, while the display itself is a transcription of the Yang–Mills action onto fifteen generators and not an action built from the algebra's own elements.

## The Load-Bearing Ideas

### 1. What the display holds, and what "one force" does not mean

| piece | field | what it supplies |
|---|---|---|
| $-\tfrac14\sum FF$ | the fifteen | the propagator and both self-couplings |
| fermion kinetic | the sixteen | the fermion–connection vertex, one matrix per generator |
| scalar kinetic | $\Xi$, sixteen real | the representative–scalar vertex and the mass of the six |
| $V(\Xi)$ | $\Xi$ | the scalar self-couplings |
| $\mathcal{L}_{\mathrm{gf}}$, $\mathcal{L}_{\mathrm{gh}}$ | fifteen ghosts | the fixing and its ghost vertices |
| $\mathcal{L}_{\mathrm{Yuk}}$ | fermions and $\Xi$ | one matrix in the family index |

Seven terms and four dynamical pieces, the other three being the fixing, the ghosts and the Yukawa. One force is not one parameter: the scalar's six coefficients $\mu_{\Xi}$, $\mu_s$, $\lambda_1$, $\lambda_2$, $\lambda_3$ and $\lambda_4$, the Yukawa matrix $y$, the parameter $\zeta$ and the topological angle $\theta_4$ are nine more numbers.

### 2. The normalisation: one integer rotation and one rescaling

The printed arrays are anti-Hermitian, and the twelve planes and the three frame directions $M_j=E_{jj}-E_{tt}$ all have $\operatorname{tr}(G^{\dagger}G)=2$ and $\operatorname{tr}(G^2)=-2$, while the vacuum direction $iD=i\sum_jM_j$ has $12$ and $-12$ and is not one of the fifteen. The one defect of the frame is obliqueness — $\operatorname{tr}(M_jM_k)=2\delta_{jk}+(1-\delta_{jk})$, so the three are at $60^\circ$ — and it is the price of the symmetry, since the permutation of $x,y,z$ cannot fix an orthogonal triple. The repair is

$$
A_j=\sum_kM_k-2M_j,\qquad \operatorname{tr}(A_jA_k)=4\delta_{jk},
$$

the orthogonal sibling obtained by the invertible integer matrix $J-2\mathbb{1}$, and a canonical kinetic term $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ then fixes

$$
t_a=\frac{iG_a}{2}\ \ (12\ \text{planes}),\qquad t_j=-\frac{A_j}{\sqrt{8}}\ \ (3\ \text{diagonal directions}),\qquad t_{15}=\frac{i(iD)}{\sqrt{24}}=-\frac{D}{\sqrt{24}},
$$

the last being a direction and not a sixteenth array, since $A_x+A_y+A_z=D$ — and a display that lists the three frame directions and the sum as four items has sixteen arrays and fifteen generators, which no normalisation can repair.

The $1/\sqrt6$ is the sum's, and it does not move: $\sqrt{12/2}=\sqrt6$, because the vacuum direction's entries are $-3$ and $1$ where a plane's are $\pm1$. It is a conversion and not a coupling — in the normalised $t_a$ every generator has $\operatorname{tr}(t^2)=\tfrac12$, so a vertex written in $t_a$ carries no $\sqrt6$; it appears exactly when a vertex is read off the printed $G_a$, and it goes in the direction that divides, since a vertex read off a printed array is off by that factor and a cross section by its square.

### 3. The trace and not the reduction

The density must be invariant under $\mathbb{F}_{\imath\jmath}\mapsto U\mathbb{F}_{\imath\jmath}U^{-1}$, and only the cyclicity of the matrix trace gives that in one line:

$$
\operatorname{tr}\Bigl(\sum_{\imath,\jmath}U\mathbb{F}_{\imath\jmath}U^{-1}U\mathbb{F}_{\imath\jmath}U^{-1}\Bigr)=\operatorname{tr}\Bigl(\sum_{\imath,\jmath}\mathbb{F}_{\imath\jmath}\mathbb{F}_{\imath\jmath}\Bigr).
$$

The corpus's informational reduction does not have that property: $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ is bilinear, symmetric and real on the material sector, but it is not cyclic, so a density built from it would change under a local transformation and the theory would not be a connection theory — the two functionals agree only where one factor is a scalar, and a field strength is not a scalar. So the one pairing the algebra owns is exactly the one the action cannot use. Reality comes from anti-Hermiticity and is not a convention; positivity is a different statement and belongs to the Hamiltonian, not the Lagrangian — the density is $\tfrac12\sum_a(E_a^2-B_a^2)$ and changes sign between electric and magnetic configurations, while the bounded energy is $\tfrac12\sum_a(E_a^2+B_a^2)\ge0$.

### 4. The variation: one equation and fifteen Gauss laws

The curvature's variation is the covariant derivative of the variation, so stationarity gives

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=+g_4\Bigl(\sum_f\bar\xi_f\gamma_{\jmath}t_a\xi_f+2i\operatorname{tr}\bigl(\bigl(D_{\jmath}\Xi\bigr)[t_a,\Xi]\bigr)\Bigr),
$$

with the fermion term a vector current and the scalar term bilinear in $\Xi$. Four things are easy to lose in a display assembled from parts: one $g_4$ and one sign, the plus being what the weighted variation gives, so a display that keeps a minus on the right has let one of the two $\varepsilon_{\nu}$ go; one $\varepsilon$ per contraction, so the fermion bilinear is $\sum_f\bar\xi_f\gamma_{\jmath}t_a\xi_f$ and not with an extra $\varepsilon_{\jmath}$, a stray $\varepsilon$ there surviving every Gauss-law check and showing up only in the current's spatial part; the factor two from the commutator's two orderings, whose deletion moves a cross section by four; and no sum over the copy index, since an index that appears nowhere cannot be summed. The scalar current is quadratic above $M_{\mathrm{VR}}$ and linear below it, and that shift is the whole mechanism of the mass: above the restructuring only the $\delta\Xi\,\delta\Xi$ piece is present, so no one-scalar emission exists and every direction stays massless. The current is covariantly conserved and the ordinary divergence is not zero, so there is a current and no charge.

The temporal component contains no second time derivative of $A_{a,t}$ and fixes it in terms of the other fields: a Gauss law per generator, fifteen in all, each first class and each removing two degrees of freedom.

| field | components | on shell |
|---|---|---|
| the fifteen $A_{a,\imath}$ | $4\times15=60$ | $30$ |
| the eight $\xi_f$ | $4\times8\times4=128$ real | $64$ states |
| $\Xi$ | $15+1=16$ real | $16$ real |
| the ghosts $c_a$, $\bar c_a$ | $2\times15$ | $0$, loops only |

The ghosts are not asymptotic states, and counting them again subtracts the vectors twice: a row reading $-2\times15$ against the already-reduced $30$ leaves no vector state at all. The on-shell total of this phase is $30+32+16=78$, and the scalar's sixteen are all physical here because no direction has been eaten — the eating is the restructuring's and it leaves ten.

### 5. The ceiling: transcription and not derivation

The action is correct as a Yang–Mills action for $\mathrm{SU}(4)$, and it is not an algebra result. The algebra's compact group is $\mathrm{U}(2)=\mathrm{SU}(2)\times\mathrm{U}(1)$ of real dimension $3+1=4$, and fifteen generators do not embed in a four-dimensional algebra; the $\mathrm{SU}(2)$ action is written *in* the algebra because its three generators are three of the algebra's own directions, while the fifteen are not elements of $\mathbb{B}$ at all — $\mathbb{B}\cong M_2(\mathbb{C})$ holds $2\times2$ matrices and these are $4\times4$ — so what the algebra fails to contain is the representation and not the algebra, $\mathfrak{su}(4)$ being realised on $\mathbb{C}^4$, a realisation being a choice the algebra cannot make.

What transcription costs, item by item: the trace, since the invariant density needs a cyclic trace on $\mathbb{C}^4$ and the algebra supplies one only on $\mathbb{C}^2$; the curl and the cross product, since the coefficients are read off a table of $105$ pairs with $80$ nonzero brackets among them ($84$ in the symmetric frame), the count being a count in a frame; and the invariant density of the algebra, $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, which exists on every element of $\mathbb{B}$ and is not available here. What it does not cost: the group's content, its representation theory, its anomaly arithmetic and its mass spectrum are all exact — the identity $2\cdot\mathbf{4}\oplus2\cdot\bar{\mathbf{4}}$ is algebra, the matrices $t_a$ are a representation, the action is a transcription, and nothing here is stronger than the second.

### 6. What is not claimed, and what the display does not contain

Not a derivation of the group nor of the representation: $\mathrm{SU}(4)$ is transcribed and nothing here selects fifteen over another count, the $\mathbf{4}$ and its conjugate being chosen. Not a derivation of the six potential coefficients nor of the Yukawa's entries, the vacuum's tracelessness being a consequence to leading order with a shift along the identity of order $\lambda_1v^3/\mu_s$. Not a claim that the bracket counts are properties of the group: $80$ and $84$, $29$ and $31$, are counts in frames, and a count quoted without its frame has quoted nothing. And not an identification with a measured multiplet, nor a quantum statement: no particle is placed in a representation, the masses are another article's, the running another's, and no number is renormalised.

Six deliberate absences: no mass for the fifteen, since $\tfrac12m^2\sum A_{a,\imath}A_{a,\imath}$ is not invariant; no potential coefficients; no Yukawa value; no value of $g_4$, which is a boundary condition taken from below; no loop, the running and effective potential being one-loop objects; and no $\theta_4$, which is admitted by the group, not written in the display, and free in the Lagrangian.

## Five-Sentence Summary

1. The display has seven terms and four dynamical pieces, with the same $g_4$ in the representative, fermion and scalar kinetic terms, which is all "one force" means.
2. The normalisation is one integer rotation $A_j=\sum_kM_k-2M_j$ and one rescaling to $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$, with the $1/\sqrt6$ belonging to the vacuum direction and not to any vertex written in $t_a$.
3. The invariant density must use the cyclic matrix trace, because $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ is not cyclic and the algebra's own pairing is exactly the one the action cannot use.
4. The variation gives one equation plus fifteen Gauss laws, with one $g_4$ and a plus sign, one $\varepsilon$ per contraction, the factor two of the commutator, and an on-shell count of $110$.
5. The action is transcribed rather than derived because fifteen generators do not fit inside $\mathrm{U}(2)$'s dimension four, so the trace, the bracket table and the unavailable pairing are choices of representation, while the group's content stays exact.

## One-Sentence Version

One display, one coupling, seven terms and four dynamical pieces, built on fifteen Hermitian generators normalised to $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ — a transcription of Yang–Mills onto $\mathbb{C}^4$ and not an algebra result, since fifteen generators do not fit in the algebra's four dimensions.

## What This Simplification Omits

- The conventions section (the biquaternion frame, the two generator sets, the bracket coefficients $F_{cab}$), the derivations of the scalar piece's $i$ and the two-quartics argument, the trace shift along the identity, the fourteen-row checks, the summary, the notation table and further reading.

Kept: the display and the piece table; the nine further numbers; the normalisation table's norms, the $60^\circ$ obliqueness, the integer rotation and all three $t$ assignments; the $\sqrt6$ conversion; the cyclicity display and the reduction's failure; reality versus positivity; the variation equation with all four cautions, the current's conservation and the $110$ count table; the ceiling's dimension argument with the three costs and four non-costs; the four disclaimers and six absences.
