# __Null Maxwell Fields Are the Real Part of a Two-Eikonal Product: Bateman's Converse Derived Without Spin Coefficients__

----> <a href="../articles_physics_simplified/null-maxwell-fields-are-the-real-part-of-a-two-eikonal-product-batemans-converse-derived-without-spin-coefficients_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

*Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free* states Bateman's converse and quotes it. The statement is that every real null solution of the source-free Maxwell equations is, on a domain, the real part of $C=d\alpha\wedge d\beta$, with the three eikonal conditions
$$
\partial\alpha\cdot\partial\alpha=0,\qquad\partial\beta\cdot\partial\beta=0,\qquad\partial\alpha\cdot\partial\beta=0 .
$$
The companion article carried, until this article, a description of the proof it did not give — that the argument "identifies the principal null direction of the field, takes the two characteristic functions whose gradients span the null two-plane it defines, and shows that the field is a multiple of their exterior product", and that "it needs the four complex Newman–Penrose Maxwell equations". The description is the reason the theorem looked expensive; it names a route that is not the shortest one, and one clause of it is not true of the real field at all. The representation has stood on an imported theorem, and the corpus's two central null-field articles have both leaned on it.

This article derives it. Nothing below uses a null tetrad, a spin coefficient, a Newman–Penrose equation, a characteristic surface or a principal null direction. The proof is one theorem of Frobenius applied to one two-plane, and the two-plane is the annihilator of the field. The three eikonal conditions do not enter as hypotheses at all: they come out as conclusions, because the normal form produces two closed one-forms that are null and orthogonal, and that is precisely what the three conditions say.

**The result is stronger than the theorem as usually quoted, in four respects.** It is an equivalence and not an implication: since $d(d\alpha\wedge d\beta)=0$ identically, a null field carries the Bateman representation if and only if it solves the Maxwell equations. It produces a normal form for the real field as well, in which the two closed one-forms are real and the second is spacelike — a statement the corpus does not carry, and the precise form of its repeated remark that a real null field is not an eigenform of $\star$. It explains why exactly one of the two Bateman legs can be real, and when: a real leg exists if and only if the principal null direction has zero twist. And it demotes the three conditions from data to bookkeeping, so that the "pair of eikonal functions" stops being an ansatz with three equations to solve and becomes the field equations, read on the field's own two-plane.

**The theorem is not new, and the article does not pretend otherwise.** A simple closed $p$-form is locally $f\,du_1\wedge\cdots\wedge du_p$; this is the classical normal form, and the case $p=2$ is the whole content here. What is new relative to the corpus is narrower and worth stating plainly: the load-bearing representation is proved rather than quoted, the proof needs none of the machinery the companion article assumed, and the three conditions turn out to be consequences. A reader who wants a new theorem of differential geometry will not find one; a reader who wants the corpus's null-field chain to stand on its own will.

**What the derivation costs.** Two hypotheses that the quoted form hides. The domain must be small enough for Frobenius — the statement is local, and the twisting families the programme uses have no global chart of this kind. And the source-free condition must be the full pair, $dF=0$ and $d\star F=0$; for the real field both are needed, since the complex form $F+i\star F$ is closed only when both hold. In the complex formulation the single condition $dC=0$ carries both pairs, because $\star C=\pm iC$ converts one into the other. That asymmetry is the reason the complex statement is the natural one and the real statement a corollary.

The conventions are those of the companion article, and they are repeated where they enter. The metric is $-\delta r_t^{\prime2}+\delta r_x^2+\delta r_y^2+\delta r_z^2$, the Hodge dual is $\star(\vec E,\vec B)=(\vec B,-\vec E)$ with $\star^2=-1$, the electric and magnetic parts of a two-form $C$ are $E_{\imath}=-C_{0k}$ and $B_{\imath}=\tfrac12\sum_{j,l}\varepsilon_{j\imath l}C_{jl}$ with $\varepsilon_{123}=+1$ and $\varepsilon_{0123}=-1$, the invariants are $I_1=\vec E\cdot\vec E-\vec B\cdot\vec B$ and $I_2=\vec E\cdot\vec B$, and the Riemann–Silberstein vector is $\vec N=\vec E+i\vec B$. A field is **null** when $I_1=I_2=0$, **duality-pure** when $\star C=\pm iC$, and **simple** when $C$ is the exterior product of two one-forms. The contraction of two two-forms is written $C\cdot D=\tfrac12 C_{\imath\jmath}D_{\imath\jmath}$, with indices raised by the metric; on complex forms this is the bilinear contraction and not the sesquilinear one, and the null condition uses it in that sense.

## The Statements

Three statements, one proof each, and one criterion. They are set out first so that the reader can see what is being established before the argument.

**Theorem A, complex form.** Let $C$ be a non-zero holomorphic two-form on a domain in $\mathbb{C}^4$ with the complexified metric, holomorphic $\star$, and suppose

$$
\star C=\pm iC,\qquad C\cdot C=0,\qquad dC=0 .
$$

Then on a neighbourhood of every point there are holomorphic functions $\alpha$, $\beta$ and a function $f(\alpha,\beta)$ with
$$
C=f(\alpha,\beta)\,d\alpha\wedge d\beta,\qquad (d\alpha)^2=(d\beta)^2=d\alpha\cdot d\beta=0 .
$$

**Corollary, Bateman's converse.** Let $F$ be a real two-form of class $C^2$ on a domain in spacetime with
$$
I_1=I_2=0,\qquad dF=0,\qquad d\star F=0 .
$$
Then, on a neighbourhood of every point where $F\ne0$, there are complex functions $\alpha$, $\beta$ with the three eikonal conditions and $F=\mathrm{Re}\,(d\alpha\wedge d\beta)$.

**Theorem B, real form.** Let $F$ be a real non-zero two-form of class $C^2$ with $I_1=I_2=0$, $dF=0$ and $d\star F=0$. Then on a neighbourhood of every point there are real functions $u$, $v$, both closed, with
$$
F=f(u,v)\,du\wedge dv,
$$
the two-plane $\mathrm{span}\{du,dv\}$ degenerate — it carries exactly one null direction, and no more.

**Corollary B′, and the criterion.** With the same hypotheses, the following are equivalent: (i) $F$ admits a representation $F=\mathrm{Re}\,(d\alpha\wedge d\beta)$ in which one of $\alpha,\beta$ is real; (ii) the principal null direction of $F$ has zero twist. When they hold, $F=f\,du\wedge dv$ with $du$ real null, $dv$ real spacelike, $du\cdot dv=0$, both closed.

The complex statement carries no twist hypothesis, and the reason is the whole content of §*Why One Leg Must Be Complex*: the complex normal form's two-plane is totally null, so every basis of it consists of null one-forms and no choice has to be made; the real normal form's two-plane is only degenerate, one null direction among a continuum of spacelike ones, and asking that direction to be a coordinate differential is asking for zero twist.

## Simplicity From Nullness

The first step is algebraic and takes two lines. It is the step the companion article states as a fact — "a null two-form is decomposable" — and it deserves the lines, because the two conditions that make it true are different for a real and for a complex form.

**The real case.** For a real two-form $F$ with electric and magnetic parts $\vec E$, $\vec B$, the two scalar contractions are
$$
F\wedge F=0\iff I_2=0,\qquad F\wedge\star F=0\iff I_1=0,
$$
the two four-forms being multiples of $I_2$ and of $I_1$ times the volume, with constants fixed by $\varepsilon_{0123}=-1$ and by the normalisation of $\mathrm{vol}$, which cancel in everything below. A four-dimensional two-form satisfies $F\wedge F=0$ exactly when its rank is at most two, that is, exactly when it is simple. So for a real form
$$
F\ \text{is simple}\iff I_2=0,\qquad F\ \text{is simple and null}\iff F\wedge F=F\wedge\star F=0 .
$$
Nullness of a real form is therefore *simple plus one more condition*, and the more is $I_1=0$. The companion article's decomposability paragraph is the $I_2=0$ half, and it is correct as far as it goes: the real null field of the worked example is simple, of rank two, and its kernel is the degenerate two-plane that carries its one null direction.

**The complex case is not the same statement, and this is where the algebra is easiest to get wrong.** For a complex form neither contraction vanishes automatically, and simplicity is controlled by $C\cdot\star C$, not by $C\cdot C$: a form can be null ($C\cdot C=0$) and not simple, and the companion article's independence table records exactly that. What rescues the null field is duality-purity, which ties the two contractions together. If $\star C=\pm iC$ then
$$
C\wedge C\ \propto\ (C\cdot\star C)\,\mathrm{vol}\ =\ \pm i\,(C\cdot C)\,\mathrm{vol},
$$
so a duality-pure form is null if and only if it is simple — one condition instead of two. That is the clean form of the companion's table row "null and duality-pure $\iff$ simple with two orthogonal null legs", read in the direction the proof needs.

**The bridge from the real field to the complex one.** Define
$$
G=F+i\star F .
$$
A direct computation gives $\vec E_G=\vec E+i\vec B$ and $\vec B_G=\vec B-i\vec E=-i(\vec E+i\vec B)$, so that
$$
\star G=-iG,\qquad \vec N_G=\vec E_G+i\vec B_G=2\vec N,\qquad G\cdot G=2\,(I_1+2iI_2).
$$
Three consequences follow at once. $G$ is duality-pure, with the sign $\star G=-iG$, for *every* real $F$ — duality-purity of the complexification is not a condition but an identity. $G$ is null exactly when $F$ is null, since $G\cdot G=0\iff I_1=I_2=0$. And therefore, by the preceding paragraph, **the complexification of a real null field is simple**. Its two legs are null and orthogonal, and $F$ is the real part of a simple form.

This is the fact the companion article asserts without proof when it says that "the complex $C$ is duality-pure and the real field is its real part, which is why a real null field is not itself an eigenform of $\star$". The real field is not an eigenform because it is real; its complexification is one, and it is the complexification that is simple. Two lines, and the whole apparatus of principal null directions is not needed to reach them.

## The Annihilator and the Two Legs

Let $C=\theta\wedge\psi$ be simple, with $\theta$ and $\psi$ one-forms. The vectors annihilated by $C$ are those on which both vanish, so
$$
\ker C=\mathrm{span}\{\theta^{\sharp},\psi^{\sharp}\}\qquad(\text{raising by the metric}),
$$
of dimension two, and the image of $C$ as a map from vectors to covectors is the annihilator of $\ker C$, which for a simple form is spanned by $\theta$ and $\psi$ again. The two planes are metric duals of each other, so a statement about one is a statement about the other, and that rigidity is what the construction uses.

**For the complex form both legs are null and orthogonal.** $C\cdot C=0$ for $C=\theta\wedge\psi$ reads $(\theta\cdot\psi)^2-\theta^2\psi^2=0$; combined with duality-purity — which is what forces the two legs to be null rather than one null and one spacelike — it gives $\theta^2=\psi^2=\theta\cdot\psi=0$. The kernel is then *totally null*: every vector in it is null, and any two are orthogonal. The degeneracy is total, and the two-plane has no distinguished direction; which leg is called the principal one is a choice of basis, exactly as the companion article says of the complex case.

**For the real field the plane is degenerate and not totally null.** $\ker F$ contains one real null vector $k$ and one real spacelike vector $s$ orthogonal to it, and no second null direction. The reason is one line of signature: for a null $k$ the quotient $k^\perp/\mathbb{R}k$ is positive definite, so any real vector orthogonal to $k$ and not proportional to it is spacelike. Two real null vectors that are orthogonal are therefore proportional, and a real totally null two-plane does not exist in signature $(1,3)$ at all.

**The two planes, computed from the components.** The distinction is sharp enough to check without knowing the pair. Taking the field of the companion article's worked example — the stereographic coordinate $G=(x+iy)/(z+r)$ and $\beta=r'_t+r$, with $C=dG\wedge d\beta$ — and computing $\ker C$ by a singular-value decomposition at forty random points in the domain $r>0$, $z+r>0$, the Gram matrix of the complex kernel vanishes to $1.4\times10^{-15}$ and $C$ annihilates its basis to $2.4\times10^{-15}$. For the real part, the Gram matrix of $\ker F$ has one eigenvalue at most $7\times10^{-16}$ and the other exactly $1.00$: one null direction and one spacelike direction, as the signature argument requires. Neither computation uses $dG$, $d\beta$ or any known eikonal; both take the field's components as input, which is the point.

## Closure Makes the Legs Gradients

Everything so far is algebraic and holds pointwise. The one analytic input is the following lemma, and it is where the Maxwell equations enter.

**Lemma.** If $dC=0$ then $\ker C$ is integrable.

*Proof.* Let $X$, $Y$ be sections of $\ker C$, so that $i_XC=i_YC=0$. Cartan's identity gives $i_{[X,Y]}C=L_Xi_YC-i_YL_XC$, and $L_XC=i_XdC+d\,i_XC=0$ because both terms vanish. Hence $i_{[X,Y]}C=0$ and $[X,Y]$ is again a section. $\square$

The lemma uses the closure exactly once, and closure is the Maxwell equation. Nothing else in the proof is analytic.

**The normal form.** By the lemma and the Frobenius theorem there are coordinates $(u,v,p,q)$ on a neighbourhood with $\ker C=\mathrm{span}\{\partial_p,\partial_q\}$. A two-form annihilating both $\partial_p$ and $\partial_q$ has no $dp$ or $dq$ in it, so
$$
C=f\,du\wedge dv
$$
for a function $f\ne0$; and $dC=0$ then forces $df\wedge du\wedge dv=0$, that is, $\partial_pf=\partial_qf=0$, so $f=f(u,v)$. The covectors $du$, $dv$ are closed, being coordinate differentials, and they span the image of $C$, which is the annihilator of $\ker C$. In the complex case that image is totally null, so $du$ and $dv$ are null and orthogonal without any further condition — every covector in a totally null plane is. Setting
$$
\alpha=\int^{u}f(u',v)\,du' ,\qquad \beta=v ,
$$
gives $d\alpha=f\,du+\big(\partial_v\!\int f\,du\big)dv$, a combination of $du$ and $dv$ and therefore null, and $d\alpha\wedge d\beta=f\,du\wedge dv=C$. The three eikonal conditions hold for $\alpha$ and $\beta$ because both gradients lie in the totally null plane, and Theorem A is proved.

Two remarks on what the proof did not use. It did not use the principal null direction, the spinor of the congruence, or any characteristic surface; the description the companion article carried was of a different route, and the route is not needed. And it did not use the eikonal conditions as hypotheses: they arrive at the end, as the statement that the two closed one-forms of a totally null plane are null and orthogonal. The conditions are consequences.

**The real version, and the one place it is weaker.** With the same lemma applied to the real kernel, the same coordinates give $F=f\,du\wedge dv$ with $du$, $dv$ closed and spanning a degenerate two-plane. What does not follow is that either of them is null: a degenerate two-plane has a one-dimensional radical, and a basis of the plane need not contain it. Theorem B is exactly this statement, and the next section states when the radical can be made a coordinate differential.

## The Real Normal Form

Theorem B is worth having because it is the real field's own normal form and the corpus does not carry it. It says that a real null solution of the source-free equations is locally a product of two closed one-forms whose two-plane is degenerate — a "lightlike" pair, in the language of foliations — and it makes no use of complexification.

**Why the second leg cannot be null.** Suppose both legs were real and null. They are orthogonal, being a basis of the plane whose Gram matrix is degenerate, and two real orthogonal null covectors are proportional; so $F=0$. A non-zero real null field therefore has *at most one* real null leg, and the second closed one-form of its normal form is not null. It is spacelike: the plane's Gram matrix is $\mathrm{diag}(0,\lambda)$ in a basis with one null member, and $\lambda>0$ because the null direction is unique and the quotient by it is positive definite.

Measured on the worked example, this is the content of the companion's sentence that "the real part of $C$ is written $-(\vec u_t+\vec u_r)\wedge\vec E_1$ with $\vec E_1$ read as a covector". The null leg is $\vec u_t+\vec u_r$; the second leg is spacelike; and the pair of *closed* one-forms guaranteed by Theorem B is not the same pair as $(\vec u_t+\vec u_r,\vec E_1)$, because $\vec E_1$ is not closed. That the closed pair exists is Frobenius's statement; that it is not the geometric pair is why the normal form is stated in coordinates and not in the field's own frame.

**Twist, and the criterion.** The radical of the image is spanned by $k^\flat$, the metric dual of the principal null direction $k$. A basis of the plane contains a null member that is also closed exactly when $k^\flat$ is proportional to a closed one-form, and for a null $k$ that is the condition $k\wedge dk=0$ — zero twist, the vanishing of the third optical scalar. This gives the criterion of the introduction in one line, and it explains the example: the radial congruence has zero twist, $d\beta=d r'_t+dr$ is a real null closed one-form, and the representation has one real leg. A null field whose principal direction twists has none, and both its legs are complex.

So the split is not a defect of the construction but a property of the field: **either exactly one leg is real, and the rays do not twist, or neither is, and they do.** The two-legs-real case is impossible unless the field vanishes. The corpus's worked example sits on the twist-free side; the twisting side is not exhibited anywhere in the corpus, and exhibiting it — a null solution whose principal direction is a twisting shear-free congruence, with its two complex eikonals written out — would be the natural completion of this section. The optical scalars are carried out for the twist-free case in *The Optical Scalars of the Radial Null Congruence*, and in general tetrad form in *The Newman–Penrose Formalism in Biquaternionic Form*.

## Why One Leg Must Be Complex

The companion article's caution about the real two-plane is the reason for the complexification, and the proof makes the reason exact. Three statements, in increasing order of strength.

**A real totally null two-plane does not exist.** For a null $k$, $k^\perp/\mathbb{R}k$ is positive definite of dimension two, so a real two-plane containing $k$ and contained in $k^\perp$ is spanned by $k$ and a spacelike $s$, and is degenerate but not null. A real pair of eikonal functions would need $\theta^2=\psi^2=\theta\cdot\psi=0$ with both real, which forces proportionality and hence $C=0$.

**Complexification is what buys the second null leg, and the price is exactly one condition.** Over $\mathbb{C}$ the totally null planes exist — the $\alpha$-planes — and the legs may both be null. The price is that the field must be complexified, and after complexification the field is no longer real, which is why the theorem is stated for $C$ and the corollary takes the real part. There is no way to have both legs real and both null; there is a way to have one real and one complex, and that is the twist-free case of the preceding section.

**The totally null plane is complex, and the description the companion article carried should be read that way.** It said that the proof "takes the two characteristic functions whose gradients span the null two-plane it defines". For a real field there is no null two-plane — there is a degenerate one. The null two-plane is the annihilator of $G=F+i\star F$, a complex plane in the complexified tangent space, and the two characteristic functions are its two closed one-forms. Read in that way the sentence is correct and is a one-line summary of Theorem A; read as a statement about the real field it is not. The correction is small and it removes the apparent need for the Newman–Penrose equations: nothing in the proof looks at the real field's characteristic surfaces, because the real field has none of the required kind.

## The Three Conditions Are the Field Equations

The equivalence is worth stating as a theorem of its own, because it changes what the representation is.

**Proposition.** For a null two-form $C$ that is duality-pure — in particular for the complexification $F+i\star F$ of a real null field — the following are equivalent: (a) $dC=0$; (b) $C=f(\alpha,\beta)\,d\alpha\wedge d\beta$ with the three eikonal conditions; (c) $C$ is the exterior product of two closed null one-forms.

That (b) $\Rightarrow$ (a) is $d$ of a wedge of gradients; that (a) $\Rightarrow$ (b) is Theorem A; and (c) is the content of (b) with the profile absorbed. So for a null field, **the Bateman representation is not an ansatz with three conditions to be solved — it is the Maxwell equations rewritten.** The companion article's presentation, in which a pair satisfying three conditions is exhibited and the three properties of $C$ are then checked, is the forward direction only, and the three conditions read as a strong restriction on the pair. They are not a restriction on the field: every null solution has such a pair, and the pair is the field's own two-plane.

**Uniqueness, and the size of the freedom.** The totally null plane is determined by $C$; any basis of it gives a pair, and a change of basis multiplies the wedge by the determinant, which is absorbed into the profile. So the pair is unique up to $\mathrm{GL}(2,\mathbb{C})$ acting on the plane, and the field is unique up to the profile. The profile itself is exhausted by $f(\alpha,\beta)$: absorbing it into $\alpha$ by $\alpha\mapsto\int f\,d\alpha$ returns $f=1$, which is why the classical form $d\alpha\wedge d\beta$ loses nothing.

This refines what the corpus already records. *The Profile Freedom of a Null Field* states two freedoms — separate reparametrisation $\alpha\mapsto\phi(\alpha)$, $\beta\mapsto\psi(\beta)$, and a profile $f(\beta)$ multiplying a fixed wedge. Both are subgroups of the one freedom found here: the reparametrisations are the diagonal torus of $\mathrm{GL}(2,\mathbb{C})$, and $f(\beta)$ is the case of a profile independent of $\alpha$. The general freedom is the full $\mathrm{GL}(2,\mathbb{C})$ together with $f(\alpha,\beta)$, and the corpus's two statements are its two coordinate slices. The off-diagonal part is the piece the corpus's account does not have: it changes the pair without changing the field, which is why no measurement can distinguish two pairs related by it.

## Checks

Each check is exact unless a number is given, in which case the number is the measured residual and the arithmetic is double precision.

1. **Plane wave, exact.** $\alpha=x-r'_t$, $\beta=y+iz$. The gradients are null and orthogonal, $C=d\alpha\wedge d\beta$ has $\vec E=(0,1,i)$, $\vec B=(0,-i,1)$, the invariants vanish identically, and $\star C=-iC$. The real part is $\vec E=(0,1,0)$, $\vec B=(0,0,1)$: null, closed, and of rank two, so it is simple — the case in which real simplicity and real nullness coincide.

2. **The worked example, exact up to rounding.** $C=dG\wedge d\beta$ with $G=(x+iy)/(z+r)$ and $\beta=r'_t+r$. At 200 random points in $r>0$, $z+r>0$: $\max|I_1|=4.7\times10^{-15}$, $\max|I_2|=3.9\times10^{-15}$, $\max|C\wedge C|=4.0\times10^{-15}$, and $\max|\star C-iC|=1.3\times10^{-14}$ — the $+i$ sign, as the companion article states. The two legs annihilate $C$ to $1.3\times10^{-13}$. The real part has both invariants and $F\wedge F$ at the $10^{-15}$ level.

3. **A non-trivial profile, exact.** With $\alpha=r'_t+z$, $\beta=x+iy$ and $f=\alpha^2\beta+3\alpha\beta^2+1$, the form $C=f\,d\alpha\wedge d\beta$ is closed, null and duality-pure, and $C\wedge C=0$, identically. So the class is not empty away from $f=1$, and the profile really is free at this level.

4. **The Frobenius step, from the components.** For the worked example the annihilator is computed by singular-value decomposition at sixty random points and two smooth sections $X_1=Pv_1$, $X_2=Pv_2$ are formed from the orthogonal projector $P$ onto it, with $v_1,v_2$ fixed. The bracket $[X_1,X_2]$ is computed by central differences with step $10^{-5}$ and projected off the plane. The relative residual has median $3.4\times10^{-11}$ and maximum $3.2\times10^{-10}$, at the discretisation floor. For a field that is null pointwise but does not solve Maxwell — $\vec E=a\vec n_1$, $\vec B=a\vec n_2$ with $\vec n_1$, $\vec n_2$ orthonormal and varying, and $a$ a scalar — the invariants vanish to $6.7\times10^{-16}$ but the same residual is between $0.19$ and $0.61$. Nullness gives simplicity and no normal form; the closure is doing the work, and the check separates the two.

5. **The two kernels.** For the complex form the Gram matrix of $\ker C$ vanishes to $1.4\times10^{-15}$ over forty points; for the real part the Gram matrix of $\ker F$ has one eigenvalue below $7\times10^{-16}$ and one at $1.00$. Total degeneracy in one case, one null direction in the other, as §*The Annihilator and the Two Legs* requires.

## What the Theorem Does Not Give

**It does not globalise.** Frobenius is local: the coordinates exist on a neighbourhood, and the neighbourhood is where the leaf space is a manifold. The programme's twisting families have no such chart globally, and the local statement is all that is claimed. A global version would need the two-plane field to be a fibration and the domain to be simply connected, and would say nothing about the twisting case, where the real normal form does not exist at all.

**It does not decide the twist of the real principal direction, and the Mariot–Robinson theorem is independent of it.** Mariot–Robinson states that the principal direction of a null field is geodesic and shear-free, and that is a statement about the optical scalars of a real direction. This article states that the field is a product of two closed null one-forms, and that is a statement about the normal form. Neither implies the other: the geodesy is a transport equation for the direction, and the normal form is an existence statement for the eikonals, which holds whether or not the direction twists — a twisting field still has its two complex eikonals, and it is the reality of a leg, not the existence of the pair, that the twist removes. The two are the two halves of the title of the companion article, and they are proved separately, in *The Mariot–Robinson Theorem in Spin-Coefficient Form* and here.

**It says nothing about the profile's dynamics or the singular locus.** The profile is free at this level; what constrains it is either the programme's nonlinear system or a source, and neither is in the hypothesis. The singularity structure of the worked example — the string, the pole, the divergence — is not visible in a normal form.

**It does not extend to non-null fields.** For a non-null field the two-plane of the complexification is not totally null, the annihilator is not of the required dimension, and the representation fails. The constant field of the companion article's table is the smallest counterexample, and the failure is structural: a non-null form has no pair of null legs, so there is nothing for the normal form to normalise.

## Summary

Bateman's converse is a normal-form theorem. For a real null field the complexification $G=F+i\star F$ is duality-pure with $\star G=-iG$ and null exactly when $F$ is, so it is simple, and its two legs are null and orthogonal. The annihilator of a simple form is two-dimensional, and $dG=0$ makes it integrable by one application of Cartan's identity; Frobenius then gives coordinates in which $G=f(u,v)\,du\wedge dv$ with $du$, $dv$ spanning a totally null plane, and $\alpha=\int f\,du$, $\beta=v$ are the two eikonals. The three eikonal conditions arrive at the end, as the statement that the two closed one-forms of a totally null plane are null and orthogonal, and the representation is therefore equivalent to the Maxwell equations rather than an ansatz for them.

The real field has a normal form of its own, in which the two closed one-forms are real and the plane is only degenerate: one null direction, one spacelike. Two real null legs are impossible, since real orthogonal null covectors are proportional; exactly one real leg exists if and only if the principal direction has zero twist, which is the case of the worked example, and none exists if it twists. The corpus's remark that a real null field is not an eigenform of $\star$ is the real form of the same statement, and its description of the proof as needing the Newman–Penrose equations is not: the proof needs Frobenius.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $C$, $F$ | The complex null two-form and the real null two-form, $F=\mathrm{Re}\,C$ |
| $G=F+i\star F$ | The duality-pure complexification of a real form, $\star G=-iG$ |
| $\alpha$, $\beta$ | The two eikonal functions, $(d\alpha)^2=(d\beta)^2=d\alpha\cdot d\beta=0$ |
| $u$, $v$ | The two real closed one-forms of the real normal form, $F=f\,du\wedge dv$ |
| $f(\alpha,\beta)$ | The profile; absorbed into $\alpha$ by $\alpha\mapsto\int f\,d\alpha$ |
| $\theta$, $\psi$ | The two legs of a simple form, $C=\theta\wedge\psi$ |
| $\ker C$ | The two-dimensional annihilator, spanned by the raised legs |
| $k$, $s$ | The null and the spacelike leg of a real null field; $k$ is the principal null direction |
| $k\wedge dk$ | The twist of the principal direction; zero exactly when a real eikonal leg exists |
| $I_1$, $I_2$ | $\vec E\cdot\vec E-\vec B\cdot\vec B$ and $\vec E\cdot\vec B$; nullness is $I_1=I_2=0$ |
| $\vec N=\vec E+i\vec B$ | The Riemann–Silberstein vector; $\vec N_G=2\vec N$ |
| $\star$ | The dual, $\star(\vec E,\vec B)=(\vec B,-\vec E)$, $\star^2=-1$ |
| $\mathrm{GL}(2,\mathbb{C})$ | The freedom of the pair: a change of basis of the totally null plane |

## Further Reading

- [Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free](null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html), for the statement this article proves, the worked static example, the invariants and the duality-purity table.
- [The Mariot–Robinson Theorem in Spin-Coefficient Form: The Four Maxwell Equations, and the Two That Force Geodesy and Shear-Freeness](the-mariot-robinson-theorem-in-spin-coefficient-form-the-four-maxwell-equations-and-the-two-that-force-geodesy-and-shear-freeness.html), for the other half of the title, derived in the tetrad and independent of the normal form.
- [The Profile Freedom of a Null Field: One Function of One Characteristic, and the Three Conditions It Leaves Intact](the-profile-freedom-of-a-null-field-one-function-of-one-characteristic-and-the-three-conditions-it-leaves-intact.html), for the two freedoms this article embeds in $\mathrm{GL}(2,\mathbb{C})$ and the profile $f(\alpha,\beta)$.
- [The Particular Null Direction: One Declared Axis, Its Idempotent and the Light Ray It Names](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html), for the declared direction as a null ray and the two rays the projectors name.
- [The Optical Scalars of the Radial Null Congruence: Zero Shear, Zero Twist, and the Expansion That Follows the Ray](the-optical-scalars-of-the-radial-null-congruence-zero-shear-zero-twist-and-the-expansion-that-follows-the-ray.html), for the twist whose vanishing is the criterion of §*The Real Normal Form*.
- [The Newman–Penrose Formalism in Biquaternionic Form](the-newman-penrose-formalism-in-biquaternionic-form.html), for the null tetrad and the spin coefficients the proof does not use, and for the principal null directions as roots of the algebraic classification.
- [The Null Congruences Generated by a Complex Eikonal and the Fields They Carry](the-null-congruences-generated-by-a-complex-eikonal-and-the-fields-they-carry.html), for the two-surface picture in which a congruence is a surface in projective space and a point is a line.
- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html), for the invariants, the Riemann–Silberstein vector and the reading of nullness as a zero divisor.
- [The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane](the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.html), for the projectors and the naming of the two duality signs.
