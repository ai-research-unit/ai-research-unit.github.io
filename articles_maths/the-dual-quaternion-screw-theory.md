# __The Dual-Quaternion Screw Theory__

## Introduction

Every rigid motion is a rotation about an axis together with a translation along that axis, a screw motion. This article states Chasles' theorem in dual-quaternion form, the screw axis and the pitch.

## Screw Motions

**Theorem (Chasles).** Every element of $SE(3)$ is a screw motion: a rotation by an angle $\theta$ about an axis $L$ and a translation by a distance $d$ along $L$. In dual-quaternion form the motion is
$$
q=\cos\frac{\theta}{2}+\sin\frac{\theta}{2}\,u+\varepsilon\left(-\frac d2\sin\frac\theta2+\frac d2\cos\frac\theta2\,u\right),
$$
with $u$ the unit vector of the axis and $d$ the pitch, and the dual angle is $\hat\theta=\theta+\varepsilon d$.

*Proof.* In dual-number trigonometry $\cos(\hat\theta/2)=\cos(\theta/2)+\varepsilon(-d/2)\sin(\theta/2)$ and $\sin(\hat\theta/2)=\sin(\theta/2)+\varepsilon(d/2)\cos(\theta/2)$; the unit dual quaternion of a rotation about the axis $u$ by the dual angle $\hat\theta$ is $\cos(\hat\theta/2)+\sin(\hat\theta/2)u$. Expanding gives the displayed element.

**Proposition.** The primary part determines the rotation, the dual part determines the axis position and the translation; the pitch is the ratio of the dual angle's dual part to its real part, $d=\operatorname{Inf}(\hat\theta)/\operatorname{Re}(\hat\theta)$ when $\operatorname{Re}\neq0$.

*Proof.* The real part of the dual angle is the rotation angle and the dual part is the translation along the axis.

## The Axis and the Plücker Coordinates

**Definition.** A line $L$ with direction $u$ and moment $m=p\times u$ has Plücker coordinates $(u,m)$; the dual quaternion of the rotation about $L$ is
$$
q=\cos\frac\theta2+\sin\frac\theta2\,u+\varepsilon\,\sin\frac\theta2\,m,
$$
where $m=p\times u$ is the moment of the line.

**Proposition.** Under a screw motion the axis is an invariant line, and the pitch is the component of the translation along the axis.

*Proof.* The axis is fixed by the rotation and the translation along it; the pitch is the component of the translation parallel to the axis.

## Summary

Every rigid motion is a screw motion, represented by the unit dual quaternion $q=\cos(\hat\theta/2)+\sin(\hat\theta/2)u$ with dual angle $\hat\theta=\theta+\varepsilon d$ and axis $u$. The primary part gives the rotation and the dual part the translation along the axis.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\hat\theta=\theta+\varepsilon d$ | Dual angle |
| $u$ | Unit axis vector |
| $d$ | Pitch |

## Further Reading

- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
