import type { Metadata } from "next";
import { Markdown } from "@/components/Markdown";
import { Page } from "@/components/Page";
import { SetText } from "@/components/SetText";
import { paperSections, verificationReports } from "@/lib/docs";
import { tableNumbers } from "@/lib/remark-set";
import { repoLink, SITE } from "@/lib/site";

// The commit this page was built from, as the layout reads it; "dev" in a local build.
const BUILD = process.env.SUBCRITICAL_BUILD ?? "dev";

export const metadata: Metadata = {
  title: "The paper",
  description:
    "The research written up as one paper: what superintelligence is and how it forms, the protocol derived from it, and what the proofs, experiments and verification leave standing.",
  alternates: { canonical: "/paper" },
};

const minutes = (words: number) => Math.max(1, Math.round(words / 230));
/** Under two hours in tens of minutes, past it in hours: never "1 hours". */
const reading = (m: number) =>
  m < 120 ? `about ${Math.round(m / 10) * 10} minutes` : `about ${Math.round(m / 60)} hours`;

export default function Paper() {
  const sections = paperSections();
  const tables = tableNumbers(sections.map((s) => s.body));
  const words = sections.reduce((n, s) => n + s.words, 0);
  const reports = verificationReports();
  // l6-fresh-review.md is the first review, l6-fresh-review-2.md the second: order by that suffix,
  // since "-2.md" sorts before ".md" by name.
  const round = (file: string) => Number(/-(\d+)\.md$/.exec(file)?.[1] ?? 1);
  const reviews = reports
    .filter((d) => /\/l6-[^/]*\.md$/.test(d.file))
    .sort((a, b) => round(a.file) - round(b.file));
  const desks = reports.find((d) => /\/l5-[^/]*\.md$/.test(d.file));
  return (
    <Page
      current="/paper"
      eyebrow="A draft"
      title="The paper"
      lead={
        <>
          <p>
            The research written up as one paper, about {Math.round(words / 1000)} thousand words,
            or {reading(minutes(words))} of reading. Numbers link to the ledger and citations to the
            sources, as everywhere on the site.
          </p>
          <p className="callout">
            A draft.{" "}
            {desks ? (
              <>
                Paperwright&apos;s integrity, reviewer and editor desks read it, and this version
                resolves <a href={`/verification/${desks.slug}`}>their notes</a>; no reviewer has
                read the revision.
              </>
            ) : (
              "It has not yet been through Paperwright's integrity, reviewer and editor desks."
            )}{" "}
            {reviews.length > 1 ? (
              <>
                {["Two", "Three", "Four"][reviews.length - 2] ?? reviews.length} fresh reviewers
                each read an earlier draft (
                {reviews.map((r, i) => (
                  <span key={r.slug}>
                    {i > 0 ? ", " : ""}
                    <a href={`/verification/${r.slug}`}>report {i + 1}</a>
                  </span>
                ))}
                ), and this version resolves their findings; none has read the revision.
              </>
            ) : reviews[0] ? (
              <>
                A fresh reviewer read an earlier draft (
                <a href={`/verification/${reviews[0].slug}`}>their report</a>); no second fresh
                reviewer has read it yet.
              </>
            ) : (
              "No fresh reviewer has read it yet."
            )}{" "}
            The protocol it describes has never been deployed or tested against a real adversary.
          </p>
        </>
      }
      toc={sections.map((s) => ({ id: s.id, text: s.title }))}
    >
      <article className="prose paper">
        {sections.map((s, i) => (
          <section key={s.id} aria-labelledby={s.id}>
            {(i === 0 || sections[i - 1]?.part !== s.part) && s.part !== s.title && (
              <p className="paper-part">{s.part}</p>
            )}
            <h2 id={s.id}>
              <SetText text={s.title} />
            </h2>
            <Markdown md={s.body} shift={1} idPrefix={`${s.id}-`} tables={tables} />
          </section>
        ))}
      </article>
      <section className="cite-box" aria-labelledby="cite-this">
        <h2 id="cite-this">Cite this draft</h2>
        <p>
          The paper changes as the work does, so cite the version you read: this page was built from
          commit <code>{BUILD}</code>, and the repository keeps every version.
        </p>
        {/* biome-ignore lint/a11y/noNoninteractiveTabindex: a wide code block scrolls, and a keyboard must reach it */}
        <pre tabIndex={0}>
          <code>{`@misc{subcritical${SITE.started.slice(0, 4)},
  title  = {Subcritical},
  author = {{Subcritical}},
  year   = {${SITE.started.slice(0, 4)}},
  note   = {The paper, a draft, at commit ${BUILD}},
  url    = {${SITE.url}/paper}
}`}</code>
        </pre>
      </section>
      <p className="file">
        Source:{" "}
        <a href={repoLink("paper/")} rel="noopener">
          paper/
        </a>
        , one file per section; <code>make paper</code> flattens it for Paperwright.
      </p>
    </Page>
  );
}
