---
layout: post
title: "STARID93 triangles"
---
[Paper 1993](https://statespace.dev/docs/papers/1993%20liebe.pdf){:target="_blank" rel="noopener"}

This has been the earliest known paper that directly tackles the lost in space problem. The author doesn't use the term 'lost in space'. This could be a result of being outside the sphere of american aerospace jargon, or it could be evidence that the lost in space problem wasn't yet widely recognized as practical.

 The topic of 'triangular features' is a clue that the lost is space problem is the subject. Roughly speaking, if the lost in space problem is involved, the concept of star triangles will necessarily appear. And conversely, if star triangles don't appear, there's probably a finite attitude uncertainty involved so that they're not needed.

A trio of three-dimensional unit vectors, or equivalently their three dot products, are a fundamental representation of a star triangle. Surprisingly, unit vectors and dot products aren't directly invoked in this paper. A 'spherical angle' does make an appearance, along with a pair of 'distance angles', so a shadow of three dimensionality is present. Indications are that the thinking remained essentially two dimensional, concerning camera images and basic astronomical-style practices. In other words, this paper is a good example of an 'astronomical approach', as opposed to an 'aerospace approach'.

Another aspect of the lost in space problem is that the runtime sky information has to cover the entire sky and be searchable as a whole. The sky necessarily has to be an indivisible whole. Narrowing search to subregions of the sky defeats the purpose of the lost in space problem, which is to cope with an infinite attitude uncertainty.

What this paper does is build a searchable set whose members are triplets of floats. Each of the the floats in a triplet is a dot product. The first is between stars a and b. The second and third are between stars b and c, and stars c and a. Star b is the 'nearest neighbor' to star a, and star c is the 'second nearest neighbor'.

This effectively increases the 'hi-fi' high resolution requirements on the star tracker and the measurements it feeds into the starid algorithm. Essentially, the 'nearest neighbor' and 'second nearest neighbor' have to be highly accurate and reliable. This is the opposite of the 'lo-fi' objectives of project starid, where the star tracker and its outputs are as primitive as possible, on the level of a [children's camera from the eighties](https://en.wikipedia.org/wiki/PXL2000). Lo-fi forces the algorithms to work with global features, rather than high accuracy localized features such as ordering of neighbors and accurate numerical values.

For a concrete example, assume the true triplet of floats for a star in some artificial units is (2173.89, 937.49, 2366.03). The measured triplet from a hi-fi star tracker is (2173.7, 937.6, 2366.0). For a lo-fi star tracker, with pixelation 'rounding' effects, the measured triplet is (2, 1, 2). The lo-fi measurement might be effective for distinguishing the star's signature as long as there's only a handful of other stars, but as the number of stars grows, more stars will have the same lo-fi signature. The lo-fi star tracker forces recognition algorithms to use additional information.
