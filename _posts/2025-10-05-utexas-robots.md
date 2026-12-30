---
layout: post
title: "UT Austin robots"
---

Robots in the UT Austin folder are a 'simple as possible' minimalist skeleton. The concept is that descendant code can spin off and explore various other directions. For example it's natural to picture bringing in some machine learning, but this should be in a separate 'dedicated repo' project because it's something beyond 'absolutely essential'. Another example is usage with DECWAR variants where the idea is to spin off a dedicated repo, make the minimalist skeleton go, and then extend with nice stuff only possible with the variant.

Hopefully the robots themselves can become a real frontier for exploration. On top of still very much alive hardware and code coming directly from the seventies, whole new types of descendants could evolve fifty years later that would have been pure science fiction to the original coders and players. Few would have been able to realistically contemplate using machine learning with DECWAR fifty years ago. Today it's already simplistic and obvious.

Boring 'infrastructure' stuff is corralled into main. Fun 'DECWAR specific' stuff begins with the brain. The brain kicks in and takes over once the DECWAR game command prompt is available, and only knows about giving DECWAR commands and reacting to DECWAR output.

The 'secret' here is that there's a child thread with a robot instance spinning slowly and handling telnet, TOPS-10, and pregame topics. The main thread is meanwhile listening to the keyboard. The idea is that the main thread always has to ask and wait for the child thread to take any actions, hopefully in a calm, reasonable, clean way. For shutdown, the child should quit DECWAR, logout of TOPS-10, and close the telnet connection, at which point finally both threads can exit.

A brain object is effectively a 'ship in the game'. It knows how to give commands and handle the resulting output. On top of that, it adds basic concepts of 'what to do'. This is where things get interesting. Without getting too complex and going beyond minimalist approaches, the tougher, longer surviving, and harder to beat the robots can become, the better.

