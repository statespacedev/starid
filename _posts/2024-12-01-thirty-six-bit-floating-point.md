---
layout: post
title: "Thirty-six-bit floating point"
---

Project decomp's Fortran IV code is from the era of single precision floating point on [thirty-six bit hardware](https://en.wikipedia.org/wiki/36-bit_computing). In particular, the example results in the book are from thirty-six bit calculations. Twenty-seven bit fractional part, eight bit exponent, one bit sign. This is associated with roughly eight significant decimal digits.

To roughly align with modern hardware, thirty-two bit floating point has to be carefully enforced. There's still a difference of four bits some practical effects are expected. Here's info on modern thirty-two bit.

_In the [IEEE 754](https://en.wikipedia.org/wiki/Single-precision_floating-point_format) standard, the 32-bit base-2 format is officially referred to as binary32; it was called single in IEEE 754-1985. The IEEE 754 standard specifies a binary32 as having: Sign bit: 1 bit, Exponent width: 8 bits, Significand precision: 24 bits (23 explicitly stored). This gives from 6 to 9 significant decimal digits precision._

The effective difference is three or four bits in the significand, depending on what exactly is meant by 'explicitly stored'. Relative to roughly eight significant decimal digits for twenty-seven bits, this suggests the effects will be limited to the least significant one or two decimal digits. Six or seven significant digits should match between old and new.

Some of the effects are somewhat indirect and subtle. Rounding errors will build up quicker with increasing flops. With four fewer bits in the significand, floating point normalization will 'degrade' the least significant bits quicker. Normalization means shifting, and four more bits will be shifted into noise / entropy, effectively losing four bits on many ops. There's also greater sensitivity to subtractions involving similar values. These give results in just the least significant bits, where there are four fewer.
