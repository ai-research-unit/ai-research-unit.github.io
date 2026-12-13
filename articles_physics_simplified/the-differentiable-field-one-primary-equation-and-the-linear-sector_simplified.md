# __The Differentiable Field: One Primary Equation and the Linear Sector of the Biquaternion Universe (simplified)__

----> <a href="../articles_physics/the-differentiable-field-one-primary-equation-and-the-linear-sector.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Take the algebra and the derivative as the only input, and the demand that a function be differentiable forces its gradient to be null — $\left(\frac{\partial\Sigma}{\partial z_0}\right)^2-\left(\frac{\partial\Sigma}{\partial z_1}\right)^2-\left(\frac{\partial\Sigma}{\partial z_2}\right)^2-\left(\frac{\partial\Sigma}{\partial z_3}\right)^2=0$ — so the light cone, the celestial sphere, the shear-free congruence and the field equations all follow as consequences rather than postulates, at the price of no action principle, no superposition, and an imported $\frac{1}{2\pi}$.

**Symbols:** $\mathbb{B}$ the biquaternion algebra; $\Sigma$ the generating function (the eikonal); $z_0,\vec z$ the trace and traceless parts; $\digamma_{\mathrm{frm}},\digamma_{\mathrm{scl}},\digamma_{\mathrm{cfm}}$ the frame, scale and conformal factors of the rescaled object; $\Xi$ the left semi-derivative carrying the field; $\zeta$ a spinor; $A$ the potential; $F=dA+[A,A]$ the field tensor; $N$ the quaternion norm and, separately, an integer winding number; $q$ the charge; $\natural$ the quaternion conjugation; $\sigma=z_1^2+z_2^2+z_3^2$; $T,\vec X$ the real combinations below.

## The Load-Bearing Ideas

### 1. Two ways to use the algebra, and only one of them is a derivation

Translation takes an equation of physics as given, writes it in $\mathbb{B}$ and reads what the algebra adds; derivation takes the algebra and a definition of the derivative as the only input, asks what a differentiable function must obey, and reads the equations of physics as consequences. The corpus has committed to translation — the flat kinematics is derived and the dynamics is imported: the interval, the Lorentz group, the cone and the state space follow from the algebra, while the Dirac and Maxwell equations are transcribed and $\frac{1}{2\pi}$ is imported, nowhere derived.

The derivation route closes that gap from the differentiable side, and the two routes are not rivals: a translation is the dictionary in which a derived equation set can be compared with the known one.

### 2. The primary equation, and the fields as semi-derivatives

A function is differentiable when its differential factorises, $dF=L\,dZ\,R$, with no inverse taken; in the matrix model $\mathbb{B}\cong M_2(\mathbb{C})$ this says the gradient is a zero divisor, and its scalar form is the null equation above, homogeneous of degree two in the gradient.

What plays the role of the field is not $\Sigma$ but the multiplier: the condition splits as $d\digamma_{\mathrm{frm}}=\Xi\,dZ\,\zeta$ with $\Xi$ the left semi-derivative carrying the field and $\digamma_{\mathrm{frm}},\zeta$ two $SL(2,\mathbb{C})$ spinors. The direction of implication is reversed from the corpus's other articles: there the potential is introduced to compensate a symmetry varying from event to event and the coupling is the postulate; here the potential is what a differentiable function carries.

The chain is short: a null gradient gives a direction field; a direction field gives a congruence of rays; the programme's form of the solution makes the congruence shear-free and geodesic; and such a null congruence is the principal direction of a null field.

### 3. Three objects the gradient meets — necessarily, not by choice

| Object | In the corpus | In the derivation route |
|---|---|---|
| Zero-divisor cone | the light cone, the pure-state locus, the zero set of the norm | where every gradient lives |
| Celestial sphere | the sphere of null directions and the little-group phase | the target of the gradient map |
| Shear-free congruence | the principal direction of a null field | the ray system the solution generates |

The cone is both the light cone of the material sector and the locus of pure states of the informational sector, a pure state being a rank-one projector and a rank-one matrix having zero determinant. The sphere is the geometry of null directions with the little group's phase attached; the congruence is the Mariot–Robinson statement that the direction field of a null Maxwell solution is tangent to a geodesic shear-free congruence and conversely. What the derivation adds is that all three are met necessarily.

### 4. What the derivation buys: status, scale, and singularities

The gain is not a new equation but a new status for the old ones: Maxwell and Yang–Mills become identities, and the coupling becomes a theorem about the obstruction a differentiable function carries.

The scale question is the one place with real physical content. The eikonal alone is scale covariant — its condition is homogeneous of degree two, so $N(\digamma_{\mathrm{scl}}g)=\digamma_{\mathrm{scl}}^2N(g)$ and any constant multiple survives. The field tensor is not: $F(\digamma_{\mathrm{scl}}A)=\digamma_{\mathrm{scl}}F(A)+(\digamma_{\mathrm{scl}}^2-\digamma_{\mathrm{scl}})[A,A]$, one term linear in the potential and one quadratic, so a solution of the self-duality relation $F=iF^*$ survives a rescaling only for $\digamma_{\mathrm{cfm}}=1$ — or for a commutator term itself (anti)self-dual in the same sense, which a generic potential does not have.

That is where a fixed amplitude can come from, and it is not a quantum assumption: a linear theory cannot prefer an amplitude, because every multiple of a solution is a solution, while a theory whose field equations carry a quadratic term can. The step from a fixed amplitude to a discrete charge is the programme's further claim, not a corollary: its value is $q=N/4$ with $N$ an integer winding number.

The singular locus of a solution is the branch set of the generating function, $d\Pi/dG=0$, and it is simultaneously the singularity of the semi-derivative, of the electromagnetic field and of the effective geometry — one locus, three readings.

### 5. What it costs

No action principle: the generating system is over-determined, eight equations for six unknowns, and the over-determination denies it a variational principle of the usual kind, which is what canonical quantisation needs. The programme's own position is narrower — the primary system has no Lagrangian while the secondary fields associated with it do, since they are ordinary field equations once the congruence is given, so the action exists one storey down.

No superposition: the eikonal is quadratic, so the sum of two solutions is not a solution — for two null gradients the norm of the sum is twice their polar form, which does not vanish; on 100 random pairs of complex null gradients normalised to $\sum_{\imath}|g_{\imath}|^2=1$ the smallest value of $|N(g_1+g_2)|$ was $0.063$ against a median of $0.96$, so the failure is generic and neither rare nor small. The cost is narrower than it sounds: every solution the programme constructs is harmonic, so the class sits inside the linear space of solutions of $\Box_\Phi\Sigma=0$ and the nonlinear condition is an algebraic selection within it — what fails is additivity of the class, not the existence of a linear ambient space. It is still the deepest cost, because the quantum sector rests on the linearity of the state space.

The real slice is not natural: the programme's rule is invariance under $\mathrm{Aut}(\mathbb{B})\cong SO(3,\mathbb{C})$, and the Hermitian form is not invariant under it, so the restriction to the real slice is called artificial — this is the point at which the two routes cannot both have the primitive object.

### 6. The fork: conjugation first or product first

The corpus is built on $\natural$, the $\mathbb{C}$-linear involution: it cuts the algebra into material and informational sectors, gives the interval its signs, and makes the two slots of one product physically distinct. The derivation route is built on the product: its derivative is defined by multiplication alone, its invariants are the automorphism invariants, and a structure the product does not preserve is not a structure of the theory.

| | Conjugation first | Product first, with the phase extension |
|---|---|---|
| Primitive | $\natural$, the split $\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$ | the product, its automorphisms and the complex three-vector |
| The real slice | the physical sector | induced, and only the causal domain |
| The Hermitian form | the probability form | outside the theory |
| What a boost is | a motion, not an automorphism | an automorphism of the three-vector, not of the algebra |
| The two sectors | material and informational | a coordinate artefact |
| The arena | Minkowski, assumed | Minkowski-type, derived: $S^2=T^2-\lvert\vec X\rvert^2\ge0$ |
| Time | a coordinate of either sign | $T=\vec z\cdot\vec z^*\ge0$, future only |
| Extra invariant | none | the phase $\alpha$ of $\sigma$, a fibre coordinate |

The product-first route is not left without geometry: $\mathrm{Aut}(\mathbb{B})\cong SO(3,\mathbb{C})$ fixes the trace $z_0=\tfrac12(\upsilon+v)$ and rotates the traceless part as a complex three-vector, whose one invariant is $\sigma=z_1^2+z_2^2+z_3^2$, obeying the Lagrange identity $\sigma\sigma^*=T^2-|\vec X|^2$ with $T=\vec z\cdot\vec z^*$ and $\vec X=i[\vec z\times\vec z^*]$, both real — so a Minkowski-type interval is recovered as an identity rather than postulated, non-negative by construction and with future-only time.

Neither column is refuted by the other and the article does not choose: both produce a Minkowski-type arena and they differ in whether that arena is assumed or derived.

## Five-Sentence Summary

1. Translation assumes the dynamics and explains its shape, derivation produces it from the derivative alone, and the corpus has so far translated — deriving the flat kinematics and importing the dynamics.
2. The one primary input is that a differentiable function's gradient is a zero divisor, hence null, hence a direction field whose rays form a shear-free geodesic congruence.
3. The gradient therefore meets the zero-divisor cone, the celestial sphere and the shear-free congruence necessarily, and Maxwell and Yang–Mills become identities rather than postulates.
4. The derivation buys a fixed amplitude through the field tensor's mixed scaling $F(\digamma A)=\digamma F(A)+(\digamma^2-\digamma)[A,A]$ and singular loci that carry particle data, but costs an action principle, superposition — the smallest $|N(g_1+g_2)|$ being $0.063$ against a median of $0.96$ on 100 normalised pairs — and a natural real slice.
5. The fork is between primitive conjugation and primitive product, both of which yield a Minkowski-type arena, one assumed and one derived as $\sigma\sigma^*=T^2-|\vec X|^2$.

## One-Sentence Version

Demanding only that a function be differentiable forces a null gradient, and from that single condition the light cone, the null-direction sphere, the shear-free ray congruence and the field equations follow — at the price of over-determination, lost superposition and an unnaturally imposed real slice.

## What This Simplification Omits

- The introduction's quotation of the framework's own test question, the full input ledger table with its eight rows and owners, the derivation of the eikonal's inversion of the WKB relation, the details of the semi-derivative split, the discussion of the celestial-sphere phase, the programme's arena construction in full, the "where the two agree" section, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the translation-versus-derivation distinction and the derived-kinematics/imported-dynamics ledger in one line; the function-factorisation condition and its matrix reading; the semi-derivative and the reversed implication; the short chain from null gradient to principal direction; the three-object table; the cone's double role; the Mariot–Robinson statement; the identity-status gain; the scale-covariance contrast with the field tensor's mixed scaling and the $\digamma_{\mathrm{cfm}}=1$ condition; the fixed-amplitude argument and $q=N/4$; the singular locus; the $8$-for-$6$ over-determination; the one-storey-down Lagrangian remark; the superposition failure with both the $0.063$ and the $0.96$ median; the harmonic ambient space; the real-slice objection; the two-column fork table; the $SO(3,\mathbb{C})$, $\sigma$ and Lagrange identity construction; and the refusal to choose.
