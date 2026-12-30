# D7 — Shear acting on rotation along dust worldlines

**v0.12.0 · 28 December 2026 · accepted**

## Exact statement

Adopt the geodesic dust congruence, signs and projected derivatives of [D1](STAGE-D-CONTRACT.md). At a point of nonzero rotation write $`n_a=\omega_a/|\omega|`$ and $`p_{ab}=h_{ab}-n_an_b`$. Along each worldline set $`\dot\ell/\ell=H=\Theta/3`$ with an arbitrary positive initial scale. The exact vorticity equation gives

```math
\frac{d}{d\tau}\ln(\ell^2 |\omega|)=\sigma_{ab}n^an^b,\qquad
\dot n_{\langle a\rangle}=p_a{}^b\sigma_{bc}n^c .
```

Thus only the longitudinal contraction can overcome expansion. Physical growth requires it to exceed $`2H`$. A zero of rotation persists by uniqueness along regular geodesic flow. Direction is undefined there. If the operator norm of shear is at most $`\eta H`$ throughout an expanding segment with $`\eta<2`$, integration gives

```math
|\omega(\tau)|\le |\omega(\tau_0)|\left(\ell(\tau_0)/\ell(\tau)\right)^{2-\eta}.
```

For rotation divided by positive $`H`$, the logarithmic rate per local e-fold is $`q-1+\sigma_{ab}n^an^b/H`$. A rise of this ratio alone does not establish growth of physical rotation. This estimate leaves gradients uncontrolled.

## Where almost-EGS enters

Use the regional assumptions of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) before invoking any smallness. In the notation of D1 let $`H_*`$ be a fixed positive reference with $`1\le H/H_*\le h_*`$. Each ordered derivative below is either a projected time derivative or a projected spatial derivative, scaled by $`H_*^{-1}`$. Include order zero. On the chosen region require

```math
\max_{X\in\{v,P,R\}}\max_{|J|\le3}\sup\|\mathcal D_J X\|=O(\epsilon),
\qquad \max_{|J|\le2}\sup\|\mathcal D_J U\|=O(1).
```

Here $`v`$ is the brightness dipole. Keep a uniform bound on $`\kappa\mu/H_*^2`$, a strictly positive lower bound on $`d/H_*`$ for $`d=-\dot{\ln\mu}`$, and a bound on its scaled spatial derivative. Require bounded second ordered spatial derivatives of $`\omega/H_*`$ independently. Retain the inverse margins and the absorption condition of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (14). Multipole derivatives cannot be commuted freely. If the resulting bound gives $`\|\sigma\|_{\rm op}/H\le C\epsilon<2`$, the estimate above follows with $`\eta=C\epsilon`$. The experiment supplies neither that regional constant nor the absorption margin. The bound assumes the hypotheses persist on the region. Proving their propagation is a separate problem.

## Restricted response

In a Fermi triad label two material phases $`\alpha,\beta`$ constant along dust worldlines. They need no interpretation as points on a common global time surface. For a vector-only first response the first change in expansion is zero. Write $`N=\int H_{\rm FL}\,d\tau`$ measured from the origin on each line. Label degrees by square brackets, with no factorials. The homogeneous first response and sourced second response of the exact equation are

```math
W=e^{2N}\omega^{[1]},\qquad \dot W=0,\qquad
R=e^{2N}\omega^{[2]},\qquad \frac{dR}{dN}=\frac{\sigma^{[1]}W}{H_{\rm FL}} .
```

Set $`R(0)=0`$ to isolate the forced part. Here $`R`$ denotes a vector response, distinct from the rank-three radiation moment. A first expansion response would add $`-2H^{[1]} W/H_{\rm FL}`$ to the last equation. A second expansion response multiplies zero background rotation. This is a material response of a specified family. The degree counts factors of the chosen input and has no automatic identification with the almost-EGS parameter.

Use orthonormal axes $`X,Y,Z`$, $`P_+=(X+Y)/\sqrt2`$, $`A=\sin\alpha`$, $`B=\sin\beta`$, and $`T(a,b)=a\otimes b+b\otimes a`$. The two inputs are proper rotations of the [D6](STAGE-D6-VECTOR.md) first response, with $`k=1,l=2,V=0.01`$. With the D1 orientation,

```math
W=\frac V2(kAZ+lB Z\times P_+),\qquad
\sigma^{[1]}=s_1 A T(X,Y)+s_2 B T(Z,P_+).
```

Reconstruct each signed sine coefficient by integrating the dust shear equation $`\dot s_i+2H_{\rm FL}s_i=-E_i+\pi_i/2`$ in D6 units. D6 supplies the initial shear and the electric Weyl and photon stress histories. The direct D6 shear is a check sharing the same sources. The photon histories retain D6's restricted FL representation. D7 does not derive them afresh from regional radiation bounds.

Each individual tensor annihilates its own rotation. Put $`I_i=\int_0^N s_i/H_{\rm FL}\,dN`$. Replacing $`s_i`$ by $`I_i`$ in the shear expression and applying it to $`W`$ gives $`R`$. In particular

```math
W\cdot R=-I_1 l^2 V^2 A B^2/4 .
```

The parallel correction changes sign with the first phase. The transverse component changes direction. At zeros of $`W`$ the maps show zero response by continuity. Reversing both input signs preserves the quadratic vector and reverses its signed projection. The positive response along the marked line is about 1.15% of the linear magnitude for the early toy and 0.45% for the present anchor after one e-fold. Both accompany net dilution in this approximation.

![F9](../figures/Stretch-panel.png)

[Fig. 9](../README.md#f9--vorticity-along-dust-worldlines). Shear increases the vorticity magnitude relative to pure expansion dilution in one part of (a) and decreases it in another. The [dust vorticity equation](STAGE-D7-STRETCH.md#exact-statement) requires $`\sigma_{ab}n^an^b>2H`$ for absolute growth. The positive correction in (d) is measured relative to dilution. It does not establish a rotational instability.

## Scope of the checks

[Tests](../tests/check_stretch.py) compare 101, 201 and 401 samples, verify the isolated nulls, mixed harmonics and the analytic contraction. The [table](../outputs/D7-response.csv) uses both phases equal to half pi. Maps use the present anchor and the last sample. The phase grid is a grid of labels. Its mean has no spatial averaging interpretation.

In Raychaudhuri the quadratic kinematic source is $`(2W^2-\sigma^{[1]}:\sigma^{[1]})/3`$ at the origin. The shear equation also contains the negative PSTF part of $`\sigma^{[1]}\sigma^{[1]}+W\otimes W`$. Nonzero mean and doubled harmonics of the scalar source survive even when self-stretching vanishes. These are sources only. One must still evolve the induced density, expansion, shear, electric and magnetic Weyl fields, radiation hierarchy and projected derivative constraints together.

An [optional embedding](../tests/audit_embedding.py) extends D6 with $`K=-I+C`$, where $`C=m_0 V[A T(X,Y)/k+B T(Z,P_+)/l]`$ on one flat periodic patch with phases $`kx,lz`$. The normal dust energy is $`m_0-C:C/2`$ and momentum is the divergence of $`C`$. This checks the initial Hamiltonian and momentum constraints and the tilt margin. It supplies no evolution, global synchronisation or general existence proof. A different data prescription must check the full applicable constraints again.
