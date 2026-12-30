---
layout: page
title: About
---

## Links

- [GitHub repository](https://github.com/statespacedev/starid)
- [LinkedIn profile](https://www.linkedin.com/in/noahhsmith)

## Recommended Reading

- [The Soul of a New Machine](https://en.wikipedia.org/wiki/The_Soul_of_a_New_Machine), one of the best books about computers ever written?
- [Showstopper](https://www.goodreads.com/book/show/1416925.Show_Stopper_), a kind of follow-on to *The Soul of a New Machine*, with more context around DEC and its legacy in Windows NT.
- [The Brain Makers](https://www.goodreads.com/book/show/37650691-the-brain-makers), excellent context around Project UT Austin, Austin, MCC, and related history.
- [Where Wizards Stay Up Late: The Origins of the Internet](https://www.goodreads.com/book/show/281818.Where_Wizards_Stay_Up_Late), context around UT Austin, DEC-10, and ARPANET.
- [The Chip: How Two Americans Invented the Microchip](https://www.goodreads.com/book/show/543704.The_Chip_), lots of information about Texas Instruments and MCC.

## About the Project

This has been a hobby project for well over three decades. The codebase and discussions shared here grew over time. The project was originally documented with Python and Sphinx; it is now published as a static site with GitHub Pages and Jekyll.

### The "Lost in Space" Problem

[Aerospace photos](https://photos.app.goo.gl/ifuTJUNsaRJK21E79){:target="_blank" rel="noopener"}

A vehicle in deep space accidentally tumbles out of control, loses power, and goes into a 'safety mode'. Later, emergency systems regain power and stop the tumbling. The vehicle's star tracker captures an image. An onboard computer must match the stars in that image with entries in a star catalog. From those matches, it can determine the vehicle's orientation in space.

The essence of the problem is not two-dimensional images; it is three-dimensional unit vectors. For unit vectors, one of the three coordinates is redundant: given the other two, the unit-length constraint determines the third. Each star is essentially a direction, or pointing vector, in the star tracker's reference frame. The image encodes unit vectors pointing out from an origin in different directions. With appropriate knowledge of the star tracker's characteristics, those vectors can be extracted from the image.

This parallels the nature of star catalogs: they are collections of three-dimensional unit vectors in an agreed-upon celestial reference frame. Today, that frame is tied to the directions of quasars, astronomical objects distant enough to be effectively fixed in space. They are fixed landmarks, as it were. Star catalogs also provide names, brightnesses, and other information, but the core data here is pointing direction.

The Lost in Space problem is about matching a set of unit vectors in a sensor reference frame with a set of unit vectors in a star catalog reference frame. The vectors can point toward any patch of the sky; the problem concerns the entire celestial sphere.

The key characteristics for matching these sets of unit vectors are their angular separations. Those separations connect directly to a core operation in numerical computing: the dot product, which sums the products of vector components. Because angular separations describe the relationships between pairs of unit vectors, the focus becomes pairs of star vectors and then triplets of pairs. It is a bit of linguistic abuse, but triplets of pairs can be thought of as triangles, and pairs as their sides.

### Early History

Key elements of the Lost in Space problem are an automated star tracker mounted on a vehicle, images of the night sky, star catalogs for interpreting those images, and computing to bring them all together. The earliest appearance of these elements seems to be Project FEBE in 1948, immediately after World War II. This may have been the earliest point when both the sensing and computing were available and there was sufficient motivation to make the attempt. Those motivations concern inertial guidance and navigation and connect with a range of fascinating topics. To reduce distractions, this account stays focused on the Lost in Space problem, star trackers, and the night sky. Inertial sensors generally provide foreknowledge of what part of the sky is in view, which is the opposite of a pure Lost in Space solution.

Early systems, such as Project FEBE, generally locked on to and tracked single stars. A true Lost in Space system needs an imaging star tracker with a CCD-style pixelated sensor; those became available in the 1970s and 1980s. A related problem arose earlier: interpreting photographic plates from astronomical telescopes. One example is the asteroid problem.

Reflected sunlight from asteroids is dim because of their small size and distance, so large telescopes are needed to gather enough light. The resulting images cover a relatively small patch of sky and contain many faint stars - a smaller and fainter patch than is normally visible to the naked eye. The question is: which star-catalog entry corresponds to a faint star in an asteroid image? In the Lost in Space problem, the field of view and star brightness are relatively large, limiting the number of potential stars to thousands. For the asteroid problem, the smaller field of view and fainter stars increase that number to tens of thousands or more. At the same time, the telescope's pointing is known, so the effective star catalog can be reduced to dim stars near its pointing vector.

### 1990

[Photos from 1990](https://photos.app.goo.gl/vKBxieTbwsbmshCg8){:target="_blank" rel="noopener"}

Summer 1990: the University of Texas at Austin Astronomy Department. The Hubble Space Telescope had recently reached orbit, and the Berlin Wall had fallen. Rent was less than two hundred dollars a month, just a short walk north of campus. The eighty-three-year-old landlady, a friend of LBJ and John Connally, Mrs. Zively, lived directly overhead. Mobile phones, notebook computers, and the Web were still somewhere over the horizon; home Internet meant a dial-up modem connected to a university access point.

Since the previous fall, work had meant joining the Hubble Space Telescope astrometry team, with members from the Astronomy Department, McDonald Observatory, the Aerospace Engineering Department, the Center for Space Research, the European Space Agency, and its Hipparcos project. Paul Hemenway, an astronomer involved with all those organizations, was a mentor and friend. Life on the top three floors of RLM, the Physics, Math, and Astronomy Tower, was special. High above Austin's green treetops, looking west to the Hill Country, it was a quiet and mellow time. A hippie vibe permeated the scene. Wheatsville Food Co-op, a few blocks away, still felt like the 1970s, which weren't so long ago after all.

Hubble required extremely stable pointing to minimize motion smear in its images. Three optical interferometers were mounted on robotic arms in the Hubble's focal plane to provide feedback to the pointing-control system. These Fine Guidance Sensors (FGS) were a cutting-edge solution for the 1970s and 1980s, blending analog and digital technology. Exact on-orbit calibrations were needed to make the complex system work as intended.

Asteroids were the calibration targets. Work by McDonald Observatory and CSR on Hubble FGS calibration became part of the Texas Minor Planet Project. Researchers in astronomy and aerospace refined asteroid orbits until predicted positions and motions provided ground-truth references for comparison with Hubble observations.

The primary tools were a DEC VAX/VMS cluster at CSR, the Astronomy Department's VAX running BSD Unix, early Sun workstations, and the 82-inch telescope at McDonald Observatory. Given enough time, the telescope could image asteroids onto glass photographic plates. A Data General Nova minicomputer and a suitcase-sized Cassegrain camera were used for the long exposures needed to gather enough light from these dim objects.

Another piece of custom analog hardware was the image dissector, used to lock on to and track a guide star. It was a large photomultiplier tube attached to the side of the camera, a bit like an oil filter. Its circular field of view was divided into four quadrants. After a guide star was manually centered and the closed-loop control system activated, the camera shifted every second with a loud mechanical knock to keep the star centered. On a green phosphorescent screen, a fuzzy spot bounced nearer to and farther from the center of the crosshairs.

An observing night began a few hours before sunset. The minicomputer and its control programs had to be started in the telescope control room, which circled the building beneath the telescope floor. From the catwalk at the base of the dome, there was a spectacular view of shadows spreading across the high desert from the mountains. Obsolete computers and mysterious hardware crowded the dark corners of the control room. The curving walls, low ceiling, red LEDs, and glowing CRT terminals completed the brooding sci-fi ambience.

A stack of white envelopes, each containing a glass photographic plate, waited on a desk. A command-line program on the Nova generated telescope-pointing information for a list of asteroids. Using this minicomputer was probably my last serious contact with large eight-inch floppy disks, already a vanishing breed by the late 1980s. After jotting down notes for the planned observations, we carried the plates up into the dome. It was pitch-black except for clouds of stars in the open slit, with the telescope looming overhead.

Care was needed while climbing the stairs onto the circular telescope floor. The floor rose and descended to stay near the camera as the telescope moved, and it was easy to step into thin air in the dark, high above the dome floor. The massive telescope base and attached camera hung at eye level. Sliding out the plate-holder cover revealed a rectangular frame of stars, with the silhouette of the secondary-mirror housing and its support struts high above.

McDonald maintenance staff had mounted the camera and connected power cables, but fine-tuning was always needed, and the telescope itself had to be focused by adjusting the secondary mirror. A rocker switch on the hand controller moved the secondary inward or outward. The exact determination of focus was old-school: it used a knife edge.

In the telescope's focal plane, all the light from a star converges at a single point. When a knife edge cuts through that point, the star's light is cut off instantly. If the knife edge dims the star gradually, the secondary mirror needs adjustment. The point of instant cutoff had to align with the photographic plates in the camera, so a special metal frame with a straight knife edge was fastened into the plate holder.

If there was a bit of spare time, the knife-edge frame could be replaced with a frame holding 'the eyepiece'. This was a glass lens about the size of a small flower vase and heavy enough to require both hands to lift. Peering inside, the eye saw vivid red or green colors in nebulae - much like the popular photos.

Once the telescope was ready, camera configuration came next. The telescope's small field of view meant high magnification, so asteroids moved significantly relative to background stars over about ten minutes. Each asteroid was different, and its orbital characteristics had to be considered. The minicomputer had already calculated the direction and rate of relative motion. The camera body was then rotated in its mounting and programmed to move at the asteroid's apparent rate, making the target appear motionless.

The rear surface of the image dissector was a round CRT screen divided into four quadrants. Light from a star cascading through the photomultiplier tube formed a green glow on the screen. A guide star near the asteroid was centered on the screen. With the tracking loop activated, the camera position was updated every few seconds with a mechanical click, keeping the star centered.

An asteroid exposure usually began with guide-star tracking. The steady clicking of the tracking loop then went silent during asteroid tracking, as asteroid light built up a darker spot on the photographic plate. Guide-star tracking then resumed. Stars appeared as dumbbell shapes, with two circular peaks connected by a trail; the asteroid appeared as a trail with a circular peak at its midpoint. These shapes became visible the next day, after the plates were developed. Each plate had many dumbbell-shaped stellar trails, short or long and thick or thin, and a single UFO-shaped asteroid image at its center.

Reducing the glass plates to digital data, and then improving the asteroid orbital parameters followed over the next weeks and months - this all took place back in Austin, where the Center for Space Research and Aerospace Engineering Department became involved - their expertise in orbit determination played an important role in the Hubble astrometry team. The space age was roughly thirty years old at the time, and members of its first generation led the Center for Space Research - Ray Duncombe, Byron Tapley, and Bob Schutz.

First, the plates had to be measured using a scanner and minicomputer in the scanning room, hidden behind a nondescript door in the Astronomy Department library on the fifteenth floor of Robert Lee Moore Hall, better known simply as RLM. Many hours passed in the scanning room. It was a meditative kind of place, cool and dark, with a steady drone from electronics fans. The long back wall was covered with cabinets containing thousands of glass plates, including historic survey plates from Palomar and the European Southern Observatory, alongside many plates from McDonald.

Black plastic sheets from ceiling to floor formed a kind of cave in the back half of the room, where the PDS microdensitometer sat. This machine mechanically scanned photographic glass plates, an interesting time capsule of analog-era technology. Light from a bulb was focused into a beam that passed through a mechanically driven stage with position encoders. A photometer below the stage measured the transmitted intensity as the stage moved in a raster pattern. A very early, mini-fridge-sized, rack-mounted Sun workstation sampled the photometer and encoders.

May or June 1990 was the first observing run at McDonald. The astronomers discussed serious problems with Hubble that were repeatedly making headline news. There was still much discussion of the high-gain antennas because news of the catastrophic primary-mirror error had not yet leaked out. Overhearing the veterans at McDonald was an early revelation about the realities of science and technology. The real world seemed different from popular science coverage.

It was an eight-hour drive from Austin to West Texas. We spent three or four nights making plates with the telescope, then drove back to Austin. The Texas summer heat was just beginning to intensify, so after a sweltering walk to RLM it was nice to settle into the cool darkness of the scanning room. The little apartment at Mrs. Zively's house could be uncomfortably warm during the day, even with the air conditioning running full blast.

The plates were roughly the size and shape of writing paper. The glass was fairly thin and fragile. Held up against a background light, the star and asteroid trails appeared as small dark smudges. With a plate secured to the PDS scanning stage, dull black trails of photographic emulsion were obvious across its surface. The workstation's control software had to be told which trails to scan.

This meant moving the scanning beam around the plate, manually steering the stage and noting coordinates. At the top of the PDS, roughly at eye level, a circular glass screen showed a magnified image of the plate illuminated by the beam. Individual grains of photographic emulsion were visible; near a star trail, the beam appeared as a fuzzy black worm. Two finely geared knobs adjusted the stage, and two sets of red LEDs on the PDS console showed the beam's coordinates. The corners of a rectangle around a star trail defined a raster scan and were entered manually at the workstation keyboard.

The workstation was a tall rack in the back-right corner, holding an early Sun Microsystems box about the size of a mini-fridge. A table beside the rack held an extremely heavy CRT monitor showing one of the first primitive Unix graphical user interfaces, SunView, a competitor to the X Window System. The machine already felt obsolete, from an earlier era. The hardware seemed ponderous and heavy, as if made from scrap steel in an old-school factory - probably not far from the truth.

A scanning session created a set of digitized raster files, one for each trail scanned by the PDS, and archived them on 9-track, half-inch tape. A good plate with many stars might produce thirty to fifty files in the workstation's file system. They were then written to tape using its sibling on the sixteenth floor, which had the tape drive.

The shift from analog to digital took place in the 1970s-style electronics connecting the PDS to the workstation. A few days after scanning those first plates, Paul and Ray Duncombe discussed the next steps in WRW, the aerospace building. It was a short walk from RLM to WRW, beneath the usual hard blue Texas summer sky, dotted with little white clouds and a blazing Sun. Sweat began running just seconds after stepping outside the air conditioning.

During that short walk, lightning struck - exactly which stars were on those plates? How could those stars really, in practice, be identified, in order to determine the position of the asteroid? Was there a program on the astronomy or aerospace computers to do that?

The answer was no. There wasn't an easy or obvious solution. Helping to find a practical method for identifying the stars on those plates was ultimately the real job, though an undergraduate had little chance of finding a complete solution. Simply recognizing the magnitude of the problem was a huge step forward. How are stars recognized? Humans could do it, but could a computer from the 1980s?

### 2003

[Photos from 2003](https://photos.app.goo.gl/ng8Nbxra2RYrbeWA7){:target="_blank" rel="noopener"}

Thirteen years later, work for the coming eleven years was with Bob Schutz and the ICESat group, directly within the Center for Space Research. The focus was on star trackers, modern descendants of maritime sextants for celestial navigation, and inertial sensors, often referred to simply as gyros.

The problems, once again, concerned images containing a scattering of unknown stars. Within aerospace, it’s a classic problem - the 'lost in space' problem. Given an image of some stars, exactly which stars are they?

Aerospace has its own perspectives, culture, and tools - astronomers don’t generally think in terms of three-dimensional unit vectors, rotation matrices, quaternions, and vector-matrix notation. It was very quickly apparent that the concerns and methods in aerospace were more widely applicable and practical than those in astronomy, bringing together optimization, control, data fusion, high-performance computing to solve practical real-world problems.

Within weeks of beginning, star identification was again one of the top concerns - and once again the first question was whether a practical solution was already available. Pete Shelus from the Hubble astrometry days was an important member of the ICESat group and pointed out useful directions. There was a strong sense of continuity and awareness that here was a problem that really needed addressing. The obvious differences now were that computing hardware was more powerful, and digital imaging had become standard. There was no longer an analog to digital divide to cross, everything was already in binary.

ICESat's control system usually made it straightforward to predict which stars each image contained. This was not obvious at first, and it took effort to understand the data coming from the spacecraft. There were four star imagers and three different types of hardware onboard, all sampling at ten hertz or more. These were classic 1980s star trackers and did not provide star identifications. Higher-frequency angular-rate data from the inertial unit and tracking data from the control system also made it possible to estimate a pointing vector for each star image.

It was usually enough to check whether star images with appropriate brightnesses were near their predicted positions. Brightness information tends to muddy the star identification problem because it’s relatively difficult to measure and predict for a particular imager. Images have better geometric information than brightness information. An astronomer interested in star brightness does photometry with dedicated sensors, not with imagers.

Another check on star recognition was whether angles between observed star pairs matched predictions. One of the first objectives was to model systematic errors in these angles using flight data. Focusing on star pairs was a step toward star triangles, and the core of Project StarID formed at this time. At Pete's suggestion, there was some discussion with Judit Reese in the Astronomy Department. An early SourceForge project and collaboration with undergraduates followed around 2004 to 2006. This was the pre-Git era; SourceForge used CVS and SVN, and Git was being created to replace CVS, SVN, SourceSafe, and other version-control systems.

There is a fascinating, though relatively small, literature on star identification and related topics. By World War II, many large aircraft had an upward-facing bubble window through which a navigator could make stellar observations. After the war, computing and imaging automated the process.

The Cold War brought new motivations for this technology. Hollywood tales of spies and gyros made people uneasily aware of guidance systems. While most of the massive efforts went into integrated circuits and inertial guidance sensors, automated star tracking quietly matured in parallel. Star trackers are critical for spacecraft and are also used on high-altitude aircraft and missiles. The classical period ran from the 1960s through the 1980s, when digital systems made automation practical.

Surprisingly, though, it soon became clear that there was still no publicly available software for the lost-in-space star identification problem. Apparently, each time star identification software had been developed, it’s been within classified or industry projects. A serious interest in star identification was probably tied to selling star trackers, and that’s become a fairly mature industry.

### 2016

[Photos from 2016](https://photos.app.goo.gl/z54G7X9dEop1e81y6){:target="_blank" rel="noopener"}

Another thirteen years passed. Excitement was growing again around neural networks and new hardware, especially at Google, which had just open-sourced TensorFlow. This was a curiosity, since the AI winter following the 1980s was still fresh in mind. CSR's offices were in the building built especially for [MCC in Austin](https://en.wikipedia.org/wiki/Microelectronics_and_Computer_Technology_Corporation), which was said to have had the world's largest concentration of Lisp machines.

For a number of reasons, it was clearly time to tackle the Lost in Space problem directly, using geometric and network methods in parallel where possible. The concept was to start from scratch as an open-source GitHub project, integrating TensorFlow from the beginning. This meant working in C++ with Eigen and Python with NumPy.

The only external input was a list of star positions. NASA's SkyMap star catalog was an ideal source: it was created specifically for star trackers and was important to ICESat. There was also some collaboration with the SkyMap team.

When Hubble was launched, one of its early problems was bad guide stars. As part of the overall Hubble recovery effort, NASA pushed SkyMap forward as an improved description of the sky, as seen by standard star trackers. One side effect of all that was that a small number of people came to be involved with star trackers and star catalogs. Some of those people played a role in what happened with ICESat.

SkyMap is simply a list of star positions, so how does one generate a star image? The core problem is searching for neighbors of an arbitrary point on a sphere. For example, given a list of points on Earth, which points are near a particular latitude and longitude? Common approaches divide the sphere into tiles, transform and subdivide it, or use a 'square sky'.

A more dynamic and flexible approach was published by Daniele Mortari. It’s related to lookup and hash tables, with some interesting quirks. It starts off by viewing stars as unit vectors with three coordinates, each between plus-one and minus-one. The idea is to search for stars within a small range around each coordinate. There are three thin rings on the sky, one around each coordinate-axis. The stars inside the small region where the rings intersect are 'near the target'. This is three independent searches for small ranges of values, followed by an intersection of the results.

Each search is performed on a separate precomputed key-value table. The sorted keys are from plus-one to minus-one. Values represent star labels. Performance can be improved by fitting a curve to the sorted keys, then using it to calculate the bounding lower and upper indexes into the table. This creates something like a range search hash-table, with the fitted curve acting as a 'range hash function'.

Cultural differences between aerospace and computer science quickly became apparent. Basically, networks want to be about two-dimensional images, while aerospace wants to be about physical three-dimensional unit vectors. What happened in practice was that a kind of image 'API' grew up organically over the unit vector geometry. This happened over a period of a few months, and a curious sequence of coincidences took place.

Standard 1990s star-tracker images were eight degrees by eight degrees - 28,000 arcseconds per side, roughly sixteen times the apparent diameter of the Moon. The Hello World problem in neural networks, MNIST, was standardized in the late 1990s using data files and images with 28 pixels per side. Adapting those standards resulted in star images with thousand-arcsecond pixels. At first, actual MNIST data files were overwritten with star images and fed into standard network processors. Gradually, additional advantages became apparent beyond data-file-format compatibility.

The effects go much deeper than merely nice rounding properties. They effectively mean low-resolution images, comparable to those from a toy camera or a blurry mobile phone. By comparison, real star-tracker images can involve sub-arcsecond resolution. In the lingo of Austin's 1990s garage-rock punk scene, these MNIST-style star images are 'lo-fi'. Usually a good thing - keeping it real.

Low resolution makes the star-identification problem more challenging and interesting. It forces the use of global structures and patterns within an image rather than localized features and heuristics. There is less information available, so more has to be done with less. It even raises questions about how the human brain recognizes stars. A typical high-resolution aerospace algorithm might focus on the exact separation between a pair of stars and the angle to a third star. That is clearly not how the brain works. So what is the brain doing?

Focusing on lo-fi MNIST-like images led to a discovery. To recognize a particular star in an image, it's helpful to shift the star to the image center and make its presence implicit. There’s no point in including it in the image; it's effectively redundant. What’s significant is the relative geometry of the other stars. The target star becomes the origin of the coordinate system, and if there’s another star nearby, as often happens in a low-resolution image, there’s no confusion. In practice, the effects are even nicer since, in a way, there's a 'free' extra star, and there's also less need for coordinate transformations.

All the way back to ninety, it was clear that the shapes of triangles formed by a star field can be used to identify the stars - and that iterative and even recursive processes could be involved. But once triangles come in, they tend to multiply, which seems uncomfortable - where does it end? Skipping ahead to the answer, enlightenment arrives with a simple restatement of the lost-in-space problem.

_Start with a set of candidate star identities, then iteratively set aside those that can’t be correct, until only one remains._

It’s brute force, and deeper insights are likely possible, but the main thing is - it works.

Between the star-level and triangle-level is the pair-level. In practice, it’s the fundamental structural unit. Pair-level 'sides' make up the triangles. Soon after code for MNIST-style star images came code for star pairs separated by less than eleven degrees on the sky. This was the fourth use of the key-value table described above, to represent nearly one million pairs as angles and member star identifiers.

The initial concept was to focus on groups of four stars instead of three. Adding a fourth star to a triangle provides significantly more information - six edges instead of three, with a shared pair between the two triangles. The candidate stars for both triangles have to agree on that shared pair. At low resolution, however, this is less useful than it sounds: too many pairs meet the constraints. A low-resolution shared pair does not provide enough unique information; it is too ambiguous. In other words, many triangles in the sky look similar at low resolution.

Eventually, the concept of the shared-pair became the real focus. Any pair of stars can be a shared-pair parent of many child-triangles. With the target star implicit in the center of an image containing ten other stars, there are ten shared-pairs that include the target star. Each of these is the parent of nine child-triangles.

### StarID

- **1977** - *Star Pattern Recognition for Real-Time Attitude Determination* - Junkins ([PDF](papers/1977%20junkins.pdf))
- **1986** - *A Pattern-Matching Algorithm for Two-Dimensional Coordinate Lists* - Groth ([PDF](papers/1986%20groth.pdf))
- **1989** - *A Star Pattern Matching Algorithm for Autonomous Attitude Determination* - Bezooijen ([PDF](papers/1989%20bezooijen.pdf))
- **1993** - *Pattern Recognition of Star Constellations for Spacecraft Applications* - Liebe ([PDF](papers/1993%20liebe.pdf))
- **1997** - *A Grid Algorithm for Autonomous Star Identification* - Padgett ([PDF](papers/1997%20padgett.pdf))
- **1997** - *Star Identification Using Neural Networks* - Lindblad and Lindsey ([PDF](papers/1997%20lindblad.pdf))
- **1999** - *SkyMap Specification* - Sande and Ottenstein, NASA technical report ([PDF](papers/1999%20skymap%20a.pdf))
- **2004** - *The Pyramid Star Identification Technique* - Mortari, Samaan, Bruccoleri, and Junkins ([PDF](papers/2004%20mortari.pdf))
- **2006** - *Non-Dimensional Star Identification for Uncalibrated Star Cameras* - Samaan ([PDF](papers/2006%20samaan.pdf))
- **2006** - *The Quest for Better Attitudes* - Shuster ([PDF](papers/2006%20shuster.pdf))
- **2008** - *An Analytic Approach to Star Identification Reliability* - Kumari and Mortari ([PDF](papers/2008%20kumari.pdf))
- **2009** - *A Survey on Star Identification Algorithms* - Spratling ([PDF](papers/2009%20spratling.pdf))
- **2012** - *An Autonomous Star Identification Algorithm Based on the Directed Circularity Pattern* - Xie ([PDF](papers/2012%20xie.pdf))
- **2012** - *Star Identification Using Delaunay Triangulation and Distributed Neural Networks* - Miri and Shiri ([PDF](papers/2012%20miri.pdf))
- **2013** - *Analysis of Star Identification Algorithms Due to Uncompensated Spatial Distortion* - Bratt ([PDF](papers/2013%20bratt.pdf))
- **2014** - *A Brightness-Referenced Star Identification Algorithm for APS Star Trackers* - Zhang ([PDF](papers/2014%20zhang.pdf))
- **2014** - *STARS: A Software Application for the EBEX Autonomous Daytime Star Cameras* - Chapman ([PDF](papers/2014%20chapman.pdf))
- **2015** - *An Autonomous Star Identification Algorithm Based on One-Dimensional Vector Pattern for Star Sensors* - Luo ([PDF](papers/2015%20luo.pdf))
- **2020** - *A Survey of Lost-in-Space Star Identification Algorithms Since 2009* ([PDF](papers/2020%20review.pdf))

### ICESat

- **2017** - *Effect of Sunshade Performance on ICESat-2 Laser Reference Sensor Alignment Estimation* - Patel, Smith, Bae, and Schutz ([PDF](papers/2017%20aas.pdf))
- **2014** - *Laser Reference Sensor Alignment Tracking and Star Observations* - Smith, Bae, and Schutz ([PDF](papers/2014%20jsr%20c.pdf))
- **2014** - *Laser Reference Sensor Alignment Estimation Using Star Observations* - Smith, Bae, and Schutz ([PDF](papers/2014%20jsr%20b.pdf))
- **2014** - *Laser Reference Sensor Alignment Estimation Using Reference Signal Observations* - Smith, Bae, and Schutz ([PDF](papers/2014%20jsr%20a.pdf))
- **2013** - *NASA ICESat-2 Pointing Knowledge* - Smith, Bae, and Schutz ([PDF](papers/2014%20nasa%20icesat%20b.pdf))
- **2012** - *NASA ICESat-1 Pointing Knowledge* - Bae, Smith, and Schutz ([PDF](papers/2014%20nasa%20icesat%20a.pdf))
- **2011** - *Improved Star Tracker Instrument Magnitude Prediction from ICESat Flight Telemetry* - Smith, Fowell, Bae, and Schutz ([PDF](papers/2011%20aas.pdf))
- **2010** - *Biased Star Tracker Measurements of Forty-Nine Stars from Flight Data* - Smith, Bae, and Schutz ([PDF](papers/2010%20jsr.pdf))
- **2010** - *Forty-Nine Biased Star Positions from ICESat Flight Data* - Smith, Bae, and Schutz ([PDF](papers/2010%20aas%20b.pdf))
- **2010** - *ICESat Attitude and Pointing Correction Using the Laser Reference Sensor* - Bae, Smith, and Schutz ([PDF](papers/2010%20aas%20a.pdf))
- **2009** - *Time Tag Issues in the Star Tracker and Gyro Data for ICESat Precision Attitude Determination* - Bae, Ricklefs, Smith, and Schutz ([PDF](papers/2009%20aas%20b.pdf))
- **2009** - *Bad Stars* - Fowell, Smith, Bae, and Schutz ([PDF](papers/2009%20aas%20a.pdf))
- **2008** - *Precision Orbit and Attitude Determination for ICESat* - Schutz, Bae, Smith, and Sirota ([PDF](papers/2008%20aas.pdf))

### Texas Minor Planet Project

- **1986** - *The Use of Space Telescope to Tie the Hipparcos Reference Frame to an Extragalactic Reference Frame* - Hemenway and Duncombe ([PDF](papers/1986%20hemenway.pdf))
- **1986** - *Apparent Close Encounters of Minor Planets* - Pierce and Whipple ([PDF](papers/1986%20pierce.pdf))
- **1987** - *Current Developments in the Texas Minor Planet Project* - Hemenway, Whipple, and Duncombe ([PDF](papers/1987%20hemenway.pdf))
