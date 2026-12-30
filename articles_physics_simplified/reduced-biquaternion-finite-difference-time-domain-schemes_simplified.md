# __Reduced-Biquaternion Finite-Difference Time-Domain Schemes (simplified)__

----> <a href="../articles_physics/reduced-biquaternion-finite-difference-time-domain-schemes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->


**Claim.** The leapfrog FDTD is stable for $S=c\Delta t/\Delta x\le1$ (1D), $0.7071$ (2D), $0.5774$ (3D); the quaternion FDTD is four real components, the reduced carrier two complex channels (idempotent coordinates, written $u_\pm$); the update has no division (no zero divisor), the norm normalisation must test $u_\pm\neq0$; storage four reals per cell.

**Symbols:** $S$ the Courant number; $u_i^n$ the field; $u_\pm$ the idempotent channels; $d$ the dimension.

## The Load-Bearing Ideas

### 1. The CFL numbers

$S\le1$ (1D), $1/\sqrt2=0.7071$ (2D), $1/\sqrt3=0.5774$ (3D): from $|G|=1$ of the leapfrog ($G=iS\sin\pm\sqrt{1-S^2\sin^2}$) and $\sum_jS_j^2\sin^2\le1$.

### 2. The split

$u_\pm^{n+1}=u_\pm^n-S(u_{\pm,i+1/2}^{n+1/2}-u_{\pm,i-1/2}^{n+1/2})$: two complex fields with the shared time step; the quaternion FDTD is one field of four real components.

### 3. The guard and the arithmetic

No division in the update: no zero divisor; the norm normalisation must test $u_\pm\neq0$. Per component: one subtraction and one multiplication by $S$; storage four reals per cell against six for the paired $\vec E$, $\vec H$.

## What the Article Does Not Claim

It does not claim a different CFL condition for the quaternion scheme, nor a faster reduced carrier, nor that the first-order Euler form is stable (it is not).

## Five-Sentence Summary

1. The leapfrog FDTD is stable for $S\le1$ in 1D, $S\le0.7071$ in 2D, $S\le0.5774$ in 3D.
2. The quaternion FDTD is four real components with the same scheme.
3. The reduced carrier splits into two complex channels (idempotent coordinates, written $u_\pm$) with a shared time step.
4. The update has no division, so no zero divisor enters.
5. The norm normalisation must test $u_\pm\neq0$; storage is four reals per cell.

## One-Sentence Version

The quaternion and reduced-biquaternion FDTD share the leapfrog CFL numbers ($1$, $0.7071$, $0.5774$ in 1D–3D), the reduced carrier is two complex channels (idempotent coordinates, written $u_\pm$), the update is division-free, and the norm normalisation is guarded by $u_\pm\neq0$.

## What This Simplification Omits

- The full von Neumann derivation; the notation table; the further reading; the storage discussion's caveats.

Kept: the claim; the symbols; the CFL numbers; the split; the guard; the arithmetic.
