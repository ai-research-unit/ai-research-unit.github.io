# __The Yang–Mills Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-yang-mills-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Yang–Mills equation $\sum_{\imath}D_{\imath}F_{\imath\jmath}=J_{\jmath}$ is the non-abelian generalisation of Maxwell's source equation and the stationarity condition of the single functional $S_{\mathrm{YM}}=\int d^{4}r\,\mathcal{L}$ with $\mathcal{L}=-\tfrac12\mathrm{Tr}(\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath})$ — and the decisive changes from the abelian case are that the field equation acquires the commutator term $i\kappa[\mathcal{A}_{\imath},F_{\imath\jmath}]$, that the current is covariantly conserved $\sum_{\jmath}D_{\jmath}J_{\jmath}=0$ rather than ordinarily conserved, and that the coupling sits in the commutator so that it cannot be scaled out of the equation.

## The Load-Bearing Ideas

### 1. One density, and why it is the only one

With $\mathrm{Tr}$ the matrix trace on $\mathbb{B}\cong M_{2}(\mathbb{C})$ restricted to the $\mathrm{SU}(2)$ factor, the density and action are

$$
\mathcal{L}=-\tfrac12\mathrm{Tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr),\qquad S_{\mathrm{YM}}=\int d^{4}r\,\mathcal{L},
$$

and the invariance is one line: $F$ rotates in the adjoint, $F_{\mathrm{g},\imath\jmath}=\tilde QF_{\imath\jmath}\tilde Q^{-1}$, so $\mathrm{Tr}(\sum F_{\mathrm{g}}F_{\mathrm{g}})=\mathrm{Tr}(\sum(\tilde QF\tilde Q^{-1})(\tilde QF\tilde Q^{-1}))=\mathrm{Tr}(\sum FF)$ — two facts and nothing else, the adjoint law and the cyclicity of the trace; abelianly the adjoint law degenerates to invariance and cyclicity is not needed, here cyclicity is the whole of it. The trace is *not* the informational reduction $2\,\mathrm{Sc}(\tilde Q_{1}\tilde Q_{2})$, which is not cyclic: substituted into the density it would let a local transformation move the action, and the theory would no longer be a connection theory. No other term is available at dimension four: the trace of an odd number of generators vanishes so there is no cubic term, a term with one derivative of the curvature has dimension five, and the overall coefficient is fixed by the generator normalisation $T_{a}=\tfrac12e_{a}$, $2\,\mathrm{Sc}(T_{a}T_{b})=-\tfrac12\delta_{ab}$, which makes it $\tfrac12$ in element form and $\tfrac14$ in component form. And the theory is interacting for free: $F$ contains $i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$, quadratic in the connection, so squaring $F$ produces cubic and quartic self-couplings — nothing was added, the self-coupling is the square of a curvature that is itself non-linear.

| element setting | component setting |
|---|---|
| $\mathcal{L}=-\tfrac12\mathrm{Tr}(\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath})$ | $\mathcal{L}=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ with $F_{a,\imath\jmath}=\partial\mathcal{A}_{a,\jmath}/\partial R_{\imath}-\partial\mathcal{A}_{a,\imath}/\partial R_{\jmath}+g\sum_{b,c}\varepsilon_{abc}\mathcal{A}_{b,\imath}\mathcal{A}_{c,\jmath}$ |
| invariance is one line; trace-versus-reduction distinction visible | vertices visible; the coupling's place in the commutator visible |
| curvature in $\mathrm{SU}(2)\oplus i\,\mathrm{SU}(2)$, coupling $i\kappa$ | coupling $g$ real and absorbed into $\mathcal{A}_{a}$; curvature anti-Hermitian, density a sum of squares |

The passage between them is the passage between the trace and the structure constants through $[T_{a},T_{b}]=\varepsilon_{abc}T_{c}$; trading $g$ for $i\kappa$ changes no vertex and no equation. Where the coupling sits matters: rescaling $\mathcal{A}_{\imath}\to\mathcal{A}_{\imath}/\kappa$ moves it into the overall coefficient as $1/\kappa^{2}$ — the same theory — but the commutator carries one power of the coupling and the derivative carries none, so their ratio is physical and *is* the coupling; abelianly the coupling multiplies the whole density and cancels from the equation, which is why the non-abelian coupling runs and the abelian one does not.

### 2. The variation turns the square into the equation

Varying $\mathcal{A}_{\imath}\mapsto\mathcal{A}_{\imath}+\delta\mathcal{A}_{\imath}$ with $\delta\mathcal{A}_{\imath}$ vanishing on the boundary, the variation of the curvature is the covariant derivative of the variation, $\delta F_{\imath\jmath}=D_{\imath}\delta\mathcal{A}_{\jmath}-D_{\jmath}\delta\mathcal{A}_{\imath}$ — the display that is the whole content of "the curvature is a tensor", since the commutator terms of $\delta F$ have combined into exactly this. Substituting, using antisymmetry and cyclic trace, and integrating by parts with the boundary term dropped,

$$
\delta S_{\mathrm{YM}}=-\int d^{4}r\,\mathrm{Tr}\Bigl(\sum_{\imath,\jmath}\delta F_{\imath\jmath}F_{\imath\jmath}\Bigr)=2\int d^{4}r\,\mathrm{Tr}\Bigl(\sum_{\jmath}\delta\mathcal{A}_{\jmath}D_{\imath}F_{\imath\jmath}\Bigr),
$$

the factor two coming from the two ways the variation meets the two curvature slots (equal by the trace's symmetry), and the derivative moved onto $F$ being covariant because the integration by parts on an adjoint-valued field must use the adjoint derivative — the ordinary one would leave a non-covariant boundary term. Stationarity for every $\delta\mathcal{A}_{\jmath}$ gives $\sum_{\imath}D_{\imath}F_{\imath\jmath}=0$: the derivative is covariant so the equation is covariant, the contraction is between the derivative's index and the curvature's first index, and the equation is *not* the Bianchi identity — the Bianchi identity is an identity of any curvature, this is a condition on the connection. Also, the equation is not "the density set to zero": a configuration whose density vanishes pointwise need not be stationary, and a solution need not have vanishing density.

### 3. The equation, its source, and the index placement that is forced

The source is defined as the covariant divergence of the curvature,

$$
\tilde J_{\Phi}:=\tilde D\tilde F=\tilde\nabla_{\Phi}\tilde F+i\kappa[\mathcal{A},\tilde F],\qquad \tilde J_{\Phi}\in\mathrm{SU}(2),
$$

so the equation $\sum_{\imath}D_{\imath}F_{\imath\jmath}=J_{\jmath}$ holds identically by definition of the source; its two terms are the ordinary divergence $\sum_{\imath}\partial F_{\imath\jmath}/\partial R_{\imath}$, which alone is Maxwell's source equation abelianly and is not covariant on its own here, and the commutator $i\kappa[\mathcal{A}_{\imath},F_{\imath\jmath}]$, whose index is contracted with the *derivative* index of $F_{\imath\jmath}$ — the first index — and taken with that same $\mathcal{A}_{\imath}$. This is the only placement that makes the equation covariant and the current covariantly conserved, and it is the term most often got wrong: writing $[\mathcal{A}_{\jmath},F_{\imath\jmath}]$, or $[\mathcal{A}_{\imath},F_{\jmath\imath}]$, or reversing the commutator's sign, each destroys the conservation law — checked on a generic non-commuting connection, where the correct placement gives $\sum_{\jmath}D_{\jmath}(\sum_{\imath}D_{\imath}F_{\imath\jmath})=0$ to $3\times10^{-15}$ while the three alternatives and the ordinary divergence give residuals of order $10$. The equation is covariant with no representative chosen: with $J_{2,\jmath}=\tilde UJ_{\jmath}\tilde U^{-1}$ and $D_{2,\imath}(\tilde U\tilde\Xi)=\tilde UD_{\imath}\tilde\Xi$, it holds in one representative if and only if it holds in every, and no condition such as $S=0$ is imposed or available — the framework's inability to fix the representative is inherited, not relieved. Packing the current as $\mathcal{J}=\sum_{\jmath}J_{\jmath}e_{\jmath}$ gives a valid one-line form, $\sum_{\jmath}(D_{\imath}F_{\imath\jmath})e_{\jmath}=\mathcal{J}$; but the tempting $\sum_{\imath}D_{\imath}(\sum_{\jmath}F_{\imath\jmath}e_{\jmath})$ is not it, because the adjoint commutator does not pass through the quaternion basis and leaves the index-mixing term $i\kappa\sum_{\imath\jmath}F_{\imath\jmath}[\mathcal{A}_{\imath},e_{\jmath}]$, of order unity for a generic connection.

### 4. Covariant, not ordinary, conservation

Applying the adjoint covariant derivative to the field equation and splitting into (anti)commutators,

$$
\sum_{\jmath}D_{\jmath}J_{\jmath}=\tfrac12\sum_{\imath,\jmath}\{D_{\jmath},D_{\imath}\}F_{\imath\jmath}+\tfrac12\sum_{\imath,\jmath}[D_{\jmath},D_{\imath}]F_{\imath\jmath},
$$

the symmetric piece vanishes because the anticommutator is symmetric in its indices while $F_{\imath\jmath}$ is antisymmetric, and the antisymmetric piece becomes $\tfrac12i\kappa\sum_{\imath,\jmath}[F_{\jmath\imath},F_{\imath\jmath}]$, which vanishes by the same relabelling — hence

$$
\sum_{\jmath}D_{\jmath}J_{\jmath}=0,
$$

that is $\langle\tilde\nabla_{\Phi},\tilde J_{\Phi}\rangle_{\natural}=-i\kappa[\mathcal{A},\tilde J_{\Phi}]$, so the ordinary divergence does *not* vanish and only the covariant one does, the difference being exactly the commutator of the connection with the current; recomputed, $\sum_{\jmath}D_{\jmath}J_{\jmath}$ vanishes to $3\times10^{-15}$ while $\langle\tilde\nabla_{\Phi},\tilde J_{\Phi}\rangle_{\natural}$ has magnitude about $7$. Writing ordinary conservation here would be a defect, not a simplification. What the derivation uses is the field equation, the antisymmetry of $F$, and the curvature identity $[D_{\jmath},D_{\imath}]=i\kappa F_{\jmath\imath}$ — *not* the differential Bianchi identity, which is the independent homogeneous half; the vanishing $\sum[F_{\jmath\imath},F_{\imath\jmath}]=0$ is an algebraic consequence of antisymmetry. And the law is an integrability condition, not an extra condition on the source: the current defined by the field equation is automatically covariantly conserved, exactly as ordinary conservation is the integrability condition of Maxwell's system.

### 5. The constraints, and the non-linear Gauss law

The $\jmath=0$ component, $\sum_{j}D_{j}F_{j0}=0$, has no time derivative of $\mathcal{A}_{0}$ and constrains the connection at each instant — the non-abelian Gauss law; every spatial component is second order in time and evolves the three spatial components of $\mathcal{A}_{\imath}$. A first-class constraint removes two components per generator, one as the constraint and one as the redundancy a local transformation retains, leaving two per generator: for $\mathrm{SU}(2)$, $3\times(4-2)=6$ physical modes among the twelve components of $\mathcal{A}_{\imath}$. The Gauss law contains the connection, $D_{j}F_{j0}=\partial F_{j0}/\partial R_{j}+i\kappa[\mathcal{A}_{j},F_{j0}]$: abelianly it is a Poisson equation for the scalar potential solved once and for all, here it is a non-linear equation for $\mathcal{A}_{0}$ with no closed-form solution — the technical content of "the connection carries the charge it couples to", since the charge density that sources $\mathcal{A}_{0}$ depends on $\mathcal{A}_{0}$. A non-linear first-class constraint is why the theory is not quantised by imposing the constraint on a free-field Fock space; the route is the path integral over the orbit with a field-dependent determinant.

### 6. What the packaging gives, and the ceiling in the algebra

The curvature biquaternion $\mathcal{F}=\tfrac12\sum_{\imath\jmath}F_{\imath\jmath}\bar e_{\imath}e_{\jmath}$ inherits only the *componentwise* adjoint law, $\mathcal{F}_{2}=\tfrac12\sum_{\imath\jmath}(\tilde UF_{\imath\jmath}\tilde U^{-1})\bar e_{\imath}e_{\jmath}$, not the single conjugation $\tilde Q\mathcal{F}\tilde Q^{-1}$, because $\tilde Q^{-1}$ does not pass through the basis product $\bar e_{\imath}e_{\jmath}$; the two agree only when $\tilde Q$ commutes with that product, i.e. in the centre case — verified with a generic constant $*$-unitary $\tilde Q$, the componentwise law holds to machine precision while the packaged law fails by order unity. The current biquaternion $\mathcal{J}=\sum_{\jmath}J_{\jmath}e_{\jmath}$ *is* a valid packaging, and $\sum_{\jmath}(D_{\imath}F_{\imath\jmath})e_{\jmath}=\mathcal{J}$ is exact and covariant; what is unavailable is a single adjoint-covariant product of a packaged curvature, and whether some other representative of the non-abelian curvature makes the field equation a one-line product is not settled. The ceiling is in the algebra, not the density: $-\tfrac12\mathrm{Tr}(\sum FF)$ is form-invariant and can be written for any matrix algebra, but the compact part of $\mathbb{B}$ has real dimension four and consists of $\mathrm{U}(1)\oplus\mathrm{SU}(2)$ — a $\mathfrak{su}(3)$ connection needs eight independent anti-Hermitian generators with $\mathrm{SU}(3)$ commutators, and the algebra supplies no such eight, so a strong-force action is a matrix transcription rather than an action on the algebra's own elements.

## What the Article Does Not Claim

- It does not claim ordinary conservation $\langle\tilde\nabla_{\Phi},\tilde J_{\Phi}\rangle_{\natural}=0$ for the non-abelian current; that is false, and the ordinary divergence is of order unity (about $7$ in the check).
- It does not claim the differential Bianchi identity is used in the conservation derivation.
- It does not claim a single adjoint-covariant product of a packaged curvature reproduces the equation, nor that the packaged $\mathcal{F}$ transforms by a single conjugation.
- It does not claim to fix the representative or to relieve the framework's inability to do so; no representative is chosen.
- It does not claim $\mathrm{SU}(3)$ can be carried by the algebra; the ceiling is $\mathrm{U}(1)\oplus\mathrm{SU}(2)$, and the density alone would be a transcription outside it.
- It does not adopt the algebrodynamical claim that the non-abelian field is a function of the electromagnetic potential; that is recorded as another programme's conditional claim.

## Five-Sentence Summary

1. The Yang–Mills action is the cyclic matrix trace of the curvature's square, the only invariant available at dimension four, and its square of a non-linear curvature is what makes the theory self-coupled.
2. Its variation gives $\sum_{\imath}D_{\imath}F_{\imath\jmath}=0$, with a covariant derivative forced by the integration by parts, and it is a condition on the connection, not the Bianchi identity.
3. With a source defined as the covariant divergence of the curvature, the equation's index placement is fixed by covariance and conservation, the correct one vanishing to $3\times10^{-15}$ against order-$10$ residuals for the alternatives.
4. The current is covariantly conserved, $\sum_{\jmath}D_{\jmath}J_{\jmath}=0$, while its ordinary divergence is of order unity — about $7$ in the check — and the derivation uses antisymmetry and the curvature identity rather than the differential Bianchi identity.
5. The Gauss law is a non-linear constraint leaving $6$ of the twelve components as physical modes, the biquaternion packaging delivers only a componentwise adjoint law, and the ceiling at $\mathrm{U}(1)\oplus\mathrm{SU}(2)$ is a property of the algebra.

## One-Sentence Version

The Yang–Mills equation follows from the cyclic-trace action as $\sum_{\imath}D_{\imath}F_{\imath\jmath}=J_{\jmath}$ with a source that is only covariantly conserved, and its non-abelian content — the commutator term, the non-linear Gauss law, the failure of single-conjugation packaging and the $\mathfrak{su}(3)$ ceiling — is carried by the algebra rather than added to the action.

## What This Simplification Omits

- The introduction's framing of the two parents, the component-level reduction to Maxwell on a commuting generator set, the Noether-current section with the bivector current and the traceless stress–energy tensor, the packaging-versus-algebrodynamics comparison in full, the biwave equation with its vector structural coefficient, the open questions, the summary of notation, the summary, and the further reading.

Kept: the density, the one-line invariance, the trace-versus-reduction distinction, the dimension-four uniqueness argument, the self-coupling and coupling-placement remarks with the two-settings table; the variation with $\delta F$, the factor two, the covariant integration by parts and the three separations; the equation with the source definition, the forced index placement and its $3\times10^{-15}$ versus order-$10$ check, covariance, the one-line form and the index-mixing failure; the conservation with both vanishing pieces, the $3\times10^{-15}$ and $\approx7$ figures, the Bianchi distinction and the integrability reading; the Gauss law, the $6$-of-$12$ count and the quantisation consequence; and the packaging limits with the machine-precision check and the $\mathrm{U}(1)\oplus\mathrm{SU}(2)$ ceiling.
