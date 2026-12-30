---
layout: post
title: "Troubleshooting assembly"
---

Up to eighteen DECWAR players use assembly calls to manipulate shared memory. To be specific, up to eighteen TOPS-10 jobs (processes) have fortran10v6/fortraniv/F66 code calling MACRO-10 code that manipulates a single set of words (addresses) in DEC-10 core memory.

- There are some crashes to deal with
- What's the most effective way for a beginner to approach this situation?
- One possibility is to simplify things as much as possible

Replace the players with robots. No drops, hangups, or sudden exits from the game. Where it makes sense, limit or deactivate code for handling connectivity and continuity, of which there is plenty from compuserve for their dialup customers. Then base everything around a smooth and friendly stream of commands from a limited vocabulary. 'move' and 'tell' primarily. Some 'list' and 'time'. A bit of randomness around the exact timing of the commands, the 'move' direction, the 'tell' messages.

At the moment things work well enough if the robots don't use the 'tell' command. This suggests, focus on what's happening inside the 'tell' command and try to make things work well enough with it active as well. Things have been simplified to the point where they can work ok, but it's on the edge. In fact, the 'tell' command can be active as long as there's not 'many' robots. It's both the 'tell' commmand and many robots that push it over the edge. This suggests that 'system load' is involved, whether via number of robots, frequency at which they send commands, types of commands, etc.

Meanwhile, the locking code is fundamental, so also simplify there and make it as stripped down and well understood as possible. If locking can possibly work without a particular line of code, comment it out. If not forced to bring it back, leave it out.
