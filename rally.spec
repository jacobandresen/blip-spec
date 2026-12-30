# Rally: two bats send a ball back and forth, faster with every return; a miss is a point for the other side, and
# seven points win.
#
# The player has the left bat; the right one is the computer's, or a second player's.
#
# Places and speeds are shares of the court: across it (0 left, 1 right) and down it (0 top, 1 bottom), a second.
# left bat, right bat   where the middle of the bat is, down the court
# ball across           how fast the ball crosses the court, whichever way
# ball drift            how fast it goes down the court; less than 0 is up
# serving               the ball lies in the middle, waiting for a press
# hit = n               the left bat, held still, returns the ball with its middle n times
# hit at = p            it returns it once, p of the bat's height below its middle
# computer hits         the computer returns a flat ball
game Rally
goal left score
risk right score rises
over match over
cute gentle

rule A match starts level, with the bats in the middle and the ball waiting
  then left score = 0
  then right score = 0
  then left bat ~ 0.5
  then right bat ~ 0.5
  then bat height ~ 0.14
  then serving = yes
  wait 3
  then serving = yes

rule Any press, or moving a bat, serves the ball, never at a steep angle
  when press | bat up = 1 | 0.1
  then serving = no
  then ball across >= 0.52
  then ball across <= 0.58
  then ball steepness <= 0.21

# ---- the bats
# A bat is quick enough to reach any ball that is seen in time.

rule A bat crosses the court in under two seconds
  when bat up = 0.4
  then left bat ~ 0.266
  when bat down = 0.4
  then left bat ~ 0.5

rule A bat stops at the edges
  given ball at = 0.5      # lying still, in play
  when bat up = 2
  then left bat ~ 0.074
  when bat down = 2.5
  then left bat ~ 0.926

rule A second player has the right bat, as fast as the left
  given players = 2
  given ball at = 0.5
  when second bat down = 0.4
  then right bat ~ 0.734
  when second bat up = 2
  then right bat ~ 0.074

# ---- the ball
# Rallies grow tense by themselves: the ball gets faster, and the player aims it with the bat.

rule Every return is a little faster, up to a limit
  when hit = 1 | 5 | 10 | 12 | 20
  then ball across ~ 0.60 | 0.73 | 0.885 | 0.9375 | 0.9375

rule The middle of the bat returns the ball flat
  when hit
  then ball steepness <= 0.02

rule Nearer the ends of the bat the ball leaves steeper
  when hit at = -0.5 | -0.25 | 0.25 | 0.5
  then ball drift ~ -0.296 | -0.154 | 0.154 | 0.296

rule A moving bat bends the ball its own way without making it faster
  when hit going down = 1
  then ball drift > 0.1
  then ball across ~ 0.585
  when hit going up
  then ball drift < -0.1

rule The top and bottom turn the ball, as fast as it came
  given ball at = 0.99 | 0.01
  given ball drift = 0.2 | -0.2
  given ball across = 0.5
  wait 0.2
  then ball drift ~ -0.2 | 0.2
  then ball across ~ 0.5

# ---- the points
# Short points, a breath between them, and an end in sight.

rule A missed ball is a point for the other side
  when left misses
  then right score = 1
  then left score = 0
  when right misses
  then left score = 1

rule After a point the bats go back to the middle
  when bat up = 0.5
  when left misses
  then left bat ~ 0.5

rule After a point there is a breath of more than a second before the next serve
  when left misses
  wait 1
  when press
  then serving = no
  wait 0.3
  then serving = yes

rule The side that lost the point receives
  when left misses
  wait 1.3
  when press
  then ball goes = left
  when right misses
  wait 1.3
  when press
  then ball goes = right

rule A serve starts at the first speed again
  when hit = 8
  when left misses
  wait 1.3
  when press
  then ball across <= 0.58

rule Seven points win, two clear or not
  given left score = 5 | 6 | 6
  given right score = 0 | 3 | 6
  when right misses
  then left score = 6 | 7 | 7
  then match over = no | yes | yes

rule The right side wins with seven just the same
  given right score = 6
  when left misses
  then match over = yes
  then right score = 7

rule The result stays two seconds, and then a press starts another match
  given left score = 6
  when right misses
  wait 1.8 | 2.1
  when press
  then match over = yes | no

rule Another match starts level
  given left score = 6
  when right misses
  wait 2.1
  when press
  then serving = yes
  then left score = 0

# ---- the computer's bat
# The computer can be beaten at every level of AI: even the WICKED one is slower than the player, so a ball far enough from its bat
# gets past.

rule The computer goes for a ball that comes to it, the faster the better its AI, and never as fast as a player
  given chill | sharp | wicked
  given right bat = 0.9
  given ball at = 0.1
  given ball across = 0.2
  wait 1.4
  then right bat ~ 0.504 | 0.449 | 0.34

rule The computer drifts to the middle, at half that, while the ball goes away
  given right bat = 0.9
  given ball at = 0.1
  given ball across = -0.3
  wait 0.5
  then right bat ~ 0.82
  then right bat > 0.8

rule The CHILL AI only follows the ball
  given chill
  given ball at = 0.8
  given ball drift = 0.8
  given ball across = 0.4
  wait 0.4
  then right bat > 0.58

rule The SHARP and WICKED AIs go where the ball will arrive, bounces and all
  given sharp | wicked
  given ball at = 0.8
  given ball drift = 0.8
  given ball across = 0.4
  wait 0.4
  then right bat < 0.52

rule The computer takes the ball up to a third of a bat off the middle, the WICKED one a little farther
  given chill | sharp | wicked
  when hit
  then computer aims off <= 0.35 | 0.35 | 0.45

rule Whoever never misses has the point after six returns from CHILL, ten from SHARP and under two dozen from WICKED
  given chill | sharp | wicked
  then returns until the computer misses >= 4.7 |  7.5 | 12
  then returns until the computer misses <= 7.3 | 13.5 | 26

rule The WICKED AI sends the ball away from the player
  given wicked
  given left bat = 0.2
  when computer hits
  then ball drift > 0
  given left bat = 0.8
  when computer hits
  then ball drift < 0

rule With a second player the computer leaves the bat alone
  given players = 2
  given right bat = 0.9
  given ball at = 0.1
  given ball across = 0.3
  wait 0.5
  then right bat ~ 0.9
