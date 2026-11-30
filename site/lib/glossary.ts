// The work's codes, D1 to D6, C1 to C12, E1 to E27 and L1 to L6, each with its name and the page
// that defines it, read from the files that define them so a name can never drift from its source:
// the definitions' headings in the anatomy chapter, the claims as the record names them, the
// experiment plan, and the record's levels. Markdown links each code in prose to its entry
// (lib/remark-set.ts), and Tips previews the name.
import "server-only";
import { experimentPlan, verificationRecord } from "./docs";
import { readRepoFile, repoFileExists } from "./repo";
import { capital, docHref, slugify } from "./text";

export interface Term {
  /** What kind of code it is, for the preview: "Definition", "Claim", "Experiment", or for L1 to
   *  L6, which name both a limit and a verification level, "Limit or verification level". */
  kind: string;
  name: string;
  href: string;
}

let cache: Map<string, Term> | null = null;

export function glossary(): Map<string, Term> {
  if (cache) return cache;
  const terms = new Map<string, Term>();
  const anatomy = "research/01-anatomy.md";
  if (repoFileExists(anatomy)) {
    for (const m of readRepoFile(anatomy).matchAll(/^## (D[1-6])\. (.+)$/gm)) {
      const heading = `${m[1]}. ${m[2]}`;
      terms.set(m[1] as string, {
        kind: "Definition",
        name: (m[2] as string).trim(),
        href: `/research/anatomy#${slugify(heading)}`,
      });
    }
  }
  const record = verificationRecord();
  for (const row of record?.rows ?? []) {
    const m = /^\[([^\]]+)\]\(([^)]+)\)$/.exec(row.claim.trim());
    const text = m ? (m[1] as string) : row.claim;
    terms.set(row.code, {
      kind: "Claim",
      name: capital(text.replace(/^C\d+,\s*/, "")),
      href: (m && docHref(m[2] as string)) || "/findings#claims",
    });
  }
  for (const phase of experimentPlan() ?? [])
    for (const e of phase.items)
      if (!terms.has(e.code))
        terms.set(e.code, {
          kind: "Experiment",
          // The code names the whole experiment, not the part listed first ("loop gain, parts c and a").
          name: capital(e.title.replace(/,\s*parts?\s.*$/i, "")),
          href: `/experiments#${e.code.toLowerCase()}`,
        });
  // L1 to L6 name both Part II's six limits and the record's six verification levels, and a code
  // alone cannot say which, so its preview gives both and links to the paper's table of labels.
  const limits = new Map<string, string>();
  const protocol = "research/06-protocol.md";
  if (repoFileExists(protocol))
    for (const m of readRepoFile(protocol).matchAll(/^#+ (L[1-6])\. (.+)$/gm))
      limits.set(m[1] as string, (m[2] as string).trim());
  for (const level of record?.levels ?? []) {
    const m = /^(L[1-6])\s+(.+)$/.exec(level);
    if (!m) continue;
    const code = m[1] as string;
    const limit = limits.get(code);
    terms.set(code, {
      kind: limit ? "Limit or verification level" : "Verification level",
      name: limit
        ? `The limit on ${limit.charAt(0).toLowerCase()}${limit.slice(1)} (Part II), or verification level ${code.slice(1)}: ${m[2] as string}`
        : capital(m[2] as string),
      href: limit ? "/paper#tab-labels" : "/research/verification#how-to-read-the-record",
    });
  }
  cache = terms;
  return terms;
}
