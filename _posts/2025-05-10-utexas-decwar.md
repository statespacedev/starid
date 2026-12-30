---
layout: post
title: "UT Austin DECWAR"
---
Thanks to Merlyn Cousins, there's a [working decwar](https://github.com/drforbin/decwar). It's a little different than the primordial UT Austin DECWAR however. [project utexas](https://github.com/drforbin/decwar/tree/utexas/utexas) is about reconstruction of the original, converging nearer and nearer towards the primordial code and effectively going backwards in time. If a copy of the original code is discovered, it will hopefully match closely with the UT Austin reconstruction.

The first reconstruction concerns where the game is installed. At UT Austin the players typed 'r gam:DECWAR' and the virtual device 'gam:' was assigned to ppn [5,30]. The install involved commands like 'copy [5,30]DECWAR.exe<055>=[10,7]DECWAR.exe' and 'assign gam: dskb:[5,30]'. The tape contents were originally copied into [10,30] and compiled and linked there, you can see that in this [primordial tape listing](https://github.com/drforbin/decwar/blob/master/utexas/utexas23-reconstruction/hlp/DECWAR.TAP). For now, Project UT Austin is using [10,7] as it matches with install scripts for Fortran, Kermit, etc in the UT Austin SIMH folder.

Compuserve changed the target install directory. They had players coming from various host machines across their network. They brought the players to a central machine with the game installed in [1,27] using commands like 'copy [1,27]DECWAR.exe<055>=[10,7]DECWAR.exe'. The players effectively did 'r [1,27]DECWAR', without a virtual device like 'gam:'.

It's a bit amazing and not completely clear yet why changing this back was so straightforward. Problems were expected because compuserve additions to the source code do in fact reference [1,27]. It's possible that the current TOPS-10 configuration in Project UT Austin has something to do with it. It's suspected that the monitor security system is in some sense not fully activated. Parts of rcornwell's baseline SIMH scripts were intentionally left off for a more 'tmp/dev' environment. The objective is not a production TOPS-10 environment, rather a more loose and free sandbox. Maybe that's why install in [5,30] 'just works'?

The second reconstruction is even more amazing. At UT Austin there were up to eighteen players. This is also what players at the southwest Texas state university computation center, San Marcos Texas, saw circa 1983 and 1984

                 Federation ships               Empire ships
                 ----------------               ------------
                    Excalibur                     Buzzard
                    Farragut                      Cobra
                    Intrepid                      Demon
                    Lexington                     Goblin
                    Nimitz                        Hawk
                    Savannah                      Jackal
                    Trenton                       Manta
                    Vulcan                        Panther
                    Yorktown                      Wolf

Compuserve changed that to ten players, effectively halving the resources used. Since DECWAR lives in both high and low segment core memory, that was probably a serious concern for their commercial production environment.

The reconstruction was straightforward again, and worked on basically the first try. UT Austin DECWAR has eighteen ships and players can again captain 'the buzzard'!
