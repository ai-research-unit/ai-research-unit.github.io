# __The Four Field Strengths: One Kinetic Piece per Gauge Field (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-four-field-strengths-one-kinetic-piece-per-gauge-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The first four pieces of the list are the squared curvatures of the four gauge fields — gluon, photon, $Z$ and the charged pair — and there are four and not two because the electroweak sector has two neutral fields and one charged pair after the rotation, each a separate gauge field with its own curvature:

$$
\mathcal{L}_{\mathrm{con}}=-\tfrac14 G_{a,\mu\nu}G_{a,\mu\nu}-\tfrac14 F_{\mu\nu}F_{\mu\nu}-\tfrac14 Z_{\mu\nu}Z_{\mu\nu}-\tfrac12 W_{+,\mu\nu}W_{-,\mu\nu},
$$

(each product summed with the metric weight $\varepsilon=(1,-1,-1,-1)$ and summed over repeated indices, where $\varepsilon$ carries the signature and $G_{a,\mu\nu}$, $F_{\mu\nu}$, $Z_{\mu\nu}$, $W_{\pm,\mu\nu}$ are the four curvatures). All four pieces are standard; this article writes the mass-basis pieces and states the one structural difference between them.

**The block.** These four rows are $\mathcal L_1$, the spin-1 block, in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

## The Load-Bearing Ideas

### 1. Conventions: weight, covariant derivative, sign

The standard reference writes these pieces with $g_{\mu\nu}=(1,-1,-1,-1)$ and one index raised; the corpus writes every index low and the weight out, $\sum_\mu\varepsilon_\mu X_\mu Y_\mu$ with $\varepsilon=(1,-1,-1,-1)$, and that one line is the dictionary.

On the charged field,

$$
D_\mu W_{+,\nu}=\bigl(\partial_\mu+ieA_\mu+ig\cos\theta_W Z_\mu\bigr)W_{+,\nu},
$$

and on $W_{-,\nu}$ the same with the signs reversed — the two coefficients following from the charge and the isospin: the photon couples to $Q=+1$ with $e$, and the $Z$ couples to $T_3=+1$ with $g\cos\theta_W$, with $g$ the weak coupling and $\theta_W$ the mixing angle. Each kinetic term is negative so that the Hamiltonian is positive, and the sign is unchanged by the dictionary because the weight over two indices cancels the flip.

### 2. The four curvatures: three with a commutator, one without

$$
G_{a,\mu\nu}=\partial_\mu G_{a,\nu}-\partial_\nu G_{a,\mu}+g_s\sum_{b,c}f_{abc}G_{b,\mu}G_{c,\nu},
$$

$$
W_{a,\mu\nu}=\partial_\mu W_{a,\nu}-\partial_\nu W_{a,\mu}+g\sum_{b,c}\varepsilon_{abc}W_{b,\mu}W_{c,\nu},\qquad B_{\mu\nu}=\partial_\mu B_\nu-\partial_\nu B_\mu,
$$

with $f_{abc}$ and $\varepsilon_{abc}$ the structure constants of the strong and weak factors and $g_s$ the strong coupling. With $W_{3,\mu}=\cos\theta_WZ_\mu+\sin\theta_WA_\mu$ and $B_\mu=-\sin\theta_WZ_\mu+\cos\theta_WA_\mu$,

$$
F_{\mu\nu}=\sin\theta_WW_{3,\mu\nu}+\cos\theta_WB_{\mu\nu},\qquad Z_{\mu\nu}=\cos\theta_WW_{3,\mu\nu}-\sin\theta_WB_{\mu\nu},
$$

and since the rotation is constant no derivative acts on it, so both neutral curvatures are linear in the fields.

The charged curvature, with $W_{\pm,\mu}=(W_{1,\mu}\mp iW_{2,\mu})/\sqrt2$, is

$$
W_{+,\mu\nu}=\partial_\mu W_{+,\nu}-\partial_\nu W_{+,\mu}+ig\bigl(W_{3,\mu}W_{+,\nu}-W_{3,\nu}W_{+,\mu}\bigr),
$$

$$
W_{3,\mu\nu}=\partial_\mu W_{3,\nu}-\partial_\nu W_{3,\mu}+ig\bigl(W_{-,\mu}W_{+,\nu}-W_{+,\mu}W_{-,\nu}\bigr).
$$

The second of these two lines is usually left out, and it is the one that matters: it carries the $W_+W_-$ bilinear in the neutral curvature, and that bilinear is where the four-vector vertex lives. A treatment that writes only $|D_\mu W_{+,\nu}-D_\nu W_{+,\mu}|^2$ against an $A$–$Z$ background will miss the $W_+W_-W_+W_-$ structure entirely, because the structure comes from the neutral curvature and not from the charged one.

The $Z$ curvature has no commutator of its own and still produces self-interactions: the neutral field's non-abelian self-coupling is carried by the covariant derivative of the charged field and by the commutator in $W_{3,\mu\nu}$. A commutator written directly in $Z_{\mu\nu}$ would require $Z$ to rotate into something, and in the mass basis the residual group is $\mathrm{U}(1)_{\mathrm{em}}$, under which $Z$ is neutral and inert.

### 3. The four pieces and their normalisation

The charged piece carries $\tfrac12$ and the neutral ones $\tfrac14$, because $W_{+,\mu\nu}W_{-,\mu\nu}$ counts the two real components of the complex field twice.

| Piece | Field | Linearity | Self-interactions |
|---|---|---|---|
| $-\tfrac14 G_aG_a$ | gluon | non-abelian | three-gluon, four-gluon |
| $-\tfrac14FF$ | photon | abelian | none |
| $-\tfrac14ZZ$ | $Z$ | linear in the mass basis | none, in this piece |
| $-\tfrac12W_+W_-$ | $W_\pm$ | non-abelian | the six structures, with the neutral curvature |

### 4. The splitting of the neutrals, and the absence of cross terms

Before the rotation the two neutral pieces are the separate $-\tfrac14W_{3,\mu\nu}W_{3,\mu\nu}$ and $-\tfrac14B_{\mu\nu}B_{\mu\nu}$ and no mixed term exists; after it the same two pieces are $-\tfrac14F_{\mu\nu}F_{\mu\nu}$ and $-\tfrac14Z_{\mu\nu}Z_{\mu\nu}$ — one rotation on a two-dimensional space, so two pieces on both sides.

No cross term between different fields exists: $\sum_aG_{a,\mu\nu}W_{a,\mu\nu}$ is forbidden by colour and $W_{+,\mu\nu}F_{\mu\nu}$ by charge — the four pieces are separate because the residual group is a product and each curvature transforms in a different representation.

## Five-Sentence Summary

1. The list opens with four kinetic pieces, one per gauge field — gluon, photon, $Z$ and the charged pair — and not two, because the electroweak sector has three mass-basis fields besides the gluon.
2. The corpus writes every index low with the weight $\varepsilon=(1,-1,-1,-1)$, and the covariant derivative on the charged field carries $ieA_\mu$ and $ig\cos\theta_WZ_\mu$ from charge and isospin.
3. Three curvatures — gluon, $W_a$ and the charged one — carry commutators, while $B$ does not, and the neutral curvatures are linear because the rotation is constant.
4. The usually omitted line, the commutator in $W_{3,\mu\nu}$, carries the $W_+W_-$ bilinear and hence the four-vector vertex, which the charged curvature alone cannot supply.
5. The charged piece carries $\tfrac12$ against the neutral $\tfrac14$ because the complex field is counted twice, and no cross term between different fields survives colour and charge.

## One-Sentence Version

One kinetic piece per gauge field, with the charged piece at half the normalisation of the neutral ones and the four-vector vertex hiding in the neutral curvature's commutator rather than in the charged curvature.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, and the cross-references to the electroweak, QCD, complete-Lagrangian and gauge-self-interaction articles.

Kept: the claim and the reason for four rather than two; the full boxed density; the standard standing; the metric dictionary; the charged covariant derivative with both couplings and their origin; the sign argument; all three unrotated curvatures with their structure constants; the rotation and both neutral curvatures; both charged-sector curvatures including the omitted line and the missed-vertex warning; the no-own-commutator argument with the $\mathrm{U}(1)_{\mathrm{em}}$ reason; the normalisation factor with its double-counting origin; the full four-row piece table; the before/after splitting of the neutral kinetic terms; and the two forbidden cross terms.
