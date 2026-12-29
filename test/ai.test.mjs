import assert from 'node:assert/strict';
import { test } from 'node:test';
import { planner, tuner } from '../lib/ai/index.mjs';

/** Up a stair of nine steps, where a wrong foot (0) falls back to the bottom; 1 and 2 have to take turns. */
const climb = (stair, foot) => (foot === 1 + stair % 2 ? Math.min(9, stair + 1) : foot ? stair : 0);

test('a planner climbs a stair it knows nothing about, and says that the move matters', () => {
  const player = planner({ moves: 3, length: 10, tries: 40, seed: 4 });
  let stair = 0;
  for (let i = 0; i < 25; i++) {
    stair = climb(stair, player.next((plan) => plan.reduce(climb, stair) / 9));
    assert.ok(player.most >= player.least && player.most <= 1);
  }
  assert.equal(stair, 9);
  assert.equal(player.most, 1);
  assert.ok(player.least < 1);
});

test('two players do not disturb each other, and the same seed plays the same', () => {
  const [a, b, c] = [7, 7, 8].map((seed) => planner({ moves: 5, length: 6, tries: 20, seed }));
  const worth = (plan) => plan.reduce((sum, move, i) => sum + (move === i % 5 ? 1 : 0), 0);
  const moves = (p) => Array.from({ length: 12 }, () => p.next(worth));
  const first = moves(a);
  moves(c);
  assert.deepEqual(moves(b), first);
});

test('a tuner finds the numbers that go well together, also when the first ones went well', () => {
  const search = tuner({ sizes: [5, 4, 3], seed: 7 });
  for (let i = 0; i < 80; i++) { const [a, b, c] = search.now; search.learn((a === 3 && b === 2 ? 0.3 : 0) + c * 0.1 + 0.5); }
  assert.deepEqual(search.best(), [3, 2, 2]);
  assert.throws(() => tuner({ sizes: [200, 200], seed: 1 }), /too much/);
});
