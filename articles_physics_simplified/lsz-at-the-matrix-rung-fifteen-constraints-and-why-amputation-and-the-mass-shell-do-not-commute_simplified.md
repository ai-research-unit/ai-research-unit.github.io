# __LSZ at the Matrix Rung: Fifteen Constraints and Why Amputation and the Mass Shell Do Not Commute (simplified)__

----> <a href="../articles_physics/lsz-at-the-matrix-rung-fifteen-constraints-and-why-amputation-and-the-mass-shell-do-not-commute.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At the matrix rung the fifteen Gauss laws are first-class constraints, and they make the reduction formula a constrained operation: the amputation operator is singular along the gauge orbit, the projection onto the constraint surface does not commute with it off shell, and the residue must therefore be taken after the projection. The reduction returns a matrix on thirty transverse modes and never a scalar function.

## The Load-Bearing Ideas

### 1. The count

$$
60\ \text{components}\;\xrightarrow{\;15\ \text{first-class constraints},\;1\ \text{pair each}\;}\;30\ \text{modes}=15\times2 .
$$

Fifteen generators against two polarisations each. Above $M_{\mathrm{VR}}$ nothing confines, so the count is not a statement about asymptotic states; it is a statement about the *leg*: the residue lives on the constraint surface because the constraint is an identity of the theory.

Two things the count does not settle, and both matter. The Gauss law is $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath t}=g_{4}j_{a,t}$ with the right side nonzero when there are sources — and in an $n$-point amplitude the external legs *are* the sources, so the constraint must be imposed with the external colour included. At the Abelian rung that is one equation and it decouples; here the fifteen are coupled through the covariant derivative, and the condition on a multi-leg amplitude is not fifteen copies of one. And the answer is not a number: it is a matrix of little-group polarisations times colour, which is the object the reduction returns.

### 2. The kernel is singular, and the fixing is what makes it invertible

$K$ vanishes on pure gauge configurations because the density is quadratic in $F$, so $K^{-1}$ does not exist on the full space. With a fixing $K_{\zeta}$ is invertible, the propagator's longitudinal part carries $\zeta$, and at this rung — where the vectors are massless — all the $\zeta$-poles coincide, so the cancellation against the ghost shows up as a cancellation of residues and not as a separation of poles.

The fixing is what makes the operation defined, and it is also what makes it gauge-dependent: the inverse's longitudinal part carries $\zeta$, and so does the residue of that inverse at a pole. That is the sense in which amputation in the unconstrained space is meaningless and amputation in the fixed space is a choice.

### 3. The two orders differ

$$
\Pi_{\mathrm T}K\neq K\,\Pi_{\mathrm T}\quad\text{off shell,}
$$

because $K$ carries the background connection and the masses and neither preserves the transverse subspace at generic momentum. The difference is longitudinal, finite off shell, and vanishes at the pole. So the prescription has one order: fix, amputate, project onto the constraint surface with the external charges in the Gauss law, take the residue, divide by $\sqrt Z$.

The scalar rung never sees this: no constraint, $\Pi_{\mathrm T}=\mathbb 1$, the two orders coincide trivially.

So the prescription is an ordered list and not a convention: fix, amputate leg by leg in the fixed space, project onto the constraint surface with the external charges in the Gauss law, take the residue at the physical pole on the projected object, divide by $\sqrt Z$ per leg. Swapping the middle two steps changes the answer by a term that survives the residue only when the projection is taken first.

### 4. What an amplitude at this rung can and cannot be

It can be a tree amplitude from the seven vertex types, a colour-ordered object (exact decomposition at tree level), a gauge-invariant function on the transverse data, and a one-loop object with the same index structure. It cannot be a single scalar function — the residue is a matrix in little-group times colour — nor an object defined without the constraint, nor a limit of the scalar answer, because setting the colour to a singlet does not remove the Gauss law.

Two structural remarks that the item list does not make. The cross section contracts the residue with $\sum_{\lambda}\epsilon_{\lambda}\epsilon^{*}_{\lambda}=-\eta+P_{\mathrm T}$, and that projector is the same $P_{\mathrm T}$ the constrained amputation uses — which is why the prescription is consistent rather than merely convenient. And the colour decomposition into traces is exact at tree level because tree diagrams generate exactly the structures the generators' algebra generates; at one loop the double-trace structures appear and the exactness passes to the basis and not to the coefficients.

Three errors this structure forbids: a colour sum without an average, a cross section contracted with a longitudinal polarisation, and a symmetry factor carried over from the scalar rung. Each gives a finite and wrong number.

### 5. Why this is the model's obstruction

Below $M_{\mathrm{VR}}$ the electroweak group is broken, three constraints are eaten, and a $W$ or $Z$ leg is a massive vector with three polarisations and no constraint. Above $M_{\mathrm{VR}}$ nothing is eaten, the fifteen are massless, and all fifteen constraints stand — which is why this is the corpus's only unbroken non-Abelian rung and the only one whose reduction had to be written rather than quoted.

The consequence for the corpus is worth one line: every amplitude quoted in this phase is an element between transverse states, and the cross sections are read from those. The reduction is what makes that reading legitimate — without it the amplitudes are formal expressions whose gauge invariance is assumed rather than shown.

## What to Remember

Sixty, fifteen, thirty, two. A singular kernel, a fixing, a projector that does not commute off shell, and a residue taken after the projection. A matrix answer on transverse data — and the reason the general article could not state it without the matrix rung in hand.
