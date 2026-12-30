// Reads a spec: FORMAT.md is the exact description. Every tool here starts from what parse() returns.

const OPS = ['=', '!=', '<', '<=', '>', '>=', '~'];
const WORDS = { no: 0, none: 0, yes: 1, up: 1, right: 2, down: 3, left: 4 };
/** The signs of a cute game (FUN.md); a game's `cute` line names those it has. */
export const SIGNS = ['round', 'big heads', 'big eyes', 'soft colours', 'gentle'];

function number(word) {
  const value = WORDS[word] ?? (word === '' ? NaN : Number(word));
  if (Number.isNaN(value)) throw new Error(`"${word}" is not a value`);
  return value;
}

/** What one line, or one row's cell with what stands above it, asks for: a step, or the steps that stand for it in the game that shares it. */
function steps(text, where) {
  const [, verb, rest] = /^(given|when|wait|then)\s+(.*)$/.exec(text) ?? [];
  if (!verb) throw new Error(`"${text}" is not a step`);
  const own = (word) => where.get(word) ?? word;
  const op = verb === 'wait' ? '' : rest.split(' ').find((word) => OPS.includes(word)), at = op ? rest.indexOf(` ${op} `) : rest.length;
  if (verb === 'then' && !op) throw new Error('"then" needs a value');
  if (verb !== 'then' && op && op !== '=') throw new Error('only "then" compares');
  if (at < 0) throw new Error('no value');
  const words = verb === 'wait' ? '' : own(rest.slice(0, at).trim());
  if (/^(given|when) /.test(words)) return words.split(';').flatMap((s) => steps(s.trim(), new Map()));
  const [least, most] = (verb === 'wait' ? rest : op ? own(rest.slice(at + op.length + 2).trim()) : '1').split(' to ').map(number);
  if (most !== undefined && (op !== '=' || verb !== 'then')) throw new Error('only "then" with = has a range');
  return [{ verb, words, op: op || '=', value: least, ...(most !== undefined && { most }) }];
}

/** How cute a game is, 0 to 1: the mean of the signs. */
export const cuteness = (spec) => [...spec.cute.values()].reduce((a, b) => a + b, 0) / SIGNS.length;

function cute(said) {
  return new Map((said === 'none' ? [] : said.split(',')).map((one) => {
    const [, sign, much = '1'] = /^\s*(.*?)(?:\s+(\d*\.?\d+))?\s*$/.exec(one);
    if (!SIGNS.includes(sign)) throw new Error(`"${sign}" is not a sign of cute: ${SIGNS.join(', ')}, or none`);
    if (Number(much) > 1) throw new Error('a sign of cute is at most 1');
    return [sign, Number(much)];
  }));
}

/** What a line outside the rules says of the whole game. */
function head(spec, name, said) {
  const number_ = /^tune (.+)$/.exec(name)?.[1];
  if (number_) spec.tune.set(number_, said.split(',').map((v) => number(v.trim())));
  else if (name === 'cute') spec.cute = cute(said);
  else if (name === 'risk') [spec.risk, spec.rises] = [said.replace(/ rises$/, ''), / rises$/.test(said)];
  else if (['goal', 'toward', 'over'].includes(name)) spec[name] = said;
  else if (name === 'shares') spec.shares.push({ name: said, where: new Map() });
  else throw new Error(`"${name}" says nothing of a game`);
}

/**
 * { game, key: Map(character to word), goal, toward, risk, over: a fact, rises: is a rise of the risk the loss, cute: Map(sign to how much, 0 to 1)
 * or null, tune: Map(a number to the values worth trying), shares: [{ name, where }], rules: [{ name, file: 'rules', 'levels' or 'shared/...', at: its line there,
 * part, cases: how many, steps: [{ verb, words, op, value, most, row: only in this case, at }], map: [row] }] }
 *
 * `read(name)` gives the text of another file that belongs to it: 'levels' or 'shared/...'; undefined when there is none.
 */
export function parse(text, read = () => undefined) {
  const spec = { game: '', key: new Map(), goal: null, toward: null, risk: null, rises: false, over: null, cute: null, tune: new Map(), shares: [], rules: [] };
  one(spec, text, 'rules', new Map());
  const levels = read('levels');
  if (levels) one(spec, levels, 'levels', new Map());
  for (const { name, where } of [...spec.shares]) one(spec, read(`shared/${name.replaceAll(' ', '-')}`), `shared/${name.replaceAll(' ', '-')}`, where);
  if (!spec.rules.length) throw new Error('a spec without rules');
  return spec;
}

/** One of a spec's files, added to the spec. */
function one(spec, text, file, where) {
  let rule = null, part = '', above = null, drawing = false;
  const step = (said, at, row) => rule.steps.push(...steps(said, where).map((s) => ({ ...s, row, at })));
  const line = (raw, at) => {
    if (raw.startsWith('```')) {
      if (!drawing && (!rule || rule.map)) throw new Error('a drawing belongs to a rule, and a rule has one');
      if (!drawing) { rule.map = []; rule.steps.push({ verb: 'map', at }); }
      drawing = !drawing;
      return;
    }
    if (drawing) {
      const odd = [...raw].find((c) => c !== ' ' && !spec.key.has(c));
      if (odd) throw new Error(`'${odd}' is not in the key`);
      rule.map.push(raw);
      return;
    }
    const said = raw.trim();
    if (!said.startsWith('|')) above = null;
    if (!said) return;
    const [, hashes, title] = /^(#+)\s+(.*)$/.exec(said) ?? [];
    if (hashes === '#') spec.game ||= title;
    else if (hashes === '##') [part, rule] = [title, null];
    else if (hashes) spec.rules.push(rule = { name: title, file, at, part, cases: 1, steps: [], map: null });
    else if (said.startsWith('|')) cells(said.split('|').slice(1, -1).map((cell) => cell.trim()), at);
    else if (said.startsWith('- ') && rule) step(said.slice(2).trim(), at);
    else if (said.startsWith('- where ')) {
      const [, shared, own] = /^- where (.+?) is (.+)$/.exec(said) ?? [];
      if (!shared || !spec.shares.length) throw new Error('"where" says what a shared word is here');
      spec.shares.at(-1).where.set(shared, own);
    } else if (said.startsWith('- ')) {
      const [, name, rest] = /^- (.+?): (.+)$/.exec(said) ?? [said, said];
      head(spec, name, rest);
    } else if (rule?.steps.length) throw new Error('neither a step nor a table');
  };
  // A table: what every column begins, and then a case, or a sign of the drawings, in each row.
  const cells = (row, at) => {
    if (row.every((cell) => /^:?-+:?$/.test(cell))) return;
    if (!above) {
      above = row;
      if (rule?.tabled) throw new Error('a rule has one table');
      if (rule) [rule.tabled, rule.cases] = [true, 0];
    } else if (rule) {
      if (row.length !== above.length) throw new Error(`${row.length} cells under ${above.length}`);
      row.forEach((cell, i) => {
        if (cell) step(above[i].includes(' ') && !OPS.includes(cell.split(' ')[0]) ? `${above[i]} = ${cell}` : `${above[i]} ${cell}`, at, rule.cases);
      });
      rule.cases++;
    } else if (above[0] === 'Sign') spec.key.set(row[0].replaceAll('`', ''), row[1]);
  };
  text.split('\n').forEach((raw, i) => {
    const at = `${file}.md:${i + 1}`;
    try { line(raw.trimEnd(), at); } catch (e) { throw new Error(`${at}: ${e.message}`, { cause: e }); }
  });
  if (drawing) throw new Error(`${file}.md: a drawing without an end`);
  for (const r of spec.rules) {
    if (!r.map && !r.steps.some((s) => s.verb === 'then')) throw new Error(`${r.at}: "${r.name}" checks nothing`);
    delete r.tabled;
  }
}

/** The steps of a rule's case, in order. */
export const stepsOf = (rule, n) => rule.steps.filter((s) => s.row === undefined || s.row === n);

/** Whether `is <op> value` is so; "~" is within a tenth, and a value with a `most` is a range. */
export function holds(is, op, value, most) {
  const same = Math.abs(is - value) < 1e-3;
  if (most !== undefined) return holds(is, '>=', value) && holds(is, '<=', most);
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
