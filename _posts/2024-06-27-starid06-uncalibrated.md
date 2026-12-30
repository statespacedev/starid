---
layout: post
title: "STARID06 uncalibrated"
---
[Paper 2006](https://statespace.dev/docs/papers/2006%20samaan.pdf){:target="_blank" rel="noopener"}

This paper concisely discusses many of the standard assumptions about star tracker optical image formation. In astronomy and physics, these assumptions are often captured in the terminology 'pinhole-camera model', but it's unusual to see it mentioned in the star identification context. One of the curious things about this is that it's the direct link between between the astronomical and aerospace approaches, or equivalently the two-dimensional image and three-dimensional unit vectors approaches.

The pinhole-camera model has three parameters. Focal length, x offset, y offset. The term 'uncalibrated' in the paper's title refers to high uncertainty in these three values. When the focal length and offsets are estimated from identified stars, the uncertainty is reduced. The point of this paper is that stars can still be identified regardless, and then immediately used to perform the calibration.

The foundation of the model, implicit within the three parameters, is that the star unit vectors in the camera frame are simply the 'negatives' of those in the celestial frame. The camera frame is the 'inversion' of the celestial frame, with the origin at the pinhole. Every unit vector is projected through the origin to the diametrically opposite unit vector. All unit vector components are reversed. If this verbal description is confusing, the simple diagram in the paper should clarify things.

Another diagram in the paper illustrates the effect of the three parameters on a star triangle. A change of the focal length scales the triangle's size in the image, and changes in the two offsets shift the triangle's position. For star identification, it's preferable that accurate unit vectors for the triangle's three stars be extracted from the image. This can be a weakness here, as for an uncalibrated camera it can be difficult to accurately extract the unit vectors.

Instead of using unit vectors for the initial identification, the paper describes a 'non dimensional' algorithm. It's based purely on two-dimensional image coordinates. Regardless of the triangle's scaling in the image, the angles between the three triangle sides remain the same. The algorthm performs a direct match based on two angles. Between sides one and three, and between sides two and three. The sides are ordered so that the angle between sides one and three is the triangle's largest angle, and the angle between sides two and three is the triangle's smallest angle. In other words, a direct match is performed on the largest and smallest angles.
