# __The Composite Corner of QCD+QED: Thomas Precession and Wong's Equation (simplified)__

----> <a href="../articles_physics/the-composite-corner-of-qcd-plus-qed-thomas-precession-and-wong-s-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A colour-singlet composite moves electrically with no net colour force or centre-of-mass colour precession; its spin undergoes Thomas precession from acceleration while its coloured constituents obey Wong's colour precession internally, and the photon never rotates colour.

## The Load-Bearing Ideas

### 1. Composite charges
For a colour-singlet composite,
$$
Q_{\mathrm{colour},a}=\sum_iQ_{i,a}=0,
\qquad
Q_{\mathrm{em}}=\sum_iQ_i,
$$
so the centre-of-mass motion obeys the Lorentz equation
$$
\frac{dp_{\imath}}{d\tau}=eQ_{\mathrm{em}}F_{\imath\jmath}\dot x_{\jmath},
\qquad \frac{dQ_{a}}{d\tau}=0\ (Q_{a}=0).
$$
No net colour force or centre-of-mass colour precession. A coloured composite would have $Q_{a}\ne0$ and obey the full Wong equation, but it is not asymptotic because of confinement. The sum $\sum_iQ_{i,a}=0$ is preserved by Wong's equation because it is linear in $Q_{a}$.

### 2. Thomas precession
Kinematic spin precession from acceleration:
$$
\boldsymbol\omega_T
=\frac{\gamma^2}{\gamma+1}\,\mathbf a\times\mathbf v
=\frac{\gamma-1}{v^2}\,\mathbf v\times\mathbf a
\simeq\frac12\,\mathbf a\times\mathbf v\quad(v\ll1).
$$
The spin obeys
$$
\frac{d\mathbf S}{dt}=\boldsymbol\omega_T\times\mathbf S+\text{(magnetic-moment term)},
$$
described by the Bargmann–Michel–Telegdi equation. In circular motion Thomas precession is opposite to the orbital rotation and supplies the Thomas factor $1/2$ in spin–orbit coupling. It is driven by acceleration regardless of whether the force is electric or confining colour.

### 3. Wong's equation for constituents
Each quark constituent obeys
$$
\frac{dQ_{i,a}}{d\tau}+g_sf_{abc}\dot x_{i\imath}G_{b,\imath}Q_{i,c}=0.
$$
Internal colour precession is fast ($\sim\Lambda_{\mathrm{QCD}}$) and part of the binding; the sum over constituents gives the total colour charge, which is identically zero for a singlet. The photon enters only the momentum equation, not the colour precession equation.

### 4. The two precessions compared
| Precession | Precesses | Driver | Exists for singlet? |
|---|---|---|---|
| Thomas | spin | acceleration | yes (centre of mass and constituents) |
| Magnetic spin | spin | external $B,E$ | yes (with $g,Q$) |
| Wong colour | colour charge $Q_{a}$ | gluon potential | total $Q_{a}=0$: no; constituents: yes |
| Electric acceleration | momentum | photon $F_{\imath\jmath}$ | yes (total charge) |

The hadron's magnetic moment is a strong-interaction matrix element, not just the sum of Dirac moments.

### 5. Checks and absence
$\sum_iQ_{i,a}=0$ preserved; Thomas formula non-relativistic limit $\tfrac12\mathbf a\times\mathbf v$; no photon colour rotation; no scalar, weak or neutrino contribution to either precession.


### 6. Additional review points
- A colour-singlet composite has zero total colour charge, so its centre-of-mass feels only the total electric charge.
- Thomas precession is the kinematic spin precession caused by the acceleration of the centre-of-mass trajectory in an external electromagnetic field.
- The coloured constituents inside the composite obey Wong's equation and can precess internally under an external colour field despite the singlet total charge being zero.
- An ordinary magnetic dipole moment adds Larmor precession; the Thomas term combines with it so that the net ring precession isolates the anomalous moment.
- There is no net colour precession of a colour-singlet composite because its total colour charge vanishes.

### Why this article is longer than a bare definition

The full article separates total electromagnetic motion, kinematic Thomas spin precession, and internal constituent Wong precession, and explains why a colour singlet has no net colour force or external colour precession.


### 7. Key checks and limits

**Derivation snapshot.** For a composite with constituents $i$, the total colour charge is $Q_{\mathrm{colour},a}=\sum_i Q_{i,a}=0$ in a colour singlet, and the total electric charge is $Q_{\mathrm{em}}=\sum_iQ_i$. The centre-of-mass force equation is $m\,du_{\imath}/d\tau=eQ_{\mathrm{em}}F_{\imath\jmath}u_{\jmath}$ with no colour term; the colour forces cancel between constituents and only the internal binding remains.

**Counting check.** A colour singlet has $\sum_iQ_{i,a}=0$, so the centre-of-mass feels only the total electric charge. The spin precesses by Thomas precession from acceleration plus any magnetic-moment term; constituents precess by Wong's equation internally.

**Limit check.** Set the total electric charge to zero: the centre-of-mass moves inertially and only internal colour precession remains. Set the colour charges of constituents to zero: the internal Wong precession disappears, leaving the electromagnetic composite with Thomas precession.


**Place in the category.** The corner combines The Force on a Trajectory, The Quark Trajectory, and The Non-Relativistic Corner. The spin precession comparison is in the Standard Model Thomas-precession article. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
A colour-singlet composite has zero total colour charge and moves only under its total electric charge. Its spin undergoes Thomas precession $\boldsymbol\omega_T=\gamma^2(\mathbf a\times\mathbf v)/(\gamma+1)$ plus magnetic-moment precession. The coloured constituents inside obey Wong's colour precession around the internal gluon field, but their summed colour charge remains zero. The photon drives acceleration and magnetic spin precession but never rotates colour. No scalar, weak or neutrino force contributes.

## The One-Sentence Version
A colour-singlet composite moves electrically with Thomas-precessing spin while its constituents undergo internal Wong colour precession with zero net colour charge.

## What This Simplification Omits
The BMT equation details, the magnetic-moment matrix elements, the long-wavelength approximation for summing constituent colour charges, and the internal colour dynamics are compressed. The full article gives the comparison table and checks.
