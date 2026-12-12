# __Length Contraction and Time Dilation: Projections, Not Deformations (simplified)__

----> <a href="../articles_physics/length-contraction-and-time-dilation-projections-not-deformations.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A moving rod is shorter and a moving clock slow, and both statements are about a comparison between two frames and not about a change in the object: nothing acts on the rod, no force compresses it, and its own length is exactly what it was — the contraction is a statement about which pairs of events an observer calls simultaneous, and the dilation is the same statement read on the time axis.

## The Load-Bearing Ideas

### 1. The two formulae, reciprocal by construction

Length contraction: a rod of proper length $L_0$ (its length in its own rest frame) has length $L_0/\gamma=L_0/\cosh\theta_{\mathrm{rap}}$ in a frame where it moves with speed $\beta=\tanh\theta_{\mathrm{rap}}$ along its axis. Time dilation: a clock's proper interval $\Delta_\Phi\tau$ is observed as $\Delta t=\gamma\Delta_\Phi\tau=\Delta_\Phi\tau\cosh\theta_{\mathrm{rap}}$ in such a frame, with $\gamma=(1-\beta^{2})^{-1/2}=\cosh\theta_{\mathrm{rap}}$.

$$
L=\frac{L_0}{\gamma}=L_0\sqrt{1-\beta^{2}},\qquad \Delta t=\gamma\,\Delta_\Phi\tau=\frac{\Delta_\Phi\tau}{\sqrt{1-\beta^{2}}} .
$$

With $\beta=\tanh\theta_{\mathrm{rap}}$ and $\gamma=\cosh\theta_{\mathrm{rap}}$ the same two lines are $L=L_0/\cosh\theta_{\mathrm{rap}}=L_0\operatorname{sech}\theta_{\mathrm{rap}}$ and $\Delta t=\Delta_\Phi\tau\cosh\theta_{\mathrm{rap}}$: the square root and its branch at $\beta\to1$ disappear, and the reciprocity is the pair $\operatorname{sech}\theta_{\mathrm{rap}}$ and $\cosh\theta_{\mathrm{rap}}$. The measured $\beta$ stays in the table; the rapidity is the parameter it is read against.

The two factors are reciprocal, and that reciprocity is the reason the effects look paradoxical when stated without their protocols.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

| $\beta$ | $\gamma$ | a $2.4683\times10^{35}$ rod | a $1.6280\times10^{37}$ lifetime |
|---|---|---|---|
| $0.6$ | $1.25$ | $1.9746\times10^{35}$ | $2.0349\times10^{37}$ |
| $0.8$ | $1.667$ | $1.4810\times10^{35}$ | $2.7157\times10^{37}$ |
| $0.999$ | $22.366$ | $1.1033\times10^{34}$ | $3.6414\times10^{38}$ |

The last row is the muon: a lifetime of $1.6280\times10^{37}$ becomes $3.6414\times10^{38}$, and at $\beta=0.999$ that is a flight distance of $3.6284\times10^{38}$, which is why cosmic-ray muons reach the ground. The common reading — the rod "is compressed", the clock "runs slow" — is a picture, and it is misleading because it attaches the effect to the object rather than to the frame.

### 2. The contraction comes out of the simultaneity condition

To measure a moving rod an observer marks the positions of the two ends *at the same time in the observer's frame* and measures the distance between the marks; the phrase "at the same time" is the whole protocol. With the rod at rest in $S'$ between $x'=0$ and $x'=L_0$, and $S'$ moving at $\beta$ along $+x$ relative to $S$, the transformation is

$$
x=\gamma(x'+\beta\,t'),\qquad t=\gamma\bigl(t'+\beta x'\bigr).
$$

The observer in $S$ takes both ends at the same $t$, which is *not* the same $t'$, so

$$
\Delta t=0\ \Longrightarrow\ \Delta t'=-\beta\,\Delta x',
$$

and substituting,

$$
L=\Delta x=\gamma\bigl(\Delta x'+\beta\,\Delta t'\bigr)=\gamma\bigl(L_0-\beta^{2}L_0\bigr)=\frac{L_0}{\gamma} :
$$

the factor $1/\gamma$ comes out of the simultaneity condition, as $1-\beta^{2}$ times $\gamma$, which is exactly $1/\gamma$.

The rod's proper length does not contract — measured in $S'$ the endpoints are still $L_0$ apart — what changes is the *set of event pairs* the observer in $S$ compares. The rod's world-sheet is a two-dimensional strip; the $S$-observer's simultaneity slice cuts it along a segment of length $L_0/\gamma$, the $S'$-observer's along one of length $L_0$. So the contraction is a statement about the slope of the slice, not the width of the strip. A rod perpendicular to the motion has the same length in both frames, because the transformation leaves the transverse coordinates alone — an asymmetry that makes the effect a contraction along the motion and not a scale transformation of space, which would shrink all three directions.

### 3. The dilation is the projection of a tilted world-line

To compare two clocks one takes a clock at rest in $S'$ and reads it at two events on its world-line, comparing with clocks of $S$ that are *synchronised in $S$*: the moving clock's readings are compared with two different $S$-clocks, one at each event. With the clock at rest in $S'$ at $x'=0$,

$$
\Delta t=\gamma\Delta t',
$$

so the moving clock records less time between the two events than the $S$-clocks do. Nothing dilates in the clock: its proper interval is a single number, the length of its world-line, the same in any frame; what differs is the *projection* of that world-line onto the frame's time axis — a tilted world-line has a longer time coordinate between its endpoints than its proper length, by exactly $\gamma$.

$S'$'s observer says the $S$-clocks are slow, and both are right, because each compares with a different pair of the other's clocks; the two statements are about different pairs of events, and the difference between the pairs is the relativity of simultaneity.

### 4. Why it is not a deformation

A deformation is a change caused by something acting: a stress, a temperature, a field; length contraction has no cause of that kind — it happens to an untouched rod, and to a single electron, which has no structure to deform. So "contraction" names a coordinate effect, not a physical process: the proper length is a Lorentz scalar, the coordinate length is not. The invariant statement is

$$
L_0^{2}=(\Delta x)^{2}\ \text{in the rest frame},
$$

i.e. the proper length is the interval between the endpoints' world-lines measured on a slice orthogonal to them, so in any frame $L_0=\gamma L$; the pair $(L,\beta)$ has the one invariant $L_0$, and the contraction is the statement that $L$ and $\gamma$ move together.

The contrast with a fluid: a fluid's density does change when it is compressed, and the change is accompanied by a stress and by work done, while relativistic length contraction has no stress and does no work. A rod accelerated to a new speed and then measured has its proper length unchanged if the acceleration is applied uniformly in its own frame, and changed if applied otherwise — and the change in the second case is a real deformation, physically distinct from the contraction.

If the contraction were a compression, the rod would have to be compressed *more* the faster it moves, in every frame at once and by a different amount in each — not a state any material can be in. The picture fails because it attributes a frame-dependent quantity to the object.

### 5. The protocols must be kept apart

There are two ways to measure a moving rod's length and they are different measurements: *simultaneous marking*, marking both ends at one time of the observer's frame, gives $L_0/\gamma$, the coordinate length; *photography*, recording the light arriving at one time at the camera, gives the *apparent* shape, which for a rod is not a contraction at all but a rotation, because the light from the far end left earlier and the rod has moved in the meantime. The photographic image of a moving object is rotated, not squeezed — the Terrell–Penrose effect — and a sphere photographs as a sphere; a reader who mixes the two gets the confusion the literature calls the "length paradox".

Similarly, two ways to compare rates: *one clock against many*, comparing the moving clock with a lattice of synchronised clocks, gives dilation by $\gamma$ and is a statement about one frame's coordinate time; *two clocks passing each other*, reading both dials at the crossing events, is symmetric, and each observer sees the other's dial lag by the same factor. The first compares a proper time with a coordinate time, the second compares two proper times at two events; they agree when the protocols are kept apart, and the apparent conflict is the reciprocity of the dilation.

Everything above is the relativity of simultaneity in disguise: the Lorentz transformation mixes $x$ and $t$, that mixing makes "the same time" frame-dependent, and a frame is a choice of simultaneity slices — the contraction and the dilation are the two ways that choice shows up.

### 6. The invariant reading

The invariant object is the interval

$$
s^{2}=t^{2}-x^{2}
$$

(lengths and times the same number, velocities dimensionless), which every frame computes the same way; the proper length and proper time are the interval on the appropriate slice, and the coordinate length and coordinate time are its projections. Along a timelike world-line the invariant is

$$
\tau=\int\sqrt{1-\beta^{2}(t)}\,dt,
$$

which is maximal for the straight world-line between two events — the twin paradox's content — so the dilation is the statement that any other world-line is shorter.

In the algebra the transformation is the congruence by a unit-norm element,

$$
\tilde X\longmapsto\mathrm{Cg}_{\tilde U}(\tilde X),\qquad N\bigl(\mathrm{Cg}_{\tilde U}(\tilde X)\bigr)=N(\tilde X),
$$

because the congruence preserves the norm $N$ exactly; the invariant statement is the algebra's multiplicativity of the norm, and "contraction" and "dilation" are the two components of the transformed element's coordinate decomposition. That is the algebraic reason the effects cannot be deformations: the norm is preserved by construction and only the coordinates move. The physical interpretation: a frame is a coordinatisation and the effects are coordinate effects; the invariant content is the interval, the proper time and the proper length, everything else is bookkeeping.

### 7. The three pseudo-paradoxes

The pole and the barn. A pole of proper length $2.4683\times10^{35}$ moves at $\beta=0.8$ through a barn of proper length $1.4810\times10^{35}$ with doors at both ends: in the barn's frame the pole is $1.4810\times10^{35}$ long and fits exactly, in the pole's frame the barn is $8.8859\times10^{34}$ long and the pole does not fit at all. The resolution is the order of the door events — in the barn's frame both doors are shut at one moment, in the pole's frame the far door is shut and opened before the near door is shut — since "both doors are shut at once" is frame-dependent; the numbers are exact, $\gamma=5/3$ at $\beta=0.8$, $10/\gamma=6$ and $6/\gamma=3.6$.

The twin paradox. One twin travels and returns younger; the asymmetry is that only one accelerates, so only one world-line is bent, and the proper time is the integral of $\sqrt{1-\beta^{2}}dt$ along each world-line, the bent one being shorter. The "paradox" arises from applying the dilation formula symmetrically: each twin sees the other's clock slow, which is correct while both are inertial, and the traveller's change of frame is what makes the comparison non-symmetric at the end; there is no frame in which the traveller ages more.

The Bell ships. Two ships accelerate identically, separated by a fixed proper distance in the original frame; in that frame the distance stays constant, so a string joining them should not be stressed — yet the string breaks. It breaks because the ships' *proper* separation grows: the constant-distance condition in the original frame means the separation in the ships' instantaneous rest frames grows by $\gamma$, so the string's proper length is stretched, a real deformation with a real stress. This is the one case where a rod is genuinely deformed, and the deformation is caused by the acceleration protocol and not by the Lorentz contraction — the exception that proves the rule, since contraction alone does no work and the work comes from the differing accelerations.

## What the Article Does Not Claim

- The effects are not deformations: no stress, no work, no change in the object; the proper length and proper time are invariants.
- The "compression" picture is not a valid reading: it would require the rod to be compressed by a frame-dependent amount in every frame at once.
- The photographic and the simultaneously-marked lengths are not the same measurement: the photograph is rotated, not squeezed.
- The reciprocity of the dilation is not a contradiction: the two statements concern different pairs of events.
- The Bell ships' stretch is not a Lorentz contraction: it comes from the acceleration protocol.

## Five-Sentence Summary

1. A moving rod has coordinate length $L_0/\gamma=L_0/\cosh\theta_{\mathrm{rap}}$ and a moving clock a coordinate rate $1/\gamma=\operatorname{sech}\theta_{\mathrm{rap}}$, with $\gamma=(1-\beta^{2})^{-1/2}=\cosh\theta_{\mathrm{rap}}$, and the two factors are reciprocal, their product being one.
2. The contraction follows from the simultaneity condition $\Delta t=0\Rightarrow\Delta t'=-\beta\Delta x'$, and the dilation from projecting a tilted world-line onto the frame's time axis.
3. Both effects are coordinate effects: the proper length and proper time are invariants, the congruence preserves the norm exactly, and no stress or work is involved.
4. The protocols must be kept apart — simultaneous marking versus photography, one clock against many versus two clocks crossing — and the reciprocity of the dilation is exactly that distinction.
5. The pole and barn, the twins and the Bell ships resolve through the relativity of simultaneity, except that the Bell ships' string is genuinely stretched by the acceleration protocol rather than by the contraction.

## One-Sentence Version

Length contraction and time dilation are the two faces of the frame's simultaneity slices — reciprocal, protocol-dependent, and without stress or work — while the interval, the proper length and the proper time are what the motion leaves untouched.

## What This Simplification Omits

- The cross-references to the Lorentz-transformation, Cartan-decomposition, rest-frame and velocity-space articles, and the Summary of Notation and Further Reading.

Kept: both definitions with $\beta$, $L_0$, $\Delta_\Phi\tau$ and $\gamma$; both formulae with their square-root forms; the three-row table with $\gamma$ values, the $1.9746\times10^{35}$/$1.4810\times10^{35}$/$1.1033\times10^{34}$ lengths, the $2.0349\times10^{37}$/$2.7157\times10^{37}$/$3.6414\times10^{38}$ lifetimes, the muon, the $1.6280\times10^{37}$ and the $3.6284\times10^{38}$; the common-reading critique; the simultaneity protocol; the transformation with both equations; the $\Delta t=0$ condition; the substitution chain to $L_0/\gamma$; the strip and slice picture; the transverse non-contraction and the scale-transformation contrast; the two-clock protocol with synchronised $S$-clocks; $\Delta t=\gamma\Delta t'$; the projection reading; the reciprocity; the deformation definition and the electron remark; the scalar/coordinate distinction; $L_0^{2}=(\Delta x)^{2}$ and $L_0=\gamma L$; the fluid contrast with stress and work; the uniform-acceleration caveat; the compression-picture failure; both length measurements with the Terrell–Penrose effect and the sphere; both time measurements; the simultaneity summary; $s^{2}=t^{2}-x^{2}$; the proper-time integral and its maximality; the congruence with $N(\mathrm{Cg}_{\tilde U}(\tilde X))=N(\tilde X)$; the interpretation; all three pseudo-paradoxes with $\beta=0.8$, $\gamma=5/3$, $10/\gamma=6$, $6/\gamma=3.6$; and all five disclaimers.
