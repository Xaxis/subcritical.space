// Research Markdown as a page. Ledger links show the model's value (never the text typed in the
// file), citations link to the source list, and links between research files go to their pages.
import type { ReactNode } from "react";
import ReactMarkdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import { glossary } from "@/lib/glossary";
import { entry, ledger } from "@/lib/ledger";
import { powerOfTen } from "@/lib/math";
import { remarkSet } from "@/lib/remark-set";
import { sourceHref, sourceIndex } from "@/lib/sources";
import { citeLabel, docHref, ledgerId, linkCitations, slugify } from "@/lib/text";

/** Where a number comes from, in a few words, for its preview: a source, an experiment or a formula. */
function provenance(e: ReturnType<typeof entry>): { src?: string; formula?: string } {
  if (e.source) {
    const s = sourceIndex().get(e.source);
    return { src: s ? citeLabel(s, e.source) : e.source };
  }
  const exp = /results\/e0*(\d+)_/.exec(e.defined_in);
  if (exp) return { src: `experiment E${exp[1]}` };
  return e.formula ? { formula: e.formula } : {};
}

/**
 * A number from the ledger, linked to its entry; its basis shows in its rule, and its label, basis
 * and source in the preview Tips draws from these attributes.
 */
export function Num({ id }: { id: string }) {
  const e = entry(id);
  const from = provenance(e);
  return (
    <a
      className={`num basis-${e.basis}`}
      href={`/numbers#${id}`}
      data-label={e.label}
      data-basis={e.basis}
      data-src={from.src}
      data-formula={from.formula}
    >
      <Display text={e.display} />
    </a>
  );
}

/** A ledger display with e-notation set as a power of ten. */
export function Display({ text }: { text: string }) {
  const p = powerOfTen(text);
  if (!p) return <>{text}</>;
  return (
    <>
      {p.before}
      <sup>{p.exp}</sup>
      {p.after}
    </>
  );
}

function text(children: ReactNode): string {
  if (typeof children === "string" || typeof children === "number") return String(children);
  if (Array.isArray(children)) return children.map(text).join("");
  if (children && typeof children === "object" && "props" in children)
    return text((children as { props: { children?: ReactNode } }).props.children);
  return "";
}

/**
 * A heading `shift` levels below the Markdown's, with the prefix before its id, which remarkSet
 * takes from the heading's text as written.
 */
function Heading(p: {
  level: number;
  shift: number;
  prefix: string;
  id?: string;
  children?: ReactNode;
}) {
  const Tag = `h${Math.min(6, p.level + p.shift)}` as "h2";
  return <Tag id={`${p.prefix}${p.id ?? slugify(text(p.children))}`}>{p.children}</Tag>;
}

function components(
  inline: boolean,
  asWritten: boolean,
  shift: number,
  prefix: string,
): Components {
  return {
    a({ href = "", children, className, ...rest }) {
      // A code linked to its glossary entry (remark-set's terms); Tips previews its name.
      if (className === "term") {
        const d = rest as Record<string, string | undefined>;
        return (
          <a className="term" href={href} data-term={d["data-term"]} data-kind={d["data-kind"]}>
            {children}
          </a>
        );
      }
      const id = ledgerId(href);
      if (id && asWritten) {
        const now = ledger()[id];
        if (!now)
          return (
            <span
              className="num as-written"
              title="As written; the ledger no longer has this number"
            >
              {children}
            </span>
          );
        return (
          <a
            className="num as-written"
            href={`/numbers#${id}`}
            title={`As written when this level ran. The ledger now shows ${now.display}.`}
          >
            {children}
          </a>
        );
      }
      if (id && ledger()[id]) return <Num id={id} />;
      const doc = docHref(href);
      if (doc) return <a href={doc}>{children}</a>;
      if (href.startsWith("/sources#")) {
        const s = sourceIndex().get(href.slice("/sources#".length));
        return (
          <a
            className={text(children).length > 28 ? "cite cite-long" : "cite"}
            href={href}
            data-title={s?.title}
            data-by={s?.authors}
            data-year={s?.year ?? (s ? "n.d." : undefined)}
            data-type={s?.type}
            data-out={s ? (sourceHref(s) ?? undefined) : undefined}
          >
            {children}
          </a>
        );
      }
      if (/^https?:/.test(href))
        return (
          <a href={href} rel="noopener">
            {children}
          </a>
        );
      return <a href={href}>{children}</a>;
    },
    h2: ({ id, children }) => (
      <Heading level={2} shift={shift} prefix={prefix} id={id}>
        {children}
      </Heading>
    ),
    h3: ({ id, children }) => (
      <Heading level={3} shift={shift} prefix={prefix} id={id}>
        {children}
      </Heading>
    ),
    h4: ({ id, children }) => (
      <Heading level={4} shift={shift} prefix={prefix} id={id}>
        {children}
      </Heading>
    ),
    pre: ({ children }) => (
      // biome-ignore lint/a11y/noNoninteractiveTabindex: a wide code block scrolls, and a keyboard must reach it
      <pre tabIndex={0}>{children}</pre>
    ),
    table: ({ children }) => (
      <div className="table-scroll">
        {/* biome-ignore lint/a11y/noNoninteractiveTabindex: a wide table scrolls, and a keyboard must reach it */}
        <div className="table-wrap" tabIndex={0}>
          <table>{children}</table>
        </div>
      </div>
    ),
    ...(inline ? { p: ({ children }) => <>{children}</> } : {}),
  };
}

/**
 * Research Markdown. `asWritten` is for records (the verification reports): their ledger links keep
 * the value written when the level ran, and say what the ledger shows now.
 */
export function Markdown({
  md,
  inline = false,
  asWritten = false,
  shift = 0,
  idPrefix = "",
  terms = true,
  tables,
}: {
  md: string;
  inline?: boolean;
  asWritten?: boolean;
  /** Link the work's codes (D4, C12, E5, L3) to their entries; off for the survey's raw notes. */
  terms?: boolean;
  /** Render each heading this many levels lower, for Markdown set under a page's own headings. */
  shift?: number;
  /** Put before every heading's id, where several files share one page. */
  idPrefix?: string;
  /** Each table's number in the whole document, so "@tab:label" reads "Table N" and links to it. */
  tables?: Map<string, number>;
}) {
  const byKey = sourceIndex();
  const withCites = linkCitations(
    md,
    (k) => citeLabel(byKey.get(k), k),
    (k) => byKey.get(k)?.key ?? k,
  );
  return (
    <ReactMarkdown
      remarkPlugins={[remarkGfm, [remarkSet, { terms: terms ? glossary() : undefined, tables }]]}
      components={components(inline, asWritten, shift, idPrefix)}
    >
      {withCites}
    </ReactMarkdown>
  );
}
