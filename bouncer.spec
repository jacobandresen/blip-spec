# Bouncer: keep a ball up with a bat until it has broken every brick of the wall, catching the prizes that fall and
# breaking many bricks in one flight for more points.
#
# The wall has room for ten bricks across and six down.
#
# Places are shares of the field: across it (0 left, 1 right) and down it (0 top, 1 bottom). Speeds are shares of its
# width a second; the field is a sixteenth higher than it is wide.
# ball angle        degrees off straight up or straight down, whichever way it goes; more than 0 leans right
# pace              the speed the ball leaves the bat or a brick with; it may gain on that in flight
# land at = p       the ball falls straight onto the bat, p of half its width right of the middle
# meet = way        it falls straight onto the middle of a bat going that way; "meet dashing", of one that dashes
# strike row = n    the ball breaks a plain brick of row n, 1 being the top one
# break = n         it breaks n plain bricks of the bottom rows, without touching the bat
# full wall = yes   every brick stands, and none is steel or a bomb
# lose ball         a ball falls past the bat, once one is in play
# aside             how far beside the middle of the bat a prize falls
game Bouncer
goal score
risk lives
cute gentle

rule A game starts with three lives and a full wall, the ball waiting on a bat in the middle
  then lives = 3
  then level = 1
  then score = 0
  then bricks = 60
  then bat at ~ 0.5
  then bat width ~ 0.167
  wait 3
  then waiting = yes

rule A press serves the ball up and well to one side
  when press
  then waiting = no
  then ball rising = yes
  then ball lean >= 34
  then ball lean <= 44
  then ball speed ~ 0.5

# ---- the bat
# The bat reaches every ball that is seen in time, and a dash saves the ones that were not.

rule The bat crosses the field in under two seconds and stops at the walls
  when bat left = 0.5
  then bat at ~ 0.208
  when bat right = 0.5
  then bat at ~ 0.5
  when bat right = 2
  then bat at ~ 0.917

rule The waiting ball goes with the bat
  when bat left = 0.5
  then ball across ~ 0.208

rule Two quick taps the same way dash, nearly twice as fast and easing off
  when dash right = 0.35
  then bat at >= 0.77
  then bat at <= 0.84

rule Two slow taps do not dash
  when slow taps right = 0.35
  then bat at <= 0.74

# ---- off the bat and the walls
# The player aims: where and how the bat meets the ball decides where it goes.

rule Where the ball lands on a still bat aims it
  when land at = -1 | -0.5 | 0.5 | 1
  then ball angle ~ -66 | -33 | 33 | 66
  then ball rising = yes
  then curving = none

rule A ball that only touches the edge of the bat comes back, and one further out is lost
  when fall past = 1.1 | -1.1 | 1.3 | -1.3
  then ball rising = yes | yes | no | no

rule The middle of a still bat sends the ball straight up, at its pace
  when land at = 0
  then ball lean <= 3
  then ball speed ~ 0.5

rule A moving bat drags the ball along and makes it curve that way
  when meet = right | left
  then ball angle ~ 12 | -12
  then curving = right | left
  wait 0.7
  then ball angle ~ 24.6 | -24.6

rule The side walls turn the ball round
  given ball at = 0.9 | 0.1
  given ball height = 0.6
  given ball angle = 45 | -45
  wait 0.4
  then ball angle ~ -41 | 41
  then ball rising = yes

rule The top turns the ball down
  given bricks = 1
  given ball at = 0.8
  given ball height = 0.1
  given ball angle = 10
  wait 0.4
  then ball rising = no

rule A ball in flight steepens and gains speed
  given ball at = 0.2
  given ball height = 0.85
  given ball angle = 60
  wait 0.8
  then ball angle ~ 50
  then ball speed ~ 0.57

# ---- bricks
# Many bricks in one flight pay most, so it is worth sending the ball in behind the wall.

rule A higher row pays more, and each level as much again
  given level = 1 | 1 | 1 | 1 | 1 | 1 | 3
  given full wall = yes
  when strike row = 1 | 2 | 3 | 4 | 5 | 6 | 6
  then score = 60 | 50 | 40 | 30 | 20 | 10 | 30
  then bricks = 59

rule Bricks broken before the ball is back on the bat multiply, up to five times
  when break = 1 | 2 | 3 | 4 | 5 | 6
  then score = 10 | 30 | 60 | 100 | 150 | 200

rule The run ends when the ball is back on the bat
  when break = 3
  when land at = 0
  when break
  then score = 70

rule The bell behind the wall pays for each ring, and more for each one before the ball is back, up to five times
  given level = 1 | 1 | 1 | 2
  when ring bell = 1 | 2 | 6 | 1
  then score = 250 | 750 | 5000 | 500

rule The bell's count ends when the ball is back on the bat
  when ring bell = 2
  when land at = 0
  when ring bell
  then score = 1000

rule A brick turns the ball back
  when strike row = 6
  then ball rising = no

rule Every brick quickens the ball, up to a limit
  when break = 0 | 1 | 10 | 25 | 30
  then pace ~ 0.5 | 0.515 | 0.646 | 0.865 | 0.875

rule Breaking every brick brings the next level after a pause
  given level = 1 | 3
  given bricks = 1
  when break
  then level = 1 | 3
  wait 1.6
  then level = 2 | 4

rule A bat that is always there breaks the first wall in a little over a minute, and later ones, with their bombs, sooner
  given level = 1 | 2 | 4 | 8
  then seconds a wall stands >= 55 | 38 | 40 | 36
  then seconds a wall stands <= 95 | 62 | 70 | 60

rule The ball is the opponent: the better its AI, the quicker it starts and the faster it gets
  given chill | sharp | wicked
  then pace ~ 0.4375 | 0.5 | 0.5625
  when break = 40
  then pace ~ 0.75 | 0.875 | 0.969

rule A level starts with a new wall, the ball waiting at the first pace
  given bricks = 1
  when break
  wait 1.6
  then bricks > 0
  then waiting = yes
  then pace ~ 0.5

rule Steel takes two hits, and pays only when it breaks
  given full wall = yes
  when strike steel
  then bricks = 60
  then score = 0
  then ball rising = no
  when strike steel again
  then bricks = 59
  then score = 10

rule A bomb takes the eight bricks round it along, and sets off a bomb among them
  given full wall = yes
  given bombs side by side = 1 | 2
  when strike bomb
  then bricks = 51 | 48

rule A ball that breaks nothing for five seconds bends toward the nearest brick as it rises
  given bricks = 1       # in the middle of the top row
  given ball at = 0.2
  given ball height = 0.9
  given ball angle = -20
  given time without a brick = 4.4 | 5
  wait 0.5
  then ball angle < -5 | 45
  then ball angle > -30 | 0

# ---- what falls out
# Prizes tempt the bat away from under the ball.

rule A prize falls slowly enough to be reached
  given prize height = 0.2
  wait 1
  then prize height ~ 0.434

rule About three bricks in ten let something fall
  when break all = 60
  then prizes let fall >= 6
  then prizes let fall <= 32

rule The bat catches a prize with any part of it, and none that falls beside it
  given aside = 0.105 | 0.125
  when catch wide
  then bat width ~ 0.27 | 0.167

rule A wide or a narrow bat lasts eight seconds
  when catch wide
  then bat width ~ 0.27
  when catch narrow
  then bat width ~ 0.096
  wait 7.8
  then bat width ~ 0.096
  wait 0.4
  then bat width ~ 0.167

rule A slow ball goes at six tenths of its pace for eight seconds
  when catch slow
  when land at = 0
  then ball speed ~ 0.3
  wait 8.2
  when land at = 0
  then ball speed ~ 0.5

rule A life that falls out is one life more
  when catch life
  then lives = 4

rule A multi makes three balls, never more
  when catch multi
  then balls = 3
  when catch multi
  then balls = 3

rule Of several balls only the last one lost costs a life
  given level = 2
  when catch multi
  when lose ball
  when lose ball
  then balls = 1
  then lives = 3
  when lose ball
  then lives = 2

rule Fire goes through plain bricks, but not through steel
  given full wall = yes
  when catch fire
  when strike row = 6
  then ball rising = yes
  when strike steel
  then bricks = 59
  then ball rising = no

rule Fire lasts five seconds
  given full wall = yes
  when catch fire
  wait 4.8 | 5.1
  when strike row = 6
  then ball rising = yes | no

rule A ball met by a dashing bat breaks steel at one blow
  given full wall = yes
  when meet dashing
  when strike steel
  then bricks = 59
  then ball rising = no

rule A ball met by a dashing bat goes through one plain brick and bounces off the next
  given full wall = yes
  when meet dashing
  when strike row = 6
  then ball rising = yes
  when strike row = 6
  then ball rising = no

# ---- losing the ball
# The first level forgives; later a lost ball costs, but the wall stays as it was.

rule On level one a ball lost within ten seconds is given back
  when lose ball
  then lives = 3
  then waiting = yes

rule A ball is given back once a life, and twice a game
  when lose ball
  when lose ball
  then lives = 2
  when lose ball
  then lives = 2
  when lose ball
  when lose ball
  then lives = 0

rule Later in the ball's life, or on a later level, it is not given back
  given level = 1 | 2
  given ball's time in play = 11 | 0
  when lose ball
  then lives = 2

rule A lost life puts the bat back, at its own width
  given level = 2
  when catch wide
  when bat left = 0.3
  when lose ball
  wait 1.3
  then waiting = yes
  then bat at ~ 0.5
  then bat width ~ 0.167

rule A lost life eases the pace, and leaves the wall as it was
  given level = 2
  given full wall = yes
  when break = 1 | 20
  when lose ball
  wait 1.3
  then pace ~ 0.5 | 0.667
  then bricks = 59 | 40

shares second chance
  where place is level
  where lose the game is given lives = 1; given ball's time in play = 11; when lose ball
  where full is 3

rule Going on finds the wall as it was
  given level = 2
  given full wall = yes
  given lives = 1
  when break = 2
  when lose ball
  wait 1
  when press
  then bricks = 58

# ---- the levels
# Eight walls follow each other for ever. Steel comes with the fourth, bombs with the second.

key X brick

scene Full wall
  given level = 1 | 9
  then steel in a hundred ~ 0 | 30
  then most bombs = 0 | 4
  |XXXXXXXXXX|
  |XXXXXXXXXX|
  |XXXXXXXXXX|
  |XXXXXXXXXX|
  |XXXXXXXXXX|
  |XXXXXXXXXX|

scene Checkerboard
  given level = 2 | 10
  then steel in a hundred ~ 0 | 30
  then most bombs = 4 | 4
  |X X X X X |
  | X X X X X|
  |X X X X X |
  | X X X X X|
  |X X X X X |
  | X X X X X|

scene Block
  given level = 3 | 11
  then steel in a hundred ~ 0 | 30
  then most bombs = 4 | 4
  |  XXXXXX  |
  |  XXXXXX  |
  |  XXXXXX  |
  |  XXXXXX  |
  |  XXXXXX  |
  |  XXXXXX  |

scene Pyramid
  given level = 4 | 12
  then steel in a hundred ~ 5 | 30
  then most bombs = 4 | 4
  |    XX    |
  |   XXXX   |
  |  XXXXXX  |
  | XXXXXXXX |
  |XXXXXXXXXX|
  |XXXXXXXXXX|

scene Two pillars
  given level = 5 | 13
  then steel in a hundred ~ 10 | 30
  then most bombs = 4 | 4
  |XX      XX|
  |XX      XX|
  |XX      XX|
  |XX      XX|
  |XX      XX|
  |XX      XX|

scene Stripes
  given level = 6 | 14
  then steel in a hundred ~ 15 | 30
  then most bombs = 4 | 4
  |XXXXXXXXXX|
  |          |
  |XXXXXXXXXX|
  |          |
  |XXXXXXXXXX|
  |          |

scene Frame
  given level = 7 | 15
  then steel in a hundred ~ 20 | 30
  then most bombs = 4 | 4
  |XXXXXXXXXX|
  |X        X|
  |X        X|
  |X        X|
  |X        X|
  |XXXXXXXXXX|

scene Cross
  given level = 8 | 16
  then steel in a hundred ~ 25 | 30
  then most bombs = 4 | 4
  |X        X|
  | XX    XX |
  |   XXXX   |
  |   XXXX   |
  | XX    XX |
  |X        X|
