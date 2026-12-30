---
layout: post
title: "Life before terminals"
---

The pre terminal era reached its apogee with the IBM 7094 around 1960. This was the golden age of tape. By the DEC-10 and 1970, interactive visual terminals were normal and expected. Similar can be said of disks and file systems. Tape played the roles that would soon come to be associated with terminals and disks.

This all soon becomes clear when actually coding on the 7094. The 7094 manual discusses tape insistently. There's not a single mention of interactive terminals, because they didn't yet exist. The closest thing at the time was the sage console and its offspring the PDP-1 console, and they were still far from evolved into what could be associated with a modern terminal.

So what's coding with the 7094 and tape actually like? It's about using the 7094 data channels to move thirty-six bit words between core memory and sequential records on tape. A standard situation is that each word is composed of six six-bit bcd characters, 'six-bit ASCII' roughly speaking, and that's assumed true for this discussion.

A central concept here is that the core memory is shared by separate processes / processors. Core memory is valuable so shared, not divided, between the CPU and tape drives. The data channel is a way for them to communicate with each other. The CPU executes ops at core memory location xyz that use the data channel to tell a tape drive to look in core memory location abc. The tape drive begins executing the ops it finds at location abc. Meanwhile, the CPU has gone onward and is executing its next ops over at xyz.

The ops the tape drive finds at location abc are roughly 'grab the word at location ijk and write it on tape', or 'read a word from tape and put it at location ijk'. Because core memory location ijk is always involved, thirty-six bit words are central. They're the structural foundation of the core memory, and therefore of the tape and tape drive.

The challenge is to have the proper bits in the word at core memory location ijk. The overall feel is relatively low level. Bit shifting, masking, and packing become important. As usual for thirty-six bit systems, the bits are normally represented in octal notation. Twelve octal values per word, six pairs of octals for bcd characters. The system monitor / os does provide important software ops to help, on top of the builtin hardware ops. These are termed pseudo ops in 7094 IBSYS, muuo's in DEC-10 TOPS-10. The IBSYS pseudo ops are oriented around bit packing, while the TOPS-10 muuo's cover character and line interactions with terminals. This represents an important advantage of Fortran. The same Fortran code for writing and reading should work on both 7094/IBSYS and DEC-10/TOPS-10, while the underlying lower level ops are completely different.
