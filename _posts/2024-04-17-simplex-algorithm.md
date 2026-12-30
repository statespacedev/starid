---
layout: post
title: "Simplex algorithm"
---
In the early days of digital computing, what were some of the motivations for industry to invest in computers? What exactly could computers do? They could perform numerical simulations. In the manhattan project, they replaced rooms of humans operating mechanical calculators. And they could collate data. In the sage continental air defence system, they replaced humans in low level command and control roles.

Another motivation was logistics and resource allocation. The b-29 program during the war was an early example of something new that soon became associated with the terms 'operations research', 'systems analysis', and 'aerospace'. At the time, the term 'programming' referred to defense programs such as the b-29 program or the icbm program, rather than writing computer code.

It's curious to note the evolution in terminology from 'projects' to 'programs'. A few years later, the manhattan project would probably have been the manhattan program. This change from projects to programs marks the appearance of digital computers, linear programming, and the simplex algorithm.

The simplex algorithm and digital computers appeared as an organic pair because of their affinity for floating-point vector and matrix operations. Large scale matrix inversion hadn't been practical before, but was what the simplex algorithm required, and what the adaptability of digital computers provided. Software implementations of the operations needed for matrix inversion fused simplex and computers together, and took on definite shape as Fortran.

Not surprisingly, Dantzig and von Neumann wrote about matrix inversion and computing as early as 1950, likely based on work underway for the eniac from 1946 forward. And there's another curiosity regarding terminology. The term 'simplex' reappears later, in the seemingly different context of sigma point Kalman filters and state space sampling algorithms. This is a topic of interest for project statespacedev.
