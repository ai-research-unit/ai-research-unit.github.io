# __The Particular Case With No Force: $g_{4}\to0$ Above VR, Fifteen Constants to Fourteen and No Proca Equation (simplified)__

----> <a href="../articles_physics/the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Set the one constant that sits inside rows to zero and the display collapses from eleven rows to four terms — fifteen copies of one free abelian connection, sixteen copies of one free Weyl field, the scalar matrix with its six constants, and one Yukawa coupling with eight:

$$
g_4\to0:\qquad 11\ \text{rows}\to4\ \text{terms},\qquad 7\ \text{types}\to2,\qquad 15\to14,\qquad \text{one free connection}\times15\ \text{and one free Weyl field}\times16,
$$

five of seven interaction types vanishing, and the two that remain being the only two the covariant derivative never fed.

## The Load-Bearing Ideas

### 1. The case is one substitution

$$
F_{a,\imath\jmath}\longrightarrow\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath},\qquad D_{\imath}\longrightarrow\partial_{\imath},
$$

and the expression collapses, since nothing then distinguishes the fifteen connections from one another or the sixteen Weyl fields:

$$
\mathcal{L}_{g_4=0}=15\,\mathcal{L}_{\mathrm{conn}}+16\,\mathcal{L}_{\mathrm{Weyl}}+\mathcal{L}_{\Xi}+\mathcal{L}_{Y}+15\,\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\theta_4},
$$

the first four terms being the eleven rows and the last two auxiliary and outside them — the split being the census's own and not a convenience, with $\mathcal{L}_{\mathrm{gf}}=-\frac{1}{2\zeta}(\partial\!\cdot\!A)^2$ the one-prototype fixing density and $\mathcal{L}_{\theta_4}$ the sum over the fifteen. The ghost pair is not in the box at all: it is auxiliary, and its determinant stops depending on the fields.

### 2. What simplifies, and the one thing that does not

Every commutator is gone — the curvature has none, the scalar derivative has none, the Yukawa rows never had one — so the action is written with ordinary derivatives throughout, the largest algebraic simplification available without changing the field list. No elementary vertex carries momentum: the only interactions left are the scalar quartic and the Yukawa coupling, both written without a derivative; the qualification matters, and it is the one place where integrating out changes the answer — $\det M(\Xi)$ generates momentum-dependent effective vertices for $\Xi$, so the statement is about the vertices of the Lagrangian and not of the effective action, and momentum enters only through propagators. The parameter content concentrates: six constants in $\mathcal{L}_{\Xi}$ and eight in $\mathcal{L}_{Y}$, none in $\mathcal{L}_{\mathrm{conn}}$ and none in $\mathcal{L}_{\mathrm{Weyl}}$, so thirty-one of the thirty-two fields are copies of two free prototypes and the scalar matrix is the only object that is not a copy and the only one carrying a number.

The connection sector factorises and the fermions integrate out exactly:

$$
Z=\Bigl[Z_{\mathrm{conn}}\Bigr]^{15}\int\!\mathcal{D}\Xi\;e^{\,i\!\int\mathcal{L}_{\Xi}}\;\det M(\Xi),\qquad M(\Xi)=\Bigl[i\partial\!\!\!/+y\,\Xi_0+y'(\operatorname{tr}\Xi)\Bigr].
$$

What factorises is the connection sector and the free part of the fermion sector; what does not is the Yukawa coupling, since $\mathcal{L}_{Y}$ still couples the Weyl fields bilinearly to $\Xi$, so the determinant is field-dependent and the scalar integral is not the scalar sector's own. The collapse buys this and no more: no ghost loops (the ghosts are free and their determinant constant), no gauge-fixing dependence (no amplitude depends on $\zeta$), no running of a gauge coupling (there is none to run), only the trivial abelian Ward identities on the free connections and no non-trivial matter-current identity, and Yukawa vertices present as the whole of the remaining dynamics. So the honest statement is a factorisation of the gauge sector and an exactness of the fermion determinant, not a reduction of the S-matrix to the scalar sector's. And the row count of the ledger does not fall, because $g_4$ is the only one of the fifteen constants that multiplies a piece inside a row instead of being a row's coefficient: rows $1$, $2$ and $3$ have coefficient $1$ each, so the case cannot delete them but does collapse them from three written rows to two multiplicities.

### 3. A point and not a ray

A ray is needed when two constants are tied, so that moving one drags another, and above VR nothing is tied to $g_4$: the two masses $\mu_{\Xi}$ and $\mu_s$ are independent dimension-two parameters, the four quartics and the eight Yukawa numbers are dimensionless and independent, and no mass in the expression is built from the coupling — there is no $v$ above VR, the vacuum being $\Xi=0$. So one sets $g_4=0$ and stops, and every mass and potential coefficient is where it was. Where a mass is built from a coupling the same move is a ray: if $m=gv$ holds, $g\to0$ at fixed $v$ sends the mass to zero and holding it requires moving $v$ in step — and above VR the identity $m=gv$ has no instance, so the move is a point, reached in one step rather than along a path.

### 4. What the value does to the algebra

Setting $g_4=0$ does not gauge the group away; it changes the algebra the connections obey: the structure constants leave the curvature, so the fifteen connections obey fifteen independent abelian algebras, their gauge transformations commute, and $[A_{a,\imath},A_{b,\jmath}]$ no longer appears in any row. The fifteen connections carry a local $[\mathrm{U}(1)]^{15}$, one abelian redundancy per generator, because the curvature is $\mathrm{d}A$ and each $A_a\to A_a+\partial\alpha_a$ leaves it fixed; the sixteen Weyl fields and the scalar matrix carry global $\mathrm{SU}(4)$ only, because $D_{\imath}=\partial_{\imath}$ and a local rotation is not compensated. So the local symmetry lives entirely in the connection sector and acts on the connections and nothing else, while matter retains the global $\mathrm{SU}(4)$ that keeps the case a case of the same expression — the fields still carry the quartet index, the Yukawa rows still contract it and relate one line to another, and rows $4$–$9$ are still the four invariants of a $4\times4$ matrix. The case has more gauge redundancy in one sense and less in another: fifteen commuting local phase rotations instead of one non-abelian local group, and no local action on matter at all — wider and weaker at once.

### 5. The five types that die and the two that survive

The coupling reaches five of the seven — $AAA$, $AAAA$, $\bar\xi A\xi$, $A\Xi\Xi$ and $AA\Xi\Xi$, all fed through the covariant derivative — and both die; $\Xi\Xi\Xi\Xi$ and $\bar\xi\xi\Xi$ survive, being written with no derivative and having never carried $g_4$. So the case is force-free and not free: the force in this corpus is the connection acting on a current, and removing $g_4$ removes the force while leaving the scalar self-coupling and the Yukawa coupling — the scalar matrix still interacts with itself and still masses the fermions once it has a background value. And the connection does not merely decouple from matter; it loses its own self-interaction: at $g_4=0$ the fifteen connections are fifteen independent abelian fields with no vertex at all, nothing charging them and them charging nothing.

### 6. The equations, and the names that do not apply

Four kinds of two-point structure remain: $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0$ for each $a$, fifteen of them, massless; $i\bar\sum_{\imath}\varepsilon_{\imath}\sigma_{\imath}\partial_{\imath}\xi_f=0$, sixteen of them, massless; $\bigl(\square+\mu_{\Xi}\bigr)$ on the traceless part, fifteen of them, with mass $\mu_{\Xi}$; and $\bigl(\square+\mu_{\Xi}+4\mu_s\bigr)$ on the trace, once, with mass $\mu_{\Xi}+4\mu_s$ — the scalar split being unchanged by the value.

No vector mass appears, and the reason is invariance rather than choice. The abelian objection fails by computation:

$$
A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\alpha\quad\Longrightarrow\quad \sum_{\imath}\varepsilon_{\imath}A_{\imath}A_{\imath}\mapsto\sum_{\imath}\varepsilon_{\imath}A_{\imath}A_{\imath}+2\sum_{\imath}\varepsilon_{\imath}A_{\imath}\partial_{\imath}\alpha+\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\alpha\,\partial_{\imath}\alpha,
$$

which is not $\sum_{\imath}\varepsilon_{\imath}A_{\imath}A_{\imath}$ — the change is a total derivative only for the cross term, and the $\partial\alpha\,\partial\alpha$ piece is not one at all. So a mass term breaks the abelian redundancy exactly as it breaks the non-abelian one, and the Proca term is the unitary-gauge form of a mass, the gauge fixed by hand and the redundancy gone rather than respected; adding one by hand would be a different theory with a longer row list and a broken redundancy. And there is no Maxwell equation, no Dirac equation and no Klein–Gordon equation here, because none of the three particles exists above VR: the structures are the free equation of an abelian connection, of a massless Weyl field and of a real scalar — Maxwell-shaped and not concealed, since the shape is a property of the two-form, and the names are refused for the objects and not for the shapes.

### 7. The counts

| count | before | at $g_4=0$ | why |
|---|---|---|---|
| admitted structures | $19$ | $19$ | the census is unchanged by a value |
| written structures (the eleven rows) | $11$ | $11$ | no coefficient is $g_4$ or $1/v$ |
| written terms | $11$ rows | $4$ terms $+2$ auxiliary | a multiplicity replaces an enumeration; the free ghosts leave as a constant |
| interaction types | $7$ | $2$ | $g_4$ reaches five |
| constants | $15=1+2+4+8$ | $14=2+4+8$ | only $g_4$ dies |
| constant blocks | $4$ | $3$ | the gauge block is empty |
| beyond the eleven | $\zeta$, $\theta_4$ | $\zeta$, $\theta_4$ | neither is $g_4$'s |

The union check closes the same way, $\{\mu_{\Xi},\mu_s\}\cup\{\lambda_1,\dots,\lambda_4\}\cup\{y,y'\}=2+4+8=14$, and the two constants outside the eleven are the check that the move is a value and not a truncation: a truncation would take the fixing with the curvatures and leave $\zeta$ with nothing to fix, whereas the fixing survives because there are still fifteen connections to fix, and $\theta_4$ survives because an abelian $F\tilde F$ is still a parameter — though still a total derivative and still multiplying no row.

### 8. What the case is not

It is not the force switched off in a physical process: no process changes $g_4$, and the case is a value inside the expression, used to separate what the coupling does from what it does not. It is not a weak-coupling limit: a limit takes $g_4\to0$ along a trajectory and keeps a leading term, while this is the value itself, and the difference is visible in the algebra — at the value the local algebra is abelian, and no power series in $g_4$ reproduces that, because every finite order still has the non-abelian structure. And it is not the model with fewer fields: the field list is untouched, fifteen connections, sixteen Weyl fields, one Hermitian scalar with sixteen real components — a case changes a constant, a model changes a list.

## Five-Sentence Summary

1. Setting $g_4=0$ makes the curvature $\mathrm{d}A$ and both covariant derivatives ordinary, and the eleven rows collapse to four terms plus two auxiliary ones.
2. Every commutator disappears, no elementary vertex carries momentum — the determinant aside — and thirty-one of thirty-two fields are copies of two free prototypes.
3. The case is a point and not a ray because no mass above VR is built from the coupling, so $g_4=0$ drags nothing else.
4. The local symmetry becomes $[\mathrm{U}(1)]^{15}$ acting on the connections alone while matter keeps global $\mathrm{SU}(4)$, five interaction types die and the quartic and Yukawa survive.
5. No Proca mass appears because even the abelian shift fails to leave $\sum_{\imath}\varepsilon_{\imath}A_{\imath}A_{\imath}$ invariant, and the counts go $19$, $11$, $7\to2$, $15\to14$, $4\to3$ with $\zeta$ and $\theta_4$ untouched.

## One-Sentence Version

Fifteen connections and sixteen Weyl fields become free copies, seven interaction types become two, fifteen constants become fourteen, and the eleven rows remain — with no Proca equation, because no gauge-invariant vector mass exists at any value of $g_4$.

## What This Simplification Omits

- The scope paragraph, the remaining pieces of the boxed definition (the $\mathcal{L}_{\Xi}$ and $\mathcal{L}_{Y}$ prototypes with their monomials), the checks, the summary, the notation table and further reading.

Kept: the boxed collapse and the auxiliary split with both prototype definitions; the four simplifications including the effective-vertex qualification; the path-integral factorisation with $\det M(\Xi)$; the point-not-ray argument; the two-sector symmetry reading with the wider-and-weaker remark; the five-die-two-survive statement; all four two-point structures with masses; the abelian non-invariance display and the Proca reading; the three refused equation names; the full counts table with the union; and the three "not" statements.
