---
layout: post
title: "STARID89 SIRTF"
---
[Paper 1989](https://statespace.dev/docs/papers/1989%20bezooijen.pdf){:target="_blank" rel="noopener"}

In the seventies and eighties, NASA initiated two high-level scientific programs, both of which have played central roles in the project starid story - the [great observatories program](https://en.wikipedia.org/wiki/Harlan_James_Smith) looking outwards, and the [earth observing system](https://en.wikipedia.org/wiki/Earth_Observing_System) looking inwards.

The Hubble space telescope directly entered the starid story first, in 1990. It was the flagship of the great observatories program and well-known and loved by school-kids of the eighties. It's sibling, the [space infrared telescope](https://en.wikipedia.org/wiki/Spitzer_Space_Telescope) was less well-known, but important.

This paper summarizes the star identification work done in the eighties for the SIRTF attitude control system. The algorithm was also extended to a commercial star tracker, where the scope grew to include the lost in space problem. The result seems to be that the 'hi-fi' end of the star identification spectrum was targeted. In particular, both star brightness and position measurement accuracies play a prominent role. The direct relevance for the 'lo-fi' end of the spectrum is questionable.

The indirect relevance is strong however, as this paper seems to be first where two triangles with a shared side are diagrammed and discussed directly. An intuitive diagram of the situation has four stars as the four corners of a shape like a children's kite, with the two support sticks of the kite dividing the shape into four quadrants. This paper seems to be the first appearance of this type of diagram. The two support sticks are the shared sides of two overlapping and complementary pairs of triangles.

In this case, the shared sides are essentially used as secondary validation checks after the primary star identification algorithm. They aren't actively used as part of determining star identities, but are instead used to confirm that identities are valid. The primary determination of star identities uses methods similar to earlier papers, based on non-iterative direct matching of accurate star pair angles and brightnesses. The 'shared side validation' is an additional operation added on top of that.


