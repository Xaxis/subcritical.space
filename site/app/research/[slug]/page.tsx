import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Markdown } from "@/components/Markdown";
import { Page } from "@/components/Page";
import { researchDocs } from "@/lib/docs";
import { groupOf, inOrder, shortTitle, summary, where } from "@/lib/outline";
import { repoLink } from "@/lib/site";

export const dynamicParams = false;

export function generateStaticParams() {
  return researchDocs().map((d) => ({ slug: d.slug }));
}

export async function generateMetadata({
  params,
}: PageProps<"/research/[slug]">): Promise<Metadata> {
  const { slug } = await params;
  const doc = researchDocs().find((d) => d.slug === slug);
  if (!doc) return {};
  return {
    title: doc.title,
    description: summary(doc),
    alternates: { canonical: `/research/${slug}` },
  };
}

export default async function ResearchDoc({ params }: PageProps<"/research/[slug]">) {
  const { slug } = await params;
  const docs = researchDocs();
  const doc = docs.find((d) => d.slug === slug);
  if (!doc) notFound();
  const order = inOrder(docs);
  const at = order.indexOf(doc);
  const link = (d: (typeof docs)[number] | undefined) =>
    d && { href: `/research/${d.slug}`, title: shortTitle(d.title), where: where(d, docs) };
  const group = groupOf(doc.file);
  return (
    <Page
      current="/research"
      crumbs={[
        { href: "/research", label: "Research" },
        ...(group ? [{ href: `/research#${group.id}`, label: where(doc, docs) }] : []),
      ]}
      prev={link(order[at - 1])}
      next={link(order[at + 1])}
      title={doc.title}
      lead={<p>{summary(doc)}</p>}
      toc={doc.headings}
    >
      {/* The file's own opening, kept as written, starts the chapter under the reader's lede. */}
      <article className="prose">
        <Markdown md={doc.lead ? `${doc.lead}\n\n${doc.body}` : doc.body} />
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
