# __The Field Equations of the Case With No Force: Fifteen Free Connection Equations, One Matrix Wave Equation and Sixteen Massless Weyl Systems (simplified)__

----> <a href="../articles_physics/the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At $g_4=0$ the collapsed Lagrangian generates three equations of three different kinds — one linear and decoupled, one nonlinear and matrix-valued, one first-order and linear in $\xi$ for a prescribed $\Xi$ — so the equations collapse exactly as the Lagrangian did: the connection's equation is one prototype repeated fifteen times, the scalar's is one matrix equation and not sixteen, and the fermion's mass matrix vanishes in the vacuum, leaving sixteen massless Weyl systems above VR.

$$
\underbrace{\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0}_{15\ \text{copies}}\qquad\big|\qquad \Box\Xi+\mu_{\Xi}\Xi+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)\mathbb{1}+(\text{quartic})=0\qquad\big|\qquad \bigl(\mathbf{D}_{\partial}\,+y\,\Xi_0+y'(\operatorname{tr}\Xi)\bigr)\xi=0
$$

## The Load-Bearing Ideas

### 1. The three variations, and the word that matters

At $g_4=0$ no term mentions $A$ except the field strength with $F=\mathrm{d}A$, so the connection's variation is the free one and the same for all fifteen labels; the scalar's variation is one matrix gradient; and the fermion's is first order, since $\bar\xi$ appears only in the Weyl and Yukawa terms, both bilinear.

| varied field | equation | order | linear? | coupled to |
|---|---|---|---|---|
| $A_{a,\imath}$ | $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0$ | $2$ | yes | nothing |
| $\Xi$ | $\Box\Xi+\tfrac12\nabla_{\Xi}V=0$ | $2$ | no (quartic) | $\xi\bar\xi$ through $\mathcal{L}_Y$ |
| $\bar\xi$ | $\bigl(\mathbf{D}_{\partial}\,+\mathbb{M}(\Xi)\bigr)\xi=0$ | $1$ | in $\xi$, given $\Xi$ | $\Xi$ |

The word that matters in the last column is *nothing*: at $g_4=0$ no current multiplies the connection, so the connection equation is sourceless not by choice but because the term that would carry a current has the coupling as a factor — that is the equation-level content of *force-free*, and it is why the first equation is solvable while the second is not.

### 2. The connection equation: one prototype, fifteen times

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0\qquad\Longleftrightarrow\qquad \Box A_{a,\jmath}-\partial_{\jmath}\bigl(\partial\!\cdot\!A_a\bigr)=0,\qquad a=1,\dots,15,
$$

with the general solution $A_{a,\imath}=A^{T}_{a,\imath}+\partial_{\imath}\alpha_a$, $\partial\!\cdot\!A^{T}_a=0$, $\Box A^{T}_a=0$ and $\alpha_a$ arbitrary. The arbitrary $\alpha$ is the point: the field equation constrains $A^{T}$ and constrains nothing about $\alpha$, because $\partial\alpha$ is annihilated by $F$ identically — it is the orbit, not a solution the equation selects. Only if one fixes Lorenz gauge does $\alpha$ become constrained, and then only residually, $\Box\alpha_a=0$ being the condition for a gauge transformation to stay inside Lorenz gauge; writing $\Box\alpha=0$ as part of the general solution would impose a gauge the equation never asked for.

The two halves have different standing, and that difference is the whole of the no-Proca result: $A^{T}$ carries two polarisations per label and satisfies a wave equation, while $\partial\alpha$ carries none, being the orbit of the redundancy and not a field. At $g_4=0$ the redundancy is fifteen commuting shifts, one per label, and it survives untouched — so the solution space is a quotient, and the quotient is the transverse part: $2$ per label, $30$ total, with the fifteen labels degenerate and the longitudinal part a gauge direction and not a mode.

### 3. The scalar equation, and the trace that forces the four

Linearising about $\Xi=0$ is the particle content: $\Xi=\Xi_0+\frac{s}{4}\mathbb{1}$ gives $\Box\Xi_0+\mu_{\Xi}\Xi_0=0$ and $\Box s+(\mu_{\Xi}+4\mu_s)s=0$.

| projection | equation | modes | mass$^2$ |
|---|---|---|---|
| $\Xi_0$, traceless | $\Box\Xi_0+\mu_{\Xi}\Xi_0=0$ | $15$ | $\mu_{\Xi}$ |
| $s=\operatorname{tr}\Xi$, trace | $\Box s+(\mu_{\Xi}+4\mu_s)s=0$ | $1$ | $\mu_{\Xi}+4\mu_s$ |

The four is produced here by the equation and not by a convention, and this is the definitive check on the normalisation: taking the trace of the linearised matrix equation gives $\mu_s(\operatorname{tr}\mathbb{1})\operatorname{tr}\Xi$ with $\operatorname{tr}\mathbb{1}=4$ because the matrix is $4\times4$ — there is no free choice about it, and any normalisation reporting $\mu_{\Xi}+2\mu_s$ has counted the four at half weight. The trace of the *equation* and the trace *direction* are different objects: the trace of the equation is not closed in $s$ alone once the quartics are present, since it contains $\operatorname{tr}\Xi^3$, so one cannot solve for the trace component by itself; what is closed is the subspace $\Xi\propto\mathbb{1}$, because every quartic monomial evaluated on $\Xi=c\mathbb{1}$ is a multiple of $\mathbb{1}$ — that subspace is invariant, which is why a single-field reduction exists at all. On it the equation is one scalar equation with an exact coefficient,

$$
\Xi=c\mathbb{1}:\qquad \Box c+c\Bigl[\bigl(\mu_{\Xi}+4\mu_s\bigr)+2\Lambda_4c^2\Bigr]=0,\qquad \Lambda_4\equiv\lambda_1+4\lambda_2+16\lambda_3+64\lambda_4,
$$

with $\Lambda_4$ defined as whatever multiplies $c^3$ divided by $c$ — the coefficient the trace-direction equation actually has — and evaluating the six monomials on $\Xi=c\mathbb{1}$ being how one computes it, not how one defines it.

### 4. The fermion equation, and the mass that is not in the vacuum

$$
\mathbb{M}(\Xi)=y\,\Xi_0+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb{1},\qquad \Xi_0\equiv\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb{1},\qquad \bigl(\mathbf{D}_{\partial}\,+\mathbb{M}(\Xi)\bigr)\xi=0 .
$$

$\Xi_0$ is the traceless part, so $\mathbb{M}$ splits exactly as the potential does — one term on the traceless block and one on the trace — which is why $y$ and $y'$ are two constants and not one. In the vacuum $\mathbb{M}(0)=0$, because every term is linear in $\Xi$ and the vacuum is $\Xi=0$: the equation at the vacuum is the free prototype sixteen times, each field one Weyl field, one helicity plus its antiparticle. This resolves what looks like a contradiction with the action article and is not one: there, setting $y=y'=0$ made a mass impossible because the only structure that could carry it would be gone; here the structure is present and its value in the vacuum is zero, because a Yukawa mass needs a nonzero $\Xi$ to multiply — so $y\ne0$ does not mean the fermions are massive above VR, it means the phase has the apparatus for a mass and no expectation value to feed it.

At a constant background the equation becomes free with a constant matrix and can be diagonalised, each eigenvector propagating with its eigenvalue as its mass: $\Xi_0$ acts on the quartet index, so its four eigenvalues give four masses, and the Yukawa numbers $y_{\alpha\beta}$, $y'_{\alpha\beta}$ weight which flavour pairs sit at which of them — at $\bar\Xi=0$ all four are zero and every one of the sixteen fields sits at zero mass. And squaring the equation is legitimate only for a constant background: with $\Xi$ varying, $\mathbb{M}(\Xi)$ does not commute with $-i\mathbf{D}_{\partial}\,$, so the square produces derivative-of-$\Xi$ terms that are not a mass term.

### 5. Which solutions are exact

| family | exact for the whole system? | what it costs |
|---|---|---|
| connections + vacuum elsewhere | yes, any amplitude | nothing is excited but the connections |
| scalar alone, $\xi=0$ | yes | no fermions |
| fermions in a fixed $\Xi$ | no — back-reaction omitted | the $\bar\xi\xi$ source in the scalar equation |
| coupled system | not in closed form | — |

The connections alone are an exact solution of the complete system: the connection equation is sourceless and satisfied, the scalar equation is satisfied by $\Xi=0$ with no fermion bilinear to source it, and the fermion equation by $\xi=0$ — the whole force-free content of the case lies in this family. The scalar alone is exact and genuinely nonlinear, with the invariant trace direction its only closed reduction. The fermions in a prescribed $\Xi$ are exact for that $\Xi$ but not for the coupled system, because $\xi\ne0$ puts a fermion bilinear into the scalar equation — $y_{\alpha\beta}\bar\xi_\alpha\xi_\beta$ on the traceless part and $y'_{\alpha\beta}\bar\xi_\alpha\xi_\beta$ on the trace — which is a source and not a coefficient. No closed-form family of the coupled system is known and none is claimed; what is exact is that the back-reaction is bilinear, so any perturbative treatment expands in the Yukawa numbers rather than in the coupling — the coupling is gone and the small parameter has changed.

### 6. Plane waves, and the one closed-form nonlinear solution

| sector | amplitude | on-shell condition | multiplicity |
|---|---|---|---|
| connections | transverse $\varepsilon_{\jmath}$ with $k\!\cdot\!\varepsilon=0$ | $k^2=0$ | $2\times15=30$ |
| traceless scalars | any traceless Hermitian wave | $k^2+\mu_{\Xi}=0$ | $15$ |
| trace scalar | $\propto\mathbb{1}$ | $k^2+\mu_{\Xi}+4\mu_s=0$ | $1$ |
| Weyl fields, vacuum | one helicity each | $k^2=0$ | $16$ fields |

The count of $30$ is two per label and not three, and the missing one is the gauge direction — calling it missing is the whole content of the case. Superposition holds only where the equations are linear: exact in the connection sector and the linearised scalar sector, and failing at order $\lambda$ in the full scalar sector, where the failure is the interaction the case retains.

The invariant trace direction gives the case its only exact nonlinear solution, and it is an elliptic function: for a spatially homogeneous $\Xi=c(t)\mathbb{1}$ with $\tau=\operatorname{tr}\Xi/\sqrt2=2\sqrt2\,c$,

$$
\ddot\tau+m_t^2\tau+\frac{\Lambda_4}{4}\tau^3=0,\qquad m_t^2=\mu_{\Xi}+4\mu_s,\qquad \tau(t)=A\,\mathrm{cn}\bigl(\Omega t,\kappa\bigr),\qquad \Omega^2=m_t^2+\frac{\Lambda_4}{4}A^2,\qquad \kappa^2=\frac{\Lambda_4A^2}{8\Omega^2}.
$$

Small amplitude gives $\kappa\to0$, $\mathrm{cn}\to\cos$ and the linearised trace mode; for $\Lambda_4>0$ the frequency rises with amplitude, $\Omega^2=m_t^2+\tfrac14\Lambda_4A^2$, a nonlinear frequency shift that is the signature of the quartic and the only place in the case where an amplitude-dependent quantity appears; and $\kappa\to1$ degenerates the cosine to a solitary profile, the boundary of the bounded oscillating family and not a solution inside it. It is homogeneous, one direction of sixteen, and exists as a real bounded oscillation only where the effective quartic has the sign that makes the potential grow.

### 7. What the equations are not

Three names are absent on purpose, and the reason is the same in each: the shape is inherited and the object is not. Not the Maxwell equation — $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{\imath\jmath}=0$ is Maxwell-shaped, but the object carrying it is one of fifteen connections with no source, no current and no distinguished label, and the particle the name denotes appears only after VR. Not the Proca equation — there is no vector mass at any $g_4$, and at $g_4=0$ the longitudinal part is pure redundancy, so the equation has two polarisations; a Proca equation is precisely the statement that the longitudinal part has become a mode, which is what a condensate does and therefore a below-VR phenomenon. Not the Dirac equation — the mass matrix is a $16$-component object built from $\Xi$, it vanishes in the vacuum, and the sixteen fields are not a quartet of four-component objects with a distinguished line. Not the Klein–Gordon equation — the scalar equation is a matrix equation, and its trace projection looks scalar only after the quartic is dropped; the sixteen real scalars are sixteen modes of one matrix, and no doublet structure exists above VR to make the name apt.

## Five-Sentence Summary

1. At $g_4=0$ the connection equation is sourceless and repeated fifteen times, with the transverse part the quotient and the longitudinal part only a gauge orbit, giving $30$ physical modes.
2. The scalar equation is one matrix equation whose linearisation gives fifteen traceless modes at $\mu_{\Xi}$ and one trace mode at $\mu_{\Xi}+4\mu_s$, the four forced by $\operatorname{tr}\mathbb{1}=4$.
3. The fermion equation's mass matrix is linear in $\Xi$, so it vanishes in the vacuum and leaves sixteen massless Weyl systems above VR even though $y\ne0$.
4. Connections alone, and the scalar alone, are exact solutions of the full system; fermions in a fixed $\Xi$ are exact only with the $\bar\xi\xi$ back-reaction omitted.
5. The trace direction's homogeneous mode is a Jacobi cosine with amplitude-dependent frequency, the case's only closed-form nonlinear solution, and none of the four familiar names belongs to these equations.

## One-Sentence Version

Above VR with $g_4=0$ the equations collapse to fifteen sourceless Maxwell-shaped connection equations with $30$ transverse modes, one matrix wave equation with a forced trace coefficient and one closed-form Jacobi-cosine solution on the trace direction, and sixteen free Weyl systems whose mass matrix vanishes in the vacuum.

## What This Simplification Omits

- The full display of $\nabla_{\Xi}V$'s six monomials, the monomial table computing $\Lambda_4$, the checks list, the summary, the notation table and further reading.

Kept: the boxed three equations; the variation table with the sourceless reason; the prototype equivalence and the general solution; the $\alpha$ warning and the Lorenz-gauge residual condition; the $30$-mode quotient count; both linearisation displays; the $\operatorname{tr}\mathbb{1}=4$ check; the equation-trace against trace-direction distinction; the scalar reduction with $\Lambda_4=\lambda_1+4\lambda_2+16\lambda_3+64\lambda_4$; the mass matrix and the vacuum vanishing; the four-eigenvalue statement; the squaring condition; the four-family exactness table; the plane-wave table; the $30$-against-$32$ remark; the Jacobi-cosine solution with all three limits; and all four refused names.
