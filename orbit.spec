# Orbit: fly round the rim of a tunnel and shoot into the middle of it, taking each swirl of foes whole before it
# gathers and dives back out at you, home past eight stops.
#
# Places on the ring are hours of a clock: 12 at the top, 3 to the right, 6 at the bottom, where the ship starts.
# How far out a thing is goes from 0, the middle of the tunnel, to 1, the ring the ship flies on.
#
# Nothing comes by itself in a rule, unless a "given" or a "when" brings it.
# swirl            eight foes that fly in one after another and settle round the middle
# foes = n         that many have settled, and no swirl is still to come
# whole swirls in a row    how many have been shot down to the last foe, none missed between
# pace             how fast everything but the ship flies: at 1 a dive takes two and a half seconds
# bolt             a foe's shot
# run              what the next foe is multiplied by
game Orbit
goal score
risk lives
cute none

rule A game starts with three ships, at the bottom of the ring
  then lives = 3
  then score = 0
  then wave = 1
  then ship = 6
  then cannon = 0
  then double shot = no
  then shield = no

# ---- the ship
# It flies to where you point. The whole ring is never more than a second away.

rule The ship flies the short way to the place pointed at
  when point right | point up | point left = 1.2
  then ship ~ 3 | 12 | 9

rule Half the ring takes the ship a second
  when point up = 0.8
  then ship != 12
  when point up = 0.3
  then ship ~ 12

rule The ship stops almost at once when let go
  when point right = 0.3
  wait 0.15
  then speed = 0

rule Pointed at where it already is, the ship goes on round
  when point down = 1
  then ship ~ 11.8
  when point down = 1
  then ship ~ 6

# ---- shots
# A shot needs time to reach the middle, and only a few fly at once: aim beats a held button.

rule A shot reaches the middle in seven tenths of a second
  when fire
  wait 0.6
  then shots = 1
  wait 0.15
  then shots = 0

rule At most four shots are in the air
  when hold fire = 0.65
  then shots = 4

# ---- foes
# A far foe is small and quick to miss, so it pays most. A whole swirl pays better than anything.

rule The further in a foe is, the more it pays
  when shoot foe = 0.2 | 0.5 | 0.8
  then score = 150 | 100 | 50

rule The further in a foe is, the further beside it a shot may go
  given shots go hours aside = 0.3 | 0.15 | 0.3 | 0.15 | 0.3
  when shoot foe =             0.2 |  0.5 | 0.5 |  0.7 | 0.7
  then score =                 150 |  100 |   0 |   50 |   0

rule A swirl is eight foes, an eighth of a second apart
  when swirl comes
  then foes = 8
  then seconds between its foes ~ 0.121

rule A swirl flies for four seconds before it settles
  when swirl comes
  wait 4
  then settled foes = 0
  wait 2.5
  then settled foes = 8

rule A whole swirl shot on its way pays five hundred, and more for each in a row up to four
  given whole swirls in a row = 0 | 1 | 2 | 3 | 4 | 9
  when shoot whole swirl = 0.5
  then score = 1300 | 1800 | 3100 | 4400 | 5200 | 5200

rule The run multiplies every foe too
  given whole swirls in a row = 1 | 2 | 3 | 4 | 9
  when shoot foe = 0.5
  then score = 100 | 200 | 300 | 400 | 400

rule Every third whole swirl in a row brings a shooting star
  given whole swirls in a row = 0 | 1 | 2 | 4 | 5
  when shoot whole swirl = 0.5
  then star = no | no | yes | no | yes

rule A star caught pays two thousand for every three in the run, up to eight, and fills the cannon
  given whole swirls in a row = 0 | 3 | 6 | 12 | 30
  when catch star
  then score = 2000 | 2000 | 4000 | 8000 | 8000
  then cannon = 1
  then star = no

rule The ship catches a star that touches it, and none beside it
  given star hours aside = 0.28 | 0.37
  when catch star
  then star = no | yes

rule A star comes down on the far side of the ring, and waits there for two and a half seconds
  given whole swirls in a row = 2
  when shoot whole swirl = 0.5
  wait 2
  then hours to the star ~ 4.4
  wait 2.5
  then star = yes
  wait 1.5
  then star = no

rule One foe that settles ends the run
  given whole swirls in a row = 4
  when swirl comes
  wait 7
  then run = 1

rule Four swirls make a wave, and the next comes when the last foe is gone
  given foes = 1
  when shoot foe = 0.2
  wait 0.7
  then wave = 1
  wait 0.4
  then wave = 2

# ---- dives
# What gathers in the middle comes back out, on a path that sways across the ring.

rule A foe glows for about a second before it dives
  when foe glows
  wait 0.9
  then diving = no
  wait 0.2
  then diving = yes

rule A dive passes the ring in three seconds, and the foe comes round again
  given ship cannot be hurt
  when foe dives
  wait 2.4
  then diving = yes
  wait 0.5
  then diving = no
  then foes = 1

rule The better their AI, the more often they dive
  given chill | sharp | wicked
  then seconds between dives ~ 3.33 | 2.5 | 1.88

rule A diver fires once, while it is still deep
  when foe dives
  wait 1.5
  then bolts = 1

rule A bolt flies straight out and takes over a second
  given bolt ahead = 0.34
  wait 1.2
  then lives = 3
  wait 0.2
  then lives = 2

rule A bolt that comes an hour aside misses, but a WICKED one bends toward the ship from nearly three
  given chill | sharp | wicked | wicked
  given bolt hours aside = 1 | 1 | 2.5 | 3.4
  wait 1.4
  then lives = 3 | 3 | 2 | 3

rule What only passes beside the ship does no harm
  given bolt hours aside = 0.1 | 0.25
  wait 1.4
  then lives = 2 | 3

rule Nor does a rock, or a diver that sweeps by
  given diver hours aside = 3 | 3 | 0.15 | 0.45
  given rock hours aside = 0.2 | 0.4 | -3 | -3
  wait 3
  then lives = 2 | 3 | 2 | 3

rule Whoever stays in one place is hit, sooner at the later stops, and soonest by WICKED foes
  given sharp | sharp | sharp | wicked | wicked
  given wave =                             1 |   10 | 22 |    2 | 7
  then seconds you last standing still ~ 17.9 | 13.6 | 10 | 6.85 | 6.9

rule The last five dive twice as often, and fewer dive while swirls still come
  given wave = 1 | 24
  then seconds between dives of the last five ~ 1.25 | 0.7
  then seconds between dives while swirls come ~ 3.75 | 2.1

rule Foes left over slip away into the dark, and the wave is over
  given foes = 5
  given ship cannot be hurt
  wait 16
  then foes = 5
  wait 22
  then wave = 2

# ---- the cannon
# Foes shot fill it. It is slow and wide, and takes what shots cannot.

rule Every foe shot fills the cannon a little: twenty-four fill it up
  when shoot foe = 0.5
  then cannon ~ 0.0417
  when shoot foes = 23
  then cannon = 1
  when shoot foe = 0.5
  then cannon = 1

rule The cannon fires from a third full, and is empty after
  given cannon = 0.3 | 0.35 | 1
  when fire cannon
  then cannon shots = 0 | 1 | 1
  then cannon = 0.3 | 0 | 0

rule The fuller the cannon, the wider it sweeps
  given cannon = 0.4 | 0.7 | 1
  when fire cannon
  then hours swept ~ 0.78 | 1.08 | 1.375

rule The cannon's wave takes a second and a half to the middle, twice as long as a shot
  given cannon = 1
  when fire cannon
  wait 1.35 | 1.65
  then cannon shots = 1 | 0

rule The cannon takes every foe, bolt and rock before it
  given cannon = 1
  given bolt ahead = 0.4
  given rock ahead = 0.3
  when fire cannon
  wait 1.5
  then bolts = 0
  then rocks = 0
  then score = 300
  then lives = 3

# ---- rocks and gates
# They come up the tunnel down a lane that lights up first: a warning, and a way past.

rule A lane is lit for a second before anything comes down it
  when lane lights for rock
  wait 0.8
  then rock moves = no
  wait 0.3
  then rock moves = yes

rule A rock is on the ring two seconds after it starts
  when lane lights for rock
  wait 2.8
  then lives = 3
  wait 0.5
  then lives = 2

rule A gate is on the ring over two seconds after it starts
  given gate ahead = 0.1
  wait 2.1 | 2.5
  then lives = 3 | 2

rule Where a stop has rocks or gates they keep coming
  given stop = 2 | 3 | 8
  given wave goes on by itself
  given ship cannot be hurt
  wait 20
  then rocks that came >= 3 | 0 | 1
  then rocks that came <= 6 | 0 | 4
  then gates that came >= 0 | 3 | 1
  then gates that came <= 0 | 5 | 4

rule Two lanes are never close together
  given stop = 8
  then hours between two lanes >= 2.4

rule A shot does nothing to a rock
  given rock ahead = 0.5
  when shoot rock
  then score = 0
  then rocks = 1
  then rock hits = 1

rule A gate's beam reaches nearly an hour to either side
  given ship cannot be hurt
  given gate ahead = 0.5
  then gate half width ~ 0.88

rule Shooting a post opens the gate and pays two hundred, and the other post pays as much
  given gate ahead = 0.5
  when shoot post
  then score = 200
  then gates opened = 1
  when shoot other post
  then score = 400
  then gates opened = 1
  then gates = 0

rule An open gate lets the ship through
  given gate ahead = 0.5
  when shoot post
  wait 2.5
  then lives = 3

# ---- the buoys
# When a wave's swirls are all in, a gift passes in front of the ship. The middle one is the one to want.

rule Three buoys come a second after the last swirl has settled
  given foes = 8
  wait 0.9
  then buoys = 0
  wait 0.3
  then buoys = 3

rule The buoys stay seven seconds
  given foes = 8
  given ship cannot be hurt
  wait 8
  then buoys = 3
  wait 1
  then buoys = 0

rule The buoys shoot back
  given foes = 8
  given ship cannot be hurt
  wait 3.3
  then bolts = 1

rule A buoy pays two hundred, and the last of the three a thousand
  given foes = 8
  given ship cannot be hurt
  wait 2
  when shoot side buoy
  when shoot other side buoy
  then score = 400
  when shoot middle buoy
  then score = 1400

rule The middle buoy gives a double shot
  given foes = 8
  given ship cannot be hurt
  wait 2
  when shoot side buoy | shoot middle buoy
  then buoys = 2
  then double shot = no | yes

# ---- losing a ship
# A lost ship takes the run, the double shot and the cannon with it.

rule A foe, a bolt, a rock and a gate all cost a ship
  when foe hits you | bolt hits you | rock hits you | gate hits you
  then lives = 2

rule A lost ship takes the run, the double shot and the cannon with it
  given whole swirls in a row = 4
  given double shot
  given cannon = 0.9
  when bolt hits you
  then run = 1
  then double shot = no
  then cannon = 0

rule The next ship comes after a second and a half, where the last one was
  when point right = 1
  when bolt hits you
  wait 1.3 | 1.5
  then flying = no | yes
  then ship ~ 3

rule The next ship is safe for two seconds
  when bolt hits you
  wait 3.5 | 3.8
  when bolt hits you
  then lives = 2 | 1

rule A shield takes one hit
  given shield
  when bolt hits you
  then lives = 3
  then shield = no

rule A broken shield leaves a second to get clear
  given shield
  when bolt hits you
  wait 1 | 1.3
  when bolt hits you
  then lives = 3 | 2

rule An extra ship comes at twenty thousand points, and every fifty thousand after
  given score = 19900 | 69900 | 119900
  when shoot foe = 0.5
  then lives = 4

# ---- a second pilot
# They share the ships and the score, and can do one thing no one can alone.

rule A second pilot may join the trip, with no ships of their own
  when second pilot joins
  then pilots = 2
  then lives = 3

rule Two cannons fired together join into one, as wide as both
  when second pilot joins
  given cannon = 1
  given second cannon = 1
  when fire both cannons
  then hours swept ~ 2.75

# ---- the stops
# Three waves to a stop, then a flight where nothing can hurt, and help from a friend whose call was answered.

rule A stop is three waves
  given wave = 1 | 3 | 4 | 12 | 24
  then stop = 1 | 1 | 2 | 4 | 8

rule After the third wave comes the bonus flight
  given wave = 3
  when clear the wave
  wait 3
  then bonus flight = no
  wait 0.4
  then bonus flight = yes

rule The bonus flight is four flights of eight: a hundred a foe, a thousand a flight, five thousand for them all
  given wave = 3
  when clear the wave
  when shoot flights = 0 | 1 | 3 | 4
  then score = 0 | 1800 | 5400 | 12200
  then lives = 3

rule An answered call pays two thousand and brings the friend's help
  given wave = 3 | 6 | 9
  given whole swirls got = 1
  given gates opened = 3
  when clear the wave
  when shoot flights = 0
  then score = 2000
  then shield = yes | no | no
  then double shot = no | yes | no
  then cannon = 0 | 0 | 1

rule A call not answered brings nothing
  given wave = 3 | 9
  given gates opened = 2
  when clear the wave
  when shoot flights = 0
  then score = 0
  then shield = no
  then cannon = 0

rule Hitting the rocks too often is no answer
  given wave = 6
  given rock hits = 5 | 6
  when clear the wave
  when shoot flights = 0
  then score = 2000 | 0

rule The fourth friend's blanket slows a wave by a quarter
  given wave = 12
  when clear the wave
  when shoot flights = 0
  wait 2
  when press
  then wave = 13
  then pace ~ 0.854

rule The blanket is gone with the next wave
  given wave = 12
  when clear the wave
  when shoot flights = 0
  wait 2
  when press
  when clear the wave
  wait 0.1
  then wave = 14
  then pace ~ 1.157

rule The next stop begins by itself after four seconds, but half way home it waits for you
  given wave = 3 | 12
  when clear the wave
  when shoot flights = 0
  wait 5
  then wave = 4 | 12
  when press
  then wave = 4 | 13

# ---- harder
# Every wave from the first to the last presses a little more.

rule Everything flies faster, and more of them dive and shoot
  given wave = 1 | 6 | 12 | 18 | 24
  then pace ~ 0.92 | 1.011 | 1.121 | 1.23 | 1.34
  then seconds between dives ~ 2.5 | 2.261 | 1.974 | 1.687 | 1.4
  then divers at once = 1 | 1 | 2 | 2 | 3
  then most bolts = 2 | 3 | 4 | 5 | 7

rule From the second wave a swirl shoots on its way in
  given wave = 1 | 2 | 4
  given ship cannot be hurt
  when swirl comes
  wait 3
  then bolts = 0 | 1 | 1

# ---- the end
# Losing the last ship is not the end of the trip, only of the one-coin prize.

shares second chance
  where place is wave
  where lose the game is given lives = 1; when bolt hits you
  where full is 3

rule Home on one coin is worth twenty thousand
  given wave = 24
  when clear the wave
  wait 3.4
  then home = yes
  then score = 20000

rule Home on a second coin is still home
  given wave = 24
  given lives = 1
  when bolt hits you
  wait 1
  when press
  when clear the wave
  wait 3.4
  then home = yes
  then score = 0

# ---- the eight stops
# Each adds one idea. The maps have a line for each of a stop's three waves and a place for each of its four swirls: how
# it flies in.

rule Each stop adds an idea, and the last has nearly all of them
  given stop =          1 |   2 |   3 |   4 |   5 |   6 |   7 |   8
  then rocks come =    no | yes |  no | yes |  no | yes |  no | yes
  then gates come =    no |  no | yes |  no | yes |  no | yes | yes
  then mirrored =      no |  no |  no | yes |  no |  no |  no | yes
  then ring draws in = no |  no |  no |  no | yes |  no |  no |  no
  then dust =          no |  no |  no |  no |  no | yes |  no |  no

rule Swirls come about three seconds apart, and on the last two stops two at a time
  given stop =                                 1 |    2 |    3 |    4 |    5 | 6 |    7 |    8
  then first swirl after ~                  1.94 |  1.9 | 1.88 | 1.97 | 1.85 | 2 | 1.82 | 1.76
  then seconds from first swirl to second ~  2.9 | 2.86 | 2.81 | 2.95 | 2.77 | 3 | 0.45 | 0.44
  then seconds from second swirl to third ~  2.9 | 2.86 | 2.81 | 2.95 | 2.77 | 3 |    5 | 4.85

key s spiral
key l loop
key e eight
key d edge

# A spiral winds out from the middle, a loop goes round in front of the ship, an eight crosses itself, and an edge comes in
# from outside the ring, on the far side from the ship.

scene The Last Lamp
  given stop = 1
  | s l s e |
  | l s e s |
  | s e s l |
  then whole swirls asked for = 1
  then friend sends shield = yes

scene Gravel Pit: rocks to go round
  given stop = 2
  | l d s e |
  | d s e l |
  | s e l d |
  then seconds between rocks >= 3.15
  then seconds between rocks <= 5.04
  then rock hits allowed = 5
  then friend sends double shot = yes

scene Toll Gate: gates to open
  given stop = 3
  | s e d l |
  | e d l s |
  | d l s e |
  then seconds between gates >= 3.75
  then seconds between gates <= 6
  then gates asked for = 3
  then friend sends full cannon = yes

scene Mirror Lake: every swirl has a twin
  given stop = 4
  | e s d l |
  | s d l e |
  | d l e s |
  then seconds between rocks >= 5.25
  then seconds between rocks <= 8.4
  then ships that may be lost = 0
  then friend sends slower wave = yes

scene The Narrows: the ring draws in
  given stop = 5
  | s l e s |
  | l e s s |
  | e s s l |
  then seconds between gates >= 6
  then seconds between gates <= 9.6
  then full cannons asked for = 1
  then friend sends shield = yes

scene Dust Road: the middle is hidden
  given stop = 6
  | l s d e |
  | s d e l |
  | d e l s |
  then seconds between rocks >= 4.5
  then seconds between rocks <= 7.2
  then whole swirls asked for = 3
  then friend sends double shot = yes

scene Roundabout: two swirls at a time
  given stop = 7
  | s e l d |
  | e l d s |
  | l d s e |
  then seconds between gates >= 5.25
  then seconds between gates <= 8.4
  then ships that may be lost = 0
  then friend sends full cannon = yes

scene Home: all of it at once
  given stop = 8
  | d s e l |
  | s e l d |
  | e l d s |
  then seconds between rocks >= 5.25
  then seconds between rocks <= 8.4
  then seconds between gates >= 4.5
  then seconds between gates <= 7.2
  then gates asked for = 3
