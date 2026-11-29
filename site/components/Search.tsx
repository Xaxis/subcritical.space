"use client";
// Search across the whole site: the paper, the research, the reports, the ledger and the sources.
// The index is built after the site by Pagefind (`pnpm build`) into /pagefind/, and is fetched only
// when a reader opens the search, so no page pays for it otherwise. A query that names a code or a
// defined term (D3, "breakout time") first lists where it is defined, from /glossary.json, since
// the pages that mention a term most are rarely the one that defines it. "/" or Ctrl+K opens it;
// Escape closes it. Without script there is no button, and nothing promises a search that cannot run.
import { type ReactNode, useCallback, useEffect, useId, useRef, useState } from "react";
import { type CodedTerm, matchTerms } from "@/lib/terms";

interface Hit {
  url: string;
  title: string;
  section?: string;
  excerpt: string;
  subs: { url: string; title: string; excerpt: string }[];
}

interface PagefindResult {
  data(): Promise<{
    url: string;
    excerpt: string;
    meta: Record<string, string>;
    sub_results?: { url: string; title: string; excerpt: string }[];
  }>;
}

interface Pagefind {
  init?(): Promise<void>;
  debouncedSearch(
    q: string,
    opts?: object,
    ms?: number,
  ): Promise<{ results: PagefindResult[] } | null>;
}

const MAX = 8;

/** Pagefind indexes the built HTML files, so its addresses end in .html; the site's do not. */
function clean(url: string): string {
  return url.replace(/\/index\.html(?=$|#)/, "/").replace(/\.html(?=$|#)/, "");
}

/** An excerpt as text with its <mark>s, read through the DOM rather than set as HTML. */
function excerpt(html: string): ReactNode[] {
  const doc = new DOMParser().parseFromString(`<p>${html}</p>`, "text/html");
  return [...(doc.body.firstChild?.childNodes ?? [])].map((n, i) =>
    n.nodeName === "MARK" ? (
      // biome-ignore lint/suspicious/noArrayIndexKey: the excerpt's pieces are fixed for this render
      <mark key={i}>{n.textContent}</mark>
    ) : (
      n.textContent
    ),
  );
}

let loading: Promise<Pagefind> | null = null;
function load(): Promise<Pagefind> {
  const url = "/pagefind/pagefind.js";
  loading ??= import(/* webpackIgnore: true */ /* turbopackIgnore: true */ url).then(
    async (m: Pagefind) => {
      await m.init?.();
      return m;
    },
  );
  return loading;
}

let glossary: Promise<CodedTerm[]> | null = null;
function loadGlossary(): Promise<CodedTerm[]> {
  glossary ??= fetch("/glossary.json")
    .then((r) => (r.ok ? (r.json() as Promise<CodedTerm[]>) : []))
    .catch(() => []);
  return glossary;
}

export function Search() {
  const [ready, setReady] = useState(false);
  const [query, setQuery] = useState("");
  const [hits, setHits] = useState<Hit[] | null>(null);
  const [defs, setDefs] = useState<CodedTerm[]>([]);
  const [failed, setFailed] = useState(false);
  const dialog = useRef<HTMLDialogElement>(null);
  const input = useRef<HTMLInputElement>(null);
  const inputId = useId();

  const open = useCallback(() => {
    dialog.current?.showModal();
    input.current?.select();
    load().catch(() => setFailed(true));
    loadGlossary();
  }, []);

  useEffect(() => {
    setReady(true);
    const onKey = (e: KeyboardEvent) => {
      const typing =
        e.target instanceof HTMLElement &&
        (e.target.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName));
      if ((e.key === "/" && !typing) || (e.key === "k" && (e.ctrlKey || e.metaKey))) {
        e.preventDefault();
        open();
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [open]);

  // A click on the backdrop or on a result closes the dialog; Escape closes it natively.
  useEffect(() => {
    const d = dialog.current;
    if (!d) return;
    const onClick = (e: MouseEvent) => {
      if (e.target === d || (e.target instanceof Element && e.target.closest("a"))) d.close();
    };
    d.addEventListener("click", onClick);
    return () => d.removeEventListener("click", onClick);
  }, []);

  useEffect(() => {
    const q = query.trim();
    if (!q) {
      setHits(null);
      setDefs([]);
      return;
    }
    let live = true;
    loadGlossary().then((terms) => live && setDefs(matchTerms(q, terms)));
    load()
      .then((pf) => pf.debouncedSearch(q, {}, 160))
      .then(async (found) => {
        if (!found || !live) return;
        const data = await Promise.all(found.results.slice(0, MAX).map((r) => r.data()));
        if (!live) return;
        setHits(
          data.map((d) => ({
            url: clean(d.url),
            title: d.meta.title ?? clean(d.url),
            section: d.meta.section,
            excerpt: d.excerpt,
            subs: (d.sub_results ?? [])
              .filter((s) => clean(s.url) !== clean(d.url))
              .slice(0, 3)
              .map((s) => ({ ...s, url: clean(s.url) })),
          })),
        );
      })
      .catch(() => live && setFailed(true));
    return () => {
      live = false;
    };
  }, [query]);

  if (!ready) return null;
  return (
    <>
      <button
        type="button"
        className="icon-button search-button"
        onClick={open}
        aria-haspopup="dialog"
        aria-keyshortcuts="/ Control+K"
      >
        <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">
          <g fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round">
            <circle cx="10.5" cy="10.5" r="6.2" />
            <path d="M15.2 15.2 20.5 20.5" />
          </g>
        </svg>
        <span className="visually-hidden">Search the site</span>
      </button>
      <dialog className="search-sheet" ref={dialog} aria-label="Search the site">
        <div className="search-body">
          <label htmlFor={inputId} className="visually-hidden">
            Search the paper, the research, the numbers and the sources
          </label>
          <div className="search-field">
            <input
              id={inputId}
              ref={input}
              type="search"
              className="lsearch"
              placeholder="Search: breakout time, loop gain, IAEA"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              autoComplete="off"
              spellCheck={false}
            />
            <form method="dialog">
              <button type="submit" className="search-close">
                Close
              </button>
            </form>
          </div>
          <div className="search-results" aria-live="polite">
            {defs.length > 0 && (
              <section className="search-defs" aria-label="Where it is defined">
                <p className="search-defs-title">Where it is defined</p>
                <ul>
                  {defs.map((d) => (
                    <li key={d.code}>
                      <a className="search-def" href={d.href}>
                        <span className="search-def-code">{d.code}</span>
                        <span className="search-def-name">{d.name}</span>
                        <span className="search-def-kind">{d.kind}</span>
                      </a>
                    </li>
                  ))}
                </ul>
              </section>
            )}
            {failed ? (
              <p className="search-note">The search index could not be loaded.</p>
            ) : hits === null ? (
              <p className="search-note">
                Searches every page: the paper, the research and its reports, the numbers and the
                sources.
              </p>
            ) : hits.length === 0 ? (
              defs.length === 0 && (
                <p className="search-note">Nothing matches &ldquo;{query.trim()}&rdquo;.</p>
              )
            ) : (
              <ol className="search-hits">
                {hits.map((h) => (
                  <li key={h.url}>
                    <a className="search-hit" href={h.url}>
                      {h.section && <span className="search-section">{h.section}</span>}
                      <span className="search-title">{h.title}</span>
                      <span className="search-excerpt">{excerpt(h.excerpt)}</span>
                    </a>
                    {h.subs.length > 0 && (
                      <ul className="search-subs">
                        {h.subs.map((s) => (
                          <li key={s.url}>
                            <a href={s.url}>
                              <span className="search-sub-title">{s.title}</span>
                              <span className="search-excerpt">{excerpt(s.excerpt)}</span>
                            </a>
                          </li>
                        ))}
                      </ul>
                    )}
                  </li>
                ))}
              </ol>
            )}
          </div>
        </div>
      </dialog>
    </>
  );
}
