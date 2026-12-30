# Warlock: a young wizard goes down through a rival's tower, chamber by chamber, shooting monsters along the corridors and
# casting a light that shows what hides, cleans the cursed stones and opens the way down.
#
# A chamber is fifteen tiles wide and thirteen high. Lengths are tiles, speeds tiles a second.
#
# Without monsters of its own a rule plays in the first chamber with nobody home, and a monster put there stands still
# unless the rule says it roams, or that the chamber's own monsters are home. The wizard starts in the top left corner and looks right.
# reveal           the light: it shows wraiths, cleans a stone beside the wizard, and calls the hounds
# way down         the stairs out of the chamber
# wards            what the Warlock must lose before he falls
game Warlock
goal score
toward what is left to do, share away
risk lives
over game over
cute none

rule A game starts in the first chamber with three lives
  then chamber = 1
  then lives = 3
  then score = 0
  then wizards = 1

# ---- walking
# Quick feet on a grid: one tile at a time, and always somewhere to stop.

rule The wizard walks over eight tiles a second
  when right = 1
  then went ~ 8.6

rule A wall stops the wizard, and so does a monster, which hurts only when it comes to the wizard
  given imp ahead = 1 | 4
  when right = 1
  then went = 0 | 3
  then lives = 3

rule A chamber waits a moment before it begins
  given just entered
  when right = 0.9
  then went = 0
  wait 0.3
  when right = 0.5
  then went > 0

# ---- the bolt
# It flies straight down the corridor and stops at the first thing it meets.

rule A bolt crosses the chamber in less than a second and ends at the wall
  when bolt
  wait 0.4
  then bolts = 1
  wait 0.5
  then bolts = 0

rule A held bolt goes again six times a second
  given facing a wall
  when hold bolt = 1
  then bolts cast ~ 6

rule There are never more than three bolts in the air
  when bolt = 2 | 3 | 5
  then bolts = 2 | 3 | 3

rule Every monster falls to one bolt, and the harder ones pay more
  given imp ahead | wraith ahead | hound ahead | gargoyle ahead = 4
  when bolt
  wait 0.4
  then monsters = 0
  then score = 100 | 200 | 250 | 300

rule A bolt cast just after a reveal is a lance, which goes through every monster in line
  given imps in line = 3
  when reveal
  wait 0.3 | 0.5
  when bolt
  wait 0.8
  then monsters = 0 | 2

# ---- the reveal
# One spell that does three things, so casting it is always a choice.

rule The next reveal can be cast after two and a half seconds
  when reveal
  wait 2.3
  when reveal
  then reveals = 1
  wait 0.2
  when reveal
  then reveals = 2

rule A reveal shows every wraith for three and a half seconds
  given wraith ahead = 8
  when reveal
  then wraith shows = yes
  wait 3.2
  then wraith shows = yes
  wait 0.6
  then wraith shows = no

rule A reveal cleans a cursed stone beside the wizard
  given tiles from the stone = 1 | 2
  when reveal
  then stones left = 0 | 1
  then score = 150 | 0

rule A reveal calls the hounds to where it was cast, and there they stay
  given roaming hound
  when reveal
  when down = 0.6
  wait 2
  then hound is where the light was = yes
  wait 1
  then hound is where the light was = yes

# ---- the monsters
# Each one asks for something else: aim, light, patience, or an eye on the corridor.

rule Monsters on patrol go straight on, each at its own pace
  given roaming imp | roaming wraith | roaming hound | roaming gargoyle
  wait 3.1
  then monster went = 6 | 7 | 5 | 0

rule Monsters set out away from the wizard, and none is ever there in the first two and a half seconds of a chamber
  given wicked
  given chamber = 1 | 2 | 3 | 4 | 5 | 8 | 9 | 10 | 11 | 17
  then seconds until the first is found, of many >= 2.5

rule CHILL monsters take a quarter longer over a step
  given chill | sharp | wicked
  given roaming imp
  wait 2.8
  then monster went = 4 | 5 | 5

rule Whoever just stands there is found, and sooner by WICKED monsters: every other wall turns them toward the wizard
  given sharp | sharp | sharp | sharp | wicked | wicked | wicked | wicked | wicked
  given chamber =                          1 |    2 |    4 |  10 |   1 |   2 |  3 |  5 |   8
  then seconds you last standing still >= 12 | 11.5 |  9.5 |   7 | 8.3 |   7 | 22 | 17 | 5.8
  then seconds you last standing still <= 16 |   16 |   12 |  10 |  11 | 9.5 | 40 | 33 |   8

rule No monster steps where another stands, nor begins there
  given chamber = 1 | 4 | 7 | 10
  then monsters that step where another stands = 0

rule The last monsters left are quicker
  given roaming imp
  given monsters at first = 1 | 4
  wait 3.1
  then monster went = 6 | 7

rule A hound that is called runs twice as fast
  given roaming hound
  when reveal | wait a moment
  wait 1.1
  then monster speed ~ 3.85 | 1.82

rule A wraith only flickers into sight, a fifth of a second in every one and a fifth
  given wraith ahead = 8
  wait 0.9
  then wraith shows = no
  wait 0.2
  then wraith shows = yes
  wait 0.2
  then wraith shows = no

rule A cleaned stone shows every wraith within two tiles of it
  given stone is clean = yes | yes | no
  given wraith tiles from the stone = 2 | 3 | 2
  wait 0.5
  then wraith shows = yes | no | no

rule A wraith close to the wizard stands in sight for a moment, and then it pounces
  given wraith closing in = 2
  wait 0.5
  then wraith shows = yes
  then lives = 3
  wait 0.3
  then lives = 2

rule A gargoyle raises its wings for almost a second before a fireball
  given waking gargoyle
  wait 0.8
  then wings are up = yes
  then fireballs cast = 0
  wait 0.2
  then fireballs cast = 1

rule A gargoyle's fireballs are four seconds apart
  given waking gargoyle
  wait 1 | 4.8 | 5.2
  then fireballs cast = 1 | 1 | 2

rule A gargoyle's fireball goes up if it can, or else down, or else to the side
  given waking gargoyle | waking gargoyle under a wall | waking gargoyle between walls
  wait 1
  then fireball goes = up | down | left

rule A fireball flies on until it meets a wall, at less than half a bolt's speed
  given fireball at the far end
  when down = 0.3
  wait 0.6
  then fireballs = 1
  wait 0.7
  then fireballs = 0

# ---- potions
# Some monsters had something in their pockets.

rule About one monster in six leaves a potion: half of them gold, most others haste, a few a life
  when slay many
  then potions in a hundred ~ 18
  then gold in ten ~ 5
  then haste in ten ~ 4
  then lives in ten ~ 1

rule Gold is worth five hundred points
  when drink gold
  then score = 500

rule Haste makes the wizard half as fast again, for six seconds
  when drink haste
  wait 0 | 6.1
  when right = 0.8
  then went ~ 10 | 7

rule A life is one more, up to six
  given lives = 3 | 5 | 6
  when drink life
  then lives = 4 | 6 | 6

rule A potion left lying is gone after nine seconds
  given potion ahead = 6
  wait 8.9
  then potions = 1
  wait 0.2
  then potions = 0

# ---- the way down
# Clean the stones, slay the monsters, and go.

rule The way down opens when every stone is clean and every monster slain
  when clean the stones | slay the monsters | do both
  then way down is open = no | no | yes

rule Leaving pays a thousand, if no life was lost in the chamber
  given fell here = no | yes
  when clean the stones
  when slay the monsters
  given score = 0
  when go down
  then chamber = 2
  then score = 1000 | 0

rule From the second chamber the last monster brings a dragon whelp, but never in the sanctum
  given chamber = 1 | 2 | 5 | 6 | 7 | 12
  when slay the monsters
  then whelp = no | yes | yes | no | yes | no

rule The whelp flies off after seven seconds, with its prize
  given chamber = 2
  when do both
  wait 6.8 | 7.2
  then whelp = yes | no
  then next chamber pays double = no

rule The whelp keeps the way down shut
  given chamber = 2
  when do both
  wait 6.8 | 7.2
  then way down is open = no | yes

rule The whelp flits about six tiles a second
  given chamber = 2
  when slay the monsters
  wait 4.2
  then whelp steps ~ 22

rule Striking the whelp pays a thousand, and opens the way down
  given chamber = 2
  when do both
  given score = 0
  when strike the whelp
  then score = 1000
  then way down is open = yes

rule After a struck whelp everything in the next chamber pays double
  given chamber = 2
  when do both
  when strike the whelp
  when go down
  given score = 0
  given imp ahead = 2
  when bolt
  wait 0.4
  then score = 200

rule Only one chamber pays double
  given chamber = 2
  when do both
  when strike the whelp
  when go down
  when do both
  wait 7.2
  when go down
  then chamber pays double = no

# ---- gates
# A marked tile at one end of the chamber is a door to its twin at the other.

rule Stepping on a gate takes the wizard to its twin, unless somebody stands there
  given chamber = 4
  given monster at the far gate = no | yes
  when step on the gate
  then at the far gate = yes | no

rule A used pair stays shut for three seconds, and nobody can step on it
  given chamber = 4
  when step on the gate
  wait 2.7
  then gate is open = no
  when step on the gate
  then at the far gate = no
  wait 0.3
  then gate is open = yes

# ---- the Warlock
# He keeps to a rhythm: appear, aim, cast, linger. Only lingering can he be hurt.

rule The Warlock appears, aims and casts his fire in under two seconds
  given chamber = 6
  wait 1.7 | 1.9
  then fireballs cast = 0 | 1
  then he lingers = no | yes

rule He casts along the row or the column, whichever the wizard is further away on
  given chamber = 6
  given wizard at column = 1 | 13 | 7
  given wizard at row =    1 |  1 | 9
  wait 1.9
  then fireball goes = left | right | down

rule His fire keeps to the way he aimed: whoever stays there is hit, and there is time to step aside
  given chamber = 6
  given wizard at column = 7
  given wizard at row = 3
  wait 1.2
  when wait a moment | right = 0.4
  wait 1.5
  then lives = 2 | 3

rule The Warlock lingers for a second, and moves on to the next circle
  given chamber = 6
  given wizard at row = 10
  wait 2.7 | 3.1
  then circle = 1 | 2

rule A bolt breaks a ward while he lingers, and flies through him at any other time
  given chamber = 6
  given he lingers = yes | no
  when bolt at him
  then wards = 3 | 4
  then score = 500 | 0

rule A broken ward seals its circle, and he never comes back to it
  given chamber = 6
  when break wards = 1 | 2 | 3
  then circle = 2 | 3 | 4
  then circles sealed = 1 | 2 | 3
  wait 3.2
  then circle = 3 | 4 | 4

rule The Warlock falls with his fourth ward, and then the way down can open
  given chamber = 6
  when do both
  when break wards = 3
  then way down is open = no
  when break wards = 1
  then way down is open = yes

# ---- the spell circle
# After the sanctum, a quiet game of memory.

rule Out of the sanctum the way leads to the spell circle
  given chamber = 6
  when break wards = 4
  when do both
  when go down
  then in the spell circle = yes

rule Five stones light up one by one, in under four seconds
  given the spell circle
  wait 3.4 | 3.8
  then stones are showing = yes | no

rule There are twenty seconds to touch the stones in that order, and then the next chamber
  given the spell circle
  wait 23.2 | 23.8
  then in the spell circle = yes | no
  wait 0.1
  then chamber >= 6 | 7

rule Every right stone pays a hundred more than the last, and the fifth ends it
  given the spell circle
  when touch right stones = 1 | 4 | 5
  then score = 100 | 1000 | 1500
  then in the spell circle = yes | yes | no

rule One wrong stone ends it at once
  given the spell circle
  when touch right stones = 2
  when touch wrong stone
  then score = 300
  then in the spell circle = no
  then chamber = 7

# ---- getting hurt

rule A monster's touch and a fireball each cost a life
  when touch imp | touch wraith | touch hound | touch gargoyle | touch fireball
  then lives = 2

rule The wizard is back at the start after two seconds
  when right = 0.5
  when touch imp
  wait 1.9
  then wizard is down = yes
  wait 0.2
  then wizard is down = no
  then went = 0

rule The wizard back at the start is safe for two more seconds
  when touch imp
  wait 3.7 | 4.1
  when touch imp
  then lives = 2 | 1

rule A monster that waits at the start is sent elsewhere
  when right = 0.5
  when touch imp
  given imp at the start
  wait 2.1
  then monsters at the start = 0
  then monsters = 1

shares second chance
  where place is chamber
  where lose the game is given lives = 1; when touch imp
  where full is 3
  where press is bolt

# ---- two wizards

rule A second wizard may join at any time, with three lives of their own
  given lives = 2
  when second wizard joins
  then wizards = 2
  then second lives = 3
  then lives = 2

rule Their bolts do not hurt each other
  when second wizard joins
  given second wizard ahead = 3
  given imp ahead = 6
  when bolt
  wait 0.6
  then second lives = 3
  then monsters = 0

rule A wizard out of lives comes back with one when the other clears the chamber
  when second wizard joins
  given second lives = 0
  then wizards = 1
  when do both
  when go down
  then wizards = 2
  then second lives = 1

# ---- the chambers
# Six, each with a lesson of its own. Then they come again, mirrored, with more imps.

rule After the sixth the chambers come mirrored, and after the twelfth as they were
  given chamber = 6 | 7 | 12 | 13
  then mirrored = no | yes | yes | no

rule Each chamber past the sixth has one imp more than the last, up to five
  given chamber = 6 | 7 | 8 | 11 | 12 | 20
  then extra imps = 0 | 1 | 2 | 5 | 5 | 5

key = wall
key A wizard
key o cursed stone
key > way down
key i imp
key w wraith
key h hound
key g gargoyle
key * gate
key O circle

# Open corridors, one stone and two imps that are always in sight: walk, cast, cleanse.
scene Chamber 1: The Undercroft
  given chamber = 1
  |===============|
  |=A            =|
  |=  ==    ==   =|
  |=          i  =|
  |=    ==       =|
  |=         ==  =|
  |= ==   o   == =|
  |=         =   =|
  |=   ==        =|
  |=           i =|
  |=      ==  == =|
  |=            >=|
  |===============|

# Two wraiths in the dark: learn to reveal, and to remember where they were.
scene Chamber 2: The Bone Crypt
  given chamber = 2
  |===============|
  |=A     o      =|
  |= ==== ====   =|
  |=    =   w=   =|
  |=    =    =   =|
  |=             =|
  |= ==== ====   =|
  |=   w  o      =|
  |=   === ===   =|
  |=             =|
  |=             =|
  |=            >=|
  |===============|

# A hound sleeps in its own nook, and every reveal calls it.
scene Chamber 3: The Kennels
  given chamber = 3
  |===============|
  |=A  ===h  === =|
  |=   =     =   =|
  |=   =  =  =   =|
  |=      o      =|
  |= ==  ==  === =|
  |=          i  =|
  |= ===    ===  =|
  |=      o      =|
  |=   ==  ==    =|
  |=             =|
  |=            >=|
  |===============|

# A pair of gates joins two far corners: a way out, and a way round.
scene Chamber 4: The Hall of Gates
  given chamber = 4
  |===============|
  |=A   i   i   *=|
  |=   ===   === =|
  |=   =     =   =|
  |=   =     =   =|
  |=      o   w  =|
  |=   ===   === =|
  |=      o      =|
  |=   =     =   =|
  |=   =     =   =|
  |=   ===   === =|
  |=*           >=|
  |===============|

# Two gargoyles among crooked walls: watch for the wings before you cross.
scene Chamber 5: The Gargoyle Gallery
  given chamber = 5
  |===============|
  |=A   = o =    =|
  |= == = = = == =|
  |= =      = =  =|
  |= = === = ==  =|
  |=  i=  g=  =  =|
  |=    ===      =|
  |=  = = = =    =|
  |= ==   g  =   =|
  |= =  = =  =   =|
  |=    = = =    =|
  |=      o     >=|
  |===============|

# He steps between four circles, and the way down lies under one of them.
scene Chamber 6: The Warlock's Sanctum
  given chamber = 6
  |===============|
  |=A     O     o=|
  |= ====  ====  =|
  |= =        =  =|
  |= =  ====  =  =|
  |= =  =  =  =  =|
  |= = O=  = O=  =|
  |=  ==    ==   =|
  |=   =  ==     =|
  |=  w =  =  w  =|
  |=             =|
  |=      >     o=|
  |===============|
