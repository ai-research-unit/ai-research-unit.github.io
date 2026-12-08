# __The Field Equation of QCD: The Yang–Mills Equation with a Colour Current (simplified)__

----> <a href="../articles_physics/the-field-equation-of-qcd-the-yang-mills-equation-with-a-colour-current.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Three lines, and they are the parent's colour part with nothing added: the Yang–Mills equation with a triplet current, the covariant Dirac equation, and the Bianchi identity.

## The Load-Bearing Ideas

### 1. The three equations
$$\sum_{\jmath}D_{\jmath}G_{a,\imath\jmath}=g_s\,j_{a,\imath},\qquad \Big(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}-m_f\Big)q_f=0,\qquad \sum_{\imath}D_{\imath}\tilde G_{a,\imath\jmath}=0 .$$
Set $f_{abc}=0$ and $T_a=1$ and the first is Maxwell's with a conserved source: that is the whole of the abelian comparison.

### 2. First structural difference: covariant conservation
Acting with $D$ and using the Bianchi identity gives $D_{\imath} j_{a,\imath}=0$ — covariantly, not ordinarily:
$$\frac{\partial j_{a,\imath}}{\partial R_{\imath}}+g_sf_{abc}G_{b,\imath}j_{c,\imath}=0 .$$
A quark exchanges colour with the field; the field carries the difference. And "colour is conserved" is true and empty, because the only states that exist are singlets.

### 3. Second structural difference: Gauss's law is a constraint
The timelike equation has no second time derivative: $\sum_{\imath} D_{\imath} G_{a,0\imath}=g_sj_{a,0}$. Its algebra closes on the structure constants, so it *generates* gauge transformations rather than restricting states — which is why the promotion needs a representative and a ghost. Four components, one constraint, one residual freedom, two physical polarisations.

### 4. What the equation does not say
It does not confine: a freely propagating gluon is a solution. It does not fix $g_s$: the equation is scale-covariant. It does not select a solution: that is the next section's.

### 5. The derivation, in the algebra
Vary the action with respect to the connection and use the Bianchi identity. The result is $D_{\jmath} G_{a,\imath\jmath}=g_sj_{a,\imath}$ with $D_{\jmath}=\partial_{\jmath}+g_sf_{abc}G_{b,\jmath}$, and the derivative is covariant because the variation is.

### 6. The colour current, component by component
$j_{a,\imath}=g_s\sum_f\bar q_f\mathbf{g}_{\imath} T_aq_f$ in the triplet, plus the gluon's own $f_{abc}G_{b,\jmath}G_{c,\jmath\imath}$ in the adjoint. The quark term's colour matrix is the triplet's; the gluon term's structure constants are the adjoint's.

### 7. Gauss's law, solved and unsoiled
$D_{\imath} G_{a,0\imath}=g_sj_{a,0}$ is a constraint, not an evolution equation: it fixes the longitudinal part of the electric field from the charge density. Its covariant derivative is what makes it consistent with the colour current's non-conservation.

### 8. The abelian limit, term by term
$f_{abc}=0$ turns $D$ into $\partial$, the gluon's self-current vanishes, and the equation becomes Maxwell's with a conserved current. Every non-abelian term in the article has a name in this limit, and the names are the ones the electromagnetism category uses.

### 9. The equation on a background
Split $G=\bar G+A$; the equation for $A$ has the background's covariant derivative and a source that includes the background's current. "Covariant" means with respect to the total connection, and the statement is what makes the split gauge-covariant.

### 10. What the equation implies for the spectrum, and what it does not
It implies that coloured sources are not conserved alone and that the physical states must be singlets. It does not imply a mass gap, a string tension, or confinement: those are statements about the solution space, not about the equation's form.

## The One-Line Version
Three lines, two structural differences from electrodynamics, both traceable to $f_{abc}\neq0$: the current is covariantly conserved, and Gauss's law is first class. And Gauss's law is the equation's constraint half: it fixes the electric field from the charge density and is consistent with the colour current only because that current is covariantly, not ordinarily, conserved.
