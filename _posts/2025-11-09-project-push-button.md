---
layout: post
title: "Project push button"
---

The objective here is a simple push button 'turn key and go' way to run the primordial UT Austin DECWAR and have as much fun as possible. That means a PDP-10-KL simulator running all of the original sofware from tape images, and able to build DECWAR on the fly at every boot with modifications to the original Fortran and MACRO-10 flowing in smoothly. To really have fun there have to be other players. The more the better. Robots have to be telnetting in and playing. That's done with Python. And then, even more fun, is a graphical display of the whole galaxy. Ideally with sounds as well. That's done via web browser using p5.js JavaScript. Here's where things are at the moment.

- [UT Austin DECWAR](https://gitlab.com/decwar/utexas) — pure Stone Age
- [Merely Players](https://gitlab.com/decwar/merely-players) — pure Python robots and 'cic' API
- [Galaxy](https://gitlab.com/decwar/galaxy) — pure p5.js display calling 'cic' API

How to unify these three forces? Doco. [docker compose](https://docs.docker.com/compose/)

The project push button concept is that doco is the unifier, controller, automator, and interface for casual play. Everything should be reduced as much as possible to a matter of doco usage. Of course in reality there will always be more frictions and bumps to smooth out. This is not a simple system, and on top of the three forces shown above, doco is effectively a fourth force. Why all the complexity.

For one thing, the system should transparently move across Intel, AMD, ARM, cloud, not to mention future hardware. And the usual software permutations of Linux, Windows, Mac. In particular, at the moment the system is being used on a Raspberry Pi and a MacBook. The only thing the two have in common is the three GitLab repos. Doco is available on both and used to run the game. It's now standard to have two simultaneous DECWAR games going on with ten robot players in each. One on the Raspberry Pi, the other on the MacBook.

For another thing, keeping all the forces separate is better for advancing and maintaining the code. Stone Age, Python, and p5.js are completely different planets, if not even different galaxies. There's effectively zero overlap between the three, and zero need to know about the details within the other two in order to work on one. Someone interested in the original Fortran and assembly language can put all their effort into the UT Austin repo. Another person interested in visual displays can put all their effort into the galaxy repo.
