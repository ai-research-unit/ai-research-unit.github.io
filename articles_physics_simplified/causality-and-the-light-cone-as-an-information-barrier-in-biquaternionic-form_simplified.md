# __Causality and the Light Cone as an Information Barrier in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/causality-and-the-light-cone-as-an-information-barrier-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the material sector the interval between events is the biquaternion norm $\langle\tilde Q_{qp}\rangle_{\natural}=\tilde Q_{qp}\tilde Q_{qp}^{\natural}=-(\delta r_t')^{2}+\lvert\delta\vec r\rvert^{2}$ of their displacement, and its sign — invariant under rotor conjugation and constant off the cone — makes the light cone a barrier no continuous causal process crosses.

**Symbols:** $\tilde R_\Phi=ir_t'e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ an event in $\mathbb{B}_\Phi$; $\tilde Q_{qp}=\tilde Q_q-\tilde Q_p=i\,\delta r_t'e_t+\delta\vec r$ a displacement; $\langle\cdot\rangle_{\natural}$ the biquaternion norm, $\tilde Q^{\natural}$ the conjugate; $\preceq$ the causal order; $\mathcal Z$ the zero-divisor cone; $\tilde U_{\mathrm{lor}}$ a Lorentz rotor with $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}^{\natural}=e_t$; $\tilde V_\Phi=\gamma(i\,e_t+\vec v)$ a four-velocity with $\gamma=(1-\vec v^{2})^{-1/2}$ and $\langle\tilde V_\Phi\rangle_{\natural}=-1$; $\gamma_{\mathrm{rel}}$ the relative Lorentz factor, $\beta_i=\lvert\vec v_i\rvert$; $\theta_{\mathrm{rap}}$ the rapidity; $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ the d'Alembertian; $J_\pm(p)$ the causal future and past, $E(p)$ the elsewhere.

## The Load-Bearing Ideas

### 1. The interval, three classes, and the causal order

$\langle\tilde Q_{qp}\rangle_{\natural}=-(\delta r_t')^{2}+\lvert\delta\vec r\rvert^{2}$, and the minus sign in the time–time term is the algebraic consequence of $i^{2}=-1$, not an independent postulate of the metric; the time orientation is carried by $\mathrm{Sc}(\tilde Q_{qp})=i\,\delta r_t'$, so $\delta r_t'$ is recovered as $\mathrm{Im}\,\mathrm{Sc}(\tilde Q_{qp})$. The three signs define the causal classes: spacelike ($>0$, too far apart for any signal), null ($=0$, joinable by a light signal), timelike ($<0$, joinable by a slower signal). $p\preceq q$ means $\langle\tilde Q_{qp}\rangle_{\natural}\le0$ with $\delta r_t'\ge0$; the relation is reflexive since $\tilde Q_{pp}=0$ has $N=0$ and $\delta r_t'=0$, and it is a partial order, with transitivity following from the triangle inequality in the algebra.

### 2. The cone is the zero-divisor set and the propagation locus

$\mathcal Z=\{\tilde Q_1\in\mathbb{B}_\Phi:\tilde Q_1\ne0,\langle\tilde Q_1\rangle_{\natural}=0\}=\{ir_t'e_t+\vec r:\lvert\vec r\rvert=\lvert r_t'\rvert\}$, the light cone of Minkowski space; a nonzero biquaternion is $N$-degenerate if and only if it is a zero divisor, so every nonzero displacement is invertible except the null ones. The material cone is the idempotent-multiple branch, $\tilde R_\Phi=ir_t'(e_t-i\vec u_x)=2ir_t'\tilde\Pi_{\mathrm{id}}(-\vec u_x)$ with $\tilde\Pi_{\mathrm{id}}(-\vec u_x)=\frac12(e_t-i\vec u_x)$, while the nilpotent branch would require complex spatial components — the cone is the locus at which elements of the algebra fail to be invertible. It is also the propagation locus: $\Box_\Phi f(s)=\langle\tilde P_\Phi\rangle_{\natural}\frac{d^{2}f}{ds^{2}}(s)$ with $\langle\tilde P_\Phi\rangle_{\natural}=-\omega^{2}+\lvert2\pi\vec\nu_\Phi\rvert^{2}$ for the phase $s$, so the massless shell is the cone. It is the common boundary of the three regions, since the norm is continuous and its sign is locally constant off $\mathcal Z$.

### 3. The barrier the rotors preserve, and why it is a barrier

Under $\tilde R_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}$ the norm is multiplicative and $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}=1$ in $\mathbb{C}$, so $\langle\tilde R_{\Phi,2}\rangle_{\natural}=\langle\tilde R_\Phi\rangle_{\natural}$: the interval and its sign are invariant, and no element of the Lorentz group moves a displacement from one causal class to another. Under $SO_{+}(1,3)\cong SL(2,\mathbb{C})/\{\pm e_t\}$ the future-directed nonzero null elements form one orbit and the three regions are the algebra's invariant strata: two timelike-separated events can be brought to a standard form by a rotor, two spacelike-separated ones cannot be brought to a timelike one. The barrier follows: the sign is invariant under $SU(2)$ and locally constant off the cone, so a physical process that transforms a configuration continuously — a sequence of causal steps — cannot cross from one sign to another except through $\mathcal Z$. The complement of the cone has exactly three connected components, so a continuous worldline reaches the elsewhere only through the cone.

### 4. The relative-velocity barrier

The contraction $-\mathrm{Sc}(\tilde V_{\Phi,1}\tilde V_{\Phi,2}^{\natural})=\gamma_1\gamma_2(1-\beta_1\beta_2\cos\theta)\equiv\gamma_{\mathrm{rel}}$ is the relative Lorentz factor, with $\theta$ the angle between the velocities. Squaring gives $\gamma_{\mathrm{rel}}^{2}-1=\frac{g(\theta)}{(1-\beta_1^{2})(1-\beta_2^{2})}$ with $g(x)=\beta_1^{2}\beta_2^{2}x^{2}-2\beta_1\beta_2x+\beta_1^{2}+\beta_2^{2}-\beta_1^{2}\beta_2^{2}$ for $x=\cos\theta$; its vertex is at $x_0=1/(\beta_1\beta_2)>1$, so on $[-1,1]$ the minimum is at $x=1$, giving $g\ge(\beta_1-\beta_2)^{2}\ge0$. Hence $\gamma_{\mathrm{rel}}\ge1$ with equality only for $\vec v_1=\vec v_2$; since $v_{\mathrm{rel}}=\sqrt{1-\gamma_{\mathrm{rel}}^{-2}}$, every pair of distinct observers has $v_{\mathrm{rel}}<1$ — the contraction of two future timelike four-velocities is bounded above by $-1$, attained only at coincidence. Two evaluations fix the formula: for $\vec v_1=0.6\,\vec u_x$ and $\vec v_2=0.8\,\vec u_x$, $\gamma_{\mathrm{rel}}=\frac54\cdot\frac53(1-\frac{12}{25})=\frac{13}{12}\approx1.0833333$ and $v_{\mathrm{rel}}=\frac{5}{13}\approx0.3846154$, the velocity-subtraction value; for $\vec v_1=0.6\,\vec u_x$ and $\vec v_2=0.6\,\vec u_y$, $\gamma_{\mathrm{rel}}=(\frac54)^{2}=\frac{25}{16}=1.5625$ and $v_{\mathrm{rel}}=\frac{\sqrt{369}}{25}\approx0.7683749$.

### 5. The rapidity barrier

A boost is generated by $\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$ with $\tanh\theta_{\mathrm{rap}}=v$, $\cosh\theta_{\mathrm{rap}}=\gamma$, $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$; rapidity is additive, so two boosts along a common direction compose to the summed rapidity and velocities compose by $w=\frac{v_1+v_2}{1+v_1v_2}$. The velocity is a bounded monotone function, $\beta=\tanh\theta_{\mathrm{rap}}\in(-1,1)$ for every finite real $\theta_{\mathrm{rap}}$, approached only as $\theta_{\mathrm{rap}}\to\infty$: $1-\tanh\theta_{\mathrm{rap}}=\frac{2}{\exp(2\theta_{\mathrm{rap}})+1}\to0$. A finite composition of boosts has finite total rapidity, hence speed strictly below $1$; reaching the cone would need infinite rapidity, and no finite sequence of subluminal operations attains it. The bound covers fixed rapidities — changes between inertial frames; a rotor whose rapidity varies along the trajectory is not covered.

### 6. The analytic barrier, the automorphisms, and the information form

The cone is the characteristic cone of $\Box_\Phi=\partial^{2}/\partial R_{1t}^{2}+\Delta_\Phi$, so the standard finite-propagation-speed theorem for hyperbolic operators confines the support of a solution to the causal future of its source — the barrier is analytic as well as geometric. A causal bijection of Minkowski space is a Lorentz transformation composed with a translation and a positive dilation (Aleksandrov–Zeeman), so the cone and its time orientation characterize the relativity group rather than merely being preserved by it; within the full Lorentz group the proper orthochronous component is the one realized by rotors with $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}=e_t$. In information-theoretic form, with $J_{+}(p)=\{q:p\preceq q\}$, $J_{-}(p)=\{q:q\preceq p\}$ and $E(p)=\mathbb{B}_\Phi\setminus(J_{+}(p)\cup J_{-}(p))$: a signal emitted at $p$ can be received exactly at the events of $J_{+}(p)$, with delay bounded below by the straight-line light travel time, and no admissible signal connects $p$ to any event of $E(p)$. The honest qualification is that the second statement is a physical postulate, not a theorem of the algebra: the algebra contains spacelike elements with $N>0$ and assigns them an inverse and a well-defined norm. There is no corresponding barrier for observers at a single event: two observers may coincide and separate, and each later event of either worldline lies in the causal future of that coincidence.

## What the Article Does Not Claim

It does not claim the exclusion of spacelike signalling as a theorem of the algebra; that exclusion is a physical postulate. It does not extend the relative-velocity and rapidity bounds to a rotor whose rapidity varies along the trajectory, nor to accelerated frames. It does not claim a barrier between observers at a single event. It does not use "information" in a quantum sense: a signal is a physical process that can carry a message, and the question is which pairs of events can be joined by one — this is classical. The theorem on causal bijections is cited as the standard Aleksandrov–Zeeman result, not reproved.

## Five-Sentence Summary

1. The interval is the biquaternion norm of the displacement, whose sign sorts pairs of events into spacelike, null and timelike, and the causal order is a partial order.
2. The cone is the zero-divisor set, the propagation locus and the common boundary of the three regions.
3. Rotor conjugation preserves the norm, so the causal classes are invariant strata and a continuous process crosses them only through the cone.
4. The contraction of two four-velocities gives $\gamma_{\mathrm{rel}}\ge1$, so distinct observers have relative speed below $1$, and rapidity $\beta=\tanh\theta_{\mathrm{rap}}$ puts the barrier at infinite rapidity.
5. The cone is the characteristic cone of the wave operator, causal bijections are Lorentz transformations up to translation and dilation, and the information form separates what can be exchanged from what cannot.

## One-Sentence Version

Because the biquaternion norm's sign is invariant under rotor conjugation and locally constant off its vanishing set, the light cone divides events into an inside reachable by signals and an elsewhere unreachable by any continuous causal process, and the same barrier appears as $\gamma_{\mathrm{rel}}\ge1$ and as infinite rapidity.

## What This Simplification Omits

- The transitivity and antisymmetry proofs' details; the orbit-structure proof; the symmetric-cone remark; the extensive companion-article list; the notation table and further reading; the summary's numbered restatement.

Kept: the claim; the symbol list; the interval and trichotomy; the causal order's reflexivity and transitivity; the cone's zero-divisor, idempotent, propagation and boundary properties; norm invariance, orbits and the topological barrier; the full relative-velocity proof and both numerical evaluations; rapidity additivity and its boundary; the analytic barrier; Aleksandrov–Zeeman; the information form and its postulate status; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the signal's propagation, which is null, and the projection read is the side of the cone. The two future rays along that axis are $i\tilde\Pi_{\mathrm{id},\pm}$, with four-vectors $\tfrac12(1,\mp\vec u_{\mathrm r})$; a signal travels along the future ray of its direction, so the side of the cone is the choice of ray and not a second direction. The identity is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},\pm}^{2}=0$ and $\vec\Pi_{\mathrm{nil},\pm}\vec\Pi_{\mathrm{nil},\mp}=\tilde\Pi_{\mathrm{id},\pm}$, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ is the sum of the two products; they cut the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
