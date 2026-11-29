// The research as a reader meets it: which part each file belongs to, the order to read them in,
// where each sits ("Part I, 2 of 7"), and one sentence on what it gives a reader. The files' own
// openings talk to their authors ("This file states..."), so the index and the pager use these.
// They name no number: a count or value here would be typed by hand.
import type { Doc } from "./docs";

export interface Group {
  id: string;
  /** A short name for crumbs, such as "Part I". */
  short: string;
  title: string;
  gloss: string;
  files: RegExp;
}

export const GROUPS: Group[] = [
  {
    id: "part-i",
    short: "Part I",
    title: "Part I: what superintelligence is and how it forms",
    gloss:
      "The definitions, then the mechanisms that form superintelligence from five perspectives, each defined and measured, and the pathways ranked on that evidence.",
    files: /^research\/(01-|01\d-|02-)/,
  },
  {
    id: "part-ii",
    short: "Part II",
    title: "Part II: the protocol",
    gloss:
      "Derived from the mechanisms: each limit, the channel that verifies it, what that channel cannot see and what it costs useful AI.",
    files: /^research\/06-/,
  },
  {
    id: "part-iii",
    short: "Part III",
    title: "Part III: what holds",
    gloss:
      "What is new and what is prior work, the claims with their tests, the proofs, and the record of every claim at every level.",
    files: /^research\/0[3457]-/,
  },
  {
    id: "before",
    short: "Before the survey",
    title: "Before the survey",
    gloss: "The memo the work started from: candidates, not findings.",
    files: /^research\/00-/,
  },
];

/** Reading order within a part: Part I runs definitions, the five perspectives, then pathways. */
const ORDER = [
  "01-anatomy",
  "011-physical",
  "012-computational",
  "013-dynamical",
  "014-cognitive",
  "015-organisational",
  "02-pathways",
  "06-protocol",
  "03-novelty",
  "04-claims",
  "05-formal",
  "07-verification",
  "00-memo",
];

const SUMMARY: Record<string, string> = {
  "00-memo":
    "Where the work began: candidate definitions, a first ranking of pathways and the protocol's shape, written before anything was tested.",
  "01-anatomy":
    "Operational definitions of superintelligence, of breakout time and of the line between useful AI and weapons-grade, with how each would be measured.",
  "011-physical":
    "What superintelligence would take in chips, energy, memory and bandwidth, the footprint a large run leaves, and the floor below which it cannot hide.",
  "012-computational":
    "How compute becomes capability: scaling, algorithmic progress, the exchange between training and inference, data limits, and how a cap on compute leaks.",
  "013-dynamical":
    "The feedback loops by which AI could improve itself, how their gains would be measured, and why loops that are each subcritical can run away together.",
  "014-cognitive":
    "What a superintelligent system would be able to do, judged against human organisations at matched time and budget, and how hidden capability is drawn out.",
  "015-organisational":
    "Who supplies the inputs: the chip supply chain and its chokepoints, capital, talent and races, and how secret weapons programmes were run and found.",
  "02-pathways":
    "The routes to superintelligence, ranked by how far each moves the line and how hard it is to see, with the evidence that would settle each.",
  "06-protocol":
    "The protocol derived from Part I: a limit for each pathway, the channel that verifies it, the parties it trusts, and where it fails.",
  "03-novelty":
    "Which ideas are new, which extend prior work and which are prior work, with the closest prior work and the searches tried.",
  "04-claims":
    "What this work may contribute, each claim stated so it could be shown false, with its tests and what they found.",
  "05-formal":
    "Formal statements and proofs for every claim that admits one, each numerical statement checked by a script anyone can rerun.",
  "07-verification":
    "Where every claim stands at every level, from the prior-art search to a fresh reviewer, and how each attack on it was resolved.",
};

const stem = (file: string) => (file.split("/").pop() ?? file).replace(/\.md$/, "");

/** A research file's title without the "Part I, 2:" its own heading carries. */
export const shortTitle = (title: string) => title.replace(/^Part [IVX]+(?:, \d+)?:\s*/, "");

export function groupOf(file: string): Group | undefined {
  return GROUPS.find((g) => g.files.test(file));
}

/** The research files in reading order. */
export function inOrder(docs: Doc[]): Doc[] {
  const rank = (d: Doc) => {
    const i = ORDER.indexOf(stem(d.file));
    return i < 0 ? ORDER.length : i;
  };
  return [...docs].sort((a, b) => rank(a) - rank(b) || a.file.localeCompare(b.file));
}

/** Where a file sits: "Part I, 2 of 7", or just its part when the part has one file. */
export function where(doc: Doc, docs: Doc[]): string {
  const g = groupOf(doc.file);
  if (!g) return "";
  const members = inOrder(docs).filter((d) => g.files.test(d.file));
  if (members.length < 2) return g.short;
  return `${g.short}, ${members.indexOf(doc) + 1} of ${members.length}`;
}

/** One sentence for a reader: ours for a research file, the report's kind for a level's report. */
export function summary(doc: Doc): string {
  const own = SUMMARY[stem(doc.file)];
  if (own) return own;
  const s = stem(doc.file);
  if (/^l1-prior-art/.test(s))
    return "Level 1: an independent search for prior work on these claims, by a helper who proposed none of them.";
  if (/^l1-searches/.test(s))
    return "Level 1 again: the prior-art searches the first round left unrun, by a helper who proposed none of the ideas.";
  if (/^l4-/.test(s))
    return "Level 4: a red team whose only job was to break each claim and the protocol built on them.";
  if (/^l6-/.test(s))
    return "Level 6: a referee who had seen none of the work reads the paper, checks it against the repository, and reports.";
  if (/^c12-blind-grade/.test(s))
    return "An independent grader, blind to the work's own order, grades every pathway on the ranking's two criteria.";
  if (/^check-/.test(s))
    return "An independent check of published results the experiments did not reproduce, by a helper who wrote neither experiment.";
  const first = doc.lead.replace(/\[([^\]]*)\]\([^)]*\)/g, "$1").replace(/[*_`]/g, "");
  return first.split(/(?<=\.)\s/)[0] ?? first;
}
