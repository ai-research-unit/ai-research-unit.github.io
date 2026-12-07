# __The Invariant Density: Which Pairing the Action Can Integrate (simplified)__

----> <a href="../articles_physics/the-invariant-density-which-pairing-the-action-can-integrate.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** An action is a number, so the density under its integral must be a real scalar that a local transformation cannot move and that has one sign — and the one functional supplying all three is the matrix trace, whose cyclicity is the whole of the invariance, with the choice of trace decided not by taste but by the module the field lives on.

## The Load-Bearing Ideas

### 1. Three requirements

The action is $S=\int d^{4}r\,\mathcal{L}$ with $d^{4}r=d^{4}x=d^{4}r_{\Phi}$ the older measure (the frame article's conversion is in the measure) and $\mathcal{L}$ a real scalar function, and a biquaternion carries eight real numbers, so a density that is an element and not a scalar is eight densities at once with nothing in the theory saying how to add them: only the scalar part, and only its real part, survives. Invariance is required because a local transformation is a redundancy and not a change — if $\tilde Q(R)$ depends on the point and $F_{\imath\jmath}\mapsto\tilde Q F_{\imath\jmath}\tilde Q^{-1}$ while the physical configuration does not, a density that moved would make the action depend on the description, and stationarity would then select a representative and not a field. One sign is required because the energy is a square: boundedness of the Hamiltonian below, on the Minkowski section, and convergence of $e^{-S_{E}}$, on the Euclidean one, are both statements about the sign of a sum of squares, and both fail if the density is indefinite. Locality, invariance and dimension four leave the quadratic term alone: a cubic term is excluded by dimension (it is a dimension-six operator, and although $\operatorname{tr}(\mathbb{F}^{3})$ vanishes on $\mathfrak{su}(2)$ because $d_{abc}=0$ there, it does not vanish on the $\mathrm{U}(2)$ the corpus uses, where the central generator makes $\operatorname{tr}(\mathbb{F}^{3})\ne0$), a derivative of the curvature has dimension five, and a term with no curvature is a constant.

### 2. Cyclicity is the whole of the invariance

The computation is one line:

$$
\operatorname{tr}\Bigl(\sum_{\imath,\jmath}F_{\mathrm g,\imath\jmath}F_{\mathrm g,\imath\jmath}\Bigr)
=\operatorname{tr}\Bigl(\sum_{\imath,\jmath}\tilde QF_{\imath\jmath}\tilde Q^{-1}\tilde QF_{\imath\jmath}\tilde Q^{-1}\Bigr)
=\operatorname{tr}\Bigl(\tilde Q\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr)\tilde Q^{-1}\Bigr)
=\operatorname{tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr),
$$

three steps and three different facts: the transformation law of the curvature, the collapse $\tilde Q^{-1}\tilde Q=e_t$ of the four factors to two, and cyclicity $\operatorname{tr}(XY)=\operatorname{tr}(YX)$. Only the third is at risk in a general pairing — the first two are properties of the group action and of associativity, holding in any associative algebra — so the invariance of the square rests entirely on the pairing being cyclic, and a pairing that is symmetric but not cyclic has no invariant square. The failing example is $p(X,Y)=\operatorname{Sc}(X)\operatorname{Sc}(Y)$, bilinear, symmetric and real on real elements, whose failure is in the pairing and nowhere else: $\operatorname{Sc}(\tilde QF\tilde Q^{-1})\ne\operatorname{Sc}(F)$ for non-central $\tilde Q$. In general a pairing gives an invariant square under the adjoint action exactly when $p(\tilde QX\tilde Q^{-1},\tilde QY\tilde Q^{-1})=p(X,Y)$ — the defining property of an invariant bilinear form on a Lie algebra — and on a matrix algebra the trace supplies it while the scalar part of each factor does not.

### 3. Reality and the sign come from the field's Hermiticity

With $F$ anti-Hermitian ($F^{\dagger}=-F$, as in the material sector where the connection is $\mathbb{B}_\Phi$-valued), $F^{2}$ is Hermitian, $(F^{2})^{\dagger}=F^{\dagger}F^{\dagger}=F^{2}$, so the trace is real — nothing added. Positivity is the same fact one step on: an anti-Hermitian $F$ has eigenvalues $i\lambda$ with $\lambda$ real, so $F^{2}$ has eigenvalues $-\lambda^{2}\le0$, equivalently $-F^{2}=(-iF)^{\dagger}(-iF)$, whence $\operatorname{tr}(F^{2})\le0$ with equality only for $F=0$, and

$$
\mathcal{L}=-\tfrac12\operatorname{tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr)\ge0 .
$$

The minus sign is not a convention independent of the Hermiticity: it is the sign that turns the square of an anti-Hermitian object into a positive number, so the printed sign and the printed coefficient are one statement and not two — and this is the Euclidean statement, with $\delta_{\imath\jmath}$; the Minkowski contraction carries $\varepsilon_{\imath}=(1,-1,-1,-1)$ and is indefinite.

### 4. At $2\times2$ the element pairing and the trace are one functional

The corpus's informational reduction is $2\operatorname{Sc}(\tilde Q_1\tilde Q_2)$ — the plain scalar-part bilinear, not the star pairing $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\operatorname{Sc}(\tilde Q_1\tilde Q_2^{*})$, which is real and positive definite and agrees with it only when the second factor is Hermitian and real-scalar. On $\mathbb{B}\cong M_2(\mathbb{C})$ the three imaginary units are traceless, so

$$
\operatorname{tr}\tilde Q=2\operatorname{Sc}\tilde Q\qquad\Longrightarrow\qquad\operatorname{tr}(\tilde Q_1\tilde Q_2)=2\operatorname{Sc}(\tilde Q_1\tilde Q_2):
$$

one functional in two notations, so "the density is a trace and not the corpus's pairing" cannot mean the two disagree at $2\times2$. It means the field whose density is wanted is a matrix over $\mathbb{C}^{4}$ — the primordial block's fifteen $4\times4$ arrays, of which the $\mathfrak{su}(3)\oplus\mathfrak{u}(1)$ content is observable, or a four-component spinor — and the biquaternion pairing has no argument of that size. The obstruction is the dimension of the module and not the symmetry of the pairing, and the two failures must be told apart: a *symmetry* failure looks like a density that moves when $\tilde Q$ depends on the point; a *definition* failure looks like a pairing with no argument — the corpus's case is the second and only the second. A partial trace is not a way out: tracing a $2\times2$ sub-block of a $4\times4$ matrix is not invariant, since a transformation mixing the sub-block with its complement moves that trace while leaving the full trace alone.

### 5. The coefficient is forced by the normalised basis, and the sign is a separate trap

With $\operatorname{tr}(t_{a}t_{b})=\frac12\delta_{ab}$ and $\mathbb{F}_{\imath\jmath}=\sum_{a}F_{a,\imath\jmath}t_{a}$ real,

$$
\operatorname{tr}\Bigl(\sum_{\imath,\jmath}\mathbb{F}_{\imath\jmath}\mathbb{F}_{\imath\jmath}\Bigr)=\tfrac12\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath},
\qquad
-\tfrac12\operatorname{tr}\Bigl(\sum_{\imath,\jmath}\mathbb{F}_{\imath\jmath}\mathbb{F}_{\imath\jmath}\Bigr)=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath},
$$

so the $\frac14$ is not a convention: it is what the normalisation forces, and it moves if the normalisation moves — the two displays that look like two conventions are one number read in two bases, and the basis is fixed by the requirement that the kinetic term of $A_{a,\imath}$ be canonical. Cross terms appear the moment the basis is not orthonormal, so orthonormality is part of the derivation and not a tidying step. And one constant cannot normalise arrays whose trace norms differ: the primordial block has fourteen with $\operatorname{tr}(G_{a}^{\dagger}G_{a})=2$ and one, the corner, with $12$, so the rescaling is per array,

$$
t_{a}=\frac{iG_{a}}{\sqrt{2n_{a}}},\qquad n_{a}=\operatorname{tr}(G_{a}^{\dagger}G_{a}),
$$

with a factor $\sqrt6$ between the two families; a vertex read off $G_{a}$ is wrong by that factor on the corner and right on the planes. The sign is a second trap at the same place: the printed $G_{a}$ are anti-Hermitian, $\operatorname{tr}(G_{a}^{2})=-n_{a}<0$, so the element form is right as it stands ($-\frac12\operatorname{tr}(F^{2})>0$) while the component form $-\frac14\sum_{a}F_{a}F_{a}$ on those arrays is negative — $-\frac12\operatorname{tr}(F^{2})=+\frac12\sum_{a}n_{a}F_{a}^{2}$ but the coefficient form was built for Hermitian $t_{a}$. So "the density on $G_{a}$ has the wrong sign" is true of $-\frac14\sum_{a}F_{a}F_{a}$ and false of $-\frac12\operatorname{tr}(F^{2})$, and the repair is either to flip the printed sign in the component form or to carry the $i$ and use $t_{a}=iG_{a}/\sqrt{2n_{a}}$. Off-diagonal Gram entries need a rotation and not a rescaling: the corpus's basis has exactly two such pairs, both pairing the corner with a spatial diagonal, and a diagonal rescaling can only fix a Gram matrix's diagonal.

### 6. The pairing follows the transformation law of the field

Two actions of one group element behave differently under the trace:

| property | conjugation $\tilde QX\tilde Q^{-1}$ | left product $\tilde QX$ |
|---|---|---|
| multiplicative in the parameter | yes, an inner automorphism | no, not an endomorphism |
| preserves the trace | yes | no |
| preserves the star | yes | no |
| preserves Hermiticity | yes | no |

The discriminator is a proof, not a numerical accident: the trace of a commutator vanishes, so conjugation preserves the trace for every $\tilde Q$, while $\operatorname{tr}(\tilde QX)=\operatorname{tr}(X\tilde Q)\ne\operatorname{tr}(X)$ in general — the corpus checked the first line to a residual of $2\times10^{-15}$ over random elements and random rotors, which confirms the arithmetic of the identity and nothing about any particular field. Hence on the carrier, where the local transformation multiplies the matter field on the left, the trace of a square is not available as a density; the invariant there is built from the Hermitian form $\operatorname{tr}(\tilde\Xi^{\dagger}\tilde\Xi)$, invariant because a left multiplication by a unitary element cancels against its adjoint. The pairing follows the transformation law of the field, and that is the criterion: the adjoint action wants the trace of a product, the module action wants the Hermitian form — a field in the algebra transforms by conjugation, a field in a module by left multiplication, a field in $\mathbb{C}^{4}$ under a transcribed group by the defining representation, where the trace is again available, on $\mathbb{C}^{4}$.

## What the Article Does Not Claim

- The density fixes no group: it exists for any compact group whose generators can be traced; whether the algebra *contains* that group is the ceiling question, and the algebra carries $\mathrm{U}(2)$ while $\mathrm{SU}(3)$ is transcribed.
- It fixes no running: the coefficient of the classical density is one number; the beta function is a one-loop object of the fluctuation determinant.
- It fixes no mass gap and no confinement, both non-perturbative statements about the quantum theory.
- It fixes no potential: the scalar potential is a separate functional, restricted by invariance and dimension but not determined by them.
- It fixes the form of the kinetic term and nothing else — though it does fix, once both are written on normalised bases, that the relative weight of the connection's and the matter's kinetic terms is not free, the single coupling being the statement that the two weights are one number.

## Five-Sentence Summary

1. A density must be a real scalar, invariant under local transformations, and of one sign, and locality, invariance and dimension four leave only the quadratic term.
2. Cyclicity of the trace is the whole of the invariance — the group action and associativity supply the other two steps — and a symmetric but non-cyclic pairing, such as $\operatorname{Sc}(X)\operatorname{Sc}(Y)$, has no invariant square.
3. Hermiticity of the anti-Hermitian curvature makes $F^{2}$ Hermitian with $\operatorname{tr}(F^{2})\le0$, so the minus sign in $\mathcal{L}=-\frac12\operatorname{tr}(F^{2})$ is the sign that makes the density positive, and the printed sign and coefficient are one statement.
4. At $2\times2$ the element pairing $2\operatorname{Sc}$ and the trace are one functional, so the real obstruction is the dimension of the module — a field in $\mathbb{C}^{4}$ where the algebra's pairing has no argument — and a partial trace does not evade it.
5. The normalisation $\operatorname{tr}(t_{a}t_{b})=\frac12\delta_{ab}$ forces the $\frac14$, the mismatched arrays (fourteen of norm $2$, the corner $12$) force a per-array rescaling by $\sqrt6$, and the pairing that can be integrated is the one matching the field's transformation law — trace for conjugation, Hermitian form for left multiplication.

## One-Sentence Version

The density the action can integrate is the trace of the squared curvature, because cyclicity alone makes its invariant, anti-Hermiticity makes it real and of one sign, and the module the field lives on decides which pairing is available at all.

## What This Simplification Omits

- The companion-article references, the explanation of where the article sits among the five filters with its table, the two out-of-sequence bounds (invariance versus Helmholtz, Ostrogradsky), the closing remarks on what the article hands forward, the summary of notation, the summary, and the further reading.

Kept: all three requirements with the eight-real-numbers, redundancy and sum-of-squares arguments and the dimension-four exclusion with the $\mathfrak{su}(2)$ versus $\mathrm{U}(2)$ remark; the four-step cyclicity computation, the failing pairing, the invariant-bilinear-form criterion; the Hermiticity, eigenvalue and positivity argument with the sign reading and the Euclidean/Minkowski caveat; the $2\operatorname{Sc}$ versus trace identity, the $\mathbb{C}^{4}$ obstruction, the two-failure distinction and the partial-trace failure; the normalised-basis computation, the orthonormality remark, the $14\times2$ plus $1\times12$ mismatched norms with $\sqrt6$ and the per-array formula, the sign trap with both repairs, and the off-diagonal rotation; the conjugation-versus-left-product table with the $2\times10^{-15}$ residual and the three-answer criterion; and all five disclaimers.
