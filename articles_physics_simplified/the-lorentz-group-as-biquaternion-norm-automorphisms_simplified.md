# __The Lorentz Group as Biquaternion Norm Automorphisms (simplified)__

----> <a href="../articles_physics/the-lorentz-group-as-biquaternion-norm-automorphisms.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath}Q_{\imath}^{2}$ is the algebra's own multiplicative quadratic form, and the Lorentz group is what the algebra forces when that form is the structure to be preserved — the complex automorphisms give $O(4,\mathbb{C})$, the automorphisms that also preserve the real material slice give $O(1,3)$, and the product-preserving automorphisms give the adjoint-inverse subfamily $SO(3,\mathbb{C})\cong PGL(2,\mathbb{C})$ which is, as a real group, the restricted Lorentz group itself.

## The Load-Bearing Ideas

### 1. The form is not laid on the algebra; it is the algebra's own

$$
\langle\tilde Q\rangle_{\natural}=\langle\tilde Q,\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath\in\{t,x,y,z\}}Q_{\imath}^{2},\qquad \langle\tilde Q\tilde Q_1\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}\langle\tilde Q_1\rangle_{\natural},
$$

with polarization $\langle\tilde Q,\tilde Q_1\rangle=Q_tR_0+Q_xR_1+Q_yR_2+Q_zR_3$ whose matrix is the identity, $G=\operatorname{diag}(+1,+1,+1,+1)$. A multiplicative quadratic form on a four-dimensional algebra is a rare object, and the group that preserves it is thereby tied to the algebra's multiplication rather than imposed from outside. It is nondegenerate, of maximal Witt index, not positive definite over $\mathbb{C}$ — no complex form is — and null: its nonzero null vectors are the zero divisors. At the complex level the automorphism group is $O(4,\mathbb{C})$, and through the determinant realization its connected component is

$$
SO(4,\mathbb{C})\cong(SL(2,\mathbb{C})\times SL(2,\mathbb{C}))/\{\pm(e_t,e_t)\},
$$

acting by $\tilde Q\mapsto A\tilde Q B^{*}$ with the single condition $\det A\,\overline{\det B}=1$.

### 2. The real structure selects the Lorentz group

The complex form $\operatorname{diag}(+1,+1,+1,+1)$ has real forms with either sign pattern; the real structure is not decoration — it is what tells the complex group which real form is physical, since a $\mathbb{C}$-linear automorphism of the complexification need not map the material slice to itself. On the anti-Hermitian slice $\mathbb{B}_\Phi$, with $\tilde R_\Phi=ir'_t e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ and real coordinates,

$$
\boxed{\ \langle\tilde R_\Phi\rangle_{\natural}=-r_t'^{2}+r_x^{2}+r_y^{2}+r_z^{2}\ }
$$

— the Minkowski interval. The four restrictions:

| Slice | General element | $\langle\cdot\rangle_{\natural}$ | Inertia |
|---|---|---|---|
| $\mathbb{B}_{H}$ | $a_0e_t+\vec a$, $a_{\imath}\in\mathbb{R}$ | $a_0^{2}+\vec a^{2}$ | $(4,0)$, positive definite |
| $\mathbb{B}_{iH}$ | $i(a_0e_t+\vec a)$ | $-(a_0^{2}+\vec a^{2})$ | $(0,4)$, negative definite |
| $\mathbb{B}_{\Phi}$ | $ir'_t e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ | $-r_t'^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ | $(3,1)$, timelike $r'_t$ direction |
| $\mathbb{B}_{\Psi}$ | $h_te_t+i\vec h_\Psi$ | $h_t^{2}-\vec h_\Psi^{2}$ | $(1,3)$, the mirror of $\mathbb{B}_{\Phi}$ |

So the two Hermitian-type slices carry the Minkowski real form, the real-quaternion slice the Euclidean one, and the two are exchanged by multiplication by $i$; the physical slice is $\mathbb{B}_\Phi$. The automorphisms of the form that preserve the slice, $\mathcal G=\{T\in O(4,\mathbb{C}):T(\mathbb{B}_\Phi)\subseteq\mathbb{B}_\Phi\}$, satisfy $\langle T\tilde Q\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}$ on the slice, hence $\mathcal G\cong O(1,3)$ — the full group including reflections and time reversal — and its identity component is the restricted Lorentz group $SO_{+}(1,3)$. The discrete components are automorphisms of the form and not Hermitian pairs; $SU(2)$ covers only the identity component, which is why a spinor or a rotor is not by itself sensitive to orientation-reversing transformations.

### 3. At the rotor level the identity component is the Hermitian pair

The identity component is exactly $\tilde Q\mapsto\tilde U_{\mathrm{lor}}\tilde Q\tilde U_{\mathrm{lor}}{}^{*}$ with $\tilde U_{\mathrm{lor}}$ a unit-norm biquaternion, and the correspondence is two-to-one — the coordinate form of the automorphisms of the previous idea.

### 4. At the algebra level the product, not the form, is preserved

By Skolem–Noether every $\mathbb{C}$-algebra automorphism of $\mathbb{B}\cong M_2(\mathbb{C})$ is inner, and in the parametrisation $L_AR_B\tilde Q=A\tilde Q B^{*}$ it is the subfamily $AB^{*}=I$:

$$
\operatorname{Aut}_{\mathbb{C}}(\mathbb{B})\cong PGL(2,\mathbb{C})\cong PSL(2,\mathbb{C})\cong SO(3,\mathbb{C}),
$$

of complex dimension three and inside $SO(4,\mathbb{C})$ as the adjoint-inverse subfamily (the source's "diagonal", where the two chiral factors are equal in the dagger description). The determinant condition then holds automatically, since $\det(AB^{*})=\det A\,\overline{\det B}=1$. Two consequences: the algebra automorphisms are exactly the norm automorphisms whose two chiral factors are adjoint-inverse — the ones preserving the multiplication and not merely the quadratic form; and it is this subfamily, not an arbitrary pair, that is real-isomorphic to the Lorentz group, since $SO(3,\mathbb{C})$ and $SO_{+}(1,3)$ are both $PSL(2,\mathbb{C})$, connected of real dimension six. The group recovered from the algebra is thus the restricted Lorentz group, whereas the group recovered from the form alone is the larger $SO(4,\mathbb{C})$ — which the source reads as evidence that the algebra, not the form, is the primitive object.

On the scalar-free part (three-dimensional over $\mathbb{C}$) the action is the complex-orthogonal one, $x\mapsto Rx$ with $R^{T}R=I_3$, $\det R=1$, preserving $\sigma=z_1^{2}+z_2^{2}+z_3^{2}=-\langle\tilde Q_{\mathrm v}\rangle_{\natural}$; and because $\langle\tilde Q\rangle_{\natural}$ is preserved, $z_0$ and $\sigma=z_0^{2}-\langle\tilde Q\rangle_{\natural}$ are invariants — which is why the whole construction is built from $z_0$ and $\sigma$.

### 5. The bilinear route: causality as a theorem, not a postulate

With $z_a=p_a+iq_a$ and real 3-vectors, set $T=\lvert\vec p\rvert^{2}+\lvert\vec q\rvert^{2}$ and $\vec X=2\vec p\times\vec q$. Then $\operatorname{Re}\sigma=\lvert\vec p\rvert^{2}-\lvert\vec q\rvert^{2}$ and $\operatorname{Im}\sigma=2\vec p\cdot\vec q$, so by the Lagrange identity $(\vec p\cdot\vec q)^{2}+\lvert\vec p\times\vec q\rvert^{2}=\lvert\vec p\rvert^{2}\lvert\vec q\rvert^{2}$,

$$
S^{2}:=\sigma\sigma^{*}=\bigl(\lvert\vec p\rvert^{2}-\lvert\vec q\rvert^{2}\bigr)^{2}+\bigl(2\vec p\cdot\vec q\bigr)^{2}=T^{2}-\lvert\vec X\rvert^{2},
$$

identifying an invariant of the algebra automorphisms, computed from the complex 3-vector, with a Minkowski interval in coordinates bilinear in the complex coordinates — the reality and the Lorentzian signs not assumed anywhere but consequences of the bilinearity and the identity. A real rotation gives $T\mapsto T$, $\vec X\mapsto R\vec X$; an imaginary rotation $i\theta_{\mathrm{rap}}$ gives

$$
T\mapsto\cosh2\theta_{\mathrm{rap}}\,T+\sinh2\theta_{\mathrm{rap}}\,X_3,\qquad X_3\mapsto\sinh2\theta_{\mathrm{rap}}\,T+\cosh2\theta_{\mathrm{rap}}\,X_3,
$$

a Lorentz boost of rapidity $\theta_{\mathrm{rap}}$ — the boost angle is twice the rotation angle that generates it. Causality: by AM–GM, $2\lvert\vec p\rvert\lvert\vec q\rvert\le T$, and $\lvert\vec X\rvert\le2\lvert\vec p\rvert\lvert\vec q\rvert$, hence $\lvert\vec X\rvert\le T$, so the induced interval is timelike or null, never spacelike — the real $(1+3)$ geometry *and its causal structure*, which special relativity postulates, here consequences of the primary complex space; equality holds exactly when $\lvert\vec p\rvert=\lvert\vec q\rvert$ and $\vec p\cdot\vec q=0$, the complex N-null cone mapping to the real light cone. The phase $\alpha=\arg\sigma$ with $\tan\alpha=2\vec p\cdot\vec q/(\lvert\vec p\rvert^{2}-\lvert\vec q\rvert^{2})$ is a second Lorentz invariant — not a holonomy, since there is no connection and no loop, but the coordinate labelling the fibre of the bilinear map; the source relates it to motion by $\cos^{2}\theta=(1-v^{2})/(1+v^{2}\cot^{2}\alpha)$, an identity and not a numerical coincidence.

Two slips of the source, recorded rather than repaired: since the local N-null cone is $\sigma=z_0^{2}$, taking moduli gives $S=\lvert\sigma\rvert=\lvert z_0\rvert^{2}$ and $T^{2}-\lvert\vec X\rvert^{2}=\lvert z_0\rvert^{4}$ — the source prints $\lvert z_0\rvert^{2}$, and the two differ by $\lvert z_0\rvert^{2}$; and $\alpha=\arg\sigma=2\arg z_0$, so the phase of the complex proper time is $\alpha/2$, the source's identification being loose by that factor. And $T$ is defined as a coordinate, while the source's interval element $\delta T=\lvert\delta\vec p\rvert^{2}+\lvert\delta\vec q\rvert^{2}$ is not its differential: $dT=2(\vec p\cdot d\vec p+\vec q\cdot d\vec q)$ is linear and integrates to zero around a loop, whereas the other is quadratic and positive — the claims of irreversibility and "non-holonomy" are statements about a metric arc element, not a differential. What the route does not give: the closed forward light cone only — no spacelike region, since $\lvert\vec X\rvert\le T$ identically, and no past cone, since $T\ge0$ identically; and the map $(\vec p,\vec q)\mapsto(T,\vec X)$ is onto that cone but not a diffeomorphism, six real dimensions onto four — so the primary complex space is not Minkowski space in disguise.

## What the Article Does Not Claim

- The physical assignment is the framework's structural hypothesis: the group-theoretic content is exact, and interpreting the material slice as spacetime is the hypothesis, the same one stated by the foundational articles.
- Supplied by the algebra: the multiplicativity of the norm, the determinant realization, the inertia table, the identification of the slice-preserving automorphisms with $O(1,3)$ and its identity component with the Hermitian pairs, and the infinitesimal algebra. Standard mathematics transcribed: the classification of complex quadratic forms, $SO(4,\mathbb{C})\cong(SL(2,\mathbb{C})\times SL(2,\mathbb{C}))/\mathbb{Z}_2$, the double cover, and the real forms; the surjectivity of the rotor map is cited, not re-derived.
- Attributed to a neighbouring programme (Kassandrov's algebrodynamics): the diagonal reading, the bilinear coordinates, the induced interval with its guaranteed sign, the $2\theta_{\mathrm{rap}}$ boost, the invariant phase, and the reading of the phase as the origin of quantum properties — which is speculative and is not adopted, nor is the vocabulary of *duplicons* and "observable" space-time.
- Open: whether the framework adopts the algebra-automorphism reading or keeps the slice one; whether parity and time reversal can be represented by an operation on biquaternion fields; whether the Euclidean real form is the home of the informational sector's symmetries; whether the characterization globalizes to a curved base; and whether a different real structure could select a different physical group.

## Five-Sentence Summary

1. The biquaternion norm is a nondegenerate multiplicative complex quadratic form of maximal Witt index, so the group preserving it is tied to the algebra's own multiplication, and at the complex level that group is $O(4,\mathbb{C})$ with connected component $SO(4,\mathbb{C})\cong(SL(2,\mathbb{C})\times SL(2,\mathbb{C}))/\{\pm(e_t,e_t)\}$.
2. The real structure selects the physical real form: the material slice restricts the form to the Minkowski interval of inertia $(3,1)$, and the automorphisms preserving that slice are $O(1,3)$ with identity component $SO_{+}(1,3)$, recovered as the Hermitian pairs $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$.
3. The product-preserving automorphisms are the inner ones with $AB^{*}=I$, giving $SO(3,\mathbb{C})\cong PGL(2,\mathbb{C})$, real-isomorphic to the restricted Lorentz group — so the algebra, not the form, may be read as primitive.
4. On the bilinear coordinates $T=\lvert\vec p\rvert^{2}+\lvert\vec q\rvert^{2}$ and $\vec X=2\vec p\times\vec q$ the Lagrange identity makes $S^{2}=\sigma\sigma^{*}=T^{2}-\lvert\vec X\rvert^{2}$, an imaginary rotation induces a boost of rapidity $\theta_{\mathrm{rap}}$, and AM–GM makes the interval timelike or null, turning causality into a theorem.
5. That construction realizes only the closed forward cone, is not a diffeomorphism onto it, and carries two recorded slips of the source in the power of $\lvert z_0\rvert$ and the status of $T$.

## One-Sentence Version

Read the biquaternion norm as the structure to be preserved and the algebra hands back the Lorentz group — $O(4,\mathbb{C})$ at the complex level, $O(1,3)$ on the material slice, $SO(3,\mathbb{C})$ when the product is preserved too — with the Minkowski interval and even its causal structure appearing as restrictions and identities of that one form.

## What This Simplification Omits

- The full polarization computation, the derivation of the rotor map and its kernel, the infinitesimal automorphism section, the further open questions, the detailed checks of the phase relation, and the Summary of Notation and Further Reading.

Kept: the norm with its multiplicativity, polarization, identity matrix, Witt index and null vectors; the $SO(4,\mathbb{C})$ statement with the determinant condition; the four-row inertia table; the selection by real structure with the slice form; $\mathcal G\cong O(1,3)$ and the identity component; the discrete-component and $SU(2)$ remark; the rotor realization with the two-to-one statement; Skolem–Noether with $PGL(2,\mathbb{C})\cong SO(3,\mathbb{C})$ and the automatic determinant condition; both consequences and the algebra-versus-form reading; the scalar-free action with $\sigma$ and the invariants $z_0$ and $\sigma$; the bilinear construction with the Lagrange identity, the two rotation families, the $2\theta_{\mathrm{rap}}$ boost, the AM–GM causality argument, the equality case, the phase and its identity; both slips with the correct powers and the $dT$ warning; the closed-forward-cone and non-diffeomorphism limits; the supplied/standard/attributed division with the non-adoption of the speculative reading; all five open questions in brief.
