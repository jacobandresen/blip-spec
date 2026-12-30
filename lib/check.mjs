// Holds a spec to what FORMAT.md asks of it (3.6, 3.7).

import { of } from './parse.mjs';

/** A rule longer than this, that goes on after its first "then", promises more than one thing. A list of facts may be longer. */
export const MOST_STEPS = 8;
const goesOn = (steps) => steps.some((s, i) => i && steps[i - 1].verb === 'then' && s.verb !== 'then');

/** Two rules that check the same fact after the very same steps: [{ line, other, fact }]. `given sharp` is no step: a case is at sharp anyway. */
export function overlaps(spec) {
  const seen = new Map(), found = [];
  for (const b of spec.blocks) {
    if (b.kind !== 'rule') continue;
    for (let n = 0; n < b.cases; n++) {
      let before = '';
      for (const s of b.steps) {
        const words = of(s.words, n), value = of(s.values, n);
        if (s.verb === 'given' && words === 'sharp') continue;
        if (s.verb !== 'then') { before += `${s.verb} ${words} ${value};`; continue; }
        const key = `${before} ${words} ${s.op}`, was = seen.get(key);
        if (was && was !== b && !found.some((f) => f.line === b.line && f.other === was.line && f.fact === words)) found.push({ line: b.line, other: was.line, fact: words });
        if (!was) seen.set(key, b);
      }
    }
  }
  return found;
}

/** The rules that promise too much at once: [{ line, name, steps }]. */
export const long = (spec) => spec.blocks.filter((b) => b.kind === 'rule' && b.steps.length > MOST_STEPS && goesOn(b.steps))
  .map((b) => ({ line: b.line, name: b.name, steps: b.steps.length }));
