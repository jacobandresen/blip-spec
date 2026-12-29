// The planner and the tuner of blip-ai (https://github.com/jacobandresen/blip-ai, in C) for Node and the browser. code.mjs is made from its
// checkout beside this one by `npm run ai` (clang).
import code from './code.mjs';

const module = new WebAssembly.Module(Uint8Array.from(atob(code), (c) => c.charCodeAt(0)));

/**
 * A player for a game it knows nothing about: `next(worth)` gives its next move, 0 to `moves` - 1, where `worth(plan)` plays an
 * array of moves on a copy of the game and says how good that is. Afterwards `most` and `least` are the worth of the best and the
 * worst plan tried. blip-ai's src/ai.h has the rest.
 */
export function planner({ moves, length, tries, seed }) {
  let worth;
  const { exports } = new WebAssembly.Instance(module, { env: {
    // Whole numbers inside; thousandths keep small differences.
    worth: (at, n) => Math.max(-2e9, Math.min(2e9, Math.round(worth([...new Uint8Array(exports.memory.buffer, at, n)]) * 1000))),
  } });
  const plan = new DataView(exports.memory.buffer, exports.js_plan.value);
  plan.setUint8(0, moves);
  plan.setUint8(1, length);
  plan.setUint16(2, tries, true);
  plan.setUint16(4, seed % 65535 + 1, true);
  return {
    next(how) { worth = how; return exports.js_next(); },
    get most() { return plan.getInt32(24, true) / 1000; },
    get least() { return plan.getInt32(28, true) / 1000; },
  };
}

/**
 * Finds good numbers for a game: `now` says which of its values each number has in the next game (`sizes`: how many there are), and
 * `learn(score)`, 0 to 1, how that game went. `best()` is the best by all that is known.
 */
export function tuner({ sizes, seed }) {
  const { exports } = new WebAssembly.Instance(module, { env: { worth: () => 0 } });
  const at = exports.js_tune.value, tune = new DataView(exports.memory.buffer, at), now = new Uint8Array(exports.memory.buffer, at + 12, sizes.length);
  const places = sizes.reduce((sum, a, i) => sum + a * sizes.slice(i + 1).reduce((all, b) => all + b, 1), 0);
  if (sizes.length > 8 || places > 2048) throw new Error('too much to tune at once');
  [sizes.length, ...sizes].forEach((n, i) => tune.setUint8(i, n));
  tune.setUint8(9, CURIOUS);
  tune.setUint16(10, seed % 65535 + 1, true);
  exports.js_clear();
  return {
    get now() { return [...now]; },
    learn(score) { exports.js_learn(Math.round(Math.max(0, Math.min(1, score)) * 255)); },
    best() { exports.js_best(); return [...now]; },
  };
}

/** What trying something new is worth, of 255. */
const CURIOUS = 80;
