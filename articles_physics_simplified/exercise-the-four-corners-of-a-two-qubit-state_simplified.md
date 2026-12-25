# __Exercise: The Four Corners of a Two-Qubit State (simplified)__

----> <a href="../articles_physics/exercise-the-four-corners-of-a-two-qubit-state.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Splitting a two-qubit state into four $2\times2$ corners, the diagonal corners carry the marginal and nothing else, the off-diagonal corner carries the phase, and no number built from the corner's singular values can tell a Bell pair from a product state with the same marginals.

**Symbols:** $P=\operatorname{diag}(1,1,0,0)$ and $Q=1-P$, the projectors of the first qubit's two values in the product basis; $A_{11}=P\rho P$, $A_{12}=P\rho Q$, $A_{21}=Q\rho P$, $A_{22}=Q\rho Q$; $\lVert A_{12}\rVert_{*}$ the sum of the singular values of the corner; $p_{0}$ the probability that the first qubit reads $0$.

## The Load-Bearing Ideas

1. **The four corners add to the state.** $\rho=A_{11}+A_{12}+A_{21}+A_{22}$, and each is a $2\times2$ block.

2. **The traces of the diagonal corners are the marginal.** $\operatorname{tr}A_{11}=p_{0}$ and $\operatorname{tr}A_{22}=1-p_{0}$, in every row of the worked table.

3. **The off-diagonal corner is rank one for a pure state.** It equals $uv^{\dagger}$ with $u$ the first-qubit-$0$ amplitudes and $v$ the first-qubit-$1$ amplitudes, so $\lVert A_{12}\rVert_{*}^{2}=p_{0}p_{1}$.

4. **That norm is not the concurrence.** For $\tfrac{1}{\sqrt3}(\lvert00\rangle+\lvert01\rangle+\lvert10\rangle)$ it gives $\tfrac{2\sqrt2}{3}\approx0.943$, while $C=2\lvert\det c\rvert=\tfrac23$. It sees the marginals, not the phase.

5. **Same marginals, different states.** $\lvert\Phi_{+}\rangle$ and $\lvert+\rangle\lvert0\rangle$ have identical corner traces and identical corner spectra, and one is maximally entangled. Their corners differ as matrices, in the position of a single $\tfrac12$.

6. **The reduction is a sum over one family.** $\operatorname{tr}_{2}\rho$ keeps the entries diagonal in the second index and discards the cross blocks; for both states above it is $\tfrac12\mathrm I$, so an agreeing reduction does not mean an agreeing state.

## One-Sentence Version

The corners hand you the marginals; the entanglement lives in the phase of the off-diagonal corner, which is exactly what a norm throws away.

## What This Simplification Omits

The explicit matrices of the four corners for the three states, the derivations of the two identities, the fourth table row, and the discussion of why the nuclear norm agrees on the Bell state and on $\lvert+\rangle\lvert0\rangle$.
