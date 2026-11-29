import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { ClaimCards } from "@/components/ClaimCards";
import { Markdown } from "@/components/Markdown";
import { Page } from "@/components/Page";
import { StatusLegend } from "@/components/StatusLegend";
import { VerificationGrid } from "@/components/VerificationGrid";
import { experimentPlan, findings, verificationRecord } from "@/lib/docs";
import { capital } from "@/lib/text";

export const metadata: Metadata = {
  title: "Findings",
  description:
    "What Subcritical's tests have found so far, in plain words: where each claim stands after six levels of tests built to break it, and what each experiment found.",
  alternates: { canonical: "/findings" },
};

/**
 * The work's result on one page, for a reader who wants it without the method: the findings in
 * short, each claim's standing, and each experiment's finding. Every sentence and mark is read from
 * the claims file and the verification record, so this page cannot say more than they do.
 */
export default function Findings() {
  const found = findings();
  const record = verificationRecord();
  if (!found || !record) notFound();
  const plan = (experimentPlan() ?? []).flatMap((p) => p.items);
  // Each experiment once, in number order, with the title of its first item.
  const titles = new Map<string, string>();
  for (const e of plan) if (!titles.has(e.code)) titles.set(e.code, e.title);
  const byExperiment = [...found.byExperiment].sort(
    ([a], [b]) => Number(a.slice(1)) - Number(b.slice(1)),
  );
  return (
    <Page
      current="/findings"
      eyebrow="Findings"
      title="What the tests have found"
      lead={
        <p>
          The work in plain words: what it has found so far, where each of its claims stands after
          six levels of tests built to break it, and what each experiment found. Every number links
          to where it comes from. The protocol is a design: nothing in it has been deployed or
          tested against a real adversary.
        </p>
      }
      toc={[
        { id: "in-short", text: "In short" },
        { id: "claims", text: "Where each claim stands" },
        { id: "experiments", text: "What each experiment found" },
      ]}
    >
      <section aria-labelledby="in-short">
        <h2 id="in-short" className="section-title">
          In short
        </h2>
        <ol className="takeaways">
          {found.inShort.map((t) => (
            <li key={t}>
              <span>
                <Markdown md={t} inline />
              </span>
            </li>
          ))}
        </ol>
      </section>
      <section aria-labelledby="claims">
        <h2 id="claims" className="section-title">
          Where each claim stands
        </h2>
        <p className="section-lead">
          A claim counts as a contribution only after it passes all six levels: a prior-art search
          by a helper who did not propose it, a proof, experiments on real data, a red team, the
          integrity and review desks, and a fresh reviewer. A claim that fails a level is cut or
          downgraded, never argued around.
        </p>
        <StatusLegend levels={record.levels} />
        <ClaimCards record={record} />
        <details className="grid-details">
          <summary>Every claim, level by level</summary>
          <VerificationGrid record={record} />
        </details>
        <p className="chapter-more">
          <a href="/research/verification">The verification record says why each mark is set</a>
        </p>
      </section>
      <section aria-labelledby="experiments">
        <h2 id="experiments" className="section-title">
          What each experiment found
        </h2>
        <p className="section-lead">
          Each experiment is a script that fetches public data and reruns from its seed. A result
          that cuts against a claim is reported like one that supports it.
        </p>
        <ol className="found-list">
          {byExperiment.map(([code, text]) => (
            <li key={code}>
              <a className="found-code mono" href={`/experiments#${code.toLowerCase()}`}>
                {code}
              </a>
              <div>
                {titles.get(code) && (
                  <p className="found-title">{capital(titles.get(code) as string)}</p>
                )}
                <p className="found-text">
                  <Markdown md={text} inline />
                </p>
              </div>
            </li>
          ))}
        </ol>
      </section>
    </Page>
  );
}
