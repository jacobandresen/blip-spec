# Second chance: a lost game can be gone on with, so nobody has to start from the beginning because of one bad moment. It
# costs the points, so going on is never the way to a best score.
#
# place             how far the game has come: its level, wave, round, day ...; 1 at the start
# lose the game     the last life goes, and the chance is offered
# full              the lives a game starts with

rule A lost game goes on at a press: the same place, every life back, the points from nothing
  given place = 3
  given score = 700
  when lose the game
  wait 2.5
  when press
  then place = 3
  then lives = full
  then score = 0

rule A press in the first moments does not count, for the button may still be held
  when lose the game
  wait 0.3
  when press
  wait 1.8
  then lives = 0

rule The chance is gone after nine seconds, and a press then starts from the beginning
  given place = 3
  when lose the game
  wait 8.9 | 9.1
  when press
  wait 2.1                # in some games the end can first be read in peace
  when press
  then place = 3 | 1
