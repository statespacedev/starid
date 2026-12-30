---
layout: post
title: "Lost in space problem"
---
The core of the lost in space problem is a total lack of star tracker pointing knowledge. Often there's at least some knowledge of the star tracker's attitude, but the lost in space problem is the extreme opposite case, with infinite attitude uncertainty.

The terms 'pointing' and 'attitude' are used interchangeably here. Yaw around the pointing unit-vector is always included, and pointing is a rotation matrix, rotation vector, euler vector, quaternion, etc. The yaw is a challenge for image recognition algorithms, which often assume a stable image orientation. For lost in space, there's no 'gravity' and no 'upwards and downwards' stabilizing the images.

 Low-resolution 'lo-fi' star tracker images force recognition algorithms to be more robust and coarsely tuned. There's a bare minimum of information in the images, with only crude, global features, and little opportunity for over-fitting and fine-tuning. With randomly oriented lo-fi images of 'naked-eye visual' stars, recognition generally won't be too different than what the human brain does, using broad patterns and relationships between the individual stars.

The 'foundational' nature of lo-fi star tracker image recognition is reflected in using the 28 x 28 pixel format of the [mnist database](https://en.wikipedia.org/wiki/MNIST_database). All incoming information is encoded in 28 x 28 pixels, and successful star identification algorithms are necessarily robust and fundamental.

Here's a collection of earlier comments around the lost in space problem from this project.

...Snip...

A vehicle in deep space accidentally tumbles out of control, loses power, and goes into a 'safety mode'. Later, emergency systems regain power and stop the tumbling. The vehicle's star tracker snaps an image. What an onboard computer needs to do is match the stars in the image with entries in a star catalog. It's then straightforward to determine the vehicle's orientation in space.

It turns out that the essence of the problem doesn't focus on two dimensional images. Instead, the focus is on three dimensional unit vectors. True, for unit vectors one of the three coordinates is redundant. Given the other two, the unit constraint determines the third. But each star is essentially 'purely a direction' in the star tracker's reference frame. Purely a pointing vector. The image encodes a set of unit vectors pointing out of an origin in various directions. With appropriate knowledge of the star tracker's characteristics, a set of three dimensional unit vectors are immediately extracted from the image.

This parallels the nature of star catalogs. Star catalogs are collections of three dimensional unit vectors in an agreed on celestial reference frame. These days, the celestial frame is tied to the pointing directions to quasars, astronomical objects distant enough to be effectively 'fixed in space'. Fixed landmarks as it were. Star catalogs also provide names, brightnesses, etc, but here the core information is 'purely pointing direction'.

So the lost in space problem is about matching a set of unit vectors in a sensor reference frame with a set of unit vectors in a star catalog reference frame. The unit vectors can point towards any patch of directions 'on the sky'. It's really about the whole sphere of the night sky, that's one of the core elements here.

...Snip...

The answer was, no. There wasn’t an easy or obvious solution, and helping to figure out a practical method of identifying those particular stars on those particular plates was ultimately the real job. Not that an undergrad had any chance of finding a real solution. But just becoming aware of and recognizing the magnitude of the problem was a huge step forward. How are stars recognized? Humans could do it, but could an eighties computer system?

Surprisingly, though, it soon became clear that there was still no publicly-available software for the lost-in-space star identification problem. Apparently, each time star identification software had been developed, it’s been within classified or industry projects. A serious interest in star identification was probably tied to selling star trackers, and that’s become a fairly mature industry.

...Snip...

Cultural differences between aerospace and computer science quickly became apparent. Basically, networks want to be about two dimensional images, while aerospace wants to be about physical three dimensional unit vectors. What happened in practice was that a kind of image 'API' grew up organically over the unit vector geometry. This happened over a period of a few months, and a curious sequence of coincidences took place.

Low resolution makes the star identification problem more challenging and interesting. It forces use of global structures and patterns within an image, rather than localized features and heuristics. There’s simply less information available and more has to be done with less. It even suggests questions about how the human brain recognizes stars. For example, a typical high-resolution aerospace algorithm might focus on the exact separation between a pair of stars, along with the angle to a third star. That’s clearly not how the brain works. So, what's the brain in fact doing?

Focusing on lo-fi mnist-like images led to a discovery. To recognize a particular star in an image, it's helpful to shift the star to the image-center and make its presence implicit. There’s no point in including it in the image, it's effectivly redundant. What’s significant is the relative-geometry of the other stars. The target star becomes the origin of the coordinate system, and if there’s another star nearby, as often happens in a low resolution image, there’s no confusion. In practice, the effects are even nicer since, in a way, there's a 'free' extra star, and there's also less need for coordinate transformations.
