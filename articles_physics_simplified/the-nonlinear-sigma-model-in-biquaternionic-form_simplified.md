# __The Nonlinear Sigma Model in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-nonlinear-sigma-model-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework supplies two nonlinear sigma models — one on the central phase $\mathrm{U}(1)\cong\mathbb{S}^1$ and one on the unit real quaternions $\mathbb{H}^1_{\mathbb{B}}\cong\mathrm{SU}(2)\cong\mathbb{S}^3$ — and on both the two-derivative Lagrangian is the biquaternion norm of the field's derivative, so the target manifold's invariant metric is the algebra's own norm:

$$
\mathcal{L}_2=-\frac{f^2}{2}\,\mathrm{Sc}\!\left(\overline{\partial\tilde{U}/\partial R_{1,\imath}}\;\partial\tilde{U}/\partial R_{1,\imath}\right),
$$

with $\tilde{U}$ the group-valued field, $f$ the decay constant (dimensions of mass), $\mathrm{Sc}$ the scalar part, and the overall minus sign the one that makes the kinetic term positive.

A nonlinear sigma model is a field theory whose fields take values in a curved target manifold and whose Lagrangian is the kinetic energy of the map from spacetime into that manifold; its construction begins with the coset of a spontaneously broken continuous symmetry, the field transforming as $\tilde{U}\mapsto g_L\tilde{U}g_R^{*}$ with $g_L,g_R$ in the group, the diagonal $g_L=g_R$ being the unbroken subgroup realised linearly and $g_L=g_R^{*}$ the broken directions.

## The Load-Bearing Ideas

### 1. The coset count fixes the number of fields

There are $\dim(G/H)$ Goldstone fields, one per broken generator and no more; a linear model with the same symmetry contains the same number of Goldstones plus a heavy radial field, and the nonlinear model is the limit in which the radial field is removed, the scale of that freezing being the decay constant $f$.

The nonlinear sigma model is therefore not postulated: it is what the linear model becomes below the mass of its radial mode, and the reduction fixes the decay constant of the framework's own field.

### 2. The non-abelian target is the unit sphere $\mathbb{S}^3$

The framework's non-abelian compact group is

$$
\mathbb{H}^1_{\mathbb{B}}=\bigl\{\tilde{U}\in\mathbb{B}_H:\tilde{U}\tilde{U}^{\natural}=e_t\bigr\},
$$

which is $\mathrm{SU}(2)$, with manifold the unit sphere $\mathbb{S}^3\subset\mathbb{B}_H$; its Lie algebra is spanned by the three anti-Hermitian generators $e_a$, so the Goldstone field is $\vec{\pi}=\sum_a\pi_ae_a\in\mathfrak{su}(2)\subset\mathbb{B}_\Phi$ and $\tilde{U}=\exp(\vec{\pi}/f)$.

Because $\vec{\pi}^2=-|\pi|^2e_t$, the exponential is explicit,

$$
\tilde{U}=\cos\frac{|\pi|}{f}\,e_t+\frac{\sin(|\pi|/f)}{|\pi|/f}\,\frac{\vec{\pi}}{f},
$$

and the unit-norm condition is the identity $\cos^2+\sin^2=1$. The group element itself is neither Hermitian nor anti-Hermitian; only its generator $\vec{\pi}$ has a definite sector.

Expanding at quadratic order, $\tilde{U}=e_t+\vec{\pi}/f+\cdots$ with $\mathrm{Sc}(e_ae_b)=-\delta_{ab}$, gives $\mathcal{L}_2=\tfrac12\bigl[\sum_a\bigl((\partial\pi_a/\partial r'_t)^2-(\vec{\nabla}_\Phi\pi_a)^2\bigr)\bigr]+O(\pi^4)$, the canonical kinetic term of three real Goldstone fields; the higher terms are the interactions, all of them derivative and all fixed by the geometry, each coefficient being the corresponding structure constant of $\mathrm{SU}(2)$ contracted with the momenta.

### 3. The abelian target, the central phase and the axion

| Case | Target | Field | Two-derivative Lagrangian |
|---|---|---|---|
| abelian | $\mathrm{U}(1)\cong\mathbb{S}^1$ | $\tilde{U}=\exp(i\pi/f)e_t\in\mathbb{B}_C$ | $\tfrac12\bigl[(\partial\pi/\partial r'_t)^2-(\vec{\nabla}_\Phi\pi)^2\bigr]$, exactly |
| non-abelian | $\mathrm{SU}(2)\cong\mathbb{S}^3$ | $\tilde{U}=\exp(\vec{\pi}/f)$ | abelian form plus derivative interactions |

The abelian equality is exact because the phase field's biquaternion norm carries no $\pi$-dependent factor: the abelian model is free. Its target is the circle of phases, with the shift symmetry $\pi\to\pi+\text{const}$ realised nonlinearly, and the compactness of the phase is the statement $\pi\sim\pi+2\pi f$ — the statement that makes the axion's potential periodic.

### 4. The derivative expansion is what makes the model effective

The Lagrangian is a sum of terms with increasing numbers of derivatives,

$$
\mathcal{L}=\mathcal{L}_2+\mathcal{L}_4+\mathcal{L}_6+\cdots,\qquad \mathcal{L}_{2n}\sim\frac{f^2}{\Lambda^{2n-2}}\,\partial^{2n},
$$

with $\Lambda$ the scale of the sector integrated out — in the framework the radial mass $m_h=\sqrt{\digamma_{\mathrm{qtc}}}\,v_0$ — and each term carrying a coefficient of order one in units of $f$ and $\Lambda$. The two-derivative term fixes the target geometry and the decay constant; the four-derivative terms correct it.

The coset count then reads: abelian, $G=\mathrm{U}(1)$, $H=\{1\}$, one field on $\mathbb{S}^1$; non-abelian, $G=\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ broken to the diagonal $H=\mathrm{SU}(2)_V$, three fields on $\mathbb{S}^3$.

One exception is worth stating: in two spacetime dimensions the $O(N)$ nonlinear sigma model is asymptotically free and its coupling grows in the infrared, so it is a genuine interacting quantum field theory rather than only a low-energy expansion.

### 5. What the framework supplies and what it does not

The derivative expansion and the power counting are standard and imported; the framework's contribution is that the target manifold, its invariant metric and the flat connection of the group-valued field are all read off from the algebra — the target is the compact subgroup manifold, the metric is the biquaternion norm, $ds^2=\tfrac12\mathrm{Sc}\bigl(\overline{\tilde{U}^{*}d\tilde{U}}\,\tilde{U}^{*}d\tilde{U}\bigr)$, and a unit real quaternion is the framework's rotation element, so the sigma-model field is a spacetime-dependent rotor.

The flatness is established and recomputed: $j_{\imath}=\tilde{U}^{*}\partial_{\imath}\tilde{U}$ satisfies $\partial_{\imath}j_{\jmath}-\partial_{\jmath}j_{\imath}+[j_{\imath},j_{\jmath}]=0$, verified numerically to the finite-difference error, and $\mathcal{L}_2$ is invariant under the global left–right action, verified exactly.

The gap, left visible: the framework's group-valued field realises a *global* $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ symmetry of the principal chiral model, but it does not supply the axial–vector decomposition of currents tied to chirality, nor the Wess–Zumino–Witten term, nor the anomaly — the WZW term being the topological term, a five-dimensional integral whose variation is a four-dimensional total derivative, with a quantised coefficient tied to the anomaly — because those belong to the spinor sector and to the general connection apparatus.

## Five-Sentence Summary

1. A nonlinear sigma model is the low-energy limit of a broken symmetry, with $\dim(G/H)$ Goldstone fields transforming as $\tilde{U}\mapsto g_L\tilde{U}g_R^{*}$.
2. The framework's non-abelian target is $\mathbb{H}^1_{\mathbb{B}}\cong\mathrm{SU}(2)\cong\mathbb{S}^3$, with $\tilde{U}=\exp(\vec{\pi}/f)$ whose unit norm is the identity $\cos^2+\sin^2=1$.
3. Its two-derivative Lagrangian, the biquaternion norm of the derivative, expands to the canonical kinetic term of three Goldstones with all interactions derivative and fixed by the geometry.
4. The abelian target is the central phase circle $\mathbb{S}^1$, where the model is exactly free and the compactness $\pi\sim\pi+2\pi f$ makes the axion's potential periodic.
5. The derivative expansion with $\mathcal{L}_{2n}\sim f^2\partial^{2n}/\Lambda^{2n-2}$ is imported, while the target, metric and flat connection come from the algebra — but the axial current decomposition, the Wess–Zumino–Witten term and the anomaly do not.

## One-Sentence Version

On targets $\mathbb{S}^1$ and $\mathbb{S}^3$ the framework's two-derivative sigma model is the biquaternion norm of the field's derivative, giving free abelian and interacting non-abelian Goldstone dynamics from the algebra's own metric, with the WZW term and the anomaly left to the spinor sector.

## What This Simplification Omits

- The introduction's survey of the general model, the companion-article list, the full coset-construction derivation, the linear-to-nonlinear reduction with the potential, the metric's line-element derivation, the biquaternion-reading section, the open questions, the summary, the notation table and the further reading.

Kept: the claim with the two targets and the boxed Lagrangian; the definition of the model and the left–right action; the $\dim(G/H)$ count and the radial-field removal; the $\mathbb{H}^1$ definition with the explicit exponential and the $\cos^2+\sin^2$ identity; the sector caveat on the generator; the quadratic expansion to the canonical term and the structure-constant interactions; the abelian-versus-non-abelian table with the exact free result; the compactness $\pi\sim\pi+2\pi f$; the derivative series with $m_h=\sqrt{\digamma_{\mathrm{qtc}}}\,v_0$; the two coset counts; the two-dimensional $O(N)$ exception; the metric with its line element; the numerically verified flatness and exact invariance; and the three-part gap including the WZW description.
