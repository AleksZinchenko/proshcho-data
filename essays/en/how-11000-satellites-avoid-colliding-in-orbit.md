---
title: "How 11,000 satellites avoid colliding in orbit"
author: "Олександр Зінченко"
date: "2026-11-27"
lang: "en"
url: "https://proshcho.com/en/article/how-11000-satellites-avoid-colliding-in-orbit"
original: "https://proshcho.com/article/iak-11000-suputnikiv-ne-vrizaiutsia"
license: "CC BY 4.0"
---

# How 11,000 satellites avoid colliding in orbit

More than 11,000 Starlink satellites orbit the Earth at speeds 30 times faster than a plane. This article explores how they perform thousands of evasive maneuvers daily and why their neighbors, rather than space debris, pose the greatest risk.

Starlink is a network of SpaceX satellites that provides internet access almost anywhere on the planet. In Ukraine, almost everyone knows about it: Starlink terminals operate in schools, hospitals, on the front lines, and in villages where there is simply no other internet.

But here is what is impressive: there are now over **11,000** such satellites in orbit — more than half of all operational spacecraft around Earth. They fly in swarms across several "floors" of altitude, alongside foreign satellites, old rockets, and millions of pieces of debris. And there has not been a single collision with another spacecraft. You can see where they are flying right now on our globe [“What is flying over Earth right now”](https://proshcho.com/kosmos#globe) — which also includes a selection of Starlink satellites.

In October 2026, at the International Astronautical Congress (IAC), SpaceX explained how it achieves this. We have compiled the presentation, company reports, and data from space agencies into one story.

**Video version.** We also made a 6-minute video on the same topic, with NASA footage — “How 17,000 satellites avoid colliding” (in Ukrainian): [watch on YouTube](https://www.youtube.com/watch?v=MDgJcCoAOsU).

## Why collisions in space are a catastrophe

In orbit, there are no brakes, airbags, or shoulders. Everything there moves at an insane speed, and when two objects fly toward each other, their relative speed can reach 15 km per second.

At such speeds, even a tiny object becomes a projectile. Let’s do the math: an aluminum ball 1 centimeter in diameter, accelerated to 10 km/s, carries about as much energy as a car crashing into a wall at 40 km/h. A satellite hit by this doesn't just break — it shatters into thousands of pieces.

### It already happened: February 10, 2009

Over Siberia, at an altitude of about 790 km, the operational American communications satellite Iridium 33 collided with the decommissioned Russian military satellite Kosmos-2251. Nobody had time to do anything. The result: more than two thousand pieces of debris that can be tracked from Earth, and countless smaller ones. Some of this junk is still circling the planet.

The scariest part is the chain reaction. In 1978, NASA scientist Donald Kessler described a scenario in which debris from one collision strikes other satellites, causing them to shatter as well, and so on. This effect was named the **Kessler syndrome**. If it starts at a certain altitude, it could become unusable for flight for decades.

And space is already crowded. According to European Space Agency estimates, there are about 54,000 objects larger than 10 cm flying around Earth, approximately 1.2 million pieces of debris from 1 to 10 cm, and more than 140 million particles from a millimeter to a centimeter in size. The ESA warns: even if humanity stopped launching rockets entirely, the junk would still accumulate because new destruction adds debris faster than the old debris can burn up in the atmosphere.

## The biggest threat is not junk, but neighbors

It sounds unexpected, but for Starlink, space debris is not the worst problem. Debris is predictable: it doesn't have an engine and cannot suddenly turn, so its trajectory can be calculated in advance and incorporated into a plan.

It is much more difficult with other satellites that have the ability to maneuver. Many operators change their satellites' orbits without warning: without accounting for Starlink and without publishing new data after a maneuver. Imagine a highway where some drivers change lanes without turn signals, and some are also driving with their headlights off.

The figures from SpaceX themselves: in 2026 alone, Starlink had close approaches with approximately 650 maneuvering foreign satellites, and only about half of them shared their data. In six months, there were about 164,000 close approaches that occurred less than four hours after someone’s unannounced maneuver. Not all of them were dangerous, but in each case, Starlink would not have had enough data to reliably evade. Some remain silent due to trade secrets, and some are simply not permitted by their governments.

**Ephemerides** are trajectory forecasts: pre-calculated coordinates and the speed of an object at specific moments in time. They are something like a bus schedule, only accurate to the meter and second. It is the exchange of ephemerides that allows satellites to "know" who will be flying nearby and where.

## How Starlink keeps traffic under control

There is not just one solution, but a whole set of techniques. Here are the main ones.

### An autopilot that never sleeps

SpaceX attempts to stay in contact with all satellites 24/7 to update their positions in real time. But the most interesting part is that the decision to evade is not made by a person at a console. Starlink performs almost all maneuvers automatically: the satellite itself fires its engines when the collision risk exceeds a set threshold.

And there are a lot of these maneuvers. From June 2025 to May 2026, Starlink satellites performed evasive maneuvers over 355,000 times, which is about a thousand times per day. On average, each satellite "steps aside" more than 40 times a year — almost every week.

### What the "3 in 10 million" threshold means

Starlink fires its engines as soon as the probability of a collision exceeds 3 chances in 10,000,000. Imagine a drum with ten million lottery tickets, among which only three are "losing" ones. For most people, such a risk is zero. For Starlink, it is a reason to evade.

For comparison: in the industry, it is standard to maneuver when the risk reaches 1 in 10,000. That is, Starlink reacts to threats that are hundreds of times smaller.

The engines in these satellites are also unusual — electric, so-called Hall thrusters. They do not burn fuel, but accelerate gas ions (krypton or argon) using an electric field. The thrust is tiny, but it is enough to slightly shift the orbit thousands of times.

### Ducking like in a crowd

Sometimes you cannot evade with an engine in time. Then Starlink does what engineers call "ducking": it rotates the satellite so that it is as "thin" as possible in the direction of a potential impact.

Think about how you squeeze through a crowd in the subway: you turn sideways so you don't bump into people as much. The principle is the same. The chance of a collision depends on the area of the "target," and Starlink's largest part is its big solar panels. If you set them edge-on to the threat, the target becomes several times smaller.

That was the case in August 2026: data on a dangerous close approach reached the STARLINK-2140 satellite just 30 minutes before the encounter — too late to engage its thrusters. The satellite performed a sharp rotation, turning its body and solar panels nearly edge-on, and the craft passed each other with 134 meters of separation.

### 31,000 eyes in orbit

Objects in space are typically tracked by radars and telescopes on Earth. The problem is that they see each object only a few times per day, so the forecast "blurs" between observations.

SpaceX found a clever solution. Every Starlink satellite is equipped with star trackers — small cameras that look at the stars so the satellite knows its orientation in space. Engineers taught these cameras to also spot other objects passing through the frame. This led to the **Stargaze** system: it now uses over 31,000 star trackers that record about 30 million flybys per day and transmit the data to Earth in seconds via the Starlink laser network. SpaceX cannot read other operators' minds, so it must see everything for itself.

How this works in real life is shown by an incident on October 1, 2025. The STARLINK-32710 satellite was scheduled to pass another craft at a safe distance of 9 kilometers. However, about 4.5 hours before the encounter, the other craft fired its thrusters, and the distance shrank to 57 meters.

### Sharing is safer

You cannot keep track of everyone on your own, so SpaceX opened its Space-Safety.com platform to other operators free of charge. An operator uploads the ephemeris of its satellites and sees those of Starlink, and the system returns a risk assessment in about a minute. Since August 2026, Stargaze data has also been available there.

SpaceX believes that data exchange is the key to safety, as there will be more and more constellations. The analogy is simple: the road is safe not when one driver has perfect reflexes, but when everyone signals where they are turning.

## Weather invisible from Earth

Beyond other craft, satellites are affected by space weather. The orbit itself obeys the laws of physics and is calculated very accurately. However, at an altitude of several hundred kilometers, there is still very thin air that slightly slows down satellites.

When a powerful flare occurs on the Sun, a stream of charged particles reaches Earth. The upper layers of the atmosphere heat up and "swell," and at the altitude of the satellites, the air suddenly becomes denser. The satellites slow down more, and all previously calculated forecasts go haywire.

### The lesson of February 2022

SpaceX launched 49 new satellites into a low deployment orbit of about 210 km. At that time, two moderate magnetic storms hit Earth in succession. Atmospheric drag increased by about 50%, and although engineers put the satellites into a protective safe mode, 38 of the 49 failed to climb higher and burned up in the atmosphere. Following this, the company worked with NOAA scientists to analyze the incident and overhaul its launch approaches.

Today, that weakness has turned into a strength. Thousands of satellites constantly sense changes in drag, so the Starlink constellation has effectively become one of the most accurate tools for measuring the density of Earth's upper atmosphere.

## How a satellite retires

Flying safely is only half the battle. The second half is leaving orbit on time and cleanly so as not to become debris. This is the path of a typical Starlink.

1. **Launch to low orbit.** Satellites are deployed below their operational altitude. If one turns out to be faulty, it will quickly fall on its own and burn up without cluttering the orbit.
2. **Climb to the operational "floor."** Functional satellites use electric thrusters to slowly climb to their altitude.
3. **Years of operation.** The satellite provides internet and dodges when necessary. All this time, statistics are collected on the performance of every component.
4. **"Health" forecast.** SpaceX has a statistical reliability model for different generations of Starlink. If a component begins to fail on several satellites in one batch, the entire batch may be deorbited in advance while they are still controllable.
5. **Planned descent.** The satellite brakes with its thrusters and gradually lowers its orbit. This takes several weeks.
6. **Atmospheric burn.** Starlinks are designed to burn up completely. For contingencies, the descent is planned over the ocean in safe zones.

Thanks to this approach, at the beginning of 2026, there were only two "dead" Starlink satellites in orbit. Regulators allow non-operational craft to fall on their own for 5 or even 25 years, but at Starlink’s altitude, natural decay usually takes months.

In 2026, SpaceX went even further and is lowering about 4,400 satellites from an altitude of about 550 km to approximately 480 km. Below 500 km, there is significantly less debris and fewer planned external constellations, and if a satellite suddenly fails, the denser atmosphere will pull it down in a few months instead of a few years.

## One satellite's life in 40 seconds

Let’s put it all together. Here is the path of a single Starlink from launch to burn-up: how it bypasses space stations, updates forecasts, avoids threats, and finally retires.

## What if connection to Earth is lost?

A logical question: what happens if the control center suddenly goes "blind" for a day? Due to a failure, catastrophe, or cyberattack.

Honestly, SpaceX does not publicly disclose details about this, so here we rely on general industry practice. For systems of this scale, it is standard to have multiple control centers and multiple communication channels so that control does not depend on a single location or route.

In addition, the satellites perform some maneuvers on their own. They are also interconnected by laser channels, so data can be quickly updated directly "on the hardware." Therefore, even a daily loss of communication is unlikely to turn into a catastrophe, although the risk of incidents will increase.

## What’s next: getting ever closer

SpaceX plans to expand Starlink to 100,000 satellites and also launch up to a million Starmind units—"flying data centers" for artificial intelligence—the first of which will arrive as early as next year. Other companies and countries are building their own mega-constellations as well.

There is tricky math involved here. The danger is not each satellite individually, but every *pair* of satellites that might cross paths. The number of pairs is calculated using the formula n × (n − 1) ÷ 2, and the number of pairs grows much faster than the number of satellites itself:

- **1,000 satellites** (2020) — nearly 500,000 pairs;
- **11,000** (now) — over 60 million pairs;
- **22,000** (twice as many) — nearly 242 million pairs;
- **100,000** (planned) — nearly 5 billion pairs.

Double the number of satellites, and the number of pairs increases roughly fourfold. This is exactly what Professor Hugh Lewis of the University of Southampton, who has been analyzing Starlink reports for years, draws attention to. He acknowledges that SpaceX is doing an excellent job, but believes that with such growth, a collision involving an active satellite will eventually happen. And it will not be because anyone failed to try hard enough.

Therefore, the main issue in the coming years is not just technology, but agreements: ensuring that everyone flying in orbit shares their plans as openly as using "turn signals" on the road. Space is vast, but convenient orbits around Earth are a finite resource shared by everyone.

New batches of Starlink satellites take off almost every week—for upcoming launches and a map of spaceports, see the [Space Now](https://proshcho.com/kosmos) page.

## Check yourself

1. **What are ephemerides?** A trajectory forecast: where and at what speed an object will be at a specific moment. Starlink updates them every hour.
2. **What complicates Starlink's life in orbit the most?** Not meteorites or debris, but other people's satellites that maneuver without warning: an undeclared maneuver can turn 9 km into 57 m in a matter of hours.
3. **Why does a satellite "crouch"?** To reduce the surface area that could be hit by debris. A panel turned edge-on is a much smaller target.
4. **Why did SpaceX lose 38 new satellites in February 2022?** A magnetic storm "puffed up" the atmosphere, and it slowed the satellites down in their low parking orbit.
5. **If the number of satellites doubles, the number of potential pairs will increase...** by approximately four times.

## Sources

- [Starlink: "Space Safety" — data on undeclared maneuvers, Stargaze, cases of STARLINK-32710 and STARLINK-2140](https://www.starlink.com/updates/space-safety)
- [The Register: SpaceX urges sharing of ephemeris, October 2026](https://theregister.com/offbeat/2026/10/07/starlinks-plan-to-avoid-orbital-near-misses-ephemeris-sharing/5301650)
- [SatNews: SpaceX report on unpublished ephemerides, October 2026](https://satnews.com/2026/10/08/spacex-identifies-unshared-ephemeris-data-as-primary-orbital-collision-hazard-in-low-earth-orbit/)
- [Space.com: Every Starlink dodges a collision almost weekly — report to FCC and comments by Hugh Lewis](https://www.space.com/space-exploration/satellites/every-spacex-starlink-satellite-has-to-dodge-a-collision-almost-weekly-and-experts-fear-the-worst)
- [Teslarati: New SpaceX page on safety and Starmind plans, October 2026](https://www.teslarati.com/spacex-starmind-space-safety/)
- [Spaceflight Now: Stargaze presentation, January 2026](https://spaceflightnow.com/2026/01/30/live-coverage-spacex-starlink-flight-comes-as-it-unveils-new-stargaze-space-situational-awareness-system/)
- [SatNews: Stargaze opened to other operators, August 2026](https://satnews.com/2026/08/25/spacex-expands-stargaze-free-space-safety-service-for-commercial-satellite-operators/)
- [Space.com: SpaceX lowers orbits of 4,400 Starlink satellites](https://www.space.com/space-exploration/satellites/spacex-lowering-orbits-of-4-400-starlink-satellites-for-safetys-sake)
- [ESA: Space environment statistics](https://sdup.esoc.esa.int/discosweb/statistics/)
- [CIRES / NOAA: Satellite loss during the February 2022 storm](https://cires.colorado.edu/news/minor-geomagnetic-storm-big-impact-february-2022-starlink-satellite-loss)

Diagrams and animations were created specifically for this article. The comparison of debris energy to a car is our own calculation for an aluminum sphere 1 cm in diameter.
