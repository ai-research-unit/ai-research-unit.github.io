# __Dual-Quaternion Versors and the Rigid Motions__

## Introduction

A unit dual quaternion acts on the dual quaternion algebra by the two-sided dual-conjugate action and realizes every rigid motion of three-dimensional Euclidean space. This article states the action, the composition law and the identity of the group of motions with the unit dual quaternions modulo sign.

## The Action

**Definition.** For a unit dual quaternion $q$ and a point $p\in\mathbb{R}^3$ encoded as $P=1+\varepsilon p$, the **action** is
$$
P\longmapsto qPq^\dagger .
$$

**Theorem.** For $q=q_0+\varepsilon q_1$ with $\langle q_0\rangle=1$ and $B(q_0,q_1)=0$,
$$
qPq^\dagger=1+\varepsilon\bigl(q_0p q_0^{-1}+2q_1\bar q_0\bigr).
$$
The map $p\mapsto q_0p q_0^{-1}$ is the rotation by the angle and axis of $q_0$, and $p\mapsto p+2q_1\bar q_0$ is a translation by the vector $t=2q_1\bar q_0$ after the rotation; the composition is the rotation followed by the translation.

*Proof.* $qPq^\dagger=(q_0+\varepsilon q_1)(1+\varepsilon p)(\bar q_0-\varepsilon\bar q_1)=q_0\bar q_0+\varepsilon(q_0p\bar q_0+q_1\bar q_0-q_0\bar q_1)$. Since $q_0\bar q_0=1$ and $q_0^{-1}=\bar q_0$, the primary part is one; the dual part is $q_0p\bar q_0+q_1\bar q_0-q_0\bar q_1$. The condition $B(q_0,q_1)=0$ makes $q_1\bar q_0$ pure imaginary, so $q_0\bar q_1=-q_1\bar q_0$; hence the dual part is $q_0p\bar q_0+2q_1\bar q_0$.

**Proposition.** The map is a group action of $\mathrm{UDQ}$ on $\mathbb{R}^3$, and the kernel is $\{\pm1\}$.

*Proof.* For units $q,r$, $(qr)P(qr)^\dagger=q(rPr^\dagger)q^\dagger$. The kernel is computed in *The Unit Dual Quaternions and the Group of Invertibles*.

## The Composition of Motions

**Corollary.** The set of rigid motions of $\mathbb{R}^3$ is in bijection with $\mathrm{UDQ}/\{\pm1\}$, and the group is $SE(3)$. The composition of motions is multiplication of unit dual quaternions.

*Proof.* The action is transitive and free modulo sign on the frame bundle; the rotation part is the standard $SO(3)$ action and the translation part is arbitrary. The multiplication law is the semidirect product of $SO(3)$ and $\mathbb{R}^3$.

## Summary

A unit dual quaternion $q=q_0+\varepsilon q_1$ sends $1+\varepsilon p$ to $1+\varepsilon(q_0p q_0^{-1}+2q_1\bar q_0)$: a rotation by $q_0$ followed by the translation $2q_1\bar q_0$. The action is a group action with kernel $\{\pm1\}$, and the unit dual quaternions modulo sign are $SE(3)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $P=1+\varepsilon p$ | Point encoding |
| $qPq^\dagger$ | Action |
| $SE(3)$ | Rigid-motion group |

## Further Reading

- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
- Ladislav Kavan, Steven Collins, Jiří Žára and Carol O'Sullivan, *Dual quaternions for rigid transformation blending* (2006).
