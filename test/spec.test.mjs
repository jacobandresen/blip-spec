import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { long, overlaps } from '../lib/check.mjs';
import { GAMES, read } from '../lib/files.mjs';
import { correlation, load, measure } from '../lib/measure.mjs';
import { cuteness, holds, parse, stepsOf } from '../lib/parse.mjs';
import { play } from '../lib/players.mjs';

const FENCE = '`'.repeat(3);

for (const game of GAMES) test(`${game} is well made`, () => {
  const spec = read(game);
  assert.deepEqual([overlaps(spec), long(spec)], [[], []]);
  assert.ok(spec.goal && spec.risk, 'says what is played for and what is lost');
  assert.notEqual(spec.cute, null, 'says how cute it is');
});

test('the examples in the documents are well made', () => {
  const examples = ['README.md', 'FORMAT.md'].flatMap((file) => [...readFileSync(new URL(`../${file}`, import.meta.url), 'utf8').matchAll(/^(`{3,})markdown\n([^]*?)^\1$/gm)].map((m) => m[2]));
  assert.equal(examples.length, 4);
  const shares = parse(examples.pop(), (name) => name === 'levels' ? undefined : '### A\n- then place = full').rules;
  assert.deepEqual([shares[0].steps[0].words, shares[0].steps[0].value], ['level', 3]);
  for (const example of examples) assert.ok(parse(example).rules.length, example);
});

test('a row is a case, read from left to right between the steps above the table and below it', () => {
  const [rule] = parse('### R\n- given a = 1\n\n| when | given b | wait | then c |\n|--|--|--:|--|\n| eat | 2 | | ~ 3 |\n| go = 4 | no | 0.5 | 1 to 2 |\n\n- then d = up').rules;
  const said = (n) => stepsOf(rule, n).map((s) => `${s.verb} ${s.words} ${s.op} ${s.value}${s.most ? ` to ${s.most}` : ''}`);
  assert.equal(rule.cases, 2);
  assert.deepEqual(said(0), ['given a = 1', 'when eat = 1', 'given b = 2', 'then c ~ 3', 'then d = 1']);
  assert.deepEqual(said(1), ['given a = 1', 'when go = 4', 'given b = 0', 'wait  = 0.5', 'then c = 1 to 2', 'then d = 1']);
});

test('levels have a file of their own, with drawings of signs, and are not there to be learnt', () => {
  const level = `| Sign | Means |\n|--|--|\n| \`o\` | cube |\n\n### First\n- given stage = 1\n\n${FENCE}\n o\n\no o\n${FENCE}\n`;
  const spec = parse('# Hop\n### R\n- then a = 1', (name) => name === 'levels' ? level : undefined);
  assert.deepEqual([spec.game, spec.key.get('o'), spec.rules[1].map, spec.rules[1].at, load(spec)], ['Hop', 'cube', [' o', '', 'o o'], 'levels.md:5', 1]);
});

test('a comparison holds as FORMAT.md says', () => {
  const so = (is, op, value) => assert.ok(holds(is, op, value), `${is} ${op} ${value}`), not = (is, op, value) => assert.ok(!holds(is, op, value), `${is} ${op} ${value}`);
  so(1.0005, '=', 1); not(1.002, '=', 1); so(1.002, '!=', 1);
  not(0.9995, '<', 1); so(0.9, '<', 1); so(1.0005, '<=', 1); not(1.002, '<=', 1);
  not(1.0005, '>', 1); so(1.1, '>', 1); so(0.9995, '>=', 1); not(0.998, '>=', 1);
  assert.deepEqual([1, 2, 3.0005, 0.9, 3.1].map((is) => holds(is, '=', 1, 3)), [true, true, true, false, false]);
  so(11, '~', 10); so(-9, '~', -10); not(11.1, '~', 10); so(0.001, '~', 0);
});

test('a mistake is named with its line', () => {
  const drawing = `${FENCE}\nx\n${FENCE}`;
  for (const [bad, why] of [['### R\n- when jump', /checks nothing/], ['### R\n- then a > ', /rules.md:2.*value/], ['### R\n- jump', /rules.md:2.*not a step/],
    [`### R\n${drawing}`, /rules.md:3.*'x' is not in the key/], [drawing, /rules.md:1.*belongs to a rule/], [`### R\n- then a = 1\n${FENCE}`, /without an end/],
    ['### R\n| given a | then b |\n|--|--|\n| 1 |', /rules.md:4.*1 cells under 2/], ['### R\n| then b |\n|--|\n| 1 |\n\n| then b |', /rules.md:6.*one table/],
    ['# nothing', /without rules/], ['### R\n- when a < 2\n- then b = 1', /rules.md:2.*only "then" compares/], ['### R\n- then a = 1\nmore', /rules.md:3.*neither/],
    ['### R\n- given a = 1 to 2\n- then b = 1', /rules.md:2.*range/], ['- wait 2', /rules.md:1.*says nothing/], ['- cute: round 2', /at most 1/]]) {
    assert.throws(() => parse(bad), why, bad);
  }
});

test('two rules that check the same after the same steps overlap; other steps, or another fact, do not', () => {
  const two = (a, b) => overlaps(parse(`### A\n- when eat\n- then ${a}\n### B\n- when eat\n- then ${b}`)).length;
  assert.equal(two('score = 10', 'score = 10'), 1);
  assert.equal(two('score = 10', 'length = 5'), 0);
  assert.equal(overlaps(parse('### A\n- when eat\n- then score = 10\n### B\n- when eat = 2\n- then score = 30')).length, 0);
  const levels = (which) => overlaps(parse(`### A\n- when eat\n- then score = 10\n### B\n| given |\n|--|\n| ${which.join(' |\n| ')} |\n\n- when eat\n- then score = 10`)).length;
  assert.deepEqual([levels(['chill', 'sharp']), levels(['chill', 'wicked'])], [1, 0], 'a case that names no level is at sharp');
});

test('a shared rule is played in the words of the game that shares it', () => {
  const shared = '### Over\n- given place = 3\n- when lose\n- then lives = full\n- then score = 0';
  const spec = parse('- shares: the end\n  - where place is wave\n  - where lose is given lives = 1; when hit wall\n  - where full is 5\n\n### Own\n- then a = 1',
    (name) => name === 'shared/the-end' ? shared : undefined);
  assert.deepEqual(spec.rules[1].steps.map((s) => `${s.verb} ${s.words} ${s.value}`), ['given wave 3', 'given lives 1', 'when hit wall 1', 'then lives 5', 'then score 0']);
  assert.equal(spec.rules.length, 2);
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
  const spec = parse('### A\n- then a = 1\n### B\n- then b = 1'), of = (lethal) => measure(spec, game(lethal), { seeds: [1, 2], secs: 60 });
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
  const cute = (line) => cuteness(parse(`- cute: ${line}\n### R\n- then a = 1`));
  assert.deepEqual([cute('none'), cute('round, big eyes 0.5'), cute('round, big heads, big eyes, soft colours, gentle')], [0, 0.3, 1]);
  assert.throws(() => parse('- cute: fluffy'), /not a sign/);
});
