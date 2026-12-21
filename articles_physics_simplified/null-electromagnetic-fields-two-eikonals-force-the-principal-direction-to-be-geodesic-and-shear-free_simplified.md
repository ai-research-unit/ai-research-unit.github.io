# __Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free (simplified)__

----> <a href="../articles_physics/null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A null Maxwell field is exactly a field whose principal null direction is tangent to a geodesic, shear-free null congruence — but nullness is not duality-purity, the congruence is a consequence of the field and not its source, and a null field can be static, so nullness alone does not make radiation.

**Symbols:** $C$ the field two-form with $E_{\imath}=-C_{0k}$ and $B_{\imath}=\frac12\sum_{j,l}\varepsilon_{j\imath l}C_{jl}$, $\varepsilon_{123}=+1$, $\varepsilon_{0123}=-1$; $\tilde F=i\vec E-\vec B$ the field-strength biquaternion; $\vec N=\vec E+i\vec B$; $I_1=\vec E^2-\vec B^2$, $I_2=\vec E\cdot\vec B$; $\star$ the Hodge dual with $\star(\vec E,\vec B)=(\vec B,-\vec E)$ and $\star^2=-1$; $\alpha,\beta$ Bateman's two eikonal functions; $G$ a stereographic coordinate; $\digamma_{\mathrm{amp}}$ a complex amplitude; $\vec S$ the Poynting vector, $W$ the energy density.

## The Load-Bearing Ideas

### 1. Nullness and duality-purity are different conditions

The null condition is $I_1=I_2=0$, equivalently $\vec N\cdot\vec N=0$, equivalently $\tilde F^2=0$ so that $\tilde F$ is a zero divisor. Duality-purity is the eigenform condition $\star C=\pm iC$, which in components is $\vec E\pm i\vec B=0$. Counting pointwise complex parameters separates them:

| condition | equations | complex conditions | real parameters left |
| --- | --- | --- | --- |
| null | $I_1=0$, $I_2=0$ | $2$ | $8$ |
| duality-pure | $\vec E\pm i\vec B=0$ | $3$ | $6$ |
| both | $\vec E\pm i\vec B=0$ and $\vec E\cdot\vec E=0$ | $4$ | $4$ |

Neither implies the other, and the counterexample is a constant field: $\vec E=(1,1,0)$ with $\vec B=(1,-1,0)$ has $I_1=I_2=0$ and satisfies neither $\star C=+iC$ nor $\star C=-iC$. On a duality-pure field of the $+i$ sign, $\vec B=i\vec E$, one gets $I_1=2\vec E\cdot\vec E$ and $I_2=i\vec E\cdot\vec E$, so $I_1+2iI_2=0$; on the other sign the same computation gives $I_1-2iI_2=0$, so either sign forces $I_1^2+4I_2^2=0$, and the single further condition $\vec E\cdot\vec E=0$ is what nullness adds. Caution on the carrier: since $\tilde F=i(\vec E+i\vec B)$, the field-strength biquaternion vanishes identically on a duality-pure field of the $+i$ sign, because the two halves cancel — on that sign the ordinary field $\vec H$ is carried by the relations $\operatorname{Im}\vec H=\operatorname{Re}\vec E$ and $\operatorname{Im}\vec E=-\operatorname{Re}\vec H$, and nothing else.

### 2. Bateman's representation

For two complex functions $\alpha,\beta$ obeying $\partial\alpha\cdot\partial\alpha=0$, $\partial\beta\cdot\partial\beta=0$ and $\partial\alpha\cdot\partial\beta=0$, the two-form $C=d\alpha\wedge d\beta$ has components $C_{\imath\jmath}=\partial_{\imath}\alpha\,\partial_{\jmath}\beta-\partial_{\jmath}\alpha\,\partial_{\imath}\beta$, and three exact properties follow. First, $C$ is closed, $dC=0$, and this needs no eikonal condition at all, because an exterior product of two gradients is an exterior derivative. Second, Maxwell then holds without further work: $dC=0$ is one pair of equations, and the other pair $d\star C=0$ follows from the same computation because $\star C=\pm iC$ gives $d\star C=\pm i\,dC$. Third, the pair is defined up to reparametrisation — replacing $\alpha$ by a function of $\alpha$ alone and $\beta$ by a function of $\beta$ alone leaves both eikonal conditions and the orthogonality intact — and this is a physical freedom. Bateman's theorem is the converse, quoted rather than proved: every real null solution of the source-free Maxwell equations is, on a domain, the real part of a $C$ of this form, the complex $C$ being duality-pure.

### 3. The principal null direction

A null two-form is decomposable: an exterior product of two one-forms, each of which is a leg, $C\wedge d\alpha=C\wedge d\beta=0$, equivalently $C_{\imath\jmath}k_{\alpha\jmath}=0$ and $C_{\imath\jmath}k_{\beta\jmath}=0$ with the index raised, as one line of algebra shows because each term contains $k_\alpha\cdot k_\alpha$, $k_\beta\cdot k_\beta$ or $k_\alpha\cdot k_\beta$ and all three vanish. The two vectors are the legs of $C$, and a two-form with two legs is simple. For a real null field the annihilator plane carries one real null vector and one real spacelike vector orthogonal to it; in the complex case the two legs are distinct and both null, so every vector in the annihilator is null in the complexified sense. The real part of such a field has a definite principal direction, and it is one of the legs: taking the real part of $C=k_\alpha\wedge k_\beta$ with $k_\beta$ real leaves $(\operatorname{Re}k_\alpha)\wedge k_\beta$, simple with legs $\operatorname{Re}k_\alpha$ and $k_\beta$.

### 4. The Mariot–Robinson theorem, and what it does not say

Theorem (Mariot; Robinson). If $F$ is a non-zero null solution of the source-free Maxwell equations on a Lorentzian four-manifold, its principal null direction is tangent to a congruence of null curves that is geodesic and shear-free; conversely, every geodesic shear-free null congruence is locally the principal direction of some null Maxwell field. The proof is a computation in the spin-coefficient form: in a null tetrad whose first null leg is the principal direction, three of the four Maxwell scalars vanish and only one survives, $\digamma_{\mathrm{mxw},2}$ (the glyph $Ξ$ is reserved for the Dirac field), and two of the four complex Newman–Penrose Maxwell equations read $\kappa\digamma_{\mathrm{mxw},2}=0$ and $\sigma\digamma_{\mathrm{mxw},2}=0$, so since $\digamma_{\mathrm{mxw},2}\neq0$ both spin coefficients vanish — $\kappa=0$ says the congruence is geodesic, $\sigma=0$ that it is shear-free; the remaining two equations propagate the scalar and contain the expansion $\rho$ only as a coefficient, so the theorem constrains the congruence without fixing the expansion. The direction field is explicit: the principal direction is carried by a spinor whose Bloch vector is $\vec n=\frac{1}{1+|G|^2}(G+\bar G,-i(G-\bar G),1-|G|^2)$, an inverse stereographic projection from $\mathbb{CP}^1$ to $S^2$, and geodesy is the single equation $\partial\vec n/\partial r_t^{\prime}+(\vec n\cdot\vec\nabla_\Phi)\vec n=0$ — the direction is transported along itself. For the static example below the formula returns $\vec n=\vec u_r$ to machine precision. This is the classical counterpart of the programme's inversion, and it sets the measure of what the programme adds: in the theorem the field is given and the congruence follows, whereas the programme takes the congruence as primary. What the theorem does not say matters as much: it says nothing about non-null fields — an electric Coulomb field has no principal null direction and no associated congruence — and nothing about the value of the expansion.

### 5. A static null field

Take $G=\frac{x+iy}{z+r}=\tan\frac\theta2 e^{i\theta_{\mathrm{azm}}}$ and the advanced null coordinate $\beta=r_t^{\prime}+r$, and set $C=dG\wedge d\beta$ with $dG=\digamma_{\mathrm{amp}}(\vec u_\theta+i\vec u_{\mathrm{azm}})$, $\digamma_{\mathrm{amp}}=\frac{e^{i\theta_{\mathrm{azm}}}}{2r\cos^2(\theta/2)}$ and $d\beta=\vec u_t+\vec u_r$. Both factors are null and orthogonal, and $C=-\digamma_{\mathrm{amp}}(\vec u_t+\vec u_r)\wedge(\vec u_\theta+i\vec u_{\mathrm{azm}})$, with $C_{\vec u_t\vec u_r}=C_{\vec u_\theta\vec u_{\mathrm{azm}}}=0$ and $C_{\vec u_t\vec u_\theta}=C_{\vec u_r\vec u_\theta}=-\digamma_{\mathrm{amp}}$. The field is transverse to the spheres — $E_r=B_r=0$, both vectors lying in the sphere at each point — and the real field it defines is genuinely null, with $\vec E_1=\digamma_{\mathrm{amp},R}\vec u_\theta-\digamma_{\mathrm{amp},I}\vec u_{\mathrm{azm}}$ and $\vec H_1=-\digamma_{\mathrm{amp},I}\vec u_\theta-\digamma_{\mathrm{amp},R}\vec u_{\mathrm{azm}}$, so $|\vec E_1|=|\vec H_1|=|\digamma_{\mathrm{amp}}|$, $\vec E_1\cdot\vec H_1=0$, and the principal null direction is the inward radial one, $\vec u_t-\vec u_r$. The factor $\vec u_t+\vec u_r$ in the display is the one-form leg, and its metric dual is that inward ray; the contraction with $\vec u_t+\vec u_r$ taken as a vector does not vanish. The energy flows inward and does not accumulate: with $|\digamma_{\mathrm{amp}}|^2=1/(4r^2\cos^4(\theta/2))$, $\vec S=\vec E_1\times\vec H_1=-\frac{1}{4r^2\cos^4(\theta/2)}\vec u_r$ and $W=|\digamma_{\mathrm{amp}}|^2$, so $|\vec S|=W$ pointwise — the radiative relation, satisfied by a field that does not depend on time; the choice $\beta=r_t^{\prime}-r$ reverses both signs. The field is singular at $r=0$ and on the negative $z$-axis, the axis of the stereographic projection, where $\cos^2(\theta/2)$ vanishes, and its energy diverges there.

### 6. Nullness is not radiation

A static null field exists, and it settles a question of wording: a null field has $|\vec S|=W$ pointwise and vanishing invariants, and the corpus calls it radiative; but the example is static, has a singular locus and no source varying in time. What the radiation field has that the example lacks is a source that changes in time: the acceleration field of a moving charge falls as $1/R$, is transverse and null, and comes from a source that accelerates. What the example gives the programme is the simplest case in which a singular locus is interpreted as a particle and the congruence emanating from it carries the field.

## What the Article Does Not Claim

- It does not re-derive the Mariot–Robinson theorem; Bateman's converse is derived in [Null Maxwell Fields Are the Real Part of a Two-Eikonal Product](null-maxwell-fields-are-the-real-part-of-a-two-eikonal-product-batemans-converse-derived-without-spin-coefficients_simplified.html), without spin coefficients.
- It does not supply the four Newman–Penrose Maxwell equations; *The Mariot–Robinson Theorem in Spin-Coefficient Form* now derives them and the two products.
- It does not treat a medium.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Here the declared axis is the axis of the congruence, which is null, and the projection read is the ray the field propagates along.

The declared axis $\vec u_{\mathrm r}$ fixes the two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$; their imaginary multiples
$$
\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(i e_t-\vec u_{\mathrm r}\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,+}\rangle_{\natural}=0,
,\qquad 
\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(i e_t+\vec u_{\mathrm r}\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,-}\rangle_{\natural}=0,
$$
are the two future rays of the axis. The frame legs $\vec u_t\pm\vec u_{\mathrm r}$ are the same two rays, so the principal null direction of the field is an idempotent of the declared direction read in the material sector. The example's direction is $\vec u_t-\vec u_{\mathrm r}$, the inward projector; the choice $\beta=r'_t-r$ exchanges the two. The chain is stated once in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

## Five-Sentence Summary

1. Nullness ($I_1=I_2=0$, $\tilde F^2=0$) and duality-purity ($\star C=\pm iC$) are independent conditions, leaving eight and six real parameters respectively and four when both hold.
2. Bateman's representation writes a null field as the real part of $d\alpha\wedge d\beta$ for two orthogonal eikonal functions, which is closed automatically and Maxwell automatically by duality-purity.
3. A null two-form is simple, annihilated by its two legs, and the real field's principal null direction is one of them.
4. The Mariot–Robinson theorem makes that direction tangent to a geodesic shear-free null congruence — and conversely — with the direction field an inverse stereographic projection, and says nothing about non-null fields or the expansion's value.
5. A static null field with $|\vec S|=W$ pointwise shows that nullness alone is not radiation, which needs a time-varying source.

## One-Sentence Version

A null Maxwell field is the real part of a Bateman two-form whose principal null direction is tangent to a geodesic shear-free null congruence, a structure the field implies rather than derives — and one that a static field can possess without radiating.

## What This Simplification Omits

- The spin-coefficient derivation in detail, the checks of the stereographic form on the complex-displaced congruence, the programme's interpretation of the singular locus, and the summary, notation table and further reading.

Kept: the claim; the symbol list; the conditional section naming the declared axis and the two projectors; both conditions, the three-row parameter table, the constant-field counterexample, the sign-specific invariant relations and the degenerate-carrier caution; Bateman's three properties with reparametrisation and the converse; decomposability and the annihilator; the theorem, its proof sketch, the Bloch-vector formula, the geodesy equation, the $\vec u_r$ check and the two exclusions; the static example with its components, transversality, real field, $\vec S$, $W$, $|\vec S|=W$ and the singular string; and the radiation distinction.
