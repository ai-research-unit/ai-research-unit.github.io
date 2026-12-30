# __Quaternion Magnetometry and Spin-Precession Sensing (simplified)__

----> <a href="../articles_physics/quaternion-magnetometry-and-spin-precession-sensing.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->


**Claim.** The precession quaternion $\tilde q(t)=\cos\frac{\omega t}{2}+\vec u_{\mathrm{fld}}\sin\frac{\omega t}{2}$ gives $B=\theta/(\gamma t)$ with $\theta=2\arccos q_0$; with $\gamma/2\pi=28\,\mathrm{GHz/T}$ a $1\,\mathrm{fT}$ field gives $\omega=1.759\times10^{-4}\,\mathrm{rad/s}$; the shot-noise limit $\delta B=\delta\theta/(\gamma t)$ gives $2.84\times10^{-16}\,\mathrm{T}$ at $N=10^8$, $t=1\,\mathrm{s}$; the reduced record's guard is $\breve Q_\pm\neq0$.

**Symbols:** $\vec B=B\vec u_{\mathrm{fld}}$ the field; $\gamma$ the gyromagnetic ratio; $\omega=\gamma B$ the Larmor frequency; $\tilde q(t)$ the precession quaternion; $\delta\theta$ and $\delta B$ the resolutions.

## The Load-Bearing Ideas

### 1. The precession quaternion

$\tilde q(t)=\cos\frac{\omega t}{2}+\vec u_{\mathrm{fld}}\sin\frac{\omega t}{2}$, $\vec s(t)=R(\tilde q(t))\vec s(0)$, $B=\theta/(\gamma t)$, $\theta=2\arccos q_0$.

### 2. The numbers

$\gamma=2\pi\times28\times10^9=1.759\times10^{11}\,\mathrm{rad\,s^{-1}T^{-1}}$; $B=1\,\mathrm{fT}$: $f=2.8\times10^{-5}\,\mathrm{Hz}$, $\omega=1.759\times10^{-4}\,\mathrm{rad/s}$, angle $1.759\times10^{-4}\,\mathrm{rad}$ in $1\,\mathrm{s}$.

### 3. The sensitivity

$\delta B=\delta\theta/(\gamma t)$, $\delta\theta=1/(2\sqrt N)$: $N=10^8\to\delta\theta=5\times10^{-5}$, $\delta B=2.84\times10^{-16}\,\mathrm{T}=0.284\,\mathrm{fT}$ at $t=1\,\mathrm{s}$.

### 4. The arithmetic and the guard

Precession: one quaternion product per step ($16$, or $12$ bilinear) plus $\cos,\sin$; the $3\times3$ matrix route is $9$ multiplications plus renormalisation. $\mathbb H$: unit $\tilde q$, no guard. Reduced: unit iff $|\breve Q_+|=|\breve Q_-|=1$; the zero divisors $\breve Q_\pm=0$ leave $2\arccos q_0$ undefined.

## What the Article Does Not Claim

It does not claim a quantum advantage from the encoding, nor a measured $0.284\,\mathrm{fT}$, nor a sensitivity gain in the reduced carrier; $\gamma$ is the proton's.

## Five-Sentence Summary

1. The precession quaternion $\tilde q(t)=\cos\frac{\omega t}{2}+\vec u_{\mathrm{fld}}\sin\frac{\omega t}{2}$ carries the Bloch rotation and $B=\theta/(\gamma t)$, $\theta=2\arccos q_0$.
2. At $\gamma/2\pi=28\,\mathrm{GHz/T}$ a $1\,\mathrm{fT}$ field gives $\omega=1.759\times10^{-4}\,\mathrm{rad/s}$.
3. The shot-noise limit gives $\delta\theta=5\times10^{-5}$, $\delta B=2.84\times10^{-16}\,\mathrm{T}$ for $N=10^8$, $t=1\,\mathrm{s}$.
4. The update is one quaternion product per step ($16$ or $12$ bilinear multiplications).
5. The reduced record is a unit iff $|\breve Q_+|=|\breve Q_-|=1$ and is undefined on the zero divisors $\breve Q_\pm=0$.

## One-Sentence Version

The precession quaternion turns the Larmor rotation into $B=\theta/(\gamma t)$ ($\theta=2\arccos q_0$), with $\omega=1.759\times10^{-4}\,\mathrm{rad/s}$ at $1\,\mathrm{fT}$ and $\delta B=2.84\times10^{-16}\,\mathrm{T}$ at $N=10^8$, $t=1\,\mathrm{s}$, the reduced record guarded by $\breve Q_\pm\neq0$.

## What This Simplification Omits

- The proofs of the angle formula and of the shot-noise limit; the notation table; the further reading; the NV-centre context.

Kept: the claim; the symbols; the precession; the numbers; the sensitivity; the guard.
