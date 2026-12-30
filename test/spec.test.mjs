import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { test } from 'node:test';
import { long, overlaps } from '../lib/check.mjs';
import { correlation, load, measure } from '../lib/measure.mjs';
import { cuteness, holds, parse, share } from '../lib/parse.mjs';
import { play } from '../lib/players.mjs';

const root = new URL('../', import.meta.url);
const files = readdirSync(root).filter((f) => f.endsWith('.spec'));
const text = (file) => readFileSync(new URL(file, root), 'utf8');
const whole = (file) => share(text(file), (name) => text(`shared/${name}.spec`));

for (const file of files) test(`${file} is well made`, () => {
  const spec = parse(whole(file));
  assert.deepEqual([overlaps(spec), long(spec)], [[], []]);
  assert.ok(spec.goal && spec.risk, 'says what is played for and what is lost');
  assert.notEqual(spec.cute, null, 'says how cute it is');
});

test('the examples in the documents are well made', () => {
  const examples = ['README.md', 'FORMAT.md'].flatMap((file) => [...text(file).matchAll(/```spec\n([^]*?)```/g)].map((m) => m[1]));
  assert.equal(examples.length, 3);
  for (const example of examples) assert.ok(parse(example).blocks.length, example);
});

test('a comparison holds as FORMAT.md says', () => {
  const so = (is, op, value) => assert.ok(holds(is, op, value), `${is} ${op} ${value}`), not = (is, op, value) => assert.ok(!holds(is, op, value), `${is} ${op} ${value}`);
  so(1.0005, '=', 1); not(1.002, '=', 1); so(1.002, '!=', 1);
  not(0.9995, '<', 1); so(0.9, '<', 1); so(1.0005, '<=', 1); not(1.002, '<=', 1);
  not(1.0005, '>', 1); so(1.1, '>', 1); so(0.9995, '>=', 1); not(0.998, '>=', 1);
  so(11, '~', 10); so(-9, '~', -10); not(11.1, '~', 10); so(0.001, '~', 0);
});

test('a mistake is named with its line', () => {
  for (const [bad, why] of [['rule R\n  when jump', /checks nothing/], ['rule R\n  then a > ', /line 2.*value/], ['jump', /line 1.*not a step/],
    ['scene S\n  |x|', /'x' is not in the key/],
    ['rule R\n  given a = 1 | 2\n  then b = 1 | 2 | 3', /not one for each of the 3 cases/], ['# nothing', /without rules/],
    ['rule R\n  when a < 2\n  then b = 1', /line 2.*only "then" compares/], ['wait 2', /line 1.*outside a rule/], ['cute round 2', /at most 1/],
    ['key o cube\nscene S\n  |o', /line 3.*ends with/], ['key o cube\nscene S\n  |o|\n  wait 1\n  |o|', /line 5.*one map/]]) {
    assert.throws(() => parse(bad), why, bad);
  }
});

test('two rules that check the same after the same steps overlap; other steps, or another fact, do not', () => {
  const two = (a, b) => overlaps(parse(`rule A\n  when eat\n  then ${a}\nrule B\n  when eat\n  then ${b}`)).length;
  assert.equal(two('score = 10', 'score = 10'), 1);
  assert.equal(two('score = 10', 'length = 5'), 0);
  assert.equal(overlaps(parse('rule A\n  when eat\n  then score = 10\nrule B\n  when eat = 2\n  then score = 30')).length, 0);
  const levels = (which) => overlaps(parse(`rule A\n  when eat\n  then score = 10\nrule B\n  given ${which}\n  when eat\n  then score = 10`)).length;
  assert.deepEqual([levels('chill | sharp'), levels('chill | wicked')], [1, 0], 'a case that names no level is at sharp');
});

test('a shared rule is played in the words of the game that shares it', () => {
  const shared = 'rule Over\n  given place = 3\n  when lose\n  then lives = full\n  then score = 0';
  const spec = parse(share('shares the end\n  where place is wave\n  where lose is given lives = 1; when hit wall # hard\n  where full is 5\nrule Own\n  then a = 1',
    (name) => { assert.equal(name, 'the-end'); return shared; }));
  assert.deepEqual(spec.blocks[0].steps.map((s) => `${s.verb} ${s.words} ${s.values}`), ['given wave 3', 'given lives 1', 'when hit wall 1', 'then lives 5', 'then score 0']);
  assert.equal(spec.blocks.length, 2);
});

/** Stands in for a game: what one move makes of a state. Only the first move presses no button. */
const stand = (moves, go) => ({ moves, free: 1, step: 1, danger: true, start: () => ({ score: 0, lost: 0, over: false, away: 0 }),
  run: (s, held) => held.reduce((now, move) => ({ ...now, ...go(now, move) }), s) });

test('a player presses nothing for nothing', () => {
  const pressed = [], game = stand([0, 1, 2], () => ({})), run = game.run;
  play({ ...game, run: (s, held, how) => { if (how.keep) pressed.push(...held); return run(s, held); } }, 'good', 1, 30);
  assert.ok(pressed.filter(Boolean).length <= 3, `${pressed}`);
});

test('playing better than luck is skill, a life lost now and then is fair, and more rules are less simple', () => {
  // A move is worth its number, and the last one costs a life.
  const game = (lethal) => stand([0, 1, 2, 3], (s, move) => ({ score: s.score + move, lost: s.lost + (move === lethal) }));
  const spec = parse('rule A\n  then a = 1\nrule B\n  then b = 1'), of = (lethal) => measure(spec, game(lethal), { seeds: [1, 2], secs: 60 });
  const safe = of(9), deadly = of(3);
  assert.ok(safe.scores.good > safe.scores.random && safe.skill > 0);
  assert.deepEqual([safe.difficulty, load(spec), safe.simple], [0.5, 2, 0.98]);
  assert.ok(deadly.scores.good < safe.scores.good, 'a life is worth more than the points');
  assert.deepEqual(of(9), safe, 'the same seeds, the same measures');
});

test('lists that rise together correlate 1, opposite ones -1, whatever their scale', () => {
  assert.equal(correlation([1, 2, 3], [10, 20, 900]), 1);
  assert.equal(correlation([1, 2, 3], [5, 4, -7]), -1);
});

test('cute is the mean of its signs', () => {
  const cute = (line) => cuteness(parse(`cute ${line}\nrule R\n  then a = 1`));
  assert.deepEqual([cute('none'), cute('round, big eyes 0.5'), cute('round, big heads, big eyes, soft colours, gentle')], [0, 0.3, 1]);
  assert.throws(() => parse('cute fluffy\nrule R\n  then a = 1'), /not a sign/);
});
