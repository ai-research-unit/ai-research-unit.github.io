# __The Hermitian Tomita–Takesaki Theory under the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/the-hermitian-tomita-takesaki-theory-under-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Tomita–Takesaki theory turns a cyclic and separating vector $\Omega$ on a von Neumann algebra $M$ into an anti-linear involution $S_0(A\Omega):=A^{*}\Omega$ (with $A^{*}$ the adjoint), whose polar decomposition $S=J\mathcal{M}_{\mathrm{mod}}^{1/2}$ produces a positive modular operator, an anti-unitary modular conjugation, and a canonical one-parameter automorphism group — and in the biquaternion algebra $\mathbb{B}\cong M_2(\mathbb{C})$ that Tomita operator is the framework's own Hermitian conjugation, so the construction is instantiated rather than merely resembled: the resulting modular flow is inner, implemented by $\tilde{Ϛ}_{\Psi}^{\,it'}$ inside the algebra.

## The Load-Bearing Ideas

### 1. The construction and its structural identities

On the dense domain $M\Omega$ define $S_0(A\Omega):=A^{*}\Omega$, well defined precisely when $\Omega$ is separating (if $A\Omega=0$ then $A=0$ hence $A^{*}\Omega=0$, so the image is independent of the representative), anti-linear since $S_0((zA)\Omega)=(zA)^{*}\Omega=\bar z\,A^{*}\Omega$, and closable. Its closure is the Tomita operator $S:=\overline{S_0}$, with polar decomposition

$$
S=J\mathcal{M}_{\mathrm{mod}}^{1/2},\qquad \mathcal{M}_{\mathrm{mod}}:=S^{*}S\ge0 ,
$$

$\mathcal{M}_{\mathrm{mod}}$ the modular operator, $J$ the modular conjugation. The structural identities:

$$
S^{2}=1,\qquad J^{2}=1,\qquad J\mathcal{M}_{\mathrm{mod}}J\mathcal{M}_{\mathrm{mod}}=1,\qquad \mathcal{M}_{\mathrm{mod}}^{it'}M\mathcal{M}_{\mathrm{mod}}^{it'*}=M\quad(t'\in\mathbb{R}),
$$

the last being Tomita's theorem. With $\sigma_{t'}(A):=\mathcal{M}_{\mathrm{mod}}^{it'}A\mathcal{M}_{\mathrm{mod}}^{it'*}$, one has $\sigma_0=\mathrm{id}$ and $\sigma_{t'}\circ\sigma_s=\sigma_{t'+s}$, so $t'\mapsto\sigma_{t'}$ is the modular automorphism group of $(M,\Omega)$; and $JMJ=M_{\mathrm c}$ ($M_{\mathrm c}$ the commutant) says the modular conjugation identifies the algebra with its commutant. The content: from the pair $(M,\Omega)$ the theory recovers both a canonical flow and a canonical anti-isomorphism $M\cong M_{\mathrm c}$.

### 2. Anti-linearity conjugates the scalar imaginary

$J$ is anti-unitary, $J(z\zeta)=\bar z\,J(\zeta)$, whose operator form is

$$
J\,i\,J=-i ,
$$

$i$ the scalar imaginary. The modular conjugation does not commute with $i$; it inverts it — so every modular quantity carrying a factor of $i$ (the flow's generator, the KMS imaginary-time displacement, a density matrix's imaginary vector part) is conjugated by $J$. This is the first trap: treating $J$ as a $*$-unitary linear involution loses the conjugation and reverses the flow.

### 3. Cyclic and separating is a genuine hypothesis

Cyclic means $M\Omega$ is dense in $\mathcal{H}$ ($\mathcal{H}$ the Hilbert space) — this is what gives $S_0$ a dense domain; separating means $A\Omega=0$ with $A\in M$ forces $A=0$ — this is what makes $S_0$ single-valued. Both are properties of the pair, and neither implies the other.

The failure is visible in $M_2(\mathbb{C})$ on $\mathbb{C}^{2}$: with $\Omega=(1,0)^{T}$, the vector is cyclic ($M_2(\mathbb{C})\Omega=\mathbb{C}^{2}$) but not separating, since $E_{22}\Omega=0$ with $E_{22}\neq0$ ($E_{22}$ the matrix unit). The Tomita operator is then ill-defined, not merely unproven: for $A=E_{12}$, $A\Omega=E_{12}\Omega=0$ while $A^{*}\Omega=E_{21}\Omega=(0,1)^{T}\neq0$ — the same vector $0$ has the two images $0$ and $(0,1)^{T}$, so no polar decomposition follows. Equivalently the vector state is not faithful, $\omega(E_{22})=0$ while $E_{22}>0$. Faithfulness is the invariant form: in the GNS representation of a normal state, $\Omega$ is cyclic and separating iff $\omega$ is faithful — "cyclic and separating" is the statement that the state assigns a nonzero expectation to every nonzero positive element. A pure state on $M_2(\mathbb{C})$ fails it; a faithful state with positive-definite density passes.

### 4. The modular flow is the KMS flow

Theorem (Takesaki–Winnink): with $\omega$ a faithful normal state, modular group $\sigma_{t'}$ as above, and the inverse temperature normalised to $\beta=1$, $\omega$ satisfies the KMS condition with respect to $t'\mapsto\sigma_{-t'}$: for all $A,B\in M$,

$$
F_{AB}(t'):=\omega\bigl(A\,\sigma_{-t'}(B)\bigr)
$$

extends analytically to $0<\mathrm{Im}\,t'<1$ and on its boundary satisfies $F_{AB}(t'+i)=\omega(\sigma_{-t'}(B)A)=F_{BA}(-t')$, the last by invariance of $\omega$ under the modular flow. $\beta=1$ is a choice of scale for the modular parameter; the inverse temperature is recovered by $t'\mapsto t'/\beta$ in the flow, the parent boundary relation being the same statement at width $\beta$. The modular Hamiltonian is the generator: with $H_{\mathrm{modular}}=-\log\rho$,

$$
\frac{d}{dt'}\sigma_{t'}(A)\Big|_{t'=0}=-i[H_{\mathrm{modular}},A],
$$

so the parent's fact that $H_{\mathrm{modular}}$ is Hermitian, hence in $\mathbb{B}_{\Psi}$, is the statement that the flow has a $\mathbb{B}_{\Psi}$-valued generator. What this article adds is the operator $S$: the parent stated the KMS relation, and $S$ is the object whose polar decomposition produces the flow.

### 5. The finite-dimensional realization: $S_0$ is Hermitian conjugation

Take $M=\mathbb{B}$, $\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ positive definite with $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=1$ (twice the scalar part), the GNS inner product

$$
\langle\tilde Q_3,\tilde Q_1\rangle_{\tilde{Ϛ}_{\Psi}}:=2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_{\Psi}\tilde Q_3^{*}\tilde Q_1\bigr),
$$

left multiplication as the action, and $\Omega:=e_t$ (the algebra's unit). Then $\omega(\tilde Q_3)=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_3)$, the form is nondegenerate because $\tilde{Ϛ}_{\Psi}$ is positive definite, and $\Omega=e_t$ is cyclic ($\pi(\tilde Q_3)e_t=\tilde Q_3$ runs over all of $\mathbb{B}$) and separating ($\tilde Q_3=0$ forced) — the hypothesis is, in this model, exactly the positivity of the density.

Identifying $\pi(\tilde Q_3)\Omega$ with $\tilde Q_3$, the Tomita operator is the algebra's Hermitian conjugation,

$$
S_0(\tilde Q_3)=\tilde Q_3^{*},
$$

anti-linear because ${}^{*}$ conjugates the coefficients: for $\tilde Q_3=\sum_{\imath}Q_{\imath}e_{\imath}$, $\tilde Q_3^{*}=\bar Q_te_t-\sum_{\imath\in\{x,y,z\}}\bar Q_{\imath}\vec e_{\imath}$ using $e_t^{\dagger}=e_t$ and $\vec e_{\imath}^{*}=-\vec e_{\imath}$ — the same conjugation of coefficients that conjugates $i$, so the anti-linearity of $S_0$ and the conjugation of the scalar imaginary are one operation.

The Hilbert-space adjoint of the anti-linear $S_0$, defined by $\langle S_0\tilde Q_3,\tilde Q_1\rangle_{\tilde{Ϛ}_{\Psi}}=\overline{\langle\tilde Q_3,S_0^{*}\tilde Q_1\rangle_{\tilde{Ϛ}_{\Psi}}}$, is $S_0^{*}(\tilde Q_1)=e^{-\tilde H_{\Psi,\mathrm{modular}}}\tilde Q_1^{*}e^{\tilde H_{\Psi,\mathrm{modular}}}$, whence

$$
\mathcal{M}_{\mathrm{mod}}(\tilde Q_3)=e^{-\tilde H_{\Psi,\mathrm{modular}}}\tilde Q_3\,e^{\tilde H_{\Psi,\mathrm{modular}}},\qquad \mathcal{M}_{\mathrm{mod}}^{1/2}(\tilde Q_3)=e^{-\tilde H_{\Psi,\mathrm{modular}}/2}\tilde Q_3\,e^{\tilde H_{\Psi,\mathrm{modular}}/2},
$$

and the polar decomposition $S_0=J\mathcal{M}_{\mathrm{mod}}^{1/2}$ gives $J(\tilde Q_3)=e^{-\tilde H_{\Psi,\mathrm{modular}}/2}\tilde Q_3^{*}e^{\tilde H_{\Psi,\mathrm{modular}}/2}$. The modular flow is inner:

$$
\sigma_{t'}(\tilde Q_3)=\mathcal{M}_{\mathrm{mod}}^{it'}\tilde Q_3\mathcal{M}_{\mathrm{mod}}^{it'*}=e^{-it'\tilde H_{\Psi,\mathrm{modular}}}\tilde Q_3\,e^{it'\tilde H_{\Psi,\mathrm{modular}}},
$$

implemented by the $*$-unitary $\tilde{Ϛ}_{\Psi}^{\,it'}\in\mathbb{B}$; it preserves Hermitian conjugation, $\sigma_{t'}(\tilde Q_3^{*})=\sigma_{t'}(\tilde Q_3)^{\dagger}$, hence acts on $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ separately. With $\tilde H_{\Psi,\mathrm{modular}}:=-\log\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ and $\theta_{\mathrm{evo}}:=t'$ (the elapsed coordinate time, real),

$$
\sigma_{t'}(\tilde Q_3)=\exp(-i\theta_{\mathrm{evo}}\tilde H_{\Psi,\mathrm{modular}})\tilde Q_3\exp(i\theta_{\mathrm{evo}}\tilde H_{\Psi,\mathrm{modular}}),\qquad \frac{d}{dt'}\sigma_{t'}(\tilde Q_3)\Big|_{t'=0}=-i[\tilde H_{\Psi,\mathrm{modular}},\tilde Q_3].
$$

The identities were each verified in two independent ways — symbolically and numerically to machine precision — at a density chosen after the formulas rather than before them, so the realization is not an analogy: it is the theory instantiated in the algebra the framework already uses.

### 6. An explicit case, and a physical one

For the faithful state $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi}\cdot\mathbf{e})$ with $\vec s_{\Psi}=(\tfrac{3}{10},\tfrac{2}{5},-\tfrac15)$ and $\lvert\vec s_{\Psi}\rvert^{2}=\tfrac{29}{100}<1$, the eigenvalues are $\eta_{\pm}=\tfrac12\pm\tfrac{\sqrt{29}}{20}$ and

$$
\tilde H_{\Psi,\mathrm{modular}}=a_0e_t+i\vec a\cdot\mathbf{e},\qquad a_0=-\tfrac12\log\tfrac{71}{400}=0.864392\ldots,\qquad \vec a=-\tfrac12\log\frac{\eta_{+}}{\eta_{-}}\vec u_s,
$$

with $\vec a=(-0.335401,-0.447202,0.223601)$ — the direction deliberately neither a basis axis nor the thermal direction. For this state the KMS relation was evaluated at several real $t'$ with generic operators: $F_{AB}(t'+i)$ agrees with $\omega(\sigma_{-t'}(B)A)$ and with $F_{BA}(-t')$ to machine precision, as do the flow identities.

The physical case ties it to the parent: for the single fermionic mode with $\tilde H_{\Psi,\mathrm{ham}}=\omega\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$ at the mode's own axis, the thermal state at $\beta=1.2$, $\omega=0.9$ is $\tilde{Ϛ}_{\Psi}=\mathrm{diag}(0.746494,0.253506)$ in the $\vec e_z$ basis, and

$$
\tilde H_{\Psi,\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}=\mathrm{diag}(0.292368,1.372368)=\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t,
$$

with $Z=1+\exp(-\beta\omega)=1.339596$, agreeing with the partition-function article's $H_{\mathrm{modular}}=\beta H+\log Z\,e_t$.

### 7. The candidate $S$ is the framework's own conjugation; the state is not supplied

${}^{*}$ is not a choice made to fit the theory: it is the involution that defines the framework's two sectors, $\mathbb{B}_{\Psi}$ being its $+1$ eigenspace and $\mathbb{B}_{\Phi}$ its $-1$ eigenspace. The hypotheses hold: with $\Omega=e_t$, cyclicity and separation are automatic, and the state is faithful exactly when $\tilde{Ϛ}_{\Psi}>0$ — a genuine instance, not a formal resemblance; it also explains the anti-linearity, since the coefficient conjugation is the operation that conjugates $i$.

But the state is not supplied: $S_0$ as a map is state-independent, while the polar decomposition is not — $\mathcal{M}_{\mathrm{mod}}$ and $J$ depend on $\tilde{Ϛ}_{\Psi}$ through the inner product. The framework's most distinguished state is the tracial one, $\tilde{Ϛ}_{\Psi}=\tfrac12e_t$ ($\vec s_{\Psi}=0$), for which

$$
\mathcal{M}_{\mathrm{mod}}=1,\qquad J=S_0={}^{*},\qquad \sigma_{t'}=\mathrm{id}:
$$

the modular flow is trivial. A nontrivial flow needs a nontracial state; the natural family is the thermal states $\tilde{Ϛ}_{\Psi}=\exp(-\beta H)/2\,\mathrm{Sc}(\exp(-\beta H))$ with $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$, whose $\tilde H_{\Psi,\mathrm{modular}}$ generates the flow — but the algebra itself selects none. The framework supplies $S$, a family of states, and no dynamics that chooses among them: this is a gap, and it is left visible.

### 8. The type is I$_2$, so the modular flow is inner — and outer flow cannot occur

$\mathbb{B}\cong M_2(\mathbb{C})$ is a finite factor of type I$_2$ and semifinite (it carries a trace), and in the model the flow is inner, implemented inside $\mathbb{B}$ with no object outside needed. That is the generic behaviour: for a semifinite factor the modular flow of any faithful normal state is inner for every $t'$. The non-semifinite cases are described by the Connes invariant $\delta:\mathbb{R}\to\operatorname{Out}(M)$, $t'\mapsto[\sigma_{t'}]$, whose kernel determines the type:

| Kernel of $\delta$ | Type of $M$ | Modular flow |
|---|---|---|
| all of $\mathbb{R}$ | I, II (semifinite) | inner for every $t'$ |
| discrete subgroup generated by $x>0$ | III$_{\imath}$, $\digamma_{\mathrm{mod}}=\exp(-2\pi/x)$ | inner exactly on the subgroup |
| dense proper subgroup | III$_0$ | inner on a dense set, outer elsewhere |
| trivial, $\{0\}$ | III$_1$ | outer for every $t'\neq0$ |

The statement that the modular flow is inner *only* for type III$_1$ is the reverse of the classification: III$_1$ is outer at every nonzero $t'$, while it is the semifinite factors — type I, including the finite-dimensional $\mathbb{B}$, and type II — for which the flow is everywhere inner. The KMS connection does not depend on the type: the theorem holds for every type. What the type controls is whether the flow can be absorbed as an inner dynamics or is a genuinely new flow no algebra element implements. Because $\mathbb{B}$ is finite-dimensional it lies on the semifinite side, and the outer-flow phenomenon — the reason the theory is indispensable for type III factors — cannot occur inside $\mathbb{B}$; an outer modular flow would need an infinite-dimensional algebra, for instance a field algebra built on a $\mathbb{B}$-module. This is a second, structural gap.

## What Is Established and What Is a Gap

Established (theorem): the construction with $S$, $\mathcal{M}_{\mathrm{mod}}$, $J$, the identities $S^{2}=1$, $J^{2}=1$, $J\mathcal{M}_{\mathrm{mod}}J\mathcal{M}_{\mathrm{mod}}=1$, $JMJ=M_{\mathrm c}$ and the modular group; the equivalence of cyclic-and-separating with faithful in a GNS representation; Takesaki–Winnink at $\beta=1$; Connes' classification and the inner/outer behaviour.

Established (recomputed here): $M=\mathbb{B}$ with the GNS inner product and $\Omega=e_t$ is an instance, $S_0={}^{*}$; the closed forms for $\mathcal{M}_{\mathrm{mod}}$, $\mathcal{M}_{\mathrm{mod}}^{1/2}$, $J$ and $\sigma_{t'}$; the seven identities including the generator relation and $JMJ=M_{\mathrm c}$; $\tilde H_{\Psi,\mathrm{modular}}\in\mathbb{B}_{\Psi}$ and the thermal single mode $\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t$; type I$_2$ with inner flow implemented by $\tilde{Ϛ}_{\Psi}^{\,it'}$.

Interpretation: that ${}^{*}$ is the natural Tomita operator, and that its coefficient conjugation is the origin of the anti-unitarity of $J$ and the conjugation of $i$.

Gap: the framework admits a modular flow but does not select a state, and the tracial state gives $\sigma_{t'}=\mathrm{id}$; $\mathbb{B}$ is type I$_2$ and semifinite so the type-III outer flow lies outside it; the action of $J$ on the sector decomposition and the fermionic one-mode structure (parity $(-1)^{F}=i\vec u_{\mathrm r}$) is not worked out; no empirical consequence is derived.

## What the Article Does Not Claim

- It does not restate the KMS condition (the parent's subject); it imports only that the modular flow is the flow for which the thermal state satisfies the KMS boundary relation.
- It does not claim the realization is an analogy: it is the theory instantiated, the identities verified symbolically and to machine precision.
- It does not claim the framework selects a state: it supplies $S$, a family of states, and no dynamics choosing among them.
- It does not claim outer modular flow occurs here: $\mathbb{B}$ is semifinite, so it cannot.
- It does not reverse the type classification: III$_1$ is outer at every nonzero time; inner everywhere is the semifinite case.

## Five-Sentence Summary

1. Tomita–Takesaki turns a cyclic and separating vector into the anti-linear $S_0(A\Omega)=A^{*}\Omega$, whose polar decomposition $S=J\mathcal{M}_{\mathrm{mod}}^{1/2}$ produces the modular operator, the conjugation with $J\,i\,J=-i$, and the modular group.
2. Cyclicity gives the dense domain and separation the single value, and in $M_2(\mathbb{C})$ a non-separating vector makes $S_0$ ill-defined — the invariant form of the hypothesis being faithfulness of the state.
3. The modular flow is the KMS flow at $\beta=1$, rescaled to width $\beta$, with generator $-i[H_{\mathrm{modular}},A]$ and $H_{\mathrm{modular}}\in\mathbb{B}_{\Psi}$.
4. In $\mathbb{B}$ the Tomita operator is Hermitian conjugation, giving closed forms for $\mathcal{M}_{\mathrm{mod}}$, $J$ and the inner flow, verified symbolically and numerically, with the explicit state $\vec a=(-0.335401,-0.447202,0.223601)$ and the thermal mode $\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t$.
5. The framework supplies $S$ but no state — the tracial state gives the trivial flow — and $\mathbb{B}$ being type I$_2$ and semifinite, the outer type-III flow lies outside it.

## One-Sentence Version

In the biquaternion algebra the Tomita operator is Hermitian conjugation, so the Tomita–Takesaki construction is genuinely instantiated there — its modular flow inner and identical to the KMS flow — while the choice of state and the outer type-III case remain gaps the framework does not fill.

## What This Simplification Omits

- The introduction's framing and parent-article relationship, the article's organization, and the summary, notation table and further reading.

Kept: the construction with all structural identities; the anti-linearity and $J\,i\,J=-i$; the load-bearing hypotheses with the $E_{12}$ failure and the faithfulness equivalence; the Takesaki–Winnink theorem with the boundary relation and generator; the GNS setup and all closed-form expressions; the verification claim; both worked cases with their numbers; the tracial-state gap; the Connes kernel table with its warning; and the established/gap ledger.
