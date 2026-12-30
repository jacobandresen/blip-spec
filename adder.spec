# Adder: vipers that never stop leave their bodies behind them in a pit; make the others run into one, slip through
# the gaps, and be the last one in.
#
# Places are shares of the pit, across it (0 left, 1 right) and down it (0 top, 1 bottom). Lengths and speeds are shares
# of its width. Headings are degrees clockwise from straight up.
# you, second       the vipers people steer; a rival is one that steers itself
# vipers            how many the round started with
# hit wall          your viper runs into the pit's wall; "hit rival body", "hit own body", and "go through gap", of a
#                   gap in a rival's body, the same way. "rival hits ..." is the first rival that is still in.
# meet head on      you and that rival run into each other
# aside             how far to the side of your way the egg lies
game Adder
goal score
toward egg from you
risk lives
over game over
cute none
tune turns a second = 0.4 | 0.51 | 0.65
tune seconds between gaps = 1.5 | 2.5 | 4
tune seconds to an egg = 1.2 | 2.4 | 4     # from the round's start, or the last egg

rule A game starts with you, three lives and one rival
  then lives = 3
  then score = 0
  then round = 1
  then people = 1
  then vipers = 2
  then you in = yes
  then rival in = yes

# ---- moving
# There is no stopping and no way back: every second makes the pit smaller.

rule A viper never stops, and crosses the pit in about five and a half seconds
  given you across = 0.2
  given you heading = 90
  wait 2
  then you across ~ 0.57
  then you heading = 90

rule Left and right curve it, half a turn in a second, and it keeps its new way
  given you across = 0.5
  given you heading = 90
  when steer left | steer right = 0.25
  wait 0.5
  then you heading ~ 44 | 136

rule The body stays where the viper has been, for the whole round
  given you across = 0.2
  given you heading = 90
  wait 2
  then body at start = yes

# ---- gaps
# A body is a wall with doors in it, and going through one pays.

rule Every two and a half seconds a body has a gap
  given you across = 0.1
  given you heading = 90
  wait 2.4
  then gaps in you = 0
  wait 0.5
  then gaps in you = 1
  then gap length ~ 0.043

rule A gap lets a viper through, pays once, and stays open
  when go through gap
  then you in = yes
  then score = 50
  when go through gap again
  then you in = yes
  then score = 50

rule A rival is paid for a gap too
  when rival goes through gap
  then rival in = yes
  then rival score = 50
  then score = 0

# ---- eggs
# An egg lies in the open, away from every head: the first there has it.

rule An egg comes when a round is two and a half seconds old, away from every head
  given you across = 0.1
  given you heading = 90
  wait 2.3
  then egg = no
  wait 0.7
  then egg = yes
  then egg from you >= 0.1

rule An egg pays a hundred times the round, and each more in the round a hundred more
  given round = 1 | 3
  when eat egg
  then score = 100 | 300
  then egg = no
  when eat egg
  then score = 300 | 900

rule An egg is eaten by a head that passes close by, not by one that passes wide
  given aside = 0.022 | 0.035
  when eat egg
  then egg = no | yes

rule Rivals come for the egg from the third round on, CHILL ones a round later, WICKED ones from the first
  given chill | chill | sharp | sharp | wicked
  given round = 3 | 4 | 2 | 3 | 1
  when rival sees egg          # ahead, to its right
  wait 0.6
  then rival turned to the egg = no | yes | no | yes | yes

# ---- going out
# Making others run into you pays; running into them pays them.

rule A wall or any body puts a viper out
  when hit wall | hit own body | hit rival body
  then you in = no
  then lives = 2
  then score = 0

rule A viper that runs into another body pays its owner a hundred
  given round = 2
  when hit wall | hit own body | hit rival body
  then rival score = 0 | 0 | 100

rule You are paid the same when a rival runs into you
  given round = 2
  when rival hits wall | rival hits own body | rival hits your body
  then rivals in = 1
  then score = 0 | 0 | 100
  then you in = yes

rule Two heads that meet are both out, and both paid
  when meet head on
  then you in = no
  then rival in = no
  then score = 100
  then rival score = 100
  then lives = 2

rule A viper that is out leaves its body
  given round = 2
  when rival hits wall
  then rival body stays = yes

rule A person who outlasts a rival keeps the life
  given round = 2
  when rival hits wall
  when hit wall
  then you in = no
  then lives = 3

# ---- rounds
# Every round has one more rival, until the pit is full.

rule The last viper in wins the round
  given round = 1 | 3
  when rival hits wall
  then round over = yes | no
  then score = 250 | 0

rule A round ends when the last person is out, however many rivals are left
  given round = 3
  when hit wall
  then rivals in = 3
  then round over = yes

rule The next round starts two seconds after the last
  when rival hits wall
  wait 1.9 | 2.1
  then round = 1 | 2

rule A round starts with an empty pit and one more rival, and keeps the points
  when go through gap
  when rival hits wall
  wait 2.1
  then vipers = 3
  then you in = yes
  then rivals in = 2
  then gaps = 0
  then score = 300

rule Everyone starts apart, clear of the walls, and with room ahead
  given round = 1 | 6
  then nearest head >= 0.09
  then nearest wall >= 0.09
  wait 0.6
  then you in = yes

rule A rival turns away from a wall
  given round = 3
  when rival faces wall
  wait 2
  then rival in = yes

rule The first rounds' rivals see less far ahead
  given round = 1 | 2 | 3
  when rival faces wall
  when rival turns
  then rival from wall >= 0.03  | 0.051 | 0.075
  then rival from wall <= 0.051 | 0.075 | 0.12

rule The better the rivals see, the longer a round lasts for whoever steers no better than they do
  given chill | sharp | sharp | sharp | wicked
  given round = 2 | 1 | 2 | 3 | 1
  then seconds a round lasts among rivals >= 3.2 | 2.9 | 4.9 |  6.8 |  7.3
  then seconds a round lasts among rivals <= 7.5 | 7.4 | 8.6 | 11.6 | 13.2

rule Whoever steers no better than the rivals wins no more and no fewer rounds than they do
  given round = 1 | 3 | 5
  then rounds won in a hundred among rivals >= 32 | 11 |  5
  then rounds won in a hundred among rivals <= 68 | 40 | 32

rule CHILL rivals see as those a round before, WICKED ones as those two rounds on
  given chill | chill | wicked
  given round = 2 | 3 | 1
  when rival faces wall
  when rival turns
  then rival from wall >= 0.03  | 0.051 | 0.075
  then rival from wall <= 0.051 | 0.075 | 0.12

# ---- two people
# A friend can step in at any time, and neither has to wait for long.

rule A second person takes the first rival's place at any time, with three lives
  when second press
  then people = 2
  then vipers = 2
  then second lives = 3
  then second in = yes
  then rivals in = 0

rule If the first rival is out, the second person has its place from the next round
  given round = 2
  when rival hits wall
  when second press
  then second in = no
  when hit wall
  wait 2.1
  then people = 2
  then second in = yes

rule Someone who joins between rounds starts with the next one
  when rival hits wall
  when second press
  then people = 1
  wait 2.2
  then people = 2
  then second lives = 3

rule The second viper steers like the first
  when second press
  given second heading = 90
  when second steers right = 0.25
  then second heading ~ 136

rule The round goes on while a person is in
  given round = 3
  when second press
  when hit wall
  then lives = 2
  then round over = no

rule A person without lives sits out while the other plays on
  when second press
  given lives = 1
  when hit wall
  wait 2.1
  then game over = no
  then you in = no
  then second in = yes
  then vipers = 2

rule Outlasting the other person pays as outlasting a rival does
  when second press
  when hit wall
  then second score = 250

# ---- the end
# The game lasts as long as someone has a life.

rule The game is over when no person has a life left
  given lives = 1
  when hit wall
  then game over = yes

shares another game
  where place is round
  where lose the game is given lives = 1; when hit rival body
  where full is 3

# ---- round by round
# The pit fills up, and a gap is worth more the fuller it is.

rule What each round brings
  given round =        1 |   2 |   3 |   4 |   5 |   6 |  12
  then vipers =        2 |   3 |   4 |   5 |   6 |   6 |   6
  when go through gap
  then score =        50 | 100 | 150 | 200 | 250 | 300 | 600
