# Kubo: hop from cube to cube until the whole board is lit, wasting as few hops as you can, while dangers drop in,
# follow you and put the lights out again.
#
# The board is a stair seen from a corner: a hop goes one row up or down and one column left or right, so the cubes a hop
# apart touch at a corner on the maps. Rows and columns count from 1 at the map's top left.
#
# hop ... = n       that many hops that way, each to its end (a spring's throw and all)
# tap ...           one way alone, let go at once; "roll from up to left" is a moment of up, of both, of left
# given unlit = n   every cube is lit but n: the one down left of the hero, and the first of the rest, row by row
# given die ...     a die that is already there, on the cube that way from the hero; "coming" is one still showing where
#                   it will be. The same for shadow, moth, glitch and comet
# when die comes    a die sets out as it does by itself
# due in            seconds until the first comes
# biting            dangers that can catch a hero now
# time              seconds since the rule's first "when"
game Kubo
goal score
risk lives
over game over
cute round, big heads, big eyes 0.5, soft colours 0.5

rule A game starts with three lives on the first stage, the start cube dark
  then lives = 3
  then score = 0
  then stage = 1
  then row = 1
  then column = 7
  then lit = 0
  then stomp left = yes
  then playing = yes

# ---- hops
# The way is the puzzle: a run of hops that each light a new cube pays up to four times as much.

rule A hop takes a third of a second, rest and all
  when hop down left = 4
  then time ~ 1.35

rule A hop goes one row and one column
  given row = 3
  given column = 7
  when hop up left | hop up right | hop down left | hop down right
  then row = 2 | 2 | 4 | 4
  then column = 6 | 8 | 6 | 8

rule One way alone hops to the corner clockwise of it, for whoever has no corners to push
  given row = 3
  given column = 7
  when tap up | tap right | tap down | tap left
  wait 0.4
  then row = 2 | 4 | 4 | 2
  then column = 8 | 8 | 6 | 6

rule A second way a moment after the first makes one hop to the corner between them
  given row = 3
  given column = 7
  when roll from up to left | roll from left to down | roll from right to up
  wait 0.8
  then row = 2 | 4 | 2
  then column = 6 | 6 | 8

rule A cube is lit by landing on it, and stays lit
  when hop down left
  then lit = 1
  when hop up right
  then lit = 2
  when hop down left
  then lit = 2

rule A new cube pays ten, and more in a run of them: one more time for every four, up to four times
  given run = 0 | 3 | 4 | 8 | 12 | 30
  when hop down left
  then score = 10 | 10 | 20 | 30 | 40 | 40

rule A hop onto a lit cube pays nothing
  given row = 3
  given column = 7
  given unlit = 2
  when hop up left
  then score = 0

rule A hop onto a lit cube ends the run
  given row = 3
  given column = 7
  given run = 8
  given unlit = 2
  when hop up left
  when hop down right
  when hop down left
  then score = 10

rule Off the board the hero falls, and loses a life
  when hop up left
  then falling = yes
  then lives = 3
  wait 1.2
  then falling = no
  then lives = 2
  then row = 1

rule A lost life leaves the board as it was
  when hop down left
  when hop up right
  when hop up left
  wait 1.2
  then lives = 2
  then lit = 2

rule A lost life ends the run
  given run = 8
  when hop up left
  wait 1.2
  when hop down right
  then score = 10

# ---- the cubes
# Each kind of cube bends the way: lamps shorten it, cracked cubes close it, switches undo it, springs leap over it.

rule A lamp lights the four cubes round it
  given stage = 2
  when hop down left
  when hop down right
  then lit = 2
  wait 0.2
  then lit = 5

rule A lamp pays ten for each cube it lights, whatever the run
  given stage = 2
  given run = 8
  when hop down left
  when hop down right
  then score = 60
  wait 0.2
  then score = 90

rule A lamp lit by a lamp passes the light on, a moment later
  given stage = 12
  when hop down left
  wait 0 | 0.12 | 0.21 | 0.3
  then lit = 1 | 4 | 6 | 8

rule A lamp works once
  given stage = 2
  given unlit = 2
  when hop down left
  when hop down right
  wait 0.2
  then lit = 27
  then score = 10

rule A cracked cube holds the first time
  given stage = 3
  given row = 2
  given column = 4
  when hop down right
  when hop up right
  then cubes = 25

rule A cracked cube is gone when it is left after the second landing
  given stage = 3
  given row = 2
  given column = 4
  when hop down right
  when hop up right
  when hop down left
  when hop up left
  then cubes = 24

rule Where a cracked cube was the hero falls
  given stage = 3
  given row = 2
  given column = 4
  when hop down right
  when hop up right
  when hop down left
  when hop up left
  when hop down right
  then falling = yes

rule A cracked cube the rest of the board hangs on holds
  given stage = 11
  given row = 4
  given column = 7
  when hop up right
  when hop down left
  when hop up right
  when hop down left
  when hop up right
  then cubes = 25
  then falling = no

rule A switch turns the rest of its row off
  given stage = 4
  given unlit = 2
  when hop down left = 2
  then lit = 20
  then score = 10

rule A spring throws the hero two cubes on, the same way
  given stage = 5
  when hop down left = 2
  then row = 5
  then column = 3
  then lit = 3
  then score = 30

rule A spring can throw a hero off the board
  given stage = 5
  given row = 6
  given column = 6
  when hop up right
  then falling = yes

# ---- the balloons
# Two ways out of a corner, worth points to those who do not need them.

rule A hop onto a balloon beside the board rides it, once
  given row = 5
  given column = 3
  when hop up left
  then riding = yes
  then balloons = 1

rule A balloon takes the hero back to the start
  given row = 5
  given column = 3
  when hop up left
  wait 1.8
  then riding = no
  then row = 1
  then lit = 1
  then lives = 3

rule A balloon can be taken once
  given row = 5
  given column = 3
  when hop up left
  wait 1.8
  given row = 5
  given column = 3
  when hop up left
  then falling = yes

rule Nothing catches a hero on a balloon, nor just after
  given row = 5
  given column = 3
  when hop up left
  wait 1.75
  then grace ~ 0.8

rule A shadow cannot bite a hero on a balloon
  given row = 5
  given column = 3
  given shadow down left
  when hop up left
  then biting = 0

rule A shadow that lost its hero is gone in two and a half seconds
  given row = 5
  given column = 3
  given shadow down left
  when hop up left
  wait 2.3 | 2.7
  then dangers = 1 | 0

# ---- dangers
# Every danger shows itself before it can hurt, and each asks for something else: look up, keep moving, guard the lit cubes,
# keep away, get off the line.

rule A die, a shadow or a glitch catches the hero who hops onto it
  given die down left | shadow down left | glitch down left
  when hop down left
  then caught = yes

rule Being caught costs a life, and takes every danger away
  given die down left | shadow down left | glitch down left
  when hop down left
  wait 1.3
  then caught = no
  then lives = 2
  then row = 1
  then dangers = 0

rule After a lost life nothing catches the hero for two seconds
  when hop up left
  wait 1.15
  then grace ~ 2
  given die down left
  when hop down left
  then caught = no

rule A danger still showing itself is harmless, then bites
  given die coming down left
  when hop down left
  then caught = no
  wait 0.9
  then caught = yes

rule A glitch does not bite a hero who stands where it shows
  given glitch coming down left
  when hop down left
  wait 1
  then caught = no
  then dangers = 0

# die

rule A die shows for a second, then drops onto one of the top two rows
  given grace = 9
  when die comes
  wait 0.9 | 1.1
  then dangers = 1
  then biting = 0 | 1
  then danger row <= 2

rule A die bounces down a row every three quarters of a second
  given row = 6
  given column = 2
  given die on the start
  wait 0.7 | 1 | 1.8
  then danger row = 1 | 2 | 3

rule A die is gone after five bounces, or off the foot of the board
  given grace = 9
  when die comes
  wait 5.4
  then dangers = 1
  wait 1.2
  then dangers = 0

rule A die bounces to either side, a WICKED one always to the nearest hero's, a CHILL one always to the other
  given chill | sharp | wicked
  given row = 6
  given column = 2
  then dice to your side in a hundred >= 0 | 40 | 100
  then dice to your side in a hundred <= 0 | 60 | 100

rule CHILL dangers are as slow as a time round less, WICKED ones as fast as one more
  given chill | wicked
  given stage = 14
  then dangers speed ~ 0.85 | 1.15

# shadow

rule A shadow shows at the start for a second, four hops behind
  when hop down left = 4
  when shadow comes
  then danger row = 1
  wait 0.9
  then dangers = 1
  then biting = 0

rule A shadow follows the hero's own hops
  when hop down left = 4
  when shadow comes
  wait 3.5 | 3.8
  then danger row >= 4
  then caught = no | yes

rule There is no shadow before the hero has hopped four times
  when hop down left = 3
  when shadow comes
  then dangers = 0

# moth

rule A moth turns off a lit cube it lands on, every second and a half or so
  given row = 6
  given column = 2
  given unlit = 1
  given moth on the start
  wait 2
  then lit = 20
  wait 0.4
  then lit = 19

rule A moth catches no one; a hero who lands on it shoos it for two hundred
  given moth down left
  when hop down left
  then caught = no
  then dangers = 0
  then score = 210

# glitch

rule A glitch shows two hops or more away, and bites after a second
  when glitch comes
  then danger hops away >= 2
  wait 0.9
  then biting = 0
  wait 0.2
  then biting = 1

rule A glitch stays three and a half seconds
  when glitch comes
  wait 4.4
  then dangers = 1
  wait 0.2
  then dangers = 0

# comet

rule A comet shows its line for over a second, then streaks down it from the top row
  when comet comes
  wait 1.2
  then caught = no
  wait 0.3
  then caught = yes

rule Whoever hops off a comet's line while it shows is left alone
  when comet comes
  when hop down left
  when hop down right
  wait 1.5
  then caught = no

rule Whoever just stands at the start is found by comets alone
  given stage =                           8 | 11 |   14
  then seconds you last standing still ~ 60 | 20 | 17.6

rule A comet is over the board in about a second
  given row = 6
  given column = 6
  when comet comes
  wait 2.2
  then dangers = 1
  wait 0.3
  then dangers = 0
  then caught = no

# ---- when dangers come
# A stage starts calm and fills up, one kind at a time.

rule Each danger of the stage comes when it is due
  given stage = 2
  given grace = 20
  wait 5.8
  then dangers = 0
  wait 0.4
  then dangers = 1

rule Another comes as long after the last one is gone
  given stage = 2
  given grace = 60
  given row = 7
  given column = 2
  wait 6.1 | 13.1 | 20.1
  then dangers = 1 | 0 | 1

rule After a lost life the next danger comes within four seconds
  given stage = 2 | 5 | 14
  when hop up left
  wait 1.12
  then die due in ~ 4 | 4 | 4

# ---- the stomp
# One way out of a tight spot on every stage, so when to use it matters.

rule A stomp stuns what is a row and two columns away or nearer, for three seconds and a hundred points
  given die down left | shadow down left | moth down left | die two down left
  when stomp
  then score = 100 | 100 | 100 | 0
  then stunned = 1 | 1 | 1 | 0

rule A stunned danger does not bite
  given shadow down left
  when stomp
  wait 2
  when hop down left
  then caught = no
  wait 1
  then caught = yes

rule A stomp shakes a glitch apart, and a comet pays it no heed
  given glitch down left | comet coming down left
  when stomp
  then dangers = 0 | 1
  then score = 100 | 0

rule There is one stomp a stage
  when stomp
  then stomp left = no
  given die down left
  when stomp
  then score = 0

# ---- the star
# A prize far away: go for it, or keep the run?

rule A star comes when a third of the cubes are lit, three hops away or more
  given unlit = 15 | 14
  wait 0.1
  then star = no | yes

rule A star is far when it comes, and stays seven seconds
  given unlit = 14
  wait 0.1
  then star hops away >= 3
  wait 6.7
  then star = yes
  wait 0.4
  then star = no

rule A second star comes when two thirds are lit, and no third
  given unlit = 7
  wait 7.3
  then star = yes
  wait 7.2
  then star = no

rule A star pays five hundred
  given star down left
  when hop down left
  then score = 510
  then star = no

# ---- the end of a stage
# Quick, careful play that leaves the balloons alone pays best.

rule The stage is cleared when every cube is lit
  given unlit = 2 | 1
  when hop down left
  then stage cleared = no | yes

rule Each balloon left pays 250, no life lost 1000, and every second under one a cube 20
  given unlit = 1
  given stage time = 10 | 30
  when hop down left
  then score = 1710 | 1510

rule A life lost on the stage costs the thousand
  when hop up left
  wait 1.2
  given unlit = 1
  given stage time = 30
  when hop down left
  then score = 510

rule A stage waits for light still passing between lamps
  given stage = 12
  given unlit = 1
  when hop down left
  then stage cleared = no
  wait 0.15
  then stage cleared = yes

rule The next stage comes after three and a half seconds
  given unlit = 1
  when hop down left
  wait 3.3 | 3.5
  then stage = 1 | 2

rule A new stage is dark, and its stomp is back
  given unlit = 1
  when hop down left
  wait 3.5
  then lit = 0
  then stomp left = yes

rule A new stage can be looked at for two seconds before it is played
  given unlit = 1
  when hop down left
  wait 5.3 | 5.6
  then playing = no | yes

rule A press after a second and a half goes on to it
  given unlit = 1
  when hop down left
  wait 1.5
  when press
  then stage = 1
  wait 0.2
  when press
  then stage = 2

rule A hop starts the stage early
  given unlit = 1
  when hop down left
  wait 3.5
  wait 0.4
  when hop down left
  then playing = yes
  then row = 2

rule After the last stage they come again from the sixth, the dangers a little faster each time
  given stage = 14 | 15 | 16 | 23 | 24 | 60
  then cubes = 36 | 21 | 28 | 36 | 21 | 21
  then dangers speed ~ 1 | 1.15 | 1.15 | 1.15 | 1.3 | 1.9

# ---- the bonus stage
# A race against the clock, with nothing to lose.

rule A bonus stage pays fifty more a cube, and five thousand for them all
  given stage = 6
  given unlit = 2 | 1
  when hop down left
  wait 0.2
  then score = 60 | 5060

rule A bonus stage lasts fifteen seconds, lit or not
  given stage = 6
  wait 14.8
  then stage cleared = no
  wait 0.3
  then stage cleared = yes
  then score = 0

rule A fall on a bonus stage costs no life
  given stage = 6
  when hop up left
  wait 1.2
  then lives = 3
  then falling = no

# ---- lives
# Good play earns lives, and a lost game can be taken up where it ended.

rule A life is won at ten thousand points
  given score = 9980 | 9990
  when hop down left
  then lives = 3 | 4

shares second chance
  where place is stage
  where lose the game is given lives = 1; when hop up left; wait 1.1
  where full is 3

rule Going on finds the board as it was, and the hero at the top
  given lives = 1
  when hop down left
  when hop up right
  when hop up left
  wait 2.2
  when press
  then lit = 2
  then row = 1

# ---- two heroes
# Two light one board together, each for their own points.

rule A second hero joins at any time beside the start, with three lives
  when second press
  then second in = yes
  then second lives = 3
  then second row = 2
  then second column = 8
  then lives = 3

rule Two heroes side by side pay each other a hundred, every four seconds at most
  when second press
  when hop down left
  then score = 110
  then second score = 100
  when hop up right
  when hop down left
  then score = 120
  then second score = 100

rule Each hero is paid for the cubes they light
  when second press
  when second hops down right
  then second score = 10
  then score = 0

rule One hero plays on while the other is out
  given lives = 1
  when second press
  when hop up left
  wait 1.2
  then playing = yes
  then continue offered = no
  when second hops down right
  then second row = 3

# ---- the stages

key @ start
key o cube
key L lamp
key C cracked cube
key S switch
key J spring
key b balloon

scene First light
  given stage = 1
  then kinds of danger = 0
  |      @      |
  |     o o     |
  |    o o o    |
  | b o o o o b |
  |  o o o o o  |
  | o o o o o o |

scene Lamplight
  given stage = 2
  then die due in ~ 6
  then another die after ~ 7
  then kinds of danger = 1
  |       @       |
  |      o o      |
  |     o L o     |
  |    o o o o    |
  | b o L o L o b |
  |  o o o o o o  |
  | o o L o L o o |

scene Thin ice
  given stage = 3
  then die due in ~ 8
  then another die after ~ 8
  then moth due in ~ 14
  then another moth after ~ 12
  then kinds of danger = 2
  |    @    |
  |   o o   |
  |b o C o  |
  | o C C o |
  |o o C o o|
  | o C C o |
  |  o C o b|
  |   o o   |
  |    o    |

scene Night shift
  given stage = 4
  then moth due in ~ 10
  then another moth after ~ 12
  then shadow due in ~ 7
  then another shadow after ~ 6
  then kinds of danger = 2
  |     o @ o     |
  |    o o o o    |
  |   o S o o o   |
  |b o o o o o o b|
  | o o o o S o o |

scene Springtime
  given stage = 5
  then die due in ~ 7
  then another die after ~ 8
  then glitch due in ~ 12
  then another glitch after ~ 6
  then kinds of danger = 2
  |      @      |
  |     o o     |
  |    J o J    |
  | b o o o o b |
  |  o   J   o  |
  | o o o o o o |
  |  o o o o o  |

scene Starlight
  given stage = 6
  then bonus stage = yes
  then kinds of danger = 0
  |   o o @ o o   |
  |    o L L o    |
  |   b o o o b   |
  |    o L L o    |
  |   o o o o o   |

scene Mixtape
  given stage = 7
  then die due in ~ 6
  then another die after ~ 6
  then moth due in ~ 16
  then another moth after ~ 12
  then shadow due in ~ 10
  then another shadow after ~ 6
  then kinds of danger = 3
  |       @       |
  |      o o      |
  |     L o L     |
  |  b o C o C b  |
  |   o o S o o   |
  |  o L o o L o  |
  | o o C o C o o |

scene Hourglass
  given stage = 8
  then die due in ~ 6
  then another die after ~ 6
  then moth due in ~ 15
  then another moth after ~ 11
  then glitch due in ~ 9
  then another glitch after ~ 5
  then kinds of danger = 3
  | o o @ o o |
  |  o L o L  |
  |   o C o   |
  |  b J o b  |
  |   o o o   |
  |  o L S o  |
  | o o o o o |

scene Checkers
  given stage = 9
  then die due in ~ 8
  then another die after ~ 6
  then shadow due in ~ 6
  then another shadow after ~ 5
  then glitch due in ~ 12
  then another glitch after ~ 5
  then kinds of danger = 3
  |      @      |
  |     L o     |
  |    o J o    |
  | b L o o L b |
  |  o o C o o  |
  |   o L o L   |
  |    o J o    |
  |     o o     |
  |      o      |

scene Twin peaks
  given stage = 10
  then die due in ~ 5
  then another die after ~ 5
  then moth due in ~ 12
  then another moth after ~ 10
  then shadow due in ~ 8
  then another shadow after ~ 5
  then glitch due in ~ 14
  then another glitch after ~ 6
  then kinds of danger = 4
  |    @       o    |
  |   o o     o o   |
  |  o L o   o L o  |
  | o C o o o o C o |
  |b o o S o o o o b|
  | o o o o L o o o |

scene Bridges
  given stage = 11
  then die due in ~ 5
  then another die after ~ 6
  then moth due in ~ 12
  then another moth after ~ 10
  then comet due in ~ 8
  then another comet after ~ 7
  then kinds of danger = 3
  |   @         o   |
  |  o o       o o  |
  | o L o C C o L o |
  |b o o o C o o o b|
  |   o o     o o   |

scene Lanterns
  given stage = 12
  then die due in ~ 11
  then another die after ~ 7
  then moth due in ~ 6
  then another moth after ~ 8
  then glitch due in ~ 9
  then another glitch after ~ 5
  then kinds of danger = 3
  |     @     |
  |    L L    |
  |   L o L   |
  |b o L L o b|
  | L o S o L |
  |  o L L o  |
  |   L o L   |
  |    o o    |
  |     o     |

scene Stepping stones
  given stage = 13
  then die due in ~ 12
  then another die after ~ 6
  then shadow due in ~ 6
  then another shadow after ~ 5
  then glitch due in ~ 8
  then another glitch after ~ 5
  then kinds of danger = 3
  |      @      |
  |     o o     |
  |    o J o    |
  |   o     o   |
  |  o J   J o  |
  | b o o o o b |
  |  o o o o o  |
  when hop down left
  when hop down right      # a spring that throws onto a spring
  then row = 7
  then column = 11
  then lit = 4

scene Grand stair
  given stage = 14
  then die due in ~ 4
  then another die after ~ 5
  then moth due in ~ 10
  then another moth after ~ 9
  then shadow due in ~ 7
  then another shadow after ~ 5
  then glitch due in ~ 12
  then another glitch after ~ 5
  then comet due in ~ 15
  then another comet after ~ 8
  then kinds of danger = 5
  |        @        |
  |       o o       |
  |      o L o      |
  |     o C C o     |
  |  b o o S o o b  |
  |   o L o o J o   |
  |  o o C o C o o  |
  | o L o o S o L o |
  given row = 5
  given column = 11
  when hop down right      # a spring that throws onto a lamp
  wait 0.2
  then row = 8
  then column = 14
  then lit = 4
