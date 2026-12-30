---
layout: post
title: "Kalman filter"
---
As both intercontinental missiles and thermonuclear weapons became practical in the mid fifties, one more technology became essential - self-contained guidance systems that could reliably get near enough to a spot on the other side of the globe. What was needed was an autonomous digital system for guidance and control of long range missiles. This was an important motivation behind the appearance, at the beginning of the sixties, of the Kalman filter.

The Kalman filter's role was to improve real-time guidance based on available sensors, preferably only onboard sensors with minimal external input. The ideal was unjammable inertial 'black-box' guidance. To achieve this, Kalman introduced two explicit numerical models - one for the sensors and their uncertainties, the other for the system's dynamics and its uncertainties.

Uncertainties were represented by covariance matrices, quadratic forms with 'squared units'. The same thing appeared in finance via Markowitz portfolio theory at the same time. It would be interesting to know how much contact there was between Kalman and Markowitz, or whether it was simply an effect of the availability of digital computers and Fortran. This also took place only a few years after Dantzig and von Neumann's work with the simplex algorithm, and it's possible connections can be found between the whole group.

Because of the squared values, covariance matrices can contain large or small values. This was a problem for early digital computers with relatively few bits in their floating-point representations, for example the 16-bit Apollo guidance computer. 'factorized' forms of the Kalman filter soon appeared so that only something like 'square-roots' of covariance matrices needed to be represented within the primary computations.
 
