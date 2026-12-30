# The format of a spec

The exact description of a spec: how it is written, when it is well made, what it means, and what a version of a game must do to keep it.
[README.md](README.md) says what specs are for. This text binds every program that reads one; `lib/parse.mjs` is the one here.

A spec is Markdown, so it reads as a manual anywhere Markdown is shown:

```markdown
# Serpent

Steer a snake that grows with every meal round a meadow.

- goal: score
- risk: lives

## Meals

Eating is worth more the quicker it goes on.

### A meal pays ten points for each level

| given level | when | then score |
|------------:|------|-----------:|
|           1 | eat  |         10 |
|           2 | eat  |         20 |
|           7 | eat  |         70 |

### A meal makes the snake one longer

- given length = 4
- when eat
- then length = 5
```

## 1. The files

| File | Has |
|---|---|
| `games/<game>/rules.md` | what the game is, and its rules |
| `games/<game>/levels.md` | its levels, one drawing each, for a game that has some that are drawn |
| `shared/<name>.md` | rules that several games have (5) |

All are UTF-8 and read line by line, and all have the same format. White space at both ends of a line means nothing, but in a drawing.

## 2. The lines

| A line | Is |
|---|---|
| `# Serpent` | the game's name, first in the file |
| `## Meals` | the beginning of a part; it ends the rule before it |
| `### A meal pays ten points` | the beginning of a **rule**, named by what it promises; in `levels.md`, of a level |
| `- given level = 2` | in a rule, a **step** |
| `\| given level \| when \|` | in a rule, its **table**: a case in each row (4.2) |
| `` ``` `` | in a rule, the beginning and the end of its **drawing** (4.6) |
| `- goal: score` | before the first rule, a **heading** that says something of the whole game (6, 7) |
| `- shares: second chance` | outside a rule, that shared rules hold here too, with a `- where` line for each word of its own (5) |
| `\| Sign \| Means \|` | outside a rule, the table of the **signs** in drawings, each sign in backticks |
| any other table outside a rule | words explained, for the reader |
| any other text | for the reader. In a rule it stands before the first step |

Steps, headings and the cells of a table follow this grammar. In EBNF: `{ x }` is any number of times, `[ x ]` at most once. Quoted text stands
for itself. Between two parts stands at least one space.

```ebnf
step      = "given" , phrase , [ "=" , value ]
          | "when" , phrase , [ "=" , value ]
          | "wait" , value
          | "then" , phrase , ( operator , value | "=" , value , "to" , value ) ;

heading   = "goal:" , phrase
          | "toward:" , phrase
          | "risk:" , phrase , [ "rises" ]
          | "over:" , phrase
          | "cute:" , ( "none" | sign , { "," , sign } )
          | "tune" , phrase , ":" , value , "," , value , { "," , value }
          | "shares:" , phrase ;
sign      = ( "round" | "big heads" | "big eyes" | "soft colours" | "gentle" ) , [ number ] ;
where     = "where" , phrase , "is" , ( phrase | value | step , { ";" , step } ) ;

operator  = "=" | "!=" | "<" | "<=" | ">" | ">=" | "~" ;
value     = number | "yes" | "no" | "none" | "up" | "right" | "down" | "left" ;
number    = [ "-" ] , digit , { digit } , [ "." , digit , { digit } ] ;
```

A **phrase** is one or more words: any text without `|` or an operator standing by itself.

## 3. Well made

A spec that is written so is well made when also:

1. each number of a `sign` is from 0 to 1;
2. each character of a drawing, but the space, is in the table of signs of its file;
3. each rule has at least one `then` or a drawing;
4. a rule has at most one table and one drawing, and a table as many cells in every row;
5. a shared file has no `shares` of its own.

`node tools/spec.mjs check` asks for more, so that rules stay easy to read and do not overlap. Outside `levels.md`:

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

Which facts and acts there are is up to the specs: they are the phrases in it. A table of words explains those that are not plain.

### 4.2 Cases

A rule has as many **cases** as its table has rows, and one if it has no table. In a case each cell of its row finishes the step that its column's head
begins, from left to right: under `given level` the cell `2` is `given level = 2`, under `then score` the cell `~ 40` is `then score ~ 40`, and under
`when` the cell `eat` is `when eat`. An empty cell is no step. The steps above the table and below it hold for every case.

### 4.3 Values

`no` and `none` are 0, `yes` is 1; `up`, `right`, `down` and `left` are 1, 2, 3 and 4. A `given` or `when` without a value has the value 1. Values are in seconds,
steps, cells, points, lives, or shares from 0 to 1; never in pixels, frames or anything else only one version has.

### 4.4 Keeping a rule

A game keeps a rule when it keeps every case of it with each of three seeds. For one case and one seed, begin with `start(seed, level)` and take the steps in the
order they are written:

| Step | Does |
|---|---|
| `given f = v` | makes the state `given(state, f, v)` |
| `when a = v` | makes the state `when(state, a, v)` |
| `wait v` | makes the state `wait(state, v)` |
| `then f op v` | asks that `fact(state, f) op v` holds; for a least and a most, that it holds for both |
| `then f = v to w` | asks for `>= v` and `<= w` |
| a drawing | asks that `place` agrees with it everywhere (4.6) |

The case is kept when nothing asked for fails and nothing is *unknown*. Every rule starts from a new game, so their order means nothing.
A game keeps a spec when it keeps all its rules, those of its levels and the shared ones too.

### 4.5 Operators

With `is` the fact and `v` the value, two numbers are the same when they differ by less than 0.001.

| Operator | Holds when |
|---|---|
| `=`, `!=` | they are the same; they are not |
| `<`, `>` | `is` is less, or more, and they are not the same |
| `<=`, `>=` | `is` is less, or more, or they are the same |
| `~` | they differ by at most a tenth of `v`, and 0.001 |

### 4.6 Drawings

The first line's first character is row 1, column 1. A sign stands for its phrase; a space, and every place outside the drawing, is `nothing`. The
drawing is as wide as its longest line. It is compared with `place` on all its places and on those one step outside, in the state where it stands among the steps: a level
can show its drawing and then be played on.

````markdown
| Sign | Means |
|------|-------|
| `@`  | start |
| `o`  | cube  |
| `L`  | lamp  |

### Lamplight

- given stage = 2

```
   @
  o o
 o L o
```
````

A version may build its levels from these files. Only the rules in `rules.md` count as things to learn, and
all of a shared file as one ([FUN.md](FUN.md)).

### 4.7 Levels of AI

`given chill`, `given sharp` and `given wicked` are the same three facts in every spec: how well the computer's side of the game thinks. A player chooses before the game
starts, so the level is that of `start`, wherever in the case the step stands; a case that names none is at `sharp`.

| Level | Is |
|---|---|
| `chill` | for a first game |
| `sharp` | the game as every other rule describes it |
| `wicked` | really hard, but there to be beaten: a danger still shows itself as long as on the others |

## 5. Shared rules

What several games do alike is written once, in `shared/`. `- shares: second chance` stands for the rules of `shared/second-chance.md`, spaces in the name being hyphens in
the file's, said in this game's words. In each step of the shared file:

- a phrase, or a value, that a `where` line names becomes what stands after its `is`;
- if that is one or more steps, they take the place of the whole step.

```markdown
- shares: second chance
  - where place is level
  - where lose the game is given lives = 1; when hit wall
  - where full is 3
```

A phrase no `where` names stays as it is.

## 6. Numbers to tune

`- tune mouse stays: 4, 6, 8, 10` says that `mouse stays` is a number of the game that may be changed, and which values are worth trying. The value a new game has is
not said here but by the rule it matters to ("The mouse stays six seconds"). A number to tune is neither a fact nor an act; only a `tune` line can name it. A game
keeps the line when the value it has is `~` one of those named, and when it takes each of them, whatever unit the version counts in. Nothing else in the game may change
with it, so a program that plays specs sets the game's variable itself.

So every version is tuned alike. `node tools/spec.mjs tune` plays one with the values that promise most, and says which make it the most fun; the choice
goes into the rule, and from there into every version, whose tests fail until it has it.

## 7. What a player is told

The other headings mean nothing for keeping a spec. They tell players who know nothing of the game what matters in it, each by naming a fact
([FUN.md](FUN.md) has what is measured):

| Heading | Says |
|---|---|
| `goal: score` | what is played for: more is better |
| `toward: food share away` | what to come nearer to on the way there, when the next prize is far off: 0 is there, 1 as far as can be |
| `risk: lives` | what is lost when it goes wrong: a fall is the loss, and 0 the end. `risk: damage rises`: a rise is the loss |
| `over: game over` | is not 0 when the game has ended |
| `cute: round, big eyes 0.5` | which signs of a cute game it has, and how much of each; without a number, wholly |

## 8. Keeping the format

A program that plays specs on a version of a game:

1. refuses a file that breaks section 2 or 3.1 to 3.4, and names the line;
2. plays every rule and `tune` line, and names each one that is not kept, with its line, its case and why;
3. fails on a fact or an act the version does not know, also in `goal`, `toward`, `risk` and `over`. Nothing in a spec goes unchecked;
4. takes at least 64 steps in a case and 512 in a rule, 32 cases, drawings of 64 lines and 127 columns, lines of 500 characters, 8 `where` lines for each `shares`, and
   2,000 lines with everything shared.

A version that means to go its own way in one rule names it in its own tests, with the reason, and says so each time the rules are played.
