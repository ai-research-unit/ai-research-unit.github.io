# __The Local Entropy Current (simplified)__

----> <a href="../articles_physics/the-local-entropy-current.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The entropy current is $\tilde J_{\Phi,\mathrm{ent}}=s_{\mathrm{ent}}\gamma\bigl(e_t+\vec v\bigr)$ ($s_{\mathrm{ent}}$ the entropy density, $\gamma$ the boost factor, $e_t$ the temporal basis slot, $\vec v=\vec v$ the velocity over the light speed), declared Hermitian so that the scalar part of its divergence is a real number — and the second law is that number's sign, $\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{ent}}\bigr)\ge0$ ($\mathrm{Sc}$ the scalar part, $(\tilde\nabla_\Phi)^{\natural}$ the algebra's own $\natural$-graded derivative), with the quantum potential entering the mass shell and not the production.

## The Load-Bearing Ideas

### 1. The current, and the one $i$ it has dropped

With the flow element $\tilde V_\Phi=\gamma\,(ie_t+\vec v)$ of norm $\langle\tilde V_\Phi\rangle_{\natural}=-1$,

$$
\tilde J_{\Phi,\mathrm{ent}}=s_{\mathrm{ent}}\,\gamma\bigl(e_t+\vec v\bigr),\qquad J_{\Phi,\mathrm{ent},t}=s_{\mathrm{ent}}\gamma,\quad J_{\Phi,\mathrm{ent},k}=s_{\mathrm{ent}}\gamma v_{k},
$$

every index low: the temporal component is the density, the spatial ones the flux. With $\gamma=\cosh\theta_{\mathrm{rap}}$ and $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ the current is $s_{\mathrm{ent}}\left(\cosh\theta_{\mathrm{rap}}\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\right)$, the proper density times the four-velocity of the flow, and the two components are the $\cosh$ and the $\sinh$ of one angle. The factor $i$ the flow element carries has been dropped in passing from the flow to the current, and that is the whole of the construction: a displacement is imaginary in its temporal slot because the corpus measures imaginary time, while a *density* is a real number per unit proper volume and its slot is real. The flow element and the current therefore differ by exactly one $i$, and that difference is what the Hermiticity declaration formalises. (The thermal element of the moving-frame article, $\tilde\beta_\Phi=\beta\gamma(ie_t+\vec v)$, is the same direction with the same $\gamma$ but anti-Hermitian, being a displacement along imaginary time — a reader with both in view will not confuse a period with an entropy.)

### 2. Hermiticity: the condition under which the second law has a truth value

The current is declared Hermitian, $\tilde J_{\Phi,\mathrm{ent}}^{*}=\tilde J_{\Phi,\mathrm{ent}}$ (the star reverses the quaternion part and conjugates the central $i$), which on the components says all four coefficients are real — and they are by construction. The declaration buys exactly one thing: it makes the scalar part real. For any element,

$$
\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde Q\bigr)=\partial_{\imath}Q_{\imath}
$$

for every element and not only a Hermitian one — a property of the operator, the two $\varepsilon$ weights of the gradient and the two signs of the scalar part cancelling in each slot. What Hermiticity adds is the reality of the right-hand side: real coefficients make $\partial_{\imath}Q_{\imath}$ a real number comparable with zero, whereas for an anti-Hermitian element the coefficients are pure imaginary and the same scalar part is $i$ times a real number — an inequality written on it would compare an imaginary quantity with zero, which is meaningless. So the declaration is not a convention about signs; it is the condition under which the second law has a truth value. The spells are equivalent — a fresh $\mathrm{Re}$ at every inequality gives the same true statements — and the corpus chooses the declaration because it is made once and inherited, while a $\mathrm{Re}$ must be repeated and can be silently dropped; the rule for the reader is that an entropy inequality here comes with a declared-Hermitian current or a written $\mathrm{Re}$, never with neither. No $\otimes$ appears in a divergence: the tensor product is for algebra products, the divergence is the algebra's own derivative contracted with the element.

### 3. The invariant is the contraction, not the quaternionic norm

With $J=a\,e_t+\vec b$, $a=\gamma s_{\mathrm{ent}}$, $\vec b=\gamma s_{\mathrm{ent}}\vec v$,

$$
J_{\Phi,\mathrm{ent},t}^{2}-\lvert\vec J_{\Phi,\mathrm{ent}}\rvert^{2}=\gamma^{2}s_{\mathrm{ent}}^{2}\operatorname{sech}^{2}\theta_{\mathrm{rap}}=s_{\mathrm{ent}}^{2}\cosh^{2}\theta_{\mathrm{rap}}\operatorname{sech}^{2}\theta_{\mathrm{rap}}=s_{\mathrm{ent}}^{2}
$$

using $\gamma^{2}\operatorname{sech}^{2}\theta_{\mathrm{rap}}=\cosh^{2}\theta_{\mathrm{rap}}\operatorname{sech}^{2}\theta_{\mathrm{rap}}=1$: boost invariant and equal to the entropy density squared in the fluid's own frame, which is what an invariant should do and what a naive current with the density in the temporal slot and no $\gamma$ would fail to do. It is not $\langle\tilde J_{\Phi,\mathrm{ent}}\rangle_{\natural}$, which is the sum of squares $a^{2}+\lvert\vec b\rvert^{2}=\gamma^{2}s_{\mathrm{ent}}^{2}(1+\tanh^{2}\theta_{\mathrm{rap}})$ and is not invariant; the sum equals the contraction exactly when the temporal coefficient is imaginary, which holds for $\tilde V_\Phi$ and $\tilde\beta_\Phi$ and not for this current, whose temporal coefficient is real by declaration. The invariant is the contraction with the corpus's $(1,-1,-1,-1)$ signs, and its positivity is what makes $s_{\mathrm{ent}}$ a density rather than a flux. The swap is the $i$ in the temporal slot: for the thermal element $a=i\beta\gamma$ the quaternionic norm is $a^{2}+\lvert\vec b\rvert^{2}=-\beta^{2}\gamma^{2}\operatorname{sech}^{2}\theta_{\mathrm{rap}}=-\beta^{2}$, while the contraction $-\beta^{2}\gamma^{2}(1+\tanh^{2}\theta_{\mathrm{rap}})$ is the quantity that is *not* invariant there — the thermal element's invariant is the norm, the current's is the contraction.

The check at $s_{\mathrm{ent}}=3$:

| $\tanh\theta_{\mathrm{rap}}$ | $\gamma$ | $a=\gamma s_{\mathrm{ent}}$ | $\lvert\vec b\rvert=\gamma\tanh\theta_{\mathrm{rap}}s_{\mathrm{ent}}$ | $a^{2}-\lvert\vec b\rvert^{2}$ |
|---|---|---|---|---|
| $0.6$ | $1.250\,000\,000$ | $3.750\,000\,000$ | $2.250\,000\,000$ | $9.000\,000\,000\,000$ |
| $0.8$ | $1.666\,666\,667$ | $5.000\,000\,000$ | $4.000\,000\,000$ | $9.000\,000\,000\,000$ |
| $0.979\,795\,897$ | $5.000\,000\,000$ | $15.000\,000\,000$ | $14.696\,938\,457$ | $9.000\,000\,000\,000$ |

The last column is $s_{\mathrm{ent}}^{2}=9$ in every row, the numerical form of the contraction and the check on where the $\gamma$ sits: a current written with $\gamma$ in both slots would fail at the second row.

### 4. The second law is one divergence, and an ideal fluid produces nothing

$$
\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{ent}}\bigr)=\partial_t\bigl(s_{\mathrm{ent}}\gamma\bigr)+\partial_{\imath}\bigl(s_{\mathrm{ent}}\gamma v_{k}\bigr)=\sigma_{\mathrm{ent}}\ge0,
$$

the continuity equation with a source, $\sigma_{\mathrm{ent}}$ the entropy production per unit coordinate volume and time — the whole of the second law in this formalism, and every other statement of it in the category is an evaluation of this one. Read as a balance: entropy in a region changes by the flux through the boundary plus the production inside. Read as an inequality: the production cannot be negative, so entropy is not destroyed anywhere. The two readings are kept apart because the balance holds for the fields and the monotonicity for the functional, which is the coarse-graining article's and is cited, not re-derived.

An ideal fluid has zero production because its entropy per particle is constant along each worldline: with $s_{\mathrm{ent}}=\sigma_{\mathrm{spc}}n_{\mathrm{num}}$ ($\sigma_{\mathrm{spc}}$ the entropy per particle, $n_{\mathrm{num}}$ the number density) and the particle current $\tilde J_{\Phi,\mathrm{num}}=n_{\mathrm{num}}\gamma(e_t+\vec v)$ conserved,

$$
\partial_{\imath}J_{\Phi,\mathrm{num},\imath}=0,\quad s_{\mathrm{ent}}=\sigma_{\mathrm{spc}}n_{\mathrm{num}}\ \Longrightarrow\ \mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{ent}}\bigr)=n_{\mathrm{num}}\gamma\,\frac{d\sigma_{\mathrm{spc}}}{dR}=0,
$$

two lines: the entropy current is the particle current times a number, so its divergence is the particle current times the gradient of that number, and the gradient is zero. This is the local form of "an ideal fluid is adiabatic", and it identifies the one thing a dissipative fluid must break: either the conservation of the particle current or the constancy of the entropy per particle. Rigidity makes this consistent — under $\partial_{\imath}v_{\Phi,\jmath}+\partial_{\jmath}v_{\Phi,\imath}=0$ the local state is determined by the local data and the adiabatic statement closes; off rigidity the closure fails and the production becomes a functional of the gradients.

### 5. Off equilibrium: a sum of squares, and the coefficients' signs

$$
\sigma_{\mathrm{ent}}=\frac{1}{T}\Bigl(\zeta_{\mathrm{blk}}\,\theta^{2}+2\digamma_{\mathrm{vis}}\,\sigma_{\mathrm{sh},\imath\jmath}\sigma_{\mathrm{sh},\imath\jmath}+\kappa_{\mathrm{th}}\,\frac{\partial_{\imath}T\,\partial_{\imath}T}{T}\Bigr)+\cdots
$$

($\zeta_{\mathrm{blk}}$ bulk viscosity, $\digamma_{\mathrm{vis}}$ shear viscosity, $\kappa_{\mathrm{th}}$ thermal conductivity, $\theta$ the expansion, $\sigma_{\mathrm{sh},\imath\jmath}$ the flow's shear, $T$ the temperature). The shear is the traceless part, $\sigma_{\mathrm{sh},\imath\jmath}=S_{\imath\jmath}-\frac13\theta\delta_{\imath\jmath}$, and that is the corpus's convention; written with the full strain rate the same stress carries $\zeta_{\mathrm{blk}}-\frac23\digamma_{\mathrm{vis}}$ in place of $\zeta_{\mathrm{blk}}$. Every term is a square times a coefficient that positivity requires non-negative, so the inequality holds if and only if the transport coefficients are non-negative — that is the *content* of the second law at first order and not a decoration on it. The first-order form is not causal and not stable — the ellipsis hides the relaxation terms restoring hyperbolicity, which the dissipative article owns and which this article does not open, because the production's *form* — a sum of squares with non-negative coefficients — survives the relaxation structure and is what the rest of the category needs. For a pure shear ($\theta=0$, $\partial_{\imath}T=0$): $\sigma_{\mathrm{ent}}=2\digamma_{\mathrm{vis}}\sigma_{\mathrm{sh},\imath\jmath}\sigma_{\mathrm{sh},\imath\jmath}/T\ge0$ — a sheared fluid heats and its entropy grows, and a negative shear viscosity would make the production negative, which is the standard argument that $\digamma_{\mathrm{vis}}\ge0$ is a consequence and not an assumption.

Evaluated once, with $\zeta_{\mathrm{blk}}=0.1$, $\theta=0.5$, $\digamma_{\mathrm{vis}}=0.2$, $\sigma_{\mathrm{sh},\imath\jmath}\sigma_{\mathrm{sh},\imath\jmath}=0.3$, $\kappa_{\mathrm{th}}=0.05$, $\partial_{\imath}T\,\partial_{\imath}T=0.4$, $T=2$: the three terms are $\zeta_{\mathrm{blk}}\theta^{2}/T=0.012\,500$, $2\digamma_{\mathrm{vis}}\sigma_{\mathrm{sh},\imath\jmath}\sigma_{\mathrm{sh},\imath\jmath}/T=0.060\,000$, $\kappa_{\mathrm{th}}\partial_{\imath}T\,\partial_{\imath}T/T^{2}=0.005\,000$, total $0.077\,500$ — every term positive, so the sign is not a coincidence of the numbers but the consequence of each coefficient being positive. (The bracket before division: $0.025\,000$, $0.120\,000$, $0.010\,000$.)

### 6. The quantum part enters the constraint, not the production

On the solutions of the polar form the state is pure, so its entropy density is zero, the entropy current is the zero element and the second law reads $0\ge0$. A reader who expects $\digamma_{\mathrm{qnt}}$ to appear as a source in the production will not find it, and the absence is a statement: gradient corrections do not dissipate. Stress conservation is a separate equation: with $\tilde\Sigma_\Psi=w_{\mathrm{fl}}e_t+i\vec S_{\mathrm P}$ ($w_{\mathrm{fl}}$ the energy density, $\vec S_{\mathrm P}$ the momentum flux) and the quantum part of the stress included, $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde\Sigma_\Psi)=0$ on the fields solving the equation of motion, and it holds *because* the flow obeys the mass shell that $\digamma_{\mathrm{qnt}}$ modifies,

$$
E^{2}-\lvert\vec p\rvert^{2}=m^{2}+2m\digamma_{\mathrm{qnt}},
$$

so the quantum potential appears in the shell and not in the production — the correction is what the flow has to satisfy, not what the flow leaks. The quantum term changes which flows conserve the stress; it does not change how much entropy a given flow produces.

Where production does come from, in an impure state (a condensate plus an excitation gas): the condensate carries the quantum stress and the gas the entropy, and their relative motion dissipates through mutual friction — proportional to the relative velocity and a friction coefficient, not to $\digamma_{\mathrm{qnt}}$, which enters only through the condensate's mass shell. The derivation of mutual friction from the rotor's equation of motion is not in the category, and the article marks it open. The entropy current here remains the single-component one; the two-component version adds a second current and lets the two exchange momentum; the spin fluid's current is not this one either, gaining a term from a second chemical potential.

## What the Article Does Not Claim

- That the first-order production is the whole story — it is not; the relaxation structure belongs to the dissipative article.
- That the entropy current of a spin fluid is this one — it is not.
- That mutual friction has been derived here — it has not.
- That the coarse-graining functional and this current are the same object — they are not: the functional is a number attached to a state, the current a field attached to a fluid, and the two halves of one theorem live in different articles.
- That $\sigma_{\mathrm{ent}}\ge0$ for every flow has been checked — that is a theorem about the transport coefficients, not an arithmetic fact; the numbers check only the norm identity and the decomposition of the production.
- That the quantum stress's conservation is established here — that is the polar-form article's.

## Five-Sentence Summary

1. The entropy current is the entropy density times the flow element with the one $i$ dropped, its temporal component the density and its spatial ones the flux, declared Hermitian so its four coefficients are real.
2. Hermiticity is exactly the condition under which the scalar part of the divergence — the plain divergence of the four components — is a real number, and that is why the declaration, made once here, gives the second law a truth value and is inherited downstream.
3. The invariant is the contraction $J_t^{2}-\lvert\vec J\rvert^{2}=s_{\mathrm{ent}}^{2}$, checked at three velocities where it is $9$ in every frame, and not the quaternionic norm, which is invariant only when the temporal slot carries an $i$.
4. The second law is $\partial_t(s_{\mathrm{ent}}\gamma)+\partial_{\imath}(s_{\mathrm{ent}}\gamma v_{k})=\sigma_{\mathrm{ent}}\ge0$; an ideal fluid has zero production because its entropy per particle is constant along the flow, and off equilibrium the production is a sum of squares over the dissipative channels whose sign is the non-negativity of the transport coefficients.
5. The quantum potential enters the mass shell and not the production — the pure state's current vanishes and the second law is saturated — while the production of an impure state comes from mutual friction between the condensate and the gas.

## One-Sentence Version

The entropy current is the entropy density carried by the flow with its temporal slot made real, its self-contraction is the proper entropy density squared, its divergence is the second law and vanishes for an ideal fluid while being a sum of squares with non-negative coefficients off equilibrium, and the quantum potential enters that constraint's mass shell rather than the production.

## What This Simplification Omits

- The introduction's list of what is absorbed from neighbouring articles, the comparison of the two live spellings of the divergence and the remarks on $\otimes$, the detailed thermal-element norm computation beyond its result, the placement discussion of "what is left to be said", and the summary, notation table and further reading.

Kept: the current with its dropped $i$; Hermiticity and the reality argument with the equivalences and the reader's rule; the contraction versus norm distinction with the $-\beta^{2}$ contrast and the full velocity table; the divergence, both readings, the ideal-fluid derivation with rigidity; the production with all coefficients, the shear case, the complete numerical evaluation; the quantum constraint with the shell; the two-component mechanism with the open derivation; and all six "not claimed" items.
