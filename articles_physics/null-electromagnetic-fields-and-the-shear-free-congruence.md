# __Null Electromagnetic Fields and the Shear-Free Congruence__

----> <a href="../articles_physics_simplified/null-electromagnetic-fields-and-the-shear-free-congruence_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The corpus reads the null field and the shear-free congruence in separate articles, and states the theorem that unites them only where a chain of argument needs it. *The Field-Strength Biquaternion and Its Invariants* reads the vanishing of the two invariants as the algebraic condition of a **null field**, and observes that the field-strength biquaternion is then a zero divisor and the state a pure one on the boundary of the Bloch ball. *The Algebrodynamical Programme* takes the **shear-free geodesic null congruence** as its primary object, and obtains the linear field equations as integrability conditions of a nonlinear system built on it. The theorem that the two objects are one — a null field determines a null direction field, and that direction field is geodesic and shear-free — appears in the corpus as a classical link in the chain of *The Differentiable Field*. What the corpus does not carry is the computation behind it, an explicit field in which it can be checked, and the statement of how nullness and duality-purity differ, which is the point at which the algebra is easiest to misread. This article supplies those.

Two results do the work, and both are classical. **Bateman's representation** writes every real null solution of the source-free Maxwell equations, locally, as the real part of the exterior product of the gradients of two eikonal functions, $C=d\alpha\wedge d\beta$ with $\partial\alpha\cdot\partial\beta=0$. The **Mariot–Robinson theorem** states that the principal null direction of a null field is tangent to a congruence that is geodesic and shear-free, and that conversely every such congruence is the principal direction of some null field.

The join matters for a reason internal to the corpus. The programme's thesis is that the congruence is primary and the field secondary, and it presents that inversion as a consequence of its nonlinear generating system. The join shows that the association already exists in **linear** Maxwell theory, where it constrains neither the profile nor the singularity; what the nonlinear system adds is the construction and the rigidity. The article also produces an explicit null field that is **static**, which corrects a natural over-reading of nullness as radiation.

The recomputations are these: the closure of $C$, both invariants, the duality relation together with the constant-field counterexample that separates it from nullness, the annihilation of $C$ by its two null directions, the components in a spherical frame, the principal direction of the real part, the Poynting vector, the nullness of the real part and the expansion of the radial congruence. Bateman's representation and the Mariot–Robinson theorem are quoted and not re-derived: the proof needs the spin-coefficient propagation equations, which the corpus does not carry, and its reference is given in *Further Reading*.

The conventions are those of the read-list articles. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$, $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$, and central $i$ with $i^2=-1$; the field strength is $\tilde F=i\vec E-c\vec B$; the Riemann–Silberstein vector is $\vec N=\vec E+ic\vec B$ with $\vec B=\mu\vec H$; the two invariants are $I_1=\vec E\cdot\vec E-c^2\vec B\cdot\vec B$ and $I_2=\vec E\cdot\vec B$. Throughout this article the vacuum is used, $\epsilon_r=\mu_r=1$ with the absolute $\epsilon_0$ and $\mu_0$ carried so that $c=1/\sqrt{\epsilon_0\mu_0}$ stands, and the coordinates are $(r'_t,r_x,r_y,r_z)$ with the material time $r'_t$ and the interval $-\delta r_t^{\prime 2}+\delta r_x^2+\delta r_y^2+\delta r_z^2$, whose one minus is the square of the $i$ in $Q_t=i q'_t$; that minus enters only through the signs written out in $\star$. A two-form $C$ on the real coordinates $(x_0,x_1,x_2,x_3)=(r'_t,r_x,r_y,r_z)$ carries the parts

$$
E_{\imath}=-C_{0k},\qquad B_{\imath}=\tfrac12\sum_{j,l}\varepsilon_{j\imath l}C_{jl},
$$

with $\varepsilon_{123}=+1$ and $\varepsilon_{0123}=-1$. That last sign is fixed by the dual, which is the Hodge dual of the field-strength article, $\star(\vec E,\vec B)=(c\vec B,-\vec E/c)$, with $\star^2=-1$: the contraction $\tfrac12\sum_{\rho\sigma}\varepsilon_{\imath\jmath\rho\sigma}C_{\rho\sigma}$ with $\varepsilon_{0123}=-1$ reproduces exactly this pair. With the other sign of $\varepsilon_{0123}$ the same contraction returns $-\star C$, which exchanges the two names below and leaves every equation otherwise intact. **The corpus's articles attach the name "self-dual" to opposite signs.** The programme writes $\vec E+i\vec H=0$ and calls that condition weakly (anti)self-dual; the split article and the invariants article call $\star=-i$, that is $\vec E-i\vec B=0$, the self-dual half. The names are fixed in the next section, and every statement below carries its equation.

## The Null Field in the Algebra

The null condition is $I_1=I_2=0$, and it has four equivalent forms in the corpus: $\vec N\cdot\vec N=0$ for the Riemann–Silberstein vector; $\tilde F^2=0$, so that $\tilde F$ is a zero divisor; the vanishing of both invariants, which is the form used here; and the statement that the normalised $\tilde F\tilde F^{*}$ is a pure state, on the boundary of the Bloch ball. Nullness is Lorentz invariant and cannot be removed by a change of frame, which is the content of the invariants article.

**A second condition, which is a different one.** A two-form is called **duality-pure** when it is an eigenform of the dual, $\star C=\pm iC$. In components that is $\vec E\pm i\vec B=0$: with the dual above, $\star C=+iC$ is $\vec B=i\vec E$ and $\star C=-iC$ is $\vec B=-i\vec E$. The two signs carry the two names, and the split article assigns them as follows: $\star=-i$, that is $\vec E-i\vec B=0$, is the **self-dual** half, and the other sign the anti-self-dual one. The programme's $\vec E+i\vec H=0$ is therefore the $+i$ sign, the one the corpus calls anti-self-dual, which is why the programme hedges the name as weakly (anti)self-dual. This article writes the equation beside the name each time.

Counting pointwise parameters of a complex field, with $\vec E$ and $\vec B$ six complex numbers, separates the three conditions.

| Condition | Equations | Complex conditions | Real parameters left |
|---|---|---|---|
| null | $I_1=0$, $I_2=0$ | $2$ | $8$ |
| duality-pure | $\vec E\pm i\vec B=0$ | $3$ | $6$ |
| both | $\vec E\pm i\vec B=0$ and $\vec E\cdot\vec E=0$ | $4$ | $4$ |

**Neither condition implies the other.** Nullness does not give duality-purity, and the counterexample is a constant field: $\vec E=(1,1,0)$ with $\vec B=(1,-1,0)$ has $I_1=I_2=0$ and satisfies neither $\star C=+iC$ nor $\star C=-iC$, as recomputation confirms. Duality-purity does not give nullness either, and the reason is a quadratic identity: with $\vec B=i\vec E$ the invariants become

$$
I_1=2\,\vec E\cdot\vec E,\qquad I_2=i\,\vec E\cdot\vec E,\qquad\text{so that}\qquad I_1+2i\,I_2=0,
$$

The relation is sign-specific: on the other sign, $\vec B=-i\vec E$, the same computation gives $I_1-2iI_2=0$, so that either sign forces $I_1^2+4I_2^2=0$. The single further condition $\vec E\cdot\vec E=0$ is what nullness adds; for $\vec E=(1,0,0)$ with $\vec B=(i,0,0)$ the field is duality-pure with $I_1=2$ and $I_2=i$, and its $I_1^2+4I_2^2$ vanishes while $I_1$ does not. Two consequences are worth stating. A real field is never duality-pure, since $\vec E\pm i\vec B=0$ with real $\vec E$ and $\vec B$ forces both to vanish; for a real field only the null row of the table is available, and the field is then the real part of a duality-pure complex field. And the intersection of the two conditions is the four-parameter family of the last row, which is where the field of this article lies.

**A caution on the carrier.** Since $\tilde F=i\vec E-c\vec B=i\,(\vec E+ic\vec B)$, the field-strength biquaternion vanishes identically on a duality-pure field of the $+i$ sign: the two halves cancel. On that sign the field is therefore carried by no element of $\mathbb{B}$, but by the pair $(\vec E,\vec B)$ itself, and the real field it defines through

$$
\mathrm{Im}\,\vec H=\mathrm{Re}\,\vec E,\qquad \mathrm{Im}\,\vec E=-\mathrm{Re}\,\vec H
$$

is the whole of its content. Those are the relations the programme records when it says that its self-dual complex field reduces to an ordinary real one; the equivalence is exact, and it is the reason the programme passes to the real field as soon as the self-duality has been imposed. On the other sign, $\vec E-i\vec B=0$, the field strength does not vanish but is proportional to $\vec E$, so the carrier question is a property of the sign and not of duality-purity as such.

## Bateman's Two Eikonal Functions

Let $\alpha$ and $\beta$ be two complex functions on spacetime, each a solution of the eikonal equation, and mutually orthogonal in the complexified unit metric,

$$
\partial\alpha\cdot\partial\alpha=0,\qquad \partial\beta\cdot\partial\beta=0,\qquad \partial\alpha\cdot\partial\beta=0,
$$

where the product is $\partial\alpha\cdot\partial\beta=\sum_{\imath}\partial/\partial R_{\imath}\alpha\,\partial/\partial R_{\imath}\beta$, that is $-\partial\alpha/\partial r'_t\,\partial\beta/\partial r'_t+\sum_{\imath\in\{x,y,z\}}\partial\alpha/\partial x_{\imath}\,\partial\beta/\partial x_{\imath}$, the minus being the square of the $i$ in $Q_t=i q'_t$. The **Bateman field** is the exterior product of the two gradients,

$$
C=d\alpha\wedge d\beta,\qquad C_{\imath\jmath}=\frac{\partial\alpha}{\partial x_{\imath}}\frac{\partial\beta}{\partial x_{\jmath}}-\frac{\partial\alpha}{\partial x_{\jmath}}\frac{\partial\beta}{\partial x_{\imath}}.
$$

Three properties follow, and all three are exact statements about the algebra, not approximations. First, $C$ is **closed**, $dC=0$, and this needs no eikonal condition at all: an exterior product of two gradients is an exterior derivative. Second, $C$ is **null**. Writing $k_\alpha$ and $k_\beta$ for the two vectors obtained from the gradients, the invariants of $C$ are built from $k_\alpha\cdot k_\alpha$, $k_\beta\cdot k_\beta$ and $k_\alpha\cdot k_\beta$, and the eikonal conditions make all three vanish. Third, $C$ is **duality-pure**, and this too needs only the eikonal conditions: orthogonality of two null vectors forces them to share one of their two spinor factors, and a two-form built from two null vectors that share a spinor is an eigenform of $\star$, the chirality of the shared factor fixing the eigenvalue, $+i$ or $-i$. What fails is the extension to null two-forms in general: the one with a spacelike second leg, which is the counterexample of the preceding section, is null and is neither eigenform. It is the presence of two *null* orthogonal legs, not nullness alone, that forces duality-purity. The implication does not run back either: a duality-pure two-form need not be simple, since the sum of two forms of this type is still an eigenform with the same eigenvalue and is generically not simple, and its invariants then do not vanish. With both conditions imposed the equivalence is exact — a non-zero complex two-form is simple with two *orthogonal* null legs if and only if it is null and duality-pure — and that conjunction is the row of the table in which the example lies. The word orthogonal is not decoration: the exterior product of two null legs that are not orthogonal is simple and has $I_1\ne0$, as $\vec u_t+\vec e_x$ with $\vec u_t+\vec e_y$ shows, and it is not an eigenform either.

**The Maxwell equations then hold without further work.** $dC=0$ is one pair of them; the other pair, $d\star C=0$, follows from the same computation because $\star C=\pm iC$ gives $d\star C=\pm i\,dC$. This is the sense in which Bateman's representation solves the equations by construction: the two eikonal functions carry the whole content of the field, and no equation remains to be solved.

**The pair is defined up to reparametrisation, and this is a physical freedom.** Replacing $\alpha$ by a function of $\alpha$ alone, and $\beta$ by a function of $\beta$ alone, leaves both eikonal conditions and the orthogonality intact, so that $C$ is multiplied by the product of the two derivatives. In particular a field of the form $f(\beta)\,d\alpha\wedge d\beta$ is again of Bateman form, with $\beta$ replaced by an integral of $f$; the profile of a null field along its propagation is therefore free, and only its two characteristic functions are fixed.

**Bateman's theorem is the converse**, and it is quoted here rather than proved: every real null solution of the source-free Maxwell equations is, on a domain, the real part of a $C$ of this form. The complex $C$ is duality-pure and the real field is its real part, which is why a real null field is not itself an eigenform of $\star$. The proof identifies the principal null direction of the field, takes the two characteristic functions whose gradients span the null two-plane it defines, and shows that the field is a multiple of their exterior product. It needs the spin-coefficient propagation equations, which the corpus does not carry, and its reference is given in *Further Reading*; what this article uses is only the representation and the three properties above.

## The Principal Null Direction

A null two-form is **decomposable**: it is the exterior product of two one-forms, and its contraction with either of them vanishes. For the Bateman field this is immediate. With $k_\alpha$ and $k_\beta$ the two null vectors dual to the gradients,

$$
\sum_{\jmath} C_{\imath\jmath}\,k_{\alpha,\jmath}=0,\qquad \sum_{\jmath} C_{\imath\jmath}\,k_{\beta,\jmath}=0,
$$

for every $\mu$, as one line of algebra shows: each term contains either $k_\alpha\cdot k_\alpha$, $k_\beta\cdot k_\beta$ or $k_\alpha\cdot k_\beta$, and the three vanish. The two vectors are the **legs** of $C$, and a two-form with two legs is said to be simple or decomposable.

**What the annihilator is, and what "principal" means.** The vectors annihilated by $C$ form the two-plane spanned by the two legs. For a real null field that plane carries one real null vector and one real spacelike vector orthogonal to it, and no second null direction: two real null vectors that are orthogonal in the interval are proportional, so a real two-plane of this type cannot carry two of them. Only one direction in it is null, and that direction is the **principal null direction** of the field, defined up to a scalar. The field is transverse to it: the electric and magnetic vectors span a spacelike two-plane orthogonal to it, and the contraction of the field with it vanishes. This is the object to which the Mariot–Robinson theorem applies.

**In the complex case the two legs are distinct and both are null**, and the statement is weaker: the annihilator is two-dimensional over $\mathbb{C}$, and every vector in it is null in the complexified sense, because a combination $\mu k_\alpha+\jmath k_\beta$ has norm $2\mu\jmath\,k_\alpha\cdot k_\beta=0$. No direction is therefore singled out by the algebra, and which leg is called the principal direction is a choice.

**The real part of such a field has a definite principal direction, and it is one of the legs.** Taking the real part of $C=k_\alpha\wedge k_\beta$ with $k_\beta$ real leaves the simple form $(\mathrm{Re}\,k_\alpha)\wedge k_\beta$, whose two legs are $k_\beta$ and $\mathrm{Re}\,k_\alpha$; this second leg is spacelike, because a vector orthogonal to a real null vector and not proportional to it has positive norm, so the unique null direction among the two is $k_\beta$. The exceptional case is $\mathrm{Re}\,k_\alpha$ proportional to $k_\beta$, which forces $k_\alpha$ to be a complex multiple of $k_\beta$ and hence $C$ to vanish: there the complex field is pure imaginary and its real part is zero. The example below is not of that kind: its two legs are not proportional, and the surviving real leg is the radial null vector $\vec u_t+\vec u_r$.

## The Mariot–Robinson Theorem

**Theorem** (Mariot; Robinson). Let $F$ be a non-zero null solution of the source-free Maxwell equations on a Lorentzian four-manifold. Then its principal null direction is tangent to a congruence of null curves that is geodesic and shear-free. Conversely, every geodesic shear-free null congruence is, locally, the principal direction of some null Maxwell field.

**Why it holds.** The proof is a computation in the spin-coefficient form of Maxwell's equations. In a null tetrad whose first null leg is the principal direction, three of the four Maxwell scalars vanish and only one survives; call it $Ξ_2$, the standard name. Two of the four Newman–Penrose field equations then have vanishing left-hand sides, and they read $\kappaΞ_2=0$ and $\sigmaΞ_2=0$. Since $Ξ_2\ne0$, both spin coefficients vanish: $\kappa=0$ is the statement that the congruence is geodesic, and $\sigma=0$ that it is shear-free. The remaining two equations propagate $Ξ_2$ along the two null directions, and the expansion $\rho$ enters them only as a coefficient, so the theorem constrains the congruence without fixing its expansion. The corpus's Newman–Penrose article names the twelve spin coefficients, $\kappa$ and $\sigma$ among them; it does not carry these four equations, and this article records the theorem rather than deriving it.

**The direction field, explicitly.** The principal direction is carried by a spinor, and the unit three-vector it defines is the Bloch vector of that spinor: its components are $n_{\imath}=\zeta^{\dagger}\sigma_{\imath}\zeta/(\zeta^{\dagger}\zeta)$, with $\lvert\vec n\rvert=1$. It is the same map that carries a spin-$\tfrac12$ state to the Bloch sphere in *The Majorana Representation in Biquaternionic Form*, where it is written $\vec u_x$ with the stereographic coordinate $\varkappa_{\mathrm{stg}}$. In the eikonal chart $\zeta=(1,G)$, so that $\zeta^{\dagger}\zeta=1+\lvert G\rvert^2$, the map reads

$$
\vec n=\frac{1}{1+\lvert G\rvert^2}\bigl(G+\bar G,\;-i(G-\bar G),\;1-\lvert G\rvert^2\bigr),
$$

an inverse stereographic projection from $\mathbb{CP}^1$ to $S^2$. That the congruence is geodesic is then a single vector equation, $\partial\vec n/\partial r'_t+(\vec n\cdot\vec\nabla_\Phi)\vec n=0$: the direction field is transported along itself, which is the content of the theorem above written in the corpus's real three-space. The two objects the corpus keeps apart — the direction of a null congruence and the state of a spin — are thus one map, and the difference is what is done with it: the theorem constrains the congruence, while the state articles read the same vector as a probability datum.

**Two checks and one caveat.** For the stereographic coordinate of the static example below the formula returns $\vec n=\vec u_r$ to machine precision. For the complex-displaced congruence $G=(r_x+ir_y)/(r_z+ia+\sqrt{r_x^2+r_y^2+(r_z+ia)^2})$, which does not depend on $r'_t$, the spatial part $(\vec n\cdot\vec\nabla_\Phi)\vec n$ was checked here to vanish to $2\times10^{-10}$ at random points of a time slice, and since $\vec n$ is time-independent there that is the whole of the transport equation. The caveat is a chirality one: the second chart $G=(x-iy)/(r-z)$ gives $(x,-y,-z)/r$, a half-turn about the $x$-axis, and **not** $-\vec u_r$; the antipodal direction is produced by $G\mapsto-1/\bar G$. A formula moved between the two charts without that substitution reverses the wrong components.

**The theorem is the classical counterpart of the programme's inversion, and it sets the measure of what the programme adds.** In the theorem the field is given and the congruence follows; the converse is a statement of existence, that for a given geodesic shear-free congruence there is some null field whose principal direction it is, and it selects neither the field nor the profile. The programme replaces that existence statement by a construction: the congruence is generated from a single spinor field obeying a nonlinear equation, the field is computed from it rather than chosen, and the duality-purity of the curvature is an output of the generating system rather than an input. What the programme claims is therefore not the association of a congruence with a field, which is classical and holds in the linear theory, but the rigidity of the construction and the reading of its singular loci as particles.

**What the theorem does not say.** It says nothing about fields that are not null: an electric Coulomb field has no principal null direction, and no congruence is associated with it. It says nothing about the *value* of the expansion, and so nothing about the singularity structure the programme reads as particles. And it is a local statement, about a neighbourhood in which the congruence is smooth.

## A Static Null Field

The example is the field generated by the stereographic coordinate of the sphere and the advanced null coordinate,

$$
G=\frac{x+iy}{z+r}=\tan\frac{\theta}{2}\,e^{i\theta_{\mathrm{azm}}},\qquad \beta=r'_t+r,\qquad C=dG\wedge d\beta .
$$

$G$ is the $f_{+}$ of the programme's fundamental static solution, the stereographic coordinate, written in the Cartesian form $f_{+}=(x_1+ix_2)/(r+x_3)$ there; and $\beta$ is an eikonal function with $\partial\beta\cdot\partial\beta=0$. The two gradients are

$$
dG=\digamma_{\mathrm{amp}}\,(\vec u_\theta+i\vec u_{\mathrm{azm}}),\qquad \digamma_{\mathrm{amp}}=\frac{e^{i\theta_{\mathrm{azm}}}}{2r\cos^2(\theta/2)},\qquad d\beta=\vec u_t+\vec u_r .
$$

$dG$ is null because $\vec u_\theta$ and $\vec u_{\mathrm{azm}}$ are unit spacelike and the two coefficients are $1$ and $i$; $d\beta$ is null because $\vec u_t$ and $\vec u_r$ are unit and of opposite sign in the interval; and the two are orthogonal because $dG$ has no $r'_t$ or $r$ component. The choice of the advanced rather than the retarded null coordinate is what makes the flux inward; the level sets of $r'_t+r$ are spheres contracting at the speed of light. All three conditions of Bateman's construction hold, so $C$ is closed, null and duality-pure by the preceding sections, with $\star C=+iC$ — the sign the split article calls anti-self-dual and the programme calls weakly (anti)self-dual. The components in the orthonormal spherical frame are

$$
C_{\vec u_t\vec u_r}=0,\qquad C_{\vec u_\theta\vec u_{\mathrm{azm}}}=0,\qquad C_{\vec u_t\vec u_\theta}=C_{\vec u_r\vec u_\theta}=-\digamma_{\mathrm{amp}},\qquad C_{\vec u_t\vec u_{\mathrm{azm}}}=C_{\vec u_r\vec u_{\mathrm{azm}}}=-i\digamma_{\mathrm{amp}},
$$

which is the statement that $C=-\digamma_{\mathrm{amp}}\,(\vec u_t+\vec u_r)\wedge(\vec u_\theta+i\vec u_{\mathrm{azm}})$.

**The field is transverse to the spheres.** The two components $C_{\vec u_t\vec u_r}$ and $C_{\vec u_\theta\vec u_{\mathrm{azm}}}$ vanish, so the electric and magnetic parts have no radial component, $E_r=B_r=0$, and the two vectors lie in the plane tangent to the sphere. In the complex form they are related by $\vec E=\digamma_{\mathrm{amp}}(\vec u_\theta+i\vec u_{\mathrm{azm}})$ and $\vec B=i\vec E$, so that $\vec E+i\vec B=0$: the field is the case of the table in which nullness and duality-purity coincide, and $\vec E\cdot\vec E=0$ holds as a consequence of the nullity of $dG$.

**The real field it defines is a genuine null field**, with

$$
\vec E_1=\digamma_{\mathrm{amp},R}\vec u_\theta-\digamma_{\mathrm{amp},I}\vec u_{\mathrm{azm}},\qquad \vec H_1=-\digamma_{\mathrm{amp},I}\vec u_\theta-\digamma_{\mathrm{amp},R}\vec u_{\mathrm{azm}},
$$

where $\digamma_{\mathrm{amp}}=\digamma_{\mathrm{amp},R}+i\digamma_{\mathrm{amp},I}$. Its invariants vanish, $|\vec E_1|=|\vec H_1|=|\digamma_{\mathrm{amp}}|$ and $\vec E_1\cdot\vec H_1=0$, and its principal null direction is the outward radial one: the real part of $C$ is $-(\vec u_t+\vec u_r)\wedge\vec E_1$, with $\vec E_1$ read as a covector, and is annihilated by $\vec u_t+\vec u_r$, while $\vec H_1=-\vec u_r\times\vec E_1$ exhibits the transverse triple $(\vec E_1,\vec H_1,\vec u_r)$ and so the same radial direction. The congruence is the radial one: null, geodesic, of expansion magnitude $2/r$ and with zero shear and twist.

**The energy flows inward and does not accumulate.** With $|\digamma_{\mathrm{amp}}|^2=1/(4r^2\cos^4(\theta/2))$ the Poynting vector of the real field is

$$
\vec S=\vec E_1\times\vec H_1=-\frac{1}{4r^2\cos^4(\theta/2)}\,\vec u_r,
$$

the energy density is $W=|\digamma_{\mathrm{amp}}|^2$, and $|\vec S|=cW$ pointwise — the radiative relation, satisfied by a field that does not depend on time. The sign is the one of $\beta=r'_t+r$; the choice $\beta=r'_t-r$ reverses both the sign of the flow and the direction of the principal null direction.

**The field is singular on a string, and its energy diverges.** $G$ is singular at $r=0$ and on the negative $z$-axis, which is the axis of the stereographic projection; on that half-axis $\cos^2(\theta/2)$ vanishes and all components of $C$ diverge. The energy density falls as $1/r^2$, so the energy inside a large sphere grows linearly with the radius, and near the axis it diverges faster than the transverse measure can absorb: with $\rho_{\mathrm{axs}}$ the distance from the negative half-axis, $\theta=\pi-\rho_{\mathrm{axs}}/r$ gives $\cos^2(\theta/2)\approx\rho_{\mathrm{axs}}^2/(4r^2)$, so the density behaves as $4r^2/\rho_{\mathrm{axs}}^4$, whose integral against the measure $\rho_{\mathrm{axs}}\,d\rho_{\mathrm{axs}}$ diverges at $\rho_{\mathrm{axs}}=0$. The static profile is therefore not a normalisable object, and the freedom of the profile repairs only half of that: replacing $\beta$ by an integral of a function of $\beta$ multiplies $C$ by an arbitrary function of $\beta$ and so confines the field to a chosen shell in $\beta$, which removes the growth at large $r$, but the angular factor at the string is untouched. The energy is finite only for a profile concentrated in $\beta$ and after a tube around the negative half-axis is excised; the string lies on the axis of the stereographic chart and is not produced by the null construction itself.

**The same $G$ enters a second construction.** In the programme the potential of the fundamental static solution is built from the same stereographic coordinate, $A_0=\pm1/(2r)$, with an electric field falling as $1/r^2$. The null field of this section falls as $1/r$. The two fields are not two readings of one object: they differ in what is differentiated — the coordinate itself in the programme, its gradient as one leg of a two-form here — and in the power of the falloff, $1/r^2$ against $1/r$.

## Nullness and Radiation

**A static null field exists, and it settles a question of wording.** A null field satisfies $|\vec S|=cW$ pointwise and has both invariants zero, and the corpus accordingly calls it a radiative field; but the example is **static**, has a steady and divergence-free flux, and radiates nothing. Nullness is the pointwise relation between energy density and flux, and the invariants article's statement that the field is a radiation field in every frame is a statement about frame independence, not a claim that the field is radiation.

**What the radiation field has that the example does not** is a source that changes in time. The corpus's radiation article exhibits the difference in the cleanest form: the acceleration field of a moving charge falls as $1/R$, is transverse and null, and is a zero divisor, exactly as the example is; it differs in its congruence, which is the family of retarded null directions to a moving source rather than the radial family from a fixed point. The example is not a limit of that field — a charge at rest has no acceleration field at all — but the same construction applied to a point at rest, and the profile freedom is what turns one into the other in spirit.

**What the example gives the programme.** In the programme the singular locus of the principal field is interpreted as a particle, and the congruence emanating from it is the object that carries the field. The example is the simplest instance in which that interpretation can be checked: the congruence is the radial one from the point $r=0$, the string lies on the axis of the stereographic chart, and the field is null without being radiation. Whether the string is an artefact of the chart or a property of the solution is a question this article leaves open.


## Checks

1. **The count for nullness.** $\vec E$ and $\vec B$ are six complex numbers, twelve real parameters; $I_1=I_2=0$ is two complex conditions and leaves $12-4=8$.
2. **The count for duality-purity.** $\vec E\pm i\vec B=0$ is three complex conditions and leaves $12-6=6$.
3. **The count for both.** Four complex conditions leave $12-8=4$, the row the example of the last section occupies.
4. **The counterexample.** $\vec E=(1,1,0)$, $\vec B=(1,-1,0)$: $I_1=2-2=0$, $I_2=1-1=0$, while $\vec E+i\vec B=(1+i,1-i,0)\ne0$ and $\vec E-i\vec B=(1-i,1+i,0)\ne0$.
5. **The duality-pure identity.** $\vec B=i\vec E$ gives $I_1=\vec E^2-\vec B^2=\vec E^2+\vec E^2=2\vec E^2$ and $I_2=i\vec E^2$, hence $I_1+2iI_2=2\vec E^2-2\vec E^2=0$.
6. **The other sign.** $\vec B=-i\vec E$ gives $I_1-2iI_2=0$, so either sign forces $I_1^2+4I_2^2=(I_1+2iI_2)(I_1-2iI_2)=0$.
7. **The one further condition.** $\vec E=(1,0,0)$, $\vec B=(i,0,0)$: $I_1=1+1=2$, $I_2=i$, $I_1^2+4I_2^2=4-4=0$, so the pair is duality-pure and not null.
8. **The vanishing carrier.** On the $+i$ sign $\tilde F=i(\vec E+ic\vec B)=i\vec E(1+c\,i\cdot i)=i\vec E(1-c)$, which vanishes at $\vec B=i\vec E$ in the units $c=1$.
9. **The stereographic coordinate.** $|G|=\sqrt{r_x^2+r_y^2}/(r_z+r)=r\sin\theta/(r(1+\cos\theta))=\tan\frac{\theta}{2}$.
10. **The amplitude.** $\partial_{\hat\theta}G=\tfrac12\sec^2\frac{\theta}{2}e^{i\theta_{\mathrm{azm}}}$ and $\partial_{\hat{\mathrm{azm}}}G=iG$, with $|G|/\sin\theta=\tfrac12\sec^2\frac{\theta}{2}$, give the two components $\digamma_{\mathrm{amp}}$ and $i\digamma_{\mathrm{amp}}$ of modulus $\digamma_{\mathrm{amp}}=1/(2r\cos^2\frac{\theta}{2})$, so $|dG|^2=2\digamma_{\mathrm{amp}}^2$ while the complexified norm $\digamma_{\mathrm{amp}}^2(1+i\cdot i)$ vanishes.
11. **The Poynting vector.** $\vec H_1=-\vec u_r\times\vec E_1=-\digamma_{\mathrm{amp},I}\vec u_\theta-\digamma_{\mathrm{amp},R}\vec u_{\mathrm{azm}}$, and the two cross products combine to $\vec S=\vec E_1\times\vec H_1=-(\digamma_{\mathrm{amp},R}^2+\digamma_{\mathrm{amp},I}^2)\vec u_r$.
12. **The invariants.** $|\vec E_1|^2=|\vec H_1|^2=\digamma_{\mathrm{amp},R}^2+\digamma_{\mathrm{amp},I}^2$ and $\vec E_1\cdot\vec H_1=-\digamma_{\mathrm{amp},R}\digamma_{\mathrm{amp},I}+\digamma_{\mathrm{amp},I}\digamma_{\mathrm{amp},R}=0$, so $|\vec S|=W$ with $c=1$.
13. **The components.** $C=-\digamma_{\mathrm{amp}}(\vec u_t+\vec u_r)\wedge(\vec u_\theta+i\vec u_{\mathrm{azm}})$ has $C_{\vec u_t\vec u_r}=C_{\vec u_\theta\vec u_{\mathrm{azm}}}=0$, two entries equal to $-\digamma_{\mathrm{amp}}$ and two to $-i\digamma_{\mathrm{amp}}$.
14. **The string.** $\cos^2\frac{\theta}{2}\approx\rho_{\mathrm{axs}}^2/(4r^2)$ at $\theta=\pi-\rho_{\mathrm{axs}}/r$ makes the density $\approx4r^2/\rho_{\mathrm{axs}}^4$, whose integral against $\rho_{\mathrm{axs}}\,d\rho_{\mathrm{axs}}$ diverges at $\rho_{\mathrm{axs}}=0$.

## Summary

A null field and a shear-free geodesic null congruence are two descriptions of one object in linear Maxwell theory. Bateman's representation writes a real null field as the real part of $C=d\alpha\wedge d\beta$, built from two eikonal functions that are mutually orthogonal; closure is then automatic, the eikonal conditions make $C$ null and duality-pure, and the Maxwell equations hold because $dC=0$ and $\star C$ is a constant multiple of $C$. The principal null direction annihilates the field and is unique for a real field; the Mariot–Robinson theorem states that it is tangent to a congruence that is geodesic and shear-free, and that every such congruence arises this way. In coordinates the direction is the Bloch vector of the congruence's spinor, $n_{\imath}=\zeta^{\dagger}\sigma_{\imath}\zeta/(\zeta^{\dagger}\zeta)$, which in the eikonal chart is the inverse stereographic map from $G$ to $S^2$; geodesy is the transport equation $\partial\vec n/\partial r'_t+(\vec n\cdot\vec\nabla_\Phi)\vec n=0$.

Nullness and duality-purity are different conditions. Duality-purity is $\vec E\pm i\vec B=0$ with three complex conditions, nullness has two, and neither implies the other: duality-purity forces $I_1^2+4I_2^2=0$ and nullness adds $\vec E\cdot\vec E=0$, while a null field with a spacelike second leg is not duality-pure at all. On the $+i$ sign, which is the sign of the worked example, the field strength vanishes identically and the field is carried by the real pair that the programme's relations single out.

The worked example, $C=dG\wedge d\beta$ with $G$ the stereographic coordinate and $\beta=r'_t+r$, is null, duality-pure, transverse to the spheres, radial in its congruence, inward in its flux, and static. Its energy diverges at the string and at infinity; a profile concentrated in $\beta$ removes the behaviour at infinity but not the divergence at the string. The example is the clean statement that nullness is not radiation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $C$, $C_{\imath\jmath}$ | The null two-form, $C=d\alpha\wedge d\beta$, and its components |
| $\alpha$, $\beta$ | The two eikonal functions of Bateman's representation, mutually orthogonal |
| $k_\alpha$, $k_\beta$ | The two null vectors obtained from their gradients; the legs of $C$, whose directions are its null directions |
| $Ξ_2$, $\kappa$, $\sigma$ | The one surviving Maxwell scalar in a tetrad adapted to the principal direction, and the spin coefficients of geodesy and shear |
| duality-pure | $\star C=\pm iC$, that is $\vec E\pm i\vec B=0$; not the same condition as nullness |
| $\vec E$, $\vec B$ | The electric and magnetic parts of $C$, $E_{\imath}=-C_{0k}$ and $B_{\imath}=\tfrac12\sum_{j,l}\varepsilon_{j\imath l}C_{jl}$ |
| $I_1$, $I_2$ | The invariants $\vec E\cdot\vec E-c^2\vec B\cdot\vec B$ and $\vec E\cdot\vec B$ |
| $\vec N=\vec E+ic\vec B$ | The Riemann–Silberstein vector; its vanishing of norm is nullness |
| $\star$ | The dual, $\star(\vec E,\vec B)=(c\vec B,-\vec E/c)$, $\star^2=-1$ |
| $G$ | The stereographic coordinate $(x+iy)/(z+r)=\tan(\theta/2)e^{i\theta_{\mathrm{azm}}}$ |
| $\zeta$, $\vec n$ | The spinor of the congruence and its Bloch vector $n_{\imath}=\zeta^{\dagger}\sigma_{\imath}\zeta/(\zeta^{\dagger}\zeta)$, the principal null direction |
| $\digamma_{\mathrm{amp}}$ | The coefficient $e^{i\theta_{\mathrm{azm}}}/(2r\cos^2(\theta/2))$ of $dG=\digamma_{\mathrm{amp}}(\vec u_\theta+i\vec u_{\mathrm{azm}})$ |
| $r'_t$, $x$, $y$, $z$ | The material coordinates; $r$ their spatial radius; $\theta$, $\theta_{\mathrm{azm}}$ the polar angles |
| $\vec u_t$, $\vec u_r$, $\vec u_\theta$, $\vec u_{\mathrm{azm}}$ | The orthonormal frame adapted to the spherical coordinates |
| $W$, $\vec S$ | Energy density and Poynting vector, $W=\lvert\digamma_{\mathrm{amp}}\rvert^2$ and $\vec S=-\lvert\digamma_{\mathrm{amp}}\rvert^2\vec u_r$ in the example |

## Further Reading

- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html), for the field strength, the two invariants, the Riemann–Silberstein vector and the reading of the vanishing of the norm as a zero divisor.
- [Exercise: Duality Rotation and the Riemann–Silberstein Vector](exercise-duality-rotation-and-the-riemann-silberstein-vector.html), for the duality rotation and the Lorentz transformation of the field strength.
- [The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane](the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.html), for the two halves of a complexified two-form, the projectors and the naming of the two signs.
- [The Newman–Penrose Formalism in Biquaternionic Form](the-newman-penrose-formalism-in-biquaternionic-form.html), for the null tetrad as a frame of zero divisors, for the twelve spin coefficients $\kappa$ and $\sigma$ among them, and for the principal null directions as the roots of the Petrov quartic.
- [The Differentiable Field: One Primary Equation and the Linear Sector of the Biquaternion Universe](the-differentiable-field-one-primary-equation-and-the-linear-sector.html), for the derivation route in which a differentiable function's null gradient generates the congruence, and where the theorem of this article is used as a classical link in the chain.
- [The Algebrodynamical Programme](the-algebrodynamical-programme-nonlinear-cauchy-riemann-conditions-self-quantized-charge-and-induced-causal-geometry.html), for the shear-free null congruences as the primary object, the Kerr congruence, the generating system, and the static eikonal solution $f_{+}$ that this article renames $G$.
- [Radiation from Accelerated Charges in Biquaternionic Form](radiation-from-accelerated-charges-in-biquaternionic-form.html), for the acceleration field that is null, transverse and a zero divisor, and for the retarded structure this article's static example does not have.
- H. Bateman, *The Mathematical Analysis of Electrical and Optical Wave-Motion* (Cambridge University Press, 1915; Dover reprint 1955), for the representation of a null solution of Maxwell's equations as the exterior product of two eikonal gradients.
- I. Robinson, "Null electromagnetic fields," *Journal of Mathematical Physics* **2** (1961) 290–291, and R. Penrose and W. Rindler, *Spinors and Space-Time*, Vol. 2 (Cambridge University Press, 1986), ch. 7, for the theorem that the principal null direction of a null field is geodesic and shear-free, known after Mariot and Robinson, and for its proof in the spinor calculus.
- V. V. Kassandrov, "Algebrodynamics: Shear-Free Null Congruences and New Types of Electromagnetic Fields," arXiv:2311.14027 [physics.gen-ph] (2023), the paper this article was written around: the construction of null fields from two eikonal functions, the static field built from the stereographic coordinate, its string singularity, and the reading of the singular loci as particles. The construction is Bateman's, and the article records it in that status; what the source adds to the corpus is the explicit static example and the particle reading, both of which the programme article already carries in its own terms.
- V. V. Kassandrov, "The Algebrodynamics: Primordial Light, Particles-Caustics and the Flow of Time", *Hypercomplex Numbers in Geometry and Physics* **1** (2004) 84, arXiv:hep-th/0312278, for the director vector of the congruence with its transport equation, transcribed in *The Mariot–Robinson Theorem* above, and for the stereographic chart whose mirror image the transcription there records.
