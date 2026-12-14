# __The Large-$N$ Corner of QCD+QED: Colour at $N=3$ and the Abelian Limit (simplified)__

----> <a href="../articles_physics/the-large-n-corner-of-qcd-plus-qed-colour-at-n-3-and-the-abelian-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Generalising colour to $\mathrm{SU}(N)$ gives $b_0=\tfrac{11}{3}N-\tfrac23N_f$ and $b_{\mathrm{em}}=\tfrac43(\tfrac53N+3)$; $N=3$ gives $7$ and $32/3$, the large-$N$ limit is planar with $1/N$ suppressed quark loops and a fixed weakly coupled photon, and the formal Abel limit $N=1$ leaves only $\mathrm{U}(1)_{\mathrm{em}}$ with $b_{\mathrm{em}}=56/9$.

## The Load-Bearing Ideas

### 1. The $\mathrm{SU}(N)$ formulas
Casimirs:
$$
C_F=\frac{N^2-1}{2N},\qquad C_A=N,\qquad T_F=\frac12,
$$
at $N=3$: $C_F=4/3$, $C_A=3$. With $N_f=6$ quark flavours and three charged leptons:
$$
b_0(N)=\frac{11}{3}N-\frac23N_f,\qquad
b_{\mathrm{em}}(N)=\frac43\left(N\sum_{f=1}^{6}Q_f^2+\sum_{\alpha=1}^{3}Q_\alpha^2\right)=\frac43\left(\frac53N+3\right).
$$
At $N=3$: $b_0=11-4=7$, $b_{\mathrm{em}}=\tfrac43(5+3)=32/3$. At $N=1$: no gluons, $b_{\mathrm{em}}=\tfrac43(\tfrac53+3)=56/9$. Asymptotic freedom requires $b_0(N)>0$, i.e. $N>2N_f/11=12/11$, so $N\ge2$ for six flavours. Parameter count is 12 for $N\ge2$; 10 ($e$ + 9 masses) at $N=1$.

### 2. Large-$N$ limit
Hold $\lambda=g_s^2N$ fixed and $e$, masses fixed, send $N\to\infty$. Then $g_s\sim1/\sqrt N$; leading diagrams are planar, non-planar suppressed by $1/N^2$; closed quark loops are $1/N$ suppressed (quenched approximation exact at leading order); meson widths $O(1/N)$, baryon masses $O(N)$, meson/glueball masses $O(1)$. The photon is colour-singlet and does not participate in planar colour counting; $e$ is fixed so the photon remains weakly coupled, while its one-loop beta coefficient grows as $b_{\mathrm{em}}\sim\tfrac43\cdot\tfrac53N$.

### 3. Abelian limit $N=1$
$\mathrm{SU}(1)$ is trivial: $N^2-1=0$ gluons, $C_A=C_F=0$, $f_{abc}=0$. All colour interactions, confinement, gluon self-interactions and theta disappear; the gauge group is $\mathrm{U}(1)_{\mathrm{em}}$ with nine colour-singlet charged species and ten parameters ($e$, nine masses). This is the QED case.

### 4. Table
| Quantity | $N=3$ | Large $N$ | $N=1$ |
|---|---|---|---|
| Gluons | 8 | $N^2-1$ | 0 |
| $b_0$ | 7 | $\tfrac{11}{3}N-\tfrac23N_f$ | absent |
| $b_{\mathrm{em}}$ | $32/3$ | $\tfrac43(\tfrac53N+3)$ | $56/9$ |
| Quark loops | present | $1/N$ suppressed | present |
| Confinement | yes | yes ($N\ge2$) | no |
| Parameters | 12 | 12 | 10 |

### 5. Checks and absence
$b_0(3)=7$, $b_{\mathrm{em}}(3)=32/3$, $b_{\mathrm{em}}(1)=56/9$; colour–Coulomb coefficients $C_F=4/3$ and $\tfrac{1}{2N}=1/6$ at $N=3$; no scalar, weak, neutrino or CKM content at any $N$.


### 6. Additional review points
- For $\mathrm{SU}(N_c)$, $C_F=(N_c^2-1)/(2N_c)$, $C_A=N_c$, $T_F=1/2$; at $N_c=3$ this gives $C_F=4/3$ and $C_A=3$.
- The 't Hooft limit takes $N_c\to\infty$ with $g_s^2N_c$ fixed, making planar diagrams dominant and $b_0\sim\tfrac{11}{3}N_c$.
- At $N_c=1$ the adjoint dimension is zero and the gluon self-interactions vanish, giving an abelian-like colour sector.
- The quark colour multiplicity $N_c$ enters the photon vacuum polarisation even when the non-abelian interactions are turned off.
- The baryon mass scales as $N_c$ and mesons become weakly interacting in the large-$N_c$ limit.

### Why this article is longer than a bare definition

The full article derives the colour factors, the 't Hooft scaling of the coupling and beta function, the baryon and meson scaling, and the subtle difference between the abelian limit and deleting the colour factor from loops.


### 7. Key checks and limits

**Derivation snapshot.** The colour factors for $\mathrm{SU}(N_c)$ are $C_F=(N_c^2-1)/(2N_c)$, $C_A=N_c$, and $T_F=1/2$. At $N_c=3$ they give $C_F=4/3$ and $C_A=3$; at $N_c=1$ the adjoint has dimension zero and the non-abelian self-interactions vanish, leaving an abelian theory of a single photon-like field coupled to fermions of charge $Q_f$ with the colour multiplicity removed.

**Counting check.** At $N_c=3$, $C_F=4/3$, $C_A=3$, $T_F=1/2$; the 't Hooft limit keeps $\lambda=g_s^2N_c$ fixed and makes planar diagrams dominant. The abelian limit $N_c\to1$ removes non-abelian self-interactions.

**Limit check.** Set $N_c=1$ in the colour factors: $C_F=0$ and $C_A=0$, so gluon loops and self-vertices vanish and the colour sector becomes abelian-like; the quark multiplicity in the photon vacuum polarisation is then one.


**Place in the category.** The large-$N$ limit organises the amplitudes of The Tree Amplitudes and the colour traces of The Chain of QCD+QED. The abelian limit is compared with The Quantum Electrodynamics Case. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
For $\mathrm{SU}(N)$ colour with six quark flavours, $b_0=\tfrac{11}{3}N-\tfrac23N_f$ and $b_{\mathrm{em}}=\tfrac43(\tfrac53N+3)$, giving $7$ and $32/3$ at $N=3$. The large-$N$ limit at fixed $\lambda=g_s^2N$ is planar, with quark loops suppressed by $1/N$, meson widths $O(1/N)$ and baryon masses $O(N)$. The photon remains a fixed weakly coupled colour singlet, while its beta coefficient grows linearly with $N$. The formal $N=1$ Abelian limit removes gluons, colour dynamics, confinement and theta, leaving QED with nine species and $b_{\mathrm{em}}=56/9$. Parameter count stays 12 for $N\ge2$ and drops to 10 at $N=1$.

## The One-Sentence Version
The $\mathrm{SU}(N)$ colour extension interpolates between the $N=3$ QCD+QED category, its planar large-$N$ limit with suppressed quark loops, and the $N=1$ photon-only Abelian limit.

## What This Simplification Omits
The 't Hooft double-line counting, the large-$N$ chiral/glueball dynamics, the detailed photon large-$N$ diagram counting, and the formal extrapolation to $N\to1$ are compressed. The full article contains the table and checks.
