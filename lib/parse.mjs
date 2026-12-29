// Reads a spec: FORMAT.md is the exact description. Every tool here starts from what parse() returns.

const OPS = ['=', '!=', '<', '<=', '>', '>=', '~'];
const WORDS = { no: 0, none: 0, yes: 1, up: 1, right: 2, down: 3, left: 4 };
/** The kinds of block, both played on every version. */
const BLOCKS = ['rule', 'scene'];
/** The signs of a cute game (FUN.md); a game's `cute` line names those it has. */
export const SIGNS = ['round', 'big heads', 'big eyes', 'soft colours', 'gentle'];
const number = (word) => {
  const value = WORDS[word] ?? (word === '' ? NaN : Number(word));
  if (Number.isNaN(value)) throw new Error(`"${word}" is not a value`);
  return value;
};
const cases = (text) => text.split('|').map((part) => part.trim());

function step(verb, rest) {
  if (verb === 'wait') return { verb, words: [''], op: '=', values: cases(rest).map(number) };
  const op = rest.split(' ').find((word) => OPS.includes(word));
  if (!op && verb === 'then') throw new Error('"then" needs a value');
  if (op && op !== '=' && verb !== 'then') throw new Error('only "then" compares');
  const at = op ? rest.indexOf(` ${op} `) : rest.length;
  if (at < 0) throw new Error('no value');
  return { verb, words: cases(rest.slice(0, at)), op: op ?? '=', values: op ? cases(rest.slice(at + op.length + 2)).map(number) : [1] };
}

/** How cute a game is, 0 to 1: the mean of the signs. */
export const cuteness = (spec) => [...spec.cute.values()].reduce((a, b) => a + b, 0) / SIGNS.length;

/** A shared file's lines in a game's own words: `where` says what each shared word is there, a word or some steps. */
function reword(text, where) {
  return text.split('\n').flatMap((line) => {
    const [, verb, words, op = '', value = ''] = /^\s*(given|when|then)\s+(.*?)(?:\s(=|!=|<=?|>=?|~)\s(.*?))?\s*$/.exec(line.split('#')[0]) ?? [];
    if (!verb) return [line];
    const own = where.get(words) ?? words, values = value.split('|').map((v) => where.get(v.trim()) ?? v.trim()).join(' | ');
    if (/^(given|when) /.test(own)) return own.split(';');
    return [`${verb} ${own}${op && ` ${op} ${values}`}`];
  });
}

/** The spec with the rules of the shared files it names in place of its "shares" lines; `read(name)` gives a shared file's text. */
export function share(text, read) {
  const lines = text.split('\n'), out = [];
  for (let i = 0; i < lines.length; i++) {
    const name = /^shares\s+([^#]*?)\s*(#.*)?$/.exec(lines[i])?.[1];
    if (!name) { out.push(lines[i]); continue; }
    const where = new Map();
    for (let m; (m = /^\s+where\s+(.+?)\s+is\s+([^#]*?)\s*(#.*)?$/.exec(lines[i + 1] ?? '')); i++) where.set(m[1], m[2]);
    out.push(...reword(read(name.replaceAll(' ', '-')), where).filter((line) => !/^# -{2,}/.test(line)));
  }
  return out.join('\n');
}

/** { game, key: Map(character to word), goal, toward, risk, over: a fact, rises: is a rise of the risk the loss, cute: Map(sign to how much, 0 to 1) or null, tune: Map(a number to the values worth trying), shares: [name], blocks: [{ kind, name, line, steps, map, part }], parts: [name] } */
export function parse(text) {
  const spec = { game: '', key: new Map(), goal: null, toward: null, risk: null, rises: false, over: null, cute: null, tune: new Map(), shares: [], blocks: [], parts: [] };
  let block = null;
  text.split('\n').forEach((raw, i) => {
    const line = i + 1;
    const fail = (why) => { throw new Error(`line ${line}: ${why}`); };
    const part = /^# -{2,}\s*(.+?)\s*$/.exec(raw);
    if (part) spec.parts.push({ name: part[1], line });
    if (raw.trim().startsWith('|')) {
      const row = raw.trim().slice(1);
      if (!block) fail('a map before the first scene');
      if (!row.includes('|')) fail("a map's row ends with |");
      if (block.map.length && block.steps.at(-1).verb !== 'map') fail('a scene has one map');
      const places = row.slice(0, row.indexOf('|'));
      const odd = [...places].find((c) => c !== ' ' && !spec.key.has(c));
      if (odd) fail(`'${odd}' is not in the key`);
      if (!block.map.length) block.steps.push({ verb: 'map', words: [''], op: '=', values: [0], line });
      block.map.push(places);
      return;
    }
    const code = raw.split('#')[0].trim();
    if (!code) return;
    const [, verb, rest] = /^(\S+)\s*(.*)$/.exec(code);
    try {
      if (['game', 'goal', 'toward', 'over'].includes(verb)) spec[verb] = rest;
      else if (verb === 'risk') [spec.risk, spec.rises] = [rest.replace(/ rises$/, ''), / rises$/.test(rest)];
      else if (verb === 'cute') {
        spec.cute = new Map();
        for (const said of rest === 'none' ? [] : rest.split(',')) {
          const [, sign, much = '1'] = /^\s*(.*?)(?:\s+(\d*\.?\d+))?\s*$/.exec(said);
          if (!SIGNS.includes(sign)) fail(`"${sign}" is not a sign of cute: ${SIGNS.join(', ')}, or none`);
          if (Number(much) > 1) fail('a sign of cute is at most 1');
          spec.cute.set(sign, Number(much));
        }
      }
      else if (verb === 'tune') {
        const { words: [number], values } = step('given', rest);
        if (values.length < 2) fail('nothing to choose from');
        spec.tune.set(number, values);
        block = null;
      }
      else if (verb === 'shares') spec.shares.push(rest);
      else if (verb === 'where') { if (!spec.shares.length) fail('"where" belongs to a "shares" line'); }
      else if (verb === 'key') {
        if (!/^\S \s*\S/.test(rest)) fail('a key is a character and what it means');
        spec.key.set(rest[0], rest.slice(1).trim());
      } else if (BLOCKS.includes(verb)) spec.blocks.push(block = { kind: verb, name: rest, line, steps: [], map: [], part: spec.parts.at(-1)?.name });
      else if (['given', 'when', 'wait', 'then'].includes(verb)) {
        if (!block) fail('a step outside a rule');
        block.steps.push({ ...step(verb, rest), line });
      } else fail(`"${verb}" is not a step`);
    } catch (e) { if (/^line \d/.test(e.message)) throw e; fail(e.message); }
  });
  for (const b of spec.blocks) {
    const n = b.cases = Math.max(1, ...b.steps.flatMap((s) => [s.words.length, s.values.length]));
    if (!b.map.length && !b.steps.some((s) => s.verb === 'then')) throw new Error(`line ${b.line}: "${b.name}" checks nothing`);
    const odd = b.steps.find((s) => [s.words.length, s.values.length].some((l) => l !== 1 && l !== n));
    if (odd) throw new Error(`line ${odd.line}: not one for each of the ${n} cases`);
  }
  if (!spec.blocks.length) throw new Error('a spec without rules');
  return spec;
}

/** What `all` holds for a case. */
export const of = (all, n) => all[Math.min(n, all.length - 1)];

/** Whether `is <op> value` is so; "~" is within a tenth. */
export function holds(is, op, value) {
  const same = Math.abs(is - value) < 1e-3;
  switch (op) {
    case '=': return same;
    case '!=': return !same;
    case '<': return is < value && !same;
    case '<=': return is < value || same;
    case '>': return is > value && !same;
    case '>=': return is > value || same;
    default: return Math.abs(is - value) <= Math.abs(value) * 0.1 + 1e-3;
  }
}
