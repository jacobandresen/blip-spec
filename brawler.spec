# Brawler: fight thirteen opponents one by one, best of three rounds, with punches, kicks, throws and three tricks of
# your own.
#
# The rule of the game: a guard stops a blow, a throw goes through a guard, and a blow stops a throw. Everybody plays by
# the same rules; they differ in speed, strength, size and tricks.
#
# In a rule Ryuka meets Brutus, who stands still and within reach unless the rule says otherwise. Damage is health lost;
# most have about a hundred. A quick blow is one thrown alone, a run is several with no pause.
# other            the opponent
# close            as near as two bodies get
# apart            from the middle of one to the middle of the other, in Ryuka's heights
# strong trick     a trick done with its own move of the stick; with both buttons at once it is weak
game Brawler
goal points
risk rounds lost rises
cute none

rule A round starts with a bow, and then gives forty-five seconds
  given a new round
  when low punch at once
  then other health = 120
  wait 2.4
  then fighting = yes
  then seconds left ~ 45
  then health = 100

# ---- blows
# The quick ones are weak. The strong ones can be seen coming, and cost you if they miss.

rule The stronger the blow, the longer it takes
  when low punch | low kick | high punch | high kick
  then damage = 5 | 7 | 9 | 17
  then hits after ~ 0.083 | 0.1 | 0.183 | 0.233
  then open after a miss ~ 0.15 | 0.167 | 0.267 | 0.367

rule The sweep, the uppercut and the throw put the other on the floor
  when sweep | uppercut | throw
  then damage = 13 | 15 | 18
  then other on the floor = yes

rule A blow out of a jump hurts more than one from the ground
  when jump punch | jump kick
  then damage = 9 | 13

rule The harder the blow, the longer it leaves the other reeling
  when low punch | low kick | high punch | high kick
  wait 0.4
  then other reels for ~ 0.2 | 0.233 | 0.267 | 0.367

rule A blow that lands drives the two apart, and so does one that is guarded
  given a step apart
  given other does nothing | other does nothing | other guards crouching
  when low punch | high kick | low kick
  wait 0.3
  then apart ~ 0.74 | 0.74 | 0.7

rule The flying kick crosses a third of the stage, and is no quicker than the other strong ones
  given distance = 0.33
  when flying kick
  then damage = 15
  then hits after ~ 0.233

rule A flying kick is half a second in the air
  given nobody near
  when flying kick
  then was in the air ~ 0.5

rule A jump lasts a little under a second, and cannot be steered on the way
  when jump and hold toward
  then was in the air ~ 0.8
  then crossed the stage by < 0.01

rule A blow pressed a moment too soon comes as soon as it can, but is soon forgotten
  given nobody near
  when high kick with a low punch this long before its end = 0.1 | 0.3
  then another blow comes = yes | no

# ---- two bodies
# They take up room. A blow is thrown from arm's length, not from inside the other.

rule Nobody walks through the other: two bodies stop two fifths of a height apart
  given a step apart
  when walk toward = 1
  then apart ~ 0.4

rule A flying kick does not go through a body, guarded or not
  given close
  given other does nothing | other guards standing
  when flying kick
  then is behind the other = no

rule Whoever jumps toward somebody close goes over them and lands behind
  given close
  when jump toward
  then is behind the other = yes
  then apart >= 0.36

# ---- guard and throw
# The guard is to hold away from the other. It has to be at the right height.

rule Guard standing against high blows and crouching against low ones
  given other guards standing | other guards crouching | other guards crouching
  when high kick | sweep | low kick
  then damage = 0
  when low kick | high punch | high kick
  then damage > 0

rule A throw goes through any guard, but only up close
  given other guards standing | other guards crouching | other guards standing
  given close | close | a step apart
  when low punch
  then damage = 18 | 18 | 5

rule Nobody can be thrown out of the air
  given other is in the air
  when throw
  then damage = 0

rule Nobody can be thrown twice within two and a half seconds
  when throw
  wait 1.2 | 2.4
  when throw
  then damage = 5 | 18

rule Tap toward the other just before the blow, and it is turned aside
  when tap toward this long before the blow = 0.05 | 0.2
  when other's high kick lands
  then health = 100 | 78
  then other is open = yes | no

rule Holding away also walks backwards, slower than forwards
  when walk away = 1 | 0
  when walk toward = 0 | 1
  then crossed the stage by ~ 0.17 | 0.21

rule Whoever stands against the wall does not move, and the attacker is pushed back
  given other against the wall
  when low kick
  then other is against the wall = yes
  then was pushed back = yes

# ---- runs and combos
# A quick blow that lands opens the next one. Three in a row is the most there is.

rule A quick blow that lands can go straight on into a harder one; a guarded one cannot
  given other does not guard | other guards crouching
  when low punch and at once a high kick
  then second blow is under way = yes | no

rule The second blow of a combo is worth three quarters and the third half
  given other has taken blows in a row = 0 | 1 | 2 | 5
  when high kick
  then damage ~ 17 | 13 | 9 | 9

rule The third punch of a run is a hook, the second kick a roundhouse and the third a spinning kick
  given nobody near
  when punch punch | punch punch punch | kick kick | kick kick kick
  then strength of the blow = 5 | 12 | 12 | 16

rule Everybody has three buttons of their own that end in a great blow, worth a thousand points
  given Ryuka | Brutus | Kestrel
  when own combo
  then other on the floor = yes
  then points > 1000

# ---- what blows do to you
# Being hit is worse at the wrong moment.

rule Hit in the middle of your own blow, you lose a quarter more
  given other is in the middle of a blow
  when low punch | high kick
  then damage = 6 | 21

rule With a quarter of the health left you hit a fifth harder
  given health = 26 | 25
  when high kick
  then damage = 17 | 20

rule A heavy blow leaves the other staggering, at half the pace, for a second and a half
  when low kick | high kick
  then other staggers = no | yes
  wait 1.1
  then other staggers = no | yes
  wait 0.4
  then other staggers = no

rule Many blows in a short time make the other dizzy and helpless, once a round
  given other has lately lost = 20 | 40 | 40
  given other has been dizzy = no | no | yes
  when high kick
  then other is dizzy = no | yes | no
  wait 1
  then other is dizzy = no | yes | no
  wait 0.3
  then other is dizzy = no

rule A fighter lies on the floor for a second, and cannot be hit there or while getting up
  when sweep
  wait 0.2 | 0.65
  then other cannot be hit = yes
  wait 0.85 | 0.4
  then other on the floor = no

# ---- tricks
# Three each. With its own move of the stick a trick is strong; with both buttons at once only the first, at half strength.

rule Down then toward with a punch is the first trick, down then back with a kick the second, and back, down, toward the third
  when stick down toward punch | stick down back kick | stick back down toward kick
  then trick = 1 | 2 | 3

rule Both buttons at once give the first trick at half strength
  when strong trick 1 | weak trick
  then damage = 16 | 8

rule A trick within two seconds of the last is a tired one
  when strong trick 1
  wait 0.1 | 1.6
  when strong trick 1
  then damage = 8 | 16

rule A guarded trick still costs a sixth
  given other guards standing
  when strong trick 1
  then damage = 2

rule A bolt flies across the stage, and two that meet put each other out
  given distance = 0.7
  given other does nothing | other throws a bolt too
  when strong trick 1
  then damage = 16 | 0

rule A counter waits for a blow, turns it and floors whoever threw it
  when strong trick 3
  when other's high kick lands
  then health = 100
  then other on the floor = yes
  then damage = 16

rule A rising fist, a charge and a grab floor the other
  given Ryuka | Brutus | Brutus
  when strong trick 2 | strong trick 1 | strong trick 2
  then damage = 17 | 20 | 23
  then other on the floor = yes

rule Only a grab goes through a guard
  given Ryuka | Brutus
  given other guards standing
  when strong trick 2
  then other on the floor = no | yes

rule A quake and a slide are low: jump, or guard crouching
  given Brutus | Kestrel
  given other does not guard | other guards standing
  when strong trick 3
  then other on the floor = yes

rule A flurry is six blows, and the last one floors
  given Kestrel
  when strong trick 2
  then blows landed = 6
  then other on the floor = yes

rule A step ends behind the other's back
  given Webber
  when strong trick 3
  then is behind the other = yes

rule A web holds the other until the second blow
  given Webber
  when strong trick 1
  when low punch
  then other is webbed = yes
  when low punch
  then other is webbed = no

rule A web nobody touches holds for five seconds
  given Webber
  when strong trick 1
  when do nothing
  when do nothing
  then other is webbed = yes
  wait 5
  then other is webbed = no

rule Giotto's brothers come once a round, and every one of them strikes low
  given Giotto
  given other does not guard | other guards crouching
  when strong trick 2
  wait 4
  then brothers came = 3
  then other is hurt = yes | no
  when strong trick 2
  then brothers came = 3

rule Gamma's jump kick shakes the floor and floors everybody who stands on it
  given Gamma
  given distance = 0.7
  when jump kick
  then damage = 6
  then other on the floor = yes

rule Any punch of Zenith's floors the other and sends them flying across the stage
  given Zenith
  given a step apart
  when high punch
  then other on the floor = yes
  then damage = 27
  wait 1
  then apart >= 1.6

rule Zenith does not begin a round with the laser: whoever just stands there has four seconds or more
  given fight = 13
  given chill | sharp | wicked
  then seconds you last standing still >= 4.2
  then seconds you last standing still <= 10

rule The first opponent takes over a quarter of a minute to beat somebody who just stands there, at every level
  given fight = 1
  given chill | sharp | wicked
  then seconds you last standing still >= 15
  then seconds you last standing still <= 20

rule The others take six seconds or more for it
  given fight = 2 | 5 | 9 | 12
  then seconds you last standing still >= 6
  then seconds you last standing still <= 20

rule Zenith's laser ends the round, but goes over whoever crouches
  given Zenith
  given distance = 0.5
  given other does not guard | other guards standing | other crouches
  when strong trick 1
  then damage = 120 | 9 | 0

rule Drake meets a blow with half as much again
  given Drake
  given other is in the middle of a blow
  when low punch
  then damage = 8

rule Drake is the one Zenith cannot scare: hits two and a half times as hard, and lives through the laser
  given Drake | Ryuka
  given against Zenith
  when low punch
  then damage = 13 | 5
  when other's first trick lands
  then health = 91 | 0

# ---- spirit
# A gauge under the health. It fills by fighting well, and full it pays for the super. It is kept from round to round.

rule A blow unlike the last fills the gauge, the same one again hardly does, and one at nothing empties it a little
  given spirit = 50
  given last blow was a low kick | last blow was a low punch | nobody near
  when low punch
  then spirit = 58 | 51 | 42

rule A turned blow fills a quarter of it
  given spirit = 0
  when tap toward this long before the blow = 0.05
  when other's high kick lands
  then spirit = 25

rule With a full gauge both buttons give the first trick at double strength, and it is empty again
  given spirit = 50 | 100
  when weak trick
  then damage = 8 | 32
  then spirit < 100

rule A super cannot be stopped on its way out
  given other is in the middle of a blow
  given spirit = 100
  when weak trick
  then health = 100

rule A super's bolt breaks an ordinary one and flies on
  given spirit = 100
  given other throws a bolt too
  when weak trick
  then damage = 32
  then health = 100

rule Whoever is thrown into the wall loses five more
  given Kestrel
  given other does nothing | other against the wall
  when throw
  then damage = 17 | 22

rule Whoever an uppercut sends up can be hit once more on the way down
  when uppercut and a low kick on the way down
  then blows landed = 2
  then other on the floor = yes

# ---- the round
# Two rounds win the fight. What you have left is worth points.

rule The round goes to the last one standing, or to the healthier when time is up
  given health = 50
  given other health = 0 | 40 | 60
  given seconds left = 20 | 0 | 0
  wait 0.1
  then rounds won = 1 | 1 | 0
  then rounds lost = 0 | 0 | 1

rule A draw counts for both
  given health = 50
  given other health = 50
  given seconds left = 0
  wait 0.1
  then rounds won = 1
  then rounds lost = 1

rule Fruit falls once a round, with thirty-three seconds left, and gives back an eighth of the health
  given health = 50
  given seconds left = 33.1
  then fruit lies there = no
  wait 0.2
  then fruit lies there = yes
  when eat the fruit
  then health = 62
  then points = 100

rule Fruit not eaten is gone after nine seconds
  given seconds left = 33.1
  wait 8.9
  then fruit lies there = yes
  wait 0.5
  then fruit lies there = no

rule Damage is ten points each, and the first blow of the round five hundred more
  given round has had its first blow = no | yes
  when low kick
  then points = 570 | 70

rule A round won quickly and unhurt is worth the most
  given health = 100 | 50 | 10
  given seconds left = 40.5
  given other health = 0
  wait 0.1
  then points = 13000 | 7500 | 6500

# ---- the ladder
# Thirteen fights, each a little harder, always at the opponent's home.

rule Everybody else is met once, and Gamma and Zenith come last
  given fight = 1 | 12 | 13
  then fights = 13
  then each is met once = yes
  then opponent is Brutus | opponent is Gamma | opponent is Zenith = yes

rule Two fights in a row are never in the same place
  then same place twice running = no

rule The opponents think faster and guard better the higher up they are
  given fight = 1 | 13
  then other thinks again after >= 0.45 | 0.23
  then other thinks again after <= 0.6 | 0.36
  then heavy blows guarded in a hundred ~ 22 | 88

rule Whoever does nothing is hit before long
  given fight = 1 | 5 | 13 | 5 | 13
  given a step apart | a step apart | a step apart | other far away | other far away
  given other thinks
  wait 10
  then was hit = yes

rule The first opponent leaves whoever stays away alone for a while
  given other far away
  given other thinks
  wait 4
  then was hit = no

rule No guard holds for long: the others have high blows, low ones and throws
  given fight = 5 | 13 | 5 | 13
  given other thinks
  when guard standing | guard standing | guard crouching | guard crouching = 10
  then was hit = yes

rule The better their AI, the more the opponents gain on the way up; the first is as easy at every level
  given chill | wicked | chill | wicked
  given fight = 1 | 1 | 13 | 13
  then heavy blows guarded in a hundred ~ 22 | 22 | 73 | 99

rule Two rounds won lead to the next fight, and two lost to an offer to go on
  given rounds won = 1 | 0
  given rounds lost = 0 | 1
  given other health = 0 | 10
  given health = 10 | 0
  wait 7
  then fight = 2 | 1
  then asks to go on = no | yes

rule Going on gives the same fight again, from zero points and against a slightly easier opponent
  given fight = 5
  given points = 5000
  when lose the fight
  when go on
  then fight = 5
  then points = 0
  then opponent is easier = yes

rule After nine seconds without an answer the game is over
  when lose the fight
  wait 8.5
  then game is over = no
  wait 1
  then game is over = yes

rule The thirteenth win is the ending
  given fight = 13
  when win the fight
  then is champion = yes

rule Whoever gets there without going on meets their own shadow, and stays champion whoever wins
  given fight = 13
  when win the fight
  wait 9
  then fighting own shadow = yes
  when win the fight | lose the fight
  then is champion = yes
  then fighting own shadow = no

rule Whoever went on on the way there does not
  given fight = 13
  when lose the fight
  when go on
  when win the fight
  wait 9
  then is champion = yes

# ---- between the fights

rule After the third and sixth fights there are barrels to break for twenty seconds
  given fight = 2 | 3 | 5 | 6
  when win the fight
  then barrels = 0 | 5 | 0 | 10

rule The first five barrels stand in a row and take three light blows or two heavy ones
  given fight = 3
  when win the fight
  then seconds left ~ 20
  when hit a barrel lightly | hit a barrel hard = 1
  then barrels broken = 0
  when hit a barrel lightly | hit a barrel hard = 2 | 1
  then barrels broken = 1

rule The other ten barrels fall one at a time, take one blow, and roll away if nobody stops them
  given fight = 6
  when win the fight
  wait 2
  then barrels left = 10
  wait 18.1
  then barrels left < 5
  then barrels broken = 0

rule A barrel is a thousand points, and all of them three thousand more and a hundred a second
  given fight = 3
  when win the fight
  when break a barrel | break the last barrel with ten seconds left
  then points = 1000 | 5000

rule After the ninth fight there is a car to wreck, in three parts that take nine light blows each
  given fight = 9
  when win the fight
  then parts of the car = 3
  when hit a barrel lightly = 8 | 9
  then barrels broken = 0 | 1

rule In survival it is one round each on one bar, and a round won gives some of it back
  given survival
  given health = 40
  when win the fight
  then has beaten = 1
  then health > 40
  then health < 100
  then fighting next = yes

rule In survival a lost round is the end
  given survival
  when lose the fight
  then game is over = yes

rule In training every trick and the combo are done once, and then the ladder begins
  given training
  when do three tricks
  then lessons left = 1
  when own combo
  then lessons left = 0
  wait 2.7
  then training is over = yes
  then fight = 1

rule Somebody else can join in the middle of a fight, and then both choose again
  when another player joins
  wait 2.5
  then players = 2
  then both choose = yes

rule Two players cannot choose the same fighter, and play one fight without a ladder
  given two players
  when both choose the same
  then same fighter twice = no
  when win the fight
  then game is over = yes

# ---- the fighters
# Fourteen to choose from. Time across the stage is seconds; strength, reach and size are against Ryuka's.

rule What each has to fight with
  given                             Ryuka | Brutus | Kestrel | Giotto | Webber | Gamma | Zenith | Jade | Regent | Kite | Aurelia | Mack | Drake | Lancer
  then health =                       100 |    120 |     108 |     96 |     90 |    92 |    200 |   96 |    106 |   98 |     106 |  108 |   110 |    112
  then crosses the stage in ~         4.2 |    5.7 |     3.3 |    2.5 |    1.8 |   6.5 |    1.7 |  3.1 |    4.9 |  2.7 |     6.2 |  3.9 |   2.8 |    3.7
  then jumps higher than Ryuka by ~  1.00 |   0.77 |    1.25 |   1.69 |   1.44 |  0.81 |   1.00 | 1.39 |   0.92 | 1.35 |    0.74 | 1.04 |  1.30 |   1.17
  then strength ~                       1 |   1.28 |    0.96 |    1.2 |   0.92 |  1.45 |      3 | 0.94 |   1.06 | 0.98 |    1.08 | 1.05 |  1.08 |    1.1
  then reach ~                       1.00 |   0.88 |    1.12 |   0.56 |   1.08 |  1.23 |   1.00 | 1.14 |   1.02 | 1.12 |    1.02 | 1.00 |  1.06 |   1.08
  then size ~                           1 |      1 |       1 |    0.5 |      1 |   1.5 |      1 |    1 |      1 |    1 |    1.08 |    1 |     1 |   1.02

# The measure of all the others: nothing missing, nothing extreme.
scene Ryuka
  given Ryuka
  then at home at the island = yes
  then first trick is a bolt = yes
  then second trick is a rise = yes
  then third trick is a counter = yes
  then own combo is punch punch kick = yes

# Slow, strong and short in the arm. Wants to take hold of you.
scene Brutus
  given Brutus
  then at home at the docks = yes
  then first trick is a charge = yes
  then second trick is a grab = yes
  then third trick is a quake = yes
  then own combo is kick punch punch = yes

# Quick and long in the leg. Likes to stay just out of reach.
scene Kestrel
  given Kestrel
  then at home at the air base = yes
  then first trick is a leaping kick = yes
  then second trick is a flurry = yes
  then third trick is a slide = yes
  then own combo is kick kick kick = yes

# Half the size and hard to hit, but has to come all the way in. Has three brothers.
scene Giotto
  given Giotto
  then at home at the bath house = yes
  then first trick is a bolt = yes
  then second trick is a call for help = yes
  then third trick is a slide = yes
  then own combo is punch kick kick = yes

# The fastest on their feet, and whoever the web hits cannot move.
scene Webber
  given Webber
  then at home at the rooftop = yes
  then first trick is a bolt = yes
  then second trick is a flurry = yes
  then third trick is a step = yes
  then own combo is kick punch kick = yes

# Half as big again as the others. When this one jumps, the floor shakes.
scene Gamma
  given Gamma
  then at home at the river village = yes
  then first trick is a charge = yes
  then second trick is a grab = yes
  then third trick is a quake = yes
  then own combo is punch punch punch = yes

# Last on the ladder, and not fair: flies, hits three times as hard, and one look can end the round.
scene Zenith
  given Zenith
  then at home at the crystal fortress = yes
  then first trick is a laser = yes
  then second trick is a quake = yes
  then third trick is a step = yes
  then own combo is none = yes

# Long arms, and an answer ready for whoever strikes first.
scene Jade
  given Jade
  then at home at the moonlit temple = yes
  then first trick is a leaping kick = yes
  then second trick is a counter = yes
  then third trick is a flurry = yes
  then own combo is kick punch kick = yes

# An upright march forward, and a grip that holds.
scene Regent
  given Regent
  then at home at the air base = yes
  then first trick is a charge = yes
  then second trick is a grab = yes
  then third trick is a step = yes
  then own combo is punch punch kick = yes

# Light on their feet, with kicks from every angle.
scene Kite
  given Kite
  then at home at the air base = yes
  then first trick is a leaping kick = yes
  then second trick is a counter = yes
  then third trick is a slide = yes
  then own combo is kick kick punch = yes

# Bronze from top to toe: heavy to move, and a shield to run into.
scene Aurelia
  given Aurelia
  then at home at the docks = yes
  then first trick is a charge = yes
  then second trick is a counter = yes
  then third trick is a quake = yes
  then own combo is punch kick punch = yes

# A boxer with friends in a car.
scene Mack
  given Mack
  then at home at the street = yes
  then first trick is a drive-by = yes
  then second trick is a rise = yes
  then third trick is a flurry = yes
  then own combo is punch punch punch = yes

# Never does the same thing twice in a row, and meets a blow with a blow.
scene Drake
  given Drake
  then at home at the pagoda = yes
  then first trick is a nunchaku = yes
  then second trick is a one-inch punch = yes
  then third trick is a leaping kick = yes
  then own combo is punch kick kick = yes

# High kicks first, and then more of them.
scene Lancer
  given Lancer
  then at home at the colosseum = yes
  then first trick is a leaping kick = yes
  then second trick is a grab = yes
  then third trick is a slide = yes
  then own combo is kick kick kick = yes
