# __Gravitation as Curvature: The Tidal Tensor Survives the Equivalence Principle (simplified)__

----> <a href="../articles_physics/gravitation-as-curvature.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** No instrument reads gravity as a force — an accelerometer in free fall reads zero and a gravimeter reads the proper acceleration of an observer being held up — and what the equivalence principle cannot remove is the second-derivative tidal tensor $E_{\mathrm{frm},\imath\jmath}=R_{\mathrm{frm},\imath t\jmath t}$, which in the static field equals the Newtonian tidal tensor component for component and has vanishing trace, so "gravity is curvature" and "gravity is a force" are one theory in two descriptions wherever both are testable.

**Symbols:** $\tilde E_{\Phi,\imath}$ the frame legs with Gram matrix $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$ and inverse $G_{\imath\jmath}$; $f=1-2M/r$ the Schwarzschild function, $M$ the mass, $r$ the radius, $r_s=2M$ the Schwarzschild radius, $R$ the Earth's radius; $u_\mu$ the four-velocity, $a_\mu=\sum_\nu\varepsilon_\nu u_\nu\nabla_\nu u_\mu$ the four-acceleration, $\Gamma_{\mu\nu\rho}$ the connection; $E_{\mathrm{frm},\imath\jmath}=R_{\mathrm{frm},\imath t\jmath t}$ the electric part of the curvature (the tidal tensor), $B_{\mathrm{frm},\imath\jmath}$ its magnetic dual, $R_{\mathrm{frm},tt}$ its trace; $\xi_{\mathrm{grv}}=-M/r$ the Newtonian potential; $\rho$ density, $p$ pressure, $T_{\imath\jmath}$ the energy–momentum tensor, $T$ its trace; $\vec\Gamma_{\imath}$ the connection one-form, $\tilde F_{\imath\jmath}=\partial_{\imath}\vec\Gamma_{\jmath}-\partial_{\jmath}\vec\Gamma_{\imath}+[\vec\Gamma_{\imath},\vec\Gamma_{\jmath}]$ its curvature; $G$ Newton's constant, the light speed; $\mathrm{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. A force is what an accelerometer reads

Newtonian mechanics defines a force by its effect on motion, $F=ma$, and the relativistic form is $a_\mu=\sum_\nu\varepsilon_\nu u_\nu\nabla_\nu u_\mu\neq0$; a force, in the only sense mechanics gives the word, is a term in an equation of motion that produces *proper* acceleration, and proper acceleration is what an accelerometer reads. A body in free fall follows a geodesic, and along a geodesic $\sum_\nu\varepsilon_\nu u_\nu\nabla_\nu u_\mu=0$ identically, so an accelerometer released with the apple reads zero. A supported observer at fixed $r$ has $u=f^{-1/2}\partial_t$, and the only non-zero component is $a^{r}=\Gamma_{rtt}(u_t)^{2}=M/r^{2}$, with magnitude $|a|=\sqrt{g_{rr}}\,a^{r}=M/(r^{2}\sqrt f)=M r^{-2}(1-2M/r)^{-1/2}$ — the gravimeter reads the proper acceleration of the observer being held up.

| $r$ | $a_{\mathrm{mag}}$ | $M/r^{2}$ | ratio |
| --- | --- | --- | --- |
| $4M$ | $0.0883883476$ | $0.0625000000$ | $\sqrt2$ |
| $10M$ | $0.0111803399$ | $0.0100000000$ | $1.1180340$ |
| $100M$ | $0.0001010153$ | $0.0001000000$ | $1.0101525$ |

Read the table as a statement about instruments, not about gravity: the quantity that grows without bound as $r\to2M$ is the acceleration of an observer who *refuses to fall*, a holding force supplied by whatever the observer stands on, and it diverges at the horizon precisely because no holding force can keep an observer there. Nothing in the table is a property of the gravitational field; all of it is a property of the observer's worldline. The sentence that survives: gravity is not a force because nothing needs to push a freely falling body — what pushes is the ground, and the ground is not gravity.

### 2. The equivalence principle removes the term and not the tensor

At any point $p$ there are coordinates in which $\Gamma_{\mu\nu\rho}(p)=0$, and there the gravitational term in the geodesic equation vanishes at $p$, exactly as the centrifugal term vanishes at the axis. The second derivatives cannot be absorbed, and their invariant content at a point is the curvature; for a static field the electric part is the whole of it and the magnetic part vanishes: $E_{\mathrm{frm},\imath\jmath}=\mathrm{diag}(-2M/r^{3},M/r^{3},M/r^{3})$, $\mathrm{tr}\,E=0$, $B_{\mathrm{frm},\imath\jmath}=0$, computed symbolically on Schwarzschild with $M$ and $r$ symbolic, not at a point. The vanishing trace is the sharpest single fact in the article: the trace is $R_{\mathrm{frm},tt}$, and for a perfect fluid $\mathrm{tr}\,E=R_{\mathrm{frm},tt}=8\pi(T_{\mathrm{frm},tt}+\frac12T)=4\pi(\rho+3p)$, the active gravitational mass density, zero in vacuum — so the field has no local energy density of its own.

### 3. The remaining curvature is the tidal field, and the correspondence is exact

Component for component the two descriptions coincide in the static field: the Newtonian tidal tensor of $\xi_{\mathrm{grv}}=-M/r$ is $\partial_{\imath}\partial_{\jmath}\xi_{\mathrm{grv}}$, and on the same Schwarzschild solution $E_{\mathrm{frm},\imath\jmath}=\partial_{\imath}\partial_{\jmath}\xi_{\mathrm{grv}}=\mathrm{diag}(-2M/r^{3},M/r^{3},M/r^{3})$ with $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}^{2}\xi_{\mathrm{grv}}=0$, an equality verified symbolically on both sides and exact. What follows for the taxonomy is narrower than either side usually claims: in the regime where both descriptions are testable, "gravity is a force" and "gravity is curvature" are not competing theories but one theory in two descriptions, because the force language's tidal part is the curvature's electric part. Where they part is where the curvature has structure a potential cannot carry: the equality holds because the field is static, so $B=0$ and $E$ is a gradient; in a radiative field $B\neq0$ and $E$ need not be a gradient, and there the potential description has nothing to say.

### 4. Why this framework says it for its own reason, and also writes a force

Here the metric is built rather than postulated: $g_{\imath\jmath}(x)=\langle\tilde E_{\Phi,\imath}(x),\tilde E_{\Phi,\jmath}(x)\rangle_{\natural}$, so the array that defines lengths and the array that defines the gravitational field are the same four elements — a stronger statement than "the metric couples universally", because universality is normally an assumption about a separately defined object. Consequence one: universal coupling is the absence of a second object, since $\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} T_{\imath\jmath}\propto\delta S_{\mathrm{m}}/\delta g_{\imath\jmath}$ is a chain rule for any Lagrangian depending on the frame only through $g$, and there is no second array to vary independently and no charge to set to zero. Consequence two: the potential is a clock rate — the same number Newton called a potential is the rate at which a clock at $r$ runs against one at infinity, $1-r_s/2r$, and the Earth's value of that deficit is $6.96\times10^{-10}$. Consequence three, the honest limit: none of this shows that gravity *is* curvature in any absolute sense, only that in these variables there is no second object that could be the force. But the framework also writes a force, and must: it holds a connection, and the action the algebra writes most naturally is the curvature-squared one, $S_{\mathrm{YM}}[\vec\Gamma]=\int d^{4}x\sqrt{|\det G|}\,\mathrm{Sc}(\tilde F_{\imath\jmath}\tilde F_{\imath\jmath}^{\natural})$, one derivative of a connection against Einstein's two derivatives of a frame, and the algebra is indifferent between them because it counts no derivative; so the gauge rewriting is not a rewriting here but a genuine second object in the same framework.

### 5. The five dissents, the count, and what is not decided

The dissents, stated fairly and priced: the gauge formulation (gravity as a tetrad-plus-spin-connection Poincaré gauge theory or MacDowell–Mansouri model), whose construction exists but whose price is that a gauge connection is a separate object; the Newtonian limit $F=GMm/r^{2}$, whose price is that the limit is a limit; gravitons, whose price is that the statement is about a quantisation programme on a background; the fictitious-force analogy, which cuts both ways since centrifugal and Coriolis terms are called fictitious because a change of frame removes them, and the gravitational term behaves the same way locally; and the operational objection that a gravimeter measures $g$ and engineering works, whose price is that what the instrument reads is $M/(r^{2}\sqrt f)$. The count of forces is a claim about fundamentality and not about nature: if the metric is fundamental, gravity is the geometry of the arena and the forces are the three that push bodies off geodesics; if a quantum field on a fixed background is fundamental, gravity is the fourth; and if the metric is not fundamental at all — thermodynamic, entanglement-derived, coarse-grained — gravity is neither a force nor fundamental geometry. What the article does not decide: it does not fix a coupling, since $16\pi$ is calibrated by the Newtonian limit and not derived, and the calibration is the same whether the description is geometric or force-like; it does not write the action; and it does not settle whether "arena" has content beyond the variables, which is a question about the world and not about bookkeeping.

## What the Article Does Not Claim

It does not claim an accelerometer in free fall reads a gravitational force: it reads zero. It does not claim the equivalence principle removes the curvature: it removes the connection term only. It does not claim the curvature description and the force description are different theories in the static regime: they coincide component for component there. It does not claim the potential carries the magnetic part: in a radiative field $B\neq0$ and $E$ need not be a gradient. It does not claim gravity *is* curvature absolutely: it claims there is no second object in these variables. It does not claim the force description is dispensable: the framework holds a connection and writes the curvature-squared action. It does not claim a coupling is derived, or a count of forces settled.

## Five-Sentence Summary

1. A force is what an accelerometer reads, so free fall reads zero and a gravimeter reads $M/(r^{2}\sqrt f)$, the holding force of an observer who refuses to fall.
2. The equivalence principle removes the connection term at a point but not the second derivatives, whose invariant content is the curvature.
3. In a static field the electric part is the whole curvature, with $E=\mathrm{diag}(-2M/r^{3},M/r^{3},M/r^{3})$ and vanishing trace $4\pi(\rho+3p)$, and it equals the Newtonian tidal tensor exactly.
4. The framework says this for its own reason, since the metric is the Gram matrix of the legs and there is no second object to be the force, though it also writes a curvature-squared action and so holds both objects.
5. The five dissents each have a price, the count of forces is a claim about fundamentality, and the coupling, the action and the status of "arena" are not decided.

## One-Sentence Version

Gravity reads as curvature rather than force because the only instrument that would read it is an accelerometer, which reads zero in free fall, while the tidal tensor the equivalence principle cannot remove equals the Newtonian tidal field exactly in the static regime.

## What This Simplification Omits

- The detailed dissertation on each of the five dissents; the summary table of the notation; the further reading.

Kept: the claim; the symbol list; the accelerometer argument with the $M/(r^{2}\sqrt f)$ formula and the three-row instrument table; the equivalence-principle statement with the exact $E$, $B=0$ and $4\pi(\rho+3p)$ trace; the tidal-tensor correspondence and its radiative limit; the framework's three consequences including the $6.96\times10^{-10}$ clock deficit; the Yang–Mills action; the five dissents and the three-position count; the Earth numbers; every non-claim.
