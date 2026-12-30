# Rounds: ride the morning papers through town on a heavy cargo bike, throwing each one through its own letterbox
# without stopping, and keep the subscribers you have for a week.
#
# The street is forty-six houses long; speeds are houses a second. Across it, 0 is the left kerb and 1 the right.
#
# Without "given day" it is Monday, the bike is on its way near the right kerb, and nobody else is out.
# it                    whoever the rule put out on the street with the bike
# throw                 to the right, from where the bike is
# throw at ...          the throw is timed so the paper comes down there: at the next house that takes the paper, or
#                       for a sample box at the next that does not
# heart                 a subscriber has two; one who has none left stops the paper
# run                   what the next delivery is multiplied by
game Rounds
goal score
risk lives
over game over
cute soft colours

rule A round starts on Monday with three lives, a paper for each subscriber and eight to spare
  then lives = 3
  then score = 0
  then day = 1
  then subscribers = 21
  then papers = 29

# ---- the bike
# A loaded cargo bike. It never stops by itself and it does not turn at once: steer early, and steer back.

rule The bike rolls at its own pace, faster when pedalled and slower when held back
  when pedal | coast | brake = 2
  then speed ~ 1.86 | 1.2 | 0.745

rule The bike keeps drifting when the handlebars are let go, until it is steered back
  when steer left = 0.5
  wait 0.6
  then drifts = left
  then across ~ 0.625
  when steer right = 0.6
  then drifts = right

rule The bike stays between the kerbs
  when steer left | steer right = 4
  then across >= 0.05
  then across <= 0.95

# ---- throwing
# Close is easy to reach and hard to time; the paper flies on with the bike, so it is thrown before the door.

rule Through the letterbox is best, the doorstep will do, and the garden is no delivery
  when throw past the middle of the door = 0.05 | 0.06 | 0.19 | 0.21
  then score = 250 | 100 | 100 | 0

rule Only from its own half of the street does a paper reach the letterbox
  given across = 0.55 | 0.52
  when throw at letterbox
  then letterboxes = 1 | 0

rule A paper from the far side flies on a third of a house in its half second
  given across = 0.1
  when throw
  then houses the paper flew on ~ 0.39

rule Each throw takes a paper, and the arm needs a moment before the next
  given across = 0.1
  given papers = 5
  when throw
  when throw
  then papers = 4
  wait 0.25
  when throw
  then papers = 3

rule An empty bag throws nothing
  given papers = 0
  when throw at letterbox
  then score = 0

rule A house takes one paper a day
  when throw at letterbox
  when throw at same letterbox
  then score = 250

rule Every third letterbox in a row raises what deliveries pay, up to four times
  given letterboxes in a row = 0 | 2 | 3 | 6 | 9 | 30
  when throw at letterbox
  then score = 250 | 250 | 500 | 750 | 1000 | 1000

rule A doorstep keeps the run, but does not add to it
  given letterboxes in a row = 4
  when throw at doorstep
  then score = 200
  then run = 2

# ---- the subscribers
# The score is for today; the subscribers are the game. They forgive one morning.

rule A subscriber ridden past loses a heart and ends the run, and missed twice they stop the paper
  given letterboxes in a row = 9
  when miss a subscriber
  then hearts = 1
  then subscribers = 21
  then run = 1
  when miss a subscriber
  then subscribers = 20

rule A letterbox mends the heart, a doorstep does not
  given hearts = 1
  when throw at letterbox | throw at doorstep
  then hearts = 2 | 1

rule A sample in a neighbour's box pays, and wins six in ten of them over by the next day
  when throw at sample box
  then score = 150
  then won over of a hundred samples ~ 60

rule With no subscriber left the round is over for good
  given subscribers = 0
  wait 0.1
  then game over = yes
  then continue offered = no

# ---- what is on the street
# Everything that can hurt gives a sign first.

rule Cars, buses, vans, people, dogs and stalls throw the rider
  when ride into car | ride into bus | ride into van | ride into crossing car | ride into dog | ride into skater | ride into walker | ride into stall | ride into passengers | ride into bridge railing | ride into statue
  then fallen = yes

rule Only what touches the bike throws the rider
  given aside =         0.09 |          0.11 |          0.1 |         0.12 |           0.06 |           0.09 |            0.17 |            0.19
  when ride into car | ride into car | ride into van | ride into van | ride into walker | ride into walker | ride into stall | ride into stall
  then fallen = yes | no | yes | no | yes | no | yes | no

rule Whoever just rides on by the kerbs or behind the cars is thrown within seven houses
  given across =                         0.1 | 0.35 | 0.65 | 0.9
  then houses you pass just riding on ~ 4.35 | 5.75 |  6.8 | 6.2

rule Another cyclist is only a bump, when the bike is not much faster
  given speed = 1 | 1.5
  when ride into cyclist
  then fallen = no | yes

rule A puddle slows the bike for half a second
  when ride into puddle
  then fallen = no
  then speed on the road ~ 0.72
  wait 0.6
  then speed on the road ~ 1.2

rule A sprinkler spoils a paper
  given papers = 5
  when ride into sprinkler
  then papers = 4
  then fallen = no

rule Pigeons are only a fright
  when ride into pigeons
  then fallen = no

rule The newsstand's cart gives ten papers, and the bag holds forty
  given papers = 5 | 35
  when ride into cart
  then papers = 15 | 40

rule A car three houses ahead shows its lights for over a second before it backs out
  given car ahead = 3.12       # a tenth of a second from there
  wait 1.25 | 1.4
  then it moves = no | yes

rule A dog two and a half houses ahead rattles its gate for a second before it comes
  given dog ahead = 2.55
  wait 0.94 | 1.1
  then it moves = no | yes

rule A dog chases the bike for two and a half seconds
  when dog wakes
  wait 3.4 | 3.7
  then it chases = yes | no

rule The better its AI, the faster a dog runs
  given chill | sharp | wicked
  when dog wakes
  wait 1.1
  then it runs ~ 0.95 | 1.2 | 1.4

rule A paper thrown near a dog is worth more to it than the bike
  when dog wakes
  wait 1
  when paper lands by it
  then it chases = no

rule A sprinkler hisses for a second before it sprays for two
  when sprinkler wakes
  wait 2.4 | 2.6 | 4.2 | 4.5
  then it sprays = no | yes | yes | no

rule A bus stands at its stop for three seconds, and then pulls out
  given bus ahead = 3.75
  wait 3 | 3.5
  then it drives on = no | yes

rule A car that has backed out drives on up its lane when the bike is clear of it
  given car ahead = 2.9
  wait 2.9 | 4.2
  then it drives on = no | yes

rule Nothing in the street goes through anything else: whoever comes up behind or across waits
  given day = 1 | 2 | 3 | 4 | 5 | 6 | 7
  then cars and buses that drive into each other = 0
  then riders who ride through a car, a bus or a dog = 0

rule Nor do they when they mind the bike more, or less
  given chill | wicked | chill | wicked | wicked | wicked
  given day =   1 |      1 |     4 |      4 |      5 |      7
  then cars and buses that drive into each other = 0
  then riders who ride through a car, a bus or a dog = 0

rule Riders swing out round a van parked on their track
  given rider behind a van
  wait 0.4 | 1.6
  then it swings out by ~ 0 | 0.133

rule A tourist weaves a little, and after three and a half seconds swerves far out into the road and back
  given across = 0.3
  given tourist ahead = 1.5
  wait 3.3
  then it swings out by <= 0.05
  wait 0.7
  then it swings out by >= 0.15
  wait 0.6
  then it swings out by <= 0.05

rule A cyclist in the bike's line rings a bell before they would meet
  given across = 0.93 | 0.5
  given cyclist ahead = 1.4
  wait 0.4
  then bell = no
  wait 0.8
  then bell = yes | no

rule A CHILL cyclist who has rung makes way, on the kerb's side if there is room
  given chill | sharp | chill | sharp
  given across = 0.93 | 0.93 | 0.8 | 0.8
  given cyclist ahead = 1.4
  wait 1.2
  then it swings out by ~ 0.0975 | 0 | 0.0278 | 0

rule WICKED cyclists coming the other way do not look, and drift toward the bike's line until they are near
  given sharp | wicked | wicked
  given across = 0.5 | 0.5 | 0.06
  given cyclist coming = 3.9
  wait 0.6
  then it swings out by ~ 0 | 0.05 | 0.0125

rule A CHILL driver shows the lights and lets the bike go by before backing out
  given chill | sharp | wicked
  given car ahead = 2.9
  wait 1.6
  then it moves = no | yes | yes

rule Among CHILL people whoever just rides on by the left kerb gets more than twice as far
  given chill
  given across = 0.1 | 0.35
  then houses you pass just riding on ~ 11.7 | 13.2

rule The cycle tracks are busiest on a dry working day
  given day = 1 | 4 | 6 | 7
  then seconds between riders coming toward you >= 1.08 | 1.96 | 1.8 | 1.35
  then seconds between riders coming toward you <= 2.52 | 4.58 | 4.2 | 3.15
  then seconds between riders ahead >= 1.68 | 3.05 | 2.8 | 2.1
  then seconds between riders ahead <= 3.92 | 7.13 | 6.54 | 4.9

# ---- two corners
# Half way there are lights to wait for, and near the end the round turns left.

rule The lights are green for five and a half seconds, then amber, then red, eleven in all
  given seconds into the lights = 5.4 | 6 | 7 | 10.9 | 11.1
  then green = yes | no | no | no | yes

rule The bike stops for a light that is not green, if it is held back
  given before the lights
  given seconds into the lights = 0.5 | 6 | 7
  when brake = 3
  then speed = 0.745 | 0 | 0

rule Down the middle the lights are red on the way, and most who ride on are thrown by the side street's cars
  given across = 0.5
  then houses you pass just riding on >= 13
  then houses you pass just riding on <= 20

rule Cyclists and cars wait at the lights as the bike does, and go when it may
  given before the lights
  given seconds into the lights = 7
  given cyclist at the lights | car at the lights
  when brake = 3
  then houses it went = 0
  when brake = 2
  then houses it went >= 0.4

rule Steered left at the corner, the bike is on the new street
  given before the corner
  when steer round the corner
  then on new street = yes

rule Straight on, the roadworks stop it
  given before the corner
  given across = 0.72
  when pedal = 4
  then speed = 0
  then on new street = no

rule A rider who does nothing there is helped round after three seconds
  given before the corner
  wait 5
  then on new street = no
  wait 9
  then on new street = yes

# ---- falling off
# A fall costs a life and the run, never the day.

rule A fall takes a second and a half, and then a life
  given letterboxes in a row = 9
  when ride into car
  then run = 1
  wait 1.5
  then lives = 3
  wait 0.2
  then lives = 2
  then fallen = no

rule Back on the bike, two seconds are safe
  when ride into car
  wait 3.4
  when ride into car
  then fallen = no
  wait 0.4
  when ride into car
  then fallen = yes

shares second chance
  where place is day
  where lose the game is given lives = 1; when ride into car; wait 1.6
  where full is 3

# ---- the end of a day
# Each day ends on the quay, where throwing is free.

rule A day with nobody missed pays a thousand, and a thousand more for each day of the week
  given day = 1 | 2 | 7
  when finish the day with nobody missed
  then score = 1000 | 2000 | 7000

rule After the tally comes a ride along the canal, and then the next day
  when finish the day
  wait 4.6
  then canal ride = yes
  wait 18
  then canal ride = no
  then day = 2

rule On the quay a throw costs no paper, and pays more for a target further out
  given papers = 5
  when hit a canal target = 0 | 0.5 | 1
  then score = 50 | 300 | 500
  then papers = 5

rule After Sunday every subscriber kept pays two hundred, and there is a life more
  given day = 7
  given letterboxes in a row = 0
  when finish the week
  then score = 4200
  then lives = 4
  wait 4.6
  then week = 2
  then day = 1

rule The second week is faster, the third faster again, and there it stays
  given week = 1 | 2 | 3 | 8
  when pedal = 3
  then speed ~ 1.86 | 2.05 | 2.24 | 2.24

rule The wind turns round every other week
  given week = 1 | 2 | 3
  given day = 3
  given across = 0.1
  when throw
  then houses the paper flew on ~ 0.118 | 0.664 | 0.118

# ---- a tandem

rule A second rider climbs on behind, throws to the right, and has their own score
  when second rider joins
  when throw at letterbox
  then second score = 250
  then score = 0

# ---- the street
# The same every day: its left side above, its right side below, from the first house to the last.

key H subscriber
key h neighbour
key D subscriber with driveway
key d neighbour with driveway
key P park
key B bakery
key C side street
key = bridge
key R round tower
key J corner to turn into
key X corner house
key M church
key A palace square

scene The street
  |PPHhhDhhBhHCHdhHhhhH==hRdHhBhJJXHdhMhdhHAAHhPP|
  |PPhhDhhHhHdChhHBhdPP==HdhHhhHhHdhhHhhhHhAADhPP|

# ---- the week
# Who is out along that street. From the top: the left pavement, the left cycle track, cars coming down the road, the right
# cycle track, and the right pavement.

key c car in a driveway
key o oncoming car
key v van
key g dog
key s sprinkler
key k skater
key y cyclist
key i tourists
key w walker
key t stall
key u puddle
key p pigeons
key n newsstand cart

scene Monday: a clear morning
  given day = 1
  |     c        n                  c            |
  |                 y                            |
  |                          o         o         |
  |        y              i      y       k       |
  |       p  g      c          p                 |

scene Tuesday: sprinklers on
  given day = 2
  |      s      c n                  s  c        |
  |       y              i   k         y         |
  |            o              o          o       |
  |            y               y     i           |
  |    c           s       v      c              |

scene Wednesday: the wind blows throws back
  given day = 3
  |     c          n        v       c            |
  |              y                       i       |
  |            o             o       o           |
  |      y k              i   y  k               |
  |            p    c     g            s     c   |

scene Thursday: rain, and papers slide on where they land
  given day = 4
  |      u      c              u        c        |
  |                          y         k         |
  |          o              o    o       o       |
  |           y                                  |
  |    c    u      n u    c       c u            |
  given across = 0.5
  when throw at letterbox
  then score = 100
  then letterboxes = 0

scene Friday: fog, with only the doors that wait for a paper lit
  given day = 5
  |     c         n        c         g           |
  |             k          i    y                |
  |                o          o        o         |
  |            y             k         i         |
  |          c      c             c      v   c   |
  then fog = yes

scene Saturday: market day, slow and full of stalls
  given day = 6
  |    t    w  t   n  w   t    p  w   t   t      |
  |                          i                   |
  |                                              |
  |          i           i           i           |
  |      pt      w  t       w t     t   w        |
  when pedal = 2
  then speed ~ 1.345

scene Sunday: heavy bundles, few to spare, and every delivery pays double
  given day = 7
  then papers = 24
  |              n                  c            |
  |           y i         i  k y                 |
  |                          o                   |
  |     yk            y           i   yk i       |
  |                 c    g       n               |
  when throw at letterbox
  then score = 500
