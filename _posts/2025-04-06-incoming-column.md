---
layout: post
title: "Simplex incoming column"
---

Simplex incoming column choice [is now working](https://github.com/statespacedev/starid/blob/d563ccd99a56dc5dcc461081e67893a3b881b12f/simplex/smpl5.m).

A new column replaces an old column of the basis during each simplex iteration. These are the incoming and outgoing columns, and simplex has to make two decisions. The cycle is repeated until a halting condition is met, and is recognizable by the signature 'BTRAN and FTRAN' functions.

There are interesting parallels with the feedback control algorithms created at the same time as simplex. The classic propagate and update phases of the Kalman filter cycle at least roughly match up. The parallels between least squares and linear programming are clear from a purely linear algebra perspective, and in some sense the duality formulations shift back and forth between the two. A simple dimensional analysis reveals this. More rows than columns is least squares, more columns than rows is linear programming. How strongly this symmetry flows onward into sequential least squares / Kalman and simplex is a curious topic, to be explored later.

It took effort to figure out how to automate the incoming column choice. The description in alp advanced linear programming is spread over two chapters and mixed with mathematical proofs. The mid sixties printing in the physical book is a challenge. The font is small. The mathematical notation is faint and somewhat unusual, with a locally defined symbology for row and column identifiers. Once the habit is acquired, it's effective enough.

As a rough estimate, it required two or three times more rereadings than with the Forsythe moler las linear algebraic systems book, before comprehension really started to seep in. Maybe five to ten total rereadings of crucial sections. Implementing and seeing it working in code was essential. In the end, it's machinery for choosing an incoming vector. Actually building and using the machine was where enlightenment was achieved.

One of the complexities is that the machinery needs to work in two very different environments. Both when the equations are infeasible, during early iterations, and once they're feasible but not yet optimal. The way that happens is via a row vector that orchard hays terms the 'pricing form f'. Probably a more modern and understandable name would be the 'pricing mask f'. It's a mask for picking out certain equations / rows by weighting with -1, 0, or 1. After setting an appropriate pricing mask, the remaining code improves both feasibility and optimality. This is impressive, especially considering that it was created in the mid fifties, probably directly in machine code. For orchard hays, assembly was the nextgen tool. There's no sign that he ever combined Fortran with assembly.

BTRAN then transforms the 'pricing form' row vector f into another row vector, the 'pricing vector' pi, by post multiplying by the basis inverse, represented by the eta vectors on tape. The pricing form mask effectively uses certain rows from the basis inverse. This is clear when the equations have already become feasible. There's a single 1 in the pricing form and BTRAN uses one row of the basis inverse as the pricing vector.

The price of each column in the original tableau is its dot product with the pricing vector. Prices are computed for the columns not in the basis or at bound. The column with the most negative price is the best to bring into the basis. It's chosen as the incoming vector.
