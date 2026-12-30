# Defender: slide a cannon along the ground and shoot a marching block of invaders out of the sky, one careful shot at
# a time, before it lands.
#
# Places and lengths are shares of the field's width, across (0 left, 1 right) and up (0 the ground); it is as high as it
# is wide. Speeds are shares of it a second.
#
# Without "given wave" the first wave's invaders hold still, and no bomb, saucer or diver comes until a rule sends one.
# given invaders = n        only the first n are left, counted from the top left
# shoot ...                 the cannon's shot meets it
# times                     what the next invader is multiplied by
# playing                   the cannon is there and can move
game Defender
goal score
risk lives
over game over
cute none

rule A game starts with three cannons, the first in the middle, and four whole shields
  then lives = 3
  then score = 0
  then wave = 1
  then shield blocks = 48
  then across ~ 0.5

# ---- the cannon
# One cannon, on the ground, with no way up: where it stands is all the player decides.

rule The cannon crosses the field in two and a half seconds
  when right = 1
  then across ~ 0.9
  when left = 1.9
  then across ~ 0.16

rule The cannon stops almost at once when let go
  when right = 0.5
  wait 0.1
  then speed = 0

rule The cannon stays on the field
  when left | right = 3
  then across = 0.0375 | 0.9625

# ---- one shot at a time
# The next shot waits for the last to hit or to leave. A near shot comes back sooner than a far one, and a miss costs most.

rule Only one shot is in the air
  given invaders = 1
  when hold fire = 0.8
  then shots = 1

rule A shot climbs the field in a little over a second
  given invaders = 1
  when fire
  wait 0.5
  then shot up ~ 0.49
  wait 0.65
  then shots = 0

# ---- points
# The top rows pay most, later waves more, and a run of hits without a miss multiplies it all.

rule The higher kinds of invader pay more
  when shoot squid | shoot crab | shoot octopus
  then score = 30 | 20 | 10
  then invaders = 39

rule Every invader pays its points once for each wave
  given wave = 2 | 4 | 7
  when shoot squid
  then score = 60 | 120 | 210

rule Every three hits without a miss are worth one more time, up to eight
  given hits in a row = 0 | 2 | 3 | 6 | 20 | 21 | 60
  when shoot octopus
  then score = 10 | 10 | 20 | 30 | 70 | 80 | 80

rule Every tenth hit in a row loads a lance
  given hits in a row = 8 | 9 | 19 | 24
  when shoot octopus
  then lance is loaded = no | yes | yes | no

rule A lance takes a whole column, each invader in it worth one time more than the last, and is no miss
  given lance is loaded
  when shoot up a full column
  then invaders = 36
  then score = 350
  then hits in a row = 4
  then shield blocks = 48

rule A shot that hits nothing, or a lost cannon, ends the run
  given invaders = 1
  given hits in a row = 9
  when fire | bomb hits you
  wait 1.2
  then times = 1

rule A cannon is won at five thousand points, and every ten thousand after
  given score = 4990 | 14990 | 24990
  when shoot octopus
  then lives = 4

# ---- the march
# The block sways and sinks, and quickens as it thins out: the last ones are the hardest to hit.

rule The fewer are left, the faster they step
  given invaders = 40 | 20 | 10 | 1
  then seconds between steps ~ 0.52 | 0.26 | 0.13 | 0.065

rule At the edge the block drops and turns back
  when invaders reach the edge
  then invaders go = left
  then they sank ~ 0.0208

rule Left alone, the first wave's block sinks seven times in half a minute
  given invaders march
  wait 5 | 30
  then they sank ~ 0.0208 | 0.146

rule Invaders that reach the ground end the game, however many cannons are left
  given lives = 3
  when invaders land
  wait 1
  then game over = yes

rule A cleared field brings the next wave after a second and a half
  when shoot every invader
  wait 1.4
  then wave = 2
  then invaders = 0
  wait 0.2
  then invaders = 50

# ---- bombs and shields
# Shields stop everything, the cannon's own shots too, and wear away block by block.

rule At most four bombs fall at once
  when bombs fall = 9
  then bombs = 4

rule CHILL invaders take a third longer between bombs, WICKED ones no less than SHARP
  given chill | wicked
  given wave = 2
  then seconds between bombs >= 0.62 | 0.47
  then seconds between bombs <= 1.84 | 1.38

rule WICKED invaders drop every other bomb from right above the cannon
  given chill | sharp | wicked
  given across = 0.4
  then bombs from above you in a hundred >= 0 | 0 | 40
  then bombs from above you in a hundred <= 30 | 30 | 75

rule A shot and a bomb each take a block out of a shield
  when shoot shield | bomb hits shield
  then shield blocks = 47
  then shots = 0
  then bombs = 0

rule A bomb falls between two shields if there is room for it, and only then
  when bomb falls at = 0.46 | 0.465 | 0.535 | 0.54
  then shield blocks = 47 | 48 | 48 | 47
  then lives = 3 | 2 | 2 | 3

rule Invaders low enough go through the shields
  when invaders reach the shields
  then shield blocks < 48
  then lives = 3

rule Whoever just stands in the middle is hit, sooner on each wave to the fifth, and WICKED invaders halve the time
  given sharp | sharp | sharp | sharp | wicked | wicked
  given wave =                           1 |   2 |   3 |   5 | 1 | 3
  then seconds you last standing still ~ 13 | 8.9 | 7.8 | 5.75 | 7 | 4.2

rule A new wave has new shields
  given shield blocks = 5
  when shoot every invader
  wait 1.6
  then shield blocks = 48

rule A bomb costs a cannon, and play stops for two and a half seconds
  when bomb hits you
  then lives = 2
  then invaders = 40
  wait 2.3
  then playing = no
  wait 0.2
  then playing = yes
  then bombs = 0

rule What was coming down on the lost cannon does not wait for the next one
  given wave = 3
  when diver comes | ray comes
  wait 1.9
  when bomb hits you
  wait 2.6
  then diver = no
  then saucer = no

rule The next cannon cannot shoot for its first second
  given invaders = 1
  when bomb hits you
  wait 2.5
  when hold fire = 0.5
  then shots = 0
  wait 0.8
  when hold fire = 0.1
  then shots = 1

# ---- the saucer
# It crosses the top for whoever dares to look away from the block, and from the second wave it may be hunting.

rule A saucer comes every six to twelve seconds
  then seconds between saucers >= 6
  then seconds between saucers <= 12

rule A saucer passes in six and a half seconds
  when saucer comes
  wait 6.3 | 6.6
  then saucer = yes | no

rule A saucer drops one bomb, half way
  when saucer comes
  wait 2.9 | 3.1
  then saucer bombs = 0 | 1

rule Its bomb falls on when the saucer has left
  when saucer comes
  wait 6.8
  then saucer = no
  then lives = 2

rule A saucer that is shot takes its bomb with it
  when saucer comes
  wait 3.1
  when shoot saucer
  then saucer bombs = 0

rule A saucer pays fifty to three hundred, and is no part of a run
  given hits in a row = 9
  when shoot saucer
  then score >= 50
  then score <= 300
  then times = 4
  then saucer = no

rule From the second wave about one saucer in three comes with a ray, until one has
  given wave = 1 | 2 | 6
  then rays in a hundred saucers ~ 0 | 35 | 35

rule A wave has one ray at most
  given wave = 2
  given ray came
  then rays in a hundred saucers = 0

rule The ray hunts the cannon before it charges above it
  given wave = 2
  when ray comes
  wait 1.7 | 1.9
  then charging = no | yes

rule The ray charges for nearly two seconds, and then burns all below
  given wave = 2
  when ray comes
  wait 3.5 | 3.8
  then lives = 3 | 2
  then invaders <= 50 | 49

rule The ray burns out in less than half a second, and the saucer with it: only the invaders it burned pay
  given wave = 2
  when ray comes
  wait 1.9
  when right = 0.5
  wait 1.5 | 1.9
  then saucer = yes | no
  then score = 360             # two columns

rule A charging ray no longer follows: get out from under it
  given wave = 2
  when ray comes
  wait 1.9
  when right = 0.5
  wait 1.6
  then lives = 3
  then invaders < 50

rule A ray charges after four seconds, even if the cannon will not stand still
  given wave = 2
  when ray comes
  when dodge = 3.8
  then charging = no
  when dodge = 0.4
  then charging = yes

rule A ray can be shot down before it burns
  given wave = 2
  when ray comes
  wait 2.5
  when shoot saucer
  wait 3
  then lives = 3
  then invaders = 50

# ---- divers
# From the third wave the block is not the only thing coming down.

rule An invader shakes for most of a second, leaves the block and dives at the cannon
  given wave = 3
  given next dive = 0
  wait 0.7
  then diver = no
  wait 0.2
  then diver = yes
  then invaders = 29

rule A diver falls at a third of the field a second, and steers for the cannon
  given wave = 3
  given across = 0.2
  when diver comes
  wait 1
  then diver fell ~ 0.3125
  then diver came nearer ~ 0.125

rule A diver that meets the cannon costs it
  given wave = 3
  when diver hits you
  then lives = 2
  then diver = no

rule A diver that misses is gone in the ground
  given wave = 3
  given across = 0.05
  when diver comes
  wait 4
  then diver = no
  then lives = 3

rule A shot diver pays double, whatever the run
  given wave = 3
  given hits in a row = 9
  when shoot squid diver | shoot crab diver | shoot octopus diver
  then score = 180 | 120 | 60

rule Divers come from the third wave on, every seven to twelve seconds
  given wave = 1 | 2 | 3 | 4 | 5 | 6 | 12
  then divers come = no | no | yes | yes | yes | yes | yes
  then seconds between dives >= 7
  then seconds between dives <= 12

rule The last five never dive
  given wave = 3
  given invaders = 5 | 6
  given next dive = 0
  wait 60
  then dives = 0 | 1

# ---- the mothership
# Every fifth wave the block is only the doorway.

rule Every fifth wave a mothership comes when the block is gone
  given wave = 4 | 5 | 9 | 10
  when shoot every invader
  then mothership = no | yes | no | yes

rule Each mothership is tougher, faster and quicker to shoot than the last
  given wave = 5 | 10 | 15 | 30 | 50
  when mothership comes
  then hits it takes = 16 | 24 | 32 | 56 | 88
  then mothership speed ~ 0.1625 | 0.192 | 0.221 | 0.308 | 0.425
  then seconds between volleys ~ 1.05 | 0.96 | 0.87 | 0.6 | 0.42

rule A mothership drops three bombs at a time, the first after a moment
  given wave = 5
  when mothership comes
  wait 1.3
  then bombs = 0
  wait 0.2
  then bombs = 3

rule A mothership turns at the edges: it does not leave
  given wave = 5
  when mothership comes
  given grace for the cannon
  wait 30
  then mothership = yes
  then mothership on the field = yes

rule A hit on the mothership pays ten, and the last one five hundred more for each wave
  given wave = 5 | 10
  when mothership comes
  when shoot mothership
  then score = 10
  when shoot mothership down
  then score = 2660 | 5240

rule The wave is over when the mothership is down
  given wave = 5
  when mothership comes
  when shoot mothership down
  wait 1.6
  then wave = 6
  then mothership = no

# ---- the end

shares another game
  where place is wave
  where lose the game is given lives = 1; when bomb hits you
  where full is 3

# ---- the waves
# Five blocks take turns. Every second or third one has no shields, and drops slower bombs but more of them.

rule Each wave marches and drops faster than the last, to the fifth
  given wave =                       1 |     2 |      3 |      4 |      5
  then invaders =                   40 |    50 |     30 |     40 |     48
  then shields =                     4 |     4 |      0 |      4 |      0
  then seconds between steps ~    0.52 | 0.484 |  0.447 |  0.411 |  0.374
  then one drop ~               0.0208 | 0.025 | 0.0292 | 0.0333 | 0.0333
  then first bomb after ~          3.5 |     2 |      2 |      2 |      2
  then seconds between bombs >=      1 |  0.47 |   0.31 |   0.36 |   0.22
  then seconds between bombs <=      3 |  1.38 |   0.84 |    0.9 |   0.57
  then bomb speed ~              0.267 | 0.417 |  0.375 |  0.458 |  0.417

rule The same five come again, the first two with a row more, and from then on it gets no harder
  given wave =                       6 |      7 |      8 |      9 |     10 |     11 |     12 |     13 |     14 |     15
  then invaders =                   50 |     60 |     30 |     40 |     48 |     50 |     60 |     30 |     40 |     48
  then shields =                     4 |      4 |      0 |      4 |      0 |      4 |      4 |      0 |      4 |      0
  then seconds between steps ~   0.374 |  0.374 |  0.374 |  0.374 |  0.374 |  0.374 |  0.374 |  0.374 |  0.374 |  0.374
  then one drop ~               0.0333 | 0.0333 | 0.0333 | 0.0333 | 0.0333 | 0.0333 | 0.0333 | 0.0333 | 0.0333 | 0.0333
  then first bomb after ~            2 |      2 |      2 |      2 |      2 |      2 |      2 |      2 |      2 |      2
  then seconds between bombs >=    0.4 |   0.35 |   0.25 |    0.3 |    0.2 |    0.4 |   0.35 |   0.25 |    0.3 |    0.2
  then seconds between bombs <=   1.25 |    0.9 |    0.6 |    0.7 |    0.5 |   1.25 |    0.9 |    0.6 |    0.7 |    0.5
  then bomb speed ~              0.333 |  0.417 |  0.375 |  0.458 |  0.417 |  0.333 |  0.417 |  0.375 |  0.458 |  0.417

key s squid
key c crab
key o octopus

scene Four rows to learn on
  given wave = 1
  | s s s s s s s s s s |
  | c c c c c c c c c c |
  | c c c c c c c c c c |
  | o o o o o o o o o o |

scene Five rows
  given wave = 2
  | s s s s s s s s s s |
  | c c c c c c c c c c |
  | c c c c c c c c c c |
  | o o o o o o o o o o |
  | o o o o o o o o o o |

scene Three rows, quick to thin and nowhere to hide
  given wave = 3
  | s s s s s s s s s s |
  | c c c c c c c c c c |
  | o o o o o o o o o o |

scene Four rows with two that pay most
  given wave = 4
  | s s s s s s s s s s |
  | s s s s s s s s s s |
  | c c c c c c c c c c |
  | o o o o o o o o o o |

scene Six narrow rows without shields, before the mothership
  given wave = 5
  | s s s s s s s s |
  | s s s s s s s s |
  | c c c c c c c c |
  | c c c c c c c c |
  | o o o o o o o o |
  | o o o o o o o o |
