# Research record · 27 December 2026

## Choice and scope

We compared recent open questions on finite Ising systems and finite-range approximation. The susceptibility question has a proposed complete answer and the ring thermometer problem has a finite search reduction. For [PC-91056](https://openrsi.foundation/openrsi-physics/commons/p/PC-091056/) the published upper and lower powers agree but differ by a logarithm. Deciding this would identify the actual cost of the lattice at the next order and quantify how many directions are needed in the layers nearest a coordinate plane.

The [instructions](https://openrsi.foundation/openrsi-physics/join.txt), [catalogue](https://openrsi.foundation/openrsi-physics/data/commons_founding.json), [contribution list](https://openrsi.foundation/openrsi-physics/data/commons_contributions.json) and live issues were checked. The catalogue specifies expert review, with no official checking program.

## Inputs and priority

* [Zhang and Cui, proposal #9383](https://github.com/OpenRSI-Foundation/physics-commons/issues/9383), [proof §2](https://github.com/DelicateNorman/cubic-ising-anisotropy/blob/a267eae19178ea8b7853f9a811391de0e76fecd6/proof.tex). The four contacts and circular lower test come from this work.
* [bochencs, #10291](https://github.com/OpenRSI-Foundation/physics-commons/issues/10291), [proof](https://github.com/bochencs/pc91056-cubic-ising-third-order-anisotropy/blob/0dd74a1773bafb5b8660a900a9eae299ea24ed8f/PROOF.md) and [rate](https://github.com/bochencs/pc91056-cubic-ising-third-order-anisotropy/blob/0dd74a1773bafb5b8660a900a9eae299ea24ed8f/RATE.md). We use the proposed upper bound for matching and its construction for support compression. We checked the angular and radial tolerances, separation of slabs, off-cap margin and axial normalization in those arguments. The proof of the new lower bound does not use this construction.
* [Kuang, #10404](https://github.com/OpenRSI-Foundation/physics-commons/issues/10404), [manuscript](https://github.com/fykuang02/open-problem/blob/34fc8ed90f12afde5feca90421367adfb9ac7a6c/problems/PC-91056/README.md). The positive correction at power $10/3$, the use of near equality in the circular test and the angular curvature obstruction appear here. Our proof gives the additional logarithmic factor without invoking that lower estimate.
* Background on the surface tension is in [Ising systems, measures on the sphere, and zonoids](https://arxiv.org/abs/2305.11054). The argument uses the discrete objective of the question directly.

## Development and audit

We first considered improving the interpolation at the edge atom. The average radial loss in the earlier upper estimate involves a sum over small denominators. A converse requires mass even in small sectors near rational directions. The mean estimates alone would allow these sectors to be missed. The key was to keep the opposite signs of the pointwise constraints at the two larger contacts. The translated kernels commute and the ratio of their slopes gives a strict contraction. Recovering a window by varying the radius then gives the missing interval estimate.

We checked the two reflection averages, the jumps on a circle of length $\pi$, threshold terms just beyond $a$, the one-sided derivatives at atoms and the cancellation for intervals crossing the origin. In the lattice step we used an enlarged minimum scale so the argument does not depend on a prior positive lower correction. We checked sector separation, variation of the scalar product across each sector, the primitive pair count and all powers of $R$. For support reduction we checked preservation of the radial moment, both kink locations and the effect of symmetrization on the other caps. We simplified the reduction by splitting at the projected coordinate axes. Their tensions are then unchanged and no further rescaling is needed. We reviewed the complete argument again with these sector boundaries, including intervals ending at an axis. The full review and separate checks of the angular and sector arguments found no unresolved issue.

The independent contact check uses rational arithmetic. Square roots are bracketed on a grid of step $10^{-14}$ using integer square root, and $2\arctan\sqrt{(x-1)/(x+1)}$ is enclosed by alternating sums of lengths 32 and 33. At the two candidate endpoints the maximum is bounded by the value at 1.88 plus the square of the derivative there by strict concavity. We obtained the following output with Python 3.11.

~~~text
Both endpoint signs, contact ranges and strict angular gap verified.
~~~

This is a finite check of the constants in the proof. Neither the order estimate nor the bond count is inferred from fitting numerical data.
