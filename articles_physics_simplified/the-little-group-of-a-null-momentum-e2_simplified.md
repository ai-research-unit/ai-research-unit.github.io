# __The Little Group of a Null Momentum: $E(2)$ (simplified)__

----> <a href="../articles_physics/the-little-group-of-a-null-momentum-e2.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A massless particle's little group — the stabiliser of a null momentum — is the double cover of the Euclidean group of the plane, $E(2)$, and it is not compact; that single fact gives the massless labels one dimension instead of $2j+1$, keeps the spin's third component as the helicity, removes the other two components by a choice of representative, and admits a second, unphysical family with a continuous label.

## The Load-Bearing Ideas

### 1. The standard null momentum and its stabiliser

By a rotation every future-pointing null momentum is brought to

$$
\tilde P_{0}=\tfrac{m}{2}\bigl(e_t+i\vec u_{\mathrm r}\bigr),
$$

at the particular spatial direction $\vec u_{\mathrm r}$ — the momentum's own null direction, declared, with $\vec u_{\mathrm r}=\vec e_z$ the worked example — whose norm is zero, $\langle\tilde P_0\rangle_{\natural}=0$. The factor $\tfrac12$ is a normalisation: it gives $\tilde P_0^{2}=m\tilde P_0$, so the element is $m$ times an idempotent, and for unit mass it is the pure spinor idempotent $\tfrac12(e_t+i\vec e_z)$.

The orbit is the future cone minus the vertex, of dimension three, the sky times a positive scale, and the standard momentum is one representative, every other being $\mathrm{Cg}_{\tilde U}(\tilde P_0)$ for some $\tilde U$ (the congruence action). The stabiliser

$$
G_{\tilde P_0}=\{\tilde U\in G:\mathrm{Cg}_{\tilde U}(\tilde P_0)=\tilde P_0\}
$$

is three-dimensional, because the orbit is three-dimensional in a six-dimensional group; what follows computes its identity component.

### 2. The stabiliser is $E(2)$, with three generators and three brackets

Three independent combinations of the six Lorentz generators fix $\tilde P_0$:

$$
T_1=K_x-J_y,\qquad T_2=K_y+J_x,\qquad J_z,
$$

where $J_{\imath}=\tfrac12\vec e_{\imath}$ is the rotation generator about the $\imath$-axis and $K_{\imath}=\tfrac12 i\vec e_{\imath}$ the boost generator along it, in the block's normalisation, in which rotations are real and boosts imaginary. Their brackets are

$$
[T_1,T_2]=0,\qquad [J_z,T_1]=T_2,\qquad [J_z,T_2]=-T_1 :
$$

$T_1$ and $T_2$ commute and rotate into each other under $J_z$ — the algebra of the Euclidean group of the plane, with $T_1,T_2$ as translations and $J_z$ as the rotation — so the group is $E(2)$, and its double cover is the little group of the massless particle. All three identities are verified in the block's matrix model, together with the three parent brackets they come from, $[J_x,J_y]=J_z$, $[K_x,K_y]=-J_z$ and $[J_x,K_y]=K_z$.

$K_x$ and $J_y$ each fail to fix the momentum and their difference does, because the two failures cancel: a boost along $x$ and a rotation about $y$ tilt the closed null direction $t+z$ the same way, by equal amounts at $\tilde P_0$; the pair $K_y$ and $J_x$ cancels the same way, in the sum. That cancellation is the reason the stabiliser is larger than the rotation subgroup, and it is why the massless little group has a non-compact part at all. Exponentiating each generator and applying it to $\tilde P_0$ by the congruence confirms that all three fix it to machine precision — $J_z$ by inspection, since it rotates the $x$-$y$ plane and the momentum has no component there, and the two null combinations by the cancellation.

### 3. The two null rotations

The one-parameter groups $\exp(sT_1)$ and $\exp(sT_2)$ are the *null rotations*: not rotations and not boosts but parabolic elements, a finite $s$ giving a shear along the light-like direction. A null rotation keeps $\tilde P_0$ fixed and shears the transverse plane; on the celestial sphere it fixes exactly one point — the direction of the momentum — and moves every other point, so it is the unique kind of frame transformation with a single fixed null direction. That is the geometric reason the massless little group is bigger than the massive one: the massive little group fixes two null directions, the massless one fixes only one and therefore has more room.

Each null rotation is a limit of boosts of infinite rapidity conjugated into a finite shear; its trace is exactly $\pm2$, it is conjugate to a unipotent matrix, and it is the element the exponential chart reaches only in a limit — the massless little group is where the parabolic class lives in physics.

In the algebra both generators square to zero,

$$
T_1^{2}=0,\qquad T_2^{2}=0,\qquad N(T_1)=N(T_2)=0,
$$

so each is an N-null element and each is nilpotent of index two, both statements checked in the matrix model; and because $T^{2}=0$ the exponential terminates after one term,

$$
\exp\bigl(sT_1\bigr)=e_t+sT_1,\qquad \exp\bigl(sT_2\bigr)=e_t+sT_2 .
$$

A finite null rotation is thus the identity plus an N-null element — the unipotent form of the parabolic element written without a limit — which is why these infinite-rapidity limits are the easiest to compute: their exponential is a polynomial. Acting on a spinor, $e_t+sT_1$ is the shear $\binom{\xi_1}{\xi_2}\mapsto\binom{\xi_1}{\xi_2+s\xi_1}$ up to the normalisation of the basis: one component is unchanged and the other is shifted by it, which is the matrix form of the single fixed null direction, with $s$ measuring how far the transverse plane has been dragged. So the three parameters of $E(2)$ are the rotation angle about the momentum and the two shear parameters — the same count as the massive little group, with two angles replaced by two shears.

### 4. Helicity is the one-dimensional representation

The finite-dimensional unitary representations of $E(2)$ are one-dimensional: the translations act trivially and the rotation acts by a phase,

$$
D_h\bigl(m(\theta_{\mathrm{rot}})a\,n\bigr)=e^{ih\theta_{\mathrm{rot}}},\qquad h\in\tfrac12\mathbb{Z},
$$

and the label $h$ is the *helicity*.

The physical requirement is that a finite number of states sit over each momentum; since $T_1$ and $T_2$ are non-compact, a representation in which they act nontrivially has a continuous spectrum and infinitely many states, so finiteness forces the translations to act trivially and the representation collapses to $D_h$. The field-theoretic route says the same: a massless field carries fewer physical states than components, and the freedom that removes the extra ones shifts the polarisation along the momentum and along one transverse direction — the two directions the null rotations move — so imposing the fixing condition is imposing $T_1=T_2=0$ on the physical states, and the surviving label is the eigenvalue of $J_z$. That is why a massless spin-1 particle has two helicities and not three: the three polarisations of the massive case become two helicities plus one redundant mode, and the redundant mode is exactly the orbit of the null rotations.

$h$ is invariant under the whole Lorentz group, not merely under the little group, because a Lorentz transformation moves the momentum and adjusts the frame, and the helicity is the projection of the spin on the momentum, a scalar under that combined operation; so the helicity is a Lorentz label and not a frame-dependent one, in contrast to the spin's third component in the massive case. The two signs $\pm h$ are related by parity, which reverses the momentum and leaves the spin, so a parity-invariant theory needs both and a chiral theory may have only one — which is exactly the block's statement that the massless labels are $(0,h)$ with both signs present in a parity-invariant theory.

### 5. The continuous-spin alternative

If the translations act nontrivially the representation is infinite-dimensional and labelled by a continuous parameter: the invariant length of the "translation" part, which is the spacelike component of the Pauli–Lubanski vector — Wigner's *continuous-spin* representations.

No particle is known to carry a continuous spin, and the reason is not in the group theory: nothing in Wigner's classification forbids the family, and it is perfectly unitary. The reason is dynamical — such a particle would have a continuum of helicities and would radiate them — and the article states the group-theoretic possibility without explaining its absence. A continuous-spin particle would show a continuous distribution of angular momentum about its direction of motion instead of two discrete helicities; experiments bound the continuous-spin parameter to be small, and the bound is consistent with zero. The family is needed for the classification to be complete, and to make "the massless representations are the ones with trivial null rotations" a *choice* rather than a tautology: a reader who never sees the alternative will think the helicity is forced by the group, and it is forced only by the finiteness of the fibre.

### 6. Where the labels come from, and the contrast with the massive case

The Casimir of the Euclidean algebra is $C_{E(2)}=T_1^{2}+T_2^{2}$, which commutes with $T_1$, $T_2$ and $J_z$ — verified in the matrix model — and its eigenvalue separates the two families: it is $0$ on the physical family (trivial translations, label the helicity $h$) and nonzero on the continuous-spin family (label a continuous parameter). So the helicity's family is the one on which that Casimir vanishes, the other label being $\exp(2\pi iJ_z)$, the phase of the identity. $J_z$ commutes with nothing outside the little group, but its eigenvalue on a state is a Lorentz scalar, because the momentum is parallel to the axis of $J_z$ and the whole configuration is invariant under the combined transformation: the helicity is a little-group label that survives the induction to the Poincaré group because the little group's compact part is normalised by the momentum itself. The massless labels are $(0,h)$: a zero in the mass slot, which is $C_1$'s value, and a half-integer in the helicity slot, the phase of $J_z$ on the one-dimensional fibre; nothing else survives, since the scale of the momentum is a representative, the two shear parameters are removed by a choice of representative, and the direction is the orbit's own coordinate.

| | massive | massless |
|---|---|---|
| little group | $SU(2)$ | double cover of $E(2)$ |
| compact? | yes | no |
| labels | $(m,j)$ | $(0,h)$ |
| states per momentum | $2j+1$ | one per helicity sign |
| second Casimir | $m^{2}j(j+1)$ | $0$ |

The compactness is the whole difference: a compact little group has finite-dimensional unitary representations with a discrete label, a non-compact one has mostly infinite-dimensional ones, and the finite-dimensional survivors are one-dimensional. The "loss" of states from $2j+1$ to $1$ is not a loss at all — it is the fixing condition, and the states removed were never physical.

$E(2)$ *is* a contraction of $SU(2)$ — the Wigner–İnönü contraction takes the rotation group to the Euclidean group as the rotation's curvature goes to zero — but that contraction is not what the $m\to0$ limit of a particle does: the limit keeps the momentum's scale and sends the momentum to the cone, and the stabiliser there is three-dimensional with a non-compact part, whereas $SU(2)$ has none. So the limit is a jump in the pair (group, momentum) and not a continuous deformation: the little group grows, it does not shrink. The one continuous thing is the momentum's scale along the null direction, and it is a pure gradient for a massless particle: a null momentum has no rest frame, so its scale cannot be measured by going to a rest frame, and the physical content is the direction and the helicity — the smallest label set in the block.

## What the Article Does Not Claim

- The massless labels are not a term-by-term limit of the massive ones: the little group grows at the cone rather than shrinking.
- The vanishing of the null rotations on physical states is not forced by the group: it is forced by the finiteness of the fibre, the continuous-spin family being a unitary alternative.
- The article does not explain why continuous spin is absent from nature: that is dynamical, and only bounded experimentally.
- The helicity's invariance is not frame-dependent, unlike the spin's third component in the massive case.

## Five-Sentence Summary

1. The stabiliser of the standard null momentum $\tfrac{m}{2}(e_t+i\vec u_{\mathrm r})$ is generated by $J_z$ and the two null rotations $T_1=K_x-J_y$ and $T_2=K_y+J_x$, with brackets $[T_1,T_2]=0$, $[J_z,T_1]=T_2$, $[J_z,T_2]=-T_1$, the algebra of $E(2)$.
2. The two null rotations are parabolic shears with $T_1^{2}=T_2^{2}=0$ and $\exp(sT_i)=e_t+sT_i$, each fixing exactly one null direction and shearing the transverse plane.
3. The finite-dimensional unitary representations are one-dimensional with $D_h=e^{ih\theta_{\mathrm{rot}}}$, and $h$ is the helicity, invariant under the whole Lorentz group because it is the projection of the spin on the momentum.
4. Triviality of the null rotations is the fixing condition that removes the longitudinal mode, which is why a massless spin-1 particle has two helicities rather than three, while their non-triviality gives the unitary but unobserved continuous-spin family.
5. The little group is non-compact, so the labels are $(0,h)$ with one state per helicity sign instead of $(m,j)$ with $2j+1$, and the massless limit is a jump in the pair (group, momentum) rather than a continuous deformation.

## One-Sentence Version

The massless little group is the non-compact $E(2)$, whose two null rotations must act trivially on physical states — leaving the helicity $h\in\tfrac12\mathbb{Z}$ as the only label — and whose non-trivial action would give the unobserved continuous-spin family.

## What This Simplification Omits

- The cross-references to the massive-little-group, null-cone, Wigner-classification and frame-transformation articles, the detailed exponential-chart and matrix-model verification prose, and the Summary of Notation and Further Reading.

Kept: the standard momentum with the idempotence relation and the $\tfrac12$ normalisation; the orbit description; the stabiliser definition and dimension count; both generator definitions with $J_{\imath}$, $K_{\imath}$ and the reality convention; all three brackets and the three parent brackets; the cancellation argument and the machine-precision check with the $J_z$ inspection; the null-rotation definition, the single fixed null direction, the two-versus-one fixed-direction comparison; the infinite-rapidity limit, the trace $\pm2$ and the unipotent remark; $T_i^{2}=0$ with $N(T_i)=0$; $\exp(sT_i)=e_t+sT_i$ and the spinor shear with $s$; the three-parameter count; the one-dimensional representations with $e^{ih\theta_{\mathrm{rot}}}$ and $h\in\tfrac12\mathbb{Z}$; the finiteness and locality arguments with $T_1=T_2=0$; the two-versus-three polarisation count; the Lorentz invariance of $h$ and the parity statement; the continuous-spin definition with the spacelike Pauli–Lubanski part, the unobserved status, the dynamical reason, the experimental bound; the completeness and non-tautology points; $C_{E(2)}=T_1^{2}+T_2^{2}$ and the two families; $\exp(2\pi iJ_z)$; the $J_z$ scalar-eigenvalue argument; the $(0,h)$ reading with the scale and shear removals; the five-row contrast table; the compactness explanation and the no-loss remark; the Wigner–İnönü contraction versus the $m\to0$ jump; the scale as a pure gradient and the smallest label set; and all four disclaimers.
