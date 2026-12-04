# The Spectrum That Does Not Translate (simplified)

----> <a href="../articles_physics/the-spectrum-that-does-not-translate.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is a simplified version. -->

**Claim.** The deletion does not change the spacing of the four Dirac masses. The splitting is $4yv$ in the parent, in the
action with the row deleted and nothing else done, and in the case, because a common shift cannot change a difference.
What the deletion removes is the common part: in the parent all four masses translate together as $t$ varies, and in the
case they do not move at all. The case's entries are the parent's entries at $t=0$, carried unchanged along the whole
trace line, and the difference lives entirely in the derivative $\partial_{t}\mathbb M$.

$$
\boxed{\;m_{H}-m_{L}=4yv\ \text{in every reading of the Yukawa block},\qquad \partial_{t}\mathbb M=(y+4y')\mathbb 1\ \text{in the parent and }0\ \text{in the case}:\ \text{the deletion does not change the spacing, it removes the spectrum's dependence on the trace.}\;}
$$

## The Load-Bearing Ideas

### 1. A mass splits into a value and a slope

Every entry on the trace line is $m(t)=m(0)+(\partial_{t}m)t$. A difference of two entries is blind to the second part,
and so is every statement about the shape of the spectrum: a gap, a spacing, a ratio at fixed $t$. The bookkeeping reduces
to one question — is the slope zero? A single-point measurement returns exactly two combinations, the spread
$m_{L}-m_{H}=4yv$ and the mean $\operatorname{tr}\mathbb M/4$; the spread is the same in both models and the mean is
zero in the case and $(y+4y')t$ in the parent.

### 2. Two changes, not one

The case differs from the parent's Yukawa block twice: the row is deleted, and the surviving row is written with the
projector, so the mass matrix is $y\Xi_{0}$ and not $y\Xi$. The middle column below isolates the deletion; it is not a
model of the corpus, but it shows which change does what.

| object | the parent | the row deleted alone | the case |
| --- | --- | --- | --- |
| the mass matrix | $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ | $y\Xi$ | $y\Xi_{0}$ |
| the heavy entry | $y(t-3v)+4y't$ | $y(t-3v)$ | $-3yv$ |
| the light entry, three times | $y(t+v)+4y't$ | $y(t+v)$ | $yv$ |
| the heavy minus the light | $4yv$ | $4yv$ | $4yv$ |
| $\partial_{t}\mathbb M$ | $(y+4y')\mathbb 1$ | $y\mathbb 1$ | $0$ |

### 3. The splitting is $4yv$ everywhere

Both changes are common — $4y't$ is proportional to $\mathbb 1$, and so is the projector's $-yt$ — so the difference is
$4yv$ in all three columns at every $t$. The spacing is a property of $\operatorname{tr}D=0$, not of the Yukawa block's
size. The middle column is also the reason the rigidity is not the deletion's alone: deleting the row leaves
$\partial_{t}\mathbb M=y\mathbb 1$, which still displaces, and it is the projector that removes the displacement.

### 4. The books cannot record it

A printed number is either a difference, which is invariant under a common shift at every $t$, or a symmetric function
such as $\operatorname{tr}\mathbb M^{4}=84y^{4}v^{4}$ or $\det\mathbb M$, which is not invariant and is saved only because
it is read at the origin. Neither kind can record a common shift: the first cannot see it, the second is taken where it
vanishes. Writing $\mathbb M=y\Xi_{0}+ct\mathbb 1$ with $c=y+4y'$ makes the price explicit:
$\operatorname{tr}\mathbb M^{2}=12y^{2}v^{2}+4c^{2}t^{2}$ and
$\operatorname{tr}\mathbb M^{4}=84y^{4}v^{4}-96y^{3}v^{3}ct+72y^{2}v^{2}c^{2}t^{2}+4c^{4}t^{4}$. The linear coefficient's
$-96$ is the tree tilt's $-96$ only because both are $4\operatorname{tr}D^{3}$; it relates no couplings.

### 5. The row rescales the trace coordinate

With $u=(1+4y'/y)t$ the parent's masses are $y(u-3v)$ once and $y(u+v)$ three times, so its spectrum is the case's family
read at $u$ rather than at $t$, and the case is the point $u=0$ held there for every $t$. The row does not reshape the
spectrum; it changes the coordinate the spectrum is a function of.

### 6. The ratio is $\kappa$ at a rescaled argument

$m_{H}/m_{L}=(u-3v)/(u+v)=\kappa(u/v)$ with the trace-direction article's $\kappa(\tau)=(\tau-3)/(\tau+1)$. The case sits
at $\kappa(0)=-3$ at every point of the line. This is not a free input: $u$ is fixed by $t$ and by $y'/y$.

### 7. The difference is a derivative

$\partial_{t}\mathbb M=(y+4y')\mathbb 1$ in the parent and $0$ in the case: the first term is the deleted row's, the
second the surviving row's trace piece that the projector removes. The spectrum's trace-dependence is exactly the part of
the mass matrix the case does not have. What is rigid is the mass matrix, not the model: the scalar potential still has a
slope along the trace, so there is no symmetry here and no Goldstone to look for.

## What Is Not Claimed

- Not that the splitting differs. It is $4yv$ in every reading and at every $t$; the difference is in the derivative, not
  in the spacing.
- Not that the corner is destroyed: it exists at every $t$ in the case, and the heavy mass vanishes at one point in the
  parent rather than the corner failing everywhere.
- Not that the two ratios agree away from the origin: the parent's moves with $t$ and the case's is $-3$.
- Not a settlement of the one-loop fork over whether the fermion loop uses $y\Xi_{0}$ or $y\Xi$, and not a value for $y$.
