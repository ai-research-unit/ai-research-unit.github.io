# __The QCD Piece: Eight Generators, Three Colours, One Coupling (simplified)__

----> <a href="../articles_physics/the-qcd-piece-eight-generators-three-colours-one-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The strong interaction contributes one row to the forty-seven — a single monomial with one coupling, one colour structure and a sum over six flavours and three colours folded inside it:

$$
\mathcal{L}_{\mathrm{QCD}}=-g_s\sum_f\sum_{\imath}\varepsilon_{\imath}\bar q_f\mathbf{g}_{\imath} T_aq_f\,G_{a,\imath}\;\longrightarrow\;\text{one row, one constant }g_s,
$$

with the eight generators entering through the matrix $T_a$, the three colours through the trace that multiplies it, and the coupling the same for every quark — nothing in the row depends on which flavour carries the colour.

One row and not eighteen because a reader who multiplies six flavours by three colours is counting the components of the sum; the piece is the monomial, and the sums over flavour and colour are inside it.

**The block.** This row is one of the five gauge-interaction rows inside $\mathcal L_{1/2}$ in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

## The Load-Bearing Ideas

### 1. The piece, with the sums explicit

$$
\mathcal{L}_{\mathrm{QCD}}=-g_s\sum_{f=u,d,s,c,b,t}\;\sum_{\alpha,\beta=1}^{3}\sum_{\imath}\varepsilon_{\imath}\bar q_{f\alpha}\mathbf{g}_{\imath}(T_a)_{\alpha\beta}\,q_{f\beta}\,G_{a,\imath},
$$

with $a$ summed from $1$ to $8$, $\alpha,\beta$ the colour indices, $f$ the flavour index and $G_{a,\imath}$ the gluon field.

| Ingredient | Object | Count | Where it comes from |
|---|---|---|---|
| colour generators | $T_a=\tfrac12\lambda_a$ | $8$ | the adjoint of $\mathrm{SU}(3)_c$ |
| colours | $\alpha,\beta$ | $3$ | the fundamental of $\mathrm{SU}(3)_c$ |
| flavours | $f$ | $6$ | the quark content |

The algebra of the generators is $[T_a,T_b]=i\sum_cf_{abc}T_c$ and $\mathrm{tr}(T_aT_b)=\tfrac12\delta_{ab}$: the first is what makes the gluon self-interactions, the second is what makes the colour factor of a quark leg $C_F=\tfrac43$ — both properties of the representation, neither a parameter of the list.

Why the coupling is one number: colour is unbroken, so the vacuum carries no colour and every colour index is treated the same way, and flavour is a symmetry of the gauge interaction, so the gluon couples to the colour current and not to the flavour index — one coefficient for the whole row is the statement that $\mathrm{SU}(3)_c$ is unbroken and flavour-blind.

### 2. The vertex and the colour factor

For a gluon of colour $a$, momentum $p$ and Lorentz index $\mu$ attached to a quark line, the Feynman rule is $-ig_s\mathbf{g}_{\imath} T_a$. Contracting two generators gives

$$
\sum_a T_{a,\alpha\beta}T_{a,\beta\gamma}=C_F\delta_{\alpha\gamma},\qquad C_F=\frac{N_c^2-1}{2N_c}=\frac{4}{3},
$$

with $N_c=3$ the number of colours — the number multiplying every quark-line colour trace, fixed by $N_c$ and not a measurement.

The gluon does not couple to leptons because the lepton fields are colour singlets: the generator acts as zero on a singlet, and that absence is the statement that leptons carry no colour, which is why the row is built from quarks alone. The gluon does not couple to the photon or the $Z$ because the gluon carries colour and no electroweak charge while the photon and $Z$ carry no colour — a coupling would need a field carrying both, and the content has none.

### 3. What the row does not fix

The mass basis is invisible to colour: the rotation that diagonalises the quark masses acts on flavour indices and commutes with $T_a$, so the row is the same in every flavour basis — which is why QCD has no mixing matrix, the one in the charged current appearing there because the weak ladder changes flavour and colour does not.

The coupling runs: $g_s$ is one of the eighteen constants at a stated scale, its value elsewhere given by the renormalisation-group equation, and the one-loop coefficient is negative, which is asymptotic freedom — the running is a property of the coefficient and not a new row. The $\theta$ term is not part of the row: $G\tilde G$ is a total derivative and contributes no vertex, being the nineteenth parameter and none of the pieces. The further numbers are $\alpha_s=g_s^2/4\pi$, and the row count is one for six flavours and three colours.

## Five-Sentence Summary

1. QCD contributes a single row with one coupling, inside which sit eight generators, three colours and six flavours.
2. The generators obey $[T_a,T_b]=if_{abc}T_c$ and $\mathrm{tr}(T_aT_b)=\tfrac12\delta_{ab}$, giving both the gluon self-interactions and the quark-leg colour factor $C_F=(N_c^2-1)/2N_c=\tfrac43$.
3. One coefficient suffices because colour is unbroken and the gauge interaction is flavour-blind.
4. The row is the same in every flavour basis, so QCD has no mixing matrix, and the running of $g_s$ with its negative one-loop coefficient is a property of the coefficient, not a new row.
5. Leptons and the photon and $Z$ are absent from the row because no field in the content carries the required combination of charges.

## One-Sentence Version

The whole strong interaction is one monomial with one constant $g_s$, carrying eight generators, three colours and six flavours without any of them becoming a separate term or a separate parameter.

## What This Simplification Omits

- The summary, notation table, further reading, the ten numbered checks, and the cross-references to the census, gluon-octet, replacement-of-the-derivative and omission articles.

Kept: the claim with the boxed row; the eighteen-versus-one explanation; the standing; the fully explicit piece with every sum; the three-row ingredient table with counts and origins; both generator identities with their consequences; the single-coupling argument from unbroken colour and flavour symmetry; the Feynman rule; the $C_F$ contraction with $N_c=3$; the lepton absence; the photon and $Z$ absence; the flavour-basis independence and the no-mixing-matrix statement; the running and asymptotic freedom; the $\theta$ term's exclusion; and $\alpha_s=g_s^2/4\pi$.
