# Meteors: turn, thrust and shoot in a field whose edges join, breaking big slow rocks into small fast ones until none
# is left, and aiming rather than spraying.
#
# The field is square. Places and lengths are shares of its side, across (0 left, 1 right) and down (0 top, 1 bottom);
# speeds are shares of it a second. Headings are degrees clockwise from straight up.
#
# Without "given wave" the field holds one large rock that lies still in a corner, and no saucer is on its way.
# given wave = n      that wave's rocks, as they come
# turn, thrust        for so many seconds
# shoot ...           a still rock or a saucer is put ahead of the ship and shot
# ... hits you        it flies into the ship, which has no grace left
# aside               how far beside the ship's middle it comes
# times               what the next hit is multiplied by
# grace               seconds the ship cannot be hurt
game Meteors
goal score
risk lives
over game over
cute none

rule A game starts with three ships and three rocks, the ship in the middle, pointing up
  given wave = 1
  then lives = 3
  then score = 0
  then rocks = 3
  then across ~ 0.5
  then down ~ 0.5
  then heading = 0
  then speed = 0
  then grace ~ 2.5

# ---- flying
# The ship is heavy: it keeps going where it went, so every push has to be paid back.

rule The ship turns half way round in under a second
  when turn right = 0.5
  then heading ~ 103
  when turn left = 0.5
  then heading = 0

rule Thrust pushes the ship the way it points
  when turn right = 0.44
  when thrust = 0.5
  then speed ~ 0.175
  then across > 0.52
  then down ~ 0.5

rule The ship glides on when the thrust ends, and turning does not change its way
  when thrust = 0.5
  when turn right = 0.5
  then speed ~ 0.147
  then across ~ 0.5
  wait 2
  then speed ~ 0.073

rule The ship goes no faster than half the field a second
  when thrust = 3
  then speed = 0.5

rule What leaves the field comes back on the other side
  given down = 0.02
  when thrust = 0.6
  then down > 0.8

# ---- shooting
# A shot that hits makes the next worth more; a shot wasted starts over. Aim.

rule A held trigger shoots between four and five times a second
  when hold fire = 0.8
  then shots ~ 4

rule A shot is gone after crossing a little more than half the field
  when shoot into space
  wait 0.75
  then shots = 1
  wait 0.15
  then shots = 0

rule A shot comes back on the other side too
  given down = 0.1
  when shoot into space
  wait 0.4
  then shot down > 0.7

rule A smaller rock pays more
  when shoot large rock | shoot medium rock | shoot small rock
  then score = 20 | 50 | 100

rule Every five hits without a miss are worth one more time, up to four
  given hits in a row = 0 | 4 | 5 | 10 | 15 | 40
  when shoot small rock
  then score = 100 | 100 | 200 | 300 | 400 | 400

rule A shot that hits nothing, or a lost ship, starts the count again
  given hits in a row = 15
  when shoot into space | rock hits you
  wait 1
  then times = 1

# ---- rocks
# Each hit makes the field more crowded before it makes it emptier.

rule A large rock breaks into two medium ones, those into two small ones, and those into nothing
  when shoot large rock | shoot medium rock | shoot small rock
  then medium rocks = 2 | 0 | 0
  then small rocks = 0 | 2 | 0
  then rocks = 3 | 3 | 1

rule The halves fly apart
  when shoot large rock | shoot medium rock
  wait 1
  then nearest two halves > 0.06 | 0.1

rule A rock's size is what can be hit
  then large rock across ~ 0.1176
  then medium rock across ~ 0.0647
  then small rock across ~ 0.0324

rule The last rock brings the next wave at once, clear of the ship
  given wave = 1 | 4
  when shoot every rock
  then wave = 2 | 5
  then nearest rock >= 0.155

# ---- crystals
# A prize out in the field: a reason to leave the safe middle.

rule A large or medium rock leaves a crystal one time in three, a small one never
  then crystals in a hundred large rocks ~ 33
  then crystals in a hundred medium rocks ~ 33
  then crystals in a hundred small rocks = 0

rule A crystal pays five hundred, whatever the hits in a row
  given hits in a row = 15
  when fly through crystal
  then score = 500
  then crystals = 0

rule Each crystal after the first pays five hundred more, up to two thousand, until one is let fade
  when fly through crystal = 1 | 2 | 4 | 5
  then score = 500 | 1500 | 5000 | 7000

rule A crystal let fade starts the count again
  when fly through crystal = 2
  when crystal fades
  when fly through crystal
  then score = 2000

rule A crystal is there for seven seconds
  given crystals = 1
  wait 6.9
  then crystals = 1
  wait 0.2
  then crystals = 0

rule There are three crystals at most
  given crystals = 3
  when shoot large rock = 10
  then crystals = 3

# ---- jumping
# A way out that usually works: one jump in twenty is the ship's last.

rule A jump puts the ship somewhere clear of rocks, standing still
  given wave = 8
  when thrust = 0.5
  when safe jump
  then speed = 0
  then nearest rock > 0.13

rule One jump in twenty costs the ship
  then ships lost in a hundred jumps ~ 5

# ---- the saucer
# It will not let the player sit and turn in the middle.

rule A saucer flies across in eight seconds and is gone
  when saucer comes
  then saucer = yes
  wait 7.9
  then saucer = yes
  wait 0.6
  then saucer = no

rule Saucers come by themselves, the next after a wait that begins when the last is gone
  given saucers come
  wait 8.9 | 18.1 | 25.5 | 45
  then saucers that came >= 0 | 1 | 1 | 2
  then saucers that came <= 0 | 1 | 1 | 3

rule A saucer fires its first shot after half its wait, and then once every full wait
  given wave = 1
  given grace = 9
  when saucer comes
  wait 0.65 | 0.75 | 2 | 2.2
  then saucer shots = 0 | 1 | 0 | 1

rule The better its AI, the truer a large saucer aims; a small one always does
  given chill | sharp | wicked | chill
  when large saucer shoots | large saucer shoots | large saucer shoots | small saucer shoots
  then aim off <= 34.5 | 20.1 | 9.2 | 2.4

rule CHILL saucers are as keen as two waves before, WICKED ones as three waves on
  given chill | wicked
  given wave = 6 | 2
  then seconds between saucer shots ~ 1.04 | 0.92
  then latest saucer ~ 14.4 | 13.2

rule A saucer's shots are slower than yours, and gone in under a second
  when large saucer shoots
  then saucer shot speed ~ 0.382
  wait 1
  then saucer shots = 0

rule A small saucer pays five times a large one
  when shoot large saucer | shoot small saucer
  then score = 200 | 1000
  then saucer = no

rule A saucer counts as a hit in a row
  given hits in a row = 5
  when shoot large saucer
  then score = 400

# ---- losing a ship
# The field goes on without the ship, and waits until there is room for the next.

rule A rock, a saucer and a saucer's shot each cost a ship
  when rock hits you | saucer hits you | saucer shot hits you
  then ship = no
  then lives = 2

rule Only what touches the ship costs one
  given aside =   0.07 |          0.08 |           0.035 |           0.045 |                0.012 |                0.022
  when   rock hits you | rock hits you | saucer hits you | saucer hits you | saucer shot hits you | saucer shot hits you
  then ship = no | yes | no | yes | no | yes

rule Whatever the ship flies into breaks too, and pays nothing
  when rock hits you | saucer hits you
  then score = 0
  then medium rocks = 2 | 0
  then saucer = no

rule The next ship comes after a second and a half
  given across = 0.2
  when rock hits you
  wait 1.5 | 1.7
  then ship = no | yes

rule The next ship is at rest in the middle, with two and a half seconds of grace
  given across = 0.2
  when rock hits you
  wait 1.7
  then across ~ 0.5
  then speed = 0
  then grace ~ 2.5

rule The next ship waits until no rock is near the middle
  when rock hits you
  given rock in the middle
  wait 5
  then ship = no
  given middle clear
  wait 0.5
  then ship = yes

rule Nothing hurts the ship during its grace
  given grace = 1
  when rock flies at you
  then ship = yes
  wait 1.1
  then ship = no

rule A ship is won every ten thousand points
  given score = 9980 | 9900 | 19900
  when shoot large rock | shoot small rock | shoot small rock
  then lives = 4

# ---- the end

shares another game
  where place is wave
  where lose the game is given lives = 1; when rock hits you
  where full is 3

# ---- wave by wave
# One rock more each wave, and the saucers come and shoot more often. The first two are slower, to learn to steer.

rule What each wave brings
  given wave =                            1 |     2 |     3 |     4 |     5 |     6 |     7 |     8 |    12 |    20
  then large rocks =                      3 |     4 |     5 |     6 |     7 |     8 |     9 |    10 |    14 |    14
  then slowest rock >=                0.023 | 0.031 | 0.036 | 0.036 | 0.036 | 0.036 | 0.036 | 0.036 | 0.036 | 0.036
  then fastest rock <=                0.053 | 0.069 | 0.081 | 0.081 | 0.081 | 0.081 | 0.081 | 0.081 | 0.081 | 0.081
  then soonest saucer ~                   9 |   8.4 |   7.8 |   7.2 |   6.6 |     6 |   5.4 |   5.4 |   5.4 |   5.4
  then latest saucer ~                   18 |  16.8 |  15.6 |  14.4 |  13.2 |    12 |  10.8 |  10.8 |  10.8 |  10.8
  then seconds between saucer shots ~   1.4 |  1.28 |  1.16 |  1.04 |  0.92 |   0.8 |   0.7 |   0.7 |   0.7 |   0.7

rule Whoever just stands in the middle is hit within half a minute, and twice as soon on the sixth wave
  given sharp | sharp | sharp | wicked | wicked
  given wave =                             1 |  3 |  6 |    1 |    6
  then seconds you last standing still ~ 25.3 | 17 | 12 | 18.6 | 10.7

rule Small saucers come from five thousand points on, and more of them each wave
  given score =                     4990 | 5000 | 5000 | 5000 | 5000 | 5000 | 5000
  given wave =                         1 |    1 |    2 |    3 |    5 |    8 |   20
  then small saucers in a hundred ~    0 |   33 |   38 |   43 |   53 |   68 |   75
