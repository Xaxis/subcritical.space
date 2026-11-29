import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Markdown } from "@/components/Markdown";
import { Page } from "@/components/Page";
import { surveyNotes } from "@/lib/docs";
import { repoLink } from "@/lib/site";

export const dynamicParams = false;

export function generateStaticParams() {
  const notes = surveyNotes();
  // A static route needs one page to exist; until a track reports, the placeholder 404s.
  return notes.length > 0 ? notes.map((d) => ({ slug: d.slug })) : [{ slug: "none" }];
}

export async function generateMetadata({ params }: PageProps<"/notes/[slug]">): Promise<Metadata> {
  const { slug } = await params;
  const doc = surveyNotes().find((d) => d.slug === slug);
  if (!doc) return {};
  return {
    title: doc.title,
    description: `Survey notes: ${doc.title}`,
    alternates: { canonical: `/notes/${slug}` },
  };
}

export default async function Note({ params }: PageProps<"/notes/[slug]">) {
  const { slug } = await params;
  const notes = surveyNotes();
  const doc = notes.find((d) => d.slug === slug);
  if (!doc) notFound();
  const at = notes.indexOf(doc);
  const link = (d: (typeof notes)[number] | undefined) =>
    d && { href: `/notes/${d.slug}`, title: d.title, where: "survey notes" };
  return (
    <Page
      current="/research"
      search={{ section: "Survey notes", weight: 0.3 }}
      crumbs={[
        { href: "/research", label: "Research" },
        { href: "/research#survey", label: "Survey notes, raw" },
      ]}
      prev={link(notes[at - 1])}
      next={link(notes[at + 1])}
      title={doc.title}
      lead={doc.lead ? <Markdown md={doc.lead} terms={false} /> : undefined}
      toc={doc.headings}
    >
      <p className="callout">
        Raw research notes, kept as the survey helper wrote them. The research documents cite
        sources through the source list, not through these notes.
      </p>
      <article className="prose">
        <Markdown md={doc.body} terms={false} />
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
