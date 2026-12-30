# Another game: the end can be read in peace, and then the next game is one press away.
#
# place             how far the game has come: its level, wave, round ...; 1 at the start
# lose the game     the last life goes
# full              the lives a game starts with

rule The end stays two seconds, and then a press starts from the beginning
  given place = 3
  when lose the game
  wait 1.9 | 2.1
  when press
  then place = 3 | 1

rule Another game has every life and no points
  given place = 3
  when lose the game
  wait 2.1
  when press
  then lives = full
  then score = 0
