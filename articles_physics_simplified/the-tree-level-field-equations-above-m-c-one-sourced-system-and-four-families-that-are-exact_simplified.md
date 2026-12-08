# __The Tree-Level Field Equations Above $M_{\mathrm{VR}}$: One Sourced Yang–Mills System, One Matrix Wave Equation and Four Families That Are Exact (simplified)__

----> <a href="../articles_physics/the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** With the coupling restored, the tree-level Euler–Lagrange system is three equations — a sourced, nonlinear Yang–Mills equation for the fifteen connections, one covariant matrix wave equation for the sixteen real scalars, and a first-order equation for the fermions whose mass matrix vanishes at the vacuum — and only four families of solution can be written down, because the system is coupled where the force-free case decoupled.

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_4j_{a,\jmath}\quad\big|\quad D^2\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y}\quad\big|\quad\bigl(\mathbf{D}\,+\mathbb{M}(\Xi)\bigr)\xi=0
$$

## The Load-Bearing Ideas

### 1. The three variations, with the coupling in the middle column

| varied field | equation | order | linear? | coupled to |
|---|---|---|---|---|
| $A_{a,\imath}$ | $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_4j_{a,\jmath}$ | $2$ | no — $D$ contains $A$ | $\xi\bar\xi$ and $\Xi$ |
| $\Xi$ | $D^2\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y}$ | $2$ | no — quartic and covariant | $\xi\bar\xi$ |
| $\bar\xi$ | $\bigl(\mathbf{D}\,+\mathbb{M}(\Xi)\bigr)\xi=0$ | $1$ | in $\xi$, given $A$ and $\Xi$ | $A$ and $\Xi$ |

Against the force-free table, where the first row reads *yes* and the last column reads *nothing*, here the connection is sourced and therefore nonlinear, and the equation it obeys is the one the fluid chart calls the Euler equation. The two covariant derivatives are the two ways the connection acts, both carrying the single coupling:

$$
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4\sum_aA_{a,\imath}[t_a,\Xi],\qquad D_{\imath}\xi_f=\partial_{\imath}\xi_f-ig_4\sum_aA_{a,\imath}\bigl(t_a\otimes\mathbb{1}_2\bigr)\xi_f,
$$

the scalar in the adjoint and the fermion in the fundamental times a blind copy index, so the commutator and the matrix are two representations and not two conventions.

### 2. The connection equation: sourced, nonlinear and fifteen at once

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_4j_{a,\jmath},\qquad j_{a,\jmath}=\sum_f\bar\xi_f\mathbf{g}_{\jmath}t_a\xi_f+2i\operatorname{tr}\bigl((D_{\jmath}\Xi)[t_a,\Xi]\bigr).
$$

The first piece is the fermion's and the second the scalar's, and they are not of the same kind: the fermion bilinear is a number per label, while the scalar piece is bilinear in $\Xi$ and carries a derivative, so it is the current of a field that is itself charged — and that second piece is the fluid chart's centrifugal current, a flow of a stratified condensate carrying charge in its internal rotation.

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=-g_4\sum_{\imath}\varepsilon_{\imath}f_{abc}A_{b,\imath}F_{c,\imath\jmath}+g_4j_{a,\jmath}.
$$

The middle term is the transport and it is the reason no superposition holds: a sum of two solutions fails because the transport is quadratic in the fields, and a theory whose vorticity is transported by its own potential has no linear sector outside $g_4=0$. The temporal component is the Gauss law, fifteen times, with no second time derivative of $A_{a,t}$, so it constrains the canonical data — fifteen first-class constraints, each generating one gauge transformation and removing one canonical pair, leaving $2$ polarisations per label and $30$ in all. And the divergence of the equation is continuity: contracting with $D$ kills the left side identically, because a matrix commutes with itself, leaving $\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0$ on shell — so continuity is not an independent equation here either, and its ordinary version fails by the same commutator the vorticity's transport fails by.

None of this survives at $g_4=0$, and the first check is that it becomes the force-free article exactly: the source goes, the transport goes, $D\to\partial$, and the fifteen become one prototype repeated — the equation does not degenerate, it decouples.

### 3. The scalar equation: the covariant matrix wave equation

$$
D^2\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y},\qquad \nabla_{\Xi}V=2\mu_{\Xi}\Xi+2\mu_s\bigl(\operatorname{tr}\Xi\bigr)\mathbb{1}+(\text{four quartic gradients}),
$$

with $\mathcal{Y}$ the variation of the Yukawa rows, a bilinear in $\xi$ and therefore a source and not a coefficient. The covariant d'Alembertian is where the coupling re-enters:

$$
D^2\Xi=\partial^2\Xi-2ig_4\sum_{\imath}\varepsilon_{\imath}\bigl[A_{\imath},\partial_{\imath}\Xi\bigr]-ig_4\sum_{\imath}\varepsilon_{\imath}\bigl[\partial_{\imath}A_{\imath},\Xi\bigr]-g_4^2\sum_{\imath}\varepsilon_{\imath}\bigl[A_{\imath},[A_{\imath},\Xi]\bigr],
$$

and the last term is a mass-like contribution with the connection's amplitude in place of a mass, which the fluid chart reads as the centrifugal drive of the frame's rotation — so the scalar's mass is not only the potential's: in a background connection the effective curvature is shifted by the $g_4^2$ of the flow.

Linearising about the vacuum gives the spectrum: with $\Xi=\Xi_0+\frac{c}{\sqrt8}\mathbb{1}$, $\partial^2\Xi_0+\mu_{\Xi}\Xi_0=0$ for the fifteen traceless modes at $\mu_{\Xi}$, and $\partial^2c+(\mu_{\Xi}+4\mu_s)c=0$ for the trace mode. The trace direction is the one place the scalar equation is exactly the force-free equation, because a connection cannot act on the identity: on $\Xi=c\,\mathbb{1}$ every commutator with $A$ vanishes, and the quartic coefficient is $\Lambda_4=\lambda_1+4\lambda_2+16\lambda_3+64\lambda_4$, the four monomials evaluating to $4c^4$, $16c^4$, $64c^4$, $256c^4$, all divided by $4c^4$. The general solution is not available in closed form, and the obstruction is the force-free one plus one: the quartics couple the trace to the traceless part, the covariant terms couple $\Xi$ to $A$, and there is no superposition and no Fourier basis that diagonalises the system.

### 4. The fermion equation: a mass matrix that vanishes at the vacuum

$$
\mathbb{M}(\Xi)=y\,\Xi_0+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb{1},\qquad \bigl(\mathbf{D}\,+\mathbb{M}(\Xi)\bigr)\xi=0 .
$$

The mass matrix splits as $\Xi$ does, one term on the traceless block and one on the trace, which is why there are two Yukawa matrices and eight numbers; at the vacuum $\mathbb{M}(0)=0$, since every term is linear in $\Xi$, so the equation is the free prototype sixteen times. In a constant background the matrix can be diagonalised and its eigenvalues are the masses: $\Xi_0$ acts on the quartet index, so its four eigenvalues supply four masses, and $y_{\alpha\beta}$, $y'_{\alpha\beta}$ weight which flavour pairs sit at which — at $\bar\Xi=0$ all four vanish and all sixteen fields are massless. Squaring the equation is legitimate only where the background is constant: with $\Xi$ varying, $\mathbb{M}(\Xi)$ does not commute with $-i\mathbf{D}\,$, so the square produces $-i\mathbf{D}\,\mathbb{M}$ terms that are not a mass — which is why the corpus never quotes a position-dependent fermion mass. And the covariant derivative is where the coupling reaches the fermions, the same $g_4$ as in the other two equations, so the three equations carry one parameter between them.

### 5. The four families, and which are exact

| family | exact for the whole system? | what it costs |
|---|---|---|
| $A$ alone, $\Xi=\xi=0$ | yes, but not closed-form | the sourceless Yang–Mills equation is nonlinear |
| $\Xi$ alone, $A=\xi=0$ | yes | the connection is trivial |
| $\xi$ alone, $A=\Xi=0$ | yes | the source is free |
| $\xi$ in a fixed $\Xi$ | no — back-reaction omitted | the bilinear source in both equations |
| coupled | not in closed form | — |

The gauge sector alone means $\Xi=0$, $\xi=0$ and $A$ solving $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=0$ — pure gauge, or an instanton, or a superposition of well-separated ones — exact for the whole system but exact and not closed-form. The scalar sector alone takes $A=0$, $\xi=0$ and $\partial^2\Xi+\tfrac12\nabla V=0$, the force-free scalar problem verbatim. The fermions alone take $A=0$, $\Xi=0$, leaving $\mathbf{D}_{\partial}\,\xi=0$, sixteen massless Weyl fields with no interaction because $\Xi=0$ kills the Yukawa vertex. The mixed family is exact for that background and not a solution of the coupled system, because $\xi\ne0$ puts the bilinear $\mathcal{Y}$ into the scalar equation and $j$ into the connection equation. The sharpest statement of what the coupling costs: the force-free family *connections at any amplitude with everything else at the vacuum* exists here too, but the connection's equation inside it is nonlinear, so "any amplitude" becomes "any solution of a nonlinear equation" — a difference in what is known and not in what is true.

### 6. What changes when the coupling returns

| statement | at $g_4=0$ | here |
|---|---|---|
| the connection's equation | sourceless, linear, decoupled | sourced, nonlinear, coupled |
| the fifteen labels | exactly degenerate | split by the source's orientation |
| superposition | exact at any amplitude | false, from the transport term |
| the scalar's covariant d'Alembertian | ordinary | three extra terms, one of them mass-like |
| the fermion's mass matrix | zero at the vacuum | zero at the vacuum — unchanged |

The last row is unchanged and worth saying: the Yukawa mass needs a nonzero $\Xi$ to multiply, and the coupling does not supply one — so the phase is asymptotically free in the gauge sector and massless in the fermion sector at once, which is the tree-level content of the corner's "nothing is eaten".

The strongest objection — that a system with no closed-form solution and no small parameter has no content beyond its definitions — is answered by the four families and the two exact reductions: the trace direction, the constant-background fermion spectrum, the gauge sector's known solutions and the linearised spectrum about the vacuum. That is a solution space described by its islands rather than by its general element, and the islands are exact.

## Five-Sentence Summary

1. With the coupling restored the connection's equation is sourced by a fermion bilinear and a derivative-carrying scalar current, so it is nonlinear, its fifteen labels are coupled through a transport term, and superposition fails.
2. Its temporal component is fifteen first-class Gauss constraints giving thirty polarisations, and its divergence is the covariant continuity that holds only on shell.
3. The scalar obeys one covariant matrix equation whose d'Alembertian adds three terms, the last mass-like, while its trace direction reduces exactly to the force-free equation with $\Lambda_4=\lambda_1+4\lambda_2+16\lambda_3+64\lambda_4$.
4. The fermion mass matrix is linear in $\Xi$ and vanishes at the vacuum, giving sixteen massless fields, with masses read from its eigenvalues only in a constant background.
5. Four families are exact — gauge alone, scalar alone, fermions alone, and fermions in a fixed background — and the coupled system is described by those islands rather than by a general element.

## One-Sentence Version

Restoring the coupling sources the Yang–Mills equation and couples all three equations through one parameter, leaving four exact families and a solution space known by its islands.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the component-count check.

Kept: the three-equation box; the variation table; both covariant derivatives; the current with both pieces; the ordinary-derivative form and the transport argument; the Gauss-law count of thirty; the on-shell continuity; the decoupling remark; the scalar equation with $\mathcal{Y}$; the four-term $D^2$; the linearised spectrum; the trace reduction with $\Lambda_4$ and $1,4,16,64$; the obstruction; the mass matrix and its four eigenvalues; the squaring condition; the one-parameter remark; the five-row family table with its reasoning; the six-row change table; the asymptotic-freedom remark; and the objection with the islands reply.
