# Serpent: steer a snake that grows with every meal round a meadow, eating quickly for more points, without hitting a
# wall, an obstacle or itself.
#
# The board is made of cells, and the snake goes one cell a step. The board's size is each version's own; "share" is of
# its width and height together.
#
# eat            the next step lands on food (so "eat = 3" is three meals in three steps)
# step           that many steps straight on, or by the turns asked for, on a clear way
# wander         that many steps round and round, meeting nothing
# multiple       what the latest meal in a run of quick ones was multiplied by; 1 when there is no run
# time           seconds since the rule's first "when"
game Serpent
goal score
toward food share away
risk lives
over game over
cute round 0.5, big eyes, soft colours
tune quick steps = 16 | 22 | 28 | 34      # how long a run of quick meals waits for the next
tune mouse stays = 4 | 6 | 8 | 10         # seconds
tune meals a level = 3 | 5 | 7

rule A game starts with three lives, on level one, with a short snake going right
  then lives = 3
  then level = 1
  then score = 0
  then length = 4
  then direction = right
  then obstacles = 0

rule The snake steps faster each level, down to a limit
  given level = 1 | 2 | 6 | 11 | 12 | 20
  when step = 6
  then time ~ 1.08 | 1.02 | 0.78 | 0.48 | 0.42 | 0.42

rule CHILL steps as two levels before, WICKED as two levels on
  given chill | chill | wicked | wicked
  given level = 13 | 14 | 9 | 10
  when step = 6
  then time >= 0.47 | 0.41 | 0.47 | 0.41
  then time <= 0.49 | 0.44 | 0.49 | 0.44

# ---- steering
# Steering forgives quick hands: turns made faster than the snake steps are kept, and none can kill it outright.

rule Two turns made within one step are both taken, one a step
  when turn = down
  when turn = left
  when step
  then direction = down
  when step
  then direction = left

rule A third turn within one step is dropped
  when turn = down
  when turn = left
  when turn = up
  when step = 3
  then direction = left

rule The snake never turns straight back, nor does a turn still waiting
  when turn = left
  when step
  then direction = right
  when turn = up
  when turn = down
  when step = 2
  then direction = up

# ---- meals
# Eating is worth more the quicker it goes on, so a straight dash to the next meal beats a safe way round.

rule A meal makes the snake one longer
  when eat = 1 | 3
  then length = 5 | 7

rule A meal pays ten points for each level
  given level = 1 | 2 | 7
  when eat
  then score = 10 | 20 | 70

rule Quick meals multiply, one more each, up to five times
  when eat =       1 |  2 |  3 |   4 |   5 |   6 |   7
  then multiple =  1 |  2 |  3 |   4 |   5 |   5 |   5
  then score =    10 | 30 | 60 | 100 | 150 | 250 | 350

rule A run of quick meals is lost twenty-two steps after the last one
  when eat = 3
  when wander = 21 | 22
  then multiple = 3 | 1

rule Every fifth meal is a new level
  when eat = 4 | 5 | 9 | 10
  then level = 1 | 2 | 2 | 3

# ---- obstacles
# Every level changes the shape of the meadow, but never springs a trap on a moving snake.

rule Whoever makes straight for each meal without looking has about eight on the open meadow, and half as many among obstacles
  given level = 1 | 2 | 4 | 8
  then meals of a snake that does not look >=  6 | 2.4 | 2 | 2.5
  then meals of a snake that does not look <= 13 | 6.5 | 6 | 6.5

rule New obstacles can be seen before they can be hit
  when eat = 5
  then obstacles solid = no
  when wander = 6      # 1.0 s at level two
  then obstacles solid = no
  when wander = 2      # 1.4 s
  then obstacles solid = yes

rule New obstacles leave the snake and its next three steps clear
  given level = 1 | 2 | 3 | 4 | 5
  when eat = 5
  then obstacles on the snake = 0
  then obstacles just ahead = 0

# ---- the golden mouse
# A prize worth five meals, far off and soon gone: is it worth the way?

rule A golden mouse comes with the third meal of a level
  when eat = 2 | 3 | 7 | 8
  then mouse = no | yes | yes | yes

rule The mouse comes a third of the board away
  when eat = 3
  then mouse share away >= 0.32

rule The mouse stays six seconds
  given mouse = yes
  when wander = 32 | 35
  then mouse = yes | no

rule The mouse pays fifty points for each level, and is no meal
  given level = 1 | 4
  when catch mouse
  then score = 50 | 200
  then length = 4
  then mouse = no

rule The mouse runs from a head within five cells, a cell at a time
  given mouse ahead = 8 | 9      # the head is three steps nearer when the mouse looks up
  wait 0.6
  then mouse hops = 1 | 0

rule A CHILL mouse looks up later and sees three cells, a WICKED one sooner and seven
  given chill | chill | wicked | wicked
  given mouse ahead = 6 | 7 | 9 | 10
  wait 0.75 | 0.75 | 0.45 | 0.45
  then mouse hops = 1 | 0 | 1 | 0

# ---- the shears
# A long snake gets a chance to be shorter, and so to live longer.

rule Shears come with the first meal of every second level, for a snake of twenty-five or more
  given level = 1 | 2 | 2 | 3 | 4
  given length = 25 | 24 | 25 | 25 | 25
  when eat
  then shears = no | no | yes | no | yes

rule Only a level's first meal brings the shears
  given level = 2
  given length = 24
  when eat = 2
  then shears = no

rule The shears cut four from the tail but leave three, and pay nothing
  given length = 30 | 6 | 4
  when catch shears
  then length = 26 | 3 | 3
  then score = 0
  then shears = no

rule The shears stay seven seconds
  given shears = yes
  when wander = 37 | 40
  then shears = yes | no

# ---- crashing
# A crash costs a life and the run of meals, not what has been won.

rule Wall, body and obstacle each cost a life
  given level = 3
  when hit wall | hit body | hit obstacle
  then lives = 2
  then playing = no

rule After a crash the snake starts again, short and going right
  given length = 12
  when hit wall
  wait 1.6
  then playing = yes
  then length = 4
  then direction = right

rule The cell the tail is leaving is safe
  when step onto the tail
  then lives = 3
  then playing = yes

rule A crash keeps score, level and the count of meals
  when eat = 4
  when hit wall
  wait 1.6
  then score = 100
  then level = 1
  when eat
  then level = 2

rule A crash ends the run of quick meals and takes mouse and shears away
  given mouse = yes
  given shears = yes
  when eat = 2
  when hit wall
  wait 1.6
  then multiple = 1
  then mouse = no
  then shears = no

shares another game
  where place is level
  where lose the game is given lives = 1; when hit wall
  where full is 3
  where press is press start

# ---- the meadows
# One a level; after the last the second comes again.
#
# A map shows the seventeen by seventeen cells round the middle of the board, which is as clear outside them.

key X obstacle

scene The open meadow
  given level = 1
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |

scene The plus sign
  given level = 2 | 7 | 12
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |        X        |
  |       XXX       |
  |        X        |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |

scene The ring
  given level = 3 | 8 | 13
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |       XXX       |
  |       X X       |
  |       XXX       |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |

scene The two fences
  given level = 4 | 9 | 14
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |    X       X    |
  |                 |
  |    X       X    |
  |                 |
  |    X       X    |
  |                 |
  |    X       X    |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |

scene The four boulders
  given level = 5 | 10 | 15
  |                 |
  | XX           XX |
  | XX           XX |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  | XX           XX |
  | XX           XX |
  |                 |

scene The scattered cross
  given level = 6 | 11 | 16
  |X               X|
  |                 |
  |  X           X  |
  |                 |
  |    X       X    |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |                 |
  |    X       X    |
  |                 |
  |  X           X  |
  |                 |
  |X               X|
