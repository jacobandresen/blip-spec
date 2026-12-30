# Raider: take off from a carrier, shoot down formations of planes until their ace comes out alone, beat the ace and then
# the giant bomber behind it, seven levels long.
#
# The sky is as high as it is wide, and lengths are shares of that; speeds are shares of it a second. The plane flies up
# the screen. "Guns" is how well it is armed, from 1 to 5.
#
# A rule begins in the air on the first level, and nothing comes by itself unless the rule says so.
# kills in a row   planes and targets shot down since the last hit
# wingman          a second player's plane
# aside            how far from the middle of the plane the next thing to hit it, or to be caught, is; of a beam, how far
#                  ahead
game Raider
goal score
risk lives
over game over
cute none

rule A game starts with three planes, the smallest guns and a full belt
  then lives = 3
  then health = 5
  then guns = 1
  then ammunition = 400
  then score = 0
  then level = 1

# ---- take-off
# Every level starts on the deck of the carrier: a breath, and then straight into the fight.

rule Take-off lasts eleven seconds, or less than five with fire held
  when take off | take off holding fire
  then take-off took ~ 11 | 4.4

rule The first planes are already there, and hold their fire until it is over
  given level = 1 | 2
  when take off
  then planes = 5 | 7
  then enemy rounds = 0

rule A new level repairs and rearms the plane, but takes back one step of its guns
  given health = 2
  given ammunition = 10
  given guns = 1 | 3 | 5
  when take off
  then health = 5
  then ammunition = 400
  then guns = 1 | 2 | 4

# ---- flying
# Sideways is quick. Forward and back are the throttle: the plane gains on the sea, or falls behind it.

rule The plane slides across half the sky in a second
  when right = 0.8
  then went ~ 0.4

rule The throttle changes its airspeed, which comes back to cruise by itself
  when forward | back = 0.3
  then airspeed ~ 1.27 | 0.73
  wait 1
  then airspeed = 1

rule Throttle held back for a second and a half stalls the plane, and a stall loses it
  when back = 1.4
  then stalls = no
  when back = 0.3
  then stalls = yes
  wait 1.6
  then lives = 2

rule Now and then the engine coughs: it slows the plane, but never stalls it
  given engine about to cough
  when back = 1
  then airspeed ~ 0.5
  then stalls = no
  wait 5
  then airspeed = 1

rule The first cough comes after twenty-five seconds, the next ones after twenty-two to forty-five
  then first cough after = 25
  when many coughs come
  then shortest wait ~ 22
  then longest wait ~ 45

rule A break throws the plane sideways
  when break
  wait 0.4
  then went ~ 0.15

rule A plane can break once every four seconds
  when break
  wait 0.4 | 4.2
  when break
  wait 0.4
  then went ~ 0.15 | 0.3

# ---- guns and ammunition
# Better guns fire more at once and faster, and empty the belt faster too.

rule Each step of the guns fires more rounds, and more often
  given guns = 1 | 2 | 3 | 4 | 5
  when one volley
  then rounds = 2 | 3 | 5 | 6 | 8
  when fire = 2
  then ammunition ~ 388 | 388 | 387 | 384 | 382

rule An empty belt does not fire
  given ammunition = 1
  when fire = 0.5
  then rounds = 2
  then ammunition = 0

rule A crate has a hundred and fifty volleys, and the belt holds four hundred
  given ammunition = 100 | 300
  when catch crate
  then ammunition = 250 | 400

rule A wing is enough to catch what comes down
  given ammunition = 100
  given health = 2
  given aside =       0.06 |      0.085 |      0.06 |     0.085 |         0.06 |        0.085 |        0.06 |        0.085 |          0.06 |         0.085
  when         catch crate | catch crate | catch gun | catch gun | catch repair | catch repair | catch medal | catch medal | fly over raft | fly over raft
  then ammunition =    250 |        100 |       100 |       100 |          100 |          100 |         100 |          100 |           100 |           100
  then guns =            1 |          1 |         2 |         1 |            1 |            1 |           1 |            1 |             1 |             1
  then health =          2 |          2 |         2 |         2 |            4 |            2 |           2 |            2 |             2 |             2
  then score =           0 |          0 |        60 |         0 |            0 |            0 |         100 |            0 |           150 |             0

rule Crates come every fourteen to twenty-two seconds, and much sooner when the belt is nearly empty
  given ammunition = 200 | 50
  when many crates come
  then shortest wait ~ 14 | 5
  then longest wait ~ 22 | 8

rule Another gun is one step up and pays thirty points for each step, or a hundred and fifty at the top
  given guns = 1 | 4 | 5
  when catch gun
  then guns = 2 | 5 | 5
  then score = 60 | 150 | 150

rule A repair gives back two health
  given health = 1 | 4
  when catch repair
  then health = 3 | 5

# ---- points
# Planes pay little one by one. Whole formations, chains and a long time without a hit pay much more.

rule A fighter, a raider and an ace pay twenty, thirty and fifty, times the level
  given level = 1 | 1 | 1 | 3
  when shoot down fighter | shoot down raider | shoot down ace | shoot down fighter
  then score = 20 | 30 | 50 | 60

rule Every five kills without a hit are worth one more time, up to ten
  given kills in a row = 0 | 4 | 5 | 10 | 45 | 99
  when shoot down fighter
  then score = 20 | 20 | 40 | 60 | 200 | 200

rule A hit starts the count again
  given kills in a row = 30
  when a round hits
  then kills in a row = 0

rule Every fifteen kills without a hit win a medal, which comes down on the far side
  given kills in a row = 13 | 14 | 29
  when shoot down fighter
  wait 0.1
  then medal = no | yes | yes

rule A medal caught pays a hundred, times the square of the kills' worth, times the level
  given kills in a row = 14 | 29 | 0
  when catch medal
  then score = 900 | 3600 | 100

rule A whole formation pays fifty more for each plane in it
  when shoot down formation = 2 | 3 | 4 | 5
  then score = 140 | 210 | 280 | 350

rule A burning plane takes along any plane it falls through, for more and more points
  given level = 1 | 1 | 1 | 3
  given kills in a row = 0 | 0 | 0 | 12
  given planes in the chain = 1 | 2 | 3 | 3
  when a burning plane meets a fighter
  then planes = 0
  then score = 420 | 920 | 1620 | 14580

rule A burning plane only does so in the first part of its fall
  given share of the fall gone = 0.5 | 0.7
  when a burning plane meets a fighter
  then planes = 0 | 1

rule Now and then a round glances off a plane
  when many rounds hit
  then glances in a hundred ~ 8

rule An ace always leaves a gun, other planes seldom a repair
  when many aces fall | many fighters fall
  then guns left in a hundred = 100 | 0
  then repairs left in a hundred ~ 0 | 6

# ---- the enemy
# They fly in formation and shoot only where they point, so there is always somewhere to be.

rule A plane fires when the player is in front of it, in longer bursts on later levels
  given level = 1 | 1 | 3 | 7
  given fighter coming | fighter leaving | fighter coming | fighter coming = 0.5
  when it is ready to fire
  wait 0.6
  then enemy rounds = 6 | 0 | 8 | 12

rule A plane's round takes a second to come half the sky's width
  given fighter coming = 0.5
  when it is ready to fire
  wait 0.9 | 1.15
  then health = 5 | 4

rule New formations come sooner on later levels
  given level = 1 | 4 | 7
  when many attacks come
  then shortest wait ~ 1.5 | 1.26 | 1.02
  then longest wait ~ 2.6 | 2.18 | 1.76

rule The second and third level bring bigger and craftier attacks
  given level = 1 | 2 | 3
  when many attacks come
  then largest formation = 3 | 4 | 5
  then aces from behind come = no | yes | yes
  then pincers come = no | no | yes
  then pairs from behind come = no | no | yes

rule Planes of one flight turn, weave and circle together, and none flies through another
  given level = 1 | 2 | 3 | 7
  when many attacks fly past
  then planes of a flight come within >= 0.09     # a wing is 0.065

rule Whoever just flies straight on is shot down within twenty seconds, and sooner on later levels
  given level = 1 | 4 | 7
  then seconds you last standing still >= 12 |  9.5 |    9
  then seconds you last standing still <= 20 |   16 |   16

rule The better their AI, the sooner a plane's guns are ready again
  given chill | sharp | wicked
  then a fighter's guns rest >= 1.6 | 1.18 | 0.88
  then a fighter's guns rest <= 3.4 | 2.48 | 1.86

rule An ace sees some of the bursts coming, the more the better its AI, and rolls out of the way
  given chill | sharp | wicked
  when many bursts at an ace
  then dodges in ten ~ 3 | 5.5 | 8

rule An ace that has rolled needs a second and a half before the next
  given wicked
  given seconds since the ace rolled = 1.4 | 1.6
  when many bursts at an ace
  then dodges in ten ~ 0 | 8

rule A roll takes an ace a seventh of the sky aside in under half a second
  when ace rolls
  wait 0.45
  then it slid ~ 0.14

rule An ace from behind is called a second and a half before it comes, and pays four hundred more
  when ace from behind is called
  wait 1.3
  then planes = 0
  wait 0.2
  then planes = 1
  when shoot it down
  then score = 450

# ---- getting hit

rule A round, a flak burst, a plane and a beam each cost one health
  when a round hits | a burst hits | a plane hits | a beam hits
  then health = 4
  then lives = 3

rule A laser costs the whole plane
  when a laser hits
  then lives = 2

rule Only what touches the plane hits it
  given aside =         0.03 |       0.055 |        0.04 |        0.06 |       0.045 |       0.085 |       0.02 |       0.06
  when          a round hits | a round hits | a burst hits | a burst hits | a plane hits | a plane hits | a beam hits | a beam hits
  then health = 4 | 5 | 4 | 5 | 4 | 5 | 4 | 5

rule A laser burns a narrow lane, and there is room beside it
  given aside = 0.02 | 0.045
  when a laser hits
  then lives = 2 | 3

rule A hit takes one step of the guns, but never below two
  given guns = 1 | 2 | 3 | 5
  when a round hits
  then guns = 1 | 2 | 2 | 4

rule After a hit the plane is safe for a little over a second
  when a round hits
  wait 1
  when a round hits
  then health = 4
  wait 0.2
  when a round hits
  then health = 3

rule A plane that cannot be hit cannot shoot either
  given health = 5 | 1
  when a round hits
  wait 0 | 1.7
  when fire = 0.9
  then ammunition = 400
  when fire = 0.8
  then ammunition < 400

rule The next plane comes after a second and a half
  given health = 1
  when a round hits
  wait 1.5 | 1.7
  then lives = 2
  then flying = no | yes

rule The next plane is whole and rearmed, and keeps the guns
  given health = 1
  given guns = 3
  given ammunition = 5
  when a round hits
  wait 1.7
  then health = 5
  then ammunition = 400
  then guns = 3

rule The next plane is safe for a second and a half
  given health = 1
  when a round hits
  wait 2.9 | 3.3
  when a round hits
  then health = 5 | 4

shares second chance
  where place is level
  where lose the game is given lives = 1; given health = 1; when a round hits
  where full is 3
  where press is fire

# ---- the sea
# Boats are a gift. Islands shoot, and the beam leaves no way round.

rule A boat pays forty times the level
  given level = 1 | 2
  when shoot boat
  then score = 40 | 80

rule The bigger the island, the more guns, the more it takes and the more it pays
  when shoot small island | shoot middle island | shoot large island
  then flak guns = 1 | 2 | 3
  then hits it took = 26 | 46 | 74
  then score = 150 | 260 | 420

rule A flak shell bursts where the plane was when it was fired: do not stay there
  given flak gun away = 0.5
  when it fires
  when stay | stay | right = 0.9 | 1.5 | 1.5
  then health = 5 | 4 | 5

rule A burst is over in a moment: whoever comes back a second later flies through its smoke
  given flak gun away = 0.5
  when it fires
  when right = 1
  when left = 1
  then health = 5

rule A flak gun holds its fire at a plane that is close
  given flak gun away = 0.5 | 0.2
  when it fires
  then shells = 1 | 0

rule Flying over a pilot in a raft pays by the square of the kills in a row
  given kills in a row = 1 | 6 | 11
  when fly over raft
  then score = 150 | 600 | 1350

rule Boats, islands and rafts come each in their own time
  when many boats come | many islands come | many rafts come
  then shortest wait ~ 4 | 24 | 40
  then longest wait ~ 8 | 42 | 60

rule From the third level a beam right across the sky comes down, about every two minutes
  given level = 1 | 2 | 3
  given beam is due
  wait 0.1
  then beam = no | no | yes
  when many beams come
  then shortest wait ~ 75
  then longest wait ~ 140

rule The beam does nothing for a second and a half, and then it creeps down
  given level = 3
  when beam comes
  wait 1.5
  then beam came down = 0
  wait 0.3
  then beam came down > 0
  wait 4.7
  then beam came down ~ 0.164

rule Only the beam's motor can be shot: three to ten hits, and three hundred points times the level
  given level = 3
  when many beams come
  then fewest hits = 3
  then most hits = 10
  when shoot motor down
  then beam = no
  then score = 900

# ---- the ace and the giant
# A level ends with two fights: one quick and alone, one long.

rule When enough planes are down an ace comes alone
  given enough planes are down
  wait 0.1
  then planes = 1
  then duel = yes
  wait 5
  then planes = 1

rule The lone ace takes more hits against better guns, and pays six hundred more times the level
  given level = 1 | 1 | 2
  given guns = 1 | 3 | 5
  given enough planes are down
  wait 0.1
  when shoot the ace down
  then hits it took = 16 | 32 | 48
  then score = 650 | 650 | 1300

rule Beaten or not, after the ace comes the giant
  given enough planes are down
  given plane cannot be hurt
  wait 0.1
  when shoot the ace down | let it fly
  wait 0.2 | 19
  then giant = yes | no
  wait 16
  then giant = yes

rule The giant comes in slowly and does not shoot until it is there
  given plane cannot be hurt
  when giant comes
  wait 3.5
  then enemy rounds = 0
  wait 2
  then enemy rounds > 0

rule The giant's guns fire longer bursts on later levels, and reload after five
  given level = 1 | 2 | 3 | 4 | 5 | 6 | 7
  when giant comes
  then rounds in a burst = 2 | 2 | 3 | 3 | 4 | 4 | 5
  then bursts before it reloads = 5
  then reloading takes = 2.6

rule The giant's gunners learn new ways to aim
  given level = 1 | 2 | 3 | 4 | 5 | 6 | 7
  when giant comes
  then fans = yes | yes | yes | yes | no | no | yes
  then aims = no | no | yes | yes | yes | yes | yes
  then sweeps = no | no | no | yes | yes | yes | yes
  then curtains = no | no | no | no | no | yes | yes

rule The giant's guns and lasers can be shot off, for points of their own
  given level = 6
  when giant comes
  when shoot gun off | shoot laser off
  then hits it took = 16 | 30
  then score = 300 | 900

rule A laser shows its line for a second before it burns, and burns for most of one
  given level = 6
  given laser is charging
  wait 1.25 | 1.4 | 1.9 | 2.15
  then laser burns = no | yes | yes | no

rule A laser burns where its line showed: whoever stays in it is lost, and there is time to fly out
  given level = 6
  given laser is charging at the plane
  when stay = 1
  when stay | right = 0.4
  wait 0.9
  then lives = 2 | 3

rule A laser burns again some four seconds after it goes out
  given level = 6
  given laser is charging
  wait 5.75 | 6.45
  then laser burns = no | yes

rule The last giant fires twice as often when half its strength is gone
  given level = 7
  when giant comes
  given strength left = 0.6 | 0.5
  then seconds between bursts ~ 0.47 | 0.235

rule A giant down pays five hundred times the level, and the next level begins
  given level = 1 | 6
  when giant comes
  when last hit on the giant
  then score = 500 | 3000
  wait 2.3
  then level = 2 | 7
  then taking off = yes

rule The last giant pays two thousand more, and the game is won
  given level = 7
  when giant comes
  when last hit on the giant
  then score = 5500
  then won = yes

# ---- over land
# Only the last level leaves the sea.

rule The coast comes into sight after twenty-five seconds, and flak guns line it
  given level = 7
  given plane cannot be hurt
  wait 25
  then over land = no
  wait 1.5
  then over land = yes
  then guns along the coast = 16

rule A gun on the coast takes four hits and pays eighty times the level
  given level = 7
  when shoot gun on land
  then hits it took = 4
  then score = 560

# ---- the wingman
# A second player flies on the leader's wing. Staying there is the game within the game.

rule A wingman may join at any time, with three planes of their own
  when wingman joins
  then wingman flies = yes
  then wingman lives = 3
  then wingman health = 5
  then lives = 3

rule Kills pay twice while the wingman holds the place beside and behind, and three times after ten seconds of it
  when wingman joins
  given wingman in place = no | yes | yes
  given seconds in place = 0 | 0 | 10
  when shoot down fighter
  then score = 20 | 40 | 60

rule Holding the place pays forty points every two seconds by itself
  when wingman joins
  wait 5
  then score = 80

rule Half a second out of the place is forgiven, longer starts the ten seconds again
  when wingman joins
  given seconds in place = 10
  when wingman slips out = 0.5 | 0.7
  when shoot down fighter
  then score = 60 | 40

rule A gun caught arms both, a hit costs only the one who took it
  when wingman joins
  when catch gun
  wait 1.6
  when a round hits
  then guns = 2
  then wingman guns = 2
  then health = 4
  then wingman health = 5

rule A pair that breaks together cannot be hit for a moment
  when wingman joins
  wait 1.6
  when wingman breaks | break | both break
  when a round hits
  then health = 4 | 4 | 5

rule A wingman shot down is back after three seconds
  when wingman joins
  when wingman is shot down
  wait 2.9 | 3.1
  then wingman lives = 2
  then wingman flies = no | yes

rule A wingman shot down three times stays away
  when wingman joins
  when wingman is shot down
  wait 3.1
  when wingman is shot down
  wait 3.1
  when wingman is shot down
  wait 4
  then wingman lives = 0
  then wingman flies = no

# ---- the levels
# Each ends with a bigger aeroplane. The maps show where its guns sit, tail at the top, nose and the player below.

rule Each level asks for more planes, and its giant takes more
  given level =                  1 |   2 |   3 |   4 |   5 |   6 |   7
  then planes to shoot down =  100 | 125 | 150 | 175 | 200 | 225 | 350
  when giant comes
  then hits the giant takes =   80 | 130 | 190 | 260 | 340 | 430 | 560
  then fighters come with it =  no |  no |  no |  no | yes | yes | yes

key o gun
key X laser

# Three guns along its back, and only one way of aiming them.
scene Level 1: Donryu
  given level = 1
  when giant comes
  |          o          |
  |                     |
  |                     |
  |                     |
  |                     |
  |          o          |
  |                     |
  |                     |
  |          o          |
  |                     |

# The first guns out on the wings.
scene Level 2: Hiryu
  given level = 2
  when giant comes
  |          o          |
  |                     |
  |                     |
  |                     |
  |          o          |
  |    o           o    |
  |                     |
  |                     |
  |          o          |
  |                     |

# Two gunners side by side, and some now aim straight at the plane.
scene Level 3: Betty
  given level = 3
  when giant comes
  |          o          |
  |                     |
  |                     |
  |         o o         |
  |                     |
  |    o           o    |
  |          o          |
  |                     |
  |          o          |
  |                     |

# Four engines, and guns that sweep the sky.
scene Level 4: Renzan
  given level = 4
  when giant comes
  |          o          |
  |                     |
  |                     |
  |                     |
  |          o          |
  |   o  o       o  o   |
  |          o          |
  |                     |
  |          o          |
  |                     |

# It brings fighters with it.
scene Level 5: Emily
  given level = 5
  when giant comes
  |          o          |
  |                     |
  |                     |
  |                     |
  |         o o         |
  |                     |
  |    o  o  o  o  o    |
  |                     |
  |          o          |
  |                     |

# A laser in the middle, and a curtain of rounds.
scene Level 6: Shinzan
  given level = 6
  when giant comes
  |          o          |
  |                     |
  |                     |
  |                     |
  |          o          |
  |  o o  o  X  o  o o  |
  |          o          |
  |                     |
  |          o          |
  |                     |

# Over land at last. Twice the first one, two lasers, and it loses its temper.
scene Level 7: Fugaku
  given level = 7
  when giant comes
  |          o          |
  |                     |
  |                     |
  |                     |
  |                     |
  |                     |
  |    o X       X o    |
  |                     |
  |                     |
  |          o          |
