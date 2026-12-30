---
layout: post
title: "Aerospace numerical computing"
---
This is an initial experiment with bringing some legacy 'blog style discussion' from Python sphinx forward into website jekyll.

Some of the topics of interest for project statespacedev are the early generations of computing hardware, and what became known as software, as computing migrated from mechanical to digital systems. What the room-sized machines in the old film clips were actually doing, and how Fortran become so influential. Part of the answer is large scale linear algebra, so floating-point matrix and vector operations, the simplex algorithm, Dantzig and von Neumann, and operations research.

One of the things Kalman added to the picture was uncertainties, especially the classic covariance matrix quadratic form. Covariance matrices appeared simultaneously in finance via Markowitz portfolio theory, and this seems to have been a widespread result of increasing floating point operations and the ability to harness them via Fortran.

With the early integrated circuitry for the Apollo guidance computer and minuteman missile guidance system, adaptive digital control was becoming a reality, but things were definitely on the edge of possibility. Quadratic forms blew up the numerical ranges, generating numerical instability. Numerical values simply became too large or small, and there weren't enough bits in the floating point representations.

Applied mathematics and electrical engineering reacted with new hardware and code for factorizing the matrices. This meant working with something similar to the square roots of the covariance matrices, at least internally. Names like thornton and bierman may not be widely remembered today, but without the factorized form 'square root' ekf, the Apollo guidance computer wasn't possible at the time. What are more widely known are the descendants. Ud decomposition, cholesky decomposition, singular value decomposition.
