import type { ReactNode } from "react";
import { NAV } from "@/lib/site";
import { Footer } from "./Footer";
import { Header } from "./Header";
import { ReadingAid } from "./ReadingAid";
import { SetText } from "./SetText";

export interface PagerLink {
  href: string;
  title: string;
  /** Where it sits, such as "Part I, 2 of 7". */
  where?: string;
}

/** The part of the site a page belongs to, named for a search result. */
function section(current?: string): string {
  const top = NAV.find((n) => n.href === current);
  return top ? top.label : "Site";
}

/**
 * An inner page: the header with this page marked, a title block, the content, the footer. A long
 * page has its contents beside it on a wide screen and folded above it on a narrow one, with a
 * button that brings them back mid-read (ReadingAid). A chapter ends with the previous and next.
 */
export function Page(p: {
  current?: string;
  eyebrow?: string;
  /** The way back up, shown in place of the eyebrow: each step but the page itself. */
  crumbs?: { href: string; label: string }[];
  title: string;
  lead?: ReactNode;
  children: ReactNode;
  toc?: { id: string; text: string }[];
  prev?: PagerLink;
  next?: PagerLink;
  /**
   * How the site search treats the page: the section its results are labelled with (the nav's
   * otherwise), and a weight below 1 for pages that should rank under the chapters, such as the raw
   * survey notes, which mention every term without defining it.
   */
  search?: { section?: string; weight?: number };
}) {
  const toc = p.toc && p.toc.length > 1 ? p.toc : null;
  const list = toc && (
    <ol>
      {toc.map((h) => (
        <li key={h.id}>
          <a href={`#${h.id}`}>
            <SetText text={h.text} />
          </a>
        </li>
      ))}
    </ol>
  );
  return (
    <>
      <Header current={p.current} />
      <main
        id="main"
        data-pagefind-body
        data-pagefind-meta={`section:${p.search?.section ?? section(p.current)}`}
      >
        <div className="wrap page-head">
          {p.crumbs && p.crumbs.length > 0 ? (
            <nav className="crumbs" aria-label="Where this page sits" data-pagefind-ignore>
              <ol>
                {p.crumbs.map((c) => (
                  <li key={c.href}>
                    <a href={c.href}>{c.label}</a>
                  </li>
                ))}
              </ol>
            </nav>
          ) : (
            p.eyebrow && <p className="eyebrow">{p.eyebrow}</p>
          )}
          <h1 data-pagefind-meta="title">
            <SetText text={p.title} />
          </h1>
          {p.lead && <div className="lead">{p.lead}</div>}
        </div>
        <div
          className={`wrap page-body${toc ? " with-toc" : ""}`}
          data-pagefind-weight={p.search?.weight}
        >
          {toc && (
            <>
              <nav className="toc" aria-label="On this page" data-pagefind-ignore>
                <p className="toc-title">On this page</p>
                {list}
              </nav>
              <details className="toc-narrow" data-pagefind-ignore>
                <summary>
                  Contents <span className="count">{toc.length} sections</span>
                </summary>
                <nav aria-label="On this page">{list}</nav>
              </details>
            </>
          )}
          <div className="page-main">
            {p.children}
            {(p.prev || p.next) && (
              <nav className="pager" aria-label="Previous and next" data-pagefind-ignore>
                {p.prev ? (
                  <a className="pager-prev" href={p.prev.href} rel="prev">
                    <span className="pager-dir">
                      Previous{p.prev.where ? `, ${p.prev.where}` : ""}
                    </span>
                    <span className="pager-title">
                      <SetText text={p.prev.title} />
                    </span>
                  </a>
                ) : (
                  <span />
                )}
                {p.next && (
                  <a className="pager-next" href={p.next.href} rel="next">
                    <span className="pager-dir">Next{p.next.where ? `, ${p.next.where}` : ""}</span>
                    <span className="pager-title">
                      <SetText text={p.next.title} />
                    </span>
                  </a>
                )}
              </nav>
            )}
          </div>
        </div>
        {toc && (
          <div data-pagefind-ignore>
            <ReadingAid toc={toc} />
          </div>
        )}
      </main>
      <Footer />
    </>
  );
}
