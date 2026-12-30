# The format of a spec

The exact description of a `.spec` file: how it is written, when it is well made, what it means, and what a version of a game must do to keep
it. [README.md](README.md) says what specs are for. This text binds every program that reads one; `lib/parse.mjs` is the one here.

```spec
# Serpent: steer a snake that grows with every meal round a meadow.
game Serpent
goal score
risk lives

rule A meal pays ten points for each level
  given level = 1 | 2 | 7
  when eat
  then score = 10 | 20 | 70
```

## 1. Text

A file is UTF-8 text, read line by line. White space at both ends of a line means nothing, so indenting is for the reader. On every line but a map's, `#` begins
a comment that runs to the end of the line. A line that is then empty means nothing.

## 2. Grammar

In EBNF: `{ x }` is any number of times, `[ x ]` at most once, `|` between productions either. Quoted text stands for itself. Between two parts of a line stands
at least one space.

```ebnf
spec      = { header | tune | key | shares } , block , { block | tune | key | shares } ;

header    = "game" , phrase
          | "goal" , phrase
          | "toward" , phrase
          | "risk" , phrase , [ "rises" ]
          | "over" , phrase
          | "cute" , ( "none" | sign , { "," , sign } ) ;
sign      = ( "round" | "big heads" | "big eyes" | "soft colours" | "gentle" ) , [ number ] ;

tune      = "tune" , phrase , "=" , value , "|" , values ;

key       = "key" , character , phrase ;

shares    = "shares" , phrase , { where } ;
where     = "where" , phrase , "is" , ( phrase | value | step , { ";" , step } ) ;

block     = ( "rule" | "scene" ) , phrase , { step } , [ map , { step } ] ;
step      = "given" , phrases , [ "=" , values ]
          | "when" , phrases , [ "=" , values ]
          | "wait" , values
          | "then" , phrases , operator , values ;
map       = row , { row } ;
row       = "|" , { character } , "|" ;

phrases   = phrase , { "|" , phrase } ;
values    = value , { "|" , value } ;
operator  = "=" | "!=" | "<" | "<=" | ">" | ">=" | "~" ;
value     = number | "yes" | "no" | "none" | "up" | "right" | "down" | "left" ;
number    = [ "-" ] , digit , { digit } , [ "." , digit , { digit } ] ;
```

Every header, `tune`, key, `shares`, `where`, step and row, and the line that opens a block, is one line. A **phrase** is one or more words: any text without `#`, `|`, or an operator
standing by itself. A **character** is one character but `#` and `|`; in a row it may be a space.

## 3. Well made

A file that follows the grammar is well made when also:

1. each number of a `sign` is from 0 to 1;
2. each character of a map, but the space, is the character of a `key` line above it;
3. each block has at least one `then` or a map;
4. in each block, every list of phrases and every list of values has either one entry or as many as the block has cases (4.2);
5. a shared file has no `shares` of its own.

`node tools/spec.mjs check` asks for more, so that rules stay easy to read and do not overlap:

6. no two rules check the same fact with the same operator after the same steps, `given sharp` being none (4.7);
7. a rule in which another step follows a `then` has at most eight steps.

## 4. Meaning

### 4.1 A game

To a spec, a version of a game is a state that can be started, changed and asked:

| Operation | Gives |
|---|---|
| `start(seed, level)` | the state at the start of a new game against that level of AI (4.7), whose chances follow from the seed |
| `given(state, fact, value)` | the state with the fact made so, or *unknown* |
| `when(state, act, value)` | the state after the player or the game has done something, or *unknown* |
| `wait(state, seconds)` | the state after the game has run on |
| `fact(state, fact)` | a number, or *unknown*. For a matter of chance a version may give the least and the most it can be |
| `place(state, row, column)` | what is at a place of the map: the phrase of a key, or `nothing`. Rows and columns count from 1 at the top left |

Which facts and acts there are is up to the specs: they are the phrases in it. A comment explains one that is not plain.

### 4.2 Cases

A block has as many **cases** as the longest list in it, and one if it has no list. In case *n* a list means its *n*th entry, and a list of one entry means that entry
in every case.

### 4.3 Values

`no` and `none` are 0, `yes` is 1; `up`, `right`, `down` and `left` are 1, 2, 3 and 4. A `given` or `when` without a value has the value 1. Values are in seconds,
steps, cells, points, lives, or shares from 0 to 1; never in pixels, frames or anything else only one version has.

### 4.4 Keeping a block

A game keeps a block when it keeps every case of it with each of three seeds. For one case and one seed, begin with `start(seed, level)` and take the steps in the order they are
written:

| Step | Does |
|---|---|
| `given f = v` | makes the state `given(state, f, v)` |
| `when a = v` | makes the state `when(state, a, v)` |
| `wait v` | makes the state `wait(state, v)` |
| `then f op v` | asks that `fact(state, f) op v` holds; for a least and a most, that it holds for both |
| a map | asks that `place` agrees with it everywhere (4.6) |

The case is kept when nothing asked for fails and nothing is *unknown*. Every block starts from a new game, so their order means nothing.
A game keeps a spec when it keeps all its blocks.

### 4.5 Operators

With `is` the fact and `v` the value, two numbers are the same when they differ by less than 0.001.

| Operator | Holds when |
|---|---|
| `=`, `!=` | they are the same; they are not |
| `<`, `>` | `is` is less, or more, and they are not the same |
| `<=`, `>=` | `is` is less, or more, or they are the same |
| `~` | they differ by at most a tenth of `v`, and 0.001 |

### 4.6 Maps

The first row's first character is row 1, column 1. A key's character stands for its phrase; a space, and every place outside the drawing, is `nothing`. The
map is as wide as its longest row. It is compared with `place` on all its places and on those one step outside, in the state where it stands among the steps: a scene can
show its map and then play on it.

```spec
key @ start
key o cube
key L lamp

scene Lamplight
  given stage = 2
  |       @       |
  |      o o      |
  |     o L o     |
```

A `rule` and a `scene` mean the same. A rule is named by the promise it makes, for the whole game; a scene by the one level, stage or place it describes. Only
rules count as things to learn ([FUN.md](FUN.md)).

### 4.7 Levels of AI

`given chill`, `given sharp` and `given wicked` are the same three facts in every spec: how well the computer's side of the game thinks. A player chooses before the game
starts, so the level is that of `start`, wherever in the case the step stands; a case that names none is at `sharp`.

| Level | Is |
|---|---|
| `chill` | for a first game |
| `sharp` | the game as every other rule describes it |
| `wicked` | really hard, but there to be beaten: a danger still shows itself as long as on the others |

## 5. Shared rules

What several games do alike is written once, in `shared/`. `shares second chance` stands for the blocks of `shared/second-chance.spec`, spaces in the name being hyphens in
the file's, said in this game's words. In each step of the shared file:

- a phrase, or a value, that a `where` line names becomes what stands after its `is`;
- if that is one or more steps, they take the place of the whole step.

```
shares second chance
  where place is level
  where lose the game is given lives = 1; when hit wall
  where full is 3
```

A phrase no `where` names stays as it is.

## 6. Numbers to tune

```
tune mouse stays = 4 | 6 | 8 | 10
```

says that `mouse stays` is a number of the game that may be changed, and which values are worth trying. The value a new game has is not said here but by the rule it
matters to ("The mouse stays six seconds"). A number to tune is neither a fact nor an act; only a `tune` line can name it. A game keeps the line when
the value it has is `~` one of those named, and when it takes each of them, whatever unit the version counts in. Nothing else in the game may change
with it, so a program that plays specs sets the game's variable itself.

So every version is tuned alike. `node tools/spec.mjs tune` plays one with the values that promise most, and says which make it the most fun; the choice
goes into the rule, and from there into every version, whose tests fail until it has it.

## 7. What a player is told

The headers mean nothing for keeping a spec. They tell players who know nothing of the game what matters in it, each by naming a fact
([FUN.md](FUN.md) has what is measured):

| Header | Says |
|---|---|
| `goal score` | what is played for: more is better |
| `toward food share away` | what to come nearer to on the way there, when the next prize is far off: 0 is there, 1 as far as can be |
| `risk lives` | what is lost when it goes wrong: a fall is the loss, and 0 the end. `risk damage rises`: a rise is the loss |
| `over game over` | is not 0 when the game has ended |
| `game Serpent` | the game's name, which is no fact |
| `cute round, big eyes 0.5` | which signs of a cute game it has, and how much of each; without a number, wholly |

## 8. Keeping the format

A program that plays specs on a version of a game:

1. refuses a file that breaks the grammar or 3.1 to 3.4, and names the line;
2. plays every block and `tune` line, and names each one that is not kept, with its line, its case and why;
3. fails on a fact or an act the version does not know, also in `goal`, `toward`, `risk` and `over`. Nothing in a spec goes unchecked;
4. takes at least 64 steps and 32 cases in a block, maps of 64 rows and 127 columns, lines of 500 characters, 8 `where` lines for each `shares`, and 2,000
   lines with everything shared.

A version that means to go its own way in one rule names it in its own tests, with the reason, and says so each time the rules are played.
