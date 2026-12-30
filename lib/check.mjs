// Holds a spec to what FORMAT.md asks of it (3.6, 3.7).

import { stepsOf } from './parse.mjs';

/** A rule longer than this, that goes on after its first "then", promises more than one thing. A list of facts may be longer. */
export const MOST_STEPS = 8;
const goesOn = (steps) => steps.some((s, i) => i && steps[i - 1].verb === 'then' && s.verb !== 'then');

/** Two rules that check the same fact after the very same steps: [{ at, other, fact }]. `given sharp` is no step: a case is at sharp anyway. */
export function overlaps(spec) {
  const seen = new Map(), found = [];
  for (const rule of spec.rules) {
    if (rule.file === 'levels') continue;
    for (let n = 0; n < rule.cases; n++) {
      let before = '';
      for (const { verb, words, op, value } of stepsOf(rule, n)) {
        if (verb === 'given' && words === 'sharp') continue;
        if (verb !== 'then') { before += `${verb} ${words} ${value};`; continue; }
        const key = `${before} ${words} ${op}`, was = seen.get(key);
        if (was && was !== rule && !found.some((f) => f.at === rule.at && f.other === was.at && f.fact === words)) found.push({ at: rule.at, other: was.at, fact: words });
        if (!was) seen.set(key, rule);
      }
    }
  }
  return found;
}

/** The rules that promise too much at once: [{ at, name, steps }]. */
export const long = (spec) => spec.rules.filter((r) => r.file !== 'levels').map((r) => ({ at: r.at, name: r.name, said: stepsOf(r, 0) }))
  .filter(({ said }) => said.length > MOST_STEPS && goesOn(said)).map(({ said, ...rule }) => ({ ...rule, steps: said.length }));
