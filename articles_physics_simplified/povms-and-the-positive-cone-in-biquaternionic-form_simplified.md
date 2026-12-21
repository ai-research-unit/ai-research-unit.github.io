# __POVMs and the Positive Cone in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/povms-and-the-positive-cone-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The positive cone of $\mathbb{B}_\Psi$ is the future light cone of the biquaternion norm — $\tilde{\mathcal E}_\Psi=a_te_t+i\vec a\ge0$ exactly when $a_t\ge\lvert\vec a\rvert$ — it is self-dual with respect to the same Hermitian form that gives the Born rule, and a POVM is a resolution of the identity into effects, the elements of the operator interval $[0,e_t]$, whose extreme points are exactly the idempotents.

**Symbols:** $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ a Hermitian element with real $h_t,\vec h_\Psi$; $\tilde{\mathcal E}_\Psi=a_te_t+i\vec a$ an effect with real $a_t,\vec a$; $\langle\tilde H_\Psi,\tilde{\mathcal E}_\Psi\rangle_{*}=\mathrm{Sc}(\tilde H_\Psi\tilde{\mathcal E}_\Psi^{*})=h_ta_t+\vec h_\Psi\cdot\vec a$ the Hermitian form; $\langle\tilde H_\Psi\rangle_{\natural}=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}$ the biquaternion norm; $C_+$ the positive cone; $\tilde\Pi_{\mathrm{id},++}(\vec u)=\frac12(e_t+i\vec u)$ the rank-one idempotent; $\tilde Ϛ_\Psi$ a state with $2\mathrm{Sc}(\tilde Ϛ_\Psi)=1$; $\tilde M_{\mathrm{kraus},y}$ Kraus operators; $\tilde H_{\Psi,\mathrm{pos},y}$ and $\tilde Q_{\mathrm{p},y}$ the polar factors; $\tilde F_y$ the dilated projectors; $c$ the overlap of two pure states.

## The Load-Bearing Ideas

### 1. Positivity is the norm's future light cone

$M(\tilde H_\Psi)=h_tI_2+\vec h_\Psi\cdot\boldsymbol\sigma$ has eigenvalues $h_t\pm\lvert\vec h_\Psi\rvert$, so $\tilde H_\Psi\ge0$ exactly when $h_t\ge\lvert\vec h_\Psi\rvert$, and $\langle\tilde H_\Psi\rangle_{\natural}=\tilde H_\Psi\tilde H_\Psi^{\natural}=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}=\det M(\tilde H_\Psi)$. The two conditions $\langle\tilde H_\Psi\rangle_{\natural}\ge0$ and $h_t\ge0$ together are equivalent to $h_t\ge\lvert\vec h_\Psi\rvert$, so $C_+=\{h_te_t+i\vec h_\Psi:h_t\ge\lvert\vec h_\Psi\rvert\}$; its boundary is the rank-one positive elements, which are the zero divisors of the norm, and its interior is the full-rank positive elements.

### 2. The cone is self-dual, so one pairing serves twice

In the coefficients the Hermitian form is Euclidean positive definite of inertia $(4,0)$: $\langle e_t,e_t\rangle=1$, $\langle e_t,i\vec e_{\imath}\rangle=0$, $\langle i\vec e_j,i\vec e_{\imath}\rangle=\delta_{j\imath}$. The dual cone $C_+^{*}=\{\tilde H_\Psi:\langle\tilde H_\Psi,\tilde{\mathcal E}_\Psi\rangle_{*}\ge0\ \text{for all}\ \tilde{\mathcal E}_\Psi\in C_+\}$ coincides with $C_+$: if $h_t\ge\lvert\vec h_\Psi\rvert$ then $h_ta_t+\vec h_\Psi\cdot\vec a\ge h_ta_t-\lvert\vec h_\Psi\rvert\lvert\vec a\rvert\ge0$ for every $a_t\ge\lvert\vec a\rvert$, and the converse holds too. Self-duality is the algebraic reason the pairing that gives the Born rule also makes the state–effect duality work. The extreme rays of $C_+$ are the rays through the rank-one idempotents and their positive multiples.

### 3. Effects are the operator interval, and its extremes are idempotents

An effect is $0\le\tilde{\mathcal E}_\Psi\le e_t$, which in coefficients is $a_t\ge\lvert\vec a\rvert$ together with $1-a_t\ge\lvert\vec a\rvert$, equivalently the boxed condition $\lvert\vec a\rvert\le\min(a_t,1-a_t)$ with $0\le a_t\le1$. The effect set is therefore the cone intersected with its reflection $e_t-C_+$: a compact convex body, the operator interval $[0,e_t]$. Its extreme points are exactly the idempotents, $\tilde{\mathcal E}_\Psi^{2}=\tilde{\mathcal E}_\Psi$, namely $a_t=1$ with $\lvert\vec a\rvert=0$ (the identity) and $a_t=\frac12$ with $\lvert\vec a\rvert=\frac12$ (the rank-one idempotents); a projective measurement uses only these, a general measurement uses the rest.

### 4. The Born rule is the normalised pairing, and it lies in $[0,1]$

$p=\langle\tilde Ϛ_\Psi,\tilde{\mathcal E}_\Psi\rangle_{*}/\langle\tilde Ϛ_\Psi,e_t\rangle_{*}=\mathrm{Sc}(\tilde Ϛ_\Psi\tilde{\mathcal E}_\Psi^{*})/\mathrm{Sc}(\tilde Ϛ_\Psi)$ lies in $[0,1]$, because positivity of both factors makes the pairing non-negative and $\tilde{\mathcal E}_\Psi\le e_t$ caps it at one. The value is read at normalisation: since $2\mathrm{Sc}(e_t)=2$ and $2\mathrm{Sc}(\tilde Ϛ_\Psi)=1$, $p=2\mathrm{Sc}(\tilde Ϛ_\Psi\tilde{\mathcal E}_\Psi)$, the star being inert on $\mathbb{B}_\Psi$. A POVM is a family with $\tilde{\mathcal E}_{\Psi,y}\ge0$ and $\sum_y\tilde{\mathcal E}_{\Psi,y}=e_t$, and the probabilities sum to one because the scalar parts cancel; a PVM is the special case where every element is idempotent, hence orthogonal. The post-measurement state is the Kraus image: with $\tilde{\mathcal E}_{\Psi,y}=\tilde M_{\mathrm{kraus},y}^{*}\tilde M_{\mathrm{kraus},y}$, the normalised state is $\tilde M_{\mathrm{kraus},y}\tilde Ϛ_\Psi\tilde M_{\mathrm{kraus},y}^{*}/(2\mathrm{Sc}(\tilde M_{\mathrm{kraus},y}\tilde Ϛ_\Psi\tilde M_{\mathrm{kraus},y}^{*}))$. Polar form: with $\tilde M_{\mathrm{kraus},y}=\tilde H_{\Psi,\mathrm{pos},y}\tilde Q_{\mathrm{p},y}$ and $\tilde H_{\Psi,\mathrm{pos},y}=\sqrt{\tilde M_{\mathrm{kraus},y}\tilde M_{\mathrm{kraus},y}^{*}}$, the effect is $\tilde Q_{\mathrm{p},y}^{*}\tilde H_{\Psi,\mathrm{pos},y}^{2}\tilde Q_{\mathrm{p},y}$ — the squared strength conjugated by the backaction — with eigenvalues the squared singular values; a sharp effect has $\tilde{\mathcal E}_{\Psi,y}=\tilde Q_{\mathrm{id}}$. Naimark dilation: every POVM on $S$ is the compression of a PVM on a larger module, $\tilde{\mathcal E}_{\Psi,y}=V^{\dagger}\tilde F_yV$ with $V:S\to S\otimes\mathbb{C}^{d}$ an isometry — the measurement analogue of Stinespring, cited as standard.

### 5. Two examples where non-projectivity is essential

Trine POVM: three rank-one idempotents along equatorial unit vectors at $120^\circ$ sum to $\frac32e_t$, so $\tilde{\mathcal E}_{\Psi,k}=\frac23\tilde\Pi_{\mathrm{id},++}(\vec u_{\imath})$ has $a_t=\frac13$, $\lvert\vec a\rvert=\frac13$ on the boundary and resolves the identity; for the three equally likely states the success probability is $\frac13\sum\frac23=\frac23$ — three outcomes, which no projective measurement of a qubit can have. Unambiguous discrimination: with overlap $c\in(0,1)$, the effects $\tilde{\mathcal E}_{\Psi,0}=\frac{1}{1+c}\tilde Q_{\mathrm{id}}(\tilde\Xi_1^{\perp})$, $\tilde{\mathcal E}_{\Psi,1}=\frac{1}{1+c}\tilde Q_{\mathrm{id}}(\tilde\Xi_0^{\perp})$ and $\tilde{\mathcal E}_{\Psi,?}=e_t-\tilde{\mathcal E}_{\Psi,0}-\tilde{\mathcal E}_{\Psi,1}$ give $P_{\mathrm{succ}}=\frac12(1-c)+\frac12(1-c)=1-c$, the Ivanovic–Dieks–Peres value, with failure probability equal to the overlap.

## What the Article Does Not Claim

It does not derive the cone structure from a deeper principle: the cone is the algebra's positivity condition, and positivity of a Hermitian operator is standard. It does not prove Naimark's theorem; the dilation is cited. It does not claim every POVM is implementable by a given apparatus — implementability is a dynamical question the algebra does not answer. And it does not extend the classification of effects beyond the qubit; for higher-dimensional modules the effect body is more complicated, and the defining module is two-dimensional.

## Five-Sentence Summary

1. Positivity of a Hermitian element is $h_t\ge\lvert\vec h_\Psi\rvert$, the future light cone of the biquaternion norm.
2. The cone is self-dual, so the Born-rule pairing is also the state–effect duality.
3. Effects are the operator interval, whose extremes are the idempotents.
4. POVMs resolve the identity into effects, with Kraus post-measurement states and a Naimark dilation.
5. The trine POVM gives three outcomes and success $\frac23$, and unambiguous discrimination gives $1-c$.

## One-Sentence Version

In biquaternionic form a measurement is a resolution of the identity into effects of the norm's future light cone, paired with states by the self-dual Hermitian form, with idempotents as the extreme effects.

## What This Simplification Omits

- The converse direction of self-duality worked out; the strata of the effect body in polar detail; the angle $\theta_{\mathrm{pha}}$ of the polar form; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; positivity as the cone; self-duality; the effect condition and its extremes; the Born rule, POVM and PVM definitions, the Kraus state and the polar form; Naimark's dilation; both worked examples with their numbers; and all four disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the measurement's outcomes, and the projection read is the outcome weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
