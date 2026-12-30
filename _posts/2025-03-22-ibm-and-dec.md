---
layout: post
title: "IBM 7094 and DEC-10"
---

Parallel SIMH Fortran workflows for the 7094 and the 10 are taking shape and it's a good time to step back and look at them side-by-side. These are both big iron mainframe systems that were dominant and standard setting. They're both thirty-six bit, and so interwoven with the tail-end of the history of punchcards. Hollerith's paper cards transmuted into six bit bcd binary-coded decimal characters, aka 'six bit ASCII'. Six bit characters are ultimately the root explanation for the thirty-six bit mainframes. Six divides evenly into thirty-six, not thirty-two.

The 7094 roughly associates with a period around 1960, the 10 with a period around 1970. More exactly, something like 1957 to 1969 for the 7094, and 1966 to 1983 for the 10. In any case, the overall feel and 'spirit' of the 7094 is firmly 1957, rand/sac, industrial. An altogether different feel and spirit surrounds the 10. The traditional 'batch' versus 'interactive' divide is part of it. A big part of that story is shaped by the physical hardware available in the two different time-frames. That's becoming readily apparent in the two SIMH Fortran workflows.

The tape drives of a 7094 are prominent in photos. Maybe even iconic. Ten or more refrigerator-sized cabinets in a row with twin 'owl eyes' tape reels staring from each. The root explanation here, is that a tape was a 'file'. One continuous stream of bcd characters read both backwards and forwards. Ten tape drives are effectively the entire 'file system' of a 7094. Ten files!

By the time of the 10, a tape contained multiple files and the concept of a 'file system' had taken modern form, with six character file names and file suffixes such as .for, .txt, etc.

This is an aspect of the change in 'feel'. The concept of a 'file system' had appeared, and was tied to the spread of disk based near-line storage. With the 7094 around 1960, drum memory was probably most common after tape. There was no need for a conceptual file system. Files were concrete physical tapes. Any system of files would simply be a pile of tapes or a group of operating tape drives. The 7094 would boot IBSYS from one tape.

By the 10 and 1970, disks were not only standard, it was even normal and expected that a 10 would boot TOPS-10 from disk. Tape had become secondary and was on its way to becoming a 'backup' for disks. Disks contained files, structured in an overall 'file system', and so tapes now did as well.
