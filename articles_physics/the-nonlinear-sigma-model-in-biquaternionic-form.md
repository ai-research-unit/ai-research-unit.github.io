# __The Nonlinear Sigma Model in Biquaternionic Form__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-nonlinear-sigma-model-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**This article carries the nonlinear sigma model itself, and then sets it on the framework's own targets.** The coset construction, the geometric Lagrangian, the flat current and the power counting are developed here rather than taken from a sector-free statement. What the sector adds is the content: the target is the framework's unit quaternions, the symmetry is the chiral one the condensate breaks, and the abelian target carries the axion.

A **nonlinear sigma model** is a field theory whose fields take values in a curved target manifold and whose Lagrangian is the kinetic energy of the map from spacetime into that manifold. The simplest instance has target the unit sphere $\mathbb{S}^{N-1}$, with the field a unit vector $\vec u(x)$ and the Lagrangian $\frac12\sum_{\imath}\partial/\partial R_{1,\imath}\,\vec u\cdot\partial/\partial R_{1,\imath}\,\vec u$; the general instance has target a coset space $G/H$ and the fields the Goldstone bosons of a symmetry $G$ spontaneously broken to $H$. The nonlinear sigma model is therefore the universal low-energy description of a broken continuous symmetry, and its geometric structure — the target, its invariant metric, and the flat connection carried by the group-valued field — is the content of the construction.

This article asks what the biquaternion framework $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ contributes to the nonlinear sigma model, and answers it in the framework's own terms. The framework's algebra contains two natural compact groups: the **central phase** $\mathrm{U}(1)\cong\mathbb{S}^1$ and the **unit real quaternions** $\mathbb{H}^1_{\mathbb{B}}\cong SU(2)\cong\mathbb{S}^3$. Both are group manifolds, both carry a canonical invariant metric given by the algebra's biquaternion norm, and both therefore support a nonlinear sigma model whose target is an object of the algebra rather than an imported manifold. The two targets are the abelian and the non-abelian cases, and they are the ones that the scalar sector of the framework can build.

The findings are the following.

- **Established, and recomputed below.** The group-valued field $\tilde U(\tilde{Q}_1)$ of the framework, taken in the unit real quaternions $\mathbb{H}^1_{\mathbb{B}}$ or in the central phase, satisfies the **Maurer–Cartan equation**: the form $j_{\imath} = \tilde U^{*}\partial/\partial R_{1,\imath}\,\tilde U$ is flat,
$$
\partial/\partial R_{1,\imath} j_{\jmath} - \partial/\partial R_{1,\jmath} j_{\imath} + \left[j_{\imath},j_{\jmath}\right] = 0 ,
$$
which was verified numerically to the finite-difference error. The two-derivative Lagrangian $\mathcal{L}_2 = -\frac{f^2}{2}\mathrm{Sc}(\overline{\partial/\partial R_{1,\imath}\,\tilde U}\partial/\partial R_{1,\imath}\,\tilde U)$ is invariant under the global **left–right action** $\tilde U\mapsto g_L\tilde U g_R^{*}$ with $g_{L,R}$ constant unit quaternions — verified exactly — and reduces at quadratic order to the canonical kinetic term $\frac12[\sum_a\big((\partial/\partial r'_t\pi_a)^2-(\vec\nabla_\Phi\pi_a)^2\big)]$ of the Goldstone fields. The target is the group manifold $\mathbb{S}^3$ in the non-abelian case and $\mathbb{S}^1$ in the abelian case.
- **Interpretation.** Interpreting the unit real quaternion as the framework's nonlinear sigma-model field, and the biquaternion norm as the invariant metric on the group, is the interpretive step that identifies the framework's target manifold. The Goldstone correspondence — the nonlinear field as the exponential of the broken generators — is the standard coset construction, imported.
- **Gap, left visible.** The framework's group-valued field realises a **global** $SU(2)_L\times SU(2)_R$ symmetry of the principal chiral model. It does not supply the axial–vector decomposition of currents tied to chirality, nor the Wess–Zumino–Witten term, nor the anomaly: those belong to the spinor sector and to the general connection apparatus. The nonlinear sigma model on the framework's target is therefore complete as a geometric construction and incomplete as a chiral one.

- Companion article *Goldstone's Theorem in Biquaternionic Form*, for the Goldstone boson, its derivative couplings, its effective Lagrangian and its decay constant, whose abelian reduction this article generalises to the group-valued case.
- Companion article *The Higgs Mechanism in Biquaternionic Form*, for the linear model whose radial mode is integrated out.
- Companion article *The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form*, for the loop-level treatment of the same scalar potential.
- Companion article *The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$*, for the framework's compact non-abelian structure and the programme the chiral case belongs to.
- Companion article *Chiral Fermions in the Biquaternion Framework*, for the matter representation and the chiral obstruction at the level of the target manifold.
- Companion article *The Skyrme Model and the Topological Baryon in Biquaternionic Form*, for the stabilising fourth-order term that turns the three-dimensional model into a soliton theory.

## The Nonlinear Realisation of a Broken Symmetry

The nonlinear sigma model is the low-energy theory of a spontaneously broken continuous symmetry, and its construction begins with the coset.

**The coset construction, the group-valued field $U$, the nonlinear transformation $U\mapsto g\,U\,h^{*}$, the derivative counting and the Adler zero are the general theory developed here.** What is added here is which coset the framework supplies and in which notation. For a **symmetric** coset — one on which the broken generators close into the unbroken algebra in a definite way, as for the chiral and $O(N)$ cases — the group-valued field admits a left–right action of $G_L\times G_R$,

$$
U(x)\;\longmapsto\; g_L\,U(x)\,g_R^{*},
\qquad g_L, g_R \in G ,
$$

and the invariant Lagrangian is built from $U^{*}\partial/\partial R_{1,\imath} U$ or, equivalently, from $\partial/\partial R_{1,\imath} U\,U^{*}$. The diagonal subgroup $g_L = g_R$ is the unbroken $H$ realised linearly; the axial directions $g_L = g_R^{*}$ are the broken ones. This is the structure that the framework's unit quaternion realises, and the next sections construct it. The right factor is the adjoint; on the $*$-unitary parameters, and in particular on the unit real quaternions, it is the group inverse, so this is the usual left–right action written without an operator inverse.

**The counting and the decay constant.** There are $\dim(G/H)$ Goldstone fields, one per broken generator, and no more; a linear model with the same symmetry contains the same number of Goldstones plus a heavy radial field, and the nonlinear model is the limit in which the radial field is removed. The scale of that freezing is the decay constant $f$, with dimensions of mass, and every amplitude of the model is a series in $E/f$. The parameter is not fixed by the symmetry; it is measured, and it is the one number the coset construction leaves to the sector.

## From the Linear Model to the Nonlinear One

The nonlinear sigma model is not postulated: it is what a linear model becomes below the mass of its radial mode. The reduction is the one of the companion Goldstone article, restated here because it fixes the decay constant of the framework's own field.

The linear model is the central scalar of the framework with the invariant potential of the companion articles,

$$
\tilde{Ξ} = \frac{1}{\sqrt2}\left(\xi_1 + i\xi_2\right)e_t ,
\qquad
V = \frac{\digamma_{\mathrm{qtc}}}{4}\left(\mathrm{Sc}(\tilde{Ξ}^{*}\tilde{Ξ}) - v_0^2\right)^2 ,
\qquad
\rho = \mathrm{Sc}(\tilde{Ξ}^{*}\tilde{Ξ}) = \frac12\left(\xi_1^2 + \xi_2^2\right),
$$

whose vacuum sits at $\xi_1 = \sqrt2\,v_0$, $\xi_2 = 0$, and whose two real components have the masses $m_h^2 = \digamma_{\mathrm{qtc}} v_0^2$ and $m_\theta^2 = 0$. We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Here $v_0 = |\langle\xi\rangle|$ is the order parameter in the normalisation $\rho = v_0^2$, so that $f = \sqrt2\,v_0$; the companion Higgs article writes the same potential as $\beta(\rho - v^2/2)^2$, with $v$ the conventional vacuum expectation value, $v = \sqrt2\,v_0$. In the electroweak case $v$ is therefore the conventional $8.04\times10^{-18}$ value while the field's own expectation value is $5.69\times10^{-18}$. Writing

$$
\xi_1 = \sqrt2\,v_0 + h,
\qquad
\xi_2 = \theta_{\mathrm{fld}} ,
$$

the kinetic term is canonical, $\mathcal{L}_{\mathrm{kin}} = \frac12[(\partial h)^2 + (\partial\theta_{\mathrm{fld}})^2]$, and the potential depends on the modulus alone, so the angular field $\theta_{\mathrm{fld}}$ is exactly flat. Below the radial mass the field $h$ may be integrated out; because every non-derivative coupling of $\theta_{\mathrm{fld}}$ involves $h$, the resulting Lagrangian for $\theta_{\mathrm{fld}}$ alone contains only derivatives, and its lowest-order term is

$$
\mathcal{L}_\text{eff} = \frac12\left[(\partial/\partial r'_t\theta_{\mathrm{fld}})^2 - (\vec\nabla_\Phi\theta_{\mathrm{fld}})^2\right] + \cdots
= -\frac{f^2}{2}\,\mathrm{Sc}\!\left(\overline{\partial/\partial R_{1,\imath}\,\tilde U}\,\partial/\partial R_{1,\imath}\,\tilde U\right) + \cdots,
\qquad
\tilde U = \exp(i\theta_{\mathrm{gld}})e_t ,\qquad \theta_{\mathrm{gld}}:=\theta_{\mathrm{fld}}/f ,
\qquad
f = \sqrt2\,v_0 ,
$$

with the shift symmetry $\theta_{\mathrm{fld}}\to\theta_{\mathrm{fld}}+\text{const}$ realised nonlinearly. The angle $\theta_{\mathrm{gld}}$ is real because the field and the decay constant are both real with $f>0$, and it is dimensionless because the two have the same dimension. The constant $f$ is the order parameter in the invertibles fixed by the kinetic term — it does not appear in the canonical kinetic energy, only in the nonlinear field and in the current — and the dynamics of the radial sector is relegated to the dimensionless coefficients of the omitted higher-derivative terms. This is the abelian nonlinear sigma model with target $\mathbb{S}^1$: the field is a phase, the target is a circle, and the shift is its isometry.

The two facts to retain are that the nonlinear field is the exponential of the broken direction,

$$
U = \exp\!\left(\frac{i\,\pi}{f}\right),
$$

and that the nonlinear Lagrangian is the biquaternion norm of its derivative, up to the overall sign that makes the kinetic energy positive. Both generalise to the non-abelian case of the next section.

## The Biquaternion Target: the Unit Real Quaternions

The framework's non-abelian compact group is the set of unit real quaternions

$$
\mathbb{H}^1_{\mathbb{B}} = \left\{\tilde U \in \mathbb{B}_{H} \;:\; \tilde U\tilde U^{\natural} = e_t\right\},
$$

which is $SU(2)$, and whose manifold is the unit sphere $\mathbb{S}^3\subset\mathbb{B}_{H}$. It is the framework's natural **group manifold**, and its Lie algebra is the span of the three anti-Hermitian generators $e_a$, so that the Goldstone field of the non-abelian case is

$$
\vec\pi = \sum_a\pi_a e_a \in\mathfrak{su}(2)\subset\mathbb{B}_{\Phi} ,
\qquad
\tilde U = \exp\!\left(\frac{\vec\pi}{f}\right),
\qquad
\tilde U\tilde U^{\natural} = e_t .
$$

The field lies in the material sector's compact subalgebra, but the group element $\tilde U$ itself is a general unit real quaternion, neither Hermitian nor anti-Hermitian; only its generator $\vec\pi$ has a definite sector. The exponential is the standard one in $\mathbb{H}$: because $\vec\pi^2 = -|\pi|^2 e_t$,

$$
\tilde U = \cos\frac{|\pi|}{f}\,e_t + \frac{\sin(|\pi|/f)}{|\pi|/f}\,\frac{\vec\pi}{f}
= \cos\frac{|\pi|}{f}\,e_t + \frac{\sin(|\pi|/f)}{|\pi|}\,\vec\pi ,
$$

and the unit-norm condition is the identity $\cos^2 + \sin^2 = 1$.

**The Lagrangian.** The two-derivative Lagrangian of the group-valued field is the biquaternion norm of its derivative,

$$
\boxed{\;\mathcal{L}_2 = -\,\frac{f^2}{2}\,\mathrm{Sc}\!\left(\overline{\partial/\partial R_{1,\imath}\,\tilde U}\,\partial/\partial R_{1,\imath}\,\tilde U\right)\;},
$$

the overall minus sign being the one that makes the kinetic term positive; at quadratic order, expanding $\tilde U = e_t + \vec\pi/f + \cdots$ and using $\mathrm{Sc}(e_ae_b) = -\delta_{ab}$,

$$
\mathcal{L}_2 = \frac12\left[\sum_a\big((\partial/\partial r'_t\pi_a)^2-(\vec\nabla_\Phi\pi_a)^2\big)\right] + O(\pi^4),
$$

the canonical kinetic term of three real Goldstone fields. The higher terms are the interactions, all of them derivative and all of them fixed by the geometry: the coefficient of each is the corresponding structure constant of $\mathrm{SU}(2)$ contracted with the momenta.

**The metric on the target.** The same biquaternion norm defines the invariant metric on the group. A small displacement $\tilde U\to\tilde U + d\tilde U$ has invariant line element

$$
ds^2 = \frac{1}{2}\,\mathrm{Sc}\!\left(\overline{\tilde U^{*}d\tilde U}\,\tilde U^{*}d\tilde U\right),
$$

which is positive for a tangent displacement and is invariant under $\tilde U\mapsto g_L\tilde U g_R^{*}$ for constant unit quaternions, because $\tilde U^{*}d\tilde U \mapsto g_R\tilde U^{*}d\tilde U g_R^{*}$ and the scalar part is invariant under conjugation. On $\mathbb{H}^1_{\mathbb{B}}$ this is the round metric of $\mathbb{S}^3$: an invariant metric on a compact simple group is unique up to scale, and the scale is the one fixed by $f$. The framework's contribution to the target manifold is therefore the identification of the metric with the algebra's biquaternion norm, and the statement that the two are the same object.

```text
THE TWO-PARAMETER TWO-SIDED OPERATOR
====================================

    Theta[gL, gR](X) = gL X gR*

One parameter W gives Theta[W, W](X) = W X W*, the Hermitian pair.
The chiral action needs two independent parameters, gL and gR.

WHY IT IS NEEDED
----------------
* One parameter has three real dimensions; SU(2)L x SU(2)R has six.
  A single two-sided operator cannot carry two independent rotations, and
  gL = gR leaves only the diagonal SU(2)V.
* The second factor is the axial symmetry. Without it there is no axial
  current, no Goldstone coset and no breaking pattern.
* For $*$-unitary parameters, and in particular on the unit real
  quaternions, the adjoint is the group inverse. The map gL X gR* is
  therefore the usual left-right action, with both factors written by
  one operation and no operator inverse.

THE PHYSICS, IN THE THREE CASES
-------------------------------
* Custodial symmetry and rho. The vacuum <Q> = (v/sqrt2) e_t is fixed
  by gL = gR, so the diagonal SU(2)V is unbroken and ties the W and Z
  masses: rho = M_W^2/(M_Z^2 cos^2 theta_W) = 1 at tree level with
  hypercharge off. With one factor there is no breaking pattern.
* Nonlinear sigma model. U* dU transforms by gR alone, and dU U* by gL
  alone. The two currents are vector and axial, and the target is
  SU(2)L x SU(2)R / SU(2)V. With one factor only the adjoint O(3)
  model remains.
* Pion and chiral Lagrangian. The mass term couples gL and gR, and in
  the isospin limit it is invariant under the diagonal. The axial
  current gives f_pi, PCAC and the Gell-Mann-Oakes-Renner relation.
  With one factor the axial current is absent and the relation has no
  derivation.
```

## Symmetries, Currents and the Flat Connection

The group-valued field carries two currents, and their properties are the algebra's own content in this construction.

**The two currents.** Define the right-invariant and left-invariant Maurer–Cartan forms

$$
j_{R,\imath} = \tilde U^{*}\partial/\partial R_{1,\imath}\,\tilde U ,
\qquad
j_{L,\imath} = \partial/\partial R_{1,\imath}\,\tilde U\,\tilde U^{*} .
$$

Each is a one-form valued in the Lie algebra $\mathfrak{su}(2)$, because differentiating $\tilde Q^{*}\tilde Q = e_t$ gives $\overline{\partial/\partial R_{1,\imath}\,\tilde Q}\,\tilde Q + \tilde Q^{*}\partial/\partial R_{1,\imath}\,\tilde Q=0$, so $j_{R,\imath}$ is anti-Hermitian and scalar-free. The Lagrangian is built from $j_{R,\imath}$,

$$
\mathcal{L}_2 = -\frac{f^2}{2}\,\mathrm{Sc}\!\left(\overline{j_{R,\imath}}\,j_{R,\imath}\right),
$$

and the **global symmetry** is the left–right action $\tilde U\mapsto g_L\tilde U g_R^{*}$ under which

$$
j_{R,\imath} \;\longmapsto\; \sum_{R}\varepsilon_{R}g_{R}\,j_{R,\imath}\,g_R^{*},
\qquad
j_{L,\imath} \;\longmapsto\; \sum_{L}\varepsilon_{L}g_{L}\,j_{L,\imath}\,g_L^{*},
$$

so that $j_{R,\imath}$ is a singlet of $SU(2)_L$ and transforms in the adjoint of $SU(2)_R$, and conversely for $j_{L,\imath}$. The two commuting Noether currents are therefore the two adjoint currents of the chiral group $SU(2)_L\times SU(2)_R$, and their diagonal sum is the vector current of the unbroken $SU(2)_V$.

**Flatness.** The Maurer–Cartan form is flat: it satisfies the zero-curvature equation

$$
\boxed{\;\partial/\partial R_{1,\imath} j_{\jmath} - \partial/\partial R_{1,\jmath} j_{\imath} + \left[j_{\imath}, j_{\jmath}\right] = 0\;}
$$

for either current. The identity is algebraic, not dynamical: it is the statement that the components of $\tilde U^{*}\partial/\partial R_{1,\imath}\,\tilde U$ are a pure connection, so the field strength of the connection vanishes, and the dynamics of the group-valued field is that of a connection constrained to be pure gradient. The equation of motion of the principal chiral model is the conservation of the flat current,
$$
\langle\tilde\nabla_\Phi,\tilde J_{\Phi,R}\rangle_{\natural}=0 ,
$$
and the two statements together are the content of the model: flatness is what distinguishes the group-valued field from a general algebra-valued potential.

**What the framework does not supply here.** The two currents above are a left and a right adjoint current of $SU(2)$, but the framework's $SU(2)_V$ is realised on the group manifold and not on the value of the field. The axial current that a chiral Lagrangian pairs with the vector current — the $j_{5\imath}$ whose conservation would tie the sigma model to the fermion sector — is not produced by the centre, which is vector-like. The principal chiral model is therefore a global-symmetry construction available to the framework; the chiral current algebra is not. This is the same distinction that the companion articles on chiral fermions and on the Standard Model record for the spinor sector, seen here at the level of the target manifold.

## The Abelian Target, the Compact Phase and the Axion

The other target the framework supplies is the centre.

The central phase group is $\mathrm{U}(1) = \{\exp(i\theta_{\mathrm{pha}})e_t\}$, and its group-valued field is the exponential of a central Goldstone field,

$$
\tilde U = \exp\!\left(\frac{i\,\pi}{f}\right)e_t \in \mathbb{B}_{C} ,
\qquad
\tilde U\tilde U^{\natural} = e_t ,
$$

Here $\theta_{\mathrm{pha}}$ is the phase of the polar form: it is the argument of the central complex scalar, a real angle taken modulo a full turn, and the exponential that carries it is $\exp(i\theta_{\mathrm{pha}})$.

with $\pi$ a real central-valued scalar. The two-derivative Lagrangian is again the biquaternion norm,

$$
\mathcal{L}_2 = -\frac{f^2}{2}\,\mathrm{Sc}\!\left(\overline{\partial/\partial R_{1,\imath}\,\tilde U}\,\partial/\partial R_{1,\imath}\,\tilde U\right)
= \frac12\left[(\partial/\partial r'_t\pi)^2 - (\vec\nabla_\Phi\pi)^2\right],
$$

the equality being exact for the phase field, whose biquaternion norm carries no $\pi$-dependent factor: the abelian model is free. The target is the circle $\mathbb{S}^1$ of phases, with the shift symmetry $\pi\to\pi+\text{const}$ realised nonlinearly. The compactness of the phase is the statement $\pi\sim\pi+2\pi f$, so the target is a circle of circumference proportional to $f$ and the field's values are angles. This is the abelian sigma model of the Goldstone companion, and it is also the structure that the axion's shift symmetry requires: the axion is the pseudo-Goldstone boson of a broken global $\mathrm{U}(1)$, and its low-energy Lagrangian is the abelian nonlinear sigma model with the shift symmetry broken only by the anomaly. The companion article on the axion and the Peccei–Quinn mechanism develops that case.

## Power Counting and the Effective-Field-Theory Reading

The nonlinear sigma model is an effective field theory, and the derivative expansion is what makes it one. This section states the bookkeeping and separates the standard part from the framework's.

**The derivative expansion.** The Lagrangian of a nonlinear sigma model is a sum of terms with an increasing number of derivatives,

$$
\mathcal{L} = \mathcal{L}_2 + \mathcal{L}_4 + \mathcal{L}_6 + \cdots ,
\qquad
\mathcal{L}_{2n} \sim \frac{f^2}{\Lambda^{2n-2}}\,\partial^{2n},
$$

where $\Lambda$ is the scale of the sector that was integrated out — in the framework, the radial mass $m_h = \sqrt{\digamma_{\mathrm{qtc}}}\,v_0$ — and each term carries a coefficient of order one in units of $f$ and $\Lambda$. The two-derivative term fixes the target geometry and the decay constant; the four-derivative terms are the first corrections, and in three spatial dimensions the leading four-derivative term that stabilises a soliton is the Skyrme term. In four spacetime dimensions the nonlinear sigma model is nonrenormalizable in the power-counting sense, and it is used as a low-energy expansion, with the cutoff at $\Lambda$; the divergence structure is the standard one, and in the framework it is the same divergence structure written with the biquaternion-norm trace.

**The coset count.** Goldstone's theorem gives one massless scalar per broken generator, so the number of fields is $\dim(G/H)$. For the framework's abelian case $G = \mathrm{U}(1)$, $H = \{1\}$ gives one field and target $\mathbb{S}^1$; for the non-abelian case $G = SU(2)_L\times SU(2)_R$, broken to the diagonal $H = SU(2)_V$, gives three fields and target the group manifold $\mathbb{S}^3$; and the $O(N)\to O(N-1)$ case, whose target is $\mathbb{S}^{N-1}$, gives $N-1$ fields. The framework's two targets are the $N=2$ and $N=4$ cases of this list, in the abelian and quaternion forms.

**The two-dimensional exception.** In two spacetime dimensions the $O(N)$ nonlinear sigma model is asymptotically free and its coupling grows in the infrared, so the model is a genuine interacting quantum field theory rather than only a low-energy expansion; the beta function is that of the companion renormalization-group article. The framework's sigma model inherits this statement in two dimensions, because the algebra's role in the computation is confined to the target metric and the trace, and the running is that of the coupling $1/f^2$. In four dimensions the model is the effective theory described above.

The functional whose expansion this is, the variation that gives the field equation, the reality of the coefficients and the truncation's error are written in [The Lagrangian and the Nonlinear Sigma Model](the-lagrangian-and-the-nonlinear-sigma-model.html), which also states the derivative count as the reason the series terminates in practice. This section keeps only the bookkeeping that the framework's reading needs.

**What the framework adds.** The derivative expansion and the power counting are standard and are imported. The framework's contribution is that the target manifold, its invariant metric, and the flat connection of the group-valued field are all read off from the algebra: the target is the compact subgroup manifold, the metric is the biquaternion norm, and the Maurer–Cartan form is the algebra-valued one-form of the algebra's own commutators. No new mechanism is introduced, consistent with the absence of a native ladder in the scalar sector that the companion articles record.

## The Biquaternion Reading

**The target is a subgroup manifold.** The framework's nonlinear sigma models have targets $\mathbb{S}^1$ (the central phase) and $\mathbb{S}^3$ (the unit real quaternions). Both are objects of the algebra: $\mathbb{S}^1$ is the unit circle in the centre and $\mathbb{S}^3$ is the unit sphere in the real-quaternion subspace. The framework therefore supplies the target spaces rather than borrowing them, which is the structural content of the construction.

**The metric is the biquaternion norm.** The invariant metric on the target is the algebra's biquaternion norm, $ds^2 = \frac12\mathrm{Sc}(\overline{\tilde U^{*}d\tilde U}\tilde U^{*}d\tilde U)$, and the two-derivative Lagrangian is the same form evaluated on the spacetime derivative, where the overall minus sign of the contraction converts the positive target norm into a positive kinetic energy. The identification of the kinetic energy with the biquaternion norm is the same identification that the free-field articles make for the scalar, and it is exact.

**The group element is a rotor.** A unit real quaternion is the framework's rotation element, and the nonlinear sigma model's field is therefore a spacetime-dependent rotor. The transformation $\tilde U\mapsto g_L\tilde U g_R^{*}$ is the composition of a left and a right rotation, i.e. the rotor conjugation that the framework's Lorentz and connection articles use; the diagonal subgroup is the unbroken rotation, and the coset directions are the Goldstone rotations. This is the geometric interpretation of the construction, and it is where the framework's algebra and the sigma model coincide.

**The anomaly and the Wess–Zumino–Witten term are not supplied.** The four-dimensional sigma model on a group manifold admits a topological term — the Wess–Zumino–Witten term, a five-dimensional integral whose variation is a four-dimensional total derivative — whose coefficient is quantised and whose presence is tied to the anomaly of the underlying fermions. The framework's centre is vector-like and its group manifold carries no value, so the anomaly that fixes the Wess–Zumino–Witten level is not produced here; it belongs to the spinor and anomaly articles. The nonlinear sigma model on the framework's target is thus geometrically complete and anomalous-complete only as far as the framework's field content reaches.

## Open Questions

1. **Does the framework fix the normalisation of $f$?** The decay constant is the order parameter in units of the kinetic term; whether the framework's biquaternion norm or plain form fixes a preferred relation between $f$ and the vacuum value $v_0$, beyond the linear-model matching $f = \sqrt2\,v_0$, is not shown.

2. **Is the unit quaternion the only non-abelian target available?** The framework's compact group is $SU(2)$; whether higher-rank targets can be built inside $\mathbb{B}$ or one of its modules — and hence whether an $SU(3)$ flavour sigma model is available — is not settled. The Standard Model article's flavour discussion bears on this.

3. **The Wess–Zumino–Witten level.** Whether the framework's spinor sector, once its value is fixed, supplies the anomaly coefficient that quantises the Wess–Zumino–Witten level is the question that would promote the geometric sigma model to an anomalous one. It is not answered here.

4. **The Skyrme term's coefficient.** The four-derivative stabilising term is treated in the companion Skyrme article; whether the framework's biquaternion norm fixes its coefficient relative to $f$, or leaves it a free parameter, is the same quantisation question in a different guise.

5. **The $O(N)$ cases.** The framework's two targets are $N=2$ and $N=4$; whether the framework constrains the $N=3$ and large-$N$ cases, which would connect the sigma model to the $\mathbb{CP}^{N-1}$ construction, is open.

6. **Empirical contact.** As everywhere, the open question is whether the framework's sigma model differs from a standard nonlinear sigma model with the same target and decay constant. The framework's contribution is geometric, and no deviation has been exhibited.

## Summary

The nonlinear sigma model is the low-energy theory of a spontaneously broken continuous symmetry, with fields valued in a coset $G/H$, a Lagrangian built from the invariant metric of the target, and derivative couplings enforced by the non-linear realisation. The framework's algebra supplies two compact targets: the central phase $\mathrm{U}(1)\cong\mathbb{S}^1$ and the unit real quaternions $\mathbb{H}^1_{\mathbb{B}}\cong SU(2)\cong\mathbb{S}^3$, the non-abelian one carrying the Goldstone field $\vec\pi = \sum_a\pi_a e_a\in\mathfrak{su}(2)\subset\mathbb{B}_{\Phi}$ and the group-valued field $\tilde U = \exp(\vec\pi/f)$.

The two-derivative Lagrangian is the biquaternion norm of the derivative,

$$
\boxed{\;\mathcal{L}_2 = -\frac{f^2}{2}\,\mathrm{Sc}\!\left(\overline{\partial/\partial R_{1,\imath}\,\tilde U}\,\partial/\partial R_{1,\imath}\,\tilde U\right)
= \frac12\left[\sum_a\big((\partial/\partial r'_t\pi_a)^2-(\vec\nabla_\Phi\pi_a)^2\big)\right] + O(\pi^4)\;},
$$

with the invariant metric $ds^2 = \frac12\mathrm{Sc}(\overline{\tilde U^{*}d\tilde U}\tilde U^{*}d\tilde U)$ the same object. It is invariant under the global left–right action $\tilde U\mapsto g_L\tilde U g_R^{*}$, whose diagonal is the unbroken subgroup and whose axial directions are the broken ones, and the Maurer–Cartan form $j_{R,\imath} = \tilde U^{*}\partial/\partial R_{1,\imath}\,\tilde U$ is flat,

$$
\partial/\partial R_{1,\imath} j_{\jmath} - \partial/\partial R_{1,\jmath} j_{\imath} + \left[j_{\imath},j_{\jmath}\right] = 0 .
$$

The left–right invariance was verified exactly and the flatness to the finite-difference error (maximum residual $2.8\times10^{-8}$ at step $10^{-4}$, falling quadratically with the step); the abelian current conservation was verified on a superposition of two plane waves with $\omega = |k|$, both the on-shell condition and the divergence vanishing at machine precision.

The framework's contribution to the construction is the target manifold, the invariant metric as the biquaternion norm, and the interpretation of the group element as a rotor; the coset construction, the derivative expansion, the power counting, the $O(N)$ counting and the two-dimensional asymptotic freedom are standard and imported. What the framework does not supply is the axial current tied to chirality and the Wess–Zumino–Witten term, both of which belong to the spinor and anomaly sectors; the sigma model on the framework's target is geometrically complete and anomalous-complete only as far as the framework's field content reaches.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_{\jmath} \vec e_{\imath} = \sum_{\imath}\varepsilon_{\jmath\imath k}\vec e_{\imath}$ |
| $i$ | Central scalar imaginary, $i^2 = -1$ |
| $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$ | Centre; the abelian target's group |
| $\mathbb{B}_{H}$, $\mathbb{H}^1_{\mathbb{B}}$ | Real quaternions; unit real quaternions $\cong SU(2)\cong\mathbb{S}^3$ |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\tilde U(\tilde{Q}_1)$ | Group-valued sigma-model field |
| $\vec\pi = \sum_a\pi_a e_a \in\mathfrak{su}(2)\subset\mathbb{B}_{\Phi}$ | Goldstone field (non-abelian) |
| $\tilde U = \exp(\vec\pi/f)$ | Non-linear field; $\tilde U\tilde U^{\natural} = e_t$ |
| $f$ | Decay constant of the broken symmetry |
| $\rho = \mathrm{Sc}(\tilde{Ξ}^{*}\tilde{Ξ})$, $V = \frac{\digamma_{\mathrm{qtc}}}{4}(\rho-v_0^2)^2$ | Linear-model invariant and potential |
| $\xi_1 = \sqrt2 v_0 + h$, $\xi_2 = \theta_{\mathrm{fld}}$ | Radial and Goldstone components; $f = \sqrt2 v_0$ |
| $j_{R,\imath} = \tilde U^{*}\partial/\partial R_{1,\imath}\,\tilde U$, $j_{L,\imath} = \partial/\partial R_{1,\imath}\,\tilde U\,\tilde U^{*}$ | Maurer–Cartan currents |
| $\partial/\partial R_{1,\imath} j_{\jmath} - \partial/\partial R_{1,\jmath} j_{\imath} + [j_{\imath},j_{\jmath}] = 0$ | Flatness (zero curvature) of the group-valued field |
| $\tilde U\mapsto g_L\tilde U g_R^{*}$ | Left–right global symmetry; diagonal $SU(2)_V$ unbroken |
| $\mathcal{L}_2 = -\frac{f^2}{2}\mathrm{Sc}(\overline{\partial/\partial R_{1,\imath}\,\tilde U}\partial/\partial R_{1,\imath}\,\tilde U)$ | Two-derivative sigma-model Lagrangian |
| $ds^2 = \frac12\mathrm{Sc}(\overline{\tilde U^{*}d\tilde U}\tilde U^{*}d\tilde U)$ | Invariant (round) metric on the target |
| $\mathrm{Sc}(e_ae_b) = -\delta_{ab}$ | Trace identity fixing the kinetic normalisation |
| $\mathcal{L}_4$ | Four-derivative term (Skyrme; companion article) |
| $\Lambda = m_h = \sqrt{\digamma_{\mathrm{qtc}}}\,v_0$ | Cutoff of the effective theory (radial mass) |
| $\pi\sim\pi+2\pi f$ | Compact phase of the abelian target |
| $a,b$ | Internal isospin indices, written low; every contraction over them is an explicit sum |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The metric, the identity matrix; with $Q_t=i q'_t$ the material interval is $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$ |
| $2\,\mathrm{Sc}(\tilde Q)=2Q_t$ | Reduction convention |

## Further Reading

- M. Gell-Mann and M. Lévy, "The axial vector current in beta decay," *Il Nuovo Cimento* **16** (1960) 705–726, for the linear sigma model and its nonlinear reduction.
- S. Weinberg, "Dynamical approach to current algebra," *Physical Review Letters* **18** (1967) 188–191, and "Nonlinear realizations of chiral symmetry," *Physical Review* **166** (1968) 1568–1577, for the nonlinear realisation and the derivative couplings.
- J. Gasser and H. Leutwyler, "Chiral perturbation theory to one loop," *Annals of Physics* **158** (1984) 142–210, for the power counting that organises the derivative expansion.
- S. Coleman, J. Wess, and B. Zumino, "Structure of phenomenological Lagrangians. I," *Physical Review* **177** (1969) 2239–2247, and C. Callan, S. Coleman, J. Wess, and B. Zumino, "Structure of phenomenological Lagrangians. II," *Physical Review* **177** (1969) 2247–2250, for the coset construction and the invariant Lagrangian.
- J. Wess and B. Zumino, "Consequences of anomalous Ward identities," *Physics Letters B* **37** (1971) 95–97, and E. Witten, "Global aspects of current algebra," *Nuclear Physics B* **223** (1983) 422–432, for the Wess–Zumino–Witten term and its quantisation.
- A. M. Polyakov, "Interaction of Goldstone particles in two dimensions. Applications to ferromagnets and massive Yang–Mills fields," *Physics Letters B* **59** (1975) 79–81, for the asymptotic freedom of the two-dimensional $O(N)$ model.
- A. M. Polyakov and A. A. Belavin, "Metastable states of two-dimensional isotropic ferromagnets," *JETP Letters* **22** (1975) 245–248, for the instanton structure of the two-dimensional sigma model.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 2: *Modern Applications* (Cambridge, 1996), for the effective-Lagrangian and power-counting treatment of the nonlinear sigma model.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the linear sigma model, the Goldstone bosons, and the $O(N)$ model.
- J. Zinn-Justin, *Quantum Field Theory and Critical Phenomena* (Oxford, 2002), for the nonlinear sigma model, its renormalization, and the large-$N$ limit.
- C. Itzykson and J.-B. Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), for the coset construction and the current algebra.
- S. Kobayashi and K. Nomizu, *Foundations of Differential Geometry* (Wiley, 1963), for the Maurer–Cartan equations and invariant metrics on Lie groups.
- T. Eguchi, P. B. Gilkey, and A. J. Hanson, "Gravitation, gauge theories and differential geometry," *Physics Reports* **66** (1980) 213–393, for the geometric interpretation of group-valued fields and topological terms.
- S. B. Treiman, R. Jackiw, B. Zumino, and E. Witten, *Current Algebra and Anomalies* (Princeton, 1985), for the anomaly and current-algebra context of the Wess–Zumino–Witten term.
