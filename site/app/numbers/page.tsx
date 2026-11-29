import type { Metadata } from "next";
import { LedgerFilter } from "@/components/LedgerFilter";
import { Display } from "@/components/Markdown";
import { Page } from "@/components/Page";
import { BASES, type Entry, ledger } from "@/lib/ledger";
import { readRepoFile, repoFileExists } from "@/lib/repo";
import { repoLink } from "@/lib/site";
import { capital } from "@/lib/text";

export const metadata: Metadata = {
  title: "Numbers",
  description:
    "The ledger: every number Subcritical publishes, with its basis, its formula and where it is defined.",
  alternates: { canonical: "/numbers" },
};

/** "model/subcritical.py#L46" as a link to that line on GitHub. */
function definedAt(where: string) {
  const [file, line] = where.split("#L");
  return (
    <a href={repoLink(file ?? where, line ? Number(line) : undefined)} rel="noopener">
      <code>{where}</code>
    </a>
  );
}

/**
 * The topic a number belongs to, for a reader: a part of the work (its inputs and what the model
 * derives from them together), an experiment, or the memo's placeholders.
 */
function topicOf(file: string): { key: string; name: string } {
  if (file === "data/inputs.toml" || file === "model/subcritical.py")
    return { key: "000", name: "The memo's placeholders and the core model" };
  const part = /^(?:data\/inputs\/|model\/parts\/)(\d+)[-_]([a-z0-9_-]+)\.(?:toml|py)$/.exec(file);
  if (part)
    return {
      key: part[1] as string,
      name: capital((part[2] as string).replace(/[-_]/g, " ")),
    };
  const result = /^data\/results\/e(\d+)_([a-z0-9_]+)\.json$/.exec(file);
  if (result)
    return {
      key: `e${(result[1] as string).padStart(3, "0")}`,
      name: `Experiment E${Number(result[1])}: ${(result[2] as string).replace(/_/g, " ")}`,
    };
  return { key: file, name: file };
}

/** The ledger ids a paper file links, in the order it first links them. */
function linkedIn(file: string): string[] {
  if (!repoFileExists(file)) return [];
  const ids = [...readRepoFile(file).matchAll(/numbers\.md#([a-z0-9-]+)\)/g)].map(
    (m) => m[1] as string,
  );
  return [...new Set(ids)];
}

function Row({ id, e, all }: { id: string; e: Entry; all: Record<string, Entry> }) {
  return (
    <details
      id={id}
      className={`lrow basis-${e.basis}`}
      data-basis={e.basis}
      data-q={`${id} ${e.label}`.toLowerCase()}
    >
      <summary>
        <code className="lrow-id">{id}</code>
        <span className="lrow-label">{e.label}</span>
        <span className="lrow-value mono">
          <Display text={e.display} />
        </span>
      </summary>
      <dl className="meta">
        <dt>basis</dt>
        <dd>
          {e.basis}, {BASES[e.basis] ?? ""}
        </dd>
        {e.formula && (
          <>
            <dt>formula</dt>
            <dd>
              <code>{e.formula}</code>
            </dd>
          </>
        )}
        {e.inputs.length > 0 && (
          <>
            <dt>inputs</dt>
            <dd>
              {e.inputs.map((i, k) => (
                <span key={i}>
                  {k > 0 && ", "}
                  <a href={`#${i}`}>{i}</a> = {all[i]?.display}
                </span>
              ))}
            </dd>
          </>
        )}
        {e.source && (
          <>
            <dt>source</dt>
            <dd>
              <a href={`/sources#${e.source}`}>{e.source}</a>
              {e.date ? `, ${e.date}` : ""}
            </dd>
          </>
        )}
        {e.note && (
          <>
            <dt>note</dt>
            <dd>{e.note}</dd>
          </>
        )}
        <dt>defined in</dt>
        <dd>{definedAt(e.defined_in)}</dd>
      </dl>
    </details>
  );
}

export default function Numbers() {
  const L = ledger();
  const ids = Object.keys(L);
  const counts = ids.reduce<Record<string, number>>((acc, id) => {
    const b = L[id]?.basis ?? "";
    acc[b] = (acc[b] ?? 0) + 1;
    return acc;
  }, {});
  // One group per topic: a part's inputs with what is derived from them, or one experiment.
  const topics = new Map<string, { name: string; ids: string[] }>();
  for (const id of ids) {
    const t = topicOf((L[id]?.defined_in ?? "").split("#")[0] ?? "");
    const g = topics.get(t.key) ?? { name: t.name, ids: [] };
    g.ids.push(id);
    topics.set(t.key, g);
  }
  const groups = [...topics].sort(([a], [b]) => a.localeCompare(b));
  // The numbers the paper's opening and close rest on, read from those files, not picked here.
  const headline = [
    ...new Set([...linkedIn("paper/01-introduction.md"), ...linkedIn("paper/40-conclusion.md")]),
  ].filter((id) => L[id]);
  return (
    <Page
      current="/numbers"
      eyebrow="Numbers"
      title="Every number, and where it comes from"
      lead={
        <p>
          Each of the {ids.length.toLocaleString("en-US")} numbers is an input with a stated basis
          and source, or is computed from inputs by the model in the repository. The research links
          to these entries instead of typing numbers, and the check fails if any link shows a stale
          value. They are grouped by the part of the work or the experiment they belong to; open a
          row for its formula, its inputs, its source and where it is defined.
        </p>
      }
    >
      {headline.length > 0 && (
        <section className="headline" aria-labelledby="headline">
          <h2 id="headline">The numbers the paper opens and closes on</h2>
          <ul className="headline-list">
            {headline.map((id) => {
              const e = L[id] as Entry;
              return (
                <li key={id}>
                  <a href={`#${id}`} className={`headline-value basis-${e.basis}`}>
                    <Display text={e.display} />
                  </a>
                  <span className="headline-label">{e.label}</span>
                  <span className={`headline-basis basis-${e.basis}`}>{e.basis}</span>
                </li>
              );
            })}
          </ul>
        </section>
      )}
      <LedgerFilter
        total={ids.length}
        files={groups.length}
        bases={Object.keys(BASES).map((b) => ({
          basis: b,
          meaning: BASES[b] ?? "",
          count: counts[b] ?? 0,
        }))}
      />
      <div className="ledger">
        {groups.map(([key, g]) => (
          <details key={key} className="lgroup" data-group>
            <summary>
              <span className="lgroup-name">{g.name}</span>
              <span className="lgroup-count mono">{g.ids.length}</span>
            </summary>
            <div className="lrows">
              {g.ids.map((id) => {
                const e = L[id];
                return e ? <Row key={id} id={id} e={e} all={L} /> : null;
              })}
            </div>
          </details>
        ))}
      </div>
    </Page>
  );
}
