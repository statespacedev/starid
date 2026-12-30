---
layout: post
title: "STARID97B neural network"
---
[Paper 1997b](https://statespace.dev/docs/papers/1997%20lindblad.pdf){:target="_blank" rel="noopener"}

Related discussion in an [earlier post](https://statespace.dev/nineties.html)

This paper is tied to a neural network chip, the IBM zisc036 'zero instruction set computer', named in direct opposition to RISC 'reduced instruction set' and CISC 'complex instruction set' hardware designs. [zisc hardware](https://en.wikipedia.org/wiki/No_instruction_set_computing#Zero_instruction_set_computer) is purely about pattern recognition using a single parallel 'wide operation', as opposed to a long sequence of 'narrow operations'.

The original concept appears to have been recognition of a target star using three other measured stars. This is a pattern of two triangles joined along a shared side, first described in the STARID89 paper. On top of that, two star brightnesses were included. Pattern characteristics were extracted and encoded into the standard IBM zisc input vector format. The pattern characteristics are inherently insensitive to star tracker yaw / image rotation.

Recognition performance with this original approach was poor. The paper explains how this was due to measurement noise, which is surprising since 'fuzzy' resistance to noise was one of the selling points for neural network chips. Possibly the star tracker was too much on the 'lo-fi' end of the spectrum and/or the neural network chip was too much on the 'hi-fi' end. In any case, the paper moves onward to experiments with several increasingly simple approaches. The description of that process is a useful review of the possibilities.

First the use of star triangles was abandoned, and the focus shifted to simply angular separation from a target star and brightness. A plot of brightness versus angle seems like a viable signature for a target star. Given enough measured stars, it should be a fairly unique and recognizable pattern for matching.

In the end, brightness was abandoned as well. The simplest viable approach was a list of angular separations from a target star. Again, given enough measured stars it should be a usable pattern for recognition. The downside is that much of the information coming from the star tracker is discarded along the way. But this could have advantages of its own at the 'lo-fi' end of the spectrum. These simplified patterns are something to be explored in project starid.
