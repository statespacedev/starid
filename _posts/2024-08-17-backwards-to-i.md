---
layout: post
title: "Square root of negative one"
---

A wheel is turning around its axle at a steady rate. The wheel's radius is one and a spot on its edge has coordinates x = cos(t) and y = sin(t). The distance of the spot from the axle is x^2 + y^2 = 1.

Rather than represent x and y separately, can they be somewhat unified? For example, a tuple (x, y). Or a vector. Or, even better, a unit-vector. Or an arithmetic expression. One possibility is x + k * y. The factor 'k' can be plus or minus itself and x - k * y is in some sense equivalent, and leads onward to writing down and contemplating some algebra.

    (x + k * y)(x - k * y) = x^2 - k^2 * y^2 

If this expression equals the wheel's radius of one, then 'k' is the square root of negative one, and the symbol 'I' has appeared as a scaling factor that 'makes the geometry work'.

This is a 'backwards' approach to what Feynman is discussing towards the [end of this chapter](https://www.feynmanlectures.caltech.edu/I_22.html). Basically, starting at the end of the chapter and 'reverse engineering' back towards the beginning.

To start at the beginning and go forwards instead of backwards, what Feynman did was to gradually and step-by-step get to an imaginary exponent. In particular, ten to the 'I' times 's', 10^is. He then noted that 10^is = x + I * y, and that 10^-is = x - I * y. He was then able to write some algebra.

    (x + i * y)(x - i * y) = x^2 + y^2 = 1

From there, he soon arrived at the final destination, after changing the base from ten to 'e'.

    e^it = cos(t) + i * sin(t)
