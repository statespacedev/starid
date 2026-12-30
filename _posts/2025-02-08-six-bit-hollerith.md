---
layout: post
title: "Six-bit and Hollerith"
---

[Six bit character codes](https://en.wikipedia.org/wiki/Six-bit_character_code#Types_of_six-bit_codes) are a distinguishing characteristic of fifties and sixties computing. PDP-10, IBM 7094, and F66 in particular. Six bit leads directly back via [bcd](https://en.wikipedia.org/wiki/BCD_(character_encoding)), [mag tape](https://en.wikipedia.org/wiki/IBM_7-track), and [punchcards](https://en.wikipedia.org/wiki/Punched_card) to [herman hollerith](https://en.wikipedia.org/wiki/Herman_Hollerith). For F66 code, an associated distinguishing characteristic is [hollerith constants](https://en.wikipedia.org/wiki/Hollerith_constant). If it's got seven or eight bits for more than sixty-four character symbols, or the 'character' data type, it's too new for projects simplex, inverse, and algebra. Amusingly, it's still possible to encounter six bit in modern systems. Maritime ais radio messages are a [good example](https://gpsd.gitlab.io/gpsd/AIVDM.html#_ais_payload_data_types).

For project simplex, the objective is to use F66 on PDP-10 and IBM 7094 to do a simplex solve using the original 1953 pfi product form of inverse. This means hollerith constants in the F66 code. And with the 7094 it should hopefully mean an F66 source deck on SIMH emulated punch cards and storing eta vectors on SIMH emulated mag tape, as described [here](https://statespace.dev/basis-inverse.html).

The essential fact of the era was punchcards and the large installed base of card punching and reading hardware. IBM bcd six bit was an adaption of punchcard hardware's hollerith codes. In a nutshell, punchcard hardware was the iron fact of reality, and drove the six bit character codes. This was memorialized in Fortran up through F66 by the term 'hollerith constant'.

Here's a way to think of the combination 'hollerith' and 'constant'. At the time, a Fortran program was a deck of punchcards. Period. Hardware for punching and reading cards was what there was. A card represented a 'line' of the program. A certain card xyz could contain some 'constants', simple 'concrete facts'. These constants were made up of hollerith codes, which could be punched on a card. In some sense, a hollerith constant is a 'virtual punchcard'. Card xyz can contain 'virtual cards' treated as 'concrete facts' by the Fortran compiler.


