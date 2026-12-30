# __Quaternion Magnetometry and Spin-Precession Sensing__

----> <a href="../articles_physics_simplified/quaternion-magnetometry-and-spin-precession-sensing_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

A spin precesses about the magnetic field $\vec B$: the Bloch vector $\vec s$ rotates by the Larmor angle $\omega t$ with $\omega=\gamma B$, and the rotation is the quaternion $\tilde q(t)=\cos\frac{\omega t}{2}+\vec u_{\mathrm{fld}}\sin\frac{\omega t}{2}$, $\vec u_{\mathrm{fld}}=\vec B/B$. A quaternion magnetometer records the spin orientation as a quaternion and reads the field from the accumulated angle; the sensitivity is the angle resolution divided by $\gamma t$. This article states the Larmor quaternion, the sensitivity ledger, and the elementary estimator (the angle from the quaternion's scalar part, $2\arccos q_0$).

This article states the precession quaternion, the sensitivity formula and the worked numbers (a $1\,\mathrm{fT}$ field, a shot-noise-limited angle); the rotation theory is *Biquaternion Rotations and Lorentz Transformations*; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

## The Precession Quaternion

**Definition.** For a field $\vec B=B\vec u_{\mathrm{fld}}$ the **precession quaternion** is $\tilde q(t)=\cos\frac{\omega t}{2}+\vec u_{\mathrm{fld}}\sin\frac{\omega t}{2}$ with $\omega=\gamma B$; the Bloch vector obeys $\vec s(t)=R(\tilde q(t))\vec s(0)$.

**Proposition (the field from the angle).** The rotation angle $\theta=\omega t$ gives $B=\theta/(\gamma t)$; from the quaternion, $\theta=2\arccos q_0$ (for $q_0\ge0$), and the sign of $\theta$ is the sign of $\vec u_{\mathrm{fld}}\cdot\vec\omega$.

*Proof.* $q_0=\cos\frac{\theta}{2}$; the double cover gives $\theta=2\arccos q_0$ for $\theta\in[0,\pi]$; the rotation $R(\tilde q)$ is the classical one (*Biquaternion Rotations and Lorentz Transformations*).

**The numbers.** $\gamma/2\pi=28\,\mathrm{GHz/T}$ (the proton): $\gamma=2\pi\times28\times10^9=1.759\times10^{11}\,\mathrm{rad\,s^{-1}T^{-1}}$. $B=1\,\mathrm{fT}$: $f=\gamma B/2\pi=2.8\times10^{-5}\,\mathrm{Hz}$, $\omega=1.759\times10^{-4}\,\mathrm{rad/s}$; in $1\,\mathrm{s}$ the angle is $1.759\times10^{-4}\,\mathrm{rad}$.

## The Sensitivity

**Proposition (the shot-noise limit).** With $N$ independent spins and a readout resolving the angle to $\delta\theta$ (shot noise $\delta\theta=1/(2\sqrt N)$ for a single-shot Ramsey sequence), the field resolution over an interrogation time $t$ is

$$
\delta B=\frac{\delta\theta}{\gamma t}.
$$

*Proof.* $B=\theta/(\gamma t)$; the angle error propagates linearly; the shot-noise angle resolution of $N$ two-level systems is $1/(2\sqrt N)$ (the standard quantum limit of a Ramsey fringe).

**The numbers.** $N=10^8$, $t=1\,\mathrm{s}$: $\delta\theta=5\times10^{-5}\,\mathrm{rad}$, $\delta B=5\times10^{-5}/(1.759\times10^{11})=2.84\times10^{-16}\,\mathrm{T}=0.284\,\mathrm{fT}$. For the reduced carrier the same numbers with the idempotent channels: the two channels are two independent complex measurements, the same sensitivity.

## The Arithmetic

The precession update per step: $\tilde q_{n+1}=\cos\frac{\omega\Delta t}{2}+\vec u_{\mathrm{fld}}\sin\frac{\omega\Delta t}{2}\,\tilde q_n$ — one quaternion product ($16$ real multiplications, $12$ bilinear) plus two evaluations of $\cos,\sin$; the alternative real rotation matrix $3\times3$ is $9$ multiplications per step and the renormalisation; the angle readout: $2\arccos q_0$ ($1$ arccos, $1$ division).

## The Zero-Divisor Guard

In $\mathbb H$ the precession quaternion is a unit ($\lvert\tilde q\rvert^2=1$), no guard. A reduced-biquaternion record of the orientation has the idempotent coordinates $\breve Q_\pm$; the record is a unit iff $|\breve Q_+|=|\breve Q_-|=1$; the degenerate lines ($\breve Q_+=0$ or $\breve Q_-=0$) are the zero divisors, where the angle readout $2\arccos Q_t$ is undefined. **The guard: the reduced record must have $\breve Q_+\neq0$ and $\breve Q_-\neq0$; the quaternion record is never degenerate.**

## What the Article Does Not Claim

It does not claim a quantum advantage from the quaternion encoding; it does not claim the $0.284\,\mathrm{fT}$ is a measured sensitivity (it is the $N=10^8$, $t=1\,\mathrm{s}$ shot-noise number); it does not claim the reduced carrier improves the sensitivity; and the $\gamma$ value is the proton's.

## Summary

The precession quaternion $\tilde q(t)=\cos\frac{\omega t}{2}+\vec u_{\mathrm{fld}}\sin\frac{\omega t}{2}$ rotates the Bloch vector and gives $B=\theta/(\gamma t)$ with $\theta=2\arccos q_0$; with $\gamma/2\pi=28\,\mathrm{GHz/T}$, $B=1\,\mathrm{fT}$ gives $\omega=1.759\times10^{-4}\,\mathrm{rad/s}$; the shot-noise limit $\delta B=\delta\theta/(\gamma t)$ gives $\delta\theta=5\times10^{-5}$, $\delta B=2.84\times10^{-16}\,\mathrm{T}$ for $N=10^8$, $t=1\,\mathrm{s}$; the update is one quaternion product per step; the reduced record's guard is $\breve Q_\pm\neq0$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec B=B\vec u_{\mathrm{fld}}$ | The magnetic field |
| $\gamma$ | The gyromagnetic ratio |
| $\omega=\gamma B$ | The Larmor frequency |
| $\tilde q(t)$ | The precession quaternion |
| $\delta\theta$, $\delta B$ | The angle and field resolutions |

## Further Reading

- The NV-centre and atomic-magnetometer literature (the Ramsey sequence and the shot-noise sensitivity formula).
- *Biquaternion Rotations and Lorentz Transformations*, *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
