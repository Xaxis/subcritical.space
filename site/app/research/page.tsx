import type { Metadata } from "next";
import { Page } from "@/components/Page";
import { SetText } from "@/components/SetText";
import {
  type Doc,
  paperSections,
  researchDocs,
  surveyNotes,
  TRACKS,
  verificationReports,
} from "@/lib/docs";
import { GROUPS, inOrder, shortTitle, summary } from "@/lib/outline";
import { tracksReported } from "@/lib/progress";
import { repoLink } from "@/lib/site";

export const metadata: Metadata = {
  title: "Research",
  description: "The research documents and the survey notes, rendered from the repository.",
  alternates: { canonical: "/research" },
};

const minutes = (md: string) =>
  Math.max(1, Math.round(md.split(/\s+/).filter(Boolean).length / 230));

function DocRow({ d, href, at }: { d: Doc; href: string; at?: string }) {
  return (
    <li className="doc-row">
      <a href={href}>
        {at && <span className="doc-row-at">{at}</span>}
        <span className="doc-row-title">
          <SetText text={shortTitle(d.title)} />
        </span>
        <span className="doc-row-summary">{summary(d)}</span>
        <span className="doc-row-meta">{minutes(`${d.lead} ${d.body}`)} min read</span>
      </a>
    </li>
  );
}

export default function Research() {
  const docs = researchDocs();
  const notes = surveyNotes();
  const reports = verificationReports();
  const spot = notes.find((x) => x.file.endsWith("/11-spot-check.md"));
  const reported = tracksReported();
  const paper = paperSections();
  const paperWords = paper.reduce((n, s) => n + s.words, 0);
  return (
    <Page
      current="/research"
      eyebrow="Research"
      title="The research, as written"
      lead={
        <p>
          Every page here is rendered from a Markdown file in the{" "}
          <a href={repoLink("research/")} rel="noopener">
            repository
          </a>
          . Numbers come from the ledger and citations from the source list; neither is typed into
          the page.
        </p>
      }
    >
      {paper.length > 0 && (
        <a className="paper-cta" href="/paper">
          <span className="exp-label">Start here</span>
          <span className="paper-cta-title">The paper</span>
          <span className="paper-cta-text">
            All of it in one read: Part I, the protocol, and what the proofs, experiments and
            verification leave standing. About {Math.round(paperWords / 1000)} thousand words.
          </span>
        </a>
      )}
      {GROUPS.map((g) => {
        const members = inOrder(docs).filter((d) => g.files.test(d.file));
        if (members.length === 0) return null;
        return (
          <section key={g.id} aria-labelledby={g.id} className="doc-group">
            <h2 id={g.id}>{g.title}</h2>
            <p className="doc-group-gloss">{g.gloss}</p>
            <ol className="doc-rows">
              {members.map((d) => (
                <DocRow
                  key={d.file}
                  d={d}
                  href={`/research/${d.slug}`}
                  at={members.length > 1 ? `${members.indexOf(d) + 1}` : undefined}
                />
              ))}
            </ol>
          </section>
        );
      })}
      {reports.length > 0 && (
        <section aria-labelledby="verification" className="doc-group">
          <h2 id="verification">Verification reports</h2>
          <p className="doc-group-gloss">
            The levels run by helpers who wrote none of the work, each report kept as written. Each
            claimed contribution must pass six levels or be cut.
          </p>
          <ul className="doc-rows">
            {reports.map((d) => (
              <DocRow key={d.file} d={d} href={`/verification/${d.slug}`} />
            ))}
          </ul>
        </section>
      )}
      <section aria-labelledby="survey" className="doc-group">
        <h2 id="survey">The survey, ten tracks</h2>
        <p className="doc-group-gloss">
          Each track is a separate literature survey, written by a helper that opens every source
          before writing about it. The notes are raw research, kept as written; the documents above
          cite sources through the source list, not through the notes.
        </p>
        <ol className="tracks">
          {TRACKS.map(([n, slug, name]) => {
            const note = notes.find((x) => x.file.endsWith(`/${n}-${slug}.md`));
            return (
              <li key={n} className={reported.has(n) ? "reported" : "pending"}>
                <span className="code">{n}</span>{" "}
                {note ? <a href={`/notes/${note.slug}`}>{name}</a> : name}
                {!reported.has(n) && <span className="muted"> in progress</span>}
              </li>
            );
          })}
        </ol>
        {spot && (
          <p className="doc-group-gloss">
            An independent checker, who wrote none of the notes, then fetched the sources behind the
            claims each note leans on most and recorded what holds:{" "}
            <a href={`/notes/${spot.slug}`}>the spot-check</a>. The research does not rely on what
            it marks distorted.
          </p>
        )}
      </section>
    </Page>
  );
}
