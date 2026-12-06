# __The Wigner Rotation in a Single State and in a Traced Pair (simplified)__

----> <a href="../articles_physics/the-wigner-rotation-in-a-single-state-and-in-a-traced-pair.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The unitary part $\tilde R$ of a frame change $\tilde U=\tilde L\tilde R$ (the polar split into a Hermitian boost and a unitary rotation) is registered by no single state — a rotation is an isometry of the Bloch ball that fixes $\lvert\vec s_\Psi\rvert$ and the impurity $N=\frac14(1-\lvert\vec s_\Psi\rvert^{2})$ — and only a comparison registers it, either against an object that does not rotate with it or as the variance of $\tilde R$ over a label that is then traced out.

## The Load-Bearing Ideas

### 1. On one state, a rotation moves the vector and nothing else

A rotation sends $\vec s_\Psi$ to $\mathrm{SU}(2)_{\vec n}(\omicron_{\mathrm{ang}})\vec s_\Psi$ (angle $\omicron_{\mathrm{ang}}$ about the unit axis $\vec n$) and leaves every invariant of the single state alone. At $\vec s_\Psi=(0.3,-0.5,0.6)$, where $\lvert\vec s_\Psi\rvert=0.836660026534076$ and $N=0.075000000000000$, rotations of $0.4$, $1.7$ and $3.0$ leave $\lvert\vec s_\Psi\rvert$ changed by at most $1.0\times10^{-15}$ and $N$ by exactly $0$. The reason is that a rotation is an isometry of the ball and the ball is homogeneous under rotations: every point of a sphere can be moved to every other, so the orbit is the whole sphere, and a sphere has no marked point. Hence no functional of one state can change, and the sharp claim follows — not that the rotation is hard to detect but that a single state carries no such information, so "$\tilde R$ was applied" has no truth value for it: the question is about the writing of the state in a frame and not about the state. The word "unobservable" needs care: a spin rotation is observable as a phase in interference, and the Wigner rotation is observable in interference between momentum branches; what is not observable is a rotation of a state *on its own*, and the two statements differ by the presence of a second branch.

### 2. Rotating state and axes together changes nothing

The image of $\vec s_\Psi$ under a rotation of $0.9$ about $\vec n=(1,1,0)/\sqrt2$ is the rotated vector to $1.7\times10^{-16}$, with the modulus unchanged to $0$ — which is "orientation is relational" in one line: only the angle between the state and something else is data. So $\tilde R$ has content exactly when something fails to rotate with it, and two cases exhaust the possibilities: a second object that does not rotate (a reference state, a second spin, a Hamiltonian with a fixed axis), giving a *relative* orientation; or a label over which the rotation varies and which is then discarded, giving the reduced state. Both cases need two things; neither needs one.

### 3. A traced label registers unequal rotations and nothing else

Take one spin, two branches, weights $w=0.7$ and $1-w=0.3$, branch $a$ left alone, branch $b$ rotated by $\omicron_{\mathrm{ang}}$ about $\vec u_x$, and then trace out the label:

| $\omicron_{\mathrm{ang}}$ | $\lvert\vec s_\Psi\rvert$ | $N$ |
|---|---|---|
| $0$ | $1.000000000000$ | $0$ |
| $0.5$ | $0.973953117965$ | $0.012853831002$ |
| $1.0$ | $0.898291137919$ | $0.048268257884$ |
| $\pi/2$ | $0.761577310586$ | $0.105000000000$ |
| $\pi$ | $0.400000000000$ | $0.210000000000$ |

The closed form is $\lvert\vec s_\Psi\rvert^{2}=(1-w)^{2}\sin^{2}\omicron_{\mathrm{ang}}+\bigl(w+(1-w)\cos\omicron_{\mathrm{ang}}\bigr)^{2}$, matched to twelve digits at all five angles, and nothing in it refers to the rotation as an absolute object — only to the difference between the rotations applied on the two branches. A common rotation moves nothing: with $\omicron_{\mathrm{ang}}$ the same on both branches, $\lvert\vec s_\Psi\rvert=1.000000000000000$ at $\omicron_{\mathrm{ang}}=0$, $0.7$ and $2.2$, the state being pure with its vector merely rotated.

So what the reduced state registers is the variance of $\tilde R$ over the discarded label, and only that: a constant $\tilde R$ is a relabelling, a varying one is a physical operation because it correlates the spin with the label. This is decoherence with a unitary cause, and it is the only mechanism by which a frame change reaches a reduced state.

### 4. A pure pair's entanglement is untouched by any local unitary

The concurrence of a pure two-qubit state $(a,b,c,d)$ is $C=2\lvert ad-bc\rvert$, invariant under $U_1\otimes U_2$ for any unitaries — the Schmidt decomposition's statement. Starting from $(0.8,0,0,0.6)$ with $C=0.960000000000000$, three arbitrary pairs of local rotations, including the unequal pair $(2.1,0.4)$, return $0.960000000000000$ exactly. A Wigner rotation applied to one spin, or to both with the same angle, therefore does nothing to the entanglement, and any claim that a boost changes a pair's entanglement must explain how the boost does something other than apply one unitary per factor.

### 5. The pair that does change: rotation distributed over a traced label

Let the state be $\bigl(\lvert\digamma_{\mathrm{st}}\rangle\lvert p_a\rangle+\lvert\digamma_{\mathrm{st}}\rangle\lvert p_b\rangle\bigr)/\sqrt2$ with the Bell state $\lvert\digamma_{\mathrm{st}}\rangle=(\lvert\uparrow\uparrow\rangle+\lvert\downarrow\downarrow\rangle)/\sqrt2$, branch $a$ getting the identity on both spins and branch $b$ getting $\mathrm{SU}(2)_{\vec u_z}(\omicron_{\mathrm{ang}})$ on both, then trace out the label. The concurrence is exactly $\lvert\cos\omicron_{\mathrm{ang}}\rvert$ and the purity exactly $(1+\cos^{2}\omicron_{\mathrm{ang}})/2$, matched to twelve digits: at $\omicron_{\mathrm{ang}}=0$ they are $1.000000000000$ and $1.000000000000$, at $0.3$ they are $0.955336489126$ and $0.956333903727$, at $0.6$ they are $0.825335614910$ and $0.840589438619$, at $1.0$ they are $0.540302305868$ and $0.645963290863$, at $\pi/2$ they are $0.000000000000$ and $0.500000000000$, and at $\pi$ they are again $1.000000000000$ and $1.000000000000$. The state is a mixture of two Bell states related by a relative rotation, and the mixture of two orthogonal Bell states at $\omicron_{\mathrm{ang}}=\pi/2$ is the maximally mixed state, with neither entanglement nor purity. The recovery at $\pi$ is not an error: a rotation by $\pi$ on a spin is $-i\sigma_z$, so on both factors it is $-\sigma_z\otimes\sigma_z$, which acts as $+1$ on $\lvert\digamma_{\mathrm{st}}\rangle$ — the two branches are then the same ray and the state is pure again, so the concurrence is *not* monotone in the frame's rotation.

### 6. The corrected statement about frames

Frame-dependent entanglement is a property of the trace, not of the frame. The frame change applied to both spins of a branch is a local unitary and cannot change entanglement on its own; what changes it is that the rotation differs between branches while the branch label is summed out. The frame supplies the variation and the trace supplies the loss: both are needed, and neither alone is enough. Orientation is not a property a state has but a relation between a state and something else, and what that something else must be is the article's contribution.

## What the Article Does Not Claim

- It does not claim the Wigner rotation is unobservable — only that one state does not register it; interference and the relative orientation of two states do.
- It does not claim entanglement is subjective: the concurrence in the tables is a property of the reduced density matrix and is as objective as any number; what is frame-dependent is *which* reduced density matrix one is discussing.
- It does not re-derive the Wigner angle: the companion has the closed form, the axis and the numerical checks, and this article takes the angle as given.
- It does not settle which degrees of freedom a real experiment traces out — that is a question about the apparatus, and the formulas hold for any choice.
- It does not claim the $\lvert\cos\omicron_{\mathrm{ang}}\rvert$ result is about tracing *rather than* frames; it claims it is about both, the frame supplying the variation and the trace the loss.

## Five-Sentence Summary

1. A rotation of one state is an isometry of the ball that leaves $\lvert\vec s_\Psi\rvert$ fixed to $1.0\times10^{-15}$ and $N$ to $0$, so no invariant of a single state changes and "$\tilde R$ was applied" has no truth value for it.
2. Rotating the state and the axes together changes nothing, the image vector being the rotated vector to $1.7\times10^{-16}$, so only a relative orientation is data.
3. A rotation that varies over a discarded label is registered — with weights $0.7$ and $0.3$ the reduced modulus runs from $1$ to $0.400000000000$ and the impurity from $0$ to $0.210000000000$, matching the closed form to twelve digits — while a common rotation moves nothing.
4. A pure pair's concurrence is untouched by any local unitary, $0.960000000000000$ after three arbitrary local rotations, so a boost acting as one unitary per factor cannot change entanglement.
5. A pair's concurrence does change when the rotation varies over a traced label, being $\lvert\cos\omicron_{\mathrm{ang}}\rvert$ with purity $(1+\cos^{2}\omicron_{\mathrm{ang}})/2$ and recovering to one at $\pi$ — so frame-dependent entanglement is a statement about the trace, the frame supplying the variation and the trace the loss.

## One-Sentence Version

No single state registers the unitary part of a frame change, because a rotation is an isometry of a homogeneous ball; only a comparison does — either against an object that does not rotate or, in the reduced state, as the variance of that rotation over a discarded label, which is the entire content of frame-dependent entanglement.

## What This Simplification Omits

- The introduction's restatement of the companion results, the summary of notation (concurrence $C=2\lvert ad-bc\rvert$, the mixed-state root formula), the three objections and their answers beyond the disclaimers, the summary, and the further reading.

Kept: the invariance of one state with all its figures and the homogeneity argument, the sharp form of the claim with the interference caveat; the joint-rotation figure and the two-case taxonomy; the traced-label table with its closed form, the common-rotation check and the variance/decoherence reading; the local-unitary invariance of concurrence with the $0.96$ figure and the unequal pair; the pair table with all six rows, both closed forms, the maximally mixed point and the $\pi$ recovery with its $\sigma_z\otimes\sigma_z$ explanation; the corrected statement about frames and the relational reading of orientation; and all five disclaimers.
