---
layout: post
title: "Modern Kalman filter"
---
The modern Kalman filter is an intermediate step between the classical Kalman filter, where uncertainty is represented as gaussian, and the particle filter. The advantage of gaussians is that they have only two parameters, so asked the bare minimum from late fifties computing hardware. Much effort went into efficiently evolving the values forward through time via the matrix riccati differential equation for the covariance.

The step forward from the classical Kalman filter was to deterministically sample the uncertainty and represent it as a small number of points, the sigma points or sigma particles, surrounding an expected point. Later, with the particle filter, the sampling points or particles became more plentiful and non-deterministic. Large numbers of particles can build up arbitrary uncertainty 'shapes'.

In the seventies and eighties, integrated circuits were becoming common and floating-point operations were becoming relatively fast. 'sample-and-propagate' algorithms such as the modern Kalman and particle filters became practical with the increasing computing power.

The sigma points are associated with 'sigmas' in the sense of 'square-roots of variances'. They form an ellipsoid of uncertainty around the expectation, representing a 'one-sigma surface'. There's roughly a two-thirds probability that the true point is somewhere inside the one-sigma surface.
