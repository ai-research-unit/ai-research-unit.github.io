# __The Four Field Strengths: One Kinetic Piece per Gauge Field (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-four-field-strengths-one-kinetic-piece-per-gauge-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The first four pieces of the list are the squared curvatures of the four gauge fields — gluon, photon, $Z$ and the charged pair — and there are four and not two because the electroweak sector has two neutral fields and one charged pair after the rotation, each a separate gauge field with its own curvature:

$$
\mathcal{L}_{\mathrm{con}}=-\tfrac14 G_{a,\imath\jmath}G_{a,\imath\jmath}-\tfrac14 F_{\imath\jmath}F_{\imath\jmath}-\tfrac14 Z_{\imath\jmath}Z_{\imath\jmath}-\tfrac12 W_{+,\imath\jmath}W_{-,\imath\jmath},
$$

(each product summed with the metric weight $\varepsilon=(1,-1,-1,-1)$ and summed over repeated indices, where $\varepsilon$ carries the signature and $G_{a,\imath\jmath}$, $F_{\imath\jmath}$, $Z_{\imath\jmath}$, $W_{\pm,\imath\jmath}$ are the four curvatures). All four pieces are standard; this article writes the mass-basis pieces and states the one structural difference between them.

**The block.** These four rows are $\mathcal L_1$, the spin-1 block, in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

## The Load-Bearing Ideas

### 1. Conventions: weight, covariant derivative, sign

The standard reference writes these pieces with its indefinite metric $\operatorname{diag}(1,-1,-1,-1)$ and one index raised; the corpus writes every index low and the weight out, $\sum_{\imath}\varepsilon_{\imath} X_{\imath} Y_{\imath}$ with $\varepsilon=(1,-1,-1,-1)$, and that one line is the dictionary.

On the charged field,

$$
D_{\imath} W_{+,\jmath}=\bigl(\partial_{\imath}+ieA_{\imath}+ig\cos\theta_W Z_{\imath}\bigr)W_{+,\jmath},
$$

and on $W_{-,\jmath}$ the same with the signs reversed — the two coefficients following from the charge and the isospin: the photon couples to $Q=+1$ with $e$, and the $Z$ couples to $T_3=+1$ with $g\cos\theta_W$, with $g$ the weak coupling and $\theta_W$ the mixing angle. Each kinetic term is negative so that the Hamiltonian is positive, and the sign is unchanged by the dictionary because the weight over two indices cancels the flip.

### 2. The four curvatures: three with a commutator, one without

$$
G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s\sum_{b,c}f_{abc}G_{b,\imath}G_{c,\jmath},
$$

$$
W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\sum_{b,c}\varepsilon_{abc}W_{b,\imath}W_{c,\jmath},\qquad B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath},
$$

with $f_{abc}$ and $\varepsilon_{abc}$ the structure constants of the strong and weak factors and $g_s$ the strong coupling. With $W_{3,\imath}=\cos\theta_WZ_{\imath}+\sin\theta_WA_{\imath}$ and $B_{\imath}=-\sin\theta_WZ_{\imath}+\cos\theta_WA_{\imath}$,

$$
F_{\imath\jmath}=\sin\theta_WW_{3,\imath\jmath}+\cos\theta_WB_{\imath\jmath},\qquad Z_{\imath\jmath}=\cos\theta_WW_{3,\imath\jmath}-\sin\theta_WB_{\imath\jmath},
$$

and since the rotation is constant no derivative acts on it, so both neutral curvatures are linear in the fields.

The charged curvature, with $W_{\pm,\imath}=(W_{1,\imath}\mp iW_{2,\imath})/\sqrt2$, is

$$
W_{+,\imath\jmath}=\partial_{\imath} W_{+,\jmath}-\partial_{\jmath} W_{+,\imath}+ig\bigl(W_{3,\imath}W_{+,\jmath}-W_{3,\jmath}W_{+,\imath}\bigr),
$$

$$
W_{3,\imath\jmath}=\partial_{\imath} W_{3,\jmath}-\partial_{\jmath} W_{3,\imath}+ig\bigl(W_{-,\imath}W_{+,\jmath}-W_{+,\imath}W_{-,\jmath}\bigr).
$$

The second of these two lines is usually left out, and it is the one that matters: it carries the $W_+W_-$ bilinear in the neutral curvature, and that bilinear is where the four-vector vertex lives. A treatment that writes only $|D_{\imath} W_{+,\jmath}-D_{\jmath} W_{+,\imath}|^2$ against an $A$–$Z$ background will miss the $W_+W_-W_+W_-$ structure entirely, because the structure comes from the neutral curvature and not from the charged one.

The $Z$ curvature has no commutator of its own and still produces self-interactions: the neutral field's non-abelian self-coupling is carried by the covariant derivative of the charged field and by the commutator in $W_{3,\imath\jmath}$. A commutator written directly in $Z_{\imath\jmath}$ would require $Z$ to rotate into something, and in the mass basis the residual group is $\mathrm{U}(1)_{\mathrm{em}}$, under which $Z$ is neutral and inert.

### 3. The four pieces and their normalisation

The charged piece carries $\tfrac12$ and the neutral ones $\tfrac14$, because $W_{+,\imath\jmath}W_{-,\imath\jmath}$ counts the two real components of the complex field twice.

| Piece | Field | Linearity | Self-interactions |
|---|---|---|---|
| $-\tfrac14 G_aG_a$ | gluon | non-abelian | three-gluon, four-gluon |
| $-\tfrac14FF$ | photon | abelian | none |
| $-\tfrac14ZZ$ | $Z$ | linear in the mass basis | none, in this piece |
| $-\tfrac12W_+W_-$ | $W_\pm$ | non-abelian | the six structures, with the neutral curvature |

### 4. The splitting of the neutrals, and the absence of cross terms

Before the rotation the two neutral pieces are the separate $-\tfrac14W_{3,\imath\jmath}W_{3,\imath\jmath}$ and $-\tfrac14B_{\imath\jmath}B_{\imath\jmath}$ and no mixed term exists; after it the same two pieces are $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ and $-\tfrac14Z_{\imath\jmath}Z_{\imath\jmath}$ — one rotation on a two-dimensional space, so two pieces on both sides.

No cross term between different fields exists: $\sum_aG_{a,\imath\jmath}W_{a,\imath\jmath}$ is forbidden by colour and $W_{+,\imath\jmath}F_{\imath\jmath}$ by charge — the four pieces are separate because the residual group is a product and each curvature transforms in a different representation.

## Five-Sentence Summary

1. The list opens with four kinetic pieces, one per gauge field — gluon, photon, $Z$ and the charged pair — and not two, because the electroweak sector has three mass-basis fields besides the gluon.
2. The corpus writes every index low with the weight $\varepsilon=(1,-1,-1,-1)$, and the covariant derivative on the charged field carries $ieA_{\imath}$ and $ig\cos\theta_WZ_{\imath}$ from charge and isospin.
3. Three curvatures — gluon, $W_a$ and the charged one — carry commutators, while $B$ does not, and the neutral curvatures are linear because the rotation is constant.
4. The usually omitted line, the commutator in $W_{3,\imath\jmath}$, carries the $W_+W_-$ bilinear and hence the four-vector vertex, which the charged curvature alone cannot supply.
5. The charged piece carries $\tfrac12$ against the neutral $\tfrac14$ because the complex field is counted twice, and no cross term between different fields survives colour and charge.

## One-Sentence Version

One kinetic piece per gauge field, with the charged piece at half the normalisation of the neutral ones and the four-vector vertex hiding in the neutral curvature's commutator rather than in the charged curvature.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, and the cross-references to the electroweak, QCD, complete-Lagrangian and gauge-self-interaction articles.

Kept: the claim and the reason for four rather than two; the full boxed density; the standard standing; the metric dictionary; the charged covariant derivative with both couplings and their origin; the sign argument; all three unrotated curvatures with their structure constants; the rotation and both neutral curvatures; both charged-sector curvatures including the omitted line and the missed-vertex warning; the no-own-commutator argument with the $\mathrm{U}(1)_{\mathrm{em}}$ reason; the normalisation factor with its double-counting origin; the full four-row piece table; the before/after splitting of the neutral kinetic terms; and the two forbidden cross terms.
