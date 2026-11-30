// The work's codes in running text (D4, C12, E5, L3), split out as links to their glossary entries
// (lib/glossary.ts). Pure, with no imports, so the tests run it directly.

interface Node {
  type: string;
  value?: string;
  children?: Node[];
  data?: { hName?: string; hProperties?: Record<string, string> };
}

/** A code's entry in the glossary, as lib/glossary.ts reads it (kept here as a shape, so this stays pure). */
export interface TermEntry {
  kind: string;
  name: string;
  href: string;
}

// A code standing alone: not inside a word, a path or an anchor, and not an attack id like C3.8 or
// an assumption like A1.8, nor C* (the effective compute).
const CODE = /(?<![\w./#*])([DCEL]\d{1,2})(?![\w*]|\.\d)/g;

/** Text split at each code the glossary knows, the codes as links to their entries. */
export function splitTerms(value: string, terms: Map<string, TermEntry>): Node[] {
  const out: Node[] = [];
  let at = 0;
  for (const m of value.matchAll(CODE)) {
    const code = m[1] as string;
    const t = terms.get(code);
    if (!t) continue;
    const i = m.index ?? 0;
    if (i > at) out.push({ type: "text", value: value.slice(at, i) });
    out.push({
      type: "term",
      data: {
        hName: "a",
        hProperties: { href: t.href, className: "term", dataTerm: t.name, dataKind: t.kind },
      },
      children: [{ type: "text", value: code }],
    });
    at = i + code.length;
  }
  if (out.length === 0) return [{ type: "text", value }];
  if (at < value.length) out.push({ type: "text", value: value.slice(at) });
  return out;
}

/** A glossary entry with its code, as /glossary.json serves it to the site search. */
export interface CodedTerm extends TermEntry {
  code: string;
}

const KIND_ORDER = [
  "Definition",
  "Claim",
  "Experiment",
  "Limit or verification level",
  "Verification level",
];
const plain = (s: string) =>
  s
    .toLowerCase()
    .replace(/[-\s]+/g, " ")
    .trim();

/**
 * The entries a search names: its code exactly ("d3"), or, from three letters, a run of an entry's
 * name ("breakout time", "loop-gain"), definitions first, then claims, experiments and levels, and
 * within a kind names that start with the query first.
 */
export function matchTerms(query: string, entries: CodedTerm[], max = 4): CodedTerm[] {
  const q = plain(query);
  if (!q) return [];
  const exact = entries.filter((e) => e.code.toLowerCase() === q);
  if (exact.length > 0) return exact;
  if (q.length < 3) return [];
  const rank = (e: CodedTerm) =>
    KIND_ORDER.indexOf(e.kind) * 2 + (plain(e.name).startsWith(q) ? 0 : 1);
  return entries
    .filter((e) => plain(e.name).includes(q))
    .sort((a, b) => rank(a) - rank(b))
    .slice(0, max);
}
