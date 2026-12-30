# Another game

The end can be read in peace, and then the next game is one press away.

| Word          | Means                                                                 |
|---------------|-----------------------------------------------------------------------|
| place         | how far the game has come: its level, wave, round ...; 1 at the start |
| lose the game | the last life goes                                                    |
| full          | the lives a game starts with                                          |

### The end stays two seconds, and then a press starts from the beginning

- given place = 3
- when lose the game

| wait | when  | then place |
|-----:|-------|-----------:|
|  1.9 | press |          3 |
|  2.1 | press |          1 |

### Another game has every life and no points

- given place = 3
- when lose the game
- wait 2.1
- when press
- then lives = full
- then score = 0
