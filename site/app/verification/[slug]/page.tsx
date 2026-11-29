import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Markdown } from "@/components/Markdown";
import { Page } from "@/components/Page";
import { verificationReports } from "@/lib/docs";
import { summary } from "@/lib/outline";
import { repoLink } from "@/lib/site";

export const dynamicParams = false;

export function generateStaticParams() {
  const reports = verificationReports();
  // A static route needs one page to exist; until a level reports, the placeholder 404s.
  return reports.length > 0 ? reports.map((d) => ({ slug: d.slug })) : [{ slug: "none" }];
}

export async function generateMetadata({
  params,
}: PageProps<"/verification/[slug]">): Promise<Metadata> {
  const { slug } = await params;
  const doc = verificationReports().find((d) => d.slug === slug);
  if (!doc) return {};
  return {
    title: doc.title,
    description: summary(doc),
    alternates: { canonical: `/verification/${slug}` },
  };
}

export default async function Report({ params }: PageProps<"/verification/[slug]">) {
  const { slug } = await params;
  const reports = verificationReports();
  const doc = reports.find((d) => d.slug === slug);
  if (!doc) notFound();
  const at = reports.indexOf(doc);
  const link = (d: (typeof reports)[number] | undefined) =>
    d && { href: `/verification/${d.slug}`, title: d.title, where: "verification report" };
  return (
    <Page
      current="/research"
      search={{ section: "Verification report", weight: 0.5 }}
      crumbs={[
        { href: "/research", label: "Research" },
        { href: "/research#verification", label: "Verification reports" },
      ]}
      prev={link(reports[at - 1])}
      next={link(reports[at + 1])}
      title={doc.title}
      lead={<p>{summary(doc)}</p>}
      toc={doc.headings}
    >
      <p className="callout">
        Written by a helper that wrote none of the work it checks, and kept as written. A claim that
        fails a level is cut or downgraded in <a href="/research/claims">the claims</a>, never
        argued around.
      </p>
      <article className="prose">
        <Markdown md={doc.lead ? `${doc.lead}\n\n${doc.body}` : doc.body} asWritten />
      </article>
      <p className="file">
        Source:{" "}
        <a href={repoLink(doc.file)} rel="noopener">
          {doc.file}
        </a>
      </p>
    </Page>
  );
}
