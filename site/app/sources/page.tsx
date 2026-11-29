import type { Metadata } from "next";
import { Page } from "@/components/Page";
import { SourceFilter } from "@/components/SourceFilter";
import { paperSections, researchDocs } from "@/lib/docs";
import { shortTitle } from "@/lib/outline";
import { repoLink } from "@/lib/site";
import { sourceHref, sourceIndex, sources } from "@/lib/sources";

// The same pattern tools/check.py reads a citation key with.
const CITE_KEY = /(?<![\w.])@([A-Za-z][\w:-]*[\w])/g;

/** Where each source is cited: the paper's sections and the research files, by canonical key. */
function citedIn(): Map<string, { href: string; label: string }[]> {
  const index = sourceIndex();
  const places = [
    ...paperSections().map((s) => ({
      text: s.body,
      href: `/paper#${s.id}`,
      label: `Paper: ${s.title}`,
    })),
    ...researchDocs().map((d) => ({
      text: `${d.lead}\n${d.body}`,
      href: `/research/${d.slug}`,
      label: shortTitle(d.title),
    })),
  ];
  const out = new Map<string, { href: string; label: string }[]>();
  for (const p of places) {
    const keys = new Set<string>();
    for (const group of p.text.matchAll(/\[([^[\]]*@[^[\]]*)\](?!\()/g))
      for (const m of (group[1] as string).matchAll(CITE_KEY)) {
        const s = index.get(m[1] as string);
        if (s) keys.add(s.key);
      }
    for (const k of keys) out.set(k, [...(out.get(k) ?? []), { href: p.href, label: p.label }]);
  }
  return out;
}

export const metadata: Metadata = {
  title: "Sources",
  description: "Every source Subcritical cites, each with a DOI, arXiv ID, ISBN or URL.",
  alternates: { canonical: "/sources" },
};

export default function Sources() {
  const all = sources();
  const cited = citedIn();
  const types = [...new Set(all.map((s) => s.type))]
    .map((type) => ({ type, count: all.filter((s) => s.type === type).length }))
    .sort((a, b) => b.count - a.count);
  return (
    <Page
      current="/sources"
      eyebrow="Sources"
      title="Every source, with its identifier"
      lead={
        <p>
          A citation in the research resolves to an entry here, and every entry has a DOI, arXiv ID,
          ISBN or URL. A source nobody opened is not cited. The list is kept in{" "}
          <a href={repoLink("research/sources.toml")} rel="noopener">
            research/sources.toml
          </a>
          .
        </p>
      }
    >
      {all.length === 0 ? (
        <p className="callout">
          No sources yet. The survey is under way in ten tracks; each source enters this list once
          its track is merged and the source has been opened and checked.
        </p>
      ) : (
        <>
          <SourceFilter total={all.length} types={types} />
          <ol className="source-list">
            {all.map((s) => {
              const href = sourceHref(s);
              const at = cited.get(s.key) ?? [];
              const year = s.year ?? (s.undated ? "undated" : "");
              return (
                <li
                  key={s.key}
                  id={s.key}
                  className="source"
                  data-type={s.type}
                  data-q={`${s.title} ${s.authors ?? ""} ${year} ${s.key}`.toLowerCase()}
                >
                  {/* Old links to a key the work also went by still land here. */}
                  {(s.aliases ?? []).map((a) => (
                    <span key={a} id={a} className="alias-anchor" />
                  ))}
                  <span className="title">
                    {href ? (
                      <a href={href} rel="noopener">
                        {s.title}
                      </a>
                    ) : (
                      s.title
                    )}
                  </span>
                  <span className="source-by">
                    {[s.authors, year].filter(Boolean).join(", ")}
                    <span className="source-type">{s.type}</span>
                  </span>
                  {at.length > 0 && (
                    <span className="source-cited">
                      Cited in{" "}
                      {at.map((p, i) => (
                        <span key={p.href}>
                          {i > 0 && " · "}
                          <a href={p.href}>{p.label}</a>
                        </span>
                      ))}
                    </span>
                  )}
                  <code className="source-key">{s.key}</code>
                </li>
              );
            })}
          </ol>
        </>
      )}
    </Page>
  );
}
