# __Reduced-Biquaternion Finite-Difference Time-Domain Schemes__

----> <a href="../articles_physics_simplified/reduced-biquaternion-finite-difference-time-domain-schemes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

The finite-difference time-domain scheme updates a field on a grid by the curl equations; its stability is the Courant–Friedrichs–Lewy condition $S=c\Delta t/\Delta x\le 1/\sqrt d$ in $d$ dimensions. In the quaternion and reduced-biquaternion formulation the field is a quaternion (or reduced-biquaternion) per cell and the update is the algebraic version of the curl; the CFL condition is the same, because the update's spectrum is the algebra's (the four components or the two complex idempotent channels).

This article states the update, the CFL numbers, the idempotent split and the zero-divisor guard. The tensor article is *Color Video Compression and Deblurring with Reduced Biquaternion Tensors*; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

## The Scheme and the CFL Condition

**Definition.** The 1D update of the field $u_i^n$ is $u_i^{n+1}=u_i^n-S\,(u_{i+1}^n-u_{i-1}^n)$ (the first-order Euler form) or the leapfrog $u_i^{n+1}=u_i^n-S\,(u_{i+1/2}^{n+1/2}-u_{i-1/2}^{n+1/2})$; the **Courant number** is $S=c\Delta t/\Delta x$.

**Proposition (the CFL numbers).** The leapfrog scheme is stable for $S\le1$ in 1D, $S\le1/\sqrt2=0.7071$ in 2D and $S\le1/\sqrt3=0.5774$ in 3D; the multidimensional condition follows from the 1D conditions on each axis.

*Proof.* Von Neumann: the amplification factor $G(k)=1-2iS\sin(k\Delta x)$ (Euler) has $|G|^2=1+4S^2\sin^2\ge1$ — **unstable for all $S$**; the leapfrog $G=iS\sin(k\Delta x)\pm\sqrt{1-S^2\sin^2}$ has $|G|=1$ iff $S|\sin|\le1$, i.e. $S\le1$; in $d$ dimensions the sum over axes gives $\sum_j S_j^2\sin^2\le1$, hence $S\le1/\sqrt d$.

**The numbers.** 1D: $S\le1$; 2D: $0.7071$; 3D: $0.5774$; the updated field's spectrum is the same for the quaternion carrier (four components, each the same scalar scheme) and the reduced carrier (two complex idempotent channels, each the complex scheme).

## The Idempotent Split

**Proposition (the reduced scheme).** In the idempotent coordinates (written $u_\pm$ for the two complex coordinates) the reduced-biquaternion update is two complex updates: $u_\pm^{n+1}=u_\pm^n-S(u_{\pm,i+1/2}^{n+1/2}-u_{\pm,i-1/2}^{n+1/2})$, and the stability condition is the same for both. **The reduced-biquaternion FDTD is two complex fields with a shared time step; the quaternion FDTD is one field of four real components.**

**The zero-divisor guard.** The update is linear with no division: no zero divisor enters. The guard appears in the field's reconstruction or in any normalisation that divides by the reduced norm: a field on the idempotent line ($u_+=0$) is a zero divisor and the "unit" normalisation fails there. **The guard: no division in the update; the norm normalisation must test $u_\pm\neq0$.**

## The Arithmetic

Per cell per step: the quaternion field is four real components, the update per component one subtraction and one multiplication by $S$ ($2$ real operations); the reduced carrier the same four real operations; the storage is four reals per cell for the quaternion or reduced field, against six reals for the paired $\vec E$, $\vec H$ of the standard Maxwell scheme. **The storage comparison is the formulation's, not the algebra's.**

## What the Article Does Not Claim

It does not claim the quaternion scheme has a different CFL condition (it is the same); it does not claim the reduced carrier is faster (two complex channels); it does not claim the first-order Euler form is stable (it is not); the CFL numbers are the leapfrog's.

## Summary

The leapfrog scheme is stable for $S=c\Delta t/\Delta x\le1$ (1D), $1/\sqrt2=0.7071$ (2D), $1/\sqrt3=0.5774$ (3D); the quaternion FDTD is four real components with the same scheme and the reduced carrier two complex channels; the update has no division (no zero divisor), the norm normalisation must test $u_\pm\neq0$; storage is four reals per cell.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S=c\Delta t/\Delta x$ | The Courant number |
| $u_i^n$ | The field at cell $i$, step $n$ |
| $u_\pm$ | The idempotent channels |
| $d$ | The spatial dimension |

## Further Reading

- The FDTD stability literature (the Courant condition and the von Neumann analysis); the computational electromagnetics texts.
- *Color Video Compression and Deblurring with Reduced Biquaternion Tensors*, *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
