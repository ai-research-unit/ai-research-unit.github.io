# __The Primordial Force Law: Differentiating the Guidance Equation, and the Two Wong Terms (simplified)__

----> <a href="../articles_physics/the-primordial-force-law-and-the-two-wong-terms.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The primordial rung takes the step every charged rung takes — differentiate the first-order statement and read the force — and the result is an exact identity, checked numerically to $5\times10^{-8}$ on $O(1)$ data, whose verdict splits: the fluid's force slot has the shape of Wong's force term with four named differences, the deepest being that the object acted on is a matrix; its precession lives on the frame in the fundamental and on the vorticity in the adjoint; and neither lives on the densities, where it cannot.

## The Load-Bearing Ideas

### 1. There is no phase coordinate, so the first-order statement is the chart's transport identity

At the charged rungs the chain is action, field equation, polar decomposition, derivative of the phased statement; the primordial rung has the first three and lacks a phase to differentiate, because the phase is quotiented and not merely awkward: its stabiliser is $\mathrm{U}(1)^4$ — the four diagonal phases leave $\Xi$ unchanged — so the frame has twelve physical parameters and not sixteen. What is first order instead is the chart's identity,

$$
\Omega_{\imath,kl}=\frac{\bigl[U_{\mathrm{frm}}^{\dagger}D_{\imath}\Xi\,U_{\mathrm{frm}}\bigr]_{kl}}{\rho_l-\rho_k},\qquad k\ne l,
$$

the frame's rotation being the field's covariant derivative resolved in the eigenbasis and divided by the splitting — the numerator a momentum and the denominator an inertia, exactly as $\vec v=\vec\pi/m$ is, and not decoratively, since the splitting is what the action weighs the flow's kinetic energy by, $g_4^2(\rho_k-\rho_l)^2\lvert\Omega_{\imath,kl}\rvert^2$. As a count: twelve complex entries, one per unordered pair, six pairs, two real conditions each, twelve — the equation fixes exactly the twelve physical frame parameters and leaves the four quotiented ones free, so $16-4=12$ is the stabiliser's count and the equation's domain, an agreement that is a consistency check rather than a proof of either. It is a definition and not an equation to solve: nothing is factored here as in Madelung, and the display holds whether or not $\Xi$ satisfies any field equation. A degenerate pair has no flow — at $\rho_k=\rho_l$ the denominator vanishes while the numerator need not — so the equation is singular exactly where the theory is most symmetric, and above VR the vacuum $\Xi=0$ is the extreme case with all six pairs degenerate; the chart's six heavy vectors and six eaten directions are this rank deficiency and not an accident of the potential.

### 2. The lemma, and the numbers that check it

$$
M_{\imath}:=U_{\mathrm{frm}}^{\dagger}D_{\imath}\Xi\,U_{\mathrm{frm}}=\partial_{\imath}P+[\Omega_{\imath},P],\qquad M_{\imath,kl}=-(\rho_k-\rho_l)\Omega_{\imath,kl},\qquad \partial_{\jmath}M_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\jmath}D_{\imath}\Xi\,U_{\mathrm{frm}}-[\Omega_{\jmath},M_{\imath}],
$$

with $\mathsf{P}_{\imath,kl}:=(\rho_k-\rho_l)\Omega_{\imath,kl}$ the pair's momentum per unit charge. The lemma says what a derivative of a frame component costs: the rate of the momentum measured in the frame is the field's second covariant derivative plus the frame's rotation acting on the momentum — the price of differentiating in a basis that moves.

Nine identities were tested on random $4\times4$ data — a random Hermitian $\Xi$, a frame trajectory $U_{\mathrm{frm}}(t)=e^{tK}$ with $K$ random anti-Hermitian, a connection linear in $t$, and $g_4=0.7$ — by centred differences at step $10^{-4}$ on both nested levels:

| check | what it tests | residual |
|---|---|---|
| A | the chart identity | $5.6\times10^{-8}$ |
| B | the lemma on $O(1)$ data | $1.2\times10^{-7}$ |
| C | the entry form | $3.7\times10^{-8}$ |
| D | the pair support of $[\Omega_{\jmath},M_{\imath}]_{kl}$ at two species | $5.6\times10^{-17}$ |
| E | the same at three species | $1.4\times10^{-9}$ on $0.48$ of structure |
| F | the differentiated guidance equation, on data of size $0.6$ | $4.5\times10^{-8}$ |
| G | gauge invariance of the composite connection | $8.6\times10^{-9}$ |
| H | the spectral face of the force term | $9.2\times10^{-16}$ |
| I | that $\mathbb{F}$ is Hermitian and $[D_{\jmath},D_{\imath}]\Xi=-ig_4[\mathbb{F}_{\jmath\imath},\Xi]$ | $0$; $2.8\times10^{-12}$ |

The residuals are $\max_{k<l}\lvert(\text{left})−(\text{right})\rvert$ over pair entries at one point — a maximum modulus, so $5.6\times10^{-8}$ on $O(1)$ data is eight digits in every entry separately; row E's $0.48$ is not a ratio but $\max_{k<l}\lvert[\Omega_{\jmath},M_{\imath}]_{kl}\rvert$ itself, so $1.4\times10^{-9}$ against $0.48$ is a relative $3\times10^{-9}$ — the third-species contribution present at the $10^{-9}$ level and not absent at the $10^{-16}$ level of row D.

### 3. The differentiated guidance equation: three terms, one of them not physics

$$
\partial_{\jmath}\mathsf{P}_{\imath,kl}=-\bigl[U_{\mathrm{frm}}^{\dagger}D_{\jmath}D_{\imath}\Xi\,U_{\mathrm{frm}}\bigr]_{kl}-\bigl[\Omega_{\jmath},\mathsf{P}_{\imath}\bigr]_{kl}-\Omega_{\jmath,kl}\,\partial_{\imath}q_{kl},
$$

with $q_{kl}:=\rho_k-\rho_l$ the pair's charge, ordered so that $q_{lk}=-q_{kl}$ — the sign an orientation and not a physical asymmetry, since at $\rho_k=\rho_l$ both orderings vanish together. The third term is not physics: $\mathsf{P}=q\Omega$ gives $q\,\partial\Omega+\Omega\,\partial q$, and the second piece is a statement about a varying inertial coefficient — a pair whose splitting varies along a direction has a momentum that varies even at constant flow. The first term is the force, and on shell the $\Xi$ equation constrains it — constrains, not equals: the display's object is the trace's summand and not the trace, so substituting one into the other is not an inspection. What relating them costs: decompose $D_{\jmath}D_{\imath}\Xi$ into trace part (the equation of motion), antisymmetric part (the curvature, fixed by Bianchi) and symmetric traceless part (the chart's off-diagonal algebra) — all three then fixed, and that decomposition the article does not carry out. So the claim is the weaker and true one: the force term is not free, and the residual freedom is the fermion current.

### 4. The abelian cancellation fails, and the residue needs three species

The abelian Lorentz force is a cancellation of second derivatives and the non-abelian force is the failure of that cancellation: there the antisymmetrised Hessian $\partial_{[\jmath}\partial_{\imath]}S=0$ *is* the cancellation, while here

$$
\bigl[D_{\jmath},D_{\imath}\bigr]\Xi=-ig_4\bigl[\mathbb{F}_{\jmath\imath},\Xi\bigr],
$$

so the same derivation meets a Hessian that does not antisymmetrise to zero, and what survives is the curvature — the primordial rung's acceleration slot is a field equation while the lower rungs' were gradients.

The commutator's pair entry splits in two:

$$
\bigl[\Omega_{\jmath},\mathsf{P}_{\imath}\bigr]_{kl}=\mathsf{P}_{\imath,kl}\bigl(\Omega_{\jmath,kk}-\Omega_{\jmath,ll}\bigr)+\sum_{m\ne k,l}\bigl(\Omega_{\jmath,km}\mathsf{P}_{\imath,ml}-\mathsf{P}_{\imath,km}\Omega_{\jmath,ml}\bigr),
$$

the first multiplying the pair's momentum by the connection's diagonal entries — the pair's relative $\mathrm{U}(1)$ phase, needing only two species — and the second summing over a third label, the only place a commutator of two off-diagonal flows appears. The verification makes the distinction sharp: a two-species truncation is abelian in its pair sector exactly and not approximately, so the non-abelian term is absent at two levels and present at three. An exact two-density truncation reproduces the abelian force law and misses the curvature term entirely, and no care in an exact truncation recovers it; a matched truncation is a different object and is not excluded — what the check rules out is the exact two-species model, not the matched three-species one, and what it does not supply is the matching coefficient. So "three species or nothing" is about exactness.

### 5. The force is a commutator, and its weight is a splitting

Over $\mathbb{C}$ the Hermitian $\mathbb{F}$ is unitarily diagonalisable with real eigenvalues $f_1,\dots,f_4$, and in that basis

$$
-ig_4[\mathbb{F},\Xi]_{kl}=-ig_4(f_k-f_l)\Xi_{kl},
$$

check H's $9.2\times10^{-16}$ — the force term is the curvature acting, and in the curvature's own eigenbasis the action is a multiplication.

### 6. The two Wong terms, in two sectors

$$
m\frac{dv_{\imath}}{d\tau}=g\sum_a\sum_{\jmath}\varepsilon_{\jmath}F_{a,\imath\jmath}q_av_{\jmath},\qquad \frac{dq_a}{d\tau}=-g\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath}v_{\imath}A_{b,\imath}q_c,
$$

the first a force with a curvature, a charge and a velocity, the second the charge's precession, the statement that the charge is parallel-transported — both the equations of a probe, and the primordial fluid is not a probe, so the comparison is object by object. The fluid has the first as the commutator term with the pair label as the charge, with four named differences: the field is the fluid's own, not a background's; the charge is not conserved, $q_{kl}$ vanishing at a crossing and obeying no conservation equation; the velocity is not a vector but internal; and the deepest, the object acted on is a matrix, so the output is a matrix and the force is a commutator and not a pairing — forced by what the charge is rather than chosen. The fluid has the second in the fundamental and not the adjoint: the pair's charge is carried by the frame's column $U_{\mathrm{frm},kl}$, the frame is parallel-transported, so along a flow the pair label is rotated by the connection — Wong's second equation with the adjoint action replaced by the fundamental, because the label lives in the $\mathbf{4}$. The adjoint version exists too, on the vorticity, whose equation's middle term $-g_4f_{abc}A_{b,\imath}F_{c,\imath\jmath}$ is Wong's structure with the vorticity as the charge.

Neither Wong equation lives on the densities, which are gauge-invariant eigenvalues and cannot precess — though they are not inert: the diagonal sector carries a centrifugal force, $+2q_{kl}\sum_{\imath}\varepsilon_{\imath}\lvert\Omega_{\imath,kl}\rvert^2$, where $\Omega$ enters only as a modulus, while the off-diagonal sector is Lorentz-plus-precessional with $\Omega$ entering linearly. The two sectors are disjoint: differentiating the eigenvalue equations cannot produce the Lorentz or precession terms, and differentiating the off-diagonal guidance equation cannot produce a centrifugal term. "Precesses" means change under parallel transport along the base, and the word is available only because $\mathsf{P}$ is invariant — check G's $8.6\times10^{-9}$ being the verification that a gauge transformation leaves it unchanged.

### 7. The crossing

At $\rho_k=\rho_l$ four statements become one: the guidance equation is singular; the mass vanishes, the gauge-kinetic weight $g_4^2(\rho_k-\rho_l)^2$ being zero; the pair's charge vanishes, so a species cannot respond to a field it cannot be distinguished from; and a mode becomes eaten rather than heavy. It is not a singularity of the theory but of the chart — of labelling species by eigenvalue — and the physics there is a $\mathrm{U}(2)$ rotation that no observable can label.

### 8. It is not a general force law, in four different senses

What is general is a method, not an equation: the force is what the momentum does when the first-order statement is differentiated, and that sentence holds at every rung while the object it produces differs because the first-order statement differs. The Lorentz force is not deduced, and the reason is decisive: the residue's abelian limit is exactly zero for three reasons that are one — centrality, Non-Radiality, and left-equals-right — because the corpus's derivative acts by commutation, so an element of the centre kills the residue. This rung has no separate strong and weak force law to derive: one connection, one coupling $g_4$, fifteen generators, one $\mathrm{SU}(4)$ and not a product. The two sectors of the Standard Model are read off the broken phase — the strong group and $B-L$ as the kernel of the breaking, the weak factors arriving — the right triplet with the stage doublet's right index, the left triplet by the separate chiral assumption — which is the primordial model's recovery of the Standard Model, not a second force law at this rung. And a force law requires a material derivative, which requires a base velocity, which the primordial fluid has none of: the flow $\Omega_{\imath}$ is $\mathfrak{u}(4)$-valued and not a section of $TB_{\Phi}$, so there is no $\sum_{\imath}\varepsilon_{\imath}\Omega_{\imath}\partial_{\imath}$ and what is computed is $\partial_{\jmath}\mathsf{P}_{\imath}$ — a base gradient of momentum, a balance and not a law, because this fluid is *on* the material sector and not *in* it. What does generalise is the shape of the balance: any fluid whose momentum is a charge times a velocity has a differentiated balance of three terms — force, transport, product rule — and any fluid whose velocity is a connection has a transport term that is a commutator and hence needs three species to be non-abelian.

## Five-Sentence Summary

1. With the phase quotiented by $\mathrm{U}(1)^4$, the first-order statement is the chart's transport identity, twelve entries fixing twelve parameters with the splitting as the inertia.
2. The lemma's nine checks hold, the two-species pair support to $5.6\times10^{-17}$ and the three-species one at a relative $3\times10^{-9}$.
3. The differentiated balance has three terms, and its force term is the antisymmetrised second covariant derivative, that is the curvature, so the abelian cancellation of second derivatives fails and the residue is exactly zero only at the centre.
4. The force slot has Wong's shape with four differences — own field, non-conserved charge, internal velocity, matrix-valued output — while the precession lives in the fundamental on the frame and in the adjoint on the vorticity, and the densities carry only a centrifugal term.
5. It is a balance and not a law because the flow is $\mathfrak{u}(4)$-valued and admits no material derivative, and what generalises is the shape of the balance, not its equation.

## One-Sentence Version

Differentiating the primordial guidance equation turns the failed cancellation of second derivatives into a curvature term — a matrix-valued force of Wong's shape with four named differences, precessing in the fundamental and the adjoint but never on the densities — and because the flow has no base velocity it is a balance and not a law.

## What This Simplification Omits

- The chain's full rung-by-rung comparison, the proof of the lemma, the honesty discussion of the three places the check earns its name, the "adds and relabels" section, the open questions, the summary, the notation table and further reading.

Kept: the quotiented phase and the twelve-parameter count; the guidance equation and the inertia reading; the degeneracy warning with the $\Xi=0$ vacuum; the lemma with $\mathsf{P}$; all nine residual rows with $g_4=0.7$ and step $10^{-4}$; the differentiated equation with all three terms and the not-carried-out decomposition; the commutator identity and the antisymmetrisation; the two-term pair split with the two-species exactness and the matching caveat; the eigenbasis multiplication; both Wong displays and all four differences; the fundamental and adjoint carriers; the centrifugal term and the disjointness; the crossing's four readings; all four senses of "not general"; and the shape-of-the-balance generalisation.
