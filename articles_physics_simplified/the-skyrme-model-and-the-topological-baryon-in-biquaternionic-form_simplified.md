# __The Skyrme Model and the Topological Baryon in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-skyrme-model-and-the-topological-baryon-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The baryon is a soliton of the pion field: the skyrmion field is the framework's unit real quaternion $\tilde{U}\in\mathbb{H}^1_{\mathbb{B}}$ with $\tilde{U}\tilde{U}^{\natural}=e_t$, its target is the group manifold $\mathbb{S}^3$ with $\pi_3(\mathbb{S}^3)=\mathbb{Z}$, and its winding number — the degree of the map from space to the group — is identified with baryon number.

The topological current is built from the flat Maurer–Cartan current $j_{\imath}=\tilde{U}^{-1}\partial\tilde{U}/\partial R_{\imath}$:

$$
B_{\imath}=\frac{1}{24\pi^2}\sum_{\jmath,\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}\mathrm{Tr}\bigl(j_{\jmath}j_\rho j_\sigma\bigr),
$$

with $\mathrm{Tr}$ the matrix trace on $\mathrm{SU}(2)$ and the normalisation $\frac{1}{24\pi^2}$ chosen so that the charge is an integer.

## The Load-Bearing Ideas

### 1. The charge is topological, not Noether

The current is conserved identically, $\sum_{\imath}\varepsilon_{\imath}\partial B_{\imath}/\partial R_{\imath}=0$, without using any equation of motion: the divergence is a sum of terms cancelling by antisymmetry and by the Maurer–Cartan flatness.

That is what makes $B$ a topological charge rather than a Noether charge — it is a property of the map, not of the dynamics — and the charge $B=\int d^3r\,B_0$ is the degree of the map $\tilde{U}:\mathbb{S}^3\to\mathbb{S}^3$ defined by the configuration together with its boundary condition $\tilde{U}\to e_t$ at spatial infinity. Because $\pi_3(\mathbb{S}^3)=\mathbb{Z}$, the degree is an integer and is invariant under any continuous deformation that keeps the boundary condition.

### 2. The hedgehog reduction gives the integer explicitly

For the hedgehog form $\tilde{U}=\cos F(r)e_t+\sin F(r)\vec{u}_r$ with $\vec{u}_r=\frac1r\sum_ax_ae_a$ — the most general spherically symmetric map with the identity embedded at the origin — the density is $B_0(r)=-\frac{1}{2\pi^2}\frac{\sin^2F\,F'(r)}{r^2}$, and the charge reduces to

$$
B=4\pi\int_0^\infty r^2B_0(r)\,dr=-\frac{2}{\pi}\int_0^\infty\sin^2F\,dF=\frac1\pi\Bigl[F-\tfrac12\sin2F\Bigr]_{F(\infty)}^{F(0)}.
$$

| Profile | Charge |
|---|---|
| $F(0)=\pi$, $F(\infty)=0$ | $B=1$ |
| $F(0)=k\pi$ | $B=k$ |

So the winding is additive, and the values $B=1,2,3$ were recomputed to nine figures. The profile function is fixed by minimising the energy at fixed $B$; its equation of motion is the nonlinear Skyrme equation and the solution interpolates monotonically between the two boundary values.

### 3. Derrick's theorem forces the fourth-order term

The purely two-derivative model has no stable three-dimensional soliton: Derrick's scaling gives $E(\digamma_{\mathrm{skr}})=E_2/\digamma_{\mathrm{skr}}$, which is minimised by collapse, and the Skyrme term is what restores a minimum.

Both terms are built from the same flat current and are biquaternion norms of it: $\mathcal{L}_2$ is the quadratic norm and $\mathcal{L}_4$ is the norm of the commutator, so the algebra organises the derivative expansion into invariants of the current.

### 4. The identification with the baryon is a hypothesis

The winding number is identified with baryon number, $B=N_{\text{baryon}}$, because the topological charge is conserved for the same reason baryon number is — it cannot change under any continuous deformation — and because the large-$N_c$ limit of QCD realises the pion effective theory in which the skyrmion is the baryon.

That identification is the model's central dynamical hypothesis; it is not a consequence of the framework.

The skyrmion is a *bosonic* soliton, and the nucleon is obtained by quantising its zero modes: the rotational zero modes of the hedgehog generate a rigid-body quantisation on the group manifold, and the spin–isospin states obtained include the $I=J=\tfrac12$ nucleon and the $I=J=\tfrac32$ $\Delta$. The single skyrmion is the minimiser of the energy at $B=1$, obeying the standard Skyrme energy functional whose Euler–Lagrange equation is a second-order nonlinear ordinary differential equation for $F(r)$ with $F(0)=\pi$ and $F(\infty)=0$, its energy being proportional to $f_\pi/e$ times a pure number set by the numeric solution.

### 5. Where the model sits, and what the framework does not supply

The Skyrme model lives in the pion effective theory of the companion sigma-model and pion articles, not in the framework's fundamental field content: the framework's fundamental scalar is free and has no potential, so it has no degenerate vacua and no soliton of its own.

The framework does supply the group manifold, the flat current and the biquaternion norm, and it imports no target at all — the compact group of the algebra is exactly the skyrmion's target, and its third homotopy group supplies the integer winding, while the topological density is the totally antisymmetric cube of the algebra's own Maurer–Cartan form.

What it does not supply: the fermionic baryon, the Wess–Zumino–Witten term, and the anomaly that fixes the quantisation — the identification of the soliton with the physical nucleon being the large-$N_c$ statement, imported.

## Five-Sentence Summary

1. The skyrmion field is the unit real quaternion, and its target $\mathbb{S}^3$ has $\pi_3(\mathbb{S}^3)=\mathbb{Z}$, so the winding number is an integer.
2. The topological current's divergence vanishes identically, by antisymmetry and flatness, making the charge a property of the map rather than of the dynamics.
3. For the hedgehog ansatz the charge reduces to $\frac1\pi[F-\tfrac12\sin2F]$, giving $B=1$ for $F(0)=\pi$ and $B=k$ for $F(0)=k\pi$, with $B=1,2,3$ recomputed to nine figures.
4. Derrick's scaling kills the two-derivative model and forces the fourth-order commutator term, which is again a biquaternion norm.
5. The identification $B=N_{\text{baryon}}$ and the quantisation into nucleons are imported hypotheses, and the framework supplies the group manifold, the flat current and the norm but not the fermion, the WZW term or the anomaly.

## One-Sentence Version

The skyrmion is a map into the framework's own group manifold whose winding number — an integer because $\pi_3(\mathbb{S}^3)=\mathbb{Z}$, conserved by flatness rather than by dynamics, and equal to $k$ for the hedgehog with $F(0)=k\pi$ — is hypothesised to be baryon number.

## What This Simplification Omits

- The introduction's framing and companion-article list, the Skyrme-field and Skyrme-term derivations, the full Derrick proof, the energy functional's explicit form, the open questions, the summary, the notation table, the further reading and the profile solution.

Kept: the claim with the field, target and topological current; the $1/24\pi^2$ normalisation with its purpose; the identity conservation argument and the topological-versus-Noether distinction; the degree and boundary condition with $\pi_3(\mathbb{S}^3)=\mathbb{Z}$; the hedgehog density and the closed-form charge; the profile-to-charge table with $B=1$ and $B=k$; the nine-figure recomputation; the profile-equation statement; the Derrick collapse and the fourth-order remedy; the norm-of-commutator reading; the baryon identification with both of its justifications and its hypothetical status; the bosonic soliton and rigid-body quantisation with $I=J=\tfrac12$ and $I=J=\tfrac32$; the energy's proportionality to $f_\pi/e$; the model's location in the pion effective theory with the free fundamental scalar; and the three imported gaps.
