---
layout: post
title: "Project UT Austin"
---

Project UT Austin is a living time capsule of fifty-year-old hardware and software, all running on a Raspberry Pi and completely open for the explorations and experiments of all users. It's a big, many-layered, complex system, and it can hopefully converge toward modern expectations of friendliness and usability, given time and user feedback. Meanwhile, it's simply standing on the shoulders of giants as a raw, untamed time warp back to the UT Austin computation center, circa 1980. Here's some discussion around those giants, and what they mean for day-to-day life with Project UT Austin. The four 'steps' referred to here are `step1`, `step2`, `step3`, and `step4` toward the bottom of the [Project UT Austin README](https://github.com/drforbin/decwar/tree/master/utexas).

### Steps 1 and 2: Hardware

The hardware aspects are thanks to Richard Cornwell, and a useful entry point is Rich's [PDP-10 hardware repo](https://github.com/rcornwell/pidp10), and more broadly Rich's [main hardware repo](https://github.com/rcornwell/sims). Rich is a member of the [OpenSIMH steering group](https://opensimh.org/about/). Project UT Austin hardware can be a complex topic, as there were multiple generations of DEC-10 (KA, KI, KL, KS) and a zoo of attached devices. In a nutshell, it's useful to gradually become familiar with the hardware aspects of UT Austin. For digital devices, fifty years mean nothing, and at least in a digital sense the hardware is very 'real' and 'physical'.

### Steps 3 and 4: Software

TOPS-10, Fortran IV, and other necessary low-level system code comes as binary tape images via Rich's [personal website](https://sky-visions.com/dec/tops10.shtml). The way to learn about using these is by example and experimentation. Getting familiar with the system tapes is a first step to being able to modify the creation and usage of the Project UT Austin tape 'tapes/UT Austin.tap'. With that capability in hand, the next step is to be able to use the UT Austin tape to on-the-fly compile, link, and install DECWAR itself. Improving that know-how is reflected in improvements to the SIMH script [UT Austin.do](https://github.com/drforbin/decwar/blob/master/utexas/simh/utexas.do).

### On the radar

Project UT Austin relates with the higher-level [PiDP-10 project](https://obsolescence.dev/pdp10). UT Austin was directly triggered and inspired by the release of the PiDP-10 in the summer of 2024. All of the work and good spirit of Oscar, Lars, and Rich are further inspiration. Ideally UT Austin can be fully integrated within the PiDP-10 'ecosystem'. There are good questions to tackle here, especially around interactions between KA and KL SIMH executables, and also the [`pdpcontrol`](https://github.com/rcornwell/pidp10/blob/master/bin/pdpcontrol.sh) Bash script associated with the PiDP-10 package. These are simply question marks to keep on the radar and learn about along the way. One thing to keep in mind is that DECWAR requires Fortran IV, an earlier Fortran than the FORTRAN-10 commonly encountered these days. It's possible that Fortran IV integration will play a major role in the future of UT Austin within PiDP-10.
